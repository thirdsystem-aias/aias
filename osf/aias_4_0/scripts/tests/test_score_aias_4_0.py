#!/usr/bin/env python3
"""Synthetic-data tests for score_aias_4_0.py (AIAS 4.0 release scorer, written before the lock).

No program data are read and no release statistic is computed on real data: every score below is generated
here, and every repository used by the run-level tests is a scratch git repository in a temporary directory
(the only reads from the programme repository are the pinned locked scorers, as code). Run:

    python3 osf/aias_4_0/scripts/tests/test_score_aias_4_0.py
"""
import copy
import csv
import hashlib
import io
import json
import math
import os
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
import score_aias_4_0 as S  # noqa: E402

V13 = S.V13
SIZES = {"v0.19": 16, "v0.20": 24, "v0.21": 24, "v0.22": 24, "v0.23": 24}     # 112 units
SUB13 = {v: k for k, v in S.CODER_SUB.items()}


NAMED = {("v0.19", 15): "Denon", ("v0.20", 23): "Eucerin", ("v0.22", 21): "Chevrolet", ("v0.22", 22): "BMW",
         ("v0.22", 23): "Bentley", ("v0.23", 20): "S03"}   # the COI keys S-COI / SA drop


def all_keys():
    return [(c, NAMED.get((c, j), f"B{j:02d}")) for c, n in SIZES.items() for j in range(n)]


def world(seed, w_all=0.0, w_cov=0.0, w_p=0.0, g_rated=None, c_rated=None, mentions=None, t5_noise=3.0):
    """Synthetic units: latent P, C*, Cov*; G* built from latent mixing weights and discretised through o / g."""
    rng = np.random.default_rng(seed)
    units = {}
    for k in all_keys():
        lat = rng.normal(size=3)
        e = rng.normal()
        rest = max(0.0, 1.0 - w_all ** 2 - w_cov ** 2 - w_p ** 2)
        gl = w_all * lat.sum() / math.sqrt(3) + w_cov * lat[2] + w_p * lat[0] + math.sqrt(rest) * e
        g = int(rng.integers(6, 40))
        o = int(np.clip(round(g / (1.0 + math.exp(-1.5 * gl))), 0, g))
        rated = g_rated is None or k in g_rated
        P, C, Cov = (float(np.clip(50 + 18 * lat[i], 0, 100)) for i in range(3))
        u = {"P": P, "C": C if (c_rated is None or k in c_rated) else None, "Cov": Cov,
             "Cov_shr": float(np.clip(Cov + rng.normal() * 6, 0, 100)),
             "Cov_mid": float(np.clip(Cov + rng.normal() * 9, 0, 100)),
             "g": g if rated else int(rng.integers(0, 6)), "has_db": True, "house": False,
             "mentions": int(rng.integers(3, 40)) if mentions is None else mentions(k, rng)}
        u["o"] = min(o, u["g"])
        u["G"] = 100.0 * u["o"] / u["g"] if (rated and u["g"] >= 6) else None
        u.update(P5=float(np.clip(P + rng.normal() * t5_noise, 0, 100)),
                 C5=None if u["C"] is None else float(np.clip(u["C"] + rng.normal() * t5_noise, 0, 100)),
                 g5=u["g"], o5=u["o"], G5=u["G"], G_noGem=u["G"], Gpool=u["G"])
        units[k] = u
    return units


def core(units, n_perm=0, h6=None, centred=True):
    return S.dissociation_core(units, S.PRIMARY_SEEDS, n_perm, 0, centred, h6)


def cls_of(units, g4=None):
    return S.class_block(core(units), g4 or {"rows": []})["class"]


def find_world(target, grid, tries=40):
    for seed in range(tries):
        for kw in grid:
            u = world(1000 + seed, **kw)
            if cls_of(u) == target:
                return u
    raise AssertionError(f"no synthetic world reached class {target}")


class TestLockedCode(unittest.TestCase):
    def test_pins_loaded_from_git(self):
        for name in ("score_v1_10", "score_v1_14", "score_aias_6_0_preview", "score_v1_12", "score_v1_13"):
            self.assertIn(name, S.LOADED)
            self.assertEqual(S.LOADED[name]["git_blob"], S.LOCKED_CODE[name]["blob"])
            self.assertEqual(len(S.LOADED[name]["sha256"]), 64)

    def test_aias_3_0_code_for_cov_shr_loads_at_its_pin(self):
        # N5: Cov*_shr is built with AIAS 3.0's own code as it ran at 776099b (code only; no data read here)
        m = S.load_locked("score_aias_3_0")
        self.assertEqual(S.LOADED["score_aias_3_0"]["git_blob"], "ed3e07396ffda604024fdff7ff149e1a51027659")
        self.assertTrue(S.LOADED["score_aias_3_0"]["commit"].startswith("776099b"))
        self.assertEqual((m.FLOOR, m.KAPPA_FULL), (14, 14))
        self.assertTrue(callable(m.cov_from_table) and callable(m.load_world))

    def test_seeds_as_section_2(self):
        self.assertEqual(S.SEEDS["H4_G_Joint"], 404001)
        self.assertEqual([S.SEEDS[n] for n in ("H4_G_P_U4", "H4_G_C_U4", "H4_G_Cov_U4")], [404002, 404003, 404004])
        self.assertEqual((S.SEEDS["calibration_bootstrap"], S.SEEDS["calibration_selection_bootstrap"],
                          S.SEEDS["dissociation_bootstrap"]), (404010, 404011, 404020))
        self.assertEqual([S.SENS_SEEDS[s] for s in S.SENS_ORDER], list(range(404030, 404039)))
        self.assertEqual(len(S.CANDIDATE_ORDER), 8)


class TestCandidates(unittest.TestCase):
    def test_add4_mod4(self):
        self.assertAlmostEqual(S.composite4(40, 60, None, 80, "ADD4"), 60.0)
        self.assertAlmostEqual(S.composite4(40, None, None, None, "ADD4"), 40.0)
        self.assertAlmostEqual(S.composite4(40, 100, None, 0, "MOD4"), 40 * 1.0 * 0.5 * 0.5)
        self.assertIsNone(S.composite4(None, 50, 50, 50, "ADD4"))

    def test_shrink_floor_and_category_mean(self):
        units = {("v0.19", "a"): {"g": 4, "o": 1, "has_db": True}, ("v0.19", "b"): {"g": 6, "o": 6, "has_db": True},
                 ("v0.19", "c"): {"g": 0, "o": 0, "has_db": True}, ("v0.19", "d"): {"g": 9, "o": 9, "has_db": False}}
        gbar = S.g_category_means(units)["v0.19"]
        self.assertAlmostEqual(gbar, 100 * 7 / 10)            # d has no D_b: excluded
        sh = S.g_shrink_map(units)
        w = 4 / (4 + 6)
        self.assertAlmostEqual(sh[("v0.19", "a")], w * 25.0 + (1 - w) * gbar)
        self.assertIsNone(sh[("v0.19", "c")])                  # g = 0: NOT RATED, never imputed
        self.assertIsNone(sh[("v0.19", "d")])                  # no D_b: NOT RATED
        fl = S.g_floor_map(units, 6)
        self.assertIsNone(fl[("v0.19", "a")])
        self.assertEqual(fl[("v0.19", "b")], 100.0)
        self.assertEqual(S.g_floor_map(units, 3)[("v0.19", "a")], 25.0)

    def test_r1_coverage_inputs_are_released_cov_and_cov_shr(self):
        # r1 section 4.3: Cov* as AIAS 3.0 released it, or Cov*_shr; never Cov*_mid; nothing depends on 3.0's selection
        u = world(3)
        self.assertEqual(S.COV_RULES, ("Cov*", "Cov*_shr"))
        k = next(iter(u))
        self.assertEqual(S.cov_candidate(u, "Cov*")[k], u[k]["Cov"])
        self.assertEqual(S.cov_candidate(u, "Cov*_shr")[k], u[k]["Cov_shr"])
        with self.assertRaises(KeyError):
            S.cov_candidate(u, "Cov*_mid")
        self.assertEqual(S.CANDIDATE_NAMES[0], "ADD4 | Cov* | G* FLOOR")
        self.assertEqual(len(set(S.CANDIDATE_NAMES)), 8)
        self.assertFalse(hasattr(S, "cov_rules_from_3_0"))


class TestNotRatedNeverImputed(unittest.TestCase):
    def test_units_unchanged_and_sets_exclude_not_rated(self):
        u = world(7, g_rated=set(all_keys()[::2]), c_rated=set(all_keys()[::3]))
        before = copy.deepcopy(u)
        S.calibration(u, n_boot=0)
        c = core(u)
        self.assertEqual(u, before)                            # nothing written back, nothing filled in
        k4 = S.u4_keys(u)
        self.assertTrue(all(u[k]["G"] is not None and u[k]["C"] is not None for k in k4))
        self.assertEqual(len(k4), sum(1 for k in u if u[k]["G"] is not None and u[k]["C"] is not None))
        t = S.rho_pair({k: v["G"] for k, v in u.items()}, {k: v["P"] for k, v in u.items()})
        self.assertEqual(t["n"], sum(1 for v in u.values() if v["G"] is not None))
        self.assertLessEqual(c["U4"]["n"], len(k4))


