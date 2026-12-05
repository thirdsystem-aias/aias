#!/usr/bin/env python3
"""
test_code_score_v48.py - tests for the v0.48 coder wrapper (code_v48.py) and scorer (score_v48.py), on FAKES only.
No model or API call; no L5 answer is read (fake L5 folders are t3's locked data minus Claude Sonnet 4.5, see
fakes_v48.py; the coder dry run reads only the status and model fields of the L5 raw files).

The test process needs only the standard library (run it with ~/aias/.venv-v41/bin/python or python3):
  python -m unittest osf/v48/scripts/tests/test_code_score_v48.py -v      (from the worktree root)
The coder and scorer run in subprocesses under the system python3 (numpy, scipy, anthropic), with HOME pointing at
a shim whose aias/ is this worktree (so the v0.41/v0.42 ROOT bootstrap does not re-execute), and every coder run
goes through harness_code_v48.py (network disabled, fake judge).
"""
import collections
import csv
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

WT = Path(__file__).resolve().parents[4]
S48 = WT / "osf/v48/scripts"
TESTS = S48 / "tests"
TMP = Path(tempfile.mkdtemp(prefix="v48cs_"))
HOME = TMP / "home"
CANDIDATES = [os.environ.get("V48_PY"), "/Library/Frameworks/Python.framework/Versions/3.14/bin/python3",
              shutil.which("python3")]
PY = None
for c in CANDIDATES:
    if c and Path(c).exists() and subprocess.run([c, "-c", "import numpy, scipy, anthropic"],
                                                 capture_output=True).returncode == 0:
        PY = c
        break


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def env():
    ub = subprocess.run([PY, "-c", "import site; print(site.getuserbase())"], capture_output=True, text=True).stdout
    return dict(os.environ, HOME=str(HOME), AIAS_ROOT=str(WT), PYTHONUSERBASE=ub.strip(), PYTHONDONTWRITEBYTECODE="1")


def run(args, timeout=900):
    return subprocess.run([PY] + [str(a) for a in args], cwd=str(WT), env=env(), capture_output=True, text=True,
                          timeout=timeout)


def fake(kind, name, served=None):
    d = TMP / name
    p = run([TESTS / "fakes_v48.py", kind, d] + ([json.dumps(served)] if served else []))
    assert p.returncode == 0, p.stderr
    return d


def harness(name, args):
    log = TMP / f"{name}.jsonl"
    p = run([TESTS / "harness_code_v48.py", log, S48 / "code_v48.py"] + args)
    reqs = [json.loads(l) for l in open(log)] if log.exists() else []
    net = json.load(open(str(log) + ".net"))["socket_connect_attempts"]
    return p, reqs, net


def t5_dir():
    d = TMP / "t5"
    if not d.exists():
        d.mkdir()
        (d / "t5_raw.jsonl").symlink_to(WT / "osf/v45/data/t5_raw.jsonl")
        (d / "coded").symlink_to(WT / "osf/v45/data/coded")
        (d / "coded_sq").symlink_to(WT / "osf/v45/sensitivity/out/coded_t5")
    return d


def setUpModule():
    if PY is None:
        raise unittest.SkipTest("no python3 with numpy, scipy and anthropic")
    HOME.mkdir(parents=True, exist_ok=True)
    if not (HOME / "aias").exists():
        (HOME / "aias").symlink_to(WT)


