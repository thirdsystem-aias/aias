"""Synthetic tests for the v1.32 DRAFT r1 kit. No data, no network, no model call.

Run from the repository root:
    python3 -m unittest discover -s osf/methodology/v1_32/scripts/tests
"""
import hashlib
import itertools
import sys
import unittest
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent
ROOT = SCRIPTS.parents[3]
sys.path.insert(0, str(SCRIPTS))
import score_v1_32 as M  # noqa: E402  (imports v1.21's locked scorer; a failed import fails every test)
import dryrun_v1_32 as D  # noqa: E402


class TestPinsAndTies(unittest.TestCase):
    def test_v110_pin(self):
        data = (ROOT / "scripts/score_v1_10.py").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), M.V110_SHA256)

    def test_nine_decimal_step_ties_what_v110_splits(self):
        a, b = 0.3, 0.3 + 3e-11
        r12 = M.V.within_ranks(np.array([a, b, 0.9]), np.array(["c"] * 3), centre=False)
        self.assertNotEqual(r12[0], r12[1])
        r9 = M.V.within_ranks(M.round9([a, b, 0.9]), np.array(["c"] * 3), centre=False)
        self.assertEqual(r9[0], r9[1])

    def test_pooled_rho9_tie(self):
        g = np.array(["a"] * 5 + ["b"] * 5 + ["c"] * 5)
        x = np.array([1, 2, 3, 4, 5] * 3, float)
        y = x.copy()
        y[1] = y[0] + 3e-11
        self.assertLess(M.pooled_rho9(x, y, g)["rho"], float(M.V.pooled_within_rho(x, y, g)))


class TestFloorsAndBenchmark(unittest.TestCase):
    def test_floors(self):
        f = M.floors(["a"] * 7 + ["b"] * 7 + ["c"] * 6 + ["d"] * 3)
        self.assertEqual((f["entering"], f["n_pooled"], f["determinable"]), (["a", "b", "c"], 20, True))
        self.assertFalse(M.floors(["a"] * 10 + ["b"] * 10)["determinable"])

    def test_benchmark(self):
        self.assertAlmostEqual(M.benchmark(0.64, 0.81), 0.72, places=12)
        for bad in ((0.0, 0.8), (-0.2, 0.8), (0.7, None), (float("nan"), 0.7)):
            self.assertIsNone(M.benchmark(*bad))


class TestH20Gen(unittest.TestCase):
    def v(self, rho_g, rho_l=0.81, rho_n=0.64, pp=0.001, ps=0.001, det=(True, True, True), guard=False, ok=True):
        return M.h20_gen_verdict(rho_g, rho_l, rho_n, pp, ps, *det, guard=guard, precision_ok=ok)

    def test_cells(self):                           # rho_B = 0.72
        self.assertEqual(self.v(0.70)["verdict"], "CONFIRMED")
        self.assertEqual(self.v(0.55)["verdict"], "MARGINAL")
        self.assertEqual(self.v(0.70, ps=0.20)["reason"], "shuffle p 0.05 or more")
        self.assertEqual(self.v(0.40)["verdict"], "FALSIFIED")
        self.assertEqual(self.v(0.40, pp=0.30)["verdict"], "FALSIFIED")      # delta >= 0.25 decides first

    def test_b1_chance_path_is_undetermined(self):
        r = self.v(0.70, pp=0.20)                    # delta 0.02 but rho_G at chance level
        self.assertEqual(r["verdict"], "UNDETERMINED")
        self.assertTrue(r["reason"].startswith("rho_G not distinguishable"))
        self.assertEqual(self.v(0.55, pp=0.20)["verdict"], "UNDETERMINED")   # delta 0.17, chance level

    def test_boundaries_exact(self):                 # delta rounded to 9 decimals before comparing
        self.assertEqual(M.h20_gen_verdict(0.5, 0.6, 0.6, 0.001, 0.001, True, True, True)["verdict"], "CONFIRMED")
        self.assertEqual(M.h20_gen_verdict(0.35, 0.6, 0.6, 0.001, 0.001, True, True, True)["verdict"], "FALSIFIED")
        self.assertEqual(M.h20_gen_verdict(0.49, 0.6, 0.6, 0.001, 0.001, True, True, True)["verdict"], "MARGINAL")
        r = M.h20_gen_verdict(0.30, 0.30, 0.30, 0.001, 0.001, True, True, True)
        self.assertNotEqual(r["reason"], "benchmark below 0.30")

    def test_undetermined_paths(self):
        self.assertEqual(self.v(0.7, det=(True, False, True))["reason"], "floors")
        self.assertEqual(self.v(0.7, rho_l=-0.1)["reason"], "benchmark undefined")
        self.assertEqual(self.v(0.7, rho_l=0.2, rho_n=0.3)["reason"], "benchmark below 0.30")
        self.assertEqual(self.v(0.7, guard=True)["reason"], "noise guard")
        self.assertEqual(self.v(float("nan"))["verdict"], "UNDETERMINED")
        r = self.v(0.7, ok=False)
        self.assertEqual(r["verdict"], "UNDETERMINED")
        self.assertTrue(r["reason"].startswith("by design"))
        self.assertIsNotNone(r["delta_G"])          # the estimate is still reported

    def test_lenient_flag(self):
        self.assertIn("lenient_benchmark", self.v(0.85)["flags"])          # delta -0.13
        self.assertNotIn("lenient_benchmark", self.v(0.80)["flags"])       # delta -0.08