class TestJointTest(unittest.TestCase):
    def test_r_adj_matches_manual_regression_and_seed(self):
        u = world(11, w_all=0.5)
        keys = S.u4_keys(u)
        old = S.P6.I_SEEDS["G"]
        r = S.joint_test(u, keys, 404001, 20)
        self.assertEqual(S.P6.I_SEEDS["G"], old)               # the Preview's seed table restored
        self.assertEqual(r["perm_seed"], 404001)
        g = np.array([k[0] for k in keys])
        cols = [S.V12.centred_within_ranks(np.array([u[k][f] for k in keys], float), g) for f in ("G", "P", "C", "Cov")]
        y, X = cols[0], np.column_stack(cols[1:])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        r2 = 1 - float((y - X @ beta) @ (y - X @ beta)) / float(y @ y)
        n, c = len(keys), 5
        r_adj = math.sqrt(max(0.0, 1 - (1 - r2) * (n - c) / (n - c - 3)))
        self.assertAlmostEqual(r["R_adj"], r_adj, places=12)
        self.assertEqual(r["j"], 3)


class TestClasses(unittest.TestCase):
    def test_class_rule_table(self):
        W = S.SEP_WORDS
        for g2 in W:
            for g3 in W:
                c = S.classify(g2, g3)["class"]
                if "FALSIFIED" in (g2, g3):
                    self.assertEqual(c, "C")
                elif g2 == "UNDETERMINED":
                    self.assertEqual(c, "U")
                elif g2 == "MARGINAL" or g3 in ("MARGINAL", "UNDETERMINED"):
                    self.assertEqual(c, "B")
                else:
                    self.assertEqual(c, "A")
        self.assertEqual(S.classify("CONFIRMED", "CONFIRMED", [{"pair": "CovxG", "partner": "Cov", "rho": -0.5}])["class"], "C")
        self.assertEqual(S.classify("CONFIRMED", "CONFIRMED", [{"pair": "RxG", "partner": "R", "rho": 0.9}])["class"], "A")
        self.assertEqual(S.classify("CONFIRMED", "CONFIRMED", [{"pair": "PxG", "partner": "P", "rho": 0.45}])["class"], "A")

    def test_class_A_reachable(self):
        u = find_world("A", [dict()])
        self.assertEqual(S.class_block(core(u), {"rows": []})["HEADLINE"], S.CLASS_TEXT["A"]["HEADLINE"])

    def test_class_B_reachable(self):
        u = find_world("B", [dict(w_cov=0.45), dict(w_all=0.45), dict(w_cov=0.55)])
        b = S.class_block(core(u), {"rows": []})
        self.assertTrue(b["fill"]["overlap"])

    def test_class_C_reachable(self):
        find_world("C", [dict(w_all=0.95), dict(w_cov=0.9)])

    def test_class_C_from_preview_row(self):
        u = find_world("A", [dict()])
        g4 = S.preview_rows({"K": ["P", "C"], "descriptive_marginal_pairs": {
            "PxG": {"rho": 0.55, "n": 42, "verdict": "FALSIFIED"}, "CxG": {"rho": 0.1, "n": 40, "verdict": "CONFIRMED"}}})
        self.assertEqual(g4["G_in_K"], False)
        self.assertEqual(S.class_block(core(u), g4)["class"], "C")

    def test_U4_below_floor_is_undetermined_class_U(self):
        # the locked bound's shape: 33 units rated on G* and Cov* (10 / 5 / 8 / 5 / 5); one v0.20 unit not rated on C*
        per = {"v0.19": 10, "v0.20": 5, "v0.21": 8, "v0.22": 5, "v0.23": 5}
        g_rated = {(c, f"B{j:02d}") for c, n in per.items() for j in range(n)}
        c_rated = set(all_keys()) - {("v0.20", "B00")}
        u = world(5, g_rated=g_rated, c_rated=c_rated)
        c = core(u)
        self.assertEqual(c["U4"]["n"], 32)
        self.assertEqual(c["H4_G_Joint"]["n"], 28)             # v0.20 (4 units) leaves every U4 statistic
        self.assertEqual(c["H4_G_Joint"]["verdict"], "UNDETERMINED")
        b = S.class_block(c, {"rows": []})
        self.assertEqual(b["class"], "U")
        self.assertIn("28 brands in 4 categories", b["fill"]["cause"])


class TestH6Carry(unittest.TestCase):
    def test_carry_and_parity_halt(self):
        per = {"v0.19": 10, "v0.20": 5, "v0.21": 8, "v0.22": 5, "v0.23": 5}
        g_rated = {(c, f"B{j:02d}") for c, n in per.items() for j in range(n)}
        u = world(9, g_rated=g_rated)
        c0 = core(u)
        keys = c0["_pair_keys"]["H4_G_Cov_U4"]
        rho = c0["pairs"]["H4_G_Cov_U4"]["rho_w"]
        c1 = core(u, h6={"rho": rho, "n": 33, "verdict": "MARGINAL", "keys": keys})
        self.assertEqual(c1["pairs"]["H4_G_Cov_U4"]["verdict"], "MARGINAL")
        self.assertIn("carried", c1["pairs"]["H4_G_Cov_U4"]["source"])
        # r1 R1 (c): the carried statistic reproduces within 0.01 (strict); beyond it the run halts
        c_in = core(u, h6={"rho": rho + 0.009, "n": 33, "verdict": "MARGINAL", "keys": keys})
        self.assertIn("carried", c_in["pairs"]["H4_G_Cov_U4"]["source"])
        with self.assertRaises(S.Halt):
            core(u, h6={"rho": rho + 0.0101, "n": 33, "verdict": "MARGINAL", "keys": keys})
        with self.assertRaises(S.Halt):
            core(u, h6={"rho": rho, "n": 34, "verdict": "MARGINAL", "keys": keys})     # n exact
        c2 = core(u, h6={"rho": 0.0, "n": 33, "verdict": "MARGINAL", "keys": keys[1:]})   # other set: not carried
        self.assertEqual(c2["pairs"]["H4_G_Cov_U4"]["source"], "AIAS 4.0")


