"""v1.33 kit tests: H24_Lean_CrossQuestion's folds (crossq_v1_33.py), on synthetic waves with hand-worked outcomes
and an independent small implementation of the pooled within-category rank correlation and of the permutation.

Run from the repository root:
    python3 -m unittest discover -s osf/methodology/v1_33/scripts/tests -p 'test_*.py'
"""
import math
import sys
import unittest
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import crossq_v1_33 as X  # noqa: E402
import fixtures_v1_33 as F  # noqa: E402
import score_v1_33 as M  # noqa: E402

CMAP = M.load_channel_map()
VAL = {0: -2, 1: -1, 2: 1, 3: 2}            # strict order of four brands -> valences


def indep_rho_w(x, y, g):
    """Independent pooled within-category rank correlation: 9-decimal rounding, scipy average ranks within category
    centred on the category's mean rank, Pearson over the pooled units."""
    x, y, g = np.round(np.asarray(x, float), 9), np.round(np.asarray(y, float), 9), np.asarray(g)
    rx, ry = np.empty(len(x)), np.empty(len(y))
    for c in np.unique(g):
        i = np.where(g == c)[0]
        rx[i] = rankdata(x[i]) - (len(i) + 1) / 2
        ry[i] = rankdata(y[i]) - (len(i) + 1) / 2
    return float(np.corrcoef(rx, ry)[0, 1])


def ordered_world(order_of, cats=F.CATS, skip=None):
    """Every answer names all four brands B0..B3 with valences by a strict order: order_of(cat, ch, fold) is a list
    of brand indices from coolest to warmest. Both waves share the design (answer ids repeat across waves)."""
    def valence(rng, wave, cat, frame, ch, brand):
        f = M.fold_of(CMAP, cat, frame)
        return VAL[order_of(cat, ch, f).index(int(brand[1:]))]
    waves = {}
    for wn, seed in (("t4", 1), ("t5", 2)):
        rows, units = F.make_wave(seed, wn, valence, n_brands=4, per_answer=4, cats=cats, skip=skip)
        ach = {r["answer_id"]: M.channel_of(CMAP, r["category"], r["answer_id"].split("|")[1]) for r in rows}
        afr = {r["answer_id"]: r["answer_id"].split("|")[1] for r in rows}
        waves[wn] = (rows, ach, afr)
    return ({w: v[0] for w, v in waves.items()}, {w: v[2] for w, v in waves.items()},
            {w: v[1] for w, v in waves.items()})


rng = np.random.default_rng(1330)
A = {(c, ch): list(rng.permutation(4)) for c in F.CATS for ch in M.CHANNELS}


class Parts(unittest.TestCase):
    def test_partition(self):
        rows, afr, ach = ordered_world(lambda c, ch, f: A[(c, ch)])
        n = sum(len(v) for v in rows.values())
        for f in X.FOLDS:
            ri, _ = X.part_rows(rows, afr, ach, CMAP, f, "in")
            ro, _ = X.part_rows(rows, afr, ach, CMAP, f, "out")
            self.assertEqual(len(ri) + len(ro), n)
            self.assertTrue(all(r["answer_id"].split("|", 1)[0] in ("t4", "t5") for r in ri + ro))
            frames = {r["answer_id"].split("|")[2] for r in ri}
            self.assertEqual(frames, {fr for c in CMAP for fr, ch in CMAP[c].items()
                                      if M.fold_of(CMAP, c, fr) == f})
            per_cat_ch = {}
            for r in ri:
                k = (r["category"], M.channel_of(CMAP, r["category"], r["answer_id"].split("|")[2]))
                per_cat_ch.setdefault(k, set()).add(r["answer_id"])
            self.assertTrue(all(len(v) == 18 for v in per_cat_ch.values()))   # 9 answers x 2 waves


class HandWorked(unittest.TestCase):
    def test_same_orders_everywhere_give_rho_one(self):
        rows, afr, ach = ordered_world(lambda c, ch, f: A[(c, ch)])
        res = X.r_x(rows, afr, ach, CMAP, 1.0, 1.0, n_draws=99)
        for fs in res["folds"]:
            self.assertEqual(fs["n"], 20)
            self.assertTrue(fs["enters"])
            self.assertAlmostEqual(fs["rho"], 1.0, places=12)
        self.assertAlmostEqual(res["R_X"], 1.0, places=12)
        self.assertEqual(res["verdict"], "CONFIRMED")

    def test_reversed_fold_one_gives_minus_one_and_tied_folds_do_not_enter(self):
        # fold 1 questions follow A; folds 2 and 3 follow A reversed. Fold 1: in = A, out = reverse(A), so
        # L_out = -L_in and rho_1 = -1. Folds 2 and 3: their out part pools A and reverse(A), every pair wins
        # equally often, all strengths tie, the out lean is constant, rho is undefined and the fold doesn't enter.
        rows, afr, ach = ordered_world(lambda c, ch, f: A[(c, ch)] if f == 1 else A[(c, ch)][::-1])
        res = X.r_x(rows, afr, ach, CMAP, 1.0, 1.0, n_draws=99)
        f1, f2, f3 = res["folds"]
        self.assertAlmostEqual(f1["rho"], -1.0, places=12)
        self.assertTrue(f1["enters"])
        self.assertFalse(f2["enters"])
        self.assertFalse(f3["enters"])
        self.assertTrue(math.isnan(f2["rho"]) and math.isnan(f3["rho"]))
        self.assertEqual(res["folds_entering"], [1])
        self.assertEqual(res["verdict"], "UNDETERMINED")
        self.assertTrue(math.isnan(res["p"]))

    def test_rho_matches_independent_implementation(self):
        f_in = {(c, ch): list(rng.permutation(4)) for c in F.CATS for ch in M.CHANNELS}
        rows, afr, ach = ordered_world(lambda c, ch, f: f_in[(c, ch)] if f == 1 else A[(c, ch)])
        fs = X.fold_stats(rows, afr, ach, CMAP, 1, 1.0, 1.0)
        # independent leans: in part follows f_in, out part follows A (folds 2 and 3 agree); ranks by design
        g, Li, Lo = [], [], []
        for c in F.CATS:
            for b in range(4):
                g.append(c)
                Li.append(f_in[(c, "C")].index(b) - f_in[(c, "Q")].index(b))
                Lo.append(A[(c, "C")].index(b) - A[(c, "Q")].index(b))
        self.assertAlmostEqual(fs["rho"], indep_rho_w(Li, Lo, g), places=12)


