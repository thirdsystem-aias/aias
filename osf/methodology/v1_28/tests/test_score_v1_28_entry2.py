"""Synthetic test of scripts/score_v1_28_entry2.py (DEVIATIONS Entry 2). No published or real value is used: 159 synthetic
units in 8 industry codes, pi_hat 0.5 everywhere. Run: cd osf/methodology/v1_28 && python3 -m unittest tests.test_score_v1_28_entry2 -v
"""
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import score_v1_28_entry2 as W   # noqa: E402

S = W.S
CODES = ("INS", "HOT", "GRO", "QSR", "APR", "PHA", "CVF", "FAS")


def synth_units(n=159):
    keys = []
    i = 0
    while len(keys) < n:
        c = CODES[i % 8]
        keys.append((c, f"{c}{i // 8 + 1:02d}"))
        i += 1
    return keys


def il_full(keys):
    return {k: {"il": 0.0, "pi_hat": 0.5} for k in keys}


def rows_industry_only(keys, pi="0.5"):
    return [{"industry": c, "unit_id": u, "pi_hat": pi} for (c, u) in keys]


class Entry2(unittest.TestCase):
    def setUp(self):
        self.keys = synth_units()
        self.il = il_full(self.keys)

    def test_setup_size(self):
        self.assertEqual(len(self.keys), 159)
        self.assertEqual(len(set(self.keys)), 159)

    def test_patched(self):
        self.assertIs(S.gate_p3, W.gate_p3)
        self.assertIsNot(S.gate_p3, W._orig)

    def test_equal_passes(self):
        g = S.gate_p3(self.il, rows_industry_only(self.keys))
        self.assertTrue(g["passed"])
        self.assertEqual(g["units"], 159)
        self.assertEqual(g["differing_keys"], [])

    def test_one_off_fails_and_names_unit(self):
        rows = rows_industry_only(self.keys)
        rows[40]["pi_hat"] = "0.51"
        g = S.gate_p3(self.il, rows)
        self.assertFalse(g["passed"])
        self.assertEqual(g["differing_keys"], [[rows[40]["industry"], rows[40]["unit_id"]]])

    def test_one_missing_fails(self):
        rows = rows_industry_only(self.keys)[:-1]
        g = S.gate_p3(self.il, rows)
        self.assertFalse(g["passed"])
        self.assertEqual(g["units"], 158)

    def test_unit_absent_from_il_fails(self):
        il = dict(self.il)
        gone = self.keys[7]
        del il[gone]
        g = S.gate_p3(il, rows_industry_only(self.keys))
        self.assertFalse(g["passed"])
        self.assertEqual(g["differing_keys"], [list(gone)])

    def test_substrate_present_still_works(self):
        rows = [{"substrate": c, "unit_id": u, "pi_hat": "0.5"} for (c, u) in self.keys]
        g = S.gate_p3(self.il, rows)
        self.assertTrue(g["passed"])
        self.assertEqual(g["units"], 159)

    def test_substrate_and_industry_both_present_uses_substrate(self):
        rows = [{"substrate": c, "industry": "XXX", "unit_id": u, "pi_hat": "0.5"} for (c, u) in self.keys]
        self.assertTrue(S.gate_p3(self.il, rows)["passed"])

    def test_locked_original_raises_keyerror_on_industry_only(self):
        with self.assertRaises(KeyError):
            W._orig(self.il, rows_industry_only(self.keys))

    def test_env_record_gains_entry2_key(self):
        rec = S.env_record()
        self.assertIn("python", rec)
        d = rec["deviation_entry2"]
        self.assertEqual(d["wrapper"], "scripts/score_v1_28_entry2.py")
        self.assertEqual(len(d["wrapper_sha256"]), 64)
        self.assertEqual(d["entry"], "postlock/DEVIATIONS_continued_v1_28.md Entry 2")


if __name__ == "__main__":
    unittest.main()
