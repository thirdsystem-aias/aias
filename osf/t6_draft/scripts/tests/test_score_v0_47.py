#!/usr/bin/env python3
"""
Tests (r4) for score_v0_47.py (t6 scorer fork) on SYNTHETIC data only (outputs under a temporary directory). The waves are
written by v0.45's synthetic generator (osf/v45/scripts/tests/make_synthetic_t5.py, which uses v0.42's), imported
unchanged; the t6 extra arms are copies of N3 rows under the arms' model IDs. No model is called.
"""
import csv
import json
import math
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(ROOT / "osf/v45/scripts/tests"))
import score_v0_47 as SC            # noqa: E402
import make_synthetic_t5 as MS      # noqa: E402

V, S, C = SC.V, SC.S, SC.C
CFG = S.Cfg(200, 200)
T4_T0, T5_T0, T6_T0 = "2026-11-12T00:00:00+00:00", "2026-12-03T07:00:00+00:00", "2027-02-12T07:00:00+00:00"
FAB, GPT, GEM = MS.MODELS


def add_arms(wave, arms=(("gpt-6-astra", "gpt-6.3-astra"), ("claude-fable-5-2", "claude-opus-5-5")), served=None):
    """Copy the S0 Phase B raw lines and coded rows of each N3 partner under the extra arm's model ID."""
    raw, A, B = wave
    raw2, B2 = list(raw), list(B)
    for old, new in arms:
        for r in raw:
            if r["model_requested"] == old and r["phase"] == "B" and r["condition"] == "S0":
                cid = r["call_id"].replace(f"|{old}|", f"|{new}|")
                raw2.append({**r, "call_id": cid, "model_requested": new,
                             "served_model": (served or {}).get(new, new),
                             "provider": "openai" if new.startswith("gpt") else "anthropic"})
        for r in B:
            if r["model"] == old and r["condition"] == "S0":
                B2.append({**r, "call_id": r["call_id"].replace(f"|{old}|", f"|{new}|"), "model": new})
    return raw2, A, B2


def carbonize(wave, served=None):
    """Google's slot as t6 collects it (r2 section 4.3): every gemini-4-argon line and coded row of the wave becomes
    gemini-4-carbon (call id, requested and served ID, coded model). `served` overrides the served ID."""
    old, new = "gemini-4-argon", "gemini-4-carbon"
    raw, A, B = wave
    fix = lambda r, key: {**r, key: new, "call_id": r["call_id"].replace(f"|{old}|", f"|{new}|")} if r.get(key) == old else r
    raw2 = [fix(r, "model_requested") for r in raw]
    raw2 = [{**r, "served_model": (served or new)} if r["model_requested"] == new and r.get("served_model") else r for r in raw2]
    return raw2, [fix(r, "model") for r in A], [fix(r, "model") for r in B]


def no_google_s1(wave, model="gemini-4-carbon"):
    """r3 (decision R2-D): Google's search-on calls are not made at t6; drop the slot model's S1 lines and coded rows."""
    raw, A, B = wave
    return ([r for r in raw if not (r["model_requested"] == model and r["condition"] == "S1")], A,
            [r for r in B if not (r["model"] == model and r["condition"] == "S1")])


def j(x):
    return json.dumps(x, sort_keys=True, default=str)


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="v47_tests_"))
        b = MS.base_maps(S.load_t3_table())
        cls.base = b
        cls.t4 = MS.wave(lambda m, c, r: MS.noisy(b[m], m, c, r, 4), cls.tmp / "t4", "t4", T4_T0)
        cls.t5 = MS.wave(lambda m, c, r: MS.noisy(b[m], m, c, r, 5), cls.tmp / "t5", "t5", T5_T0)
        cls.t6 = add_arms(MS.wave(lambda m, c, r: MS.noisy(b[m], m, c, r, 6), cls.tmp / "t6", "t6", T6_T0))
        shuf = {m: MS.M4.shuffled(b[m], 11) for m in MS.MODELS}
        cls.t6_shuf = add_arms(MS.wave(lambda m, c, r: MS.noisy(shuf[m], m, c, r, 6), cls.tmp / "t6x", "t6", T6_T0))
        cls.t6c = add_arms(no_google_s1(carbonize(MS.wave(lambda m, c, r: MS.noisy(b[m], m, c, r, 6), cls.tmp / "t6c", "t6", T6_T0))))
        cls.t6c_bad_served = no_google_s1(carbonize(MS.wave(lambda m, c, r: MS.noisy(b[m], m, c, r, 6), cls.tmp / "t6cb", "t6", T6_T0),
                                                    served="gemini-4-neon"))
        cls.t6_drop1 = MS.wave(lambda m, c, r: MS.noisy(b[m], m, c, r, 6), cls.tmp / "t6d", "t6", T6_T0,
                               fail=lambda s: s["model"] == GEM and s["condition"] == "S0")
        cls.t5_drop2 = MS.wave(lambda m, c, r: MS.noisy(b[m], m, c, r, 5), cls.tmp / "t5d", "t5", T5_T0,
                               fail=lambda s: s["model"] in (GEM, GPT) and s["condition"] == "S0")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)