class Permutation(unittest.TestCase):
    def test_p_matches_independent_loop(self):
        valence, _ = F.valence_fn_random(5, 6)
        waves = {}
        for wn, seed in (("t4", 11), ("t5", 12)):
            rows, _ = F.make_wave(seed, wn, valence, n_brands=6, per_answer=5)
            waves[wn] = rows
        afr = {w: {r["answer_id"]: r["answer_id"].split("|")[1] for r in v} for w, v in waves.items()}
        ach = {w: {a: M.channel_of(CMAP, a.split("|")[0], fr) for a, fr in m.items()} for w, m in afr.items()}
        res = X.r_x(waves, afr, ach, CMAP, 1.1, 0.95, n_draws=199, seed=133002)
        self.assertGreaterEqual(len(res["folds_entering"]), 2)
        folds = [X.fold_stats(waves, afr, ach, CMAP, f, 1.1, 0.95) for f in res["folds_entering"]]
        R = float(np.mean([indep_rho_w(fs["_L_in"], fs["_L_out"], fs["_g"]) for fs in folds]))
        self.assertAlmostEqual(R, res["R_X"], places=12)
        g_rng = np.random.default_rng(133002)
        hits = 0
        for _ in range(199):
            vals = []
            for fs in folds:
                g = np.asarray(fs["_g"])
                y = np.asarray(fs["_L_out"], float).copy()
                for c in sorted(set(fs["_g"])):
                    i = np.where(g == c)[0]
                    y[i] = y[i][g_rng.permutation(len(i))]
                vals.append(indep_rho_w(fs["_L_in"], y, fs["_g"]))
            hits += np.mean(vals) >= R - 1e-12
        self.assertEqual(res["p"], (hits + 1) / 200)
        self.assertEqual(res["verdict"], M.crossq_verdict(res["R_X"], res["p"], len(res["folds_entering"])))


class EdgeCases(unittest.TestCase):
    def test_empty_channel_drops_a_category_and_the_fold(self):
        # v0.23's culture question of fold 1 (CC-1) has no answers: in fold 1's in part v0.23 has no culture
        # strength, so v0.23 leaves U_1 (16 units in 4 categories, under the 20-unit floor) and fold 1 can't enter.
        skip = lambda c, fr, ch: c == "v0.23" and fr == "CC-1"   # noqa: E731
        rows, afr, ach = ordered_world(lambda c, ch, f: A[(c, ch)], skip=skip)
        res = X.r_x(rows, afr, ach, CMAP, 1.0, 1.0, n_draws=19)
        f1 = res["folds"][0]
        self.assertEqual(f1["n"], 16)
        self.assertNotIn("v0.23", f1["units_per_category"])
        self.assertFalse(f1["enters"])
        self.assertEqual(res["folds_entering"], [2, 3])

    def test_fewer_than_three_categories_is_undetermined(self):
        rows, afr, ach = ordered_world(lambda c, ch, f: A[(c, ch)], cats=F.CATS[:2])
        res = X.r_x(rows, afr, ach, CMAP, 1.0, 1.0, n_draws=19)
        self.assertEqual(res["folds_entering"], [])
        self.assertEqual(res["verdict"], "UNDETERMINED")
        self.assertTrue(math.isnan(res["R_X"]))

    def test_ties_within_a_category(self):
        # every valence in v0.19 equal: all its strengths tie, its leans are 0, the fold still computes over the
        # other categories' ranks (a constant block adds no rank information) and nothing crashes.
        def order_of(c, ch, f):
            return A[(c, ch)]
        rows, afr, ach = ordered_world(order_of)
        for w in rows:
            for r in rows[w]:
                if r["category"] == "v0.19":
                    r["J1"] = F.view(0)
        fs = X.fold_stats(rows, afr, ach, CMAP, 1, 1.0, 1.0)
        L_in = np.asarray(fs["_L_in"])[np.asarray(fs["_g"]) == "v0.19"]
        self.assertTrue(np.allclose(L_in, 0.0))
        self.assertTrue(math.isfinite(fs["rho"]))


if __name__ == "__main__":
    unittest.main()
