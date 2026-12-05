"""Synthetic tests for the v1.32 DRAFT r0 scorer stub. No data, no network, no model call.

Run from the repository root:
    python3 -m unittest discover -s osf/methodology/v1_32/scripts/tests
"""
import hashlib
import importlib.util
import itertools
import math
import sys
import unittest
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent
ROOT = SCRIPTS.parents[3]
sys.path.insert(0, str(SCRIPTS))
import score_v1_32 as M  # noqa: E402


def _load_v121():
    p = ROOT / "osf/methodology/v1_21/scripts/score_v1_21.py"
    spec = importlib.util.spec_from_file_location("score_v1_21_for_parity", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestPinsAndTies(unittest.TestCase):
    def test_v110_pin(self):
        data = (ROOT / "scripts/score_v1_10.py").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), M.V110_SHA256)

    def test_nine_decimal_step_ties_what_v110_splits(self):
        a, b = 0.3, 0.3 + 3e-11                    # differ below fit_bt's 1e-10 tolerance
        r12 = M.V.within_ranks(np.array([a, b, 0.9]), np.array(["c"] * 3), centre=False)
        self.assertNotEqual(r12[0], r12[1])        # v1.10's 12-decimal rounding keeps them apart
        r9 = M.V.within_ranks(M.round9([a, b, 0.9]), np.array(["c"] * 3), centre=False)
        self.assertEqual(r9[0], r9[1])             # the 9-decimal step ties them

    def test_v110_already_ties_float_noise(self):
        r = M.V.within_ranks(np.array([0.1 + 0.2, 0.3, 0.9]), np.array(["c"] * 3), centre=False)
        self.assertEqual(r[0], r[1])

    def test_pooled_rho9_changes_rho_only_through_ties(self):
        g = np.array(["a"] * 5 + ["b"] * 5 + ["c"] * 5)
        x = np.array([1, 2, 3, 4, 5] * 3, float)
        y = x.copy()
        y[1] = y[0] + 3e-11                        # a tie in exact arithmetic that v1.10 would split
        r9 = M.pooled_rho9(x, y, g)
        plain = float(M.V.pooled_within_rho(x, y, g))
        self.assertTrue(r9["determinable"] is False)   # 15 units < 20 pooled
        self.assertLess(r9["rho"], plain)          # the tie lowers the agreement slightly
        self.assertAlmostEqual(plain, 1.0, places=12)


class TestFloors(unittest.TestCase):
    def test_floor_rules(self):
        g = ["a"] * 7 + ["b"] * 7 + ["c"] * 6 + ["d"] * 3
        f = M.floors(g)
        self.assertEqual(f["entering"], ["a", "b", "c"])
        self.assertEqual(f["n_pooled"], 20)
        self.assertTrue(f["determinable"])
        self.assertFalse(M.floors(["a"] * 10 + ["b"] * 10)["determinable"])   # two categories
        self.assertFalse(M.floors(["a"] * 6 + ["b"] * 6 + ["c"] * 6)["determinable"])  # 18 units


class TestBenchmark(unittest.TestCase):
    def test_geometric_mean(self):
        self.assertAlmostEqual(M.benchmark(0.64, 0.81), 0.72, places=12)

    def test_undefined(self):
        self.assertIsNone(M.benchmark(0.0, 0.8))
        self.assertIsNone(M.benchmark(-0.2, 0.8))
        self.assertIsNone(M.benchmark(0.7, None))
        self.assertIsNone(M.benchmark(float("nan"), 0.7))


