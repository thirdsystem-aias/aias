#!/usr/bin/env python3
"""
Tests for score_v0_47.py (t6 scorer fork) on SYNTHETIC data only (outputs under a temporary directory). The waves are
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


def add_arms(wave, arms=(("gpt-6-astra", "gpt-6.2-astra"), ("claude-fable-5-2", "claude-opus-5-5")), served=None):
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
        cls.t6c = add_arms(carbonize(MS.wave(lambda m, c, r: MS.noisy(b[m], m, c, r, 6), cls.tmp / "t6c", "t6", T6_T0)))
        cls.t6c_bad_served = carbonize(MS.wave(lambda m, c, r: MS.noisy(b[m], m, c, r, 6), cls.tmp / "t6cb", "t6", T6_T0),
                                       served="gemini-4-neon")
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
    """r2 section 4.3: Google's slot at t6 is gemini-4-carbon (gemini-4-argon at t4 and t5 is deprecated). Under v0.45
    section 4.3 rule 3 the replacement enters no t4 -> t6 test."""

    def test_constants(self):
        self.assertEqual(SC.T6_N3, [FAB, GPT, "gemini-4-carbon"])
        self.assertEqual(SC.SLOT_REPLACEMENT, {"gemini-4-carbon": "gemini-4-argon"})
        self.assertEqual(SC.MODELS, [FAB, GPT, GEM])          # v0.42's series panel, imported unchanged

    def test_replacement_enters_no_test_reduced_panel(self):
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        v = out["verdicts"]
        self.assertEqual(v["H_Stab3m_Presence"]["models"], [FAB, GPT])
        self.assertEqual(v["H_Stab3m_Presence"]["panel"], "reduced panel")
        self.assertEqual(v["H_Stab3m_Presence"]["verdict"], "CONFIRMED")
        self.assertEqual(v["H_Stab3m_Search_Presence"]["models"], [FAB, GPT])
        self.assertEqual(v["H_Stab3m_Consistency"]["verdict"], "UNDETERMINED")          # phi needs all three N3 models
        self.assertIn("three", v["H_Stab3m_Consistency"]["reason"])
        self.assertEqual(v["H_Series_Presence"]["models"], [FAB, GPT])
        for k, h in v.items():
            self.assertIn("Google's slot changed", h["slot_label"], k)
        self.assertNotIn("gemini-4-carbon", json.dumps({k: h.get("models") for k, h in v.items()}))

    def test_n3_pair_results_equal_the_run_without_google_at_t6(self):
        a, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        b, _ = SC.score(self.t4, self.t6_drop1, CFG, t5=self.t5)       # Argon's S0 failed: the same two-model panel in S0
        self.assertEqual(a["verdicts"]["H_Stab3m_Presence"]["rho"], b["verdicts"]["H_Stab3m_Presence"]["rho"])

    def test_slot_descriptives(self):
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        d = out["descriptives"]
        car = d["extra_arms"]["gemini-4-carbon"]
        self.assertEqual((car["answered"], car["expected"], car["role"]), (292, 292, "slot replacement (N3 at t6)"))
        self.assertEqual(car["served"], ["gemini-4-carbon"])
        self.assertEqual(sorted(car["continuity_rho_pw"]), ["gemini-4-argon@t4", "gemini-4-argon@t5"])
        self.assertGreater(car["continuity_rho_pw"]["gemini-4-argon@t4"]["rho"], 0.5)      # same base map, noisy waves
        self.assertIn("reliability", car)
        sr = d["slot_reading"]
        self.assertEqual(sr["label"], "model changed (Google slot)")
        self.assertEqual((sr["t4_models"], sr["t6_models"]), (SC.MODELS, SC.T6_N3))
        self.assertEqual(sr["seed"], 470045)
        self.assertGreater(sr["presence"]["rho"], 0.5)
        self.assertEqual(sr["presence"]["n"], 112)
        self.assertIn("rho", sr["consistency"])
        self.assertNotIn("verdict", sr)
        self.assertNotIn("verdict", sr["presence"])

    def test_unit_table_carries_t6s_own_panel_columns(self):
        out, rows = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        for col in ("pi_t6_slotpanel_S0", "pi_t6_slotpanel_S1", "phi_t6_slotpanel_S0", "phi_partition_t6_slotpanel_S0"):
            self.assertIn(col, rows[0], col)
        self.assertTrue(any(r["phi_partition_t6_slotpanel_S0"] == "defined" for r in rows))
        d = self.tmp / "slotout"
        SC.write_outputs(out, rows, d)
        hdr = next(csv.reader(open(d / "v47_unit_table.csv", newline="")))
        self.assertIn("pi_t6_slotpanel_S1", hdr)
        _, rows_plain = SC.score(self.t4, self.t6, CFG, t5=self.t5)
        self.assertNotIn("pi_t6_slotpanel_S0", rows_plain[0])      # no slot columns when Google's slot is unchanged

    def test_no_slot_reading_when_google_is_unchanged(self):
        out, _ = SC.score(self.t4, self.t6, CFG, t5=self.t5)
        self.assertIn("unchanged", out["descriptives"]["slot_reading"]["note"])
        self.assertNotIn("slot_label", out["verdicts"]["H_Stab3m_Presence"])
        self.assertNotIn("gemini-4-carbon", out["descriptives"]["extra_arms"] and
                         [k for k, v in out["descriptives"]["extra_arms"].items() if v.get("answered")])

    def test_mc_complete_on_t6s_own_panel(self):
        out, _ = SC.score(self.t4, self.t6c, CFG, t5=self.t5)
        mcs = out["manipulation_checks_t6"]
        mine = mcs["MC_Complete_t6_panel"]
        self.assertEqual((mine["answered"], mine["expected"], mine["pass"]), (876, 876, True))
        self.assertEqual(mine["panel"], SC.T6_N3)
        self.assertFalse(mcs["MC_Complete"]["pass"])             # v0.42's own count names Argon: 584 of 876, by construction

    def test_served_id_must_equal_the_requested_id(self):
        out, _ = SC.score(self.t4, self.t6c_bad_served, CFG, t5=self.t5)
        car = out["descriptives"]["extra_arms"]["gemini-4-carbon"]
        self.assertEqual(car["answered"], 0)                      # served gemini-4-neon for gemini-4-carbon: excluded
        self.assertGreater(car["served_mismatch"], 0)
        self.assertFalse(out["manipulation_checks_t6"]["MC_Complete_t6_panel"]["pass"])
        self.assertTrue(SC.S.served_ok("gemini-4-carbon", "models/gemini-4-carbon"))
        self.assertTrue(SC.S.served_ok("gemini-4-carbon", "gemini-4-carbon-2027-01-15"))
        self.assertFalse(SC.S.served_ok("gemini-4-carbon", "gemini-4-argon"))

    def test_availability_names_carbon_not_argon(self):
        ok = {"models": {m: {"available": True} for m in SC.T6_N3 + SC.EXTRA_ARMS + ["claude-sonnet-5-5"]}}
        a = SC.availability_check(ok)
        self.assertTrue(a["pass"])
        self.assertEqual(a["not_available"], [])
        argon = {"models": {m: {"available": True} for m in SC.MODELS + SC.EXTRA_ARMS}}
        b = SC.availability_check(argon)
        self.assertFalse(b["pass"])
        self.assertIn("gemini-4-carbon", b["not_available"])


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
        for arm, partner in (("gpt-6.2-astra", "gpt-6-astra"), ("claude-opus-5-5", "claude-fable-5-2")):
            self.assertEqual(arms[arm]["answered"], 90)
            self.assertAlmostEqual(arms[arm]["continuity_rho_pw"][f"{partner}@t6"]["rho"], 1.0, places=9)  # copies
        self.assertIn("gpt-6-astra@t4", arms["gpt-6.2-astra"]["continuity_rho_pw"])
        self.assertGreater(out["descriptives"]["cost_usd_recorded_t6_all_arms"],
                           out["descriptives"]["t4_t6"]["cost_usd_recorded"]["t6"])        # gpt-6.2 priced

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
