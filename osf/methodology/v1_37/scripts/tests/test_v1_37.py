"""test_v1_37.py -- made-up data only. Run: python -B osf/methodology/v1_37/scripts/tests/test_v1_37.py"""
import inspect
import subprocess
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import archive_inputs as I        # noqa: E402
import lock_v1_37 as L            # noqa: E402
import score_v1_37 as R           # noqa: E402


def ans(named, half="A", model="m", probe="p", run=1):
    return {"cat": "c", "half": half, "model": model, "probe": probe, "run": run, "named": set(named)}


class RivalSets(unittest.TestCase):
    def test_counts_by_hand(self):
        Y, m, _, _ = R.matrix([ans("ab"), ans("ab"), ans("a"), ans("c")], list("abc"))
        O, E, D = R.counts(Y, m)
        self.assertEqual(O[0, 1], 2)
        # expected before scaling: ab 4*.75*.5 = 1.5, ac .75, bc .5; observed total 2, so D = 2/2.75
        self.assertAlmostEqual(D, 2 / 2.75)
        self.assertAlmostEqual(E[0, 1], 1.5 * 2 / 2.75)

    def test_independent_naming_follows_the_size_law(self):
        rng = np.random.default_rng(1)
        p = np.linspace(0.15, 0.9, 10)
        Y = (rng.random((4000, 10)) < p).astype(float)
        r2, D = R.size_law_r2(Y, np.array(["m"] * 4000))
        self.assertGreater(r2, 0.97)
        self.assertAlmostEqual(D, 1, delta=0.03)

    def test_two_closed_clubs_break_the_size_law(self):
        Y = np.array([[1] * 5 + [0] * 5] * 50 + [[0] * 5 + [1] * 5] * 50, float)
        self.assertLess(R.size_law_r2(Y, np.array(["m"] * 100))[0], 0.40)

    def test_model_favourites_are_not_clubs(self):
        """Two models with different favourites: pooled they look like clubs, within model they do not."""
        rng = np.random.default_rng(2)
        hi, lo = np.array([.8] * 4 + [.2] * 4), np.array([.2] * 4 + [.8] * 4)
        Y = np.vstack([(rng.random((3000, 8)) < hi), (rng.random((3000, 8)) < lo)]).astype(float)
        m = np.array(["m1"] * 3000 + ["m2"] * 3000)
        self.assertGreater(abs(R.pull(Y, m, False)).max(), 0.3)
        self.assertLess(abs(R.pull(Y, m, True)).max(), 0.25)

    def test_adjust_removes_brand_effects(self):
        a = np.arange(6.0)
        L = a[:, None] + a[None, :]
        np.fill_diagonal(L, 0)
        self.assertLess(abs(R.adjust(L)).max(), 1e-9)

    def test_floor_needs_both_sets(self):
        A = [ans("ab")] * 10 + [ans("a", "B")] * 10
        self.assertEqual(R.rated(A), ["a", "b"])
        self.assertEqual(R.rated(A, both=True), ["a"])
        self.assertEqual(R.rated([ans("a")] + [ans("")] * 9), ["a"])      # exactly 10% enters

    def test_bands(self):
        self.assertEqual([R.band(v, .5, .3) for v in (.5, .4999, .3, .2999)],
                         ["CONFIRMED", "MARGINAL", "MARGINAL", "FALSIFIED"])

    def test_too_few_categories(self):
        d, _ = R.world("size", 1, product=3, service=2)
        self.assertEqual(R.h_size(d)["verdict"], "UNDETERMINED")
        self.assertEqual(R.h_clubs(d, n_perm=5)["verdict"], "UNDETERMINED")

    def test_worlds(self):
        got = {k: R.evaluate(*R.world(k, 11, strength=s), n_perm=99) for k, s in
               (("size", 0), ("models", 0), ("question", 1.8), ("clubs", 2.7))}
        self.assertEqual(got["size"]["H2_clubs"]["label"], "no repeatable clubs")
        self.assertEqual(got["models"]["H2_clubs"]["verdict"], "FALSIFIED")
        self.assertEqual(got["question"]["H2_clubs"]["label"], "clubs made by the question")
        self.assertEqual(got["clubs"]["H2_clubs"]["verdict"], "CONFIRMED")
        self.assertEqual(got["size"]["H1_size"]["verdict"], "CONFIRMED")
        self.assertEqual(got["size"]["H3_tier"]["verdict"], "FALSIFIED")
        self.assertEqual(got["clubs"]["H3_tier"]["verdict"], "CONFIRMED")

    def test_every_reading_label_is_reachable(self):
        self.assertEqual({k[1] for k in R.READING}, {"stable clubs", "no repeatable clubs", "clubs made by the question"})
        self.assertIn("mixed", R.reading({"verdict": "MARGINAL"}, {"verdict": "CONFIRMED", "label": "stable clubs"}))

    def test_deterministic_and_full_output(self):
        d, t = R.world("clubs", 12, product=5, service=5)
        boot, h_clubs = R.boot, R.h_clubs
        R.boot = lambda data, fn, n=5, seed=1: boot(data, fn, n=5, seed=seed)
        R.h_clubs = lambda data, *a, **k: h_clubs(data, *a, **{**k, "n_perm": 5})
        try:
            a, b = R.evaluate(d, t, {("c00", "b00")}, 5, True), R.evaluate(d, t, {("c00", "b00")}, 5, True)
        finally:
            R.boot, R.h_clubs = boot, h_clubs
        self.assertEqual(a, b)
        self.assertTrue({"sensitivities", "split", "intervals", "within_question", "rivals"} <= set(a))

    def test_run_refuses_without_the_tag_on_origin(self):
        old, L.TAG = L.TAG, "v1.37-prereg-r999"
        try:
            with self.assertRaises(SystemExit) as e:
                L.run_guard(R.OUT)
        finally:
            L.TAG = old
        self.assertIn("not on origin", str(e.exception))

    def test_other_worlds_without_clubs(self):
        for k in ("lists", "shelf", "missed"):
            self.assertEqual(R.evaluate(*R.world(k, 21), n_perm=49)["H2_clubs"]["verdict"], "FALSIFIED", k)

    def test_a_changed_sensitivity_is_marked(self):
        self.assertIn('d["changed"]', Path(R.__file__).read_text())


