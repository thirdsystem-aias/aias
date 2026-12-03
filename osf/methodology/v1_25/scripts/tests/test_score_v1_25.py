"""v1.25 r0 tests for score_v1_25.py: synthetic data only (no real audit file is read); offline; unittest."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import score_v1_25 as S  # noqa: E402


class TestV125(unittest.TestCase):
    def test_v113_import_hash_matches_lock_manifest(self):
        self.assertEqual(S.check_import(), S.V113_SCORER_SHA256)

    def test_verdict_bands(self):
        cases = [(0.80, 0.001, 60, "CONFIRMED"), (0.70, 0.04, 30, "CONFIRMED"), (0.70, 0.05, 30, "MARGINAL"),
                 (0.69, 0.001, 60, "MARGINAL"), (0.50, 0.001, 60, "MARGINAL"), (0.4999, 0.001, 60, "FALSIFIED"),
                 (-0.2, 0.9, 60, "FALSIFIED"), (0.95, 0.001, 29, "UNDETERMINED"), (None, None, 60, "UNDETERMINED")]
        for rho, p, n, exp in cases:
            with self.subTest(rho=rho, p=p, n=n):
                self.assertEqual(S.verdict(rho, p, n), exp)

    def test_identical_passes_give_rho_one_and_confirmed(self):
        p1, _ = S.synthetic_rows(1, 1.0)
        r = S.retest(p1, [dict(x) for x in p1], "SDRI", 125001, n_perm=500, n_boot=0)
        self.assertAlmostEqual(r["rho_w"], 1.0, places=12)
        self.assertEqual(r["verdict"], "CONFIRMED")

    def test_stable_world_confirmed_null_world_falsified(self):
        a1, a3 = S.synthetic_rows(11, 0.95)
        b1, b3 = S.synthetic_rows(12, 0.0)
        self.assertEqual(S.retest(a1, a3, "SDRI", 125001, 1000, 0)["verdict"], "CONFIRMED")
        self.assertEqual(S.retest(b1, b3, "SDRI", 125001, 1000, 0)["verdict"], "FALSIFIED")

    def test_thin_world_undetermined_and_small_category_dropped(self):
        p1, p3 = S.synthetic_rows(13, 0.95, n_per_cat=(6, 6, 6, 6, 4), unrated=0.0)
        r = S.retest(p1, p3, "SDRI", 125001, 200, 0)
        self.assertEqual(r["dropped_substrates"], {"v23": 4})
        self.assertEqual((r["n"], r["verdict"]), (24, "UNDETERMINED"))

    def test_unrated_and_phantom_rows_left_out(self):
        p1, p3 = S.synthetic_rows(14, 0.95, unrated=0.0)
        p1[0]["SDRI"] = ""
        p3[1]["phantom"] = "1"
        self.assertEqual(S.retest(p1, p3, "SDRI", 125001, 200, 0)["n"], len(p1) - 2)

    def test_coi_exclusion_by_name(self):
        p1, p3 = S.synthetic_rows(15, 0.95, unrated=0.0)
        for rows in (p1, p3):
            rows[0]["brand"] = "Denon"
            rows[1]["brand"] = "BMW"
        full = S.retest(p1, p3, "SDRI", 125001, 200, 0)
        coi = S.retest(p1, p3, "SDRI", 125001, 200, 0, S.COI_BRANDS)
        self.assertEqual(full["n"] - coi["n"], 2)

    def test_permutation_seeded_and_one_sided(self):
        p1, p3 = S.synthetic_rows(16, 0.6)
        a = S.retest(p1, p3, "SDRI", 125001, 500, 0)
        b = S.retest(p1, p3, "SDRI", 125001, 500, 0)
        self.assertEqual(a["p_one_sided"], b["p_one_sided"])
        neg = [dict(r, SDRI=str(100 - float(r["SDRI"])) if r["SDRI"] else "") for r in p3]
        self.assertGreater(S.retest(p1, neg, "SDRI", 125001, 500, 0)["p_one_sided"], 0.5)

    def test_d_change_by_hand(self):
        p1, p3 = S.synthetic_rows(17, 1.0, n_per_cat=(5,), unrated=0.0)
        p3 = [dict(r) for r in p3]
        p3[0]["i1"] = "1" if p1[0]["i1"] == "0" else "0"
        p3[1]["i7"] = "1" if p1[1]["i7"] == "0" else "0"
        d = S.d_change(p1, p3)
        self.assertEqual(d["units_in_both"], 5)
        self.assertEqual(d["indicator_flips"]["i1"]["flipped"], 1)
        self.assertEqual(d["indicator_flips"]["i7"]["flipped"], 1)
        self.assertEqual(d["site_set_changed"], {"n": 5, "changed": 1})
        self.assertEqual(d["kg_set_changed"], {"n": 5, "changed": 1})

    def test_stage1_refuses_before_lock_without_opening_inputs(self):
        opened = []
        with mock.patch.object(S, "tag_on_origin", lambda tag: False), \
                mock.patch.object(S, "read_rows", lambda p: opened.append(p) or []), \
                mock.patch.object(sys, "argv", ["x", "--stage", "1", "--pass1", "a.csv", "--pass3", "b.csv"]):
            with self.assertRaises(S.Refused):
                S.main()
        self.assertEqual(opened, [])

    def test_stage1_refuses_second_run(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "stage1"
            out.mkdir()
            (out / "v125_verdicts.json").write_text("{}")
            anchor = Path(d) / "anchor.json"
            anchor.write_text(json.dumps({"commit": "abc"}))
            with mock.patch.object(S, "tag_on_origin", lambda tag: True), mock.patch.object(S, "OUT_DIR", out), \
                    mock.patch.object(S, "ANCHOR", anchor), \
                    mock.patch.object(S.subprocess, "check_output", lambda *a, **k: "abc\n"):
                with self.assertRaisesRegex(S.Refused, "exactly once"):
                    S.guards()


if __name__ == "__main__":
    unittest.main()