class TestCalibration(unittest.TestCase):
    def test_candidate_composite_reported_not_adopted(self):
        u = world(21)
        out = S.calibration(u, n_boot=0)
        self.assertEqual(out["n_candidates"], 8)
        comp = out["composite"]
        self.assertEqual(comp["outcome"], "CANDIDATE COMPOSITE")
        self.assertIsNotNone(comp["selected"])
        self.assertFalse(comp["adopted"])
        self.assertEqual(comp["not_adopted_reason"], S.NOT_ADOPTED_REASON)

    def test_no_composite(self):
        u = world(22, w_p=0.97)                                # G* ranks brands as Presence does: K1_4 fails
        out = S.calibration(u, n_boot=0)
        comp = out["composite"]
        self.assertEqual(comp["outcome"], "NO COMPOSITE")
        self.assertIsNone(comp["selected"])
        self.assertTrue(all(not r["K1_4"]["pass"] for r in out["candidates"]))
        self.assertIn(comp["min_abs_rho_A_P"]["candidate"], S.CANDIDATE_NAMES)

    def test_ties_go_to_the_simpler_choice(self):
        u = world(23, t5_noise=0.0)                            # t5 = t4: every criterion is 1.0 -> all tied
        comp = S.calibration(u, n_boot=0)["composite"]
        passing = [r["candidate"] for r in S.calibration(u, n_boot=0)["candidates"] if r["passes_all"]]
        self.assertEqual(comp["selected"]["candidate"], sorted(passing, key=S.CANDIDATE_NAMES.index)[0])
        if len(passing) == 8:
            self.assertEqual(comp["selected"]["candidate"], "ADD4 | Cov* | G* FLOOR")

    def test_r1_tie_is_inclusive_and_order_is_floor_cov_add(self):
        # r1 section 4.5: criterion >= best - 0.01 is tied (inclusive); FLOOR over SHRINK, Cov* over Cov*_shr,
        # ADD4 over MOD4; a non-finite criterion cannot be selected
        crit = {"ADD4 | Cov* | G* FLOOR": 0.80, "MOD4 | Cov* | G* FLOOR": 0.95, "ADD4 | Cov*_shr | G* FLOOR": 0.96,
                "MOD4 | Cov*_shr | G* FLOOR": float("nan"), "ADD4 | Cov* | G* SHRINK": 0.97,
                "MOD4 | Cov* | G* SHRINK": 0.90, "ADD4 | Cov*_shr | G* SHRINK": 0.90,
                "MOD4 | Cov*_shr | G* SHRINK": 0.90}
        rows = [{"candidate": S.cand_name(c), "low_count_rule_G": c[0], "coverage_input": c[1], "form": c[2],
                 "partial_retest_A_t4_t5": {"rho_w": crit[S.cand_name(c)]}} for c in S.CANDIDATE_ORDER]
        top, tied = S.select_tied(rows)
        self.assertEqual(top, 0.97)
        # 0.96 is exactly best - 0.01: tied (inclusive); 0.95 is not; FLOOR (Grounding) beats SHRINK first
        self.assertEqual([r["candidate"] for r in tied], ["ADD4 | Cov*_shr | G* FLOOR", "ADD4 | Cov* | G* SHRINK"])
        crit.update({"MOD4 | Cov*_shr | G* FLOOR": float("inf"), "ADD4 | Cov*_shr | G* FLOOR": 0.97,
                     "ADD4 | Cov* | G* FLOOR": 0.965, "MOD4 | Cov* | G* FLOOR": 0.97})
        rows = [dict(r, partial_retest_A_t4_t5={"rho_w": crit[r["candidate"]]}) for r in rows]
        _, tied = S.select_tied(rows)                       # Cov* over Cov*_shr, then ADD4 over MOD4
        self.assertEqual(tied[0]["candidate"], "ADD4 | Cov* | G* FLOOR")
        self.assertNotIn("MOD4 | Cov*_shr | G* FLOOR", [r["candidate"] for r in tied])   # inf: not finite

    def test_r3_selected_and_min_fields_no_best(self):
        # r1 section 2.1 R3: composite.selected = {candidate, rho_A_P, criterion, n}; min_abs_rho_A_P labelled;
        # CAL_RHO_AP and W1 name the selected candidate (CANDIDATE) or the smallest of the eight (NO COMPOSITE)
        out = S.calibration(world(21), n_boot=0)
        comp = out["composite"]
        self.assertEqual(set(comp["selected"]), {"candidate", "rho_A_P", "criterion", "n"})
        row = next(r for r in out["candidates"] if r["candidate"] == comp["selected"]["candidate"])
        self.assertEqual(comp["selected"]["rho_A_P"], row["K2_4"]["rho_w"])
        self.assertEqual(comp["selected"]["criterion"], row["partial_retest_A_t4_t5"]["rho_w"])
        self.assertEqual(comp["min_abs_rho_A_P"]["label"], "smallest of the eight")
        self.assertEqual(comp["min_abs_rho_A_P"]["value"],
                         min(abs(r["K2_4"]["rho_w"]) for r in out["candidates"]))
        self.assertEqual(out["CAL_RHO_AP"]["candidate"], comp["selected"]["candidate"])
        self.assertEqual(out["CAL_RHO_AP"]["value"], abs(row["K2_4"]["rho_w"]))
        self.assertIn(comp["selected"]["candidate"], out["W1_composite_sentence"])
        self.assertEqual(S.forbidden_fields(out), [])
        no = S.calibration(world(22, w_p=0.97), n_boot=0)
        self.assertEqual(no["CAL_RHO_AP"]["basis"], "smallest of the eight")
        self.assertEqual(no["CAL_RHO_AP"]["candidate"], no["composite"]["min_abs_rho_A_P"]["candidate"])
        self.assertEqual(no["W1_composite_sentence"], S.W1["NO COMPOSITE"])
        # a sentence naming another candidate refuses to be written
        bad = copy.deepcopy(out)
        other = next(c for c in S.CANDIDATE_NAMES if c != comp["selected"]["candidate"])
        bad["W1_composite_sentence"] = S.W1["CANDIDATE COMPOSITE"].replace("[candidate]", other)
        with self.assertRaises(S.Halt):
            S.check_sentences(bad)
        bad = copy.deepcopy(out)
        bad["CAL_RHO_AP"]["candidate"] = other
        with self.assertRaises(S.Halt):
            S.check_sentences(bad)
        self.assertEqual(S.forbidden_fields({"composite": {"best": 1}, "x": [{"stepped_up": 2}]}),
                         ["composite.best", "x[0].stepped_up"])

    def test_k3_windfall(self):
        pos = {k: i for i, k in enumerate(all_keys())}
        u = world(24, mentions=lambda k, rng: 0 if pos[k] % 3 == 0 else (1 if pos[k] % 3 == 1 else 20))
        for k, v in u.items():
            if v["mentions"] == 0:
                v["P"], v["G"], v["C"], v["Cov"] = 5.0, None, None, None
            elif v["mentions"] == 1:
                v["P"], v["G"], v["C"], v["Cov"] = 10.0, 100.0, None, 100.0     # one mention buys a high score
        G4 = S.g_candidate(u, "FLOOR")
        Cv = S.cov_candidate(u, "Cov*")
        A = S.composite_map(u, G4, Cv, "ADD4")
        k3 = S.constraints4(u, G4, Cv, A)["K3_4"]
        self.assertFalse(k3["pass"])
        self.assertGreater(k3["dA"], k3["dP"] + 5)


class TestR2Intervals(unittest.TestCase):
    def test_interval_rule(self):
        # r1 section 2.1 R2 (ii)-(iv): finite draws >= 9,500 of 10,000 -> percentile kept; else null with the label
        ok = S.interval_r2({"ci95": [0.1, 0.2], "n_draws": 9500, "dropped_nonfinite": 500}, 10000, 404020)
        self.assertEqual(ok["ci95"], [0.1, 0.2])
        self.assertEqual((ok["n_draws"], ok["dropped_nonfinite"]), (9500, 500))
        no = S.interval_r2({"ci95": [0.1, 0.2], "n_draws": 9499, "dropped_nonfinite": 501}, 10000, 404020)
        self.assertIsNone(no["ci95"])
        self.assertEqual(no["label"], "not computable (501 of 10,000 draws non-finite)")
        z = S.interval_r2({"ci95": [0.0, 0.3], "n_draws": 10, "dropped_nonfinite": 0}, 10, 1, draws_at_zero=4)
        self.assertAlmostEqual(z["share_of_draws_at_0"], 0.4)
        self.assertTrue(z["report_only"])

    def test_joint_and_pair_intervals_on_u4(self):
        u = world(31)
        c = S.dissociation_core(u, S.PRIMARY_SEEDS, 0, 40, True, None)
        iv = c["H4_G_Joint"]["interval"]
        self.assertEqual(iv["seed"], 404020)
        self.assertIn("share_of_draws_at_0", iv)
        self.assertEqual(iv["n_draws"] + iv["dropped_nonfinite"], 40)
        for t in c["pairs"].values():
            self.assertEqual(set(t["interval"]) >= {"ci95", "n_draws", "dropped_nonfinite"}, True)
        self.assertEqual(S.forbidden_fields(c), [])


class TestGateAndSQ(unittest.TestCase):
    def test_mq_gate_refuses_unless_pass(self):
        cfg = S.CONFIG
        ok = {"status": "RUN", "prereg_tag": cfg["v1.22"]["lock_tag"]}
        self.assertTrue(S.mq_gate(ok, "PASS", cfg)["ok"])
        for gb in ("FAIL", "MARGINAL", "UNDETERMINED", None):
            with self.assertRaises(S.Refused):
                S.mq_gate(ok, gb, cfg)
        with self.assertRaises(S.Refused):
            S.mq_gate({"status": "NOT_RUN_PENDING", "prereg_tag": cfg["v1.22"]["lock_tag"]}, "PASS", cfg)

    def test_sq_curly_count(self):
        rec = lambda i, t, m="gpt-6-astra": {"call_id": f"c{i}", "condition": "S1", "phase": "B", "model_requested": m,
                                            "served_model": m, "status": "ok", "text": t, "run": 1, "substrate": "v20"}
        recs = [rec(1, "Try Paula’s Choice"), rec(2, "Paula's Choice and Paula’s Choice"),
                rec(3, "L‘Oréal Paris", "gemini-4-argon"), rec(4, "nothing")]
        c = S.sq_curly_count(recs)
        self.assertEqual(c["Paula's Choice"]["total"], 1)
        self.assertEqual(c["L'Oréal Paris"]["by_model"], {"gemini-4-argon": 1})

    def test_sensitivities_listed_and_never_change_primary(self):
        u = world(31)
        g4 = {"rows": []}
        c = core(u)
        prim = S._brief(c, g4)
        sens = S.sensitivities(u, g4, n_perm=0)
        self.assertEqual([k for k in sens if k != "seeds"], S.SENS_ORDER)
        self.assertEqual(set(sens["SC"]), set(SIZES))
        self.assertEqual(set(sens["SI"]), {"floor_3", "floor_10"})
        self.assertEqual(sens["SA"]["U4_n"], c["U4"]["n"] - 1)
        ch = S.verdict_changes(prim, sens)
        self.assertTrue(all(set(x) == {"sensitivity", "test", "primary", "under_sensitivity"} for x in ch))
        again = S._brief(core(u), g4)                          # the primary is unchanged by the sensitivities
        self.assertEqual(again["class"], prim["class"])
        self.assertEqual(again["H4_G_Joint"]["R_adj"], prim["H4_G_Joint"]["R_adj"])
        self.assertEqual(again["pairs"], prim["pairs"])