class TestGuardAndSecondaries(unittest.TestCase):
    def test_guard_reads_both_p_values(self):
        ok = {"determinable": True, "p_perm": 0.001, "p_shuffle": 0.001}
        self.assertFalse(M.noise_guard(ok, ok))
        self.assertTrue(M.noise_guard({**ok, "p_perm": 0.20}, ok))          # B1 (a): permutation p
        self.assertTrue(M.noise_guard(ok, {**ok, "p_shuffle": 0.30}))
        self.assertFalse(M.noise_guard({**ok, "determinable": False, "p_perm": 0.5}, ok))

    def test_stability_matches_v121(self):
        grid = [0.0, 0.29, 0.30, 0.31, 0.49, 0.50, 0.51, 0.9]
        ps = [0.001, 0.049, 0.05, 0.2]
        for rho, pp, sh, det in itertools.product(grid, ps, ps, (True, False)):
            self.assertEqual(M.stability_verdict(rho, pp, sh, det), M.T.stability_verdict(rho, pp, sh, det))

    def test_separability(self):
        self.assertEqual([M.separability_verdict(x, True) for x in (0.30, 0.40, 0.50)],
                         ["CONFIRMED", "MARGINAL", "FALSIFIED"])
        self.assertEqual(M.separability_verdict(0.1, False), "UNDETERMINED")

    def test_judge_run_flag(self):
        self.assertTrue(M.judge_run_flag({"t3": 0.85, "t4": 0.97}))
        self.assertFalse(M.judge_run_flag({"t3": 0.92, "t4": 0.90}))


class TestStudyMatrix(unittest.TestCase):
    def test_cases_in_order(self):
        sv = M.study_verdict
        self.assertEqual(sv("FAIL", False, [], [], "CONFIRMED")["verdict"], "NOT RUN")
        self.assertEqual(sv(None, False, [], [], "CONFIRMED")["verdict"], "NOT RUN")
        self.assertEqual(sv("MARGINAL", True, [], [], "MARGINAL")["verdict"], "MARGINAL")
        self.assertEqual(sv("PASS", False, ["JUDGE_FAIL"], [], "CONFIRMED")["case"], 2)
        self.assertEqual(sv("PASS", False, [], ["PG2"], "CONFIRMED")["case"], 3)
        for w in M.WORDS:
            self.assertEqual(sv("PASS", False, [], [], w)["verdict"], w)
        r = sv("PASS", False, [], [], "FALSIFIED", exploratory=True, flags=["judge_run_drift"])
        self.assertEqual((r["label"], r["flags"]), ("exploratory", ["judge_run_drift"]))
        with self.assertRaises(ValueError):
            sv("PASS", False, [], [], "VOID")

    def test_run_refuses(self):
        self.assertEqual(M.main(["--run"]), 2)


class TestPipelineOnSyntheticWaves(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.draws = M.Draws(perm=99, shuffle=39, boot=49)   # min shuffle p 1/40 < .05
        cls.same = D.synth(seed=7, gen_corr=1.0)
        cls.indep = D.synth(seed=8, gen_corr=0.0)

    def test_same_order_confirms_and_independent_falsifies(self):
        a = M.score_waves(self.same, self.draws, roles=("J1",))
        b = M.score_waves(self.indep, self.draws, roles=("J1",))
        self.assertEqual(a["study"]["verdict"], "CONFIRMED")
        self.assertEqual(b["study"]["verdict"], "FALSIFIED")

    def test_pair_test_is_deterministic(self):
        r1 = M.pair_test(self.same["t3"], self.same["t4"], "J1", 1, 2, self.draws)
        r2 = M.pair_test(self.same["t3"], self.same["t4"], "J1", 1, 2, self.draws)
        self.assertEqual((r1["rho"], r1["p_perm"], r1["p_shuffle"]), (r2["rho"], r2["p_perm"], r2["p_shuffle"]))

    def test_register_does_not_enter(self):
        """A constant added to every unit score of one answer changes no comparison (v1.21 section 1.4)."""
        c = self.same["t3"].comps("J1")[sorted(self.same["t3"].comps("J1"))[0]]
        w0 = c.win_matrix()
        u = c.u.copy()
        first = c.ans == 0
        u[first] = u[first] + 10.0
        self.assertTrue(np.array_equal(w0, c.win_matrix(u)))

    def test_not_run_short_circuits(self):
        self.assertEqual(M.score_waves(self.same, self.draws, gate="FAIL")["study"]["verdict"], "NOT RUN")


if __name__ == "__main__":
    unittest.main()
