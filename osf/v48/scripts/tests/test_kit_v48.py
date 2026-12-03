#!/usr/bin/env python3
"""
test_kit_v48.py - tests for the Option B L5 acquisition kit (study v0.48). Stdlib unittest,
run in t3's environment (~/aias/.venv-v41). Every dispatcher run goes through
harness_v48.py: local fakes at the four SDK boundaries, network disabled, dummy keys.

  python -m unittest osf/v48/scripts/tests/test_kit_v48.py -v   (from the worktree root)
"""
import collections
import csv
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

WT = Path(__file__).resolve().parents[4]
S48 = WT / "osf/v48/scripts"
HARNESS = S48 / "tests/harness_v48.py"
V41 = WT / "osf/v41/scripts/run_acquisition_v41.py"
V48 = S48 / "run_acquisition_v48.py"
sys.path.insert(0, str(S48))
os.environ["AIAS_ROOT"] = str(WT)
import guard_v48 as G          # noqa: E402
import mc_served_v48 as MC     # noqa: E402
import run_acquisition_v48 as R48   # noqa: E402

TMP = Path(tempfile.mkdtemp(prefix="v48kit_"))
L5 = ["claude-opus-4-5", "gpt-4o", "gpt-4o-mini", "gemini-2.5-flash", "gemini-2.5-flash-lite"]