# ===========================================================================
# Run-level tests on a scratch git repository holding synthetic inputs at the configured paths
# ===========================================================================
N3 = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-argon")
CLASSES_MD = ("# synthetic source classes\n\n```classes:multi_suffix\nco.uk\n```\n\n"
              "```classes:redirect_hosts\nvertexaisearch.cloud.google.com\n```\n\n"
              "```classes:news\nexample-news.com\n```\n\n```classes:retailer\nexample-shop.com\n```\n")


def _git(d, *a):
    return subprocess.run(["git", "-C", str(d), *a], check=True, capture_output=True, text=True).stdout.strip()


def _put(root, rel, data):
    p = Path(root) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))


def _csv(header, rows):
    s = io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return s.getvalue()


def _fmt(v):
    return "" if v is None else repr(float(v))


def _sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode("utf-8")).hexdigest()


def _blob(b):
    b = b if isinstance(b, bytes) else b.encode("utf-8")
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


PREREG_TEXT = "synthetic pre-registration (r1 stand-in)\n"


# score_v0_45.score() unit-table columns, in its order (pis for t4 S0, t4 S1, t5 S0, t5 S1; phis; P)
V45_COLUMNS = ["substrate", "brand", "pi_t4_S0", "pi_t4_S1", "pi_t5_S0", "pi_t5_S1", "phi_t4_S0",
               "phi_partition_t4_S0", "phi_t5_S0", "phi_partition_t5_S0", "P_t4_S0", "P_t5_S0"]


def make_t5_calls(rng, keys, first_call=None, served_mismatch=0):
    """Synthetic t5 Phase B calls (N3, S0 and S1, runs 1-3, six frames per substrate) and their coded rows
    (v0.42 coder columns). served_mismatch: that many S0 calls served by another model ID (excluded by N27's rule)."""
    by_sub = {}
    for c, b in keys:
        by_sub.setdefault(c, []).append(b)
    raw, coded, i = [], {s: [] for s in S.SUBSTRATES_V13}, 0
    start = first_call or "2099-01-01T00:00:00Z"     # after any test's tag unless a test sets it
    for c, brands in by_sub.items():
        for m in N3:
            for cond in ("S0", "S1"):
                for run in (1, 2, 3):
                    for f in range(6):
                        i += 1
                        cid = f"t5-{i}"
                        served = m if not (served_mismatch and cond == "S0" and i % 97 == 0) else m + "-other"
                        if served != m:
                            served_mismatch -= 1
                        raw.append({"call_id": cid, "condition": cond, "phase": "B", "model_requested": m,
                                    "served_model": served, "status": "ok", "text": "an answer", "run": run,
                                    "substrate": SUB13[c], "started_utc": start})
                        for b in brands:
                            coded[SUB13[c]].append([cid, c, b, m, cond, run, f"p{f}", f"f{f}",
                                                    int(rng.uniform() < 0.25)])
    return raw, coded


