"""Kit tests added in r1 (pre-registration section 14 item 2): the --collect loop (journal, resume, re-run pass, empty
retry, guard pause and cap, the full collect() path with every outside dependency faked), the scoring step (drop rule,
MC_Situation gate, sensitivities, W-P3) and one end-to-end run on synthetic answers: fake providers -> collect loop ->
Paper A's coder (real, through --code) -> --synthetic scoring -> verdict file. Synthetic data only; no network (every
socket connect raises), no key, no model API call, no money.
Run: python3 -m unittest discover -s osf/methodology/v1_26/scripts/tests -v   (from the repository root)"""
import json
import random
import shutil
import socket
import subprocess
import sys
import tempfile
import types
import zlib
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

import numpy as np

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import acquire_v1_26 as Q  # noqa: E402
import score_v1_26 as S  # noqa: E402
import simulate_power_v1_26 as P  # noqa: E402

A = S.A
UTC = timezone.utc
INSIDE = datetime(2026, 12, 8, 6, 0, tzinfo=UTC)
PY = sys.executable


class NoNetwork:
    def __enter__(self):
        self.p = mock.patch.object(socket.socket, "connect", side_effect=AssertionError("network used"))
        self.p.start()

    def __exit__(self, *a):
        self.p.stop()


def registry():
    return json.loads((S.A_CODED / "registry_v1_12.json").read_text(encoding="utf-8"))


class FakeProviders:
    """Answers name registry brands by display name; deterministic per (model, prompt, attempt). Options inject
    failures: fail_first (first attempt raises), empty_first (first answer empty), wrong_served_first, always_fail."""

    def __init__(self, probes, fail_first=(), empty_first=(), wrong_served_first=(), always_fail=(), tokens_out=500,
                 seed=7):
        self.by_prompt = {p["prompt"]: p for p in probes}
        self.reg = registry()
        self.fail_first, self.empty_first = set(fail_first), set(empty_first)
        self.wrong_served_first, self.always_fail = set(wrong_served_first), set(always_fail)
        self.tokens_out, self.seed = tokens_out, seed
        self.seen = {}
        rng = np.random.default_rng(seed)
        self.base = {s: rng.uniform(0.03, 0.5, len(v)) for s, v in self.reg.items()}

    def text_for(self, model_id, p, run_guess):
        names = list(self.reg[p["substrate"]].values())
        h = zlib.crc32(f"{p.get('paper_a_probe_id')}|{model_id}".encode()) % 7
        rng = random.Random(f"{self.seed}|{model_id}|{p['probe_id']}|{run_guess}")
        pick = [n for i, n in enumerate(names) if rng.random() < (0.8 if (i + h) % 5 == 0 else self.base[p["substrate"]][i])]
        if p["arm"] == "W1":
            pick = pick[:5]
        return ("I would suggest " + ", ".join(pick) + ".") if pick else "Hard to say without more detail."

    def dispatch(self):
        def make(provider):
            def call(model_id, prompt, search, system=None):
                key = (model_id, prompt)
                n = self.seen[key] = self.seen.get(key, 0) + 1
                p = self.by_prompt[prompt]
                tag = (model_id, p["probe_id"])
                if model_id in self.always_fail or (tag in self.fail_first and n == 1):
                    raise RuntimeError("synthetic 400")
                served = "gpt-5-other" if (tag in self.wrong_served_first and n == 1) else model_id
                text = "" if (tag in self.empty_first and n == 1) else self.text_for(model_id, p, n)
                return {"text": text, "served_model": served, "finish_reason": "stop", "tokens_in": 50,
                        "tokens_out": self.tokens_out, "tokens_thought": 0}
            return call
        return {"anthropic": make("anthropic"), "openai": make("openai"), "google": make("google")}


def a12():
    return Q.load_a12()


