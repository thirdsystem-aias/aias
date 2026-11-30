"""v1.22 post-lock pipeline tests (2026-11-29, before any t5 answer exists). Offline; no network, no model call.

Covers postlock/scripts (wave_brand_table, reaudit_pass3, stage1_supplement) and the rehearsal (synthetic inputs,
the rehearsal outputs of both cases, AIAS 4.0's reader on them). Tests that need an archived file or a rehearsal
output skip, with the reason, when it is absent. Run: python3 -m unittest discover -s postlock/scripts/tests
"""
import csv
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent
PHASE = SCRIPTS.parents[1]
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(PHASE / "scripts"))
sys.path.insert(0, str(PHASE / "rehearsal"))
import score_v1_22 as S  # noqa: E402
import wave_brand_table_v1_22 as WBT  # noqa: E402
import reaudit_pass3_v1_22 as RA  # noqa: E402
import stage1_supplement_v1_22 as SUP  # noqa: E402

A = S.A
T4 = Path.home() / "aias/_worktrees/v0.42/osf/v42"
REH = PHASE / "rehearsal"
LOCKED_SCORER_SHA256 = "f2afe835fc4d731e0c84fc3156d7571bc5785a8d756b983d44c5ac83ff31b8ee"


class TestLockedFilesUntouched(unittest.TestCase):
    def test_scorer_and_manifest_unchanged(self):
        man = (PHASE / "prereg" / "LOCK_MANIFEST_v1_22.sha256").read_text(encoding="utf-8")
        self.assertEqual(S.sha256_file(PHASE / "scripts" / "score_v1_22.py"), LOCKED_SCORER_SHA256)
        for line in man.splitlines():
            h, p = line.split(None, 1)
            if p.startswith("osf/methodology/v1_22/"):
                self.assertEqual(S.sha256_file(S.REPO / p), h, p)


