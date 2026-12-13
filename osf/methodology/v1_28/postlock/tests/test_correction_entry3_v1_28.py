"""Tests of postlock/correction_entry3_v1_28.py (v1.28 DEVIATIONS Entry 3).

Synthetic data built without random draws, except one class that sends the locked kit's own synthetic answers and
identity load (its dry run's synthetic_raw and synthetic_il, with their fixed seeds) through the locked loader; and the
last class, which reads the recorded output of the single run and is skipped before it. No model call, no network,
nothing written in the repository.
Run: cd osf/methodology/v1_28 && python3 -B -m unittest discover -s postlock/tests -v
"""
import inspect
import json
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path
from unittest import mock

import numpy as np

sys.dont_write_bytecode = True
POSTLOCK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(POSTLOCK))
import correction_entry3_v1_28 as E3   # noqa: E402

S, A, B = E3.S, E3.A, E3.B
SEEDS = {"H35_IL_Coverage": 119351, "H35_IL_Robust": 119352, "H35_IL_CueType": 119353}
CTX = (S.panel_after_checks({m: 1.0 for m in S.N3}), {"label": None}, "FALSIFIED")


def frac(i, m=101):
    return ((i * 37) % m) / m


def unit_maps(units, offset=0):
    """Cov* at floor 14 (every fifth unit unrated) and at floor 6 (every tenth unrated, so floor 6 rates more), identity
    load and pi_hat in exact arithmetic, P, and a seven-cue excess profile per unit; the fourth unit is never named."""
    cov, cov6, il, P, prof = {}, {}, {}, {}, {}
    for i, k in enumerate(units):
        j = i + offset
        v = 30.0 + 40.0 * frac(j)
        cov[k] = v if i % 5 else None
        cov6[k] = v if i % 10 else None
        kc, ku = 1 + (j * 7) % 25, 1 + (j * 11) % 25
        il[k] = {"il": float(Fraction(ku - kc, 27)), "pi_hat": float(Fraction(kc + ku, 54))}
        P[k] = 100.0 * frac(j, 89)
        prof[k] = (np.array([frac(j + 3 * c, 97) - 0.5 for c in range(7)]), 0 if i == 3 else 5 + j % 30)
    return cov, cov6, il, P, prof


def new_world(alias=()):
    """Eight industries of 15 units in v1.28's key format (every S-COI unit present)."""
    units = [(ind, f"{ind}{j:02d}") for ind in S.INDUSTRIES for j in range(1, 16)]
    cov, cov6, il, P, prof = unit_maps(units)
    return {"failed": [], "cov": cov, "cov6": cov6, "prof": prof, "se": E3.se_from(prof, cov),
            "rated": {k: v for k, v in cov.items() if B._f(v)}, "il": il, "P": P, "alias_units": list(alias)}


def trio_world():
    """The three trio categories, with v1.19's four trio S-COI units among them."""
    names = {"v0.20": ["Eucerin"] + [f"T20_{j}" for j in range(1, 10)],
             "v0.21": [f"T21_{j}" for j in range(1, 13)],
             "v0.22": ["Chevrolet", "BMW", "Bentley"] + [f"T22_{j}" for j in range(1, 9)]}
    units = [(s, b) for s in B.TRIO for b in names[s]]
    cov, cov6, il, P, prof = unit_maps(units, offset=500)
    return {"cov": cov, "cov6": cov6, "il": il, "P": P, "prof": prof, "se": E3.se_from(prof, cov)}


class LockedFilesAndImports(unittest.TestCase):
    def test_locked_scorer_imported_unchanged(self):
        self.assertEqual(E3.sha256(E3.STUDY / "scripts/score_v1_28.py"), E3.LOCKED["scripts/score_v1_28.py"])
        self.assertEqual(S.verdicts.__module__, "score_v1_28")
        self.assertEqual(B.h35.__module__, "score_v1_19")
        self.assertEqual(E3.sha256(A.__file__), S.A_SHA256)
        self.assertEqual(E3.sha256(B.__file__), S.B_SHA256)

    def test_check_locked_passes_on_the_locked_bytes(self):
        pins = E3.check_locked()
        self.assertEqual(pins["outputs/v128_verdicts.json"],
                         "893536bd1437858dfc6c98b49cae1eaad8d2107021cd9f0298c08f9d35b5a864")

    def test_check_locked_refuses_other_bytes(self):
        with mock.patch.dict(E3.LOCKED, {"outputs/v128_verdicts.json": "0" * 64}):
            with self.assertRaises(SystemExit):
                E3.check_locked()


