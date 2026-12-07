"""Tests for v49_rules.py (synthetic data only). Run: python3 -m unittest test_v49_rules  (from this directory)."""
import unittest
import numpy as np
from scipy.stats import spearmanr

import v49_rules as R

CAT = np.array([0] * 10 + [1] * 25)


def synth(tau, r_x, seed, lam=0.8):
    rng = np.random.default_rng(seed)
    n = len(CAT)
    zp = rng.standard_normal(n)
    zx = tau * zp + np.sqrt(1 - tau ** 2) * rng.standard_normal(n)
    pm = np.sqrt(lam) * zp[:, None] + np.sqrt(1 - lam) * rng.standard_normal((n, 3))
    x = np.sqrt(r_x) * zx + np.sqrt(1 - r_x) * rng.standard_normal(n)
    return pm, x


class Rules(unittest.TestCase):
    def test_centred_ranks_within_category(self):
        x = np.array([5.0, 1.0, 3.0, 10.0, 30.0, 20.0])
        c = np.array([0, 0, 0, 1, 1, 1])
        self.assertEqual(R.centred_ranks(x, c).tolist(), [1, -1, 0, -1, 1, 0])

    def test_ties_average(self):
        x = np.array([1.0, 1.0, 2.0])
        self.assertEqual(R.centred_ranks(x, np.zeros(3)).tolist(), [-0.5, -0.5, 1.0])

    def test_rho_w_perfect_and_reversed(self):
        x = np.arange(35.0)
        self.assertAlmostEqual(float(R.rho_w(x, x * 2 + 1, CAT)), 1.0)
        self.assertAlmostEqual(float(R.rho_w(x, -x, CAT)), -1.0)

    def test_rho_w_matches_spearman_in_one_category(self):
        rng = np.random.default_rng(1)
        a, b = rng.random(20), rng.random(20)
        self.assertAlmostEqual(float(R.rho_w(a, b, np.zeros(20))), spearmanr(a, b)[0], places=10)

    def test_pooling_removes_category_offsets(self):
        rng = np.random.default_rng(2)
        a = rng.random(35)
        shifted = a + 100.0 * CAT      # a category offset must not matter
        self.assertAlmostEqual(float(R.rho_w(a, a, CAT)), float(R.rho_w(shifted, a, CAT)))

    def test_alpha_identical_items_is_one_and_independent_items_is_low(self):
        rng = np.random.default_rng(3)
        v = rng.random(35)
        self.assertAlmostEqual(float(R.cronbach_alpha(np.column_stack([v, v, v]), CAT)), 1.0)
        # independent items: alpha is centred near 0 with a wide spread, so test the mean over many seeds
        a = [float(R.cronbach_alpha(np.random.default_rng(s).random((35, 3)), CAT)) for s in range(100)]
        self.assertLess(abs(np.mean(a)), 0.15)

    def test_alpha_matches_hand_formula(self):
        rng = np.random.default_rng(4)
        pm = rng.random((35, 3))
        rk = np.column_stack([R.centred_ranks(pm[:, j], CAT) for j in range(3)])
        expect = 1.5 * (1 - rk.var(0, ddof=1).sum() / rk.sum(1).var(ddof=1))
        self.assertAlmostEqual(float(R.cronbach_alpha(pm, CAT)), float(expect), places=12)

    def test_batched_equals_single(self):
        rng = np.random.default_rng(5)
        pm = rng.random((4, 35, 3))
        batched = R.cronbach_alpha(pm, CAT)
        for b in range(4):
            self.assertAlmostEqual(float(batched[b]), float(R.cronbach_alpha(pm[b], CAT)), places=12)

    def test_rho_star_formula_and_nan(self):
        self.assertAlmostEqual(float(R.rho_star(0.6, 0.9, 0.9)), 0.6 / 0.9)
        self.assertTrue(np.isnan(float(R.rho_star(0.6, -0.1, 0.9))))

    def test_bootstrap_is_seeded_and_within_category(self):
        pm, x = synth(0.6, 0.95, 7)
        b1 = R.bootstrap(pm, x, CAT, 0.95, 200, np.random.default_rng(11))
        b2 = R.bootstrap(pm, x, CAT, 0.95, 200, np.random.default_rng(11))
        self.assertTrue(np.array_equal(b1["rho_star"], b2["rho_star"], equal_nan=True))
        self.assertEqual(len(b1["rho_star"]), 200)

    def test_verdict_redundant_data_is_not_confirmed(self):
        pm, x = synth(1.0, 0.95, 21)
        b = R.bootstrap(pm, x, CAT, 0.95, 400, np.random.default_rng(1))
        v, _ = R.verdict_disc(pm, x, CAT, 0.95, b)
        self.assertNotEqual(v, "CONFIRMED")

    def test_verdict_unrelated_data_is_confirmed_or_marginal_never_falsified(self):
        pm, x = synth(0.0, 0.95, 22)
        b = R.bootstrap(pm, x, CAT, 0.95, 400, np.random.default_rng(1))
        v, d = R.verdict_disc(pm, x, CAT, 0.95, b)
        self.assertIn(v, ("CONFIRMED", "MARGINAL"))

    def test_gates_give_undetermined(self):
        pm, x = synth(0.5, 0.95, 23)
        b = R.bootstrap(pm, x, CAT, 0.95, 100, np.random.default_rng(1))
        self.assertEqual(R.verdict_disc(pm, x, CAT, 0.60, b)[0], "UNDETERMINED")   # r_x below G3
        rng = np.random.default_rng(9)
        noisy = rng.random((35, 3))                                                  # alpha below G4
        self.assertEqual(R.verdict_disc(noisy, x, CAT, 0.95, b)[0], "UNDETERMINED")

    def test_symmetry_bound_applies_to_both_directions(self):
        # a synthetic bootstrap object: interval fully above the bound is FALSIFIED, fully below is CONFIRMED
        pm, x = synth(0.5, 0.95, 24)
        n = 1000
        hi_boot = {"rho_star": np.linspace(0.90, 1.05, n), "gap": np.linspace(0.1, 0.3, n)}
        lo_boot = {"rho_star": np.linspace(0.30, 0.80, n), "gap": np.linspace(0.1, 0.3, n)}
        mid_boot = {"rho_star": np.linspace(0.60, 1.00, n), "gap": np.linspace(0.1, 0.3, n)}
        self.assertEqual(R.verdict_disc(pm, x, CAT, 0.95, hi_boot)[0], "FALSIFIED")
        self.assertEqual(R.verdict_disc(pm, x, CAT, 0.95, lo_boot)[0], "CONFIRMED")
        self.assertEqual(R.verdict_disc(pm, x, CAT, 0.95, mid_boot)[0], "MARGINAL")

    def test_cf_reversed_needs_interval_below_zero(self):
        pm, x = synth(0.5, 0.95, 25)
        n = 1000
        base = np.linspace(0.30, 0.80, n)
        reversed_boot = {"rho_star": base, "gap": np.linspace(-0.4, -0.1, n)}
        straddle_boot = {"rho_star": base, "gap": np.linspace(-0.1, 0.3, n)}
        self.assertEqual(R.verdict_disc(pm, x, CAT, 0.95, reversed_boot)[0], "FALSIFIED")
        # point gap of the data decides CONFIRMED vs MARGINAL when the interval straddles zero
        self.assertIn(R.verdict_disc(pm, x, CAT, 0.95, straddle_boot)[0], ("CONFIRMED", "MARGINAL"))

    def test_unusable_resamples_give_undetermined(self):
        pm, x = synth(0.5, 0.95, 26)
        n = 1000
        rs = np.linspace(0.3, 0.8, n)
        rs[:50] = np.nan
        self.assertEqual(R.verdict_disc(pm, x, CAT, 0.95, {"rho_star": rs, "gap": np.linspace(0.1, 0.3, n)})[0],
                         "UNDETERMINED")

    def test_joint_r2(self):
        rng = np.random.default_rng(8)
        size = rng.random(35)
        pm = np.column_stack([size, size, size])
        r2, r2a = R.joint_r2(pm, [size], CAT)
        self.assertAlmostEqual(r2, 1.0)
        self.assertAlmostEqual(r2a, 1.0)
        r2n, _ = R.joint_r2(pm, [rng.random(35)], CAT)
        self.assertLess(r2n, 0.3)


if __name__ == "__main__":
    unittest.main()
