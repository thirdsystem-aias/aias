"""Synthetic tests of quotes_plus_v1_26.py (v1.26 S-Q+, DEVIATIONS Entry 3). Synthetic v1.26 answers only (the kit's
fake providers, then typographic forms written into some answers); Paper A's side is Paper A's published files (raw,
coded, and the S-Q unit table read from commit 779da4c). No network, no key, no model call.
Run: python3 -m unittest discover -s osf/methodology/v1_26/sensitivity/tests -v   (from the repository root)"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SENS = HERE.parent
sys.path.insert(0, str(SENS))
sys.path.insert(0, str(SENS.parent / "scripts/tests"))
import quotes_plus_v1_26 as W  # noqa: E402
import test_kit_v1_26 as K  # noqa: E402  (fake providers, no-network guard)

S, A, Q = W.S, W.A, K.Q
PY = sys.executable


class TestMaps(unittest.TestCase):
    def test_apostrophes_hyphens_accents(self):
        for c in (0x2019, 0x2018, 0x02BC, 0x201B, 0x2032, 0xFF07):
            self.assertEqual(W.normalize_sq_plus(f"Paula{chr(c)}s Choice"), "Paula's Choice")
        for c in (0x2010, 0x2011, 0x2012, 0x2013):
            self.assertEqual(W.normalize_sq_plus(f"La Roche{chr(c)}Posay"), "La Roche-Posay")
        self.assertEqual(W.normalize_sq_plus("Rémy Martin"), "Rémy Martin")
        self.assertEqual(W.normalize_sq_plus("Patrón"), "Patrón")

    def test_counted_characters_are_not_mapped(self):
        for c in W.COUNTED:
            s = f"a{chr(c)}b"
            self.assertEqual(W.normalize_sq_plus(s), unicodedata_nfc(s))
        self.assertEqual(W.normalize_sq_plus("x—y"), "x—y")

    def test_two_character_map(self):
        self.assertEqual(W.normalize_sq("Paula’s ‘x’"), "Paula's 'x'")
        for c in (0x02BC, 0x201B, 0x2032, 0xFF07, 0x2010, 0x2011, 0x2012, 0x2013):
            self.assertEqual(W.normalize_sq(chr(c)), chr(c))
        self.assertEqual(W.normalize_sq("Rémy"), "Rémy")

    def test_text_only(self):
        recs = [{"call_id": "a", "text": "L’Oréal", "x": 1}, {"call_id": "b", "text": None}]
        m = W.map_records(recs, W.normalize_sq_plus)
        self.assertEqual(W.check_text_only(recs, m), 1)
        self.assertEqual(recs[0]["text"], "L’Oréal")
        bad = [dict(m[0], x=2), m[1]]
        with self.assertRaises(W.Refused):
            W.check_text_only(recs, bad)

    def test_function_source_marker(self):
        src = W.function_source()
        self.assertIn("def normalize_sq_plus", src)
        self.assertIn("0xFF07", src)


def unicodedata_nfc(s):
    import unicodedata
    return unicodedata.normalize("NFC", s)


TYPO = [("Paula's Choice", "Paula’s Choice"), ("L'Oréal Paris", "LʼOréal Paris"),
        ("La Roche-Posay", "La Roche‑Posay"), ("Mercedes-Benz", "Mercedes–Benz"),
        ("Rémy Martin", "Rémy Martin")]


class TestPipeline(unittest.TestCase):
    """Fake answers -> typographic forms in some answers -> registered coding and scoring (as the kit's --code and
    score) -> the S-Q+ wrapper (--synthetic): reproduction, both maps, Paper A checks, scoring, cells, once only."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        probes, sha = Q.load_probes()
        specs = Q.build_specs(probes)
        A12 = K.a12()
        fake = K.FakeProviders(probes, seed=5)
        raw = cls.tmp / "v126_raw.jsonl"
        with K.NoNetwork():
            Q.collect_core(specs, sha, fake.dispatch(), A12._call_with_retry, A12.served_ok, {}, A12.SETTINGS,
                           Q.Guard(clock=lambda: K.INSIDE), raw_path=raw, log_path=cls.tmp / "guard.jsonl",
                           sleep=lambda s: None)
        recs = A.read_jsonl(raw)
        cls.n_typo = 0
        for i, r in enumerate(recs):
            if i % 2 == 0 and isinstance(r.get("text"), str):
                t = r["text"]
                for plain, typo in TYPO:
                    if plain in t:
                        t = t.replace(plain, typo)
                        cls.n_typo += 1
                r["text"] = t
        W.write_jsonl(recs, raw)
        coded, reg = cls.tmp / "coded", cls.tmp / "registered"
        S.run_code(raw, coded)
        S.score(raw, coded, reg, n_perm=99, n_boot=99)
        sq_table = W.materialise_sq_unit_table(cls.tmp / "pa")
        cls.src = {"v126_raw": str(raw), "registered_coded": str(coded),
                   "registered_verdicts": str(reg / "v126_verdicts.json"),
                   "registered_unit_table": str(reg / "v126_unit_table.csv"),
                   "v112_raw": str(W.V112 / "data/v112_raw.jsonl"), "paper_a_coded": str(W.V112 / "data/coded"),
                   "sq_unit_table": str(sq_table)}
        (cls.tmp / "src.json").write_text(json.dumps(cls.src), encoding="utf-8")
        cls.out = cls.tmp / "out"
        cls.run1 = subprocess.run([PY, str(SENS / "quotes_plus_v1_26.py"), "--synthetic", str(cls.tmp / "src.json"),
                                   "--out", str(cls.out), "--draws", "99"], capture_output=True, text=True,
                                  cwd=str(W.ROOT), timeout=3000)
        cls.run2 = subprocess.run([PY, str(SENS / "quotes_plus_v1_26.py"), "--synthetic", str(cls.tmp / "src.json"),
                                   "--out", str(cls.out), "--draws", "99"], capture_output=True, text=True,
                                  cwd=str(W.ROOT), timeout=3000)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_run_and_record(self):
        self.assertGreater(self.n_typo, 20)
        self.assertEqual(self.run1.returncode, 0, self.run1.stderr[-3000:] + self.run1.stdout[-2000:])
        rec = json.loads((self.out / W.OUTPUTS["record"]).read_text(encoding="utf-8"))
        self.assertTrue(rec["reproduction"]["passed"])
        self.assertEqual(rec["reproduction"]["coded_cells_differ"], 0)
        self.assertTrue(rec["paper_a_check_1"]["pass"])
        self.assertTrue(rec["paper_a_check_2"]["SQplus"]["pass"])
        self.assertEqual(rec["cells"]["paperA"]["registered_vs_SQplus"], 41)
        self.assertEqual(rec["cells"]["paperA"]["SQ_vs_SQplus_extension_only"], 0)
        self.assertGreater(rec["cells"]["v126"]["registered_vs_SQplus"], 0)
        self.assertGreater(rec["cells"]["v126"]["SQ_vs_SQplus_extension_only"], 0)
        self.assertEqual(set(rec["cells"]["v126"]["by"]["direction"]), {"0->1"})
        self.assertTrue(rec["step6"]["two_character_map_scored"])
        self.assertTrue(rec["paper_a_check_2"]["SQ"]["pass"])
        for n in ("verdicts_plus", "table_plus", "cells", "verdicts_sq", "table_sq"):
            self.assertTrue((self.out / W.OUTPUTS[n]).exists(), n)
        for k in ("SQplus/v126", "SQplus/paperA", "SQ/v126", "SQ/paperA"):
            self.assertTrue(rec["mapped_copies"][k]["differs_in_text_field_only"])
        self.assertEqual(rec["mapped_copies"]["SQplus/paperA"]["mentions_sha256"], W.PINS["sq_mentions_sha256"])
        rows = {r["test"]: r for r in rec["comparison_SQplus"]["rows"]}
        self.assertIn("overall (study verdict)", rows)
        self.assertIn("MC_Situation_W2", rows)
        plus = json.loads((self.out / W.OUTPUTS["verdicts_plus"]).read_text(encoding="utf-8"))
        self.assertEqual(plus["inputs"]["raw"], str(self.out / "mapped/v126_raw_SQplus.jsonl"))
        # the registered files are untouched
        self.assertEqual(W.sha256_file(self.src["registered_verdicts"]), rec["inputs_sha256"]["registered_verdicts"])

    def test_second_run_refuses(self):
        self.assertEqual(self.run2.returncode, 3)
        self.assertIn("outputs exist", self.run2.stderr)

    def test_synthetic_refuses_real_folder(self):
        r = subprocess.run([PY, str(SENS / "quotes_plus_v1_26.py"), "--synthetic", str(self.tmp / "src.json"),
                            "--out", str(W.OUT_DIR)], capture_output=True, text=True, cwd=str(W.ROOT), timeout=600)
        self.assertEqual(r.returncode, 3)


if __name__ == "__main__":
    unittest.main()