class TestEquivalenceWithT5Scorer(Base):
    """The re-stated wrappers equal v0.45's own functions when given v0.45's seeds."""

    def test_presence_consistency_component_equal_v045(self):
        brands = V.brands_list()
        w4, w5 = V.Wave(*self.t4, brands, "t4"), V.Wave(*self.t5, brands, "t5")
        self.assertEqual(j(SC.h_presence(w4, w5, CFG, V.SEEDS["H_Stab_Presence"])), j(V.h_stab_presence(w4, w5, CFG)))
        self.assertEqual(j(SC.h_presence(w4, w5, CFG, V.SEEDS["H_Stab_Search_Presence"], "S1", "SECONDARY")),
                         j(V.h_stab_presence(w4, w5, CFG, "S1", "H_Stab_Search_Presence", "SECONDARY")))
        self.assertEqual(j(SC.h_consistency(w4, w5, CFG, V.SEEDS["H_Stab_Consistency"])), j(V.h_stab_consistency(w4, w5, CFG)))
        d = self.tmp / "comp"
        d.mkdir(exist_ok=True)
        for name, shift in (("a.csv", 0.0), ("b.csv", 0.1)):
            with open(d / name, "w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["substrate", "brand", "value"])
                for i, (s, br) in enumerate(brands):
                    w.writerow([s, br, (i * 7 % 13) + shift * (i % 3)])
        mine = SC.component_leg("Coverage", d / "a.csv", d / "b.csv", "PASS", CFG, brands, V.SEEDS["components"], ("t4", "t5"))
        theirs = V.component_leg("Coverage", d / "a.csv", d / "b.csv", "PASS", CFG, brands)
        self.assertEqual(j(mine), j(theirs))

    def test_t6_seeds(self):
        self.assertEqual(SC.SEEDS, {"H_Stab3m_Presence": 470041, "H_Stab3m_Consistency": 470043,
                                    "H_Stab3m_Search_Presence": 470044, "descriptives": 470045, "components": 470046,
                                    "H_Series_Presence": 470047})
        self.assertNotIn(470042, SC.SEEDS.values())
        self.assertEqual((V.STAB_CONF, V.STAB_FALS, V.PHI_CONF, V.PHI_FALS, V.PHI_N), (0.70, 0.50, 0.50, 0.30, 40))


class TestCarbonSlot(Base):
    """r3 sections 2.1 and 4.3: Google's slot at t6 is gemini-4-carbon (gemini-4-argon at t4 and t5 is deprecated), read as
    the provider slot and labelled "model changed (Google slot)" (study v1.34 D3); Google's search-on calls are not made
    (decision R2-D)."""

    def test_constants(self):
        self.assertEqual(SC.T6_N3, [FAB, GPT, "gemini-4-carbon"])
        self.assertEqual(SC.SLOT_REPLACEMENT, {"gemini-4-carbon": "gemini-4-argon"})
        self.assertEqual(SC.SLOT_ID, GEM)
        self.assertEqual(SC.MODELS, [FAB, GPT, GEM])          # v0.42's series panel, imported unchanged
        self.assertEqual((SC.SLOT_EXPECTED_CALLS, SC.T6_EXPECTED_CALLS), (202, 786))

    def test_slot_view_relabels_only_when_served_id_is_carbons(self):
        raw, A, B = SC.slot_view(self.t6c)
        g = [r for r in raw if r["model_requested"] == GEM]
        self.assertEqual(len(g), 202)
        self.assertEqual({r["served_model"] for r in g}, {GEM})
        self.assertEqual({r["slot_actual_model"] for r in g}, {"gemini-4-carbon"})
        self.assertEqual({r["slot_actual_served"] for r in g}, {"gemini-4-carbon"})
        self.assertFalse([r for r in raw if r["model_requested"] == "gemini-4-carbon"])
        self.assertTrue(all(r["model"] == GEM for r in B if r.get("slot_actual_model")))
        rawb, _, _ = SC.slot_view(self.t6c_bad_served)
        gb = [r for r in rawb if r["model_requested"] == GEM]
        self.assertEqual({r["served_model"] for r in gb}, {"gemini-4-neon"})      # not Carbon's: kept, so the served-ID rule excludes it

    def test_slot_is_the_model_of_the_test_and_is_labelled(self):
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        v = out["verdicts"]
        self.assertEqual(v["H_Stab3m_Presence"]["models"], [FAB, GPT, GEM])
        self.assertEqual(v["H_Stab3m_Presence"]["panel"], "N3")
        self.assertEqual(v["H_Stab3m_Presence"]["verdict"], "CONFIRMED")
        self.assertNotEqual(v["H_Stab3m_Consistency"]["verdict"], "UNDETERMINED")        # measurable: three slots at both waves
        self.assertGreaterEqual(v["H_Stab3m_Consistency"]["n"], 40)
        self.assertEqual(v["H_Series_Presence"]["models"], [FAB, GPT, GEM])
        for k in ("H_Stab3m_Presence", "H_Stab3m_Consistency", "H_Stab3m_Drift", "H_Series_Presence"):
            self.assertIn("model changed (Google slot)", v[k]["slot_label"], k)
        # S1: Google's search-on calls are not made, so v0.42's 90% rule retains the other two models
        s1 = v["H_Stab3m_Search_Presence"]
        self.assertEqual(s1["models"], [FAB, GPT])
        self.assertEqual(s1["panel"], "reduced panel")
        self.assertNotIn("slot_label", s1)
        self.assertIn("gemini-4-argon|S1", json.dumps(out["models_excluded"]["t6"]))

    def test_carried_rho45_is_used_because_the_three_slot_panel_equals_v045s(self):
        carried = {"rho": 0.81, "p_perm": 0.001, "n": 112, "models": [FAB, GPT, GEM]}
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5, extras={"carried45": carried})
        r45 = out["verdicts"]["H_Series_Presence"]["rho45"]
        self.assertEqual(r45["rho"], 0.81)
        self.assertIn("carried", r45["source"])

    def test_slot_descriptives(self):
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        d = out["descriptives"]
        car = d["extra_arms"]["gemini-4-carbon"]
        self.assertEqual((car["answered"], car["expected"], car["role"]), (202, 202, "slot replacement (N3 at t6)"))
        self.assertEqual(car["served"], ["gemini-4-carbon"])
        self.assertEqual(sorted(car["continuity_rho_pw"]), ["gemini-4-argon@t4", "gemini-4-argon@t5"])
        self.assertGreater(car["continuity_rho_pw"]["gemini-4-argon@t4"]["rho"], 0.5)      # same base map, noisy waves
        self.assertIn("reliability", car)
        sr = d["slot_reading"]
        self.assertIn("Google's slot left out", sr["label"])
        self.assertEqual(sr["models"], [FAB, GPT])
        self.assertEqual((sr["seed"], sr["presence"]["n"]), (470045, 112))
        self.assertNotIn("verdict", sr["presence"])
        # equals the plain two-model run (Argon's S0 failed at t6): the rho does not depend on the seed
        b, _ = SC.score(self.t4, self.t6_drop1, CFG, t5=self.t5)
        self.assertEqual(sr["presence"]["rho"], b["verdicts"]["H_Stab3m_Presence"]["rho"])

    def test_unit_table_has_no_slot_panel_columns(self):
        out, rows = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        self.assertFalse([c for c in rows[0] if "slotpanel" in c])
        self.assertIn("pi_t6_S0", rows[0])
        self.assertIn("phi_t6_S0", rows[0])

    def test_no_slot_reading_when_google_is_unchanged(self):
        out, _ = SC.score(self.t4, self.t6, CFG, t5=self.t5)
        self.assertIn("unchanged", out["descriptives"]["slot_reading"]["note"])
        self.assertNotIn("slot_label", out["verdicts"]["H_Stab3m_Presence"])

    def test_mc_complete_on_t6s_own_panel_is_786(self):
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        mcs = out["manipulation_checks_t6"]
        mine = mcs["MC_Complete_t6_panel"]
        self.assertEqual((mine["answered"], mine["expected"], mine["pass"]), (786, 786, True))
        self.assertEqual(mine["panel"], SC.T6_N3)

    def test_served_ids_and_budget_use_the_original_records(self):
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        sv = out["manipulation_checks_t6"]["MC_Served_change"]["t4_t6"][GEM]
        self.assertEqual(sv["t4"], [GEM])
        self.assertEqual(sv["t6"], ["gemini-4-carbon"])
        self.assertTrue(sv["flag_changed"])
        self.assertIn("model changed", sv["model_changed"])
        self.assertEqual(out["manipulation_checks_t6"]["MC_Budget"]["t6_calls_usd"],
                         round(sum(SC.BG.record_cost(r) for r in self.t6c[0]), 4))

    def test_a_served_id_outside_the_rule_is_excluded(self):
        out, _ = SC.score(self.t4, self.t6c_bad_served, CFG, t5=self.t5)
        car = out["descriptives"]["extra_arms"]["gemini-4-carbon"]
        self.assertEqual(car["answered"], 0)                      # served gemini-4-neon for gemini-4-carbon: excluded
        self.assertGreater(car["served_mismatch"], 0)
        self.assertFalse(out["manipulation_checks_t6"]["MC_Complete_t6_panel"]["pass"])
        self.assertEqual(out["verdicts"]["H_Stab3m_Presence"]["models"], [FAB, GPT])    # the slot is dropped by v0.42's rule
        self.assertTrue(SC.S.served_ok("gemini-4-carbon", "models/gemini-4-carbon"))
        self.assertTrue(SC.S.served_ok("gemini-4-carbon", "gemini-4-carbon-2027-01-15"))
        self.assertFalse(SC.S.served_ok("gemini-4-carbon", "gemini-4-argon"))

    def test_availability_names_carbon_and_v134_tag(self):
        v134 = {"tag": "v1.34-prereg-rN", "on_origin": True}
        ok = {"models": {m: {"available": True} for m in SC.T6_N3 + SC.EXTRA_ARMS + ["claude-sonnet-5-5"]}, "v1_34_prereg": v134}
        a = SC.availability_check(ok)
        self.assertTrue(a["pass"])
        self.assertEqual(a["not_available"], [])
        self.assertTrue(a["v1_34_tag_on_origin"])
        self.assertEqual(a["v1_34_prereg"]["tag"], "v1.34-prereg-rN")
        off = SC.availability_check({**ok, "v1_34_prereg": {"tag": "x", "on_origin": False}})
        self.assertFalse(off["v1_34_tag_on_origin"])
        self.assertTrue(off["pass"])                                   # record only (D1): the field never fails MC_Available
        self.assertIn("record only", off["v1_34_prereg"]["note"])
        self.assertFalse(SC.availability_check({"models": ok["models"]})["v1_34_tag_on_origin"])
        argon = {"models": {m: {"available": True} for m in SC.MODELS + SC.EXTRA_ARMS}, "v1_34_prereg": v134}
        b = SC.availability_check(argon)
        self.assertFalse(b["pass"])
        self.assertIn("gemini-4-carbon", b["not_available"])

    def test_grounding_leg_is_pending_at_scoring_and_carried_only_by_the_carry_function(self):
        d = self.tmp / "g122"
        d.mkdir(exist_ok=True)
        f = d / "v122_stage2.json"
        f.write_text(json.dumps({"HB45_t4t6": {"verdict": "CONFIRMED", "rho": 0.61, "seed": 122452,
                                               "t6_panel": ["claude-fable-5-2", "gpt-6-astra"]}}))
        # S5: the scorer has no route for a carried verdict: a file in extras is ignored, and the CLI has no such option
        out0, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5, extras={"grounding_carried": f, "grounding_commit": "abc1234"})
        self.assertEqual(out0["parts"]["Grounding"]["verdict"], "PENDING")
        import subprocess
        h = subprocess.run([sys.executable, str(HERE.parent / "score_v0_47.py"), "--help"], capture_output=True, text=True).stdout
        self.assertNotIn("--v122-grounding", h)
        self.assertNotIn("--v122-commit", h)
        g = SC.grounding_carried(f, "abc1234")                 # the function the carry script uses for the label
        self.assertEqual(g["verdict"], "CARRIED")
        self.assertEqual(g["carried"]["HB45_t4t6"]["seed"], 122452)
        self.assertEqual(len(g["inputs_sha256"]), 64)
        self.assertEqual(g["read_at_commit"], "abc1234")
        self.assertIn("reduced panel at t6", g["panel_label"])                 # S2: two models at t6, three at t4
        self.assertIn("G*_t4 on three models", g["panel_label"])
        self.assertNotIn("p_perm", g)                                   # t6 computes no Grounding test
        # only v1.22's own file name is accepted
        other = d / "hb45_t4t6.json"
        other.write_text(f.read_text())
        with self.assertRaises(SC.Halt):
            SC.grounding_carried(other)
        # a locked component score for Grounding is ignored: the leg has one owner
        out2, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5, extras={"components": {"Grounding": (f, f, "PASS")}})
        self.assertEqual(out2["parts"]["Grounding"]["verdict"], "PENDING")
        self.assertIn("carried from study v1.22 Stage 2", out2["parts"]["Grounding"]["reason"])
        self.assertIn("v1.22", out2["parts"]["Grounding"]["owner"])
        self.assertEqual(out2["parts"]["Coverage"]["verdict"], "NOT MEASURED")