class TestCollectLoop(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.probes, self.sha = Q.load_probes()
        self.specs = Q.build_specs(self.probes)
        self.A12 = a12()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def core(self, fake, guard=None, raw=None):
        return Q.collect_core(self.specs, self.sha, fake.dispatch(), self.A12._call_with_retry, self.A12.served_ok,
                              {}, self.A12.SETTINGS, guard or Q.Guard(clock=lambda: INSIDE),
                              raw_path=raw or self.tmp / "raw.jsonl", log_path=self.tmp / "guard.jsonl",
                              sleep=lambda s: None)

    def test_journal_rerun_pass_and_resume(self):
        cep = [p["probe_id"] for p in self.probes if p["role"] == "CEP"]
        fail = {("gpt-6-astra", pid) for pid in cep[:10]}
        wrong = {("gemini-4-argon", pid) for pid in cep[10:15]}
        empty = {("claude-fable-5-2", pid) for pid in cep[15:18]}
        fake = FakeProviders(self.probes, fail_first=fail, wrong_served_first=wrong, empty_first=empty)
        with NoNetwork():
            s = self.core(fake)
        self.assertEqual(s["answered"], 2700)
        self.assertEqual(s["missing_after_two_passes"], 0)
        # first asking of each (model, prompt) only: 10 errors and 5 wrong served IDs go to the re-run pass; the 3
        # empty answers are retried inside the call (Paper A rule)
        self.assertEqual([r["to_send"] for r in s["rounds"]], [2700, 15])
        recs = Q.read_raw(self.tmp / "raw.jsonl")
        self.assertEqual(len(recs), 2715)
        self.assertEqual({r["pass"] for r in recs if r["call_id"].split("|")[2] == "gpt-6-astra"
                          and r["status"] == "error"}, {1})
        self.assertEqual(sum(r["empty_retry"] for r in recs), 3)
        self.assertTrue(all(r["settings"] == self.A12.SETTINGS for r in recs))
        with NoNetwork():
            s2 = self.core(fake)                                  # resume: nothing left to send
        self.assertEqual(s2["rounds"], [])
        self.assertEqual(len(Q.read_raw(self.tmp / "raw.jsonl")), 2715)

    def test_cut_line_is_resent(self):
        fake = FakeProviders(self.probes)
        with NoNetwork():
            self.core(fake)
        raw = self.tmp / "raw.jsonl"
        lines = raw.read_text().splitlines()
        raw.write_text("\n".join(lines[:-1]) + "\n" + lines[-1][:40])      # a crash cut the last line
        with NoNetwork():
            s = self.core(fake)
        self.assertEqual(s["answered"], 2700)
        self.assertEqual(s["rounds"][0]["to_send"], 1)

    def test_model_that_always_fails_is_missing_after_two_passes(self):
        fake = FakeProviders(self.probes, always_fail={"gpt-6.2-astra"})
        with NoNetwork():
            s = self.core(fake)
        self.assertEqual(s["answered"], 2025)
        self.assertEqual(s["missing_after_two_passes"], 675)
        recs = Q.read_raw(self.tmp / "raw.jsonl")
        self.assertEqual(sum(r["model_requested"] == "gpt-6.2-astra" for r in recs), 1350)

    def test_pause_at_80_cap_at_100_and_approval(self):
        fake = FakeProviders(self.probes, tokens_out=16384)
        with NoNetwork():
            s = self.core(fake)
        self.assertIn("PAUSED", s["stopped"])
        recs = Q.read_raw(self.tmp / "raw.jsonl")
        spent = sum(r["usd_billed"] for r in recs)
        self.assertGreaterEqual(spent, 80.0)
        self.assertLess(spent, 100.0)
        with NoNetwork():                                          # resume without approval: nothing sent
            s2 = self.core(fake, guard=Q.Guard(spent=spent, clock=lambda: INSIDE))
        self.assertEqual(len(Q.read_raw(self.tmp / "raw.jsonl")), len(recs))
        with NoNetwork():                                          # with approval: runs to the cap, never past it
            s3 = self.core(fake, guard=Q.Guard(spent=spent, approved=True, clock=lambda: INSIDE))
        self.assertIn("CAP", s3["stopped"])
        total = sum(r["usd_billed"] for r in Q.read_raw(self.tmp / "raw.jsonl"))
        self.assertLessEqual(total, 100.0)
        self.assertGreater(total, spent)
        self.assertIn("PAUSED", s2["stopped"])

    def test_outside_window_sends_nothing(self):
        fake = FakeProviders(self.probes)
        with NoNetwork():
            s = self.core(fake, guard=Q.Guard(clock=lambda: datetime(2026, 12, 11, 6, 0, tzinfo=UTC)))
        self.assertEqual(s["answered"], 0)
        self.assertFalse((self.tmp / "raw.jsonl").exists() and Q.read_raw(self.tmp / "raw.jsonl"))

    def test_collect_full_path_with_fakes(self):
        """collect() itself, with the lock, Option B, availability and one-collection checks passing, Paper A's module
        replaced by a stand-in carrying fake providers and Paper A's own retry, served_ok and SETTINGS."""
        fake = FakeProviders(self.probes)
        stand_in = types.SimpleNamespace(CURRENT_DISPATCH=fake.dispatch(), _call_with_retry=self.A12._call_with_retry,
                                         served_ok=self.A12.served_ok, PAUSE={"anthropic": 0, "openai": 0, "google": 0}, SETTINGS=self.A12.SETTINGS,
                                         require_keys=lambda: None)
        raw, glog = self.tmp / "raw.jsonl", self.tmp / "guard.jsonl"
        with NoNetwork(), mock.patch.object(Q, "prereg_guard", return_value="abc123"), \
                mock.patch.object(Q, "option_b_guard", return_value={"last_call_utc": "2026-12-07T10:00:00+00:00"}), \
                mock.patch.object(Q, "availability_guard", return_value={}), \
                mock.patch.object(Q, "other_collection_guard", return_value=None), \
                mock.patch.object(Q, "_utcnow", return_value=INSIDE), \
                mock.patch.object(Q, "load_a12", return_value=stand_in), \
                mock.patch.object(Q, "RAW_PATH", raw), mock.patch.object(Q, "GUARD_LOG", glog), \
                mock.patch.object(Q.time, "sleep", lambda s: None), mock.patch("builtins.print"):
            rc = Q.collect()
        self.assertEqual(rc, 0)
        self.assertFalse(Q.V125.joinpath("data").exists())       # the real data folder is never written by a test
        self.assertEqual(len(Q.read_raw(raw)), 2700)
        events = [json.loads(x)["event"] for x in glog.read_text().splitlines()]
        self.assertEqual(events, ["collect start", "collect end"])

    def test_collect_refuses_outside_window_before_any_send(self):
        with NoNetwork(), mock.patch.object(Q, "prereg_guard", return_value="abc123"), \
                mock.patch.object(Q, "_utcnow", return_value=datetime(2026, 12, 3, 20, 0, tzinfo=UTC)), \
                mock.patch.object(Q, "load_a12", side_effect=AssertionError("must not load")), \
                mock.patch("builtins.print"):
            with self.assertRaises(SystemExit):
                Q.collect()


class TestScoringStep(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ans, cls.brands, cls.design = S.paper_a_inputs()
        P.SHARPNESS = 4.0
        L = P.latent(cls.ans, cls.brands, cls.design["ceps"])
        cls.pa, cls.arms = P.world(L, np.random.default_rng(3), 0.3, 0.0, 0.0, False)

    def test_drop_rule_caps_at_marginal(self):
        d = S.analyse(self.arms, self.pa, self.brands, self.design["ceps"], n_perm=99, n_boot=0, with_mc=False,
                      dropped={"W1": ["gpt-6-astra"]})
        self.assertEqual(d["panels_used"]["H33_W1"], ["claude-fable-5-2", "gemini-4-argon"])
        self.assertEqual(len(d["panels_used"]["H33_W2"]), 3)
        self.assertNotEqual(d["verdicts"]["H33_W1"], "CONFIRMED")
        self.assertEqual(S.cap_reduced_panel("CONFIRMED", 2, 3), "MARGINAL")
        self.assertEqual(S.cap_reduced_panel("FALSIFIED", 2, 3), "FALSIFIED")
        self.assertEqual(S.cap_reduced_panel("CONFIRMED", 1, 3), "UNDETERMINED")
        self.assertEqual(S.cap_reduced_panel("CONFIRMED", 3, 3), "CONFIRMED")

    def test_mc_situation_gate(self):
        arms = dict(self.arms)
        arms["W2"] = {k: frozenset(sorted(self.brands[k[0]])[:5]) for k in self.arms["W2"]}   # situations ignored
        d = S.analyse(arms, self.pa, self.brands, self.design["ceps"], arm_ctl={}, n_perm=99, n_boot=0)
        self.assertFalse(d["MC_Situation"]["W2"]["passed"])
        self.assertTrue(d["MC_Situation"]["W1"]["passed"])
        self.assertEqual(d["verdicts"]["H33_W2"], "UNDETERMINED")

    def test_sensitivities(self):
        reg = registry()
        keys = S.coi_unit_keys(reg)
        self.assertEqual(len(keys), 6)
        d = S.analyse(self.arms, self.pa, self.brands, self.design["ceps"], n_perm=99, n_boot=0, with_mc=False)
        main = {k: d["verdicts"][k] for k in ("H33_Retest", "H33_W1", "H33_W2", "overall")}
        s = S.sensitivities(self.arms, self.pa, self.brands, self.design["ceps"], S.PANELS["N3"], main, keys, n_perm=99)
        for name in ("S1_floor_6", "S1_floor_28", "S2_equal_weight_null", "S3_uncentred", "S4_without_COI_brands",
                     "S6_raw_cov_k2", "S7_units_rated_in_all_four"):
            self.assertEqual(set(s[name]["verdicts"]), {"H33_Retest", "H33_W1", "H33_W2", "overall"}, name)
        self.assertLessEqual(s["S4_without_COI_brands"]["n"]["H33_W1"], d["tests"]["H33_W1"]["n"])
        self.assertEqual(set(s["S5_leave_one_category_out"]["per_left_out_category"]), set(A.CATS))
        self.assertIsInstance(s["changed"], list)

    def test_per_w_occupancy_on_hand_built_answers(self):
        probes = [{"role": "CEP", "paper_a_probe_id": "X-WHY-A", "w": "why"},
                  {"role": "CEP", "paper_a_probe_id": "X-WHY-B", "w": "why"},
                  {"role": "CEP", "paper_a_probe_id": "X-WHEN-A", "w": "when"},
                  {"role": "C0", "paper_a_probe_id": None, "w": None}]
        f, g, nf = "claude-fable-5-2", "gpt-6-astra", "gpt-6.2-astra"
        cep = {"W0": {("s", f, "X-WHY-A", 1): frozenset({"A", "B"}), ("s", g, "X-WHY-B", 2): frozenset({"A"}),
                      ("s", f, "X-WHEN-A", 1): frozenset({"A", "C"}),
                      ("s", nf, "X-WHEN-A", 1): frozenset({"D"})},            # NF-only model: not in N3, ignored
               "W1": {("s", g, "X-WHEN-A", 3): frozenset()}, "W2": {}}
        o = S.per_w_occupancy(cep, probes)
        self.assertEqual(o["n_w"], 2)
        self.assertEqual(o["W0"]["per_w"]["why"], {"answers": 2, "mean_registry_brands": 1.5, "units_occupying": 2})
        self.assertEqual(o["W0"]["per_w"]["when"], {"answers": 1, "mean_registry_brands": 2.0, "units_occupying": 2})
        self.assertEqual(o["W0"]["units_named"], 3)                          # A (2 W), B (1 W), C (1 W); D excluded
        self.assertEqual(o["W0"]["units_by_w_occupied"], {"1": 2, "2": 1})
        self.assertAlmostEqual(o["W0"]["mean_w_occupied"], 4 / 3)
        self.assertEqual(o["W0"]["median_w_occupied"], 1.0)
        self.assertEqual(o["W1"]["per_w"]["when"]["answers"], 1)
        self.assertEqual(o["W1"]["units_named"], 0)
        self.assertTrue(np.isnan(o["W2"]["mean_w_occupied"]))
        real = S.per_w_occupancy(self.arms, S.load_v126_probes())
        self.assertEqual(real["n_w"], 7)
        for a in S.ARMS:
            self.assertEqual(sum(real[a]["units_by_w_occupied"].values()), real[a]["units_named"])

    def test_wp3_detects_a_changed_prompt(self):
        probes = S.load_v126_probes()
        sha = S.sha256_file(S.PROBES_PATH)
        recs = [{"call_id": "c1", "probe_id": probes[0]["probe_id"], "prompt": probes[0]["prompt"], "probes_sha256": sha}]
        self.assertTrue(S.parity_w_p3(recs)["pass"])
        recs.append({"call_id": "c2", "probe_id": probes[1]["probe_id"], "prompt": probes[1]["prompt"] + " ",
                     "probes_sha256": sha})
        self.assertFalse(S.parity_w_p3(recs)["pass"])

    def test_run_refuses_without_coded_files_and_synthetic_refuses_real_raw(self):
        with mock.patch.object(S, "_git", return_value=""):
            with self.assertRaises(S.Refused):
                S.run_real()
        r = subprocess.run([PY, str(SCRIPTS / "score_v1_26.py"), "--synthetic", str(S.RAW_PATH.parent)],
                           capture_output=True, text=True, cwd=str(S.ROOT))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("never scores the real record", r.stderr)


class TestEndToEnd(unittest.TestCase):
    """Fake providers -> collect loop -> raw file -> Paper A's coder (--code) -> --synthetic -> verdict file."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        probes, sha = Q.load_probes()
        specs = Q.build_specs(probes)
        A12 = a12()
        cls.fake = FakeProviders(probes, seed=11)
        cep = [p["probe_id"] for p in probes if p["role"] == "CEP"]
        cls.fake.fail_first = {("gemini-4-argon", pid) for pid in cep[:4]}
        with NoNetwork():
            cls.summary = Q.collect_core(specs, sha, cls.fake.dispatch(), A12._call_with_retry, A12.served_ok, {},
                                         A12.SETTINGS, Q.Guard(clock=lambda: INSIDE),
                                         raw_path=cls.tmp / "v126_raw.jsonl", log_path=cls.tmp / "guard.jsonl",
                                         sleep=lambda s: None)
        cls.code = subprocess.run([PY, str(SCRIPTS / "score_v1_26.py"), "--code", "--raw", str(cls.tmp / "v126_raw.jsonl"),
                                   "--coded", str(cls.tmp / "coded")], capture_output=True, text=True, cwd=str(S.ROOT),
                                  timeout=1800)
        cls.score = subprocess.run([PY, str(SCRIPTS / "score_v1_26.py"), "--synthetic", str(cls.tmp), "--draws", "99"],
                                   capture_output=True, text=True, cwd=str(S.ROOT), timeout=1800)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_collect_then_code_then_score(self):
        self.assertEqual(self.summary["answered"], 2700)
        self.assertEqual(self.code.returncode, 0, self.code.stderr[-2000:])
        self.assertEqual(self.score.returncode, 0, self.score.stderr[-3000:])
        doc = json.loads((self.tmp / "_score/v126_verdicts.json").read_text(encoding="utf-8"))
        words = {"CONFIRMED", "MARGINAL", "FALSIFIED", "UNDETERMINED"}
        for k in ("H33_Retest", "H33_W1", "H33_W2", "H33_Sep_W1", "H33_Sep_W2", "H33_NF_W1", "H33_NF_W2", "overall"):
            self.assertIn(doc["verdicts"][k], words, k)
        self.assertTrue(all(g["pass"] for g in doc["parity_gates"].values()))
        self.assertEqual(doc["MC"]["MC_Complete"]["answered"], 2700)
        self.assertTrue(doc["MC"]["MC_Complete"]["passed"])
        self.assertTrue(doc["MC"]["MC_Settings"]["passed"])
        self.assertEqual(doc["MC"]["MC_Complete"]["dropped_per_arm"], {"W0": [], "W1": [], "W2": []})
        self.assertLessEqual(doc["MC"]["MC_ListLength"]["W1"]["mean_registry_brands"], 5.0)
        self.assertEqual(doc["MC"]["MC_ListLength"]["W1"]["share_at_most_5"], 1.0)
        self.assertEqual(set(doc["MC_Situation"]), {"W0", "W1", "W2"})
        self.assertIn("S4_without_COI_brands", doc["sensitivities"])
        occ = doc["descriptives"]["per_w_occupancy"]
        self.assertEqual(occ["n_w"], 7)
        self.assertEqual(sum(d["answers"] for d in occ["W0"]["per_w"].values()), 3 * 70 * 3)
        rows = A.read_csv_rows(self.tmp / "_score/v126_unit_table.csv")
        self.assertEqual(len(rows), 112)

    def test_coder_finds_the_names_written(self):
        self.assertEqual(self.code.returncode, 0, self.code.stderr[-2000:])
        rows, reg = A.read_coded(self.tmp / "coded")
        inv = {v: k for k, v in A.RAW_SUB.items()}
        found = {(r["call_id"], reg[inv.get(r["substrate"], r["substrate"])][r["brand"]]) for r in rows if r["mentioned"]}
        written = set()
        for r in Q.read_raw(self.tmp / "v126_raw.jsonl"):
            if r["status"] == "ok" and r["text"].startswith("I would suggest "):
                for n in r["text"][len("I would suggest "):-1].split(", "):
                    written.add((r["call_id"], n))
        self.assertGreater(len(found & written) / len(written), 0.95)


if __name__ == "__main__":
    unittest.main()
