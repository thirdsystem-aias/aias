"""v1.33 DRAFT r1: tests of the scorer kit on synthetic data only (no real judgement, TONE or Presence value).

Run from the repository root:
    python3 -m unittest osf/methodology/v1_33/scripts/tests/test_v1_33.py -v
"""
import math
import sys
import unittest
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import score_v1_33 as M  # noqa: E402

from synthetic_v1_33 import CATS, brand_params, synthetic_wave  # noqa: E402


class ChannelMap(unittest.TestCase):
    def test_map(self):
        m = M.load_channel_map()
        self.assertEqual(sorted(m), CATS)
        self.assertEqual(M.channel_of(m, "v0.19", "q4_famous"), "C")
        self.assertEqual(M.channel_of(m, "v0.23", "EA-2"), "Q")
        self.assertEqual(M.fold_of(m, "v0.20", "q5"), 2)
        self.assertEqual(M.fold_of(m, "v0.23", "EA-3"), 3)
        self.assertEqual(M.fold_of(m, "v0.23", "CC-1"), 1)
        with self.assertRaises(M.Halt):
            M.channel_of(m, "v0.20", "q7")


class RanksAndLean(unittest.TestCase):
    def test_nine_decimal_ties(self):
        r = M.centred_ranks([1.0, 1.0 + 1e-11, 2.0], ["a", "a", "a"])
        self.assertEqual(r[0], r[1])
        self.assertLess(r[0], r[2])

    def test_uniform_shift_in_one_channel_leaves_leans(self):
        rng = np.random.default_rng(1)
        tq, tc = rng.standard_normal(12), rng.standard_normal(12)
        g = ["x"] * 6 + ["y"] * 6
        np.testing.assert_array_equal(M.leans(tq, tc, g), M.leans(tq, tc + 3.7, g))

    def test_lean_sign(self):
        tq = [0.0, 1.0, 2.0, 3.0]
        tc = [3.0, 2.0, 1.0, 0.0]
        L = M.leans(tq, tc, ["a"] * 4)
        self.assertEqual(int(np.argmax(L)), 0)
        self.assertEqual(int(np.argmin(L)), 3)


class Verdicts(unittest.TestCase):
    def test_lean_replication(self):
        f = M.lean_replication_verdict
        self.assertEqual(f(0.35, 0.01, 0.01, 0.6, 0.6, True), "CONFIRMED")
        self.assertEqual(f(0.15, 0.01, 0.01, 0.6, 0.6, True), "MARGINAL")
        self.assertEqual(f(0.35, 0.01, 0.20, 0.6, 0.6, True), "MARGINAL")     # r1: a p >= .05 no longer falsifies
        self.assertEqual(f(0.35, 0.08, 0.01, 0.6, 0.6, True), "MARGINAL")
        self.assertEqual(f(0.35, math.nan, math.nan, 0.6, 0.6, True), "MARGINAL")
        self.assertEqual(f(0.05, 0.01, 0.01, 0.6, 0.6, True), "FALSIFIED")
        self.assertEqual(f(0.0999, 0.5, 0.5, 0.6, 0.6, True), "FALSIFIED")
        self.assertEqual(f(-0.30, 0.9, 0.9, 0.6, 0.6, True), "FALSIFIED")
        self.assertEqual(f(0.35, 0.01, 0.01, 0.29, 0.6, True), "UNDETERMINED")
        self.assertEqual(f(0.05, 0.01, 0.01, 0.6, 0.29, True), "UNDETERMINED")
        self.assertEqual(f(0.35, 0.01, 0.01, 0.6, 0.6, False), "UNDETERMINED")
        self.assertEqual(f(math.nan, 0.01, 0.01, 0.6, 0.6, True), "UNDETERMINED")
        self.assertEqual(f(0.20, 0.049, 0.049, 0.30, 0.30, True), "CONFIRMED")   # lines are inclusive
        self.assertEqual(f(0.10, 0.01, 0.01, 0.6, 0.6, True), "MARGINAL")

    def test_crossq_and_sep(self):
        self.assertEqual(M.crossq_verdict(0.25, 0.01, 3), "CONFIRMED")
        self.assertEqual(M.crossq_verdict(0.25, 0.01, 1), "UNDETERMINED")
        self.assertEqual(M.crossq_verdict(0.12, 0.01, 2), "MARGINAL")
        self.assertEqual(M.crossq_verdict(0.25, 0.06, 2), "MARGINAL")
        self.assertEqual(M.crossq_verdict(0.05, 0.01, 2), "FALSIFIED")
        self.assertEqual(M.sep_verdict(0.30, True), "CONFIRMED")
        self.assertEqual(M.sep_verdict(0.40, True), "MARGINAL")
        self.assertEqual(M.sep_verdict(0.50, True), "FALSIFIED")
        self.assertEqual(M.sep_verdict(0.10, False), "UNDETERMINED")
        for p in ("FALSIFIED", "UNDETERMINED"):                      # S3: v1.21 section 6's noise guard
            self.assertEqual(M.sep_verdict(0.10, True, p), "UNDETERMINED")
        self.assertEqual(M.sep_verdict(0.10, True, "MARGINAL"), "CONFIRMED")

    def test_noise_guard_and_marginal_reason(self):
        self.assertEqual(M.sep_verdict(0.10, True, "MARGINAL", beyond_chance=False), "UNDETERMINED")
        self.assertEqual(M.sep_verdict(0.10, True, "MARGINAL", beyond_chance=True), "CONFIRMED")
        self.assertEqual(M.marginal_reason(0.15, 0.01, 0.02), "beyond chance but small")
        self.assertEqual(M.marginal_reason(0.35, 0.08, 0.01), "not beyond chance at this size")
        self.assertEqual(M.typology_cell("MARGINAL", False, True, False, beyond_chance=False), "NOT ASSESSED")
        self.assertEqual(M.typology_cell("MARGINAL", False, True, False, beyond_chance=True),
                         "PRESENCE-DEPENDENT, provisional")

    def test_v119_tiers_loaded_from_tag(self):
        t = M.tiers_v119([1, 2, 3, 4, 5, 6, 7, 8], ["a"] * 8)
        self.assertEqual(list(t), ["Absent", "Absent", "Emerging", "Emerging", "Established", "Established",
                                   "Dominant", "Dominant"])

    def test_lean_weights(self):
        self.assertEqual(M.lean_weights(0.64, 0.64), (1.25, 1.25))
        wq, wc = M.lean_weights(0.25, 0.81)                          # floored at the guard's 0.30
        self.assertAlmostEqual(wq, 1 / math.sqrt(0.30))
        self.assertAlmostEqual(wc, 1 / 0.9)