class TestR4Outputs(Base):
    """r4 additions: brand table, S-COI, series sensitivity, legacy descriptive, slot label rule, required availability."""

    def test_the_lock_tag_and_text_names(self):
        self.assertEqual(SC.PREREG_TAG, "v0.47-prereg-r5")
        self.assertEqual(SC.PREREG_TEXT, "osf/v47/prereg/PRE_REGISTRATION_v0_47.md")
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        self.assertEqual(out["prereg"], SC.PREREG_TEXT)
        self.assertEqual(out["prereg_tag"], "v0.47-prereg-r5")

    def test_brand_table_has_the_columns_v113_reads(self):
        out, rows, brand = SC.score(self.t4, self.t6c, CFG, t5=self.t5, brand=True)
        self.assertEqual(len(brand), 112)
        for c in ("S0", "S1"):
            for col in (f"pi_N3_{c}", f"phi_N3_{c}", f"phi_partition_N3_{c}"):
                self.assertIn(col, brand[0], col)
        self.assertTrue(all(r["phi_partition_N3_S0"] in ("defined", "saturated", "zero", "", None) or r["phi_partition_N3_S0"] for r in brand))
        # the S1 N3 columns hold the two models that were asked (Google's S1 calls are not made); S0 holds all three
        w6 = V.Wave(*SC.slot_view(self.t6c), V.brands_list(), "t6")
        s1 = S.pi_hat(w6.D, [FAB, GPT], "S1")
        for r in brand[:10]:
            self.assertAlmostEqual(r["pi_N3_S1"], s1[(r["substrate"], r["brand"])], places=12)
        s0 = S.pi_hat(w6.D, [FAB, GPT, GEM], "S0")
        for r in brand[:10]:
            self.assertAlmostEqual(r["pi_N3_S0"], s0[(r["substrate"], r["brand"])], places=12)
        d = self.tmp / "brand_out"
        SC.write_outputs(out, rows, d, brand)
        tbl = list(csv.DictReader(open(d / "v47_brand_table.csv", newline="")))
        self.assertEqual(len(tbl), 112)
        self.assertFalse((d / "_unused_verdicts.json").exists())

    def test_brand_table_is_readable_by_v113(self):
        import importlib.util
        import subprocess
        r = subprocess.run(["git", "-C", str(ROOT), "show", "v1.13-prereg-r1:osf/methodology/v1_13/scripts/score_v1_13.py"],
                           capture_output=True, text=True)
        if r.returncode != 0:
            self.skipTest("tag v1.13-prereg-r1 not available")
        f = self.tmp / "score_v1_13_ref.py"
        f.write_text(r.stdout)
        spec = importlib.util.spec_from_file_location("score_v1_13_ref", f)
        M = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(M)
        out, rows, brand = SC.score(self.t4, self.t6c, CFG, t5=self.t5, brand=True)
        d = self.tmp / "brand_out2"
        SC.write_outputs(out, rows, d, brand)
        tbl = list(csv.DictReader(open(d / "v47_brand_table.csv", newline="")))
        inv = {v: k for k, v in M.CODER_SUB.items()}
        units = {i: {"substrate": inv[r["substrate"]], "coder_key": r["brand"]} for i, r in enumerate(tbl)}
        for cond in ("S0", "S1"):
            pi = M.pi_t4(tbl, units, cond)
            self.assertEqual(len(pi), 112)
            self.assertTrue(all(v is None or 0.0 <= v <= 1.0 for v in pi.values()))
            self.assertGreater(sum(v is not None for v in pi.values()), 100)
        n3 = [FAB, GPT, GEM]
        p = M.p_t4(tbl, [], units, "S0", n3)       # reads pi_N3_S0 (no Phase A rows given)
        self.assertEqual(set(p), set(units))
        cs = M.c_star_t4(tbl, [], units, "S0", n3)
        self.assertEqual(set(cs), set(units))

    def test_s_coi_leaves_six_units_out(self):
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        c = out["descriptives"]["S_COI"]
        self.assertEqual(c["n_units"], 106)
        names = sorted(k[1] for k in map(tuple, c["units_left_out"]))
        self.assertEqual(len(names), 6)
        for want in ("Chevrolet", "BMW", "Bentley", "Eucerin", "Denon"):
            self.assertIn(want, names)
        self.assertIn(["v0.23", "S03"], c["units_left_out"])                  # Jack Daniel's
        self.assertEqual(c["H_Stab3m_Presence"]["n"], 106)
        self.assertEqual(c["H_Stab3m_Presence"]["seed"], 470041)
        self.assertEqual(c["H_Stab3m_Search_Presence"]["models"], [FAB, GPT])
        self.assertEqual(set(c["H_Series_Presence"]) - {"models", "seed"}, {"rho45", "rho46", "rho56"})
        self.assertNotIn("verdict", c["H_Stab3m_Presence"])               # descriptive, no verdict
        self.assertIn("descriptive", c["label"])

    def test_series_sensitivity_on_the_two_unchanged_models(self):
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        s = out["descriptives"]["series_sensitivity"]
        self.assertEqual(s["models"], [FAB, GPT])
        self.assertEqual(s["seed"], 470045)
        for k in ("rho45", "rho46", "rho56", "decay_rho45_minus_rho46"):
            self.assertTrue(math.isfinite(s["S0"][k]), k)
        self.assertAlmostEqual(s["S0"]["decay_rho45_minus_rho46"], s["S0"]["rho45"] - s["S0"]["rho46"], places=12)
        self.assertEqual(s["S1"]["models"], [FAB, GPT])
        self.assertTrue(math.isfinite(s["S1"]["rho45"]))
        none, _ = SC.score(self.t4, self.t6c, CFG, t5=None)
        self.assertIn("not computed", none["descriptives"]["series_sensitivity"]["note"])

    def test_legacy_t1_t3_descriptive(self):
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        lg = out["descriptives"]["legacy_t1_t3"]
        for w in ("t1", "t2", "t3"):
            self.assertEqual(lg[f"t6_vs_{w}"]["n"], 112)
            self.assertTrue(math.isfinite(lg[f"t6_vs_{w}"]["rho_pw"]))
        self.assertIn("t3_vs_t4_generation_contrast", lg)
        self.assertIn("descriptive only", lg["label"])

    def test_slot_label_only_where_the_slot_is_in_the_verdict(self):
        one = SC.score(self.t4, self.t6c_bad_served, CFG, t5=self.t5)[0]["verdicts"]       # slot dropped: two models
        self.assertNotIn("slot_label", one["H_Stab3m_Presence"])
        self.assertNotIn("slot_label", one["H_Stab3m_Search_Presence"])

    def test_every_verdict_with_the_slot_carries_the_label_undetermined_included(self):
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=None)             # no t5: the series verdict is UNDETERMINED
        h = out["verdicts"]["H_Series_Presence"]
        self.assertEqual(h["verdict"], "UNDETERMINED")
        self.assertIn("model changed (Google slot)", h["slot_label"])

    def test_inputs_sha256_covers_every_file_load_dir_reads(self):
        import hashlib
        sink = {}
        d = self.tmp / "t6c"
        out = SC.load_dir_hashed(d, "t6_raw.jsonl", "t6", sink)
        self.assertEqual(len(out), 3)
        self.assertIn("t6/t6_raw.jsonl", sink)
        coded = [k for k in sink if k.startswith("t6/coded/")]
        self.assertGreaterEqual(len(coded), 2)
        for k, v in sink.items():
            self.assertEqual(v, hashlib.sha256((d / k[len("t6/"):]).read_bytes()).hexdigest(), k)
        on_disk = sorted(str(p.relative_to(d)) for p in (d / "coded").glob("*.csv"))
        self.assertEqual(sorted(k[len("t6/"):] for k in coded), on_disk)        # every coded table that exists is hashed

    def test_mc_budget_reports_the_interface_ping(self):
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        b = out["manipulation_checks_t6"]["MC_Budget"]
        self.assertEqual(b["interface_ping_usd"], 0.000984)
        self.assertIn("2026-12-12", b["interface_ping_note"])

    def test_run_requires_the_availability_record(self):
        with self.assertRaises(SC.Halt):
            SC.score(self.t4, self.t6c, CFG, t5=self.t5, require_availability=True)
        bad = {"models": {m: {"available": True} for m in [FAB, GPT]}, "v1_34_prereg": {"tag": "x", "on_origin": False}}
        with self.assertRaises(SC.Halt):
            SC.score(self.t4, self.t6c, CFG, t5=self.t5, extras={"availability": bad}, require_availability=True)
        good = {"models": {m: {"available": True} for m in SC.T6_N3 + SC.EXTRA_ARMS}, "v1_34_prereg": {"tag": "x", "on_origin": False}}
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5, extras={"availability": good}, require_availability=True)
        self.assertTrue(out["manipulation_checks_t6"]["MC_Available"]["pass"])       # on_origin false does not block the scorer
        self.assertFalse(out["manipulation_checks_t6"]["MC_Available"]["v1_34_tag_on_origin"])

    def test_t5_verdicts_sha_is_stored_and_the_tag_copy_is_required(self):
        f = self.tmp / "v45_verdicts_x.json"
        f.write_text("{}")
        self.assertFalse(SC.file_at_tag_equal(f, "v0.45-scoring-locked", "osf/v45/v45_verdicts.json"))
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5, extras={"inputs_sha256": {"v45_verdicts": "0" * 64}})
        self.assertEqual(out["inputs_sha256"], {"v45_verdicts": "0" * 64})

    def _run_cli(self, *args):
        import subprocess
        return subprocess.run([sys.executable, str(HERE.parent / "score_v0_47.py"), "--run", *args],
                              capture_output=True, text=True)

    def test_run_requires_every_input_including_j1_and_the_t5_files(self):
        full = {"--t4-dir": "a", "--t6-dir": "b", "--t4-brand-table": "c", "--availability": "d",
                "--j1": "e", "--t5-dir": "f", "--t5-unit-table": "g", "--t5-verdicts": "h"}
        for drop in full:
            args = []
            for k, v in full.items():
                if k != drop:
                    args += [k, v]
            r = self._run_cli(*args)
            self.assertEqual(r.returncode, 2, drop)
            self.assertIn(drop, r.stderr.split("missing:")[-1], drop)

    def test_run_refuses_a_j1_record_that_did_not_pass(self):
        j1 = self.tmp / "j1_fail.json"
        j1.write_text(json.dumps({"verdict": {"pass": False}, "t4_codes": {}}))
        args = ["--t4-dir", "a", "--t6-dir", "b", "--t4-brand-table", "c", "--availability", "d",
                "--j1", str(j1), "--t5-dir", "f", "--t5-unit-table", "g", "--t5-verdicts", "h"]
        r = self._run_cli(*args)
        self.assertEqual(r.returncode, 3)
        self.assertIn("REFUSED", r.stderr)
        self.assertIn("J1", r.stderr)

    def test_j1_and_component_options_are_in_the_cli(self):
        import subprocess
        h = subprocess.run([sys.executable, str(HERE.parent / "score_v0_47.py"), "--help"], capture_output=True, text=True).stdout
        for opt in ("--j1", "--component", "--availability"):
            self.assertIn(opt, h)