class SeedsAndDraws(unittest.TestCase):
    def test_the_locked_seeds_and_draws(self):
        self.assertEqual(E3.H35_SEEDS, SEEDS)
        self.assertEqual({k: B.SEEDS[k] for k in SEEDS}, SEEDS)
        self.assertEqual(B.N_PERM, 10_000)
        for fn in (E3.rows_for, E3.registered, E3.compute):
            self.assertEqual(inspect.signature(fn).parameters["n_perm"].default, B.N_PERM)

    def test_no_seed_of_its_own(self):
        src = Path(E3.__file__).read_text(encoding="utf-8")
        for s in ("default_rng", "np.random", "import random", "RandomState", "seed="):
            self.assertNotIn(s, src)

    def test_a_corrected_call_draws_with_the_locked_seeds_only(self):
        N = new_world()
        _name, cov_v, removed = [v for v in E3.new_variants(N) if v[0] == "S-LOCO-FAS"][0]
        seen, real = [], np.random.default_rng

        def spy(seed=None):
            seen.append(seed)
            return real(seed)
        with mock.patch.object(np.random, "default_rng", spy):
            S.verdicts(*E3.new_inputs(N, "corrected", cov_v, removed), *CTX, 20)
        self.assertEqual(sorted(seen), sorted(SEEDS.values()))


class UnitRemovalNewUnits(unittest.TestCase):
    """Mode corrected applies each variant's units to identity load, P and se; mode locked passes them whole."""

    def setUp(self):
        self.N = new_world(alias=("INS13", "QSR09"))
        self.v = {name: (cov_v, removed) for name, cov_v, removed in E3.new_variants(self.N)}

    def corrected(self, name):
        cov_v, removed = self.v[name]
        return E3.new_inputs(self.N, "corrected", cov_v, removed)

    def test_the_variants_and_their_order(self):
        self.assertEqual(list(self.v), ["S-COI", "S-Floor6", "S-Cov-ties"] + [f"S-LOCO-{i}" for i in S.INDUSTRIES]
                         + ["S-Alias"])

    def test_locked_mode_passes_identity_load_p_and_se_whole(self):
        for name, (cov_v, removed) in self.v.items():
            c, il, P, se = E3.new_inputs(self.N, "locked", cov_v, removed)
            self.assertIs(c, cov_v)
            self.assertIs(il, self.N["il"])
            self.assertIs(P, self.N["P"])
            self.assertIs(se, self.N["se"])

    def test_cov_star_maps_stay_the_locked_scorers(self):
        for name, (cov_v, removed) in self.v.items():
            self.assertIs(self.corrected(name)[0], cov_v)

    def test_s_coi(self):
        cov_v, il, P, se = self.corrected("S-COI")
        gone = {k for k in self.N["il"] if k[1] in S.S_COI_UNITS}
        self.assertEqual(len(gone), 12)
        for d in (cov_v, il, P, se):
            self.assertFalse(gone & set(d))
        self.assertEqual(set(il), set(self.N["il"]) - gone)
        self.assertEqual(set(P), set(self.N["P"]) - gone)
        self.assertEqual(se, {k: v for k, v in self.N["se"].items() if k not in gone})

    def test_s_loco_each_industry(self):
        for ind in S.INDUSTRIES:
            cov_v, il, P, se = self.corrected(f"S-LOCO-{ind}")
            for d in (cov_v, il, P, se):
                self.assertFalse(any(k[0] == ind for k in d), ind)
            self.assertEqual(set(il), {k for k in self.N["il"] if k[0] != ind})
            self.assertEqual(se, {k: v for k, v in self.N["se"].items() if k[0] != ind})

    def test_s_alias(self):
        cov_v, il, P, se = self.corrected("S-Alias")
        for d in (cov_v, il, P, se):
            self.assertFalse({k[1] for k in d} & {"INS13", "QSR09"})
        self.assertEqual(len(il), len(self.N["il"]) - 2)

    def test_s_alias_with_no_unit_removes_nothing(self):
        N = new_world()
        name, cov_v, removed = E3.new_variants(N)[-1]
        self.assertEqual((name, removed), ("S-Alias", set()))
        _c, il, P, se = E3.new_inputs(N, "corrected", cov_v, removed)
        self.assertEqual((il, P, se), (N["il"], N["P"], N["se"]))

    def test_s_floor6_takes_the_units_rated_at_floor_6(self):
        cov_v, il, P, se = self.corrected("S-Floor6")
        self.assertIs(il, self.N["il"])
        self.assertIs(P, self.N["P"])
        self.assertEqual(set(se), {k for k, v in self.N["cov6"].items() if B._f(v) and self.N["prof"][k][1] > 0})
        self.assertTrue(set(self.N["se"]) < set(se))          # floor 6 rates more units than floor 14
        self.assertTrue(all(se[k] == x for k, x in self.N["se"].items()))

    def test_s_cov_ties_changes_nothing_the_cue_type_test_reads(self):
        _c, il, P, se = self.corrected("S-Cov-ties")
        self.assertIs(il, self.N["il"])
        self.assertIs(P, self.N["P"])
        self.assertEqual(se, self.N["se"])

    def test_cue_inputs_is_v119_score_b(self):
        cov_v, removed = self.v["S-LOCO-QSR"]
        ex = set(removed)       # score_b: drop_keys on il, P and the profiles; se from the rated profiles
        il = {k: v for k, v in self.N["il"].items() if k not in ex}
        P = {k: v for k, v in self.N["P"].items() if k not in ex}
        prof = {k: v for k, v in self.N["prof"].items() if k not in ex}
        se = {k: float(v[0][[4, 6]].sum()) for k, v in prof.items() if v[1] > 0 and B._f(cov_v.get(k))}
        self.assertEqual(E3.SE_IDX, [4, 6])
        self.assertEqual(E3.cue_inputs(cov_v, removed, self.N["il"], self.N["P"], self.N["prof"]), (il, P, se))

    def test_unknown_mode_refused(self):
        cov_v, removed = self.v["S-COI"]
        with self.assertRaises(ValueError):
            E3.new_inputs(self.N, "other", cov_v, removed)