class Matrix(unittest.TestCase):
    def test_exhaustive(self):
        seen = set()
        for I in (False, True):
            for A in (False, True):
                for R in (False, True):
                    if I and A:
                        with self.assertRaises(M.Halt):
                            M.typology_cell("CONFIRMED", I, A, R)
                        continue
                    cell = M.typology_cell("CONFIRMED", I, A, R)
                    self.assertIn(cell, M.CELLS)
                    seen.add(cell)
                    self.assertEqual(M.typology_cell("MARGINAL", I, A, R), cell + ", provisional")
                    self.assertEqual(M.typology_cell("FALSIFIED", I, A, R), "NO TYPOLOGY")
                    self.assertEqual(M.typology_cell("UNDETERMINED", I, A, R), "NOT ASSESSED")
        self.assertEqual(seen, set(M.CELLS))
        self.assertEqual(M.typology_cell("CONFIRMED", False, False, False, False), "UNDETERMINED (structure)")

    def test_structure_flags(self):
        f = M.structure_flags(3, 0.40, 0.20, 0.10, 0.50, 1, math.nan, math.nan)
        self.assertEqual(f, {"A": True, "I": False, "R": False})
        f = M.structure_flags(3, 0.40, 0.20, 0.45, 0.001, 2, 0.30, 0.20)
        self.assertEqual(f, {"A": False, "I": True, "R": True})


class StudyVerdict(unittest.TestCase):
    def test_cases(self):
        self.assertEqual(M.study_verdict("FAIL", False, True, True, True, "CONFIRMED")[0], "NOT RUN")
        self.assertEqual(M.study_verdict("MARGINAL", True, True, True, True, "MARGINAL")[0], "MARGINAL")
        self.assertEqual(M.study_verdict("PASS", False, False, True, True, "CONFIRMED")[0], "VOID")
        self.assertEqual(M.study_verdict("PASS", False, True, False, True, "CONFIRMED")[0], "VOID")
        self.assertEqual(M.study_verdict("PASS", False, True, True, False, "CONFIRMED")[0], "VOID")
        self.assertEqual(M.study_verdict("PASS", False, True, True, True, "FALSIFIED")[0], "FALSIFIED")


class Structure(unittest.TestCase):
    def test_ari(self):
        self.assertAlmostEqual(M.ari([0, 0, 1, 1], [0, 0, 1, 2]), 4 / 7, places=12)
        self.assertAlmostEqual(M.ari([0, 0, 1, 1], ["b", "b", "a", "a"]), 1.0, places=12)

    def test_gap_and_silhouette_on_three_blobs(self):
        rng = np.random.default_rng(7)
        X = np.vstack([rng.normal(c, 0.15, size=(10, 2)) for c in ((0, 0), (3, 0), (0, 3))])
        k, _ = M.gap_k(X, seed=133006, refs=50)
        self.assertEqual(k, 3)
        self.assertGreater(M.silhouette(X, M.ward_labels(X, 3)), 0.7)

    def test_gap_on_one_blob(self):
        rng = np.random.default_rng(8)
        X = rng.normal(0, 1, size=(30, 2))
        k, _ = M.gap_k(X, seed=133006, refs=50)
        self.assertEqual(k, 1)