def make_repo(tmp, gb="PASS", class30="A", tamper_gstar=False, seed=3, procs=None, cov_shr_tamper=False,
              t5_first_call=None, lock_text=PREREG_TEXT, late_stage1=False, t5_served_mismatch=0,
              t5_pi_tamper=False, anchor_style="files", anchor_tamper=False, preview_pg_rho=0.2):
    """Scratch repository: synthetic t4 S1 answers, v1.13-style verdicts computed with v1.13's own functions, v1.12 /
    AIAS 3.0 / v0.45 / v1.22 files with the configured paths, a locked pre-registration tag and anchor."""
    root = Path(tmp)
    _git(root, "init", "-q")
    _git(root, "config", "user.email", "t@example.invalid")
    _git(root, "config", "user.name", "test")
    cfg = copy.deepcopy(S.CONFIG)
    for k in ("v1.22", "v1.13", "v1.12", "v0.45", "preview", "sq"):
        cfg[k]["ref"] = "inputs"
    cfg["sq"]["v112_ref"] = "inputs"
    cfg["v0.42"]["raw_ref"] = cfg["v0.42"]["scored_ref"] = "inputs"
    cfg["v1.22"]["g_stats_t5"] = "osf/methodology/v1_22/outputs/stage1/g_stats_t5_synthetic.csv"
    cfg["v1.22"]["g_star_pool"] = "osf/methodology/v1_22/outputs/stage1/g_star_pool_synthetic.csv"
    cfg["u4_expected"] = None                       # the U4 = 32 guard has its own test
    cfg["process_list"] = (lambda: list(procs)) if procs is not None else (lambda: [])
    cfg["prereg_text"]["git_blob"] = _blob(PREREG_TEXT)
    rng = np.random.default_rng(seed)
    keys = all_keys()
    for name in ("score_v1_13", "score_v1_12"):        # the pinned scorers at the paths the readers blob-check
        spec = S.LOCKED_CODE[name]
        _put(root, spec["path"], subprocess.run(["git", "-C", str(S.ROOT), "show", f"{spec['ref']}:{spec['path']}"],
                                                check=True, capture_output=True).stdout)
    # D_b list (v1.13 registry shape): two defunct automotive units without a domain
    dom = {k: f"brand{i:03d}-site.com" for i, k in enumerate(keys)}
    nodb = {("v0.22", "B00"), ("v0.22", "B01")}
    map_rows = [[SUB13[c], b, b, b, "NONE" if (c, b) in nodb else "RESOLVED", "" if (c, b) in nodb else dom[(c, b)],
                 "", "synthetic", "", ""] for c, b in keys]
    map_csv = _csv(["substrate", "brand_id", "brand", "coder_key", "status", "domain", "aliases", "source",
                    "ambiguity", "runner_decision"], map_rows)
    _put(root, cfg["v1.13"]["unit_map"], map_csv)
    _put(root, cfg["v1.13"]["classes"], CLASSES_MD)
    # t4 S1 answers and coded Phase B rows
    records, coded = [], {s: [] for s in S.SUBSTRATES_V13}
    i = 0
    for c, b in keys:
        q = rng.uniform(0.05, 0.95)
        for _ in range(int(rng.integers(0, 16))):
            i += 1
            m = N3[int(rng.integers(0, 3))]
            src = []
            if rng.uniform() < 0.85:
                src.append({"url": f"https://www.{dom[(c, b)]}/p" if rng.uniform() < q else
                            "https://example-news.com/a", "title": "t"})
            text = "Paula’s Choice is named here" if (c == "v0.20" and i % 17 == 0) else "an answer"
            records.append({"call_id": f"t4-{i}", "condition": "S1", "phase": "B", "model_requested": m,
                            "served_model": m, "status": "ok", "text": text, "run": int(rng.integers(1, 4)),
                            "substrate": SUB13[c], "provider": "x", "search": {"sources": src}})
            coded[SUB13[c]].append([f"t4-{i}", c, b, m, "S1", 1, "p", "f", 1])
    _put(root, cfg["v0.42"]["raw"], "".join(json.dumps(r) + "\n" for r in records))
    hdr = ["call_id", "substrate", "brand", "model", "condition", "run", "probe_id", "frame_id", "mentioned"]
    for s in S.SUBSTRATES_V13:
        _put(root, f"{cfg['v0.42']['coded_dir']}/{s}_phase_b.csv", _csv(hdr, coded[s]))
        _put(root, f"{cfg['sq']['coded_dir']}/{s}_phase_b.csv", _csv(hdr, coded[s]))
    # v1.13 statistics with v1.13's own functions (so that MQ_Parity (a) holds by construction)
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "c.md").write_text(CLASSES_MD, encoding="utf-8")
        (Path(d) / "m.csv").write_text(map_csv, encoding="utf-8")
        classes, units13 = V13.load_classes(Path(d) / "c.md"), V13.load_brand_domains(Path(d) / "m.csv")
    stats = S.g_pipeline(records, [dict(zip(hdr, map(str, r))) for s in coded.values() for r in s], units13, classes, N3)
    # v1.12 unit table (and its S-Q copy) and AIAS 3.0's profile (parity (c) holds by construction)
    P = {k: float(rng.uniform(0, 100)) for k in keys}
    C = {k: (float(rng.uniform(40, 100)) if rng.uniform() < 0.7 else None) for k in keys}
    cov = {k: (float(rng.uniform(20, 80)) if rng.uniform() < 0.6 else None) for k in keys}
    cov_shr = {k: (cov[k] if cov[k] is not None else float(rng.uniform(40, 60))) for k in keys}
    cov_mid = {k: (None if cov[k] is None else float(np.clip(cov[k] + rng.normal() * 5, 0, 100))) for k in keys}
    ment = {k: int(rng.integers(0, 30)) for k in keys}
    v112_csv = _csv(
        ["substrate", "brand", "cov_star", "rated", "cov_star_mid_S8", "cov_star_N3", "P_comparator",
         "C_star_comparator", "t4_mentions_N3_S0"],
        [[c, b, _fmt(cov[(c, b)]), int(cov[(c, b)] is not None), _fmt(cov_mid[(c, b)]), _fmt(cov[(c, b)]),
          _fmt(P[(c, b)]), _fmt(C[(c, b)]), ment[(c, b)]] for c, b in keys])
    _put(root, cfg["v1.12"]["unit_table"], v112_csv)
    _put(root, cfg["sq"]["v112_unit_table"], v112_csv)
    s30 = cfg["aias_3_0"]
    prof = _csv(["substrate", "brand", "P", "C_star", "Cov_star", "P_defined", "C_rated", "Cov_rated", "in_U3",
                 "label"],
                [[c, b, _fmt(P[(c, b)]), _fmt(C[(c, b)]), _fmt(cov[(c, b)]), 1, int(C[(c, b)] is not None),
                  int(cov[(c, b)] is not None), 0, "synthetic"] for c, b in keys])
    cal30 = json.dumps({"primary": {"composite": {
        "verdict": "CANDIDATE COMPOSITE", "selected": "ADD3 | Cov* | SHRINK", "adopted": False,
        "sentence": "One combined score (ADD3 | Cov* | SHRINK) passed (synthetic)."}}})
    dis30 = json.dumps({"CLASS": {"class": class30, "G2": "CONFIRMED", "G3": "not issued"}})
    _put(root, s30["profile"], prof)
    _put(root, s30["calibration"], cal30)
    _put(root, s30["dissociation"], dis30)
    cfg["aias_3_0"]["sha256"] = {"profile": _sha(prof), "calibration": _sha(cal30), "dissociation": _sha(dis30)}
    shr_map = {k: cov_shr[k] for k in keys}
    flo_map = {k: (cov[k] + (1e-6 if cov_shr_tamper and cov[k] is not None else 0.0)) if cov[k] is not None else None
               for k in keys}
    cfg["cov_shr_provider"] = lambda root_, cfg_, coding: {"Cov_shr": shr_map, "Cov_floor_rebuilt": flo_map,
                                                           "source": {"code": "synthetic stub", "coding": coding}}
    # v1.13 verdict file, with H6 computed by v1.13's functions on (G*, Cov*_N3)
    gs = V13.gstar_map(stats)
    cov13 = {(SUB13[c], b): cov[(c, b)] for c, b in keys}
    leg = V13.sep_leg(gs, cov13, 113006, 0, 0)
    units_doc = {f"{k[0]}|{k[1]}": dict(v, house_portal_domain=(k == ("v20", "B05"))) for k, v in stats.items()}
    if tamper_gstar:
        k0 = next(k for k, v in units_doc.items() if v["rated"])
        units_doc[k0]["G_star"] += 1.0
    _put(root, cfg["v1.13"]["verdicts"], json.dumps({
        "phase": "v1.13", "stage": "C1", "panel_models": list(N3), "dropped_models": [], "units": units_doc,
        "gate": {"verdict": "MARGINAL"},
        "stage_C2": {"coverage": {"H6_Sep_Coverage": V13.sep_verdict([leg]), "leg": leg}}}, default=str))
    # t5: v0.45 unit table, v1.22's HB2 file, g / o at t5, G*_pool
    # v0.45 writes its unit table in score_v0_45.score()'s columns (no mention count, N27); its coded t5 Phase B
    # tables and raw calls are what the mention count is derived from
    t5_raw, t5_coded = make_t5_calls(rng, keys, t5_first_call, served_mismatch=t5_served_mismatch)
    _put(root, cfg["v0.45"]["t5_raw"], "".join(json.dumps(r) + "\n" for r in t5_raw))
    for s in S.SUBSTRATES_V13:
        _put(root, f"{cfg['v0.45']['coded_dir']}/{s}_phase_b.csv", _csv(hdr, t5_coded[s]))
    excl5, _ = S.V12.t4_excluded(t5_raw)
    rows5 = [dict(zip(hdr, r), run=int(r[5])) for s in t5_coded.values() for r in s]
    k5, a5 = S.V12.t4_counts(rows5, excl5)
    pi5 = S.V12.pi_hat_t4(k5, a5, keys)
    if t5_pi_tamper:
        pi5[keys[0]] = (pi5[keys[0]] if math.isfinite(pi5[keys[0]]) else 0.0) + 0.01
    rows45, rows_g5, rows_go, rows_pool = [], [], [], []
    for (c, b) in keys:
        st = stats[(SUB13[c], b)]
        p5 = pi5[(c, b)]
        rows45.append([c, b, "", "", _fmt(p5 if math.isfinite(p5) else None), "", "", "", _fmt(rng.uniform(0, 9)),
                       "defined" if rng.uniform() < 0.8 else "zero", _fmt(P[(c, b)]),
                       _fmt(P[(c, b)] + rng.normal() * 3)])
        rows_g5.append([c, b, _fmt(st["G_star"] if st["rated"] else None)])
        rows_go.append([c, b, st["g"], st["o"] if st["o"] is not None else ""])
        rows_pool.append([c, b, _fmt(st["G_star"] if st["g"] >= 3 and st["G_star"] is not None else None)])
    _put(root, cfg["v0.45"]["unit_table"], _csv(V45_COLUMNS, rows45))
    _put(root, cfg["v1.22"]["g_star_t5"], _csv(["substrate", "brand", "value"], rows_g5))
    _put(root, cfg["v1.22"]["g_stats_t5"], _csv(["substrate", "brand", "g", "o"], rows_go))
    _put(root, cfg["v1.22"]["g_star_pool"], _csv(["substrate", "brand", "value"], rows_pool))
    stage1 = json.dumps({
        "phase": "v1.22", "stage": 1, "status": "RUN", "prereg_tag": cfg["v1.22"]["lock_tag"],
        "verdicts": {"GB": gb, "HB1": "CONFIRMED", "HB2": "CONFIRMED", "HB3": "UNDETERMINED", "HB4": "CONFIRMED"},
        "results": {"HB2": {"rho_pw": 0.61, "n": 38}}})
    if not late_stage1:
        _put(root, cfg["v1.22"]["stage1"], stage1)
    # the Preview's results file as its --run writes it: K at the top, its tests under "structure" (N29)
    _put(root, cfg["preview"]["results"], json.dumps({
        "phase": "AIAS 6.0 Preview", "K": ["P", "C", "Cov"], "structure": {
            "K": ["P", "C", "Cov"], "S_tests": {"PxC": {"rho": 0.1, "n": 80, "verdict": "CONFIRMED"}},
            "descriptive_marginal_pairs": {
                "PxG": {"rho": preview_pg_rho, "n": 40, "verdict": "CONFIRMED"},
                "CovxG": {"rho": -0.3, "n": 33, "verdict": "MARGINAL"}}}}))
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "synthetic inputs")
    _git(root, "tag", "inputs")
    _git(root, "tag", s30["ref"])
    # the lock: pre-registration, manifest, tag, then the anchor naming the tag's commit
    pre, dev = cfg["prereg_text"]["path"], cfg["deviations"]
    _put(root, pre, lock_text)
    _put(root, dev, "Entry 0\n")
    man = "".join(f"{hashlib.sha256((root / f).read_bytes()).hexdigest()}  {f}\n" for f in sorted([pre, dev]))
    _put(root, cfg["manifest"], man)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "lock")
    _git(root, "tag", "-a", cfg["prereg_tag"], "-m", "lock")
    cfg["prereg_text"]["lock_commit"] = _git(root, "rev-parse", "HEAD")    # the scratch lock, not fffb9f8
    anchor = {"tag": cfg["prereg_tag"], "commit": _git(root, "rev-parse", "HEAD")}
    if anchor_style == "legacy":
        anchor["lock_manifest_sha256"] = hashlib.sha256(man.encode()).hexdigest()
    else:      # the schema the real lock wrote (git_anchor_aias_4_0.json at 2334c05)
        anchor["files"] = [{"path": f, "sha256": hashlib.sha256((root / f).read_bytes()).hexdigest(),
                            "git_blob": _blob((root / f).read_bytes())} for f in sorted([pre, dev])]
        anchor["files"].append({"path": cfg["manifest"], "git_blob": _blob(man)})
        if anchor_tamper:
            anchor["files"][0]["sha256"] = "0" * 64
    _put(root, cfg["anchor"], json.dumps(anchor))
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "anchor")
    if late_stage1:                                   # v1.22's Stage 1 committed after the lock (as GB will be)
        _put(root, cfg["v1.22"]["stage1"], stage1)
        _git(root, "add", "-A")
        subprocess.run(["git", "-C", str(root), "commit", "-q", "-m", "stage 1"], check=True, capture_output=True,
                       env=dict(os.environ, GIT_COMMITTER_DATE="2030-01-01T00:00:00+00:00",
                                GIT_AUTHOR_DATE="2030-01-01T00:00:00+00:00"))
        _git(root, "tag", "stage1")
        cfg["v1.22"]["ref"] = "stage1"
    return root, cfg