class Inputs(unittest.TestCase):
    def test_a_wrong_hash_halts(self):
        k = next(iter(I.PINS))
        c, p = k.split(":", 1)
        old = I.PINS[k]
        try:
            I.PINS[k] = "0" * 64
            with self.assertRaises(I.Halt):
                I.blob(c, p)
        finally:
            I.PINS[k] = old

    def test_registry_and_conflict_units(self):
        reg = I.product_registry()
        self.assertEqual({c: len(v) for c, v in reg.items()},
                         {"v0.19": 16, "v0.20": 24, "v0.21": 24, "v0.22": 24, "v0.23": 24})
        self.assertEqual(len(I.coi_units(reg)), 18)

    def test_matching_rules_are_v1_36_unchanged(self):
        src = subprocess.run(["git", "-C", str(I.REPO), "show", "04843738:osf/methodology/v1_36/scripts/audit_v1_36.py"],
                             capture_output=True, text=True, check=True).stdout
        for f in (I.fold, I.name_regex, I.form_regex):
            self.assertIn(inspect.getsource(f), src)

    def test_clear_forms(self):
        P = I.clear_forms(I.product_registry())

        def got(c, text, named=()):
            return I.add_clear_forms(text, set(named), P[c])
        self.assertEqual(got("v0.21", "Try NYX or e.l.f. first."), {"NYX Professional Makeup", "e.l.f. Cosmetics"})
        self.assertEqual(got("v0.21", "MAC, Armani and Kylie"), set())                  # ambiguous forms stay out
        self.assertEqual(got("v0.22", "A Mercedes, a VW and a Rolls\u2011Royce"), {"Mercedes-Benz", "Volkswagen", "Rolls-Royce"})
        self.assertEqual(got("v0.22", "Nothing here", {"Honda"}), {"Honda"})             # nothing is ever removed
        self.assertEqual(got("v0.19", "ZMF"), {"ZMF Headphones"})

    def test_unknown_coding_halts(self):
        with self.assertRaises(I.Halt):
            I.naming("mine")


if __name__ == "__main__":
    unittest.main()
