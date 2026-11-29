"""Tests for descriptives_exploratory_v0_46_entry10.py (DEVIATIONS Entry 10; post-scoring, descriptive/exploratory,
no model calls). Synthetic inputs only; the real files are not read."""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import descriptives_exploratory_v0_46_entry10 as E  # noqa: E402
import score_v0_46 as S  # noqa: E402


def toy_list(seed=7, n_calls=60, L=10):
    rng = np.random.default_rng(seed)
    units = [f"u{i}" for i in range(L)]
    out = []
    for i in range(n_calls):
        order = list(rng.permutation(units))
        chosen = order[int(rng.integers(0, L))] if i % 3 else order[0]
        out.append(("skincare" if i % 2 else "cars", chosen, f"m{i % 3}", "NVQ"[i % 3], order))
    return out


class TestEntry10(unittest.TestCase):
    def test_rho_undefined_for_constant(self):
        self.assertIsNone(E.rho([1, 1, 1, 1], [1, 2, 3, 4]))
        self.assertIsNone(E.rho([1, 2], [2, 1]))
        self.assertAlmostEqual(E.rho([1, 2, 3, 4], [10, 20, 30, 40]), 1.0)

    def test_position_point_estimates_equal_scorer(self):
        lv = toy_list()
        ref = S.h5_test(lv, n_rand=10, n_boot=0)
        got = E.h5_position_intervals(lv, 200)
        self.assertAlmostEqual(got["PR1"], ref["PR1"], places=12)
        for k, v in ref["tercile_shares"].items():
            self.assertAlmostEqual(got["tercile_shares"][k], v, places=12)
            lo, hi = got["tercile_ci90"][k]
            self.assertLessEqual(lo, hi)
        self.assertAlmostEqual(sum(got["tercile_shares"].values()), 1.0, places=12)

    def test_tercile_boundaries(self):
        self.assertEqual([E.tercile(q, 9) for q in range(1, 10)], [0, 0, 0, 1, 1, 1, 2, 2, 2])
        self.assertEqual(E.tercile(22, 22), 2)

    def test_boot_clogit_point_and_determinism(self):
        lv = [(c, b, m, o) for c, b, m, _br, o in toy_list(n_calls=90)]
        feats = {c: {f"u{i}": [float(i)] for i in range(10)} for c in ("skincare", "cars")}
        X, mask, y = S._design([(c, b, o) for c, b, _m, o in lv], feats)
        st = [(c, m) for c, _b, m, _o in lv]
        a = E.boot_clogit(X, mask, y, st, 0, 100)
        b = E.boot_clogit(X, mask, y, st, 0, 100)
        beta, _se, _cv = S.clogit_fit(X, mask, y)
        self.assertAlmostEqual(a["coef"], float(beta[0]), places=12)
        self.assertEqual(a, b)
        self.assertLessEqual(a["coef_ci90"][0], a["coef_ci90"][1])


if __name__ == "__main__":
    unittest.main()