def _outputs(root, cfg):
    od = root / cfg["out_dir"]
    return sorted(str(p.relative_to(od)) for p in od.rglob("*") if p.is_file()) if od.exists() else []


class TestRuns(unittest.TestCase):
    def test_end_to_end_once_each_and_overwrite_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d)
            cal = S.run("calibration", root, cfg, n_perm=30, n_boot=30)
            self.assertIn(cal["composite"]["outcome"], ("NO COMPOSITE", "CANDIDATE COMPOSITE"))
            self.assertEqual(len(cal["candidates"]), 8)
            self.assertTrue(cal["checks"]["MQ_Parity"]["ok"])
            self.assertEqual(cal["checks"]["MQ_Gate"]["GB"], "PASS")
            self.assertTrue(cal["checks"]["MQ_Blind"]["ok"])
            self.assertEqual(cal["checks"]["MQ_PreT5"]["case"], "before")
            self.assertTrue(cal["checks"]["MQ_Concurrent"]["ok"])
            self.assertEqual(cal["W1_AIAS_3_0"]["sentence"], "One combined score (ADD3 | Cov* | SHRINK) passed (synthetic).")
            self.assertEqual(cal["S_Q"]["status"], "computed (rows); selection not computed")
            self.assertEqual(S.forbidden_fields(cal), [])
            log = json.loads((root / cfg["out_dir"] / "inputs_read_aias_4_0_calibration.json").read_text())
            self.assertTrue(all(len(v["sha256"]) == 64 and len(v["git_blob"]) == 40 for v in log["inputs"].values()))
            self.assertEqual(log["prereg_implemented"], S.PREREG_IMPLEMENTED)
            dis = S.run("dissociation", root, cfg, n_perm=30, n_boot=30)
            self.assertIn(dis["class"]["class"], ("A", "B", "C", "U"))
            self.assertEqual(dis["S_Q"]["status"], "computed")
            self.assertEqual(dis["S_Q"]["coding_sensitive"], [])        # identical S-Q tables: no label moves
            self.assertEqual(dis["S_Q"]["U4_n_SQ"], dis["U4"]["n"])
            self.assertGreater(dis["S_Q"]["curly_only_S1_answers"]["Paula's Choice"]["total"], 0)
            self.assertTrue(dis["G4_preview_rows"]["issued"])
            self.assertNotIn("status", dis["sensitivities"]["SG"])
            self.assertNotIn("status", dis["sensitivities"]["SJ"])
            self.assertTrue(dis["checks"]["MQ_SQ4"]["ok"])
            self.assertEqual(S.forbidden_fields(dis), [])
            cl = S.run("class", root, cfg)
            self.assertEqual(cl["class"]["class"], dis["class"]["class"])
            self.assertEqual(cl["CAL_RHO_AP"], cal["CAL_RHO_AP"])
            for doc in (cal, dis, cl):
                self.assertEqual(doc["prereg_implemented"]["version"], "r1")
                self.assertEqual(doc["prereg_implemented"]["text_commit"], "f6c022a47b7d6403f1d3806b921142326e5ac6bc")
            for mode in ("calibration", "dissociation", "class"):
                with self.assertRaises(S.Refused):
                    S.run(mode, root, cfg, n_perm=10, n_boot=10)

    def test_gate_refuses_fail_marginal_undetermined(self):
        for gb in ("FAIL", "MARGINAL", "UNDETERMINED"):
            with self.subTest(gb=gb), tempfile.TemporaryDirectory() as d:
                root, cfg = make_repo(d, gb=gb)
                with self.assertRaises(S.Refused):
                    S.run("calibration", root, cfg, n_perm=10, n_boot=10)
                # nothing computed: only the MQ_Concurrent record (section 2.1 R4) is in outputs/
                self.assertTrue(all(p.startswith("mq_concurrent/") for p in _outputs(root, cfg)))

    def test_parity_failure_halts_before_any_statistic(self):
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d, tamper_gstar=True)
            with self.assertRaises(S.Halt) as cm:
                S.run("dissociation", root, cfg, n_perm=10, n_boot=10)
            self.assertNotIsInstance(cm.exception, S.Refused)
            self.assertIn("MQ_Parity", str(cm.exception))
            out = root / cfg["out_dir"]
            self.assertFalse((out / cfg["out_names"]["dissociation"]).exists())
            self.assertEqual(len(list((out / "halts").glob("halt_dissociation_*.json"))), 1)

    def test_lock_and_aias_3_0_class_C_refuse(self):
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d)
            (root / S.PHASE_DIR / "prereg" / "PRE_REGISTRATION_aias_4_0.md").write_text("edited after the lock\n")
            with self.assertRaises(S.Refused) as cm:
                S.run("calibration", root, cfg, n_perm=10, n_boot=10)
            self.assertIn("MQ_Lock", str(cm.exception))
            self.assertEqual(_outputs(root, cfg), [])                 # refused before the lock: nothing written
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d, class30="C")
            with self.assertRaises(S.Refused) as cm:
                S.run("dissociation", root, cfg, n_perm=10, n_boot=10)
            self.assertIn("G5", str(cm.exception))

    def test_no_tag_refuses_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d)
            _git(root, "tag", "-d", cfg["prereg_tag"])
            with self.assertRaises(S.Refused):
                S.run("dissociation", root, cfg, n_perm=10, n_boot=10)
            self.assertEqual(_outputs(root, cfg), [])