class UnitRemovalPooled(unittest.TestCase):
    def setUp(self):
        self.N = new_world(alias=("INS13",))
        self.new, self.trio = E3.pooled_new_part(self.N), trio_world()
        self.v = {n: (nv, tv) for n, nv, tv in E3.pooled_variants(self.new, self.trio, self.N["alias_units"])}

    def corrected(self, name):
        nv, tv = self.v[name]
        return E3.pooled_inputs(self.new, self.trio, "corrected", nv, tv)

    def test_the_variants_and_their_order(self):
        self.assertEqual(list(self.v), ["S-COI", "S-Floor6"] + [f"S-LOCO-{c}" for c in list(S.INDUSTRIES)
                                                                 + list(B.TRIO)] + ["S-Cov-ties", "S-Alias"])

    def test_locked_mode_passes_both_parts_whole(self):
        both = S.merge_pooled(E3.pick(self.new), E3.pick(self.trio))
        for name, (nv, tv) in self.v.items():
            _c, il, P, se = E3.pooled_inputs(self.new, self.trio, "locked", nv, tv)
            self.assertEqual((il, P, se), (both["il"], both["P"], both["se"]), name)

    def test_s_coi_both_parts(self):
        _c, il, P, se = self.corrected("S-COI")
        trio_coi = {("v0.20", "Eucerin"), ("v0.22", "Chevrolet"), ("v0.22", "BMW"), ("v0.22", "Bentley")}
        for d in (il, P, se):
            self.assertFalse(any(k[1] in S.S_COI_UNITS for k in d))
            self.assertFalse(trio_coi & set(d))
        self.assertEqual(len(il), len(self.new["il"]) + len(self.trio["il"]) - 12 - 4)

    def test_s_loco_trio_category(self):
        _c, il, P, se = self.corrected("S-LOCO-v0.21")
        for d in (il, P, se):
            self.assertFalse(any(k[0] == "v0.21" for k in d))
        self.assertTrue(set(self.new["il"]) <= set(il))

    def test_s_floor6_both_parts(self):
        _c, il, P, se = self.corrected("S-Floor6")
        want = {k for part in (self.new, self.trio) for k, v in part["cov6"].items()
                if B._f(v) and part["prof"][k][1] > 0}
        self.assertEqual(set(se), want)

    def test_s_alias_new_part_only(self):
        _c, il, P, se = self.corrected("S-Alias")
        self.assertNotIn(("INS", "INS13"), il)
        self.assertTrue(set(self.trio["il"]) <= set(il))


