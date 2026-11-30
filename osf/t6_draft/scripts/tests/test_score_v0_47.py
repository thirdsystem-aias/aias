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
        rec = {"models": {m: {"available": True} for m in SC.MODELS + ["claude-sonnet-5-5"]}}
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
