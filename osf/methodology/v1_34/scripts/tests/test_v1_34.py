"""v1.34 r2 tests: pins, config against the imported constants, the gate over every verdict combination, panel logic and the
one-provider rule, the consequence row against the text, Stage 0's guard, the Google-never-read fixtures, unit tests of the
loader and the counts, RP1 parity against v1.13 S2 (t4) and v0.45's component_leg (S1), the lock manifest and the P6 stub.
Offline. Data-dependent tests skip unless AIAS_V42_DIR / AIAS_V45_DIR point at the archived folders.

The t5 three-provider reproduction (RP1 t5 half and RP2) runs as a code check on archived data, by the decision of 2026-12-12,
11:40 am CT; it compares verdict labels with v1.22's published ones and reports no statistic from Google's grounded answers."""
import itertools
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import config_v1_34 as CFG  # noqa: E402
import score_v1_34 as SC  # noqa: E402
import world_v1_34 as W  # noqa: E402
import lock_manifest_v1_34 as LM  # noqa: E402

A, S = SC.A, SC.S
C, M, F, U = CFG.C, CFG.M, CFG.F, CFG.U
V4 = (C, M, F, U)
REPO = SC.REPO
V42 = os.environ.get(CFG.ENV_V42)
V45 = os.environ.get(CFG.ENV_V45)


def oracle(hg1, hg2, hg3, hg3b, hg4):
    """Section 5, written independently of score_v1_34.gate."""
    core = [hg1, hg2, hg3]
    if any(x == F for x in core):
        return "FAIL"
    if any(x == U for x in core):
        return U
    if all(x == C for x in core) and hg3b != F and hg4 != F:
        return "PASS"
    return M


class TestPinsAndConfig(unittest.TestCase):
    def test_pins_match(self):
        self.assertTrue(SC.PINS and all(v["match"] for v in SC.PINS.values()), SC.PINS)

    def test_pin_rows_cover_every_pin(self):
        rows = SC.verify_pins()
        self.assertEqual(len(rows), len(CFG.PINNED_FILES) + len(CFG.PINNED_TAG_BLOBS))

    def test_constants_equal_imported(self):
        self.assertEqual(CFG.N_PERM, A.N_PERM)
        self.assertEqual(CFG.FLOOR_C, A.FLOOR_G)
        self.assertEqual(CFG.SEEDS, {"HG1": 134001, "HG2": 134002, "HG3": 134003, "HG4": 134004, "HG3b": 134005})
        self.assertEqual(CFG.SEED_S2_PARITY, A.SEEDS["sensitivities"])
        self.assertEqual(CFG.SEED_BOOTSTRAP, A.SEEDS["bootstrap"])
        self.assertEqual(CFG.WORLD_SEEDS, tuple(w[0] for w in CFG.WORLDS))

    def test_provider_set_and_google_never(self):
        self.assertEqual(set(CFG.PROVIDERS), {"anthropic", "openai"})


class TestGate(unittest.TestCase):
    def test_all_combinations(self):
        n = 0
        for combo in itertools.product(V4, repeat=5):
            self.assertEqual(SC.gate(*combo), oracle(*combo), combo)
            n += 1
        self.assertEqual(n, 4 ** 5)

    def test_spot_rows(self):
        self.assertEqual(SC.gate(C, C, C, C, C), "PASS")
        self.assertEqual(SC.gate(C, C, C, U, U), "PASS")          # HG3b and HG4 downgrade only on FALSIFIED
        self.assertEqual(SC.gate(C, C, C, F, C), M)
        self.assertEqual(SC.gate(C, C, C, C, F), M)
        self.assertEqual(SC.gate(C, C, M, C, C), M)
        self.assertEqual(SC.gate(C, M, C, C, C), M)
        self.assertEqual(SC.gate(F, U, U, U, U), "FAIL")
        self.assertEqual(SC.gate(C, U, M, C, C), U)
        self.assertEqual(SC.gate(C, C, F, F, F), "FAIL")

    def test_one_provider_rule(self):
        self.assertEqual(SC.gate(C, C, C, C, C, one_provider=True), M)
        self.assertEqual(SC.gate(F, C, C, C, C, one_provider=True), "FAIL")
        self.assertEqual(SC.gate(C, U, C, C, C, one_provider=True), U)
        self.assertEqual(SC.gate(C, C, M, C, C, one_provider=True), M)

    def test_no_panel(self):
        self.assertEqual(SC.gate(C, C, C, C, C, no_panel=True), U)