class LockedModeIsTheLockedScorersCall(unittest.TestCase):
    """Mode locked hands verdicts() exactly what the locked score_new and pooled_block hand it, variant by variant.
    The locked kit's synthetic answers go through the locked loader; for this check only, verdicts() is replaced by a
    recorder, so no statistic is computed."""

    @classmethod
    def setUpClass(cls):
        coder, reg = S.load_pinned_coder()
        probes = [json.loads(x) for x in (E3.STUDY / "prereg/probes_v1_28.jsonl").read_text(encoding="utf-8")
                  .splitlines() if x.strip()]
        cls.inp = S.load_new(S.synthetic_raw(probes, reg), probes, coder, reg)
        cls.il, cls.P = S.synthetic_il(reg)
        cls.alias = ("INS13",)
        cls.N = E3.build_new(cls.inp, cls.il, cls.P, CTX[0], cls.alias)

    @staticmethod
    def record(fn, *args, **kw):
        calls = []
        words = {"primary": "FALSIFIED", "robust_cell": "CLEAN NULL", "cue_type": "MARGINAL"}

        def rec(cov, il, P, se, panel_rec, rel, v126=None, n_perm=B.N_PERM, exclude_industries=()):
            calls.append((cov, il, P, se, tuple(exclude_industries)))
            return {"h35": {"n": 0}, "labels": [], "notes": {}, "verdicts": dict(words),
                    "verdicts_before_cap": dict(words)}
        with mock.patch.object(S, "verdicts", rec):
            out = fn(*args, **kw)
        return calls, out

    def test_new_units(self):
        calls, (doc, _maps) = self.record(S.score_new, self.inp, self.il, self.P, CTX[0], {"label": None},
                                          "FALSIFIED", n_perm=10, n_boot=5, alias_units=self.alias)
        got = dict(zip(["main"] + list(doc["sensitivities"]), calls))
        self.assertEqual(len(got), len(calls))
        f = tuple(self.N["failed"])
        self.assertEqual(got["main"], (self.N["cov"], self.N["il"], self.N["P"], self.N["se"], f))
        names = []
        for name, cov_v, removed in E3.new_variants(self.N):
            names.append(name)
            self.assertEqual(got[name], (*E3.new_inputs(self.N, "locked", cov_v, removed), f), name)
        self.assertEqual(len(names), 12)

    def test_pooled_units(self):
        new = dict(E3.pooled_new_part(self.N), il_float=self.N["il"])
        trio = trio_world()
        trio["il_float"] = trio["il"]
        calls, out = self.record(S.pooled_block, new, trio, CTX[0], {"label": None}, "FALSIFIED", 10, trio_sq=None,
                                 alias_units=self.alias)
        got = dict(zip(list(out), calls))
        self.assertEqual(len(got), len(calls))
        both = S.merge_pooled(E3.pick(new), E3.pick(trio))
        self.assertEqual(got["primary"][:4], (both["cov"], both["il"], both["P"], both["se"]))
        names = []
        for name, nv, tv in E3.pooled_variants(new, trio, self.alias):
            names.append(name)
            self.assertEqual(got[name][:4], E3.pooled_inputs(new, trio, "locked", nv, tv), name)
        self.assertEqual(len(names), 15)