class TestWaveBrandTable(unittest.TestCase):
    @unittest.skipUnless((T4 / "data/t4_raw.jsonl").exists(), "archived t4 not on this machine")
    def test_reproduces_t4_brand_table_byte_for_byte(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "bt.csv"
            WBT.build(T4 / "data/t4_raw.jsonl", T4 / "data/coded", out)
            self.assertEqual(out.read_bytes(), (T4 / "v42_brand_table.csv").read_bytes())

    def _tables(self, d, pi="0.5", phi="1.0", part="defined"):
        mine, theirs = Path(d) / "mine.csv", Path(d) / "theirs.csv"
        with open(mine, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["substrate", "brand", "pi_N3_S0", "pi_N3_S1", "phi_N3_S0", "phi_partition_N3_S0"])
            w.writerow(["v0.20", "X", "0.5", "0.25", "1.0", "defined"])
        with open(theirs, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["substrate", "brand", "pi_t5_S0", "pi_t5_S1", "phi_t5_S0", "phi_partition_t5_S0"])
            w.writerow(["v0.20", "X", pi, "0.25", phi, part])
        return mine, theirs

    def test_v045_cross_check(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(WBT.check_v045(*self._tables(d))["passed"])
            self.assertFalse(WBT.check_v045(*self._tables(d, pi="0.5000001"))["passed"])
            self.assertFalse(WBT.check_v045(*self._tables(d, part="zero"))["passed"])
            self.assertIsNone(WBT.check_v045(*self._tables(d, pi="0.4"), full_panel=False)["passed"])


class TestReaudit(unittest.TestCase):
    V113 = PHASE.parent / "v1_13" / "audit"

    def test_sdri_reproduces_v113_from_pass1_records(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "sdri.csv"
            RA.compute_sdri(self.V113 / "v1_13_audit_records.jsonl", out)
            self.assertEqual(out.read_bytes(), (self.V113 / "v1_13_sdri.csv").read_bytes())

    def test_tie_without_adjudication_refuses(self):
        with tempfile.TemporaryDirectory() as d:
            rec = json.loads((self.V113 / "v1_13_audit_records.jsonl").read_text(encoding="utf-8").splitlines()[0])
            rec["kg"] = {"status": "tie", "tied": ["Q1", "Q2"]}
            p = Path(d) / "r.jsonl"
            p.write_text(json.dumps(rec) + "\n", encoding="utf-8")
            with self.assertRaises(RA.Refused):
                RA.compute_sdri(p, Path(d) / "o.csv", adjudication_paths=())
            adj = Path(d) / "adj.csv"
            adj.write_text(f"substrate,brand_id,decision\n{rec['substrate']},{rec['brand_id']},none\n", encoding="utf-8")
            r = RA.compute_sdri(p, Path(d) / "o.csv", adjudication_paths=(adj,))
            self.assertEqual(r["rows"], 1)

    def test_collect_guard_refuses_locally_before_any_network(self):
        with tempfile.TemporaryDirectory() as d:
            existing = Path(d) / "records.jsonl"
            existing.write_text("", encoding="utf-8")
            with self.assertRaises(RA.Refused) as cm:
                RA.collect_guard(ps_text="/usr/bin/python3 acquire_v0_45.py --collect\n", records=existing)
            msg = str(cm.exception)
            self.assertIn("runs once", msg)
            self.assertIn("paid collection", msg)

    def test_running_paid_patterns(self):
        self.assertTrue(RA.running_paid("python3 osf/v45/scripts/acquire_v0_45.py --collect"))
        self.assertTrue(RA.running_paid("python3 code_t5_v0_45.py --judge claude-sonnet-5-5 x"))
        self.assertFalse(RA.running_paid("python3 score_v1_22.py --stage 1\nzsh\n"))


class TestSupplement(unittest.TestCase):
    def test_il_t1_keys_and_scope(self):
        units = A.load_brand_domains()
        il = SUP.load_il_t1(SUP.IL_T1, units)
        self.assertTrue(il)
        self.assertTrue(all(k[0] in S.TRIO and k in units for k in il))
        self.assertTrue(all(set(v) == {"il", "pi_hat"} for v in il.values()))

    def test_d46_per_wave(self):
        flags = {("v22", "a"): {"F": True, "D": False}, ("v22", "b"): {"F": True, "D": False},
                 ("v22", "c"): {"F": False, "D": False}}
        w = {"answers": [{"named": {("v22", "a"), ("v22", "c")}}, {"named": {("v22", "b")}}],
             "named_s0": {("v22", "b")}}
        self.assertEqual(SUP.d46_per_wave(w, flags), ["v22|a"])

    def test_guard_refuses_without_stage1_output(self):
        saved = S.OUT_DIR
        with tempfile.TemporaryDirectory() as d:
            S.OUT_DIR = Path(d)
            try:
                with self.assertRaises(S.Refused):
                    SUP.guard(type("a", (), {})())
            finally:
                S.OUT_DIR = saved


class TestRehearsalOutputs(unittest.TestCase):
    def _summary(self, case):
        p = REH / "out" / case / "rehearsal_summary.json"
        if not p.exists():
            self.skipTest(f"rehearsal output {p} absent (run rehearsal/run_rehearsal_v1_22.sh)")
        return json.loads(p.read_text(encoding="utf-8"))

    def test_pass_case(self):
        s = self._summary("PASS")
        self.assertEqual(s["verdicts"]["GB"], "PASS")
        self.assertEqual(s["parity"], {"B-P0": "passed", "B-P1": True, "B-P2": True, "B-P3": True})

    def test_fail_case(self):
        s = self._summary("FAIL")
        self.assertEqual(s["verdicts"]["GB"], "FAIL")
        self.assertEqual(s["verdicts"]["HB1"], "FALSIFIED")

    def test_synthetic_marks_and_schema(self):
        d = REH / "synthetic" / "PASS"
        if not d.exists():
            self.skipTest("synthetic inputs absent")
        for w in ("t4", "t5"):
            lines = (d / w / f"{w}_raw.jsonl").read_text(encoding="utf-8").splitlines()
            self.assertTrue(all('"_synthetic"' in l for l in lines if l.strip()))
            if (T4 / "data/coded").exists():
                for p in sorted((T4 / "data/coded").glob("*.csv")):
                    with open(p, newline="", encoding="utf-8") as f, open(d / w / "coded" / p.name, newline="",
                                                                          encoding="utf-8") as g:
                        self.assertEqual(next(csv.reader(f)), next(csv.reader(g)), p.name)

    def test_aias4_reader_on_both_cases(self):
        import check_aias4_interface_v1_22 as CHK
        for case, want in (("PASS", "PASS"), ("FAIL", "REFUSED")):
            if not (REH / "out" / case / "stage1" / "v122_stage1.json").exists():
                self.skipTest("rehearsal output absent")
            with tempfile.TemporaryDirectory() as d:
                shutil.copytree(REH / "out" / case / "stage1", Path(d) / "stage1")
                self.assertEqual(CHK.main(["--out-dir", d, "--expect", want]), 0)


if __name__ == "__main__":
    unittest.main()