class TestPanelLogic(unittest.TestCase):
    P5 = {"claude-fable-5-2": "anthropic", "gpt-6-astra": "openai"}

    def test_two_common_no_label(self):
        r = SC.panel_logic(list(self.P5), self.P5, list(self.P5), self.P5, ("a", "b", "c"))
        self.assertEqual(r["mode"], "common panel")
        self.assertEqual(r["labels"], [])

    def test_one_slot_replaced_model_changed(self):
        p6 = {"claude-fable-5-2": "anthropic", "gpt-6-2": "openai"}
        r = SC.panel_logic(list(self.P5), self.P5, list(p6), p6, ("a", "b", "c"))
        self.assertEqual(r["mode"], "provider-slot retest")
        self.assertEqual(r["labels"], [CFG.LABEL_MODEL_CHANGED])

    def test_one_provider_label(self):
        p6 = {"claude-fable-5-2": "anthropic"}
        r = SC.panel_logic(list(self.P5), self.P5, list(p6), p6, ("a", "b", "c"))
        self.assertEqual(r["labels"], [CFG.LABEL_ONE_PROVIDER])
        self.assertEqual(r["m5"], ["claude-fable-5-2"])

    def test_l13_labels_and_gate(self):
        """Pre-registrant's confirmation of 2026-12-12, 11:40 am CT: 'model changed' leaves a PASS a PASS; 'one provider' reads MARGINAL."""
        p6 = {"claude-fable-5-2": "anthropic", "gpt-6-2": "openai"}
        lab = SC.panel_logic(list(self.P5), self.P5, list(p6), p6, ("a", "b", "c"))["labels"]
        self.assertEqual(SC.gate(C, C, C, C, C, one_provider=CFG.LABEL_ONE_PROVIDER in lab), "PASS")
        p1 = {"claude-fable-5-2": "anthropic"}
        lab = SC.panel_logic(list(self.P5), self.P5, list(p1), p1, ("a", "b", "c"))["labels"]
        self.assertEqual(SC.gate(C, C, C, C, C, one_provider=CFG.LABEL_ONE_PROVIDER in lab), M)

    def test_reduced_panel_label(self):
        r = SC.panel_logic(list(self.P5), self.P5, list(self.P5), self.P5, ("a", "b"))
        self.assertIn(CFG.LABEL_REDUCED_PANEL, r["labels"])

    def test_no_panel(self):
        r = SC.panel_logic(list(self.P5), self.P5, [], {}, ())
        self.assertEqual(r["mode"], "none")