class CorrectedModeThroughVerdicts(unittest.TestCase):
    """Through the locked verdicts() on the synthetic world (200 draws, so the test is quick; the run uses 10,000)."""

    def setUp(self):
        self.N = new_world()
        self.v = {name: (cov_v, removed) for name, cov_v, removed in E3.new_variants(self.N)}
        self.reg = S.verdicts(self.N["cov"], self.N["il"], self.N["P"], self.N["se"], *CTX, 200)

    def both(self, name):
        cov_v, removed = self.v[name]
        return (S.verdicts(*E3.new_inputs(self.N, "locked", cov_v, removed), *CTX, 200),
                S.verdicts(*E3.new_inputs(self.N, "corrected", cov_v, removed), *CTX, 200))

    def test_only_the_cue_type_test_moves(self):
        for name in ("S-COI", "S-LOCO-QSR", "S-Floor6", "S-Cov-ties"):
            L, C = self.both(name)
            for part in ("primary", "robust", "n", "per_category"):
                self.assertEqual(E3.canon(L["h35"][part]), E3.canon(C["h35"][part]), (name, part))
            self.assertEqual(E3.canon(L["h35"]["cue_type"]), E3.canon(self.reg["h35"]["cue_type"]), name)  # the defect

    def test_the_cue_type_test_runs_on_the_variants_units(self):
        base = self.reg["h35"]["cue_type"]["n"]
        self.assertEqual(base, len(self.N["se"]))
        self.assertEqual(self.both("S-LOCO-QSR")[1]["h35"]["cue_type"]["n"],
                         base - sum(1 for k in self.N["se"] if k[0] == "QSR"))
        self.assertEqual(self.both("S-COI")[1]["h35"]["cue_type"]["n"],
                         base - sum(1 for k in self.N["se"] if k[1] in S.S_COI_UNITS))
        six = sum(1 for k, v in self.N["cov6"].items() if B._f(v) and self.N["prof"][k][1] > 0)
        self.assertEqual(self.both("S-Floor6")[1]["h35"]["cue_type"]["n"], six)
        self.assertEqual(E3.canon(self.both("S-Cov-ties")[1]["h35"]["cue_type"]), E3.canon(self.reg["h35"]["cue_type"]))

    def test_corrected_cue_type_is_h35_on_independently_filtered_inputs(self):
        cov_v, removed = self.v["S-LOCO-FAS"]
        drop = lambda d: {k: v for k, v in d.items() if k[0] != "FAS"}   # noqa: E731
        direct = B.h35(cov_v, drop(self.N["il"]), drop(self.N["P"]), drop(self.N["se"]), 200)
        corrected = S.verdicts(*E3.new_inputs(self.N, "corrected", cov_v, removed), *CTX, 200)
        self.assertEqual(E3.canon(corrected["h35"]), E3.canon(direct))