def run(name, target, args, root, env_extra=None):
    log = TMP / f"{name}.jsonl"
    env = dict(os.environ, AIAS_ROOT=str(root), **(env_extra or {}))
    p = subprocess.run([sys.executable, str(HARNESS), str(log), str(target)] + args,
                       cwd=str(TMP), env=env, capture_output=True, text=True, timeout=600)
    (TMP / f"{name}.out").write_text(p.stdout + "\n--- stderr ---\n" + p.stderr)
    calls = [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []
    net = json.loads((TMP / f"{name}.jsonl.net").read_text()) if (TMP / f"{name}.jsonl.net").exists() else None
    return p.returncode, calls, net


def key(c):
    return (c["substrate"], c["phase"], c["sdk"], c["model"], c["prompt"], c["max_tokens"], c["temperature"])


def v41_root():
    r = TMP / "root41"
    (r / "osf/v41/data").mkdir(parents=True, exist_ok=True)
    for d in ("scripts", "prereg", "protocol"):
        if not (r / d).exists():
            (r / d).symlink_to(WT / d)
    if not (r / "osf/v19").exists():
        (r / "osf/v19").symlink_to(WT / "osf/v19")
    return r


class Runs:
    done = False

    @classmethod
    def get(cls):
        if not cls.done:
            cls.ref = run("ref_v41", V41, ["--substrate", "all"], v41_root())
            cls.off = run("v48_nofilter", V48, ["--substrate", "all", "--no-filter", "--skip-overlap-check",
                                               "--data-dir", str(TMP / "d_off")], WT)
            cls.on = run("v48_L5", V48, ["--substrate", "all", "--skip-overlap-check",
                                         "--data-dir", str(TMP / "d_on")], WT)
            cls.done = True
        return cls


class TestCallParity(unittest.TestCase):
    def test_reference_is_t3_size(self):
        code, calls, net = Runs.get().ref
        self.assertEqual(code, 0)
        self.assertEqual(len(calls), 852)
        self.assertEqual(net["socket_connect_attempts"], 0)

    def test_filter_off_equals_t3_dispatcher(self):
        r = Runs.get()
        self.assertEqual(r.off[0], 0)
        self.assertEqual(collections.Counter(map(key, r.off[1])), collections.Counter(map(key, r.ref[1])))

    def test_filter_on_equals_t3_minus_m2(self):
        r = Runs.get()
        self.assertEqual(r.on[0], 0)
        want = collections.Counter(key(c) for c in r.ref[1] if c["model"] != "claude-sonnet-4-5")
        self.assertEqual(collections.Counter(map(key, r.on[1])), want)
        self.assertEqual(len(r.on[1]), 710)
        self.assertEqual(r.on[2]["socket_connect_attempts"], 0)

    def test_per_model_142_and_question_types(self):
        calls = Runs.get().on[1]
        per = collections.Counter(c["model"] for c in calls)
        self.assertEqual(dict(per), {m: 142 for m in L5})
        for m in L5:
            cell = collections.Counter((c["substrate"], c["phase"]) for c in calls if c["model"] == m)
            self.assertEqual(dict(cell), {("v19", "A"): 16, ("v19", "B"): 6, ("v20", "A"): 24, ("v20", "B"): 6,
                                          ("v21", "A"): 24, ("v21", "B"): 6, ("v22", "A"): 24, ("v22", "B"): 6,
                                          ("v23", "A"): 24, ("v23", "B"): 6})

    def test_call_parameters_are_the_runners_own(self):
        for c in Runs.get().on[1]:
            s, ph, g = c["substrate"], c["phase"], c["sdk"].startswith("google")
            if s == "v19":
                want = (1024, None)
            elif s == "v23":
                want = (2048, 0.0)
            elif g:
                want = (None, None)          # v0.20-v0.22 Gemini: no generation config
            else:
                want = (64 if ph == "A" else 2048, None)
            self.assertEqual((c["max_tokens"], c["temperature"]), want, c)


class TestProvenanceAndServed(unittest.TestCase):
    def test_sidecar_records_every_call_with_served_id(self):
        rows = list(csv.DictReader(open(TMP / "d_on/v48_provenance.csv")))
        self.assertEqual(len(rows), 710)
        self.assertTrue(all(r["returned_model_id"] for r in rows))
        self.assertEqual(set(r["alias"] for r in rows), set(L5))

    def test_mc_served_pass(self):
        rows = list(csv.DictReader(open(TMP / "d_on/v48_provenance.csv")))
        res = MC.check(rows)
        self.assertEqual(sorted(res["retained"]), sorted(L5))

    def test_mc_served_drops_other_model_for_flash(self):
        Runs.get()
        code, calls, _ = run("v48_served_swap", V48, ["--substrate", "v20", "--skip-overlap-check",
                             "--data-dir", str(TMP / "d_swap")], WT,
                             {"FAKE_SERVED": json.dumps({"gemini-2.5-flash": "gemini-3.5-flash-lite"})})
        self.assertEqual(code, 0)
        rows = list(csv.DictReader(open(TMP / "d_swap/v48_provenance.csv")))
        res = MC.check(rows)
        self.assertEqual(res["models"]["gemini-2.5-flash"]["verdict"], "NOT_SERVED_AS_T3")
        self.assertEqual(sorted(res["retained"]), sorted(m for m in L5 if m != "gemini-2.5-flash"))

    def test_mc_served_drops_other_snapshot(self):
        rows = [{"alias": "gpt-4o", "returned_model_id": "gpt-4o-2024-08-06"},
                {"alias": "gpt-4o", "returned_model_id": "gpt-4o-2024-11-20"}]
        self.assertEqual(MC.check(rows)["models"]["gpt-4o"]["verdict"], "NOT_SERVED_AS_T3")


class TestGuard(unittest.TestCase):
    def test_hard_stop_reserves_before_sending(self):
        g = G.Guard(spent=9.96)
        with self.assertRaises(G.GuardBlocked):
            g.reserve("claude-opus-4-5", 200, 2048)       # 0.001 + 0.0512 > 0.04 left
        self.assertEqual(g.state, "stopped")

    def test_uncapped_gemini_reserves_output_limit(self):
        g = G.Guard()
        rid = g.reserve("models/gemini-2.5-flash", 100, None)
        self.assertAlmostEqual(g.open[rid], (100 * 0.30 + 65536 * 2.50) / 1e6)

    def test_pause_blocks_new_calls(self):
        g = G.Guard()
        rid = g.reserve("gpt-4o", 100, 2048)
        g.settle(rid, "gpt-4o", 100, 500_000, 0)          # $5.00025 recorded
        self.assertEqual(g.state, "paused")
        with self.assertRaises(G.GuardBlocked):
            g.reserve("gpt-4o-mini", 100, 64)

    def test_thinking_tokens_are_charged(self):
        g = G.Guard()
        rid = g.reserve("gemini-2.5-flash", 100, None)
        cost, _ = g.settle(rid, "gemini-2.5-flash", 10, 100, 900)
        self.assertAlmostEqual(cost, (10 * 0.30 + 1000 * 2.50) / 1e6)

    def test_pause_in_a_dispatcher_run(self):
        Runs.get()
        code, calls, net = run("v48_pause", V48, ["--substrate", "all", "--skip-overlap-check",
                               "--data-dir", str(TMP / "d_pause")], WT, {"FAKE_OUT_TOKENS": "60000"})
        st = json.loads((TMP / "d_pause/run_summary_v48.json").read_text())
        rows = list(csv.DictReader(open(TMP / "d_pause/v48_provenance.csv")))
        self.assertEqual(st["guard_state"], "paused")
        self.assertGreater(st["blocked_calls"], 0)
        self.assertEqual(len(rows), len(calls))                 # nothing sent unrecorded
        self.assertLess(len(calls), 710)
        self.assertLess(st["spent_usd"], G.HARD_STOP_USD)
        self.assertEqual(net["socket_connect_attempts"], 0)


class TestGates(unittest.TestCase):
    def test_hash_gate_8_of_8_on_worktree(self):
        ok, h = R48.hash_gate()
        self.assertTrue(ok)
        self.assertEqual(len(h), 8)

    def test_hash_gate_refuses_changed_probe_file(self):
        r = TMP / "root_bad"
        (r / "osf").mkdir(parents=True, exist_ok=True)
        for d in ("scripts", "protocol"):
            if not (r / d).exists():
                (r / d).symlink_to(WT / d)
        if not (r / "osf/v19").exists():
            (r / "osf/v19").symlink_to(WT / "osf/v19")
        shutil.copytree(WT / "prereg", r / "prereg", dirs_exist_ok=True)
        with open(r / "prereg/v0_20_registry.json", "a") as f:
            f.write(" ")
        code, calls, _ = run("v48_badhash", V48, ["--substrate", "all", "--skip-overlap-check",
                             "--data-dir", str(TMP / "d_bad")], r)
        self.assertNotEqual(code, 0)
        self.assertEqual(calls, [])

    def test_overlap_check_sees_other_collection_not_itself(self):
        p = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(20)", "run_acquisition_vTEST"])
        try:
            time.sleep(0.5)
            found = R48.other_paid_collections()
            self.assertTrue(any(str(p.pid) == x.split()[0] for x in found))
            self.assertFalse(any(str(os.getpid()) == x.split()[0] for x in found))
        finally:
            p.kill()


if __name__ == "__main__":
    unittest.main(verbosity=2)