# =========================================================================== coder wrapper
class TestCoder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.v41_sidecar = sha(WT / "osf/v41/data/v41_provenance.csv")
        cls.d = fake("raw", "coder_fake")
        cls.budget_before = sha(cls.d / "budget_state_v48.json")
        cls.p, cls.reqs, cls.net = harness("code1", ["--code", "--data-dir", cls.d, "--test-skip-preconditions"])

    def test_01_dry_run_real_L5_structure(self):
        """Dry run on the real L5 folder: 120 planned judge calls, $0.34759, nothing sent."""
        out = TMP / "dry.json"
        p, reqs, net = harness("dry", ["--dry-run", "--out", out])
        self.assertEqual(p.returncode, 0, p.stderr[-2000:])
        d = json.load(open(out))
        self.assertEqual(d["recognition_judge_calls_planned"], 120)
        self.assertTrue(d["matches_section_7"])
        self.assertEqual(d["per_model"], {m: 24 for m in ("claude-opus-4-5", "gpt-4o", "gpt-4o-mini",
                                                           "gemini-2.5-flash", "gemini-2.5-flash-lite")})
        self.assertEqual(d["cost_estimate_usd"], 0.34759)
        self.assertEqual(d["spend_before_coding_usd"], 1.99430455)
        self.assertEqual((reqs, net), ([], 0))

    def test_02_code_runs_on_fake(self):
        self.assertEqual(self.p.returncode, 0, self.p.stdout[-3000:] + self.p.stderr[-3000:])
        self.assertEqual(self.net, 0)

    def test_03_requests_are_t5_settings(self):
        """1 alias probe + 120 recognition requests, all to claude-sonnet-5-5 with t5's settings; no elaboration."""
        rec = [r for r in self.reqs if r["system_head"].startswith("You are a scoring judge for a brand recog")]
        probe = [r for r in self.reqs if r["system_head"] == ""]
        self.assertEqual((len(self.reqs), len(rec), len(probe)), (121, 120, 1))
        eb = {"thinking": {"type": "between_tools"}, "output_config": {"effort": "low"}}
        for r in self.reqs:
            self.assertEqual(r["model"], "claude-sonnet-5-5")
            self.assertFalse(r["has_temperature"])
            self.assertEqual(r["extra_body"], eb)
        self.assertEqual({r["max_tokens"] for r in rec}, {10})
        self.assertEqual(probe[0]["max_tokens"], 4)
        self.assertEqual(collections.Counter(r["ctx"]["phase"] for r in self.reqs), {"A_judge": 120, "judge_probe": 1})

    def test_04_outputs_and_record(self):
        d = self.d
        for f in ("v19/phase_a_results.csv", "v19/phase_b_results.csv", "v23/v23_phase_a_scored.json",
                  "v23/v23_phase_b_scored.json"):
            self.assertTrue((d / f).exists(), f)
        a = json.load(open(d / "v23/v23_phase_a_scored.json"))
        self.assertEqual(len(a), 120)
        self.assertEqual({r["r_level"] for r in a}, {"R2"})
        rec = json.load(open(d / "coding/coding_record_v48.json"))
        self.assertEqual(rec["status"], "done")
        self.assertEqual(rec["requests"]["probe_sent"], 1)
        self.assertEqual(rec["requests"]["recognition_sent"], 120)
        self.assertGreater(rec["requests"]["elaboration_not_sent"], 0)
        b = json.load(open(d / "v23/v23_phase_b_scored.json"))
        self.assertTrue(all(v == 0 for r in b for v in (r.get("elaborations") or {}).values()))

    def test_05_guard_counts_from_acquisition_spend(self):
        rec = json.load(open(self.d / "coding/coding_record_v48.json"))
        st = json.load(open(self.d / "coding/budget_state_coding_v48.json"))
        per_call = (400 * 2.00 + 3 * 10.00) / 1e6
        self.assertAlmostEqual(st["spent_usd"], 1.99430455 + 121 * per_call, places=8)
        self.assertAlmostEqual(rec["coding_spend_usd"], 121 * per_call, places=8)
        self.assertEqual(st["state"], "running")
        self.assertEqual((st["pause_usd"], st["hard_stop_usd"]), (5.0, 10.0))
        rows = list(csv.DictReader(open(self.d / "coding/v48_provenance_coding.csv")))
        self.assertEqual(len(rows), 121)
        self.assertEqual({r["returned_model_id"] for r in rows}, {"claude-sonnet-5-5"})

    def test_06_locked_files_untouched(self):
        self.assertEqual(sha(self.d / "budget_state_v48.json"), self.budget_before)
        self.assertEqual(sha(WT / "osf/v41/data/v41_provenance.csv"), self.v41_sidecar)
        self.assertTrue((self.d / "coding/v41tee_provenance_coding.csv").exists())

    def test_07_refuses_second_run(self):
        p, reqs, net = harness("code2", ["--code", "--data-dir", self.d, "--test-skip-preconditions"])
        self.assertEqual(p.returncode, 3)
        self.assertIn("coded once already", p.stderr)
        self.assertEqual((reqs, net), ([], 0))

    def test_08_test_flags_refused_on_real_folder(self):
        p, reqs, net = harness("code3", ["--code", "--test-skip-preconditions"])
        self.assertEqual(p.returncode, 2)
        self.assertEqual((reqs, net), ([], 0))

    def test_09_real_code_preconditions(self):
        """Without the postlock record of both SHA-256 values the real run refuses (checked on a copy)."""
        p = run(["-c", "import sys; sys.path.insert(0, 'osf/v48/scripts'); import code_v48 as c; "
                       "c.POSTLOCK = c.Path(sys.argv[1]); print(c.recorded_in_postlock()[0], c.pins_ok())",
                 TMP / "no_such_postlock.md"])
        self.assertEqual(p.returncode, 0, p.stderr[-2000:])
        self.assertEqual(p.stdout.strip(), "False {}")