class ParityRule(unittest.TestCase):
    """parity() on a small fake verdict file: exact matching, row coverage, and which check names which row."""

    def setUp(self):
        words = {"primary": "FALSIFIED", "robust_cell": "CLEAN NULL", "cue_type": "MARGINAL"}
        self.cue = {"rho_w": -0.28124426671467634, "p_perm_two_sided": 0.0170982901709829, "n": 91,
                    "verdict": "MARGINAL"}
        self.reg = {"h35": {"n": 91, "cue_type": dict(self.cue)}, "verdicts_before_cap": dict(words),
                    "verdicts": dict(words), "labels": ["L"], "notes": {}}
        self.doc = {"panel": {"panel": ["m"]}, "industries_failing_mc_situation": [], "rated_units": 0,
                    "mc_cov_ties": S.cov_near_pairs({}), "il_reliability": {"label": None},
                    "v126_study_verdict": "FALSIFIED", "mc_alias": {}, "primary": json.loads(json.dumps(self.reg)),
                    "sensitivities": {"S-COI": {"verdicts": dict(words), "n": 81, "note": None},
                                      "S-IL-float": {"verdicts": dict(words), "n": 91, "note": None}},
                    "pooled": {"primary": {"verdicts": dict(words), "n": 91, "labels": ["L"]},
                               "S-LOCO-v0.20": {"verdicts": dict(words), "n": 85, "labels": ["L"]}}}
        self.I = {"N": {"failed": [], "rated": {}, "alias_units": []}, "panel_rec": {"panel": ["m"]},
                  "rel": {"label": None}, "v126": "FALSIFIED"}
        self.rows = [self.row("new", "S-COI", 81), self.row("pooled", "S-LOCO-v0.20", 85)]

    def row(self, s, name, n):
        return {"set": s, "variant": name, "verdicts": dict(self.reg["verdicts"]), "n_primary": n,
                "cue_type": dict(self.cue), "labels": ["L"], "note": None}

    def parity(self):
        return E3.parity(self.doc, self.I, self.reg, self.reg, self.rows)

    def test_identical_passes(self):
        p = self.parity()
        self.assertTrue(p["passed"] and p["a"]["passed"] and p["b"]["passed"])
        self.assertEqual((p["a"]["rows_checked"], p["b"]["rows_checked"]), (2, 2))

    def test_a_cue_word_that_differs_fails_a(self):
        self.rows[0]["verdicts"]["cue_type"] = "FALSIFIED"
        p = self.parity()
        self.assertFalse(p["a"]["passed"])
        self.assertEqual(p["a"]["failed"], ["new S-COI"])

    def test_a_cue_value_off_by_1e_15_fails_a(self):
        self.rows[1]["cue_type"]["rho_w"] += 1e-15
        p = self.parity()
        self.assertFalse(p["a"]["passed"])
        self.assertEqual(p["a"]["failed"], ["pooled S-LOCO-v0.20"])

    def test_a_primary_word_or_n_that_differs_fails_b(self):
        self.rows[0]["verdicts"]["primary"] = "MARGINAL"
        self.rows[1]["n_primary"] = 84
        p = self.parity()
        self.assertFalse(p["b"]["passed"])
        self.assertEqual(p["b"]["failed"], ["new S-COI", "pooled S-LOCO-v0.20"])

    def test_the_registered_test_must_match_bit_for_bit(self):
        self.doc["primary"]["h35"]["cue_type"]["p_perm_two_sided"] = 0.017098290170983
        p = self.parity()
        self.assertFalse(p["passed"])
        self.assertIn("registered_test_new_bit_for_bit", p["b"]["inputs_failed"])

    def test_a_verdict_file_row_not_rebuilt_fails_b(self):
        self.rows = self.rows[:1]
        p = self.parity()
        self.assertFalse(p["b"]["passed"])
        self.assertEqual(p["b"]["verdict_file_rows_not_rebuilt"], ["pooled S-LOCO-v0.20"])

    def test_rows_outside_the_five_variants_are_not_asked_for(self):
        self.assertNotIn("new S-IL-float", self.parity()["b"]["verdict_file_rows_not_rebuilt"])


class RunOnceGuard(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="e3_guard_"))
        for name, value in (("MARKER", self.tmp / "CORRECTED_ONCE.json"), ("OUT", self.tmp / "out.json"),
                            ("DEVIATIONS", self.tmp / "DEVIATIONS.md")):
            mock.patch.object(E3, name, value).start()
        mock.patch.object(E3, "compute", side_effect=AssertionError("compute must not run")).start()
        self.addCleanup(mock.patch.stopall)

    def refused(self):
        with self.assertRaises(SystemExit) as cm:
            E3.main(["--run", "--stage", str(self.tmp)])
        self.assertIn("REFUSED", str(cm.exception))

    def test_refuses_a_second_run_when_the_marker_exists(self):
        E3.MARKER.write_text("{}", encoding="utf-8")
        self.refused()

    def test_refuses_when_the_output_exists(self):
        E3.OUT.write_text("{}", encoding="utf-8")
        self.refused()

    def test_refuses_when_entry_3_is_already_recorded(self):
        E3.DEVIATIONS.write_text("## Entry 2\n\n## Entry 3 (post-scoring)\n", encoding="utf-8")
        self.refused()

    def test_marker_comes_before_any_statistic_and_a_stop_is_recorded(self):
        seen = {}

        def fake_compute(stage, n_perm=B.N_PERM, corrected=True, log=print):
            seen["marker"] = json.loads(E3.MARKER.read_text(encoding="utf-8"))
            return {"parity": {"passed": False}, "registered": None, "invariance": None, "rows": None,
                    "alias_units": []}
        ok = {"files": 18, "mismatches": [], "passed": True}
        with mock.patch.object(E3, "compute", fake_compute), mock.patch.object(E3, "check_stage", return_value=ok):
            code = E3.main(["--run", "--stage", str(self.tmp)])
        self.assertEqual(code, 2)
        self.assertTrue(seen["marker"]["status"].startswith("started"))
        m = json.loads(E3.MARKER.read_text(encoding="utf-8"))
        self.assertEqual(m["status"], "stopped at parity")
        self.assertEqual(m["output_sha256"], E3.sha256(E3.OUT))
        self.refused()

    def test_parity_only_never_writes_in_the_repository(self):
        with self.assertRaises(SystemExit) as cm:
            E3.main(["--parity-only", "--stage", str(self.tmp), "--out", str(E3.STUDY / "x.json")])
        self.assertIn("outside the repository", str(cm.exception))