class TestConsequence(unittest.TestCase):
    def test_rows_equal_text(self):
        md = (REPO / CFG.PREREG_DIR / "PRE_REGISTRATION_v1_34.md").read_text(encoding="utf-8").replace("\\*", "*")
        norm = lambda t: re.sub(r"\s+", " ", t).strip()
        for gr in ("PASS", "FAIL", M, U):
            row = SC.consequence(gr)
            self.assertIn(norm(row["text"]), norm(md), gr)

    def test_not_run_row_present(self):
        doc = json.loads((REPO / CFG.DECISION_FILE).read_text(encoding="utf-8"))
        self.assertIn("NOT RUN", doc["consequence"])

    def test_read_from_given_file(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.json"
            p.write_text(json.dumps({"consequence": {"PASS": "a", "FAIL, MARGINAL or UNDETERMINED": "b"}}))
            self.assertEqual(SC.consequence("PASS", p)["text"], "a")
            self.assertEqual(SC.consequence(U, p)["text"], "b")
            p.write_text(json.dumps({}))
            with self.assertRaises(SystemExit):
                SC.consequence("PASS", p)


class TestStage0Guard(unittest.TestCase):
    def test_planted_raw_file_refuses(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            SC.guard_no_t6(roots=[root], ref_names=[])
            (root / "osf/t6/data").mkdir(parents=True)
            (root / "osf/t6/data/t6_raw.jsonl").write_text("{}\n")
            with self.assertRaises(SC.Refused):
                SC.guard_no_t6(roots=[root], ref_names=[])

    def test_planted_v047_raw_refuses(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "osf/v47/data").mkdir(parents=True)
            (root / "osf/v47/data/v47_raw.jsonl").write_text("{}\n")
            with self.assertRaises(SC.Refused):
                SC.guard_no_t6(roots=[root], ref_names=[])

    def test_ref_names(self):
        with tempfile.TemporaryDirectory() as d:
            for ok in ("t6-prep-r2", "t6-prereg-draft", "v0.45-acquisition-locked", "grounding-redesign-prereg"):
                SC.guard_no_t6(roots=[Path(d)], ref_names=[ok])
            for bad in ("t6-acquisition-locked", "t6_collected", "v0.47-acquisition-locked", "t6-raw-r1"):
                with self.assertRaises(SC.Refused, msg=bad):
                    SC.guard_no_t6(roots=[Path(d)], ref_names=[bad])

    def test_real_refs_and_tree_hold_no_t6(self):
        self.assertEqual(SC.t6_hits(strict=False), [])

    def test_stage1_refuses_without_lock_or_t6_tag(self):
        if SC.S.tag_commit_on_origin(CFG.PREREG_TAG):
            self.skipTest("the pre-registration tag is on origin")
        with self.assertRaises(SC.Refused):
            SC.guard_stage1("/nonexistent", "0" * 40, "t6-acquisition-locked", tempfile.gettempdir())
        with self.assertRaises(SC.Refused):
            SC.guard_lock()


class TestLoaderAndCounts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.units, cls.classes = A.load_brand_domains(), A.load_classes()
        cls.inp, cls.meta = W.make_world(cls.units, 134101)

    def test_google_never_selected(self):
        self.assertEqual(self.meta["google_reads"], 0)
        self.assertTrue(all(m in ("claude-fable-5-2", "gpt-6-astra") for m in self.inp["t6"]["kept"]))

    def test_google_record_raises_on_search(self):
        g = W.GoogleRecord({"provider": "google", "model_requested": "gemini-4-argon"})
        with self.assertRaises(Exception):
            g["search"]
        self.assertEqual(SC.split_providers([g, {"provider": "anthropic"}]), [{"provider": "anthropic"}])

    def test_carbon_slot_enters_comparators_not_g(self):
        inp, meta = W.make_world(self.units, 134108, google6=W.CARBON)
        self.assertIn(W.CARBON, inp["t6"]["panel_all"])           # Google still sets P and C*
        self.assertNotIn(W.CARBON, inp["t6"]["kept"])
        self.assertEqual(meta["google_reads"], 0)
        res = SC.evaluate(inp, n_perm=100, brief=True, with_hg3b=False)
        self.assertNotIn(CFG.LABEL_REDUCED_PANEL, res["labels"])

    def test_g_from_counts_equals_gstar(self):
        w = self.inp["t6"]["w"]
        counts = SC.unit_counts(w["sets"]["cite"], self.units)
        ours = SC.g_from_counts(counts, w["kept"], self.units)
        ref, _ = S.gstar(w["sets"]["cite"], self.units, CFG.FLOOR_C, "g")
        self.assertEqual(set(ours), set(ref))
        for k in ref:
            if ref[k] is None:
                self.assertIsNone(ours[k], k)
            else:
                self.assertAlmostEqual(ours[k], ref[k], places=12)

    def test_floor_below_six_not_rated(self):
        counts = {"m": {k: [3, 5, 10] for k in self.units}}
        g = SC.g_from_counts(counts, ["m"], self.units)
        self.assertTrue(all(v is None for v in g.values()))
        counts = {"m": {k: [3, 6, 10] for k in self.units}}
        g = SC.g_from_counts(counts, ["m"], self.units)
        self.assertTrue(all(abs(g[k] - 50.0) < 1e-12 for k, u in self.units.items() if u["status"] == "RESOLVED"))

    def test_m_denominator(self):
        counts = {"m": {k: [3, 6, 12] for k in self.units}}
        g = SC.g_from_counts(counts, ["m"], self.units, denominator="m")
        self.assertTrue(all(abs(v - 25.0) < 1e-12 for v in g.values() if v is not None))

    def test_not_rated_without_db(self):
        counts = {"m": {k: [None, 9, 9] for k in self.units}}
        g = SC.g_from_counts(counts, ["m"], self.units)
        for k, u in self.units.items():
            if u["status"] != "RESOLVED":
                self.assertIsNone(g[k])

    def test_counts_json_roundtrip(self):
        counts = {"m": {k: [1, 6, 7] for k in list(self.units)[:5]}}
        self.assertEqual(SC.counts_from_json(SC.counts_to_json(counts)), {"m": {k: [1, 6, 7] for k in list(self.units)[:5]}})

    def test_excluded_calls_rules(self):
        recs = self.inp["t6"]["w"]["cat"]
        panel = tuple(sorted({r["model_requested"] for r in recs}))
        ex = SC.excluded_calls(recs, panel)
        self.assertIsInstance(ex, set)
        self.assertEqual(ex, SC.excluded_calls(recs, panel))
        self.assertEqual(SC.excluded_calls(recs, ()), {r["call_id"] for r in recs})     # an empty panel excludes every call

    def test_evaluate_null_world_is_deterministic(self):
        a = SC.evaluate(self.inp, n_perm=200, brief=True)
        b = SC.evaluate(self.inp, n_perm=200, brief=True)
        self.assertEqual(a, b)
        self.assertEqual(a["labels"], [])

    def test_sensitivity_specs(self):
        specs = SC.sensitivity_specs(self.inp)
        for need in ("S-Sources", "S-COI", "S-House", "S-Floor3", "S-Floor10", "S-m", "S-Uncentred", "S-Text", "S-ModelChanged"):
            self.assertIn(need, specs)
        self.assertEqual(specs["S-Floor3"]["floor"], 3)
        self.assertEqual(specs["S-Floor10"]["floor"], 10)
        self.assertNotIn("S-P6arm", specs)                       # no arm input in the null world
        inp, _ = W.make_world(self.units, 134111, arm=True)
        self.assertIn("S-P6arm", SC.sensitivity_specs(inp))
        self.assertIn(CFG.LABEL_P6, SC.evaluate(inp, n_perm=100, brief=True, opts={"arm": True}, with_hg3b=False)["labels"])

    def test_sensitivity_run_lists_unavailable(self):
        base = SC.evaluate(self.inp, n_perm=100, with_hg3b=False)
        out = SC.run_sensitivities(self.inp, base, n_perm=100)
        self.assertIn("S-LOCO", out)
        self.assertIn("S-TwoModelPC", out["_not_available"])      # needs the real coded tables
        for k in ("S-Sources", "S-Uncentred", "S-ModelChanged"):
            self.assertIn(k, out)


@unittest.skipUnless(V42 and V45, "AIAS_V42_DIR and AIAS_V45_DIR not set")
class TestParity(unittest.TestCase):
    def test_rp1_t4_s2_four_rho(self):
        """v1.13's S2 (cited field, search on) on t4: the four rho_w to 1e-12 (seed 113009, no bootstrap)."""
        units, classes = A.load_brand_domains(), A.load_classes()
        bt = None
        for name in ("v42_brand_table_corrected_2026-11-25.csv", "v42_brand_table.csv"):
            if (Path(V42) / name).exists():
                bt = Path(V42) / name
                break
        w = S.load_wave_real("t4", str(Path(V42) / "data/t4_raw.jsonl"), str(Path(V42) / "data/coded"), str(bt), units, classes, {})
        sp = {k: CFG.SEED_S2_PARITY for k in A.SEEDS}
        r = A.gate_statistics(w["answers_cited"], units, w["P"], w["C"], None, None, A.N_PERM, 0, seeds=sp)
        want = {"H1_Sep_Presence": [0.19615339478231963, 0.31517271024981486],
                "H2_Sep_Consistency": [-0.0390199486285854, -0.07513306359768175]}
        for h, vals in want.items():
            got = [l["rho_w"] for l in r["legs"][h]]
            self.assertEqual(len(got), 2)
            for g, v in zip(got, vals):
                self.assertAlmostEqual(g, v, delta=1e-12, msg=h)

    def test_rp1_t5_and_rp2_code_check(self):
        """RP1 (t5 half) and RP2 as a code check: v1.22's own imported functions on the archived t4 and t5 data give v1.22's
        published S-Cited verdicts (HB1, HB2, HB4, with HB3 and GB) and its published Stage 1 verdicts. No Google statistic is
        reported by this study; the check compares verdict labels only (pre-registration sections 3.3 and 9.4)."""
        import parity_t5_v1_34 as PT
        out = PT.run(V42, V45)
        self.assertTrue(all(out["inputs_equal_published"].values()), out["inputs_equal_published"])
        self.assertTrue(out["RP1_t5_S_Cited"]["equal"], out["RP1_t5_S_Cited"])
        self.assertTrue(out["RP1_t5_S_Cited"]["HB1_HB2_HB4_equal"])
        self.assertTrue(out["RP2_stage1"]["equal"], out["RP2_stage1"])

    def test_s1_component_leg_seed(self):
        """HG3's retest is v1.22's retest_leg, which is v0.45's component_leg: the unit test on the seed."""
        SCv45 = S.load_v045()
        self.assertEqual(SCv45.COMPONENT_LEG_SEED if hasattr(SCv45, "COMPONENT_LEG_SEED") else CFG.SEED_COMPONENT_LEG,
                         CFG.SEED_COMPONENT_LEG)
        units = A.load_brand_domains()
        import numpy as np
        rng = np.random.default_rng(5)
        keys = [k for k, u in units.items() if u["status"] == "RESOLVED"][:60]
        gA = {k: float(rng.uniform(0, 30)) for k in keys}
        gB = {k: v + float(rng.normal(0, 5)) for k, v in gA.items()}
        r1 = S.retest_leg(gA, gB, units, CFG.SEED_COMPONENT_LEG, 300, 0, ())
        r2 = S.retest_leg(gA, gB, units, CFG.SEEDS["HG3"], 300, 0, ())
        self.assertEqual(r2["seed"], CFG.SEEDS["HG3"])
        self.assertEqual(r1["seed"], CFG.SEED_COMPONENT_LEG)
        self.assertAlmostEqual(r1["rho_pw"], r2["rho_pw"], places=12)          # the statistic does not depend on the seed

    def test_two_model_pc_m3_matches_comparators(self):
        """S-TwoModelPC's own computation with M = 3 (the t4 panel N3) reproduces v1.13's comparators from the raw coded rows
        (the brand table before the 2026-11-25 erratum, which is what v0.42's pi_hat and phi_panel recompute)."""
        units, _ = A.load_brand_domains(), None
        recs = A.read_jsonl(str(Path(V42) / "data/t4_raw.jsonl"))
        ca, cb = S.read_coded(str(Path(V42) / "data/coded"))
        bt = A.read_csv(str(Path(V42) / "v42_brand_table.csv"))
        panel = tuple(A.PANELS["N3"])
        P, Cm, ex = SC.comparators(recs, ca, cb, bt, units, panel)
        t = SC.two_model_pc(ca, cb, units, panel, ex)
        self.assertEqual(t["phi_max"], 9.0)
        n = 0
        for cond in ("S0", "S1"):
            for k in units:
                for a, b in ((P[cond][k], t["P"][cond][k]), (Cm[cond][k], t["C"][cond][k])):
                    self.assertEqual(a is None, b is None, (cond, k))
                    if a is not None:
                        self.assertAlmostEqual(a, b, places=9)
                        n += 1
        self.assertGreater(n, 300)


class TestManifest(unittest.TestCase):
    def test_check_upload_clean_and_dirty(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "ok.txt").write_text("a plain record\n" + "0" * 64 + "  file\n")
            self.assertEqual(LM.upload_problems(d), [])
            (d / CFG.FORBIDDEN_NAME).write_text("notes")
            (d / "vendor_pages").mkdir()
            (d / "p.txt").write_text("path " + "/" + "Users" + "/" + "x")
            (d / "k.txt").write_text("token sk-" + "a1" * 12)
            (d / "h.txt").write_text("study v0." + "38 here")
            probs = " | ".join(LM.upload_problems(d))
            for needle in ("design-notes file", "vendor pages folder", "forbidden token (path rule)",
                           "key-like string", "forbidden token (name rule)"):
                self.assertIn(needle, probs)
            self.assertNotIn("a1a1a1", probs)

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(LM.main(["--check-upload", d]), 0)
            Path(d, "k.txt").write_text("Bearer " + "x" * 30)
            self.assertEqual(LM.main(["--check-upload", d]), 1)

    def test_scripts_folder_is_clean(self):
        self.assertEqual(LM.upload_problems(HERE.parent), [])

    def test_manifest_lists_dependencies(self):
        deps = LM.dependencies()
        self.assertTrue(deps)
        for p in deps:
            self.assertTrue((REPO / p).exists(), p)


class TestP6Stub(unittest.TestCase):
    def test_refuses(self):
        r = subprocess.run([sys.executable, str(HERE.parent / "p6_arm_v1_34.py")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)
        self.assertIn("not coded", r.stderr)
        self.assertTrue((HERE.parent / "p6_arm_spec_v1_34.txt").exists())


if __name__ == "__main__":
    unittest.main()