# =========================================================================== scorer
class TestScorer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t5 = t5_dir()
        cls.l5 = fake("coded", "score_fake")
        cls.out = TMP / "score_out"
        cls.p = run([S48 / "score_v48.py", "--synthetic", cls.l5, cls.t5, cls.out, "--draws", "200"])
        cls.v = json.load(open(cls.out / "v48_verdicts.json")) if (cls.out / "v48_verdicts.json").exists() else None

    def test_01_runs_and_gates(self):
        self.assertEqual(self.p.returncode, 0, self.p.stdout[-3000:] + self.p.stderr[-3000:])
        g = self.v["gates"]
        self.assertTrue(g["G1_probe_parity"]["passed"])
        self.assertTrue(g["G2_call_parity"]["passed"])
        self.assertEqual(g["G2_call_parity"]["files"], 32)
        self.assertTrue(g["G3_t3_parity"]["passed"])
        self.assertEqual(g["G3_t3_parity"]["brands_compared"], 112)

    def test_02_fake_L5_equals_t3_so_continuity_is_one(self):
        c = self.v["verdicts"]["C_Legacy_Continuity"]
        self.assertAlmostEqual(c["rho"], 1.0, places=12)
        self.assertEqual(c["verdict"], "PASS")
        self.assertEqual(c["seed"], 480044)
        self.assertEqual(self.v["panel"]["L5_retained"],
                         ["claude-opus-4-5", "gpt-4o", "gpt-4o-mini", "gemini-2.5-flash", "gemini-2.5-flash-lite"])
        self.assertEqual(self.v["panel"]["label"], "L5")

    def test_03_hypotheses_present(self):
        h = self.v["verdicts"]
        self.assertEqual(h["H_Overlap_Presence"]["n"], 112)
        self.assertEqual(h["H_Overlap_Presence"]["seed"], 480041)
        self.assertIn(h["H_Overlap_Presence"]["verdict"], ("CONFIRMED", "PARTIAL", "FALSIFIED"))
        self.assertIn(h["H_Overlap_Index_Presence"]["verdict"], ("CONFIRMED", "PARTIAL", "FALSIFIED"))
        self.assertEqual(h["H_Overlap_Consistency"]["seed"], 480043)
        self.assertIn(self.v["splice"]["outcome"], ("Splice established", "Weak bridge", "No bridge"))
        self.assertEqual(self.v["panel"]["N3_retained"], ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"])

    def test_04_descriptives_and_sensitivities(self):
        d = self.v["descriptives"]
        self.assertEqual(set(d["per_category"]), {"v0.19", "v0.20", "v0.21", "v0.22", "v0.23", "pooled"})
        s = d["sensitivities"]
        self.assertEqual(s["S_COI"]["n"], 106)
        self.assertEqual(s["N3_run1_only"]["n"], 112)
        self.assertEqual(s["S_Q"]["n"], 112)
        self.assertEqual(s["L5_overlap_vs_published_L6_t3"]["n"], 112)
        self.assertEqual(s["seed"], 480045)
        rows = list(csv.DictReader(open(self.out / "v48_brand_table.csv")))
        self.assertEqual(len(rows), 112)

    def test_05_refuses_second_run(self):
        p = run([S48 / "score_v48.py", "--synthetic", self.l5, self.t5, self.out, "--draws", "200"])
        self.assertEqual(p.returncode, 3)
        self.assertIn("scored once already", p.stderr)

    def test_06_refuses_without_coded_files(self):
        d = fake("raw", "score_uncoded")
        out = TMP / "score_uncoded_out"
        p = run([S48 / "score_v48.py", "--synthetic", d, self.t5, out, "--draws", "50"])
        self.assertEqual(p.returncode, 3)
        self.assertIn("coded L5 files missing", p.stderr)
        self.assertFalse((out / "_scoring_started_v48").exists())

    def test_07_mc_served_drop_gives_L4(self):
        d = fake("coded", "score_l4", {"gemini-2.5-flash": "gemini-3.5-flash-lite"})
        out = TMP / "score_l4_out"
        p = run([S48 / "score_v48.py", "--synthetic", d, self.t5, out, "--draws", "100"])
        self.assertEqual(p.returncode, 0, p.stderr[-3000:])
        v = json.load(open(out / "v48_verdicts.json"))
        self.assertEqual(v["panel"]["label"], "reduced panel (L4)")
        self.assertEqual(list(v["panel"]["L5_dropped"]), ["gemini-2.5-flash"])
        self.assertIn("gemini-2.5-flash", v["descriptives"]["dropped_models"])
        self.assertEqual(v["manipulation_checks"]["MC_Served"]["models"]["gemini-2.5-flash"]["verdict"],
                         "NOT_SERVED_AS_T3")
        self.assertAlmostEqual(v["verdicts"]["C_Legacy_Continuity"]["rho"], 1.0, places=12)

    def test_08_three_dropped_is_not_determined(self):
        d = fake("coded", "score_l2", {"gemini-2.5-flash": "x", "gpt-4o": "gpt-4o-2024-11-20", "gpt-4o-mini": "y"})
        out = TMP / "score_l2_out"
        p = run([S48 / "score_v48.py", "--synthetic", d, self.t5, out, "--draws", "50"])
        self.assertEqual(p.returncode, 0, p.stderr[-3000:])
        v = json.load(open(out / "v48_verdicts.json"))
        self.assertEqual(v["verdicts"]["H_Overlap_Presence"]["verdict"], "UNDETERMINED")
        self.assertEqual(v["splice"]["outcome"], "Not determined")
        self.assertFalse(v["splice"]["takes_brands_off_watch"])

    def test_09_rules(self):
        code = ("import sys; sys.path.insert(0, 'osf/v48/scripts'); import score_v48 as s, json; print(json.dumps(["
                "[s.splice_outcome(p, c) for p, c in [('CONFIRMED','PASS'),('CONFIRMED','MARGINAL'),('PARTIAL','PASS'),"
                "('FALSIFIED','PASS'),('PARTIAL','FAIL'),('CONFIRMED','UNDETERMINED'),('UNDETERMINED','PASS')]],"
                "[s.continuity_label(x) for x in ('CONFIRMED','MARGINAL','FALSIFIED','UNDETERMINED')],"
                "s.places([3.0, 5.0, 5.0, 1.0]).tolist(), s.S45.verdict_stab(0.70, 0.04), s.S45.verdict_stab(0.69, 0.001),"
                "s.S45.verdict_stab(0.49, 0.001), s.S45.verdict_phi(39, 0.9, 0.001), s.S45.verdict_phi(40, 0.5, 0.04),"
                "s.S45.verdict_phi(40, 0.29, 0.04), s.DROP_MIN_ANSWERED, sorted(s.SEEDS.values())]))")
        p = run(["-c", code])
        self.assertEqual(p.returncode, 0, p.stderr[-2000:])
        r = json.loads(p.stdout.strip().splitlines()[-1])
        self.assertEqual(r[0], ["Splice established", "Weak bridge", "Weak bridge", "No bridge", "No bridge",
                                "Not determined", "Not determined"])
        self.assertEqual(r[1], ["PASS", "MARGINAL", "FAIL", "UNDETERMINED"])
        self.assertEqual(r[2], [3, 1, 1, 4])
        self.assertEqual(r[3:9], ["CONFIRMED", "PARTIAL", "FALSIFIED", "UNDETERMINED", "CONFIRMED", "FALSIFIED"])
        self.assertEqual(r[9], 128)
        self.assertEqual(r[10], [480041, 480041, 480043, 480044, 480045])

    def test_10_reused_code_pinned_and_unchanged(self):
        p = run(["-c", "import sys; sys.path.insert(0, 'osf/v48/scripts'); import score_v48 as s; "
                       "print(len(s.PINS), s.pins_ok())"])
        self.assertEqual(p.returncode, 0, p.stderr[-2000:])
        self.assertEqual(p.stdout.strip().splitlines()[-1], "12 {}")

    def test_11_mc_truncation_shares(self):
        """DEVIATIONS Entry 2: MC_Truncation reports share = truncated / calls beside the counts."""
        cells = self.v["manipulation_checks"]["MC_Truncation"]["cells"]
        self.assertTrue(cells)
        for c in cells.values():
            self.assertAlmostEqual(c["share"], c["truncated"] / c["calls"], places=12)
        self.assertEqual(cells["t3|gemini-2.5-flash|open (v0.23)"]["calls"], 46)

    def test_12_old_series_rounds_1_to_3(self):
        """DEVIATIONS Entry 2 (section 5.4): rounds 1 to 3 recomputed on the retained models; L6 parity with v0.41's
        three-wave table (pi_hat and C_P) for every round; R_ERR 0 in t1, t2, t3."""
        o = self.v["descriptives"]["old_series_L5"]
        self.assertEqual(set(o["rounds"]), {"round1_t1", "round2_t2", "round3_t3"})
        for r in o["rounds"].values():
            self.assertEqual(r["status"], "RECOMPUTED")
            self.assertTrue(r["L6_parity_with_three_wave_table"]["passed"])
            self.assertEqual(r["L6_parity_with_three_wave_table"]["brands"], 112)
            self.assertEqual(r["r_err"], 0)
        self.assertEqual(set(o["places_moved_overlap_vs_round3_L5"]), {"v0.19", "v0.20", "v0.21", "v0.22", "v0.23"})
        rows = list(csv.DictReader(open(self.out / "v48_brand_table.csv")))
        for col in ("pi_L5_t1", "pi_L5_t2", "P_L5_t1", "P_L5_t2", "P_L5_t3", "place_L5_t3", "place_L5_overlap"):
            self.assertIn(col, rows[0])
        self.assertEqual(self.v["manipulation_checks"]["MC_Judge"]["r_err_t3"], 0)


# =========================================================================== DEVIATIONS Entry 2
class TestEntry2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = fake("coded", "rerr_fake")
        path = cls.d / "v23/v23_phase_a_scored.json"
        rows = json.load(open(path, encoding="utf-8"))
        cls.hit = []
        for r in rows:
            if r["model_id"] == "gpt-4o" and len(cls.hit) < 5:
                r["r_level"] = "R_ERR"
                cls.hit.append(r["brand_id"])
        json.dump(rows, open(path, "w", encoding="utf-8"), indent=1)

    def test_01_r_err_is_not_coded(self):
        """A v0.23 R_ERR is None: out of C_P and of |P|; other codes unchanged; the count is reported."""
        code = ("import sys, json; sys.path.insert(0, 'osf/v48/scripts'); import score_v48 as s; "
                "w = s.Legacy(sys.argv[1], 'fake'); keep = [m for m in s.L5]; sh = w.recog_share(keep); "
                "cp = w.C_P(keep); P = w.P(keep); pi = w.pi(keep); "
                "rows = json.load(open(sys.argv[1] + '/v23/v23_phase_a_scored.json')); "
                "exp = {}; [exp.setdefault(r['brand_id'], {}).__setitem__(r['model_id'], "
                "s.C.r_level_to_binary(r['r_level'])) for r in rows if r['model_id'] in keep]; "
                "bad = [b for b, d in exp.items() if (lambda v: abs(sh[('v0.23', b)] - sum(v) / len(v)) > 1e-12 "
                "or cp[('v0.23', b)] != sum(v) or abs(P[('v0.23', b)] - 100 * (sum(v) / len(v) + 2 * pi[('v0.23', b)]) / 3) > 1e-9)"
                "([x for x in d.values() if x is not None])]; "
                "print(json.dumps([w.r_err, bad, sorted(b for (sub, b), d in w.recog.items() "
                "if sub == 'v0.23' and d['gpt-4o'] is None), w.recog[('v0.23', sys.argv[2])]['gpt-4o']]))")
        p = run(["-c", code, self.d, self.hit[0]])
        self.assertEqual(p.returncode, 0, p.stderr[-2000:])
        r = json.loads(p.stdout.strip().splitlines()[-1])
        self.assertEqual(r[0], 5)
        self.assertEqual(r[1], [])
        self.assertEqual(r[2], sorted(self.hit))
        self.assertIsNone(r[3])

    def test_02_scorer_reports_r_err(self):
        out = TMP / "rerr_out"
        p = run([S48 / "score_v48.py", "--synthetic", self.d, t5_dir(), out, "--draws", "50"])
        self.assertEqual(p.returncode, 0, p.stderr[-3000:])
        v = json.load(open(out / "v48_verdicts.json"))
        j = v["manipulation_checks"]["MC_Judge"]
        self.assertEqual((j["r_err"], j["r_err_L5_overlap"], j["r_err_t3"], j["flag"]), (5, 5, 0, True))
        self.assertEqual(v["verdicts"]["H_Overlap_Index_Presence"]["n"], 112)

    def test_03_old_series_missing_round_is_recorded(self):
        code = ("import sys, json; sys.path.insert(0, 'osf/v48/scripts'); import score_v48 as s; from pathlib import Path; "
                "t3 = s.Legacy(s.sv.DATA3, 't3'); keep = list(s.L5); "
                "o, rows = s.old_series(keep, t3, t3, {'round1_t1': {'base': Path(sys.argv[1]), 'v23': Path(sys.argv[1]) / 'v23'}}); "
                "print(json.dumps([o['rounds']['round1_t1']['status'], len(o['rounds']['round1_t1']['missing_files']), "
                "o['rounds']['round3_t3']['status']]))")
        p = run(["-c", code, TMP / "no_such_round"])
        self.assertEqual(p.returncode, 0, p.stderr[-2000:])
        self.assertEqual(json.loads(p.stdout.strip().splitlines()[-1]), ["MISSING", 10, "RECOMPUTED"])


if __name__ == "__main__":
    unittest.main()
