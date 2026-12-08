"""Tests for the kit pieces (r5, extended in r6 for B1 to B2 and SF1 to SF4); synthetic data only; the one real input is v0.40's frozen coder in vendor/, hash-checked).
Run from this directory:  python3 -m unittest test_v49_kit_r5   (no -I: the tests import sibling modules)."""
import csv
import gzip
import hashlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "length_check"))
sys.dont_write_bytecode = True

import acquire_v0_49 as ACQ  # noqa: E402
import build_ma2_join_v0_49 as J  # noqa: E402
import build_pa_v0_49 as BPA  # noqa: E402
import build_probes_v0_49 as BPR  # noqa: E402
import dry_run_v0_49 as DRY  # noqa: E402
import score_v0_49 as S  # noqa: E402
import v49_coding as C  # noqa: E402
import v49_persona as P  # noqa: E402
import v49_rules as R  # noqa: E402
import v49_synth as SY  # noqa: E402
import v49_xlsx as X  # noqa: E402

CAT = np.array([0] * 10 + [1] * 25)
UTC = timezone.utc


class Xlsx(unittest.TestCase):
    def test_roundtrip_numbers_strings_blanks(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.xlsx"
            SY.write_xlsx(p, {(1, "A"): "name", (2, "B"): 3.5, (2, "AA"): "x y", (3, "C"): 7.0})
            c = X.read_cells(p)
            self.assertEqual(c[(1, "A")], "name")
            self.assertEqual(c[(2, "B")], 3.5)
            self.assertEqual(c[(2, "AA")], "x y")
            self.assertNotIn((9, "Z"), c)

    def test_rows_filter(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.xlsx"
            SY.write_xlsx(p, {(1, "A"): 1.0, (2, "A"): 2.0, (3, "A"): 3.0})
            c = X.read_cells(p, rows={2})
            self.assertEqual(list(c), [(2, "A")])
            self.assertEqual(X.max_row(X.read_cells(p)), 3)


class Ma2Join(unittest.TestCase):
    def test_frozen_join_shape(self):
        rows = J.read_join(HERE / "frozen" / "ma2_join_v0_49.csv")
        coder = C.get_coder()
        self.assertEqual(len(rows), 35)
        self.assertEqual([r["unit_id"] for r in rows], coder.unit_ids)
        self.assertEqual(sum(r["status"] == "matched" for r in rows), 25)
        self.assertEqual(sum(r["status"] == "absent_by_name" for r in rows), 10)
        self.assertTrue(all(r["fam_col"] == "H" and r["fam24_col"] == "AJ" and r["dprime_col"] == "Y" for r in rows if r["status"] == "matched"))

    def test_build_rows_on_synthetic_names(self):
        coder = C.get_coder()
        join = J.read_join(HERE / "frozen" / "ma2_join_v0_49.csv")
        world = SY.World(seed=1)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "b.xlsx"
            SY.synth_brand_xlsx(p, join, world)
            names = {k: v for k, v in X.read_cells(p).items() if k[1] in ("B", "C") or k[0] <= 3}
            rows = J.build_rows(coder.units, names)
        self.assertEqual([(r["unit_id"], r["status"], str(r["brand_row"])) for r in rows],
                         [(r["unit_id"], r["status"], r["brand_row"]) for r in join])

    def test_bad_header_refuses(self):
        coder = C.get_coder()
        join = J.read_join(HERE / "frozen" / "ma2_join_v0_49.csv")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "b.xlsx"
            SY.synth_brand_xlsx(p, join, SY.World(seed=1))
            names = {k: v for k, v in X.read_cells(p).items() if k[1] in ("B", "C") or k[0] <= 3}
        names[(3, "H")] = "SD"
        with self.assertRaises(SystemExit):
            J.build_rows(coder.units, names)

    def test_duplicate_name_refuses(self):
        coder = C.get_coder()
        join = J.read_join(HERE / "frozen" / "ma2_join_v0_49.csv")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "b.xlsx"
            SY.synth_brand_xlsx(p, join, SY.World(seed=1))
            names = {k: v for k, v in X.read_cells(p).items() if k[1] in ("B", "C") or k[0] <= 3}
        names[(900, "B")] = "Delta"
        with self.assertRaises(SystemExit):
            J.build_rows(coder.units, names)

    def test_read_ma2_values_and_pin(self):
        join = J.read_join(HERE / "frozen" / "ma2_join_v0_49.csv")
        world = SY.World(seed=2)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "b.xlsx"
            truth = SY.synth_brand_xlsx(p, join, world)
            with self.assertRaises(SystemExit):                    # real pin does not match a synthetic file
                S.read_ma2_values(p, join)
            old = S.BRAND_SHA256
            S.BRAND_SHA256 = S.sha256_file(p)
            try:
                v = S.read_ma2_values(p, join)
            finally:
                S.BRAND_SHA256 = old
        self.assertEqual(len(v), 25)
        self.assertIsNone(v["1074156"]["fam"])                       # Truist blank
        self.assertAlmostEqual(v["DL"]["fam"], truth["DL"][0])
        self.assertAlmostEqual(v["DL"]["dprime"], truth["DL"][1])


class Coding(unittest.TestCase):
    def test_pins_verified_and_tamper_detected(self):
        C.verify_coder_pins()
        bad = {k: "0" * 64 for k in C.CODER_PINS}
        with self.assertRaises(C.CoderPinMismatch):
            C.verify_coder_pins(pins=bad)

    def test_35_units_and_categories(self):
        c = C.get_coder()
        self.assertEqual(len(c.unit_ids), 35)
        self.assertEqual(sum(c.unit_category[u] == "airline" for u in c.unit_ids), 10)

    def test_first_mention_order_and_distinct(self):
        c = C.get_coder()
        a = c.unit_of["DL"]["aliases"][0]
        b = c.unit_of["UA"]["aliases"][0]
        got = c.units_named(f"1. {b}. 2. {a}. 3. {b} again.", "airline")
        self.assertEqual(got, ["UA", "DL"])

    def test_rules_differ_on_ambiguous_bare_alias(self):
        c = C.get_coder()
        found = None
        for u in c.units:
            for al in u["aliases"]:
                for m in c.mentions(f"I like {al} a lot."):
                    if m["ambiguous"] and c.to_unit.get(m["entity"]) == u["id"]:
                        found = (u["id"], al, u["category"])
        self.assertIsNotNone(found, "the registry has no ambiguous bare alias")
        uid, al, cat = found
        other = "bank" if cat == "airline" else "airline"
        text = f"I like {al} a lot."
        self.assertIn(uid, c.units_named(text, cat, "r1"))
        self.assertNotIn(uid, c.units_named(text, other, "r1"))
        self.assertNotIn(uid, c.units_named(text, cat, "v40"))

    def test_bad_rule_raises(self):
        with self.assertRaises(ValueError):
            C.get_coder().units_named("x", "bank", "other")


def persona_arrays(effect, seed=0, U=8, M=3, J_=6, R_=5, base_p=0.4):
    rng = np.random.default_rng(seed)
    p = np.full((U, M, J_, R_, 6), base_p)
    p[..., 2:] += effect                       # Q1..Q4 move the naming rate
    named = rng.random(p.shape) < np.clip(p, 0, 1)
    rank = np.where(named, rng.integers(1, 6, size=p.shape).astype(float) + effect * 2 * np.arange(U)[:, None, None, None, None], np.nan)
    return named, rank


class Persona(unittest.TestCase):
    def test_perm_indices_stay_inside_stratum(self):
        idx = P.perm_indices((3, 6, 5), 7, np.random.default_rng(1))
        self.assertEqual(idx.shape, (7, 3, 6, 5, 5))
        self.assertTrue((np.sort(idx, axis=-1) == np.arange(5)).all())

    def test_as_stat_zero_when_no_shift(self):
        k = np.full((4, 3, 5), 12.0)
        self.assertTrue(np.allclose(P.as_stat(k), 0.0))
        k2 = k.copy()
        k2[..., 1:] = 18.0
        self.assertTrue(np.allclose(P.as_stat(k2), 6.0 / 30))

    def test_rs_undefined_below_three_answers(self):
        k = np.array([[2.0, 30, 30, 30, 30]])
        rsum = np.array([[4.0, 60, 60, 60, 60]])
        self.assertTrue(np.isnan(P.rs_stat(k, rsum)).all())

    def test_evaluable(self):
        n = np.zeros((2, 3, 6, 5, 6), bool)
        n[0, 0, 0, 0, 3] = True
        self.assertEqual(P.evaluable(n).tolist(), [True, False])

    def test_null_world_not_significant_effect_world_significant(self):
        for effect, expect_sig in ((0.0, False), (0.25, True)):
            ps = []
            for seed in (1, 2, 3):
                named, rank = persona_arrays(effect, seed=seed)
                r = P.persona_stats([named], [rank], "P0", 400, np.random.default_rng(5))
                ps.append(r["p_P"])
            if expect_sig:
                self.assertTrue(all(p < 0.05 for p in ps), ps)
            else:
                self.assertTrue(sum(p < 0.05 for p in ps) <= 1, ps)

    def test_both_baselines_run_and_shapes(self):
        named, rank = persona_arrays(0.2, seed=4)
        for base in ("P0", "Q0"):
            r = P.persona_stats([named[:5], named[5:]], [rank[:5], rank[5:]], base, 100, np.random.default_rng(1))
            self.assertEqual(r["XS"].shape, (8,))
            self.assertEqual(r["E"].shape, (8,))
            self.assertGreaterEqual(r["p_P"], 1 / 101)
            self.assertLessEqual(r["p_P"], 1.0)

    def test_pvalue_formula_floor(self):
        named, rank = persona_arrays(0.5, seed=1)
        r = P.persona_stats([named], [rank], "P0", 99, np.random.default_rng(2))
        self.assertAlmostEqual(r["p_P"], 1 / 100)

    def test_tier_contrast_detects_gap_and_is_nan_without_leaders(self):
        cat = np.array([0] * 10 + [1] * 25)
        lead = np.zeros(35, bool)
        lead[[0, 1, 2, 10, 11, 12, 13]] = True
        x = np.where(lead, 0.0, 0.5) + np.random.default_rng(0).normal(0, 0.02, 35)
        r = P.tier_contrast(x, np.ones(35, bool), lead, cat, np.random.default_rng(1), 500)
        self.assertGreater(r["D"], 0.4)
        self.assertLess(r["p"], 0.01)
        r2 = P.tier_contrast(x, ~lead, lead, cat, np.random.default_rng(1), 50)
        self.assertTrue(np.isnan(r2["D"]))

    def test_verdict_persona_rules(self):
        self.assertEqual(P.verdict_persona(0.001, 0.1, 0.05, 35), "CONFIRMED")
        self.assertEqual(P.verdict_persona(0.001, 0.01, 0.05, 35), "MARGINAL")
        self.assertEqual(P.verdict_persona(0.20, 0.1, 0.05, 35), "FALSIFIED")
        self.assertEqual(P.verdict_persona(0.001, 0.1, 0.05, 9), "UNDETERMINED")
        self.assertEqual(P.verdict_persona(0.001, 0.1, 0.05, 35, g1_ok=False), "UNDETERMINED")
        self.assertEqual(P.verdict_persona(float("nan"), float("nan"), 0.05, 35), "UNDETERMINED")

    def test_verdict_tier_rules(self):
        self.assertEqual(P.verdict_tier(0.1, 0.01, 0.05, "CONFIRMED", 7, 28), "CONFIRMED")
        self.assertEqual(P.verdict_tier(0.1, 0.20, 0.05, "CONFIRMED", 7, 28), "MARGINAL")
        self.assertEqual(P.verdict_tier(-0.1, 0.5, 0.05, "CONFIRMED", 7, 28), "FALSIFIED")
        self.assertEqual(P.verdict_tier(0.1, 0.01, 0.05, "FALSIFIED", 7, 28), "UNDETERMINED")
        self.assertEqual(P.verdict_tier(0.1, 0.01, 0.05, "CONFIRMED", 4, 28), "UNDETERMINED")
        self.assertEqual(P.verdict_tier(0.1, 0.01, 0.05, "CONFIRMED", 7, 9), "UNDETERMINED")

    def test_less_favourable_and_family(self):
        self.assertEqual(P.less_favourable("CONFIRMED", "MARGINAL"), "MARGINAL")
        self.assertEqual(P.less_favourable("FALSIFIED", "CONFIRMED"), "FALSIFIED")
        self.assertEqual(P.less_favourable("CONFIRMED", "UNDETERMINED"), "UNDETERMINED")
        self.assertEqual(P.family_moves("CONFIRMED", "CONFIRMED"), "CONFIRMED")
        self.assertEqual(P.family_moves("FALSIFIED", "FALSIFIED"), "FALSIFIED")
        self.assertEqual(P.family_moves("CONFIRMED", "FALSIFIED"), "MARGINAL")
        self.assertEqual(P.family_moves("UNDETERMINED", "FALSIFIED"), "UNDETERMINED")
        self.assertEqual(P.family_moves("UNDETERMINED", "CONFIRMED"), "MARGINAL")

    def test_holm(self):
        adj = P.holm([0.01, 0.04, 0.03])
        self.assertAlmostEqual(adj[0], 0.03)
        self.assertAlmostEqual(adj[2], 0.06)
        self.assertAlmostEqual(adj[1], 0.06)

    def test_floors_file_loaded(self):
        self.assertEqual(set(P.FLOORS), {"P", "R", "L"})
        d = json.loads((HERE / "persona_floors_v0_49.json").read_text())
        self.assertEqual(P.FLOORS["P"], d["floor_P"])


class RulesR5(unittest.TestCase):
    def test_joint_r2_high_when_presence_is_linear_in_predictors(self):
        rng = np.random.default_rng(0)
        x1, x2 = rng.standard_normal(35), rng.standard_normal(35)
        pm = np.column_stack([x1 + x2 + 0.1 * rng.standard_normal(35) for _ in range(3)])
        r = R.joint_r2_bootstrap(pm, [x1, x2], CAT, 500, np.random.default_rng(1))
        self.assertGreater(r["r2"], 0.8)
        self.assertEqual(r["n_resamples"], 500)
        self.assertLessEqual(r["lo"], r["hi"])

    def test_joint_r2_low_for_noise(self):
        rng = np.random.default_rng(3)
        pm = rng.standard_normal((35, 3))
        r = R.joint_r2_bootstrap(pm, [rng.standard_normal(35)], CAT, 300, np.random.default_rng(1))
        self.assertLess(r["r2"], 0.3)

    def test_joint_is_seeded(self):
        rng = np.random.default_rng(3)
        pm = rng.standard_normal((35, 3))
        x = rng.standard_normal(35)
        a = R.joint_r2_bootstrap(pm, [x], CAT, 200, np.random.default_rng(R.SEED_JOINT))
        b = R.joint_r2_bootstrap(pm, [x], CAT, 200, np.random.default_rng(R.SEED_JOINT))
        self.assertEqual(a, b)

    def test_permutation_p(self):
        rng = np.random.default_rng(0)
        x = rng.standard_normal(35)
        rho, p = R.permutation_p(x, x + 0.1 * rng.standard_normal(35), CAT, 300, np.random.default_rng(1))
        self.assertGreater(rho, 0.9)
        self.assertAlmostEqual(p, 1 / 301)
        _, p2 = R.permutation_p(x, rng.standard_normal(35), CAT, 300, np.random.default_rng(1))
        self.assertGreater(p2, 0.01)

    def test_bca_interval_contains_estimate(self):
        rng = np.random.default_rng(1)
        x = rng.standard_normal(35)
        y = 0.7 * x + 0.7 * rng.standard_normal(35)
        lo, hi = R.bca_rho_w(x, y, CAT, 1000, np.random.default_rng(2))
        self.assertLess(lo, R.rho_w(x, y, CAT))
        self.assertGreater(hi, R.rho_w(x, y, CAT))

    def test_reading_v028_bands_and_small_n(self):
        rng = np.random.default_rng(2)
        x = rng.standard_normal(35)
        r = R.reading_v028(x, x + 0.05 * rng.standard_normal(35), CAT, 500, np.random.default_rng(1))
        self.assertEqual(r["point_verdict"], "FALSIFIED")
        r2 = R.reading_v028(x[:8], x[:8], np.zeros(8), 100, np.random.default_rng(1))
        self.assertEqual(r2["status"], "UNDETERMINED")

    def test_reading_v029_cell(self):
        rng = np.random.default_rng(5)
        x, y = rng.standard_normal(35), rng.standard_normal(35)
        r = R.reading_v029(x, y, CAT, 200, np.random.default_rng(1))
        self.assertIn(r["cell"], ("CONFIRMED", "NOT CONFIRMED"))


class Probes(unittest.TestCase):
    def test_rows_and_file(self):
        rows = BPR.build_rows()
        self.assertEqual(len(rows), 92)
        self.assertEqual(sum(r["cond"] == "P0" for r in rows), 32)
        self.assertEqual(sum(r["cond"] == "Q0" for r in rows), 12)
        self.assertEqual(BPR.dumps(rows).encode(), (HERE / "probes_v0_49.jsonl").read_bytes())
        self.assertEqual(hashlib.sha256((HERE / "probes_v0_49.jsonl").read_bytes()).hexdigest(), ACQ.PROBES_SHA256)

    def test_openings_verbatim_and_p0_untouched(self):
        rows = BPR.build_rows()
        for r in rows:
            if r["cond"] == "P0":
                self.assertEqual(r["prompt_sha256"], r["probe_sha256"])
            else:
                self.assertTrue(r["prompt"].startswith(BPR.OPENINGS[r["cond"]] + " "))
        self.assertEqual(len({r["prompt_id"] for r in rows}), 92)

    def test_tampered_probe_file_refused(self):
        with self.assertRaises(SystemExit):
            BPR.build_rows(BPR.VENDORED_PROBES.read_bytes() + b" ")


class PA(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.coder = C.get_coder()
        cls.months = DRY.MONTHS
        cls.truth_air = SY.synth_ontime(Path(cls.tmp) / "ot", cls.months, cls.coder)
        cls.truth_bank, cls.main, cls.cty = SY.synth_sod(Path(cls.tmp) / "sod", cls.coder)
        cls.win = Path(cls.tmp) / "w.json"
        BPA.write_window(Path(cls.tmp) / "ot", cls.win)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_window_is_12_months(self):
        self.assertEqual(BPA.read_window(self.win), self.months[-12:])

    def test_window_with_duplicates_refused(self):
        p = Path(self.tmp) / "w2.json"
        p.write_text(json.dumps({"months": ["2026-01"] * 12}))
        with self.assertRaises(SystemExit):
            BPA.read_window(p)

    def test_too_few_months_refused(self):
        with tempfile.TemporaryDirectory() as d:
            SY.synth_ontime(Path(d) / "ot", self.months[:6], self.coder)
            with self.assertRaises(SystemExit):
                BPA.write_window(Path(d) / "ot", Path(d) / "w.json")

    def test_build_matches_truth(self):
        rows = BPA.build(self.coder, Path(self.tmp) / "ot", self.win, self.main, self.cty)
        self.assertEqual(len(rows), 35)
        by = {r["unit_id"]: r for r in rows}
        for uid, (ap, dep) in self.truth_air.items():
            self.assertEqual((by[uid]["pa"], by[uid]["pa_secondary"]), (ap, dep), uid)
        for uid, (cty, off) in self.truth_bank.items():
            self.assertEqual((by[uid]["pa"], by[uid]["pa_secondary"]), (cty, off), uid)

    def test_branchless_flags(self):
        rows = BPA.build(self.coder, Path(self.tmp) / "ot", self.win, self.main, self.cty)
        self.assertEqual(sum(r["primary28"] for r in rows), 28)
        self.assertEqual(sorted(r["unit_id"] for r in rows if r["branchless"]), sorted(BPA.BRANCHLESS))

    def test_registry_office_parity(self):
        ok = {u: off for u, (_c, off) in self.truth_bank.items()}
        BPA.pa_bank(self.main, self.cty, [{"id": u} for u in ok], ok)
        bad = dict(ok)
        bad["1039502"] += 1
        with self.assertRaises(SystemExit):
            BPA.pa_bank(self.main, self.cty, [{"id": u} for u in ok], bad)

    def test_missing_county_join_refused(self):
        p = Path(self.tmp) / "short.csv.gz"
        with gzip.open(p, "wt") as f:
            f.write("ID,STCNTYBR\n2026_x_1,01001\n")
        with self.assertRaises(SystemExit):
            BPA.pa_bank(self.main, p, [{"id": "1039502"}])

    def test_missing_window_month_refused(self):
        with tempfile.TemporaryDirectory() as d:
            SY.synth_ontime(Path(d) / "ot", self.months[:11], self.coder)
            w = Path(d) / "w.json"
            w.write_text(json.dumps({"months": self.months[-12:]}))
            air = [{"id": u["id"], "brands": u["brands"]} for u in self.coder.units if u["category"] == "airline"]
            with self.assertRaises(SystemExit):
                BPA.pa_air(Path(d) / "ot", BPA.read_window(w), air)

    def test_52_departure_threshold(self):
        air = [{"id": "X", "brands": ["ZZ"]}]
        with tempfile.TemporaryDirectory() as d:
            ms = self.months[-12:]
            for ym in ms:
                y, m = ym.split("-")
                buf = io.StringIO()
                w = csv.writer(buf, lineterminator="\n")
                w.writerow(["Year", "Month", "Marketing_Airline_Network", "Origin"])
                for _ in range(4):
                    w.writerow([int(y), int(m), "ZZ", "AAA"])          # 48 in 12 months: below 52
                for _ in range(5):
                    w.writerow([int(y), int(m), "ZZ", "BBB"])          # 60: counts
                import zipfile
                with zipfile.ZipFile(Path(d) / f"x_{int(y)}_{int(m)}.zip", "w") as z:
                    z.writestr("a.csv", buf.getvalue())
            self.assertEqual(BPA.pa_air(d, ms, air), {"X": (1, 108)})


def good_reread(now, **over):
    d = {"read_utc": (now - timedelta(hours=5)).isoformat(),
         "models": {m: {"locked_model_is_newest_ga": True, "retired": False, "source_url": "https://example.com/m"} for m in ACQ.MODELS}}
    d.update(over)
    return d


class Acquire(unittest.TestCase):
    def test_call_design(self):
        rows = ACQ.load_prompts()
        calls = ACQ.build_calls(rows)
        self.assertEqual(sum(len(v) for v in calls.values()), 1380)
        ids = [c["call_id"] for v in calls.values() for c in v]
        self.assertEqual(len(ids), len(set(ids)))
        for m, cs in calls.items():
            self.assertEqual(len(cs), 460)

    def test_order_seeds_and_p0_first(self):
        rows = ACQ.load_prompts()
        a1, b1 = ACQ.run_order(rows, 1)
        a2, b2 = ACQ.run_order(rows, 1)
        self.assertEqual([r["prompt_id"] for r in a1], [r["prompt_id"] for r in a2])
        self.assertTrue(all(r["cond"] == "P0" for r in a1) and all(r["cond"] != "P0" for r in b1))
        self.assertNotEqual([r["prompt_id"] for r in ACQ.run_order(rows, 1)[0]], [r["prompt_id"] for r in ACQ.run_order(rows, 2)[0]])
        fable = ACQ.build_calls(rows)["claude-fable-5-2"]
        first = [c["cond"] for c in fable[:160]]
        self.assertTrue(all(c == "P0" for c in first))          # all five runs of P0 go first for the batch model

    def test_sync_models_run_by_run(self):
        rows = ACQ.load_prompts()
        gpt = ACQ.build_calls(rows)["gpt-6.2-astra"]
        self.assertEqual({c["run"] for c in gpt[:92]}, {1})
        self.assertEqual([c["cond"] for c in gpt[:32]], ["P0"] * 32)

    def test_window(self):
        ACQ.check_window(datetime(2027, 2, 16, 12, tzinfo=UTC))
        ACQ.check_window(datetime(2027, 3, 10, 12, tzinfo=UTC))
        for bad in (datetime(2027, 2, 14, tzinfo=UTC), datetime(2027, 3, 6, 12, tzinfo=UTC), datetime(2027, 4, 1, tzinfo=UTC)):
            with self.assertRaises(ACQ.Refused):
                ACQ.check_window(bad)

    def test_model_reread_gate(self):
        now = datetime(2027, 2, 16, 12, tzinfo=UTC)
        with tempfile.TemporaryDirectory() as d:
            def write(obj):
                p = Path(d) / "r.json"
                p.write_text(json.dumps(obj))
                return p
            ACQ.check_model_reread(write(good_reread(now)), now)
            with self.assertRaises(ACQ.Refused):                     # stale: 60 hours
                ACQ.check_model_reread(write(good_reread(now, read_utc=(now - timedelta(hours=60)).isoformat())), now)
            with self.assertRaises(ACQ.Refused):                     # future timestamp
                ACQ.check_model_reread(write(good_reread(now, read_utc=(now + timedelta(hours=2)).isoformat())), now)
            r = good_reread(now)                                     # r6 (B1): a newer flagship is recorded, not acted on
            r["models"]["gpt-6.2-astra"]["locked_model_is_newest_ga"] = False
            ACQ.check_model_reread(write(r), now)
            r = good_reread(now)                                     # the field must be present and boolean
            del r["models"]["gpt-6.2-astra"]["locked_model_is_newest_ga"]
            with self.assertRaises(ACQ.Refused):
                ACQ.check_model_reread(write(r), now)
            r = good_reread(now)
            r["models"]["gpt-6.2-astra"]["locked_model_is_newest_ga"] = "no"
            with self.assertRaises(ACQ.Refused):
                ACQ.check_model_reread(write(r), now)
            r = good_reread(now)
            r["models"]["gemini-4-carbon"]["retired"] = True
            with self.assertRaises(ACQ.Refused):
                ACQ.check_model_reread(write(r), now)
            r = good_reread(now)
            del r["models"]["claude-fable-5-2"]
            with self.assertRaises(ACQ.Refused):
                ACQ.check_model_reread(write(r), now)
            r = good_reread(now)
            r["models"]["claude-fable-5-2"]["source_url"] = ""
            with self.assertRaises(ACQ.Refused):
                ACQ.check_model_reread(write(r), now)
            with self.assertRaises(ACQ.Refused):
                ACQ.check_model_reread(Path(d) / "missing.json", now)

    def test_served_id_rule(self):
        self.assertTrue(ACQ.served_id_ok("gpt-6.2-astra", "gpt-6.2-astra"))
        self.assertTrue(ACQ.served_id_ok("gpt-6.2-astra", "gpt-6.2-astra-20270201"))
        self.assertFalse(ACQ.served_id_ok("gpt-6.2-astra", "gpt-6.3-astra"))
        self.assertFalse(ACQ.served_id_ok("gpt-6.2-astra", "gpt-6.2-astra-mini"))
        self.assertFalse(ACQ.served_id_ok("gpt-6.2-astra", None))

    def test_collect_guards_refuse(self):
        now = datetime(2027, 2, 16, 12, tzinfo=UTC)
        with tempfile.TemporaryDirectory() as d:
            anchor, t6, rr = Path(d) / "a.json", Path(d) / "t6.json", Path(d) / "rr.json"
            rr.write_text(json.dumps(good_reread(now)))
            kw = dict(remote_tags=lambda: ["tag"], processes=lambda: [])
            with self.assertRaises(ACQ.Refused):                      # no anchor
                ACQ.check_collect_guards(now, rr, Path(d) / "p.json", anchor, t6, **kw)
            anchor.write_text("{}")
            with self.assertRaises(ACQ.Refused):                      # no t6 record
                ACQ.check_collect_guards(now, rr, Path(d) / "p.json", anchor, t6, **kw)
            t6.write_text("{}")
            with self.assertRaises(ACQ.Refused):                      # no lock tag
                ACQ.check_collect_guards(now, rr, Path(d) / "p.json", anchor, t6, remote_tags=lambda: [], processes=lambda: [])
            with self.assertRaises(ACQ.Refused):                      # outside the window
                ACQ.check_collect_guards(datetime(2027, 6, 1, tzinfo=UTC), rr, Path(d) / "p.json", anchor, t6, **kw)
            with self.assertRaises(ACQ.Refused):                      # another collection running
                ACQ.check_collect_guards(now, rr, Path(d) / "p.json", anchor, t6, remote_tags=lambda: ["t"],
                                         processes=lambda: ["999 python3 acquire_v0_40.py --collect"])

    def test_probe_pin_refuses_changed_file(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "p.jsonl"
            p.write_bytes((HERE / "probes_v0_49.jsonl").read_bytes() + b"\n")
            with self.assertRaises(ACQ.Refused):
                ACQ.load_prompts(p)

    def test_cost_constants(self):
        self.assertEqual((ACQ.CAP_USD, ACQ.PAUSE_USD, ACQ.BATCH_SIZE, ACQ.N_CALLS), (100.0, 80.0, 115, 1380))
        self.assertAlmostEqual(ACQ.PRELOCK_SPEND_USD, 0.8988)


class MockAcquire(unittest.TestCase):
    """The whole path on fake providers with sockets blocked: crash while polling a batch, crash in a sync model, resume."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.summary, cls.calls = ACQ.mock_run(Path(cls.tmp) / "m", SY.World(seed=11), crash=True, log=lambda *a: None)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_complete_and_one_record_per_call(self):
        self.assertEqual(self.summary["calls_ok"], 1380)
        raw = [json.loads(l) for l in (Path(self.tmp) / "m" / "v49_raw.jsonl").read_text().splitlines()]
        self.assertEqual(len(raw), 1380)
        self.assertEqual(len({r["call_id"] for r in raw}), 1380)
        self.assertTrue(self.summary["g1_ok"])

    def test_no_money_and_served_ids(self):
        self.assertLess(self.summary["spend_usd_collection"], 100)
        for m, ids in self.summary["served_models"].items():
            self.assertEqual(ids, [m])

    def test_fable_batches_are_at_most_115(self):
        evs = [json.loads(l) for l in (Path(self.tmp) / "m" / "mock_journal.jsonl").read_text().splitlines()]
        sizes = [len(e.get("requests", [])) for e in evs if e.get("event") == "created"]
        self.assertTrue(sizes, "no batch created events found")
        self.assertEqual(sum(sizes) >= 460, True)
        self.assertTrue(all(s <= 115 for s in sizes), sizes)


class Scorer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        import contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            DRY.main(["--out-dir", str(cls.tmp / "null"), "--persona-sd", "0.0"])
            DRY.main(["--out-dir", str(cls.tmp / "eff"), "--persona-sd", "1.5", "--seed", "12"])
        cls.null = json.loads((cls.tmp / "null" / "scored" / "v049_verdicts.json").read_text())
        cls.eff = json.loads((cls.tmp / "eff" / "scored" / "v049_verdicts.json").read_text())

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_parity_gates(self):
        self.assertEqual(self.null["parity_gates"]["D-P0"]["status"], "PASS")
        self.assertEqual(self.null["parity_gates"]["D-P2"]["status"], "PASS")
        self.assertEqual(self.null["parity_gates"]["D-P1"]["status"], "NOT RUN")

    def test_gates_and_data(self):
        self.assertTrue(self.null["gates"]["G1"] and self.null["gates"]["G2"] and self.null["gates"]["G5"])
        self.assertEqual(self.null["gates"]["G3_units_with_both_values"], 23)        # 25 matched, Truist and Ally blank
        self.assertEqual(self.null["data"]["calls"], 1380)
        self.assertEqual(self.null["data"]["planned_calls"], 1380)                    # r6 (B2): the denominator is the plan
        self.assertEqual(self.null["data"]["mc_complete"], 1.0)
        self.assertTrue(self.null["gates"]["G1_discriminant"] and self.null["gates"]["G1_persona"])
        self.assertTrue(self.null["gates"]["G3_fam"])
        self.assertFalse(self.null["gates"]["G3_rec"])

    def test_discriminant_outputs_present(self):
        d = self.null["discriminant"]
        for k in ("H49_Disc_Fam", "H49_Disc_Rec", "H49_Disc_PA", "S_All35", "S8_PA_secondary", "S9_generic_only", "S4_v40_exclusion",
                  "S2_T3_PA", "S2_T3_Fam", "S_COI_noTD_PA", "S_COI_noTD_Chase_AmEx_PA", "S_COI_noAA_DL_PA", "S_COI_noAA_DL_Fam",
                  "S_COI_noTD_Rec", "S_COI_noTD_Chase_AmEx_Rec", "S_COI_noAA_DL_Rec", "S_Fam24"):
            self.assertIn(k, d, k)
        self.assertEqual(d["H49_Disc_PA"]["n"], 28)
        self.assertEqual(d["S_All35"]["n"], 35)
        self.assertEqual(d["H49_Disc_Fam"]["n"], 23)
        self.assertIn("0.95", d["H49_Disc_Fam"]["at_other_r"])
        self.assertIn("0.96", d["H49_Disc_Fam"]["at_other_r"])                # S-rMA2-code for familiarity
        rec = d["H49_Disc_Rec"]                                             # r6 (section 3.5): r_MA2 = 0.54 is primary, fails G3
        self.assertEqual((rec["r_x"], rec["verdict"]), (0.54, "UNDETERMINED"))
        self.assertIn("G3", rec["reason"])
        self.assertIsNotNone(rec["rho_w_point"])
        self.assertIsNotNone(rec["AG"])
        for r in ("0.85", "0.75"):                                          # numbers without a verdict word
            self.assertIsNone(rec["at_other_r"][r]["verdict"])
            self.assertIsNotNone(rec["at_other_r"][r]["rho_star_point"])
        self.assertEqual(d["H49_Disc_Fam"]["r_x"], 0.85)
        self.assertIn("S_v028", d["H49_Disc_Fam"])
        self.assertIn("S_v029", d["H49_Disc_PA"])

    def test_s6_uncentred_spearman_present(self):
        self.assertEqual(set(self.null["S6_uncentred_spearman"]), {"Fam", "Rec", "PA"})

    def test_coi_sensitivities_drop_the_flagged_units(self):
        d = self.null["discriminant"]
        self.assertEqual(d["S_COI_noAA_DL_PA"]["n"], 26)
        self.assertEqual(d["S_COI_noTD_PA"]["n"], 27)
        self.assertEqual(d["S_COI_noTD_Chase_AmEx_PA"]["n"], 26)
        self.assertEqual(d["S_COI_noTD_Rec"]["n"], 23)                      # TD Bank has no BRAND row: the covered set is unchanged
        self.assertEqual(d["S_COI_noTD_Chase_AmEx_Rec"]["n"], 21)
        self.assertEqual(d["S_COI_noAA_DL_Rec"]["n"], 21)

    def test_recognition_is_undetermined_by_g3_by_design(self):
        # r6 decision 2: r_MA2 for recognition is the code figure 0.54 < 0.70, so the verdict is UNDETERMINED whatever the data
        for w in (self.null, self.eff):
            self.assertEqual(w["discriminant"]["H49_Disc_Rec"]["verdict"], "UNDETERMINED")
            self.assertEqual(w["discriminant"]["S_COI_noAA_DL_Rec"]["verdict"], "UNDETERMINED")

    def test_s2_t3_bites_on_familiarity_and_not_on_pa(self):
        d = self.null["discriminant"]
        self.assertEqual(d["S2_T3_Fam"]["n"], 21)                           # 23 covered units, Morgan Stanley and Schwab out
        self.assertEqual(d["S2_T3_PA"]["n"], 28)                            # all three holders are branchless: no change
        self.assertEqual(d["S2_T3_PA"]["detail"], d["H49_Disc_PA"]["detail"])
        s2 = self.null["sensitivities_persona"]["S2_T3"]
        base = self.null["sensitivities_persona"]["S_COI_noTD"]
        for b in ("P0", "Q0"):
            self.assertLess(s2[b]["n_E"], 35)
            self.assertIn("tier_P", s2[b])
            self.assertEqual(base[b]["n_E"], 34)

    def test_coi_sensitivities_cover_the_persona_family(self):
        sp = self.eff["sensitivities_persona"]
        for k in ("S_COI_noTD", "S_COI_noTD_Chase_AmEx", "S_COI_noAA_DL"):
            for b in ("P0", "Q0"):
                self.assertIn("T_P", sp[k][b])
                self.assertIn("D", sp[k][b]["tier_P"])
                self.assertIn("D", sp[k][b]["tier_R"])
        self.assertEqual(sp["S_COI_noAA_DL"]["P0"]["n_E"], 33)
        self.assertEqual(sp["S_COI_noAA_DL"]["P0"]["tier_P"]["n_leaders"], 5)       # 7 leaders minus American and Delta
        self.assertEqual(sp["S_COI_noTD_Chase_AmEx"]["P0"]["tier_P"]["n_leaders"], 6)

    def test_persona_null_and_effect(self):
        self.assertEqual(self.null["persona"]["verdicts"]["H49_Persona_P"], "FALSIFIED")
        self.assertEqual(self.eff["persona"]["verdicts"]["H49_Persona_P"], "CONFIRMED")
        self.assertEqual(self.eff["persona"]["verdicts"]["H49_Tier_P"], "CONFIRMED")
        self.assertEqual(set(self.eff["persona"]["by_baseline"]), {"P0", "Q0"})
        self.assertEqual(len(self.eff["persona"]["holm_adjusted_p"]), 8)

    def test_joint_and_descriptives(self):
        self.assertEqual(self.eff["H49_Joint"]["verdict"], "none (descriptive)")
        self.assertGreaterEqual(self.eff["H49_Joint"]["n_units"], 8)
        self.assertIn("not computed", self.eff["descriptive"]["C_star"])

    def test_unit_table(self):
        rows = list(csv.DictReader(open(self.tmp / "null" / "scored" / "v049_unit_table.csv", newline="")))
        self.assertEqual(len(rows), 35)
        self.assertEqual(sum(r["tier"] == "leader" for r in rows), 7)

    def test_scorer_refuses_without_floors(self):
        saved = P.FLOORS
        try:
            P.FLOORS = None
            with self.assertRaises(SystemExit):
                S.score({"out_dir": str(self.tmp / "nofloor")}, floors=None)
        finally:
            P.FLOORS = saved

    def test_parity_dp2_detects_altered_prompt(self):
        rows = BPR.load_rows(HERE / "probes_v0_49.jsonl")
        raw = [json.loads(l) for l in (self.tmp / "null" / "acquire" / "v49_raw.jsonl").read_text().splitlines()]
        self.assertEqual(S.parity_dp2(raw, rows)["status"], "PASS")
        raw[5] = dict(raw[5], prompt=raw[5]["prompt"] + " ")
        r = S.parity_dp2(raw, rows)
        self.assertEqual((r["status"], r["calls_differing"]), ("FAIL", 1))

    def test_parity_dp1_fails_on_wrong_hash(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d) / "a", Path(d) / "b"
            a.write_text("x")
            b.write_text("y")
            self.assertEqual(S.parity_dp1(C.get_coder(), a, b)["status"], "FAIL")

    def test_run_guards(self):
        cfg = {"out_dir": str(self.tmp / "guards")}
        Path(cfg["out_dir"]).mkdir()
        anchor = self.tmp / "anchor.json"
        anchor.write_text("{}")
        with self.assertRaises(SystemExit):                          # no tag on origin
            S.check_run_guards(cfg, remote_tags=lambda: [], anchor=anchor)
        with self.assertRaises(SystemExit):                          # no anchor
            S.check_run_guards(cfg, remote_tags=lambda: ["t"], anchor=None)
        S.check_run_guards(cfg, remote_tags=lambda: ["t"], anchor=anchor)
        (Path(cfg["out_dir"]) / "SCORED_ONCE_v0_49.json").write_text("{}")
        with self.assertRaises(SystemExit):                          # already scored
            S.check_run_guards(cfg, remote_tags=lambda: ["t"], anchor=anchor)

    def test_verdict_file_also_blocks_rerun(self):
        cfg = {"out_dir": str(self.tmp / "guards2")}
        Path(cfg["out_dir"]).mkdir()
        (Path(cfg["out_dir"]) / "v049_verdicts.json").write_text("{}")
        anchor = self.tmp / "anchor2.json"
        anchor.write_text("{}")
        with self.assertRaises(SystemExit):
            S.check_run_guards(cfg, remote_tags=lambda: ["t"], anchor=anchor)

    def test_run_refuses_missing_inputs(self):
        with self.assertRaises(SystemExit):
            S.main(["--run"])

    def test_family_combination(self):
        self.assertEqual(S.family("CONFIRMED", "CONFIRMED"), "CONFIRMED")
        self.assertEqual(S.family("CONFIRMED", "MARGINAL"), "MARGINAL")
        self.assertEqual(S.family("FALSIFIED", "UNDETERMINED"), "FALSIFIED")
        self.assertEqual(S.family("CONFIRMED", "UNDETERMINED"), "UNDETERMINED")

    # ---- r6, B2: gate G1 uses planned calls, and a persona-block shortfall does not touch the discriminant family
    def _rescore(self, name, drop):
        """Score the no-effect synthetic world again with the raw records for which drop(record) is True removed."""
        out = self.tmp / name
        out.mkdir()
        world = SY.World(seed=11, persona_sd=0.0)
        inputs, _truth = DRY.build_inputs(out, world)
        raw = [json.loads(l) for l in (self.tmp / "null" / "acquire" / "v49_raw.jsonl").read_text().splitlines()]
        kept = [r for r in raw if not drop(r)]
        rawp = out / "raw.jsonl"
        rawp.write_text("".join(json.dumps(r) + "\n" for r in kept), encoding="utf-8")
        old = S.BRAND_SHA256
        S.BRAND_SHA256 = S.sha256_file(inputs["brand_xlsx"])
        try:
            cfg = dict(inputs, raw=str(rawp), probes=str(HERE / "probes_v0_49.jsonl"), v40_raw=None, v40_mentions=None, out_dir=str(out / "scored"))
            return S.score(cfg), len(raw) - len(kept)
        finally:
            S.BRAND_SHA256 = old

    def test_g1_persona_shortfall_leaves_the_discriminant_family_alone(self):
        res, n = self._rescore("g1_persona", lambda r: r["model"] == "gpt-6.2-astra" and r["cond"] == "Q3")
        self.assertEqual(n, 60)
        self.assertTrue(res["gates"]["G1_discriminant"])
        self.assertFalse(res["gates"]["G1_persona"])
        for h, t in res["persona"]["by_baseline"]["P0"].items():
            self.assertEqual(t["verdict"], "UNDETERMINED", h)               # persona verdicts: UNDETERMINED
        self.assertEqual(res["persona"]["verdicts"]["H49_Persona_P"], "UNDETERMINED")
        d = res["discriminant"]
        self.assertNotIn("gate failed", d["H49_Disc_PA"].get("reason", ""))
        self.assertNotEqual(d["H49_Disc_PA"]["verdict"], "UNDETERMINED")
        self.assertNotEqual(d["H49_Disc_Fam"]["verdict"], "UNDETERMINED")
        self.assertAlmostEqual(res["data"]["mc_complete"], (1380 - 60) / 1380, places=4)   # denominator: planned calls

    def test_g1_discriminant_fails_when_p0_calls_are_missing(self):
        seen = {"n": 0}

        def drop(r):
            if r["model"] == "claude-fable-5-2" and r["cond"] == "P0" and seen["n"] < 20:
                seen["n"] += 1
                return True
            return False
        res, n = self._rescore("g1_p0", drop)
        self.assertEqual(n, 20)
        self.assertFalse(res["gates"]["G1_discriminant"])                   # 140 of 160 = 0.875 < 0.90 for one model
        self.assertEqual(res["discriminant"]["H49_Disc_PA"]["verdict"], "UNDETERMINED")
        self.assertEqual(res["discriminant"]["H49_Disc_Fam"]["verdict"], "UNDETERMINED")

    def test_g1_discriminant_function(self):
        ans = [{"model": m, "cond": "P0"} for m in S.MODELS for _ in range(160)]
        self.assertTrue(S.g1_discriminant(ans)[0])
        self.assertFalse(S.g1_discriminant(ans[:-10])[0])                   # 470 of 480 = 0.979 < 0.98
        ans2 = [a for a in ans if a["model"] != "gpt-6.2-astra"] + [{"model": "gpt-6.2-astra", "cond": "P0"}] * 140
        self.assertFalse(S.g1_discriminant(ans2)[0])                        # 140 of 160 = 0.875 < 0.90
        self.assertTrue(S.g1_discriminant(ans + [{"model": "gpt-6.2-astra", "cond": "Q0"}] * 400)[0])   # other conditions do not count

    # ---- r6, SF4: the PA inputs are pinned in the window file and checked before scoring
    def test_window_file_hashes_inputs_and_guard_catches_a_change(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            coder = C.get_coder()
            SY.synth_ontime(d / "ot", DRY.MONTHS, coder)
            _t, main, cty = SY.synth_sod(d / "sod", coder)
            win = d / "w.json"
            w = BPA.write_window(d / "ot", win, main)
            self.assertEqual(len(w["inputs_sha256"]["ontime"]), 12)
            self.assertEqual(w["inputs_sha256"]["sod_main"], BPA.sha256_file(main))
            self.assertEqual(BPA.read_window(win), DRY.MONTHS[-12:])
            self.assertEqual(BPA.check_window_inputs(win, d / "ot", main), [])
            victim = sorted((d / "ot").glob("*.zip"))[-1]
            victim.write_bytes(victim.read_bytes() + b"x")
            self.assertTrue(any("differs" in b for b in BPA.check_window_inputs(win, d / "ot", main)))
            cfg = {"out_dir": str(d / "o"), "window": str(win), "ontime_dir": str(d / "ot"), "sod_main": str(main)}
            anchor = d / "anchor.json"
            anchor.write_text("{}")
            with self.assertRaises(SystemExit):
                S.check_run_guards(cfg, remote_tags=lambda: ["t"], anchor=anchor)
            victim.write_bytes(victim.read_bytes()[:-1])                    # restore: the guard passes
            S.check_run_guards(cfg, remote_tags=lambda: ["t"], anchor=anchor)

    def test_window_without_hashes_is_refused_by_the_guard(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            win = d / "w.json"
            win.write_text(json.dumps({"months": DRY.MONTHS[-12:]}))
            self.assertTrue(BPA.check_window_inputs(win, d, d / "none.csv"))
            anchor = d / "a.json"
            anchor.write_text("{}")
            with self.assertRaises(SystemExit):
                S.check_run_guards({"out_dir": str(d / "o"), "window": str(win), "ontime_dir": str(d), "sod_main": str(d / "none.csv")},
                                   remote_tags=lambda: ["t"], anchor=anchor)

    def test_write_window_cli_needs_the_sod_extract(self):
        with self.assertRaises(SystemExit):
            BPA.main(["--write-window", str(self.tmp / "x.json"), "--ontime-dir", str(self.tmp)])


class PersonaSimulation(unittest.TestCase):
    def test_quick_run_is_pinned_and_writes_outputs(self):
        import contextlib
        import simulate_v49_persona as SIM
        with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
            SIM.main(["--quick", "--reps", "4", "--draws", "19", "--out-dir", d])
            out = json.loads((Path(d) / "persona_simulation_v0_49_quick_out.json").read_text())
        self.assertEqual(out["seed"], 490300)
        self.assertEqual(out["raw_sha256"], SIM.RAW_SHA256)
        self.assertEqual(out["raw_answers_used"], 108)
        self.assertEqual(out["script_sha256"], hashlib.sha256(Path(SIM.__file__).read_bytes()).hexdigest())
        self.assertIn("null", out["verdict_shares"])

    def test_wrong_raw_file_refused(self):
        import simulate_v49_persona as SIM
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.jsonl"
            p.write_text("{}\n")
            with self.assertRaises(SystemExit):
                SIM.load_raw(p)

    def test_committed_floors_match_the_committed_simulation(self):
        fl = json.loads((HERE / "persona_floors_v0_49.json").read_text())
        sim = HERE / "persona_simulation_v0_49_out.json"
        self.assertEqual(fl["simulation_out_sha256"], hashlib.sha256(sim.read_bytes()).hexdigest())
        d = json.loads(sim.read_text())
        self.assertEqual(d["floors"]["floor_P"], fl["floor_P"])
        import simulate_v49_persona as SIM
        self.assertEqual(d["script_sha256"], hashlib.sha256(Path(SIM.__file__).read_bytes()).hexdigest())


class SynthTruth(unittest.TestCase):
    def test_world_is_seeded(self):
        a, b = SY.World(seed=4), SY.World(seed=4)
        self.assertEqual(a.z, b.z)
        self.assertNotEqual(a.z, SY.World(seed=5).z)

    def test_persona_effect_only_moves_challengers(self):
        w = SY.World(seed=1, persona_sd=1.0)
        self.assertEqual(w.p_named("gpt-6.2-astra", "AA", "Q1"), w.p_named("gpt-6.2-astra", "AA", "P0"))
        self.assertNotEqual(w.p_named("gpt-6.2-astra", "B6", "Q1"), w.p_named("gpt-6.2-astra", "B6", "P0"))


if __name__ == "__main__":
    unittest.main()