class TestH20Gen(unittest.TestCase):
    def v(self, rho_g, rho_l=0.81, rho_n=0.64, pp=0.001, ps=0.001, det=(True, True, True), guard=False):
        return M.h20_gen_verdict(rho_g, rho_l, rho_n, pp, ps, *det, guard=guard)

    def test_cells(self):
        # rho_B = sqrt(0.81 * 0.64) = 0.72
        self.assertEqual(self.v(0.70)["verdict"], "CONFIRMED")          # delta 0.02
        self.assertEqual(self.v(0.55)["verdict"], "MARGINAL")           # delta 0.17
        self.assertEqual(self.v(0.40)["verdict"], "FALSIFIED")          # delta 0.32
        self.assertEqual(self.v(0.70, pp=0.20)["verdict"], "FALSIFIED")  # permutation p
        self.assertEqual(self.v(0.70, ps=0.20)["verdict"], "MARGINAL")  # beats nothing beyond composition
        self.assertEqual(self.v(0.80)["verdict"], "CONFIRMED")          # rho_G above the benchmark

    def test_boundaries(self):
        r = M.h20_gen_verdict(0.5, 0.6, 0.6, 0.001, 0.001, True, True, True)  # rho_B 0.6, delta 0.10
        self.assertAlmostEqual(r["delta_G"], 0.10, places=12)
        self.assertEqual(r["verdict"], "CONFIRMED" if r["delta_G"] <= 0.10 else "MARGINAL")
        r = M.h20_gen_verdict(0.35, 0.6, 0.6, 0.001, 0.001, True, True, True)  # delta 0.25
        self.assertEqual(r["verdict"], "FALSIFIED" if r["delta_G"] >= 0.25 else "MARGINAL")
        r = M.h20_gen_verdict(0.30, 0.30, 0.30, 0.001, 0.001, True, True, True)  # rho_B exactly 0.30
        self.assertNotEqual(r["reason"], "benchmark below 0.30")

    def test_undetermined(self):
        self.assertEqual(self.v(0.7, det=(True, False, True))["reason"], "floors")
        self.assertEqual(self.v(0.7, rho_l=-0.1)["reason"], "benchmark undefined")
        self.assertEqual(self.v(0.7, rho_l=0.2, rho_n=0.3)["reason"], "benchmark below 0.30")
        self.assertEqual(self.v(0.7, guard=True)["reason"], "noise guard")
        self.assertEqual(self.v(float("nan"))["verdict"], "UNDETERMINED")


class TestSecondaryRules(unittest.TestCase):
    def test_stability_matches_v121(self):
        try:
            v121 = _load_v121()
        except Exception as e:  # pragma: no cover
            self.skipTest(f"v1.21 scorer not importable here: {e}")
        grid = [0.0, 0.29, 0.30, 0.31, 0.49, 0.50, 0.51, 0.9]
        ps = [0.001, 0.049, 0.05, 0.2]
        for rho, pp, sh, det in itertools.product(grid, ps, ps, (True, False)):
            self.assertEqual(M.stability_verdict(rho, pp, sh, det),
                             v121.stability_verdict(rho, pp, sh, det), (rho, pp, sh, det))

    def test_separability(self):
        self.assertEqual(M.separability_verdict(0.30, True), "CONFIRMED")
        self.assertEqual(M.separability_verdict(0.40, True), "MARGINAL")
        self.assertEqual(M.separability_verdict(0.50, True), "FALSIFIED")
        self.assertEqual(M.separability_verdict(0.10, False), "UNDETERMINED")

    def test_noise_guard(self):
        ok = {"verdict": "CONFIRMED", "p_shuffle": 0.001}
        self.assertFalse(M.noise_guard(ok, ok))
        self.assertTrue(M.noise_guard({"verdict": "FALSIFIED", "p_shuffle": 0.30}, ok))
        self.assertFalse(M.noise_guard({"verdict": "FALSIFIED", "p_shuffle": 0.001}, ok))  # low rho only


class TestStudyMatrix(unittest.TestCase):
    def test_cases_in_order(self):
        sv = M.study_verdict
        self.assertEqual(sv("FAIL", False, [], [], "CONFIRMED")["verdict"], "NOT RUN")
        self.assertEqual(sv("MARGINAL", False, [], [], "CONFIRMED")["verdict"], "NOT RUN")
        self.assertEqual(sv(None, False, [], [], "CONFIRMED")["verdict"], "NOT RUN")
        self.assertEqual(sv("MARGINAL", True, [], [], "MARGINAL")["verdict"], "MARGINAL")
        self.assertEqual(sv("PASS", False, ["JUDGE_FAIL t4 v0.20 J2"], [], "CONFIRMED")["case"], 2)
        self.assertEqual(sv("PASS", False, [], ["PG2"], "CONFIRMED")["case"], 3)
        for w in M.WORDS:
            r = sv("PASS", False, [], [], w)
            self.assertEqual((r["verdict"], r["case"], r["label"]), (w, 4, None))
        self.assertEqual(sv("PASS", False, [], [], "FALSIFIED", exploratory=True)["label"], "exploratory")
        with self.assertRaises(ValueError):
            sv("PASS", False, [], [], "VOID")

    def test_run_refuses(self):
        self.assertEqual(M.main(["--run"]), 2)


if __name__ == "__main__":
    unittest.main()
