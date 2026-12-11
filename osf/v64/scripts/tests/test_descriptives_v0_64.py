"""Unit tests for descriptives_v0_64.py on a tiny synthetic fixture (Delta_b percentile logic, floor share).
Run: python3 -m unittest osf/v64/scripts/tests/test_descriptives_v0_64.py"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import descriptives_v0_64 as D   # noqa: E402


class TestPercentiles(unittest.TestCase):
    def test_average_ranks_within_substrate(self):
        pi = {("s1", "a"): 0.0, ("s1", "b"): 0.0, ("s1", "c"): 0.5, ("s1", "d"): 1.0, ("s2", "x"): 0.2, ("s2", "y"): 0.1}
        u = D.percentiles_by_substrate(pi)
        # s1: ranks 1.5, 1.5, 3, 4 over n = 4 -> (r - 0.5) / 4
        self.assertAlmostEqual(u[("s1", "a")], 0.25)
        self.assertAlmostEqual(u[("s1", "b")], 0.25)
        self.assertAlmostEqual(u[("s1", "c")], 0.625)
        self.assertAlmostEqual(u[("s1", "d")], 0.875)
        self.assertAlmostEqual(u[("s2", "y")], 0.25)
        self.assertAlmostEqual(u[("s2", "x")], 0.75)

    def test_nan_left_out(self):
        u = D.percentiles_by_substrate({("s", "a"): float("nan"), ("s", "b"): 0.1, ("s", "c"): 0.2})
        self.assertNotIn(("s", "a"), u)
        self.assertAlmostEqual(u[("s", "b")], 0.25)


class TestFloor(unittest.TestCase):
    def test_floor_share(self):
        # pi * 6 = mean k per run: 0.1*6 = 0.6 (<1), 1/6*6 = 1 (not below), 0.5*6 = 3, 0 (<1); nan ignored
        pi = {("s", "a"): 0.1, ("s", "b"): 1 / 6, ("s", "c"): 0.5, ("s", "d"): 0.0, ("s", "e"): float("nan")}
        share, below, n = D.floor_share(pi)
        self.assertEqual((below, n), (2, 4))
        self.assertAlmostEqual(share, 0.5)

    def test_boundary(self):
        self.assertFalse(D.below_floor(1 / 6))
        self.assertTrue(D.below_floor(1 / 6 - 1e-9))


class TestDeltaLists(unittest.TestCase):
    def setUp(self):
        # one substrate of four brands; M and the panel order them differently
        self.pm = {("v0.19", "A"): 0.5, ("v0.19", "B"): 0.0, ("v0.19", "C"): 0.1, ("v0.19", "Denon"): 0.3}
        self.pp = {("v0.19", "A"): 0.05, ("v0.19", "B"): 0.6, ("v0.19", "C"): 0.4, ("v0.19", "Denon"): 0.0}

    def test_lists(self):
        r = D.delta_lists(self.pm, self.pp, top=10, flagged=D.DECLARED_GROUP)
        # u_M: B .125, C .375, Denon .625, A .875 ; u_N3: Denon .125, A .375, C .625, B .875
        pos = [(x["unit"], round(x["delta"], 6)) for x in r["positive_panel_rarely_names"]]
        # panel rarely names (pi*6 < 1): A (0.3), Denon (0) ; deltas A +0.5, Denon +0.5 -> tie, ordered by brand
        self.assertEqual(pos, [("A", 0.5), ("Denon", 0.5)])
        self.assertTrue([x for x in r["positive_panel_rarely_names"] if x["unit"] == "Denon"][0]["declared_group"])
        neg = [(x["unit"], round(x["delta"], 6)) for x in r["negative_M_rarely_names"]]
        # M rarely names: B (0), C (0.6) ; deltas B -0.75, C -0.25
        self.assertEqual(neg, [("B", -0.75), ("C", -0.25)])
        self.assertEqual(r["positive_meta"]["rarely_named"], 2)

    def test_top_and_ties(self):
        r = D.delta_lists(self.pm, self.pp, top=1)
        self.assertEqual(len(r["positive_panel_rarely_names"]), 1)
        self.assertEqual(r["positive_meta"]["further_ties_at_cut"], 1)

    def test_sign_filter(self):
        # a brand rarely named by the panel but with Delta <= 0 is not listed among the positives
        pm = {("s", "a"): 0.0, ("s", "b"): 0.5}
        pp = {("s", "a"): 0.0, ("s", "b"): 0.1}
        r = D.delta_lists(pm, pp)
        self.assertEqual(r["positive_panel_rarely_names"], [])
        self.assertEqual(r["positive_meta"]["rarely_named"], 2)


if __name__ == "__main__":
    unittest.main()