class TestR1Changes(unittest.TestCase):
    """One test (or more) per rule changed r0 -> r1, synthetic only."""

    def test_prereg_version_recorded_and_locked_text_must_match(self):
        self.assertEqual(S.PREREG_IMPLEMENTED["version"], "r1")
        self.assertEqual(S.PREREG_IMPLEMENTED["git_blob"], "218e013537b34281fca17610ec060f2c341d5602")
        self.assertEqual(S.CONFIG["prereg_text"]["git_blob"], S.PREREG_IMPLEMENTED["git_blob"])
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d, lock_text="a locked text that is not r1\n")
            with self.assertRaises(S.Refused) as cm:
                S.run("calibration", root, cfg, n_perm=10, n_boot=10)
            self.assertIn("bring the scorer to the locked text", str(cm.exception))
            self.assertEqual(_outputs(root, cfg), [])

    def test_r1_repro_rule_tolerances(self):
        rp = S.Repro()
        rp.score("a", 1.0, 1.0 + 5e-10)
        rp.stat("b", 0.3, 0.3 + 0.004537810711995299)        # AIAS 3.0's largest v1.12 difference: passes, listed
        self.assertEqual(rp.bad, [])
        self.assertEqual([w["path"] for w in rp.within], ["b"])
        rp.score("c", 1.0, 1.0 + 2e-9)
        rp.stat("d", 0.3, 0.31)
        rp.exact("e", 33, 32)
        rp.score("f", None, 1.0)
        self.assertEqual(len(rp.bad), 4)
        self.assertEqual(S.REPRO_RULE_4["per_unit_scores_and_counts_abs_diff_le"], 1e-9)
        self.assertEqual(S.REPRO_RULE_4["statistics_abs_diff_lt"], 0.01)

    def test_r1_pinned_3_0_files_and_cov_shr_parity(self):
        with tempfile.TemporaryDirectory() as d:          # a 3.0 output that differs from its pin halts
            root, cfg = make_repo(d)
            cfg["aias_3_0"]["sha256"]["profile"] = "0" * 64
            with self.assertRaises(S.Halt) as cm:
                S.run("calibration", root, cfg, n_perm=10, n_boot=10)
            self.assertIn("SHA-256", str(cm.exception))
        with tempfile.TemporaryDirectory() as d:          # 3.0's rebuilt Cov* 1e-6 away from the released one
            root, cfg = make_repo(d, cov_shr_tamper=True)
            with self.assertRaises(S.Halt) as cm:
                S.run("calibration", root, cfg, n_perm=10, n_boot=10)
            self.assertIn("Cov*_shr source", str(cm.exception))
        self.assertEqual(S.CONFIG["aias_3_0"]["sha256"]["profile"],
                         "4dfbc915a229ef3a43313577dd111999c28252385d8db50e2f849e09d7fb77af")
        self.assertEqual(S.CONFIG["aias_3_0"]["columns"], {"P": "P", "C": "C_star", "Cov": "Cov_star"})

    def test_r1_profile_flags_exact(self):
        class Rd:
            def __init__(self, text):
                self.b = text.encode()

            def read(self, ref, path):
                return self.b
        s = copy.deepcopy(S.CONFIG["aias_3_0"])
        s["sha256"] = {}
        hdr = "substrate,brand,P,C_star,Cov_star,P_defined,C_rated,Cov_rated\n"
        good = S.read_3_0_profile(Rd(hdr + "v0.19,A,50.0,,40.0,1,0,1\n"), s)
        self.assertEqual(good[("v0.19", "A")]["C"], None)
        self.assertEqual(good[("v0.19", "A")]["Cov"], 40.0)
        with self.assertRaises(S.Halt):                     # a value where the flag says NOT RATED
            S.read_3_0_profile(Rd(hdr + "v0.19,A,50.0,60.0,40.0,1,0,1\n"), s)

    def test_r4_mq_concurrent(self):
        procs = [(1, 0, "/sbin/launchd"), (100, 1, "zsh -ic python3 score_aias_4_0.py --calibration"),
                 (101, 100, "python3 osf/aias_4_0/scripts/score_aias_4_0.py --calibration"),
                 (200, 1, "python3 osf/v45/scripts/acquire_v0_45.py --collect"),
                 (300, 1, "python3 judge_t5_v1_21.py --run"), (400, 1, "python3 score_aias_3_0.py --dissociation"),
                 (500, 1, "python3 osf/methodology/v1_22/scripts/reaudit_v1_22.py"), (600, 1, "vim notes.md")]
        r = S.mq_concurrent(procs, own_pid=101)
        self.assertEqual(sorted(m["pid"] for m in r["matches"]), [200, 300, 400, 500])   # self and parent ignored
        self.assertFalse(r["ok"])
        self.assertEqual(set(r["patterns"]), set(S.CONCURRENT_PATTERNS))
        self.assertTrue(S.mq_concurrent(procs[:3] + procs[-1:], own_pid=101)["ok"])
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d, procs=[(os.getpid(), 1, "python3 -m unittest"),
                                            (7, 1, "python3 acquire_v1_22.py")])
            with self.assertRaises(S.Refused) as cm:
                S.run("dissociation", root, cfg, n_perm=10, n_boot=10)
            self.assertIn("MQ_Concurrent", str(cm.exception))
            rec = [p for p in _outputs(root, cfg) if p.startswith("mq_concurrent/")]
            self.assertEqual(len(rec), 1)
            self.assertEqual(len(_outputs(root, cfg)), 1)       # nothing else written
            body = json.loads((root / cfg["out_dir"] / rec[0]).read_text())
            self.assertEqual(body["matches"][0]["pid"], 7)
            self.assertIn("utc", body)

    def test_r5_below_floor_printed_and_listed_apart(self):
        # U4's counted shape 9 / 5 / 8 / 5 / 5: every SC row leaves <= 27 units -> UNDETERMINED by construction
        per = {"v0.19": 9, "v0.20": 5, "v0.21": 8, "v0.22": 5, "v0.23": 5}
        g_rated = {(c, f"B{j:02d}") for c, n in per.items() for j in range(n)}
        u = world(41, g_rated=g_rated)
        c = core(u)
        self.assertEqual(c["U4"]["n"], 32)
        sens = S.sensitivities(u, {"rows": []}, n_perm=0)
        for cat, row in sens["SC"].items():
            j = row["H4_G_Joint"]
            self.assertEqual(j["verdict"], "UNDETERMINED")
            self.assertEqual(j["label"], S.BELOW_FLOOR_LABEL)
            self.assertTrue(S._f(j["R_adj"]))                    # still computed: n - c - 3 >= 1
            for t in row["pairs"].values():
                self.assertEqual(t["verdict"], "UNDETERMINED")
                self.assertTrue(S._f(t["rho_w"]))
                self.assertEqual(t["label"], S.BELOW_FLOOR_LABEL)
        ch = S.verdict_changes(S._brief(c, {"rows": []}), sens)
        sc = [x for x in ch if x["sensitivity"].startswith("SC") and x["test"] != "class"]
        if c["H4_G_Joint"]["verdict"] != "UNDETERMINED":
            self.assertTrue(sc)
        self.assertTrue(all(x["kind"] == "UNDETERMINED by the floor" for x in sc))
        self.assertEqual(S.joint_descriptive({}, [])["descriptive_note"], "R_adj not computable (n - c - 3 = -3)")

    def test_u4_below_floor_joint_prints_r_adj(self):
        per = {"v0.19": 10, "v0.20": 5, "v0.21": 8, "v0.22": 5, "v0.23": 5}
        g_rated = {(c, f"B{j:02d}") for c, n in per.items() for j in range(n)}
        u = world(5, g_rated=g_rated, c_rated=set(all_keys()) - {("v0.20", "B00")})
        j = core(u)["H4_G_Joint"]
        self.assertEqual((j["verdict"], j["n"], j["categories"]), ("UNDETERMINED", 28, 4))
        self.assertTrue(S._f(j["R_adj"]))
        self.assertIsNone(j["p_perm"])
        self.assertIn("0.766", j["precision_note"])

    def test_mq_pret5_cases(self):
        f = S.mq_pret5
        self.assertEqual(f("2026-12-02T20:00:00-06:00", "2026-12-03T06:00:05+00:00", None, None)["case"], "before")
        self.assertEqual(f("2026-12-02T20:00:00-06:00", None, None, None)["case"], "before")
        r = f("2026-12-03T08:00:00+00:00", "2026-12-03T06:00:05Z", "2026-12-08T00:00:00Z", "2026-12-06T12:00:00Z")
        self.assertEqual((r["case"], r["label"]), ("after_unscored", S.T5_LABELS["after_unscored"]))
        r = f("2026-12-07T08:00:00+00:00", "2026-12-03T06:00:05Z", None, "2026-12-06T12:00:00Z")
        self.assertEqual(r["case"], "after_scored")
        with tempfile.TemporaryDirectory() as d:             # a late tag refuses until DEVIATIONS names MQ_PreT5
            root, cfg = make_repo(d, t5_first_call="2026-01-01T00:00:00Z", late_stage1=True)
            with self.assertRaises(S.Refused) as cm:
                S.run("calibration", root, cfg, n_perm=10, n_boot=10)
            self.assertIn("MQ_PreT5", str(cm.exception))
            with open(root / cfg["deviations"], "a", encoding="utf-8") as fh:
                fh.write("Entry 1: MQ_PreT5 times (synthetic)\n")
            cal = S.run("calibration", root, cfg, n_perm=10, n_boot=10)
            self.assertEqual(cal["checks"]["MQ_PreT5"]["case"], "after_unscored")
            self.assertEqual(cal["candidates"][0]["partial_retest_A_t4_t5"]["label"], S.T5_LABELS["after_unscored"])
        with tempfile.TemporaryDirectory() as d:             # after a scored commit: --calibration refuses (Q1)
            root, cfg = make_repo(d, t5_first_call="2026-01-01T00:00:00Z")
            with open(root / cfg["deviations"], "a", encoding="utf-8") as fh:
                fh.write("Entry 1: MQ_PreT5 times (synthetic)\n")
            # v1.22's Stage 1 (in the synthetic inputs) was committed before the tag
            with self.assertRaises(S.Refused) as cm:
                S.run("calibration", root, cfg, n_perm=10, n_boot=10)
            self.assertIn("split-half", str(cm.exception))

    def test_u4_count_other_than_32_needs_a_deviations_entry(self):
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d)
            cfg["u4_expected"] = 32
            with self.assertRaises(S.Refused) as cm:
                S.run("dissociation", root, cfg, n_perm=10, n_boot=0)
            msg = str(cm.exception)
            self.assertIn("section 5.1", msg)
            n = int(msg.split("U4 = ")[1].split(",")[0])
            self.assertNotEqual(n, 32)
            self.assertFalse((root / cfg["out_dir"] / cfg["out_names"]["dissociation"]).exists())
            with open(root / cfg["deviations"], "a", encoding="utf-8") as fh:
                fh.write(f"Entry 1: U4 = {n} (synthetic)\n")
            dis = S.run("dissociation", root, cfg, n_perm=10, n_boot=0)
            self.assertTrue(dis["checks"]["U4_count"]["logged_in_DEVIATIONS"])
            self.assertEqual(dis["U4"]["counted_r0b"], 32)

    def test_g4_status_when_preview_puts_g_into_k(self):
        g4 = S.preview_rows({"K": ["P", "C", "Cov", "G"], "S_tests": {"PxG": {"rho": 0.9, "n": 40}},
                             "I_tests": {"G": {"R_adj": 0.4}}, "status": {"G": "PARTLY DISTINCT"}})
        self.assertTrue(g4["G_in_K"])
        c = S.classify("CONFIRMED", "CONFIRMED", g4["rows"], g4["status_G"], True)
        self.assertEqual(c["class"], "B")                  # PARTLY DISTINCT -> B; the S-test row is not class-bearing
        self.assertEqual(S.classify("CONFIRMED", "CONFIRMED", [], "NOT DISTINCT", True)["class"], "C")
        self.assertEqual(S.classify("UNDETERMINED", "CONFIRMED", [], "PARTLY DISTINCT", True)["class"], "U")
        self.assertEqual(S.classify("CONFIRMED", "CONFIRMED", [], "DISTINCT", True)["class"], "A")
        self.assertEqual(S.classify("CONFIRMED", "CONFIRMED", [], "NOT DISTINCT", False)["class"], "A")

    def test_sj_is_cov_mid(self):
        u = world(51)
        s = S.sensitivities(u, {"rows": []}, n_perm=0)["SJ"]
        swapped = {k: dict(v, Cov=v["Cov_mid"]) for k, v in u.items()}
        self.assertEqual(s["pairs"]["H4_G_Cov_U4"]["rho_w"],
                         S._brief(S.dissociation_core(swapped, S._seed_all(S.SENS_SEEDS["SJ"]), 0), {"rows": []})
                         ["pairs"]["H4_G_Cov_U4"]["rho_w"])
        self.assertIn("Cov*_mid", s["note"])

    def test_coi_key_and_g5_reader(self):
        self.assertIn(("v0.23", "S03"), S.COI_UNITS)
        self.assertNotIn(("v0.23", "Jack Daniel's"), S.COI_UNITS)
        u = world(52)
        self.assertEqual(S.sensitivities(u, {"rows": []}, n_perm=0)["S-COI"]["U4_n"],
                         core({k: v for k, v in u.items() if k not in set(S.COI_UNITS)})["U4"]["n"])

    def test_sq_block_mq_sq4_refusal_keeps_primary(self):
        u = world(53)
        prim = S._brief(core(u), {"rows": []})
        r = S.sq_block(None, prim, {"rows": []}, 0, None, "MQ_SQ4: G*_t4 does not reproduce")
        self.assertEqual(r["status"], "refused (MQ_SQ4)")
        r = S.sq_block(u, prim, {"rows": []}, 0, None)
        self.assertEqual((r["status"], r["U4_n_SQ"], r["coding_sensitive"]), ("computed", prim["U4_n"], []))
        self.assertTrue(r["both_waves_mapped_together"])
        self.assertIn("not computed", S._sq_t5_status({"v0.45_sq": None}))
        with self.assertRaises(S.Halt):
            S._sq_t5_status({"v0.45_sq": {"ref": "x"}})


