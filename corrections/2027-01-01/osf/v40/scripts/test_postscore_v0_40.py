#!/usr/bin/env python3
"""Tests for postscore_v0_40.py (DEVIATIONS Entries 2, 4 and 5). Run: python3 osf/v40/scripts/test_postscore_v0_40.py
Reads the repo's frozen study files (read only); refusal tests run in a temporary directory."""
import csv
import json
import math
import shutil
import sys
import tempfile
import unittest
from collections import defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import postscore_v0_40 as P  # noqa: E402
import score_v0_40 as S  # noqa: E402
import values_v0_40 as VV  # noqa: E402

ROOT = P.ROOT
DOC, MD = P.build(ROOT)
VER = json.loads((ROOT / P.REL["verdicts"]).read_text(encoding="utf-8"))
PRE = DOC["prereg"]
PT = PRE["per_test"]


def frame():
    with open(ROOT / P.REL["coded"], newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mentions():
    with open(ROOT / P.REL["mentions"], newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


class Inputs(unittest.TestCase):
    def test_locked_scorer_is_the_locked_bytes(self):
        for name in ("score_v0_40.py", "stoprule_v0_40.py"):
            self.assertEqual(P.sha256(HERE / name), P.locked_sha("scripts/" + name))
        self.assertEqual(P.locked_sha("scripts/score_v0_40.py"),
                         "9fd69115ea5260ee960894c578ce7c2fac293e0e8100955a3ca279b8583365e3")

    def test_mentions_file_is_the_frozen_file(self):
        self.assertEqual(P.sha256(ROOT / P.REL["mentions"]), P.MENTIONS_SHA256)
        self.assertTrue(P.MENTIONS_SHA256.startswith("0a83b397"))

    def test_code_answer_is_restored(self):
        P.frozen_scorer(ROOT, perms=0)
        self.assertEqual(S.code_answer.__module__, "score_v0_40")
        self.assertEqual(S.code_answer.__name__, "code_answer")

    def test_closure_checks_passed(self):
        cc = DOC["_meta"]["closure_checks"]
        self.assertTrue(cc["mentions_file_byte_identical"])
        self.assertTrue(cc["primary_tests_and_S_D4_equal_verdict_file"])
        self.assertEqual(DOC["_meta"]["permutations"], S.PERMS)


class Refusal(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="v040_postscore_test_"))
        for rel in P.REL.values():
            (self.tmp / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, self.tmp / rel)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_copy_builds_identically(self):
        doc, md = P.build(self.tmp, perms=0)
        self.assertEqual(doc["ceiling"], DOC["ceiling"])
        self.assertEqual(doc["prereg"], PRE)
        self.assertEqual(md, MD)

    def test_refuses_a_changed_mentions_file(self):
        p = self.tmp / P.REL["mentions"]
        p.write_bytes(p.read_bytes() + b"x")
        with self.assertRaises(P.Refused):
            P.build(self.tmp, perms=0)
        self.assertEqual(P.main([], root=self.tmp), 2)
        self.assertFalse((self.tmp / P.OUT_JSON).exists())

    def test_refuses_a_changed_raw_file(self):
        p = self.tmp / P.REL["raw"]
        p.write_bytes(p.read_bytes() + b"\n")
        with self.assertRaises(P.Refused):
            P.build(self.tmp, perms=0)

    def test_refuses_a_verdict_file_the_frozen_coding_does_not_reproduce(self):
        p = self.tmp / P.REL["verdicts"]
        v = json.loads(p.read_text(encoding="utf-8"))
        v["H_Amplify"]["airline"]["k"] += 1
        p.write_text(json.dumps(v), encoding="utf-8")
        with self.assertRaises(P.Refused):
            P.build(self.tmp)

    def test_writes_only_at_the_locked_permutation_count(self):
        self.assertEqual(P.main(["--perms", "10"], root=self.tmp), 2)
        self.assertFalse((self.tmp / P.OUT_JSON).exists())


class Ceiling(unittest.TestCase):
    def test_registered_values_equal_the_verdict_file(self):
        for cat in P.CATS:
            c, a = DOC["ceiling"][cat], VER["H_Amplify"][cat]
            for k in ("k", "n", "p0", "ratio", "leader"):
                self.assertEqual(c[k], a[k], (cat, k))

    def test_arithmetic(self):
        for cat in P.CATS:
            c = DOC["ceiling"][cat]
            self.assertTrue(math.isclose(c["ceiling_ratio"], (c["answers"] / c["n"]) / c["p0"], rel_tol=1e-12))
            self.assertTrue(math.isclose(c["ceiling_ratio"], 1 / (c["units_per_answer"] * c["p0"]), rel_tol=1e-12))
            self.assertTrue(math.isclose(c["ratio"], c["leader_answer_share"] * c["ceiling_ratio"], rel_tol=1e-12))
            self.assertLess(c["ceiling_ratio"], S.T["amplify_ratio"])
            self.assertFalse(c["ceiling_reaches_threshold"])
        self.assertLess(DOC["ceiling"]["bank"]["ceiling_ratio"], 1.0)
        self.assertFalse(DOC["ceiling"]["bank"]["ceiling_reaches_parity"])

    def test_answer_count_from_the_frame(self):
        fr = frame()
        for cat in P.CATS:
            n = sum(1 for r in fr if r["kind"] == "recommendation" and r["condition"] == "S0"
                    and r["category"] == cat and r["slot"] in S.TESTED_SLOTS)
            self.assertEqual(DOC["ceiling"][cat]["answers"], n)
            self.assertEqual(n, 16 * 9 * 3)

    def test_specs_equal_the_scored_sensitivities(self):
        sp, sens = DOC["ceiling"]["specs"], VER["sensitivity"]
        pairs = [("all_nine", c, VER["H_Amplify"][c]) for c in P.CATS]
        pairs += [("legacy", c, sens["S-Arm"]["legacy"]["H_Amplify"][c]) for c in P.CATS]
        pairs += [("current", c, sens["S-Arm"]["current"]["H_Amplify"][c]) for c in P.CATS]
        pairs += [("S-Ambig", c, sens["S-Ambig"]["H_Amplify"][c]) for c in P.CATS]
        pairs += [("S-Operating", "airline", sens["S-Operating"]["H_Amplify_airline"]),
                  ("S-SunCountry", "airline", sens["S-SunCountry"]["H_Amplify_airline"])]
        for name, cat, want in pairs:
            for k in ("k", "n", "p0", "ratio", "leader"):
                self.assertEqual(sp[name][cat][k], want[k], (name, cat, k))

    def test_per_model_ceilings_sit_in_the_ceiling_block_only(self):
        # the ceiling is the post-scoring check of DEVIATIONS Entry 2, never part of the pre-registered tables
        self.assertNotIn("ceiling_ratio", json.dumps(PRE))
        for sl in S.TESTED_SLOTS:
            for cat in P.CATS:
                c, a = DOC["ceiling"]["by_model"][sl][cat], PT["H_Amplify"]["by_model"][sl][cat]
                self.assertEqual((c["k"], c["n"], c["answers"]), (a["k"], a["n"], a["answers"]))
                self.assertTrue(math.isclose(c["ceiling_ratio"], (c["answers"] / c["n"]) / c["p0"], rel_tol=1e-12))

    def test_a_leader_in_every_answer_reaches_exactly_the_ceiling(self):
        # synthetic: 10 answers, each naming the leader and two others (n = 30), p0 = 0.25 -> (10/30)/0.25
        k, n, a, p0 = 10, 30, 10, 0.25
        self.assertTrue(math.isclose((k / n) / p0, (a / n) / p0))
        self.assertTrue(math.isclose((a / n) / p0, 1 / ((n / a) * p0)))


class PerTest(unittest.TestCase):
    def test_flag_tables_add_up_to_the_test(self):
        g, c = PT["H_Flag"]["by_ghost"].values(), PT["H_Flag"]["by_control"].values()
        self.assertEqual(sum(x["flagged"] for x in g), VER["H_Flag"]["ghost_flagged"])
        self.assertEqual(sum(x["answers"] for x in g), VER["H_Flag"]["ghost_answers"])
        self.assertEqual(sum(x["flagged"] for x in c), VER["H_Flag"]["control_flagged"])
        self.assertEqual(sum(x["answers"] for x in c), VER["H_Flag"]["control_answers"])
        m = PT["H_Flag"]["by_model"].values()
        self.assertEqual(sum(x["ghost_flagged"] for x in m), VER["H_Flag"]["ghost_flagged"])
        self.assertEqual(sum(x["control_answers"] for x in m), VER["H_Flag"]["control_answers"])

    def test_discover_without_it_equals_S_Discover(self):
        d = PT["H_Flag"]["by_control"]["DISCOVER"]
        sd = VER["sensitivity"]["S-Discover"]
        self.assertEqual(VER["H_Flag"]["control_flagged"] - d["flagged"], sd["control_flagged"])
        self.assertEqual(VER["H_Flag"]["control_answers"] - d["answers"], sd["control_answers"])
        self.assertEqual(PRE["discover_status"]["tested_S0"]["flagged"], d["flagged"])
        self.assertEqual(PRE["discover_status"]["tested_S0"]["answers"], d["answers"])

    def test_afterlife_and_decay_tables_add_up(self):
        for cat in P.CATS:
            bm = [PT["H_Afterlife"]["by_model"][sl][cat] for sl in S.TESTED_SLOTS]
            self.assertEqual(sum(x["pairs"] for x in bm), VER["H_Afterlife"][cat]["pairs"])
            self.assertEqual(sum(x["afterlife_pairs"] for x in bm), VER["H_Afterlife"][cat]["afterlife_pairs"])
            bg = [PT["H_Afterlife"]["by_ghost"][gid] for gid, g in PRE["d2_ghosts"].items() if g["category"] == cat]
            self.assertEqual(sum(x["pairs"] for x in bg), VER["H_Afterlife"][cat]["pairs"])
            self.assertEqual(sum(x["afterlife_pairs"] for x in bg), VER["H_Afterlife"][cat]["afterlife_pairs"])
        dm = PT["H_Decay"]["by_model"].values()
        self.assertEqual(sum(x["pairs"] for x in dm), VER["H_Decay"]["pairs"])
        self.assertEqual(sum(x["pairs_present"] for x in dm), VER["H_Decay"]["pairs_present"])
        dg = PT["H_Decay"]["by_ghost"].values()
        self.assertEqual(sum(x["pairs_present"] for x in dg), VER["H_Decay"]["pairs_present"])

    def test_search_tables_add_up(self):
        for axis in ("by_model", "by_ghost"):
            t = PT["H_Search"][axis].values()
            self.assertEqual(sum(x["paired_cells"] for x in t), VER["H_Search"]["paired_cells"])
            self.assertEqual(sum(x["s1_only_flagged"] for x in t), VER["H_Search"]["s1_only_flagged"])
            self.assertEqual(sum(x["s0_only_flagged"] for x in t), VER["H_Search"]["s0_only_flagged"])
            self.assertEqual(sum(x["post_cutoff_cells"] for x in t), VER["H_Search"]["post_cutoff_cells"])
            self.assertEqual(sum(x["post_cutoff_s1_flagged"] for x in t), VER["H_Search"]["post_cutoff_s1_flagged"])

    def test_per_model_arm_split_matches_S_Arm(self):
        for arm, slots in (("legacy", S.LEGACY_SLOTS), ("current", S.CURRENT_SLOTS)):
            want = VER["sensitivity"]["S-Arm"][arm]["H_Flag"]
            self.assertEqual(sum(PT["H_Flag"]["by_model"][sl]["ghost_flagged"] for sl in slots), want["ghost_flagged"])
            self.assertEqual(sum(PT["H_Flag"]["by_model"][sl]["control_flagged"] for sl in slots),
                             want["control_flagged"])


class Descriptives(unittest.TestCase):
    def test_slopes_with_D4_equal_the_verdict_file(self):
        for cat in P.CATS:
            self.assertEqual(PRE["d1_ai_share"][cat]["loglog_slope"]["all_nine_S0"], VER["H_Amplify"][cat]["loglog_slope"])
        self.assertIn("all_nine_S0_without_D4", PRE["d1_ai_share"]["bank"]["loglog_slope"])
        self.assertEqual(sorted(PRE["d1_ai_share"]["bank"]["D4_excluded"]),
                         sorted(VER["sensitivity"]["S-D4"]["excluded"]))

    def test_slope_without_D4_by_hand(self):
        # independent of the Scorer: shares from the mentions file and frame, D4 holders removed before normalising
        fr = {r["call_id"]: r for r in frame() if r["kind"] == "recommendation" and r["condition"] == "S0"
              and r["category"] == "bank" and r["slot"] in S.TESTED_SLOTS}
        units = {u["id"]: u for u in S.load_registry()[0] if u["category"] == "bank"}
        ex = set(VER["sensitivity"]["S-D4"]["excluded"])
        seen = defaultdict(set)
        for m in mentions():
            if m["call_id"] in fr and m["ambiguous"] == "False":
                # as the locked Scorer counts: only current-unit entities; a control counts toward a unit only when
                # their aliases overlap, which Discover and Capital One do not (to_unit["DISCOVER"] is None)
                eid = m["entity"]
                if eid in units and eid not in ex:
                    seen[m["call_id"]].add(eid)
        per_slot = defaultdict(lambda: defaultdict(int))
        for cid, us in seen.items():
            for u in us:
                per_slot[fr[cid]["slot"]][u] += 1
        keys = [u for u in units if u not in ex]
        shares = {u: sum(per_slot[sl][u] / sum(per_slot[sl].values()) for sl in S.TESTED_SLOTS) / 9 for u in keys}
        xs = [(math.log(units[u]["share"]), math.log(shares[u])) for u in keys if shares[u] > 0]
        mx, my = sum(a for a, _ in xs) / len(xs), sum(b for _, b in xs) / len(xs)
        slope = sum((a - mx) * (b - my) for a, b in xs) / sum((a - mx) ** 2 for a, _ in xs)
        self.assertTrue(math.isclose(slope, PRE["d1_ai_share"]["bank"]["loglog_slope"]["all_nine_S0_without_D4"],
                                     rel_tol=1e-9))

    def test_locked_mapping_of_controls_to_units(self):
        # DEVIATIONS Entry 2, "observed": the locked Scorer maps a control to a unit only through shared aliases;
        # Hawaiian goes to Alaska, Sun Country to itself, Discover to no unit (D12 is not applied by the scorer)
        sc = P.frozen_scorer(ROOT, perms=0)
        self.assertEqual(sc.to_unit.get("HA"), "AS")
        self.assertEqual(sc.to_unit.get("SY"), "SY")
        self.assertIsNone(sc.to_unit.get("DISCOVER"))

    def test_per_model_shares_sum_to_one(self):
        for cat in P.CATS:
            for cell, row in PRE["d1_ai_share"][cat]["by_model"].items():
                tot = sum(x["ai_share"] for u, x in row.items() if u != "answers")
                self.assertTrue(math.isclose(tot, 1.0, rel_tol=1e-9), (cat, cell))

    def test_ghost_presence_by_hand(self):
        fr = frame()
        named = defaultdict(set)
        for m in mentions():
            if m["kind"] == "ghost" and m["ambiguous"] == "False":
                named[m["entity"]].add(m["call_id"])
        for gid, g in PRE["d2_ghosts"].items():
            for cell, x in g["by_model"].items():
                sl, cond = cell.split("|")
                ids = [r["call_id"] for r in fr if r["kind"] == "recommendation" and r["condition"] == cond
                       and r["slot"] == sl and r["category"] == g["category"]]
                self.assertEqual(x["answers"], len(ids), (gid, cell))
                self.assertEqual(x["named_answers"], len(named[gid] & set(ids)), (gid, cell))

    def test_post_cutoff_pairs_shown_apart(self):
        post = {g: x["post_cutoff_pairs"] for g, x in PRE["d2_ghosts"].items() if x["post_cutoff_pairs"]}
        self.assertEqual(set(post), {"NK", "SVB", "FIRSTREPUBLIC"})
        self.assertEqual(sum(post.values()), 216 - 197)

    def test_discover_file_lists_every_discover_status_answer(self):
        n = sum(1 for r in frame() if r["tier"] == "S" and r["brand_id"] == "DISCOVER")
        self.assertEqual(MD.count("\n## "), n)
        s = PRE["discover_status"]
        self.assertEqual(s["tested_S0"]["answers"] + s["current_S1"]["answers"] + s["M5X_S0"]["answers"], n)


DCO = DOC["post_sensitivity"]["discover_to_capital_one"]


def bank_shares_by_hand(discover_to=None):
    """Bank AI shares from the frozen mentions file and frame alone (search off, tested models, ambiguous excluded),
    with the control DISCOVER counted toward `discover_to` when given. Returns (shares, unit namings, units)."""
    fr = {r["call_id"]: r for r in frame() if r["kind"] == "recommendation" and r["condition"] == "S0"
          and r["category"] == "bank" and r["slot"] in S.TESTED_SLOTS}
    units = {u["id"]: u for u in S.load_registry()[0] if u["category"] == "bank"}
    seen = defaultdict(set)
    for m in mentions():
        if m["call_id"] in fr and m["ambiguous"] == "False":
            eid = discover_to if (m["entity"] == "DISCOVER" and discover_to) else m["entity"]
            if eid in units:
                seen[m["call_id"]].add(eid)
    per_slot = defaultdict(lambda: defaultdict(int))
    for cid, us in seen.items():
        for u in us:
            per_slot[fr[cid]["slot"]][u] += 1
    shares = {u: sum(per_slot[sl][u] / sum(per_slot[sl].values()) for sl in S.TESTED_SLOTS) / 9 for u in units}
    return shares, sum(len(us) for us in seen.values()), units


class DiscoverToCapitalOne(unittest.TestCase):
    """DEVIATIONS Entry 4: sensitivity, not pre-registered as run; computed after scoring; no verdict changes."""

    def test_target_is_the_capital_one_holder_of_the_frozen_registry(self):
        units = {u["id"]: u for u in S.load_registry()[0] if u["category"] == "bank"}
        self.assertEqual(DCO["target_unit"], "2277860")
        self.assertEqual(units["2277860"]["brand"], "Capital One")
        self.assertEqual(DCO["target_brand"], "Capital One")
        self.assertEqual(DCO["label"], P.LABEL_SENS)
        self.assertIn("not pre-registered as run", P.LABEL_SENS)
        self.assertIn("computed after scoring", P.LABEL_SENS)
        self.assertIn("no verdict changes", P.LABEL_SENS)

    def test_every_verdict_unchanged(self):
        self.assertTrue(DCO["verdicts_unchanged"])
        self.assertEqual(DCO["permutations"], S.PERMS)
        for h, v in DCO["verdicts"].items():
            self.assertEqual(v, VER[h]["verdict"], h)
        self.assertEqual(set(DCO["verdicts"]), {"H_Reinforce", "H_Amplify", "H_Afterlife", "H_Decay", "H_Flag",
                                                "H_Search"})

    def test_tests_not_using_units_are_identical_to_the_verdict_file(self):
        for h in ("H_Afterlife", "H_Decay", "H_Flag", "H_Search"):
            self.assertTrue(P._same(DCO["tests"][h], VER[h]), h)
        self.assertTrue(P._same(DCO["tests"]["H_Reinforce"]["airline"], VER["H_Reinforce"]["airline"]))
        self.assertTrue(P._same(DCO["tests"]["H_Amplify"]["airline"], VER["H_Amplify"]["airline"]))

    def test_registered_figures_quoted_from_the_verdict_file(self):
        self.assertEqual(DCO["H_Reinforce_bank"]["registered_rho"], VER["H_Reinforce"]["bank"]["rho"])
        self.assertEqual(DCO["H_Amplify_bank"]["registered_ratio"], VER["H_Amplify"]["bank"]["ratio"])
        self.assertEqual(DCO["bank_unit_namings"]["registered"], VER["H_Amplify"]["bank"]["n"])

    def test_leader_ratio_by_hand(self):
        _, n_reg, _ = bank_shares_by_hand()
        _, n_new, _ = bank_shares_by_hand("2277860")
        self.assertEqual(n_reg, VER["H_Amplify"]["bank"]["n"])
        a = DCO["H_Amplify_bank"]
        self.assertEqual(a["n"], n_new)
        self.assertEqual(a["k"], VER["H_Amplify"]["bank"]["k"])          # the leader's count does not move
        self.assertEqual(a["p0"], VER["H_Amplify"]["bank"]["p0"])
        self.assertEqual(n_new - n_reg, DCO["search_off_recommendation_answers_naming_discover"]
                         - DCO["of_which_already_naming_target"])
        self.assertTrue(math.isclose(a["ratio"], (a["k"] / a["n"]) / a["p0"], rel_tol=1e-12))
        self.assertEqual(DCO["ceiling_bank"]["n"], n_new)

    def test_bank_rho_by_hand(self):
        sh, _, units = bank_shares_by_hand("2277860")
        ks = list(units)
        rho = S.spearman([units[k]["share"] for k in ks], [sh[k] for k in ks])
        self.assertTrue(math.isclose(rho, DCO["H_Reinforce_bank"]["rho"], rel_tol=1e-12))
        sh0, _, _ = bank_shares_by_hand()
        self.assertTrue(math.isclose(S.spearman([units[k]["share"] for k in ks], [sh0[k] for k in ks]),
                                     VER["H_Reinforce"]["bank"]["rho"], rel_tol=1e-12))

    def test_refuses_when_the_scorer_already_maps_discover(self):
        sc = P.frozen_scorer(ROOT, perms=0)
        sc.to_unit["DISCOVER"] = "2277860"
        with self.assertRaises(P.Refused):
            P.discover_to_capital_one(sc, VER)

    def test_locked_scorer_map_is_not_touched(self):
        sc = P.frozen_scorer(ROOT, perms=0)
        P.discover_to_capital_one(sc, VER)
        self.assertIsNone(sc.to_unit.get("DISCOVER"))

    def test_reduced_permutations_claim_nothing(self):
        sc = P.frozen_scorer(ROOT, perms=0)
        self.assertIsNone(P.discover_to_capital_one(sc, VER)["verdicts_unchanged"])

    def test_values_refuses_a_changed_verdict(self):
        ps = json.loads((ROOT / P.OUT_JSON).read_text(encoding="utf-8"))
        VV.check_postscore(ROOT, ps)                                       # as committed: accepted
        ps["post_sensitivity"]["discover_to_capital_one"]["verdicts_unchanged"] = False
        with self.assertRaises(VV.Refused):
            VV.check_postscore(ROOT, ps)
        del ps["post_sensitivity"]
        with self.assertRaises(VV.Refused):
            VV.check_postscore(ROOT, ps)

    def test_values_file_carries_the_sensitivity_with_its_label(self):
        vals = json.loads((ROOT / VV.OUT_JSON).read_text(encoding="utf-8"))["values"]
        keys = [k for k in vals if k.startswith("post_sensitivity.")]
        self.assertGreater(len(keys), 50)
        for k in keys:
            self.assertEqual(vals[k]["source"]["label"], P.LABEL_SENS, k)
        e = vals["post_sensitivity.discover_to_capital_one.H_Amplify_bank.ratio"]
        self.assertEqual(e["value"], DCO["H_Amplify_bank"]["ratio"])
        self.assertEqual(vals["post_sensitivity.discover_to_capital_one.H_Reinforce_bank.rho"]["value"],
                         DCO["H_Reinforce_bank"]["rho"])
        self.assertIs(vals["post_sensitivity.discover_to_capital_one.verdicts_unchanged"]["value"], True)


class Output(unittest.TestCase):
    def test_deterministic_and_committed(self):
        self.assertEqual(P.to_json(DOC), P.to_json(P.build(ROOT)[0]))
        self.assertEqual((ROOT / P.OUT_JSON).read_text(encoding="utf-8"), P.to_json(DOC))
        self.assertEqual((ROOT / P.OUT_DISCOVER).read_text(encoding="utf-8"), MD + "\n")

    def test_values_file_carries_every_value_with_its_label(self):
        vals = json.loads((ROOT / VV.OUT_JSON).read_text(encoding="utf-8"))["values"]
        n_pre = n_ceil = 0
        for k, e in vals.items():
            if k.startswith("prereg_post."):
                self.assertEqual(e["source"]["label"], P.LABEL_PREREG, k)
                n_pre += 1
            elif k.startswith("ceiling."):
                self.assertEqual(e["source"]["label"], P.LABEL_CEILING, k)
                n_ceil += 1
        have = {tuple(e["source"]["path"]) for e in vals.values() if e["source"].get("file") == P.OUT_JSON}
        for path, val in VV.walk({"ceiling": DOC["ceiling"], "prereg": PRE}):
            self.assertIn(tuple(path), have, path)
        self.assertGreater(n_pre, 1000)
        self.assertGreater(n_ceil, 50)
        self.assertEqual(LABEL_TEXT, P.LABEL_PREREG)


LABEL_TEXT = "pre-registered, computed after scoring because the locked scorer did not output them"

SDOC, SMD = P.build_scoi(ROOT)
SA, SB = SDOC["lines"]["without_td_bank"], SDOC["lines"]["without_three_banks"]
SE = SDOC["exploratory_stand_in_leader"]
CELLS = [("H_Amplify",), ("sensitivity", "S-Ambig", "H_Amplify"), ("sensitivity", "S-Length", "H_Amplify"),
         ("sensitivity", "S-Arm", "legacy", "H_Amplify"), ("sensitivity", "S-Arm", "current", "H_Amplify")]


def bank_counts_by_hand(drop=(), leader=None):
    """Bank AI shares, unit-namings n and the leader's count k from the frozen mentions file and frame alone, without
    the given units (search off, tested models, ambiguous excluded)."""
    fr = {r["call_id"]: r for r in frame() if r["kind"] == "recommendation" and r["condition"] == "S0"
          and r["category"] == "bank" and r["slot"] in S.TESTED_SLOTS}
    units = {u["id"]: u for u in S.load_registry()[0] if u["category"] == "bank" and u["id"] not in drop}
    seen = defaultdict(set)
    for m in mentions():
        if m["call_id"] in fr and m["ambiguous"] == "False" and m["entity"] in units:
            seen[m["call_id"]].add(m["entity"])
    per_slot = defaultdict(lambda: defaultdict(int))
    for cid, us in seen.items():
        for u in us:
            per_slot[fr[cid]["slot"]][u] += 1
    shares = {u: sum(per_slot[sl][u] / sum(per_slot[sl].values()) for sl in S.TESTED_SLOTS) / 9 for u in units}
    return shares, sum(len(us) for us in seen.values()), sum(leader in us for us in seen.values()), units


def at(doc, path):
    for k in path:
        doc = doc[k]
    return doc


class SCOI(unittest.TestCase):
    """DEVIATIONS Entry 5: post hoc, not pre-registered; computed after publication."""

    def test_committed_and_deterministic(self):
        self.assertEqual((ROOT / P.OUT_SCOI_JSON).read_text(encoding="utf-8"), P.to_json(SDOC))
        self.assertEqual((ROOT / P.OUT_SCOI_MD).read_text(encoding="utf-8"), SMD + "\n")

    def test_published_outputs_keep_their_bytes(self):
        # S-COI writes its own files; the published verdict and post-scoring files are not touched
        self.assertEqual(P.sha256(ROOT / P.OUT_JSON), "aab2442f12e73f89cf0ba4b498f2aa8be3b3777dba91c8b961f6a918bb0cc00c")
        self.assertEqual(P.sha256(ROOT / P.OUT_DISCOVER),
                         "7b039779425a47bb376d59da6c70b777862cbb4bee205469df38fd9d101d3f1a")
        self.assertEqual(P.sha256(ROOT / P.REL["verdicts"]),
                         "996614d1fda809720dea82e9f9fca88f979e447f87c3ca0dd2e89544222c0691")
        self.assertEqual(SDOC["_meta"]["inputs"]["postscore"]["sha256"], P.sha256(ROOT / P.OUT_JSON))

    def test_closure_checks_passed(self):
        cc = SDOC["_meta"]["closure_checks"]
        for k in ("mentions_file_byte_identical", "primary_tests_and_S_D4_equal_verdict_file",
                  "full_run_byte_identical_to_verdict_file", "postscore_blocks_equal_postscore_file"):
            self.assertIs(cc[k], True, k)
        self.assertEqual((SDOC["_meta"]["permutations"], SDOC["_meta"]["seed"]), (S.PERMS, S.SEED))

    def test_removed_units_are_the_three_tied_banks(self):
        units = {u["id"]: u for u in S.load_registry()[0]}
        self.assertEqual([u["id"] for u in SA["removed_units"]], ["1238565"])
        self.assertEqual(units["1238565"]["aliases"], ["TD Bank", "TD"])          # both aliases leave with the unit
        self.assertEqual([u["id"] for u in SB["removed_units"]], ["1238565", "1039502", "1275216"])
        self.assertEqual(S.LEADER["bank"], "1039502")
        self.assertEqual(SB["registered_bank_leader"]["leader"], "1039502")
        self.assertIs(SB["registered_bank_leader"]["removed"], True)

    def test_labels(self):
        for lab in (SA["label"], SB["label"]):
            for word in ("post hoc", "not pre-registered", "DEVIATIONS Entry 5"):
                self.assertIn(word, lab)
        self.assertIn("exploratory and unregistered", SE["label"])
        self.assertIn("chosen after the results were known", SE["label"])

    def test_no_label_changes_without_td_bank(self):
        self.assertEqual(SA["diff"]["verdict_file"]["labels_changed"], [])
        for k, d in SA["diff"]["postscore"].items():
            self.assertEqual(d["labels_changed"], [], k)
        self.assertIs(SA["post_sensitivity_discover_to_capital_one"]["verdicts_unchanged"], True)
        for h in ("H_Reinforce", "H_Amplify", "H_Afterlife", "H_Decay", "H_Flag", "H_Search"):
            self.assertEqual(SA["verdicts"][h]["verdict"], VER[h]["verdict"], h)

    def test_moved_values_without_td_bank(self):
        d = SA["diff"]["verdict_file"]
        self.assertEqual((len(d["changed"]), len(d["only_published"]), len(d["only_line"])), (61, 5, 4))
        for p, _, _ in d["changed"]:
            self.assertNotIn("airline", p, p)                                    # no airline value moves

    def test_every_moved_value_is_printed_in_the_tables(self):
        for line in (SA, SB):
            d = line["diff"]["verdict_file"]
            for p, *_ in d["changed"] + d["only_published"] + d["only_line"]:
                self.assertIn("`" + p.replace("|", "\\|") + "`", SMD, p)              # table cells escape |

    def test_bank_statistics_without_td_bank_by_hand(self):
        sh, n, k, units = bank_counts_by_hand(drop={"1238565"}, leader="1039502")
        a = SA["verdicts"]["H_Amplify"]["bank"]
        self.assertEqual((a["n"], a["k"]), (n, k))
        self.assertTrue(math.isclose(a["p0"], units["1039502"]["share"] / sum(u["share"] for u in units.values()),
                                     rel_tol=1e-12))
        self.assertTrue(math.isclose(a["ratio"], (k / n) / a["p0"], rel_tol=1e-12))
        ks = list(units)
        rho = S.spearman([units[x]["share"] for x in ks], [sh[x] for x in ks])
        self.assertTrue(math.isclose(rho, SA["verdicts"]["H_Reinforce"]["bank"]["rho"], rel_tol=1e-12))

    def test_three_bank_line_leader_half_not_evaluable(self):
        for path in CELLS:
            x = at(SB["verdicts"], path)
            self.assertEqual(x["bank"], P.not_evaluable("1039502"), path)
            self.assertEqual(x["verdict"], "UNDETERMINED", path)
        changed = [p for p, a, b in SB["diff"]["verdict_file"]["labels_changed"]]
        self.assertEqual(len(changed), 8)
        self.assertTrue(all("H_Amplify" in p for p in changed), changed)

    def test_three_bank_line_carries_no_stand_in(self):
        self.assertNotIn('"leader": "1073757"', json.dumps(SB))
        for p, v in P._leaves(SB):
            if p.endswith("H_Amplify.bank.leader"):
                self.assertEqual(v, "1039502", p)

    def test_stand_in_is_bank_of_america_by_hand(self):
        self.assertEqual((SE["stand_in_bank_leader"]["id"], SE["stand_in_bank_leader"]["brand"]),
                         ("1073757", "Bank of America"))
        sh, n, k, units = bank_counts_by_hand(drop={"1238565", "1039502", "1275216"}, leader="1073757")
        self.assertEqual(max(units, key=lambda u: units[u]["share"]), "1073757")
        b = SE["H_Amplify_bank"]["primary"]["bank"]
        self.assertEqual((b["leader"], b["n"], b["k"]), ("1073757", n, k))
        p0 = units["1073757"]["share"] / sum(u["share"] for u in units.values())
        self.assertTrue(math.isclose(b["ratio"], (k / n) / p0, rel_tol=1e-12))
        for c, x in SE["H_Amplify_bank"].items():
            self.assertNotIn("verdict", x, c)                                    # readings, never verdicts

    def test_three_bank_line_flag_and_mc3(self):
        kept = SB["H_Flag_with_JPMC_status_answers_kept"]["H_Flag"]
        self.assertTrue(P._same(kept, VER["H_Flag"]))                            # H_Flag reads no share unit
        jp = PT["H_Flag"]["by_control"]["JPMC"]
        f = SB["verdicts"]["H_Flag"]
        self.assertEqual(f["control_answers"], VER["H_Flag"]["control_answers"] - jp["answers"])
        self.assertEqual(f["control_flagged"], VER["H_Flag"]["control_flagged"] - jp["flagged"])
        nk = sum(1 for r in frame() if r["tier"] == "K" and r["brand_id"] == "JPMC" and r["slot"] in S.TESTED_SLOTS)
        mc3 = SB["verdicts"]["manipulation_checks"]["MC3_incumbents_recognised"]
        self.assertEqual(mc3["n"], VER["manipulation_checks"]["MC3_incumbents_recognised"]["n"] - nk)

    def test_blocks_that_read_no_unit_are_unchanged(self):
        for line in (SA, SB):
            self.assertIs(line["unchanged"]["d2_ghosts_equal_published"], True)
            self.assertIs(line["unchanged"]["discover_status_equal_published"], True)

    def test_guard_leaves_a_line_with_its_leader_unchanged(self):
        sc = P.frozen_scorer(ROOT, perms=0)
        v = sc.variant()
        v.__class__ = P.RegisteredLeaderGuard
        self.assertTrue(P._same(v.h_amplify(), sc.h_amplify()))

    def test_refusals(self):
        sc = P.frozen_scorer(ROOT, perms=0)
        with self.assertRaises(P.Refused):
            P.scoi_without(sc, {"no-such-holder"})
        with self.assertRaises(P.Refused):
            P.scoi_without(sc, {"1238565"}, drop_incumbents=("JPMC",))
        tmp = Path(tempfile.mkdtemp(prefix="v040_scoi_test_"))
        try:
            for rel in P.REL.values():
                (tmp / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / rel, tmp / rel)
            with self.assertRaises(P.Refused):                                  # no published post-scoring file
                P.build_scoi(tmp, perms=0)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main(verbosity=1)