@unittest.skipUnless(E3.OUT.exists(), "the single run has not happened yet")
class RecordedRun(unittest.TestCase):
    """The recorded output of the single run (read only)."""

    @classmethod
    def setUpClass(cls):
        cls.rec = json.loads(E3.OUT.read_text(encoding="utf-8"))
        cls.marker = json.loads(E3.MARKER.read_text(encoding="utf-8"))
        cls.doc = json.loads((E3.STUDY / "outputs/v128_verdicts.json").read_text(encoding="utf-8"))
        cls.rows = {(r["set"], r["variant"]): r for r in cls.rec["rows"]}

    def test_parity_and_invariance_passed(self):
        self.assertTrue(self.rec["parity"]["a"]["passed"])
        self.assertTrue(self.rec["parity"]["b"]["passed"])
        self.assertTrue(self.rec["invariance"]["passed"])

    def test_marker_closed_on_this_output_by_this_script(self):
        self.assertEqual(self.marker["status"], "completed")
        self.assertEqual(self.marker["output_sha256"], E3.sha256(E3.OUT))
        self.assertEqual(self.marker["script"]["sha256"], self.rec["script"]["sha256"])
        self.assertEqual(self.rec["script"]["sha256"], E3.sha256(E3.__file__))

    def test_a_second_run_is_refused(self):
        with self.assertRaises(SystemExit):
            E3.guard()

    def test_seeds_and_draws(self):
        self.assertEqual(self.rec["seeds"], SEEDS)
        self.assertEqual(self.rec["n_perm"], 10_000)

    def test_every_row_of_the_verdict_file_is_reported_beside_its_word(self):
        n = 0
        for s, blk in (("new", self.doc["sensitivities"]), ("pooled", self.doc["pooled"])):
            for name, f in blk.items():
                if E3.in_five(name):
                    r = self.rows[(s, name)]
                    self.assertEqual(r["locked_word"], f["verdicts"]["cue_type"])
                    self.assertEqual(r["primary_n"], f["n"])
                    n += 1
        self.assertEqual(n, 26)

    def test_corrected_words_follow_the_locked_bands(self):
        for r in self.rec["rows"]:
            c = r["corrected"]
            if c["statistic_rho_w"] is not None:
                self.assertEqual(c["word"], B.band_signed(c["statistic_rho_w"], c["p"], B.IL_CONF, B.IL_FALS,
                                                          negative_is_predicted=False), r["variant"])

    def test_unit_removal_as_recorded(self):
        for r in self.rec["rows"]:
            c, base = r["corrected"], self.rec["registered"][r["set"]]["n"]
            dropped = r["cue_units_dropped"] + r["cue_units_dropped_by_category_floor"]
            if r["family"] in ("S-COI", "S-LOCO", "S-Alias"):
                self.assertEqual(r["cue_units_added"], [], r["variant"])
                self.assertEqual(c["n"], base - len(dropped), r["variant"])
            if r["family"] == "S-LOCO":
                ind = r["variant"][len("S-LOCO-"):]
                self.assertTrue(all(u.startswith(ind + "|") for u in r["cue_units_dropped"]), r["variant"])
                self.assertTrue(r["cue_units_dropped"], r["variant"])
            if r["family"] in ("S-Floor6", "S-Cov-ties"):
                self.assertEqual(dropped, [], r["variant"])
                self.assertEqual(c["n"], base + len(r["cue_units_added"]), r["variant"])
            if r["family"] == "S-Cov-ties":
                self.assertEqual(r["cue_units_added"], [])


if __name__ == "__main__":
    unittest.main()