class TestPreregCommitPinned(unittest.TestCase):
    def test_lock_commit_is_fffb9f8_and_another_commit_refuses(self):
        self.assertEqual(S.PREREG_COMMIT, "fffb9f860e172361bab3ec415225620e904a76c1")
        self.assertEqual(S.CONFIG["prereg_text"]["lock_commit"], S.PREREG_COMMIT)
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d)
            cfg["prereg_text"]["lock_commit"] = S.PREREG_COMMIT     # the scratch tag names another commit
            with self.assertRaises(S.Refused) as cm:
                S.run("calibration", root, cfg, n_perm=10, n_boot=10)
            self.assertIn("MQ_Lock", str(cm.exception))


class TestN30ShrinkAtT5(unittest.TestCase):
    def test_shrink_rows_not_computable_without_t5_g_and_o(self):
        u = world(61)
        for v in u.values():
            v["g5"] = v["o5"] = None
        cal = S.calibration(u, n_boot=0)
        for r in cal["candidates"]:
            crit = r["partial_retest_A_t4_t5"]
            if r["low_count_rule_G"] == "SHRINK":
                self.assertIsNone(crit["rho_w"])
                self.assertIn("N30", crit["label"])
            else:
                self.assertTrue(math.isfinite(crit["rho_w"]))
        sel = cal["composite"]["selected"]
        if sel:
            self.assertIn("G* FLOOR", sel["candidate"])
        with_go = S.calibration(world(61), n_boot=0)
        self.assertTrue(all(math.isfinite(r["partial_retest_A_t4_t5"]["rho_w"]) for r in with_go["candidates"]))


class TestN29PreviewNesting(unittest.TestCase):
    def test_rows_read_under_structure_and_flat(self):
        rows = {"PxG": {"rho": 0.2, "n": 40, "verdict": "CONFIRMED"}, "CxG": {"rho": 0.1, "n": 40, "verdict": "CONFIRMED"}}
        nested = S.preview_rows({"K": ["P", "C"], "structure": {"K": ["P", "C"], "S_tests": {},
                                                                "descriptive_marginal_pairs": rows}})
        flat = S.preview_rows({"K": ["P", "C"], "descriptive_marginal_pairs": rows})
        self.assertEqual([r["pair"] for r in nested["rows"]], ["CxG", "PxG"])
        self.assertEqual(nested["rows"], flat["rows"])
        none = S.preview_rows({"K": ["P", "C"], "structure": {"H_Structure": {}}})
        self.assertFalse(none["issued"])

    def test_class_C_from_a_nested_preview_row_in_a_run(self):
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d, preview_pg_rho=0.62)
            dis = S.run("dissociation", root, cfg, n_perm=10, n_boot=10)
            self.assertTrue(dis["G4_preview_rows"]["issued"])
            self.assertEqual(len(dis["G4_preview_rows"]["rows"]), 2)
            self.assertEqual(dis["class"]["class"], "C")


class TestN28AnchorSchema(unittest.TestCase):
    def test_real_anchor_schema_legacy_key_and_tamper(self):
        for style, tamper, ok in (("files", False, True), ("legacy", False, True), ("files", True, False)):
            with self.subTest(style=style, tamper=tamper), tempfile.TemporaryDirectory() as d:
                root, cfg = make_repo(d, anchor_style=style, anchor_tamper=tamper)
                if ok:
                    self.assertTrue(S.mq_lock(root, cfg)["ok"])
                else:
                    with self.assertRaises(S.Refused) as cm:
                        S.mq_lock(root, cfg)
                    self.assertIn("anchor SHA-256", str(cm.exception))

    def test_the_real_lock_passes_when_present(self):
        a = S.ROOT / S.CONFIG["anchor"]
        if not a.exists() or not S.P6.tag_exists(S.ROOT, S.PREREG_TAG):
            self.skipTest("the real anchor and tag are not in this tree (branch without the lock)")
        self.assertTrue(S.mq_lock(S.ROOT, S.CONFIG)["ok"])


class TestN27T5Mentions(unittest.TestCase):
    """C*_t5's mention count is derived from v0.45's coded t5 tables (v0.45 writes no t5_mentions_N3_S0)."""

    def test_unit_table_has_v045_columns_only_and_count_is_derived(self):
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d, t5_served_mismatch=4)
            rd = S.P6.Reader(root)
            head = rd.rows(cfg["v0.45"]["ref"], cfg["v0.45"]["unit_table"])[0]
            self.assertEqual(list(head), V45_COLUMNS)
            self.assertNotIn("t5_mentions_N3_S0", head)
            t5 = S.read_t5(rd, cfg)
            raw = [json.loads(x) for x in rd.text("inputs", cfg["v0.45"]["t5_raw"]).splitlines() if x.strip()]
            bad = {r["call_id"] for r in raw if r["served_model"] != r["model_requested"]}
            self.assertTrue(0 < len(bad) <= 4)       # mismatched served IDs exist and are excluded below
            want = Counter()
            for r in S.read_coded_b(rd, "inputs", cfg["v0.45"]["coded_dir"]):
                if r["condition"] == "S0" and r["call_id"] not in bad:
                    want[(r["substrate"], r["brand"])] += int(r["mentioned"])
            rows = {(r["substrate"], r["brand"]): r for r in rd.rows("inputs", cfg["v0.45"]["unit_table"])}
            for k, v in t5.items():
                self.assertEqual(v["mentions5"], want[k])
                r = rows[k]
                self.assertEqual(v["C5"], S.c_star_t5(S._num(r["phi_t5_S0"]), r["phi_partition_t5_S0"], want[k]))
            cal = S.run("calibration", root, cfg, n_perm=10, n_boot=10)
            self.assertEqual(len(cal["candidates"]), 8)

    def test_pi_mismatch_halts_before_any_statistic(self):
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d, t5_pi_tamper=True)
            with self.assertRaises(S.Halt) as cm:
                S.run("calibration", root, cfg, n_perm=10, n_boot=10)
            self.assertIn("N27", str(cm.exception))
            self.assertFalse((root / cfg["out_dir"] / cfg["out_names"]["calibration"]).exists())

    def test_missing_coded_tables_halt(self):
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d)
            cfg["v0.45"]["coded_dir"] = "osf/v45/data/not_there"
            with self.assertRaises(S.Halt) as cm:
                S.read_t5(S.P6.Reader(root), cfg)
            self.assertIn("coded t5 Phase B tables", str(cm.exception))


if __name__ == "__main__":
    unittest.main(verbosity=2)