class StructureArm(unittest.TestCase):
    """Section 4.3's structure arm through v1.21's per-channel TONE on synthetic t5 waves."""

    def arm(self, kind, seed, v119):
        from synthetic_v1_33 import world
        r4, a4, r5, a5, level = world(kind, seed)
        v5 = M.channel_values(M.channel_comps(r5, a5))
        rng = np.random.default_rng(seed + 99)
        P = {k: level[k] + 0.5 * float(rng.standard_normal()) for k in level}
        return M.structure_arm(v5, P, n_null=99, refs=30, v119_null=v119)

    def test_continuous_lean_is_not_types(self):
        sa = self.arm("lean", 133400, False)
        self.assertEqual(sa["k"], 1)
        self.assertFalse(sa["flags"]["A"] or sa["flags"]["I"] or sa["flags"]["R"])

    def test_three_machineries_run(self):
        for mach in M.MACHINERIES:
            sa = M.structure_arm(*self._v5P("lean", 133400), n_null=19, refs=10, machinery=mach)
            self.assertEqual(sa["machinery"], mach)

    def _v5P(self, kind, seed):
        from synthetic_v1_33 import world
        r4, a4, r5, a5, level = world(kind, seed)
        v5 = M.channel_values(M.channel_comps(r5, a5))
        rng = np.random.default_rng(seed + 99)
        return v5, {k: level[k] + 0.5 * float(rng.standard_normal()) for k in level}

    def test_discrete_types_are_found(self):
        sa = self.arm("types", 133430, False)
        self.assertGreaterEqual(sa["k"], 2)
        self.assertTrue(sa["flags"]["A"])


class Banks(unittest.TestCase):
    """The null machinery reproduces the per-channel fits exactly on the observed labels and scores."""

    def test_bank_equals_channel_comps(self):
        r4, a4 = synthetic_wave(5, "t4", brand_params(6, scale=0.8), brand_params(7))
        comps = M.channel_comps(r4, a4)
        vals = M.channel_values(comps)
        B = M.banks(r4, a4)
        for (cat, ch), c in comps.items():
            Wc = c.win_matrix()
            Wb = B[cat].win(ch)
            ib = [B[cat].idx[b] for b in c.brands]
            np.testing.assert_allclose(Wb[np.ix_(ib, ib)], Wc, atol=1e-12)
            th = B[cat].theta(ch)
            for b in c.brands:
                self.assertAlmostEqual(th[b], vals[(cat, ch, b)]["value"], places=9)


class EndToEndSynthetic(unittest.TestCase):
    """A small dry run on the r1 pipeline: per-channel TONE through v1.21's own Comps and cat_values, U,
    the reliability-weighted R_T, the channel-label null and the within-answer shuffle null."""

    def run_world(self, same_lean: bool, seed: int, n_label=99, n_shuffle=99):
        level = brand_params(seed, scale=1.0)
        lean4 = brand_params(seed + 1, scale=1.2)
        lean5 = lean4 if same_lean else brand_params(seed + 2, scale=1.2)
        r4, a4 = synthetic_wave(seed + 10, "t4", lean4, level)
        r5, a5 = synthetic_wave(seed + 11, "t5", lean5, level)
        v4, v5 = M.channel_values(M.channel_comps(r4, a4)), M.channel_values(M.channel_comps(r5, a5))
        U = M.analysis_set({"t4": v4, "t5": v5}, ["t4", "t5"])
        st = M.r_t(v4, v5, U)
        B4, B5 = M.banks(r4, a4), M.banks(r5, a5)
        p_lab, mean_lab = M.label_null_p(B4, B5, U, st["R_T"], M.SEEDS["R_T_label"], n_label)
        p_sh, mean_sh = M.shuffle_null_p(B4, B5, U, st["R_T"], M.SEEDS["R_T_shuffle"], n_shuffle)
        v = M.lean_replication_verdict(st["R_T"], p_lab, p_sh, st["rho_Q"], st["rho_C"], st["determinable"])
        return st, p_lab, p_sh, mean_lab, mean_sh, v

    def test_lean_world_confirms(self):
        st, p_lab, p_sh, mean_lab, mean_sh, v = self.run_world(True, 3300)
        self.assertGreaterEqual(st["n"], 20)
        self.assertEqual(v, "CONFIRMED", (st, p_lab, p_sh))
        self.assertLess(abs(mean_sh), 0.30)
        self.assertLess(abs(mean_lab), 0.30)

    def test_null_world_does_not_confirm(self):
        st, p_lab, p_sh, mean_lab, mean_sh, v = self.run_world(False, 3310)
        self.assertNotEqual(v, "CONFIRMED", (st, p_lab, p_sh))
        self.assertGreaterEqual(st["rho_Q"], 0.30)   # the level still repeats, so the guard lets the test run


if __name__ == "__main__":
    unittest.main()