class TestT6Scoring(Base):
    def test_stable_waves(self):
        out, rows = SC.score(self.t4, self.t6, CFG, t5=self.t5)
        v = out["verdicts"]
        self.assertEqual(v["H_Stab3m_Presence"]["verdict"], "CONFIRMED")
        self.assertEqual(v["H_Stab3m_Presence"]["seed"], 470041)
        self.assertEqual(v["H_Stab3m_Presence"]["n"], 112)
        self.assertEqual(v["H_Stab3m_Drift"]["verdict"], "CONFIRMED")
        self.assertEqual(v["H_Series_Presence"]["verdict"], "CONFIRMED")
        self.assertEqual(v["H_Series_Presence"]["rho46"]["source"], "H_Stab3m_Presence")
        self.assertIn("recomputed", v["H_Series_Presence"]["rho45"]["source"])
        self.assertIn("ci95", v["H_Series_Presence"]["decay_rho45_minus_rho46"])
        self.assertEqual(len(rows), 112)
        self.assertIn("pi_t5_S0", rows[0])
        self.assertEqual(out["parts"]["Ranking"]["verdict"], "NOT RETESTED")
        self.assertEqual(out["parts"]["Coverage"]["verdict"], "NOT MEASURED")

    def test_extra_arms_never_enter_the_panel_but_are_described(self):
        out, _ = SC.score(self.t4, self.t6, CFG, t5=self.t5)
        self.assertEqual(out["verdicts"]["H_Stab3m_Presence"]["models"], [FAB, GPT, GEM])
        mc = out["manipulation_checks_t6"]["MC_Complete"]
        self.assertEqual(mc["outside_design"]["n"], 180)          # the arms are outside the N3 design
        self.assertTrue(mc["pass"])
        arms = out["descriptives"]["extra_arms"]
        for arm, partner in (("gpt-6.3-astra", "gpt-6-astra"), ("claude-opus-5-5", "claude-fable-5-2")):
            self.assertEqual(arms[arm]["answered"], 90)
            self.assertAlmostEqual(arms[arm]["continuity_rho_pw"][f"{partner}@t6"]["rho"], 1.0, places=9)  # copies
        self.assertIn("gpt-6-astra@t4", arms["gpt-6.3-astra"]["continuity_rho_pw"])
        self.assertGreater(out["descriptives"]["cost_usd_recorded_t6_all_arms"],
                           out["descriptives"]["t4_t6"]["cost_usd_recorded"]["t6"])        # gpt-6.3 priced

    def test_arms_do_not_change_n3_results(self):
        no_arms = MS.wave(lambda m, c, r: MS.noisy(self.base[m], m, c, r, 6), self.tmp / "t6n", "t6", T6_T0)
        a, _ = SC.score(self.t4, self.t6, CFG, t5=self.t5)
        b, _ = SC.score(self.t4, no_arms, CFG, t5=self.t5)
        for k in ("H_Stab3m_Presence", "H_Stab3m_Consistency", "H_Stab3m_Drift", "H_Stab3m_Search_Presence",
                  "H_Series_Presence"):
            self.assertEqual(j(a["verdicts"][k]), j(b["verdicts"][k]), k)

    def test_shuffled_t6_falsifies(self):
        out, _ = SC.score(self.t4, self.t6_shuf, CFG, t5=self.t5)
        v = out["verdicts"]
        self.assertEqual(v["H_Stab3m_Presence"]["verdict"], "FALSIFIED")
        self.assertEqual(v["H_Series_Presence"]["verdict"], "FALSIFIED")
        self.assertGreater(v["H_Series_Presence"]["decay_rho45_minus_rho46"]["value"], 0.3)

    def test_no_t5_series_undetermined_t4_t6_unaffected(self):
        a, _ = SC.score(self.t4, self.t6, CFG, t5=None)
        b, _ = SC.score(self.t4, self.t6, CFG, t5=self.t5)
        self.assertEqual(a["verdicts"]["H_Series_Presence"]["verdict"], "UNDETERMINED")
        self.assertEqual(j(a["verdicts"]["H_Stab3m_Presence"]), j(b["verdicts"]["H_Stab3m_Presence"]))
        self.assertIsNone(a["manipulation_checks_t6"]["G4_t5_parity"]["pass"])

    def test_series_undetermined_when_t5_lost_two_models(self):
        out, _ = SC.score(self.t4, self.t6, CFG, t5=self.t5_drop2)
        self.assertEqual(out["verdicts"]["H_Series_Presence"]["verdict"], "UNDETERMINED")
        self.assertNotEqual(out["verdicts"]["H_Stab3m_Presence"]["verdict"], "UNDETERMINED")

    def test_carried_rho45_used_only_on_equal_panel(self):
        carried = {"rho": 0.81, "p_perm": 0.001, "n": 112, "models": [FAB, GPT, GEM]}
        out, _ = SC.score(self.t4, self.t6, CFG, t5=self.t5, extras={"carried45": carried})
        r45 = out["verdicts"]["H_Series_Presence"]["rho45"]
        self.assertEqual(r45["rho"], 0.81)
        self.assertIn("carried", r45["source"])
        out2, _ = SC.score(self.t4, self.t6_drop1, CFG, t5=self.t5, extras={"carried45": carried})
        r45b = out2["verdicts"]["H_Series_Presence"]["rho45"]
        self.assertIn("recomputed", r45b["source"])
        self.assertEqual(r45b["models"], [FAB, GPT])

    def test_mc_gap_t6_ranges(self):
        out, _ = SC.score(self.t4, self.t6, CFG, t5=self.t5)
        g = out["manipulation_checks_t6"]["MC_Gap"]
        self.assertAlmostEqual(g["from_t4"]["days"], 92.29, places=1)
        self.assertTrue(g["from_t4"]["pass"])
        self.assertAlmostEqual(g["from_t5"]["days"], 71.0, places=1)
        self.assertTrue(g["from_t5"]["pass"])
        early = MS.wave(lambda m, c, r: MS.noisy(self.base[m], m, c, r, 6), self.tmp / "t6e", "t6", T5_T0)
        o2, _ = SC.score(self.t4, early, CFG, t5=self.t5)
        self.assertFalse(o2["manipulation_checks_t6"]["MC_Gap"]["from_t4"]["pass"])

    def test_s1_median_call_times_for_v134(self):
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        m = out["manipulation_checks_t6"]["MC_Gap"]["S1_median_call_time_utc"]
        self.assertEqual(sorted(m), ["t4", "t5", "t6"])
        self.assertTrue(all(m.values()))
        self.assertTrue(m["t4"] < m["t5"] < m["t6"])
        self.assertTrue(m["t6"].startswith("2027-02-12"))

    def test_g4_t5_parity(self):
        brands = V.brands_list()
        o45, rows45 = V.score(self.t4, self.t5, CFG)                 # v0.45's own scorer writes the unit table
        d = self.tmp / "g4"
        V.write_outputs(o45, rows45, d)
        ut = d / "v45_unit_table.csv"
        out, _ = SC.score(self.t4, self.t6, CFG, t5=self.t5, extras={"t5_unit_table": ut})
        self.assertTrue(out["manipulation_checks_t6"]["G4_t5_parity"]["pass"], out["manipulation_checks_t6"]["G4_t5_parity"])
        rd = list(csv.DictReader(open(ut, newline="")))
        rd[3]["pi_t5_S0"] = str(float(rd[3]["pi_t5_S0"]) + 0.01)
        with open(d / "bad.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rd[0]))
            w.writeheader()
            w.writerows(rd)
        with self.assertRaises(SC.Halt):
            SC.score(self.t4, self.t6, CFG, t5=self.t5, extras={"t5_unit_table": d / "bad.csv"})
        self.assertEqual(len(brands), 112)

    def test_probe_parity_halts(self):
        raw, A, B = self.t6
        raw2 = [dict(r) for r in raw]
        raw2[0]["prompt"] += " (changed)"
        with self.assertRaises(SC.Halt):
            SC.score(self.t4, (raw2, A, B), CFG)

    def test_availability_and_relabel(self):
        rec = {"models": {m: {"available": True} for m in SC.T6_N3 + ["claude-sonnet-5-5"]}}
        a = SC.availability_check(rec)
        self.assertTrue(a["pass"])
        self.assertEqual(a["extra_arms_dropped"], SC.EXTRA_ARMS)
        self.assertEqual(SC.relabel({"t5|x": {"rel3_t4": 1, "still_below_t5": 2, "t50": 3}}, {"t4": "t5", "t5": "t6"}),
                         {"t6|x": {"rel3_t5": 1, "still_below_t6": 2, "t50": 3}})
        out, _ = SC.score(self.t4, self.t6, CFG)
        keys = json.dumps(out["descriptives"]["t4_t6"])
        self.assertNotIn('"t5|', keys)
        self.assertIn('"t6|', keys)

    def test_outputs_written_and_json_clean(self):
        out, rows = SC.score(self.t4, self.t6, CFG, t5=self.t5)
        d = self.tmp / "out"
        SC.write_outputs(out, rows, d)
        data = json.loads((d / "v47_verdicts.json").read_text())
        self.assertEqual(data["phase"], "v0.47")
        self.assertTrue(math.isfinite(data["verdicts"]["H_Stab3m_Presence"]["rho"]))
        self.assertEqual(len(list(csv.DictReader(open(d / "v47_unit_table.csv")))), 112)


if __name__ == "__main__":
    unittest.main(verbosity=1)
