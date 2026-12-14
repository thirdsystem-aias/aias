"""v1.34 r5 tests: pins, config against the imported constants, the gate over every verdict combination, panel logic and the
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
from unittest import mock

import numpy as np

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
T5_TABLE = "osf/methodology/v1_22/data/t5_brand_table_v1_22.csv"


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
        p6 = {"claude-fable-5-2": "anthropic", "gpt-6.3-astra": "openai"}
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
        p6 = {"claude-fable-5-2": "anthropic", "gpt-6.3-astra": "openai"}
        lab = SC.panel_logic(list(self.P5), self.P5, list(p6), p6, ("a", "b", "c"))["labels"]
        self.assertEqual(SC.gate(C, C, C, C, C, one_provider=CFG.LABEL_ONE_PROVIDER in lab), "PASS")
        p1 = {"claude-fable-5-2": "anthropic"}
        lab = SC.panel_logic(list(self.P5), self.P5, list(p1), p1, ("a", "b", "c"))["labels"]
        self.assertEqual(SC.gate(C, C, C, C, C, one_provider=CFG.LABEL_ONE_PROVIDER in lab), M)

    def test_reduced_panel_label_is_constant_on_s1_comparators(self):
        """R2-D: t6 collects no Google search-on call, so the S1 comparators are always built from two providers and every
        primary result carries the label; S-TwoModelPC (the same models for both conditions) does not add it."""
        r = SC.panel_logic(list(self.P5), self.P5, list(self.P5), self.P5, ("a", "b"))
        self.assertNotIn(CFG.LABEL_REDUCED_PANEL, r["labels"])
        inp, _ = W.make_world(A.load_brand_domains(), 134101)
        self.assertEqual(SC.evaluate(inp, n_perm=100, brief=True, with_hg3b=False)["labels"], [CFG.LABEL_REDUCED_PANEL])
        two = SC.evaluate(inp, n_perm=100, brief=True, opts={"comp": "two"}, with_hg3b=False)
        self.assertNotIn(CFG.LABEL_REDUCED_PANEL, two["labels"])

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

    def test_t6_hits_scans_every_worktree(self):
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            (Path(d2) / "osf/t6/data").mkdir(parents=True)
            (Path(d2) / "osf/t6/data/t6_raw.jsonl").write_text("{}\n")
            with mock.patch.object(SC, "worktree_roots", return_value=[Path(d1), Path(d2)]):
                self.assertEqual(len(SC.t6_hits(ref_names=[])), 1)
                with self.assertRaises(SC.Refused):
                    SC.guard_no_t6(ref_names=[])
        roots = SC.worktree_roots()
        self.assertIn(REPO.resolve(), [r.resolve() for r in roots])

    def test_stage0_clock(self):
        before = SC.parse_utc("2027-02-12T05:59:59Z")
        at = SC.parse_utc("2027-02-12T06:00:00Z")
        self.assertTrue(SC.guard_stage0_clock(now=before))
        with self.assertRaises(SC.Refused):
            SC.guard_stage0_clock(now=at)
        self.assertTrue(SC.guard_stage0_clock(now=at, late=True))

    def test_stage0_doc_refusals(self):
        rel = f"{CFG.STAGE0_DIR}/{CFG.STAGE0_NAME}"
        good = {"rehearsal": False, "score_v1_34_sha256": "abc"}
        self.assertTrue(SC.check_stage0_doc(good, rel, "abc"))
        for doc, r, sha in (({"rehearsal": True, "score_v1_34_sha256": "abc"}, rel, "abc"), ({"score_v1_34_sha256": "abc"}, rel, "abc"),
                            (good, f"{CFG.STAGE0_REHEARSAL_DIR}/{CFG.STAGE0_NAME}", "abc"), (good, rel, "different")):
            with self.assertRaises(SC.Refused):
                SC.check_stage0_doc(doc, r, sha)

    def test_stage0_commit_time_before_first_t6_call(self):
        first = "2027-02-13T12:00:00Z"
        ok = SC.check_stage0_time({}, "2027-02-10T09:00:00-06:00", first)
        self.assertTrue(ok["on_time"])
        with self.assertRaises(SC.Refused):
            SC.check_stage0_time({}, "2027-02-14T09:00:00+00:00", first)
        with self.assertRaises(SC.Refused):
            SC.check_stage0_time({"late": True}, "2027-02-14T09:00:00+00:00", first)
        late = SC.check_stage0_time({"late": True, "RP1_L3_file_reproduced": {"identical": True}}, "2027-02-14T09:00:00+00:00", first)
        self.assertEqual(late["label"], CFG.LABEL_STAGE0_LATE)

    def test_inputs_are_checked_against_the_tag(self):
        """A t6 input must equal the git object at the pinned ref: an edited or stale copy is refused."""
        with tempfile.TemporaryDirectory() as d:
            repo = Path(d)
            run = lambda *a: subprocess.run(["git", "-C", d, *a], check=True, capture_output=True)
            run("init", "-q")
            run("config", "user.email", "t@example.org")
            run("config", "user.name", "t")
            (repo / "osf").mkdir()
            f = repo / "osf" / "t6_raw.jsonl"
            f.write_text('{"a": 1}\n')
            run("add", "-A")
            run("commit", "-q", "-m", "x")
            run("tag", "t6-acquisition-locked")
            self.assertEqual(SC.check_files_at_ref([f], "t6-acquisition-locked", repo), 1)
            with self.assertRaises(SC.Refused):
                SC.check_files_at_ref([f], "no-such-tag", repo)
            f.write_text('{"a": 2}\n')
            with self.assertRaises(SC.Refused):
                SC.check_files_at_ref([f], "t6-acquisition-locked", repo)

    def test_stage1_refuses_wrong_or_unpinned_t6_tag(self):
        with mock.patch.object(SC, "guard_lock", return_value="c" * 40):
            with mock.patch.object(CFG, "T6_ACQ_TAG", None), mock.patch.object(CFG, "T6_SCORED_TAG", None):
                with self.assertRaises(SC.Refused):
                    SC.guard_stage1("/nonexistent", "0" * 40, "t6-acquisition-locked", tempfile.gettempdir())
            with mock.patch.object(CFG, "T6_ACQ_TAG", "t6-acquisition-locked"), mock.patch.object(CFG, "T6_SCORED_TAG", "t6-scoring-locked"):
                with self.assertRaises(SC.Refused):
                    SC.guard_stage1("/nonexistent", "0" * 40, "some-other-tag", tempfile.gettempdir())

    def test_not_run_record(self):
        with tempfile.TemporaryDirectory() as d:
            ns = type("N", (), {"out": d})()
            with mock.patch.object(SC, "list_refs", return_value=[]):
                with self.assertRaises(SC.Refused):
                    SC.run_not_run(ns, today="2027-03-30")
                out = SC.run_not_run(ns, today="2027-03-31")
            doc = json.loads(Path(out).read_text(encoding="utf-8"))
            self.assertEqual(doc["GR"], CFG.NOT_RUN)
            self.assertEqual(doc["consequence"], SC.consequence(CFG.NOT_RUN))
        with tempfile.TemporaryDirectory() as d:
            ns = type("N", (), {"out": d})()
            with mock.patch.object(SC, "list_refs", return_value=["t6-acquisition-locked"]):
                with self.assertRaises(SC.Refused):
                    SC.run_not_run(ns, today="2027-04-02")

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
        self.assertIn(CFG.LABEL_REDUCED_PANEL, res["labels"])
        self.assertIn(W.CARBON, inp["t6"]["comparator_models"]["S0"])       # Google's search-off answers set the S0 comparators
        self.assertNotIn(W.CARBON, inp["t6"]["comparator_models"]["S1"])    # no search-on Google answer is used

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
        self.assertEqual(a["labels"], [CFG.LABEL_REDUCED_PANEL])

    def test_sensitivity_specs(self):
        specs = SC.sensitivity_specs(self.inp)
        for need in ("S-Sources", "S-COI", "S-House", "S-Floor3", "S-Floor10", "S-m", "S-Uncentred", "S-Text"):
            self.assertIn(need, specs)
        self.assertEqual(specs["S-Floor3"]["floor"], 3)
        self.assertEqual(specs["S-Floor10"]["floor"], 10)
        self.assertNotIn("S-P6arm", specs)                       # no arm in the null world
        self.assertNotIn("S-ModelChanged", specs)
        inp, _ = W.make_world(self.units, 134111, arm=True)
        self.assertIn("S-P6arm", SC.sensitivity_specs(inp))      # "without the arm"
        self.assertIn(CFG.LABEL_P6, SC.evaluate(inp, n_perm=100, brief=True, with_hg3b=False)["labels"])

    def test_sensitivity_run_lists_unavailable(self):
        base = SC.evaluate(self.inp, n_perm=100, with_hg3b=False)
        out = SC.run_sensitivities(self.inp, base, n_perm=100)
        self.assertIn("S-LOCO", out)
        self.assertIn("S-TwoModelPC", out)                         # the world carries coded tables
        self.assertIn("S-P6arm", out["_not_available"])           # no arm in this world
        for k in ("S-Sources", "S-Uncentred"):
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
        """HG3's retest is v1.22's retest_leg, which is v0.45's component_leg. v0.45's hb2_retest, called at its gate, equals
        retest_leg at the component-leg seed (450046) on n, rho_pw, the permutation p, the interval and the seed; the statistic does not depend on the seed."""
        units = A.load_brand_domains()
        rng = np.random.default_rng(5)
        keys = [k for k, u in units.items() if u["status"] == "RESOLVED"][:60]
        gA = {k: float(rng.uniform(0, 30)) for k in keys}
        gB = {k: v + float(rng.normal(0, 5)) for k, v in gA.items()}
        SCv45 = S.load_v045()
        r0 = S.hb2_retest(gA, gB, units, 300, 300, gate="PASS")
        r1 = S.retest_leg(gA, gB, units, 450046, 300, 300, ())
        r0 = dict(r0)
        for k in ("n", "rho_pw", "p_perm_one_sided", "ci95", "seed"):
            self.assertEqual(r0[k], r1[k], k)
        self.assertEqual(CFG.SEED_COMPONENT_LEG, 450046)
        r2 = S.retest_leg(gA, gB, units, CFG.SEEDS["HG3"], 300, 0, ())
        self.assertEqual(r2["seed"], CFG.SEEDS["HG3"])
        self.assertAlmostEqual(r1["rho_pw"], r2["rho_pw"], places=12)          # the statistic does not depend on the seed

    def test_comparators_from_coded_tables_equal_v42_brand_table_t4(self):
        """B1: P and C* are computed in the scorer, with v0.42's pi_hat and phi_panel, from the coded tables. On t4 the computed
        pi, phi and partition columns equal v42_brand_table.csv exactly, and P and C* equal v1.13's p_t4 and c_star_t4."""
        import csv
        units = A.load_brand_domains()
        recs = A.read_jsonl(str(Path(V42) / "data/t4_raw.jsonl"))
        ca, cb = S.read_coded(str(Path(V42) / "data/coded"))
        panel = tuple(A.PANELS["N3"])
        ex = SC.excluded_calls(recs, panel)
        self.assertEqual(ex, A.t4_excluded(recs))                                 # S4: the parameterised function equals v1.13's
        cols = SC.pi_phi_columns(ca, cb, units, {"S0": list(panel), "S1": list(panel)}, ex)
        rows = {(r["substrate"], r["brand"]): r for r in csv.DictReader(open(Path(V42) / "v42_brand_table.csv", encoding="utf-8"))}
        n = 0
        for cond in ("S0", "S1"):
            for k, u in units.items():
                r = rows[(A.CODER_SUB[u["substrate"]], u["coder_key"])]
                pi, phi, part = cols[cond][k]
                self.assertEqual(part, r[f"phi_partition_N3_{cond}"], (cond, k))
                for got, cell in ((pi, r[f"pi_N3_{cond}"]), (phi, r[f"phi_N3_{cond}"])):
                    if cell == "":
                        self.assertTrue(got is None or got != got, (cond, k))
                    else:
                        self.assertEqual(float(cell), float(got), (cond, k))
                        n += 1
        self.assertGreater(n, 300)
        bt = A.read_csv(str(Path(V42) / "v42_brand_table.csv"))
        pc = SC.pc_from_coded(ca, cb, units, {"S0": list(panel), "S1": list(panel)}, ex)
        self.assertEqual(pc["phi_max"], {"S0": 9.0, "S1": 9.0})
        for cond in ("S0", "S1"):
            P = A.p_t4(bt, ca, units, cond, panel, ex)
            Cm = A.c_star_t4(bt, cb, units, cond, panel, ex)
            for k in units:
                for a_, b_ in ((P[k], pc["P"][cond][k]), (Cm[k], pc["C"][cond][k])):
                    self.assertEqual(a_ is None, b_ is None, (cond, k))
                    if a_ is not None:
                        self.assertAlmostEqual(a_, b_, places=9)

    @unittest.skipUnless(os.path.exists(str(REPO / T5_TABLE)),
                         "t5 brand table missing")
    def test_comparators_from_coded_tables_equal_t5_brand_table(self):
        import csv
        units = A.load_brand_domains()
        recs = A.read_jsonl(str(Path(V45) / "data/t5_raw.jsonl"))
        ca, cb = S.read_coded(str(Path(V45) / "data/coded"))
        panel = tuple(A.PANELS["N3"])
        ex = SC.excluded_calls(recs, panel)
        cols = SC.pi_phi_columns(ca, cb, units, {"S0": list(panel), "S1": list(panel)}, ex)
        rows = {(r["substrate"], r["brand"]): r
                for r in csv.DictReader(open(REPO / T5_TABLE, encoding="utf-8"))}
        n = 0
        for cond in ("S0", "S1"):
            for k, u in units.items():
                r = rows[(A.CODER_SUB[u["substrate"]], u["coder_key"])]
                pi, phi, part = cols[cond][k]
                self.assertEqual(part, r[f"phi_partition_N3_{cond}"], (cond, k))
                for got, cell in ((pi, r[f"pi_N3_{cond}"]), (phi, r[f"phi_N3_{cond}"])):
                    if cell != "":
                        self.assertEqual(float(cell), float(got), (cond, k))
                        n += 1
        self.assertGreater(n, 300)

    def test_two_model_pc_m3_matches_comparators(self):
        """S-TwoModelPC's own computation with M = 3 (the t4 panel N3) reproduces v1.13's comparators from the raw coded rows
        (the brand table before the 2026-11-25 erratum, which is what v0.42's pi_hat and phi_panel recompute)."""
        units, _ = A.load_brand_domains(), None
        recs = A.read_jsonl(str(Path(V42) / "data/t4_raw.jsonl"))
        ca, cb = S.read_coded(str(Path(V42) / "data/coded"))
        bt = A.read_csv(str(Path(V42) / "v42_brand_table.csv"))
        panel = tuple(A.PANELS["N3"])
        ex = SC.excluded_calls(recs, panel)
        P = {c: A.p_t4(bt, ca, units, c, panel, ex) for c in ("S0", "S1")}
        Cm = {c: A.c_star_t4(bt, cb, units, c, panel, ex) for c in ("S0", "S1")}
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

class TestSlotRule(unittest.TestCase):
    """Section 3.2 / S2: two models in one provider slot."""

    @classmethod
    def setUpClass(cls):
        cls.units, cls.classes = A.load_brand_domains(), A.load_classes()
        cls.keys = sorted(cls.units)
        cls.idx = {k: i for i, k in enumerate(cls.keys)}

    def _wave(self, drop_first_to=None, drop_second_to=None):
        rng = np.random.default_rng(7)
        n = len(self.keys)
        pi, q = np.full(n, 0.3), np.full(n, 0.4)
        recs, coded, _, _, _ = W.gen_records(rng, self.units, self.keys, self.idx, pi, q, (W.FABLE, W.GPT6, W.GPT63), W.ARGON,
                                             {"default": 0.93}, "t6")
        def keep(model, limit):
            if limit is None:
                return recs, coded
            seen, out_r = 0, []
            for r in recs:
                if r["model_requested"] == model and r["condition"] == "S1" and r["phase"] == "B":
                    seen += 1
                    if seen > limit:
                        continue
                out_r.append(r)
            ids = {r["call_id"] for r in out_r}
            return out_r, [c for c in coded if c["call_id"] in ids]
        r1, c1 = keep(W.GPT6, drop_first_to)
        recs, coded = r1, c1
        r2, c2 = keep(W.GPT63, drop_second_to)
        return r2, c2

    def test_one_model_with_81_of_90_is_used(self):
        recs, coded = self._wave(drop_first_to=40)
        w = SC.load_answers(recs, [c for c in coded if c["condition"] == "S1"], self.units, self.classes)
        self.assertIn(W.GPT63, w["kept"])
        self.assertNotIn(W.GPT6, w["kept"])
        self.assertNotIn("openai-slot", w["kept"])
        self.assertEqual(w["slot_rule"]["openai"]["used"], W.GPT63)

    def test_both_complete_pooled_under_the_slot_with_label(self):
        recs, coded = self._wave()
        w = SC.load_answers(recs, [c for c in coded if c["condition"] == "S1"], self.units, self.classes)
        self.assertIn("openai-slot", w["kept"])
        pl = SC.panel_logic([W.FABLE, W.GPT6], {W.FABLE: "anthropic", W.GPT6: "openai"}, w["kept"], w["providers"])
        self.assertIn(CFG.LABEL_MODEL_CHANGED, pl["labels"])

    def test_neither_complete_pooled_under_the_slot(self):
        recs, coded = self._wave(drop_first_to=40, drop_second_to=40)
        w = SC.load_answers(recs, [c for c in coded if c["condition"] == "S1"], self.units, self.classes)
        self.assertEqual(w["slot_rule"]["openai"]["used"], "openai-slot")

    def test_label_added_only_when_a_slot_model_differs(self):
        P5 = {W.FABLE: "anthropic", W.GPT6: "openai"}
        self.assertEqual(SC.panel_logic(list(P5), P5, list(P5), P5)["labels"], [])
        p6 = {W.FABLE: "anthropic", "openai-slot": "openai"}
        self.assertEqual(SC.panel_logic(list(P5), P5, list(p6), p6)["labels"], [CFG.LABEL_MODEL_CHANGED])


class TestSchemaGuard(unittest.TestCase):
    """B1: a missing input, or fewer than 30 G*_cite-rated units with a finite comparator, is a schema failure, not a result."""

    @classmethod
    def setUpClass(cls):
        cls.units = A.load_brand_domains()
        cls.keys = [k for k, u in cls.units.items() if u["status"] == "RESOLVED"]

    def test_guard_counts(self):
        g = {k: 5.0 for k in self.keys[:40]}
        comp = {c: {k: 1.0 for k in self.keys[:40]} for c in ("S0", "S1")}
        got = SC.schema_guard(self.units, g, comp, comp)
        self.assertTrue(all(v == 40 for v in got.values()))
        with self.assertRaises(SC.SchemaFailure):
            SC.schema_guard(self.units, {k: 5.0 for k in self.keys[:29]}, comp, comp)
        thin = {c: {k: (1.0 if i < 29 else None) for i, k in enumerate(self.keys[:40])} for c in ("S0", "S1")}
        with self.assertRaises(SC.SchemaFailure):
            SC.schema_guard(self.units, g, comp, thin)

    def test_draft_column_names_trigger_the_guard(self):
        """A fixture with t6's draft column names (not v0.42's coded-table schema) is a schema failure."""
        draft_b = [{"call": "x", "category": "v0.19", "brand_name": "b", "model_id": "m", "cond": "S1", "run_no": 1, "hit": 1}]
        with self.assertRaises(SC.SchemaFailure):
            SC.check_columns(draft_b, CFG.CODED_B_COLUMNS, "the t6 Phase B coded table")
        with self.assertRaises(SC.SchemaFailure):
            SC.check_columns([], CFG.CODED_A_COLUMNS, "the t6 Phase A coded table")
        good = [{c: 0 for c in CFG.CODED_B_COLUMNS}]
        SC.check_columns(good, CFG.CODED_B_COLUMNS, "x")
        with self.assertRaises(SC.SchemaFailure):
            SC.check_columns([{"call_id": "x"}], CFG.RAW_COLUMNS, "the t6 raw record")

    def test_missing_input_is_a_schema_failure(self):
        with mock.patch.object(SC, "guard_stage1", return_value=("c" * 40, "2027-02-01T00:00:00Z")):
            ns = type("N", (), dict(out=tempfile.gettempdir(), stage0="/nonexistent", stage0_commit="0" * 40, t6_tag="t",
                                    t6_raw="/nonexistent", t6_coded="/nonexistent", cov="/nonexistent"))()
            with self.assertRaises(SC.SchemaFailure):
                SC.run_stage1(ns)


class TestSeparabilityFixtures(unittest.TestCase):
    """S4: hand-built fixtures for the unit floor and the per-category drop."""

    @classmethod
    def setUpClass(cls):
        cls.units = A.load_brand_domains()
        cls.by = {c: [k for k, u in cls.units.items() if u["status"] == "RESOLVED" and k[0] == c] for c in A.SUBSTRATES}

    def _maps(self, sizes):
        rng = np.random.default_rng(3)
        keys = [k for c, n in zip(A.SUBSTRATES, sizes) for k in self.by[c][:n]]
        g = {k: float(rng.uniform(0, 60)) for k in keys}
        p = {k: g[k] + float(rng.normal(0, 15)) for k in keys}
        return g, p, keys

    def test_category_with_four_paired_units_is_dropped(self):
        g, p, keys = self._maps([4, 8, 8, 8, 8])
        r = S.sep_test(g, {'S0': p, 'S1': p}, 134001, 200, 0, True, (), False)
        leg = r["legs"][0]
        self.assertEqual(leg["n"], 32)
        self.assertEqual(list(leg["dropped_substrates"]), [A.SUBSTRATES[0]])

    def test_twenty_nine_units_read_undetermined(self):
        g, p, keys = self._maps([6, 6, 6, 6, 5])
        r = S.sep_test(g, {'S0': p, 'S1': p}, 134001, 200, 0, True, (), False)
        self.assertEqual(r["verdict"], U)
        self.assertTrue(r["legs"][0]["below_n_floor"])

    def test_retest_keeps_a_four_unit_category(self):
        g, p, keys = self._maps([4, 8, 8, 8, 8])
        r = S.retest_leg(g, p, self.units, CFG.SEEDS["HG3"], 200, 0, ())
        self.assertEqual(r["n"], 36)                         # HG3 drops no category: all 36 units enter


class TestDescriptiveOutputs(unittest.TestCase):
    """S3: the call-time interval, the t4 -> t6 retest and the served-ID comparison."""

    @classmethod
    def setUpClass(cls):
        cls.units = A.load_brand_domains()
        cls.inp, _ = W.make_world(cls.units, 134101)

    def test_median_started(self):
        recs = [{"started_utc": f"2026-12-0{d}T00:00:00Z"} for d in (1, 3, 9)]
        self.assertEqual(SC.median_started(recs), "2026-12-03T00:00:00Z")
        recs.append({"started_utc": "2026-12-11T00:00:00Z"})
        self.assertEqual(SC.median_started(recs), "2026-12-06T00:00:00Z")
        self.assertIsNone(SC.median_started([]))

    def test_t4_to_t6_retest_uses_the_reserved_seed(self):
        self.assertEqual(CFG.SEED_RETEST_T4T6, 134006)
        r = SC.descriptive_retest(self.inp["t5"], self.inp["t6"], self.units, CFG.SEED_RETEST_T4T6, 200, 0)
        self.assertEqual(r["seed"], 134006)
        self.assertIn("rho_pw", r)
        self.assertTrue(r["like_for_like_two_model"])
        self.assertEqual(r["labels"], [])
        self.assertEqual(len(r["panel"]["t6"]), 2)
        self.assertIn("like-for-like two-model retest", r["description"])

    def test_retest_is_not_called_like_for_like_when_a_slot_changed(self):
        inp, _ = W.make_world(self.units, 134109, **W.WORLD_PARAMS["openai_slot_replaced"])
        r = SC.descriptive_retest(inp["t5"], inp["t6"], self.units, CFG.SEED_RETEST_T4T6, 200, 0)
        self.assertFalse(r["like_for_like_two_model"])
        self.assertIn("model changed", r["labels"])

    def test_served_id_comparison(self):
        out = SC.served_check({"m1": ["a"], "m2": ["b"]}, {"m1": ["a"], "m2": ["c"], "m3": ["d"]})
        self.assertTrue(out["m1"]["same"])
        self.assertFalse(out["m2"]["same"])
        self.assertFalse(out["m3"]["same"])

    def test_stage0_freezes_t4_and_median_time(self):
        w = self.inp["t5"]
        self.assertIn("median_s1_call_utc", SC.wave_bundle(
            {"kept": w["models"], "providers": w["providers"], "served": {}, "answered": {}, "dropped": [], "cat": [
                {"started_utc": "2026-12-01T00:00:00Z"}]}, {"cite": {}}))


class TestTwoModelPCM2(unittest.TestCase):
    """N15: S-TwoModelPC at M = 2 (phi_max = 12)."""

    def test_m2_phi_max_and_range(self):
        units = A.load_brand_domains()
        inp, _ = W.make_world(units, 134101)
        two = inp["t6"]["two"]
        self.assertEqual(len(two["models"]), 2)
        self.assertEqual(two["phi_max"], 12.0)
        self.assertEqual(two["label"], CFG.LABEL_REDUCED_PANEL)
        vals = [v for c in ("S0", "S1") for v in two["C"][c].values() if v is not None]
        self.assertTrue(vals and all(0.0 <= v <= 100.0 for v in vals))
        self.assertTrue(any(v is not None for v in two["P"]["S1"].values()))


class TestDecisionRecord(unittest.TestCase):
    def test_keys(self):
        doc = json.loads((REPO / CFG.DECISION_FILE).read_text(encoding="utf-8"))
        self.assertIn("redesign_go", doc)
        self.assertIn("lock_go", doc)
        self.assertNotIn("go", doc)
        self.assertIsNone(doc["lock_go"])
        code = "\n".join(p.read_text(encoding="utf-8") for p in HERE.parent.glob("*.py"))
        self.assertNotRegex(code, r"""\[["']go["']\]""")

    BAD_NAMES = (re.compile(r"\bla" r"ne\s+[A-Z]\d+\b"), re.compile(r"\bthe AIAS ru" r"nner\b"),
                 re.compile(r"relayed by the con" r"trol chat"))

    def test_the_scanner_finds_neutral_tokens(self):
        for token in ("la" "ne X12", "the AIAS ru" "nner", "relayed by the con" "trol chat"):
            self.assertTrue(any(b.search(f"text {token} text") for b in self.BAD_NAMES), token)
        for fine in ("a lane of traffic", "a runner", "con" "trol chat"):
            self.assertFalse(any(b.search(fine) for b in self.BAD_NAMES), fine)

    def test_no_internal_process_names_in_deposited_files(self):
        files = list((REPO / CFG.PREREG_DIR).rglob("*")) + list(HERE.parent.rglob("*.py")) + [REPO / CFG.DECISION_FILE]
        for p in files:
            if p.is_file() and p.suffix in (".md", ".py", ".json", ".txt"):
                if p == Path(__file__).resolve():
                    continue
                body = p.read_text(encoding="utf-8")
                for b in self.BAD_NAMES:
                    self.assertIsNone(b.search(body), f"{p.name}: {b.pattern}")


class TestManifestRecords(unittest.TestCase):
    def test_write_mode_needs_vendor_and_model_slot_records(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(len(LM.missing_records(d)), 2)
            (Path(d) / CFG.PREREG_DIR).mkdir(parents=True)
            (Path(d) / CFG.VENDOR_TERMS).write_text("x")
            self.assertEqual([Path(m).name for m in LM.missing_records(d)], [Path(CFG.MODEL_SLOTS).name])
            (Path(d) / CFG.MODEL_SLOTS).write_text("x")
            self.assertEqual(LM.missing_records(d), [])

    def test_header_lists_t4_frozen_inputs(self):
        self.assertTrue(set(CFG.FROZEN_INPUTS_T4) <= set(tuple(CFG.FROZEN_INPUTS) + tuple(CFG.FROZEN_INPUTS_T4)))
        self.assertTrue(CFG.FROZEN_INPUTS_T4)


class TestUnitTable(unittest.TestCase):
    """The per-unit output files (Stage 0 at t5, Stage 1 at t6): 112 rows with G*_cite, c_b, o_b, the rated flag, P and C*."""

    def _check(self, rows, units, rated_expected=None):
        self.assertEqual(len(rows), 112)
        self.assertEqual([r["unit"] for r in rows], [SC.key_str(k) for k in units])
        for r in rows:
            self.assertEqual(r["rated"], int(r["G_star_cite"] is not None))
            if r["G_star_cite"] is not None:
                self.assertGreaterEqual(r["c_b"], CFG.FLOOR_C)
                self.assertIsNotNone(r["o_b"])
                self.assertAlmostEqual(r["G_star_cite"], 100.0 * r["o_b"] / r["c_b"], places=9)
        if rated_expected is not None:
            self.assertEqual(sum(r["rated"] for r in rows), rated_expected)

    def test_world_rows_and_file(self):
        units = A.load_brand_domains()
        inp, _ = W.make_world(units, 134101)
        t6 = inp["t6"]
        rows = SC.unit_rows(units, t6["sets"]["cite"], t6["kept"], t6["P"], t6["C"])
        self.assertEqual(sum(r["P_S1"] is not None for r in rows) > 50, True)
        self._check(rows, units)
        with tempfile.TemporaryDirectory() as d:
            p = SC.write_unit_rows(Path(d) / CFG.STAGE1_UNITS_NAME, rows)
            lines = p.read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[0], ",".join(CFG.UNIT_TABLE_COLUMNS))
        self.assertEqual(len(lines), 113)

    @unittest.skipUnless(V42 and V45, "AIAS_V42_DIR and AIAS_V45_DIR not set")
    def test_rehearsal_data_t4_and_t5(self):
        units, classes = A.load_brand_domains(), A.load_classes()
        for wave, root in (("t5", V45), ("t4", V42)):
            recs = A.read_jsonl(str(Path(root) / f"data/{wave}_raw.jsonl"))
            ca, cb = S.read_coded(str(Path(root) / "data/coded"))
            w, counts, g = SC.t5_values(recs, cb, units, classes)
            panel = tuple(A.PANELS["N3"])
            ex = SC.excluded_calls(recs, panel)
            pc = SC.pc_from_coded(ca, cb, units, {"S0": list(panel), "S1": list(panel)}, ex)
            rows = SC.unit_rows(units, w["sets"]["cite"], w["kept"], pc["P"], pc["C"])
            self._check(rows, units, sum(_f for _f in (SC._f(v) for v in g["cite"].values())))
            self.assertTrue(any(r["P_S0"] is not None and r["Cstar_S1"] is not None for r in rows), wave)

    @unittest.skipUnless(V42 and V45, "AIAS_V42_DIR and AIAS_V45_DIR not set")
    def test_stage0_rehearsal_writes_the_unit_table_first_and_records_its_hash(self):
        import argparse
        order = []
        real_rows, real_json = SC.write_unit_rows, SC.write_json
        def spy_rows(p, rows):
            order.append("table")
            return real_rows(p, rows)
        def spy_json(p, doc):
            order.append("json")
            return real_json(p, doc)
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "s0"
            a = argparse.Namespace(
                t5_raw=str(Path(V45) / "data/t5_raw.jsonl"), t5_coded=str(Path(V45) / "data/coded"),
                t5_coded_sq=str(Path(V45) / "sensitivity/out/coded_t5"), t5_brand_table=str(REPO / T5_TABLE),
                t4_raw=str(Path(V42) / "data/t4_raw.jsonl"), t4_coded=str(Path(V42) / "data/coded"),
                rehearsal=True, late=False, out=str(out), v42=None, v45=None, v112=None)
            with mock.patch.object(SC, "write_unit_rows", spy_rows), mock.patch.object(SC, "write_json", spy_json):
                SC.run_stage0(a)
            self.assertEqual(order, ["table", "json"])
            doc = json.loads((out / CFG.STAGE0_NAME).read_text(encoding="utf-8"))
            self.assertEqual(doc["units_sha256"], SC.sha256_file(out / CFG.STAGE0_UNITS_NAME))
            self.assertIn(doc["units_sha256"], (out / CFG.STAGE0_SHA_NAME).read_text(encoding="utf-8"))

    def test_stage1_writes_the_table_before_the_json_and_records_its_hash(self):
        import inspect
        src = inspect.getsource(SC.run_stage1)
        i_tab, i_hash, i_json = (src.index("write_unit_rows("), src.index('doc["units_sha256"] = sha256_file('),
                                 src.index("write_json(out_dir / CFG.STAGE1_NAME"))
        self.assertLess(i_tab, i_hash)
        self.assertLess(i_hash, i_json)

    def test_committed_rehearsal_json_hash_equals_the_table_hash(self):
        d = REPO / CFG.STAGE0_REHEARSAL_DIR
        doc = json.loads((d / CFG.STAGE0_NAME).read_text(encoding="utf-8"))
        self.assertEqual(doc["units_sha256"], SC.sha256_file(d / CFG.STAGE0_UNITS_NAME))


# ============================================================================ r4: the final check and the four decisions of 2026-12-13
def _throwaway_repo(d, tags):
    """A work repository with one commit and the given tags, pushed to a bare origin beside it; returns (work, `git` function)."""
    d = Path(d)
    run = lambda cwd, *a: subprocess.run(["git", "-C", str(cwd), *a], check=True, capture_output=True)
    run(d, "init", "-q", "--bare", "origin.git")
    run(d, "init", "-q", "work")
    work = d / "work"
    run(work, "config", "user.email", "t@example.org")
    run(work, "config", "user.name", "t")
    (work / "f.txt").write_text("x\n")
    run(work, "add", "-A")
    run(work, "commit", "-q", "-m", "x")
    run(work, "remote", "add", "origin", str(d / "origin.git"))
    for t in tags:
        run(work, "tag", t)
        run(work, "push", "-q", "origin", f"refs/tags/{t}")

    def git(*args, check=False):
        r = subprocess.run(["git", *args], cwd=str(work), capture_output=True)
        return r.stdout if r.returncode == 0 else None
    return work, git


class TestB3ScoredTag(unittest.TestCase):
    """B3: t6's scored TAG is pinned in place of a commit; Stage 1 refuses unless it is on origin."""

    def test_config_pins_a_tag_not_a_commit(self):
        self.assertTrue(hasattr(CFG, "T6_SCORED_TAG"))
        self.assertFalse(hasattr(CFG, "T6_SCORED_COMMIT"))

    def test_refuses_when_the_scored_tag_is_not_on_origin(self):
        with tempfile.TemporaryDirectory() as d:
            work, git = _throwaway_repo(d, ["v0.47-acquisition-locked"])
            with mock.patch.object(S, "git", git), mock.patch.object(CFG, "T6_ACQ_TAG", "v0.47-acquisition-locked"), \
                    mock.patch.object(CFG, "T6_SCORED_TAG", "v0.47-scoring-locked"):
                with self.assertRaisesRegex(SC.Refused, "scored tag"):
                    SC.guard_t6_pins("v0.47-acquisition-locked")

    def test_passes_with_both_tags_on_a_throwaway_origin(self):
        with tempfile.TemporaryDirectory() as d:
            work, git = _throwaway_repo(d, ["v0.47-acquisition-locked", "v0.47-scoring-locked"])
            with mock.patch.object(S, "git", git), mock.patch.object(CFG, "T6_ACQ_TAG", "v0.47-acquisition-locked"), \
                    mock.patch.object(CFG, "T6_SCORED_TAG", "v0.47-scoring-locked"):
                self.assertTrue(SC.guard_t6_pins("v0.47-acquisition-locked"))

    def test_refuses_when_the_acquisition_tag_is_missing_or_unnamed(self):
        with tempfile.TemporaryDirectory() as d:
            work, git = _throwaway_repo(d, ["v0.47-scoring-locked"])
            with mock.patch.object(S, "git", git), mock.patch.object(CFG, "T6_ACQ_TAG", "v0.47-acquisition-locked"), \
                    mock.patch.object(CFG, "T6_SCORED_TAG", "v0.47-scoring-locked"):
                with self.assertRaisesRegex(SC.Refused, "acquisition"):
                    SC.guard_t6_pins("v0.47-acquisition-locked")
                with self.assertRaises(SC.Refused):
                    SC.guard_t6_pins("another-tag")


class TestR2LockReading(unittest.TestCase):
    """R2: the lock reading. The last successful entry of t6's start-of-collection check before t6's first call decides for the tag;
    a failed origin check counts for neither; the anchor must precede the first call."""
    T = CFG.PREREG_TAG
    FIRST = "2027-02-12T06:00:00Z"
    ANCHOR = "2027-02-01T00:00:00Z"

    @staticmethod
    def _e(utc, ok=True, tags=None):
        return {"utc": utc, "origin_check_ok": ok, "tags_found": tags}

    def _read(self, entries, anchor=None):
        return SC.lock_reading({"checks": entries}, self.FIRST, anchor or self.ANCHOR, self.T)

    def test_a_failed_first_entry_followed_by_a_listing_entry_is_in_time(self):
        self.assertEqual(self._read([self._e("2027-02-12T05:00:00+00:00", False, None),
                                     self._e("2027-02-12T05:30:00+00:00", True, [self.T])]), "in time")

    def test_only_failed_entries_leave_the_anchor_to_decide(self):
        self.assertEqual(self._read([self._e("2027-02-12T05:00:00+00:00", False, None)]), "in time")
        self.assertEqual(self._read([]), "in time")
        self.assertEqual(SC.lock_reading(None, self.FIRST, self.ANCHOR, self.T), "in time")

    def test_a_successful_entry_before_the_first_call_without_the_tag_is_a_slip(self):
        self.assertEqual(self._read([self._e("2027-02-12T05:00:00+00:00", True, [])]), "slip")
        self.assertEqual(self._read([self._e("2027-02-12T05:00:00+00:00", True, ["v1.34-prereg-r3"])]), "slip")

    def test_the_last_successful_entry_before_the_first_call_decides(self):
        self.assertEqual(self._read([self._e("2027-02-12T04:00:00+00:00", True, []),
                                     self._e("2027-02-12T05:00:00+00:00", True, [self.T])]), "in time")
        self.assertEqual(self._read([self._e("2027-02-12T04:00:00+00:00", True, [self.T]),
                                     self._e("2027-02-12T05:00:00+00:00", True, [])]), "slip")

    def test_an_entry_written_after_the_first_call_does_not_change_a_slip(self):
        self.assertEqual(self._read([self._e("2027-02-12T05:00:00+00:00", True, []),
                                     self._e("2027-02-12T07:00:00+00:00", True, [self.T])]), "slip")

    def test_an_anchor_written_after_the_first_call_is_a_slip(self):
        listing = [self._e("2027-02-12T05:00:00+00:00", True, [self.T])]
        self.assertEqual(self._read(listing, anchor="2027-02-12T06:30:00Z"), "slip")
        self.assertEqual(self._read(listing, anchor="2027-02-12T06:00:00Z"), "slip")
        self.assertEqual(SC.lock_reading({"checks": listing}, self.FIRST, None, self.T), "slip")

    def _repo_with_commits(self, d):
        work, git = _throwaway_repo(d, ["v0.47-acquisition-locked"])
        return work

    def test_a_check_missing_at_both_tags_refuses_and_names_the_file(self):
        with tempfile.TemporaryDirectory() as d:
            work = self._repo_with_commits(d)
            run = lambda *a: subprocess.run(["git", "-C", str(work), *a], check=True, capture_output=True)
            run("tag", "v0.47-scoring-locked")
            with mock.patch.object(CFG, "T6_ACQ_TAG", "v0.47-acquisition-locked"), mock.patch.object(CFG, "T6_SCORED_TAG", "v0.47-scoring-locked"), \
                    mock.patch.object(CFG, "T6_START_CHECK_PATH", "osf/v47/data/start_check.json"):
                with self.assertRaisesRegex(SC.Refused, "osf/v47/data/start_check.json"):
                    SC.read_start_check_at_tags(work)

    def test_the_check_is_read_at_the_scored_tag_when_it_is_not_at_the_acquisition_tag(self):
        with tempfile.TemporaryDirectory() as d:
            work = self._repo_with_commits(d)
            run = lambda *a: subprocess.run(["git", "-C", str(work), *a], check=True, capture_output=True)
            rel = "osf/v47/data/start_check.json"
            (work / rel).parent.mkdir(parents=True, exist_ok=True)
            (work / rel).write_text(json.dumps({"checks": [self._e("2027-02-12T05:00:00+00:00", True, [self.T])]}))
            run("add", "-A")
            run("commit", "-q", "-m", "check")
            run("tag", "v0.47-scoring-locked")
            with mock.patch.object(CFG, "T6_ACQ_TAG", "v0.47-acquisition-locked"), mock.patch.object(CFG, "T6_SCORED_TAG", "v0.47-scoring-locked"), \
                    mock.patch.object(CFG, "T6_START_CHECK_PATH", rel):
                doc, ref = SC.read_start_check_at_tags(work)
            self.assertEqual(ref, "v0.47-scoring-locked")
            self.assertEqual(self._read(doc["checks"]), "in time")
            run("tag", "-f", "v0.47-acquisition-locked")                  # now the check is also at the acquisition tag
            with mock.patch.object(CFG, "T6_ACQ_TAG", "v0.47-acquisition-locked"), mock.patch.object(CFG, "T6_SCORED_TAG", "v0.47-scoring-locked"), \
                    mock.patch.object(CFG, "T6_START_CHECK_PATH", rel):
                self.assertEqual(SC.read_start_check_at_tags(work)[1], "v0.47-acquisition-locked")

    def test_stage1_reads_the_lock_before_the_stage_0_time(self):
        import inspect
        src = inspect.getsource(SC.run_stage1)
        self.assertLess(src.index("lock_reading("), src.index("check_stage0_time("))
        self.assertLess(src.index("first_call = first_call_of("), src.index("lock_reading("))


class TestB4S0Comparators(unittest.TestCase):
    """B4: t6's block 4x arms (search-off, category questions only) never enter the S0 comparators P and C*."""

    @classmethod
    def setUpClass(cls):
        cls.units, cls.classes = A.load_brand_domains(), A.load_classes()
        cls.keys = sorted(cls.units)
        cls.idx = {k: i for i, k in enumerate(cls.keys)}
        rng = np.random.default_rng(11)
        n = len(cls.keys)
        comp = {"sd": np.full(n, 0.6), "rec": np.full(n, 0.8)}
        cls.recs, cls.coded_b, _, _, cls.coded_a = W.gen_records(rng, cls.units, cls.keys, cls.idx, np.full(n, 0.3), np.full(n, 0.4),
                                                               (W.FABLE, W.GPT6), W.CARBON, {"default": 0.93}, "t6", None, None, comp)

    def _extra(self):
        """Block 4x: two more models asked the category questions without search: Phase B, S0, no Phase A record."""
        recs, coded = [], []
        for model in (W.GPT63, "claude-opus-5-5"):
            for r in self.recs:
                if r["model_requested"] == W.FABLE and r["phase"] == "B" and r["condition"] == "S0":
                    recs.append(dict(r, call_id=r["call_id"].replace(W.FABLE, model), model_requested=model, served_model=model,
                                     provider="openai" if model == W.GPT63 else "anthropic"))
            ids = {r["call_id"] for r in self.recs if r["model_requested"] == W.FABLE and r["phase"] == "B" and r["condition"] == "S0"}
            coded += [dict(c, call_id=c["call_id"].replace(W.FABLE, model), model=model) for c in self.coded_b if c["call_id"] in ids]
        return recs, coded

    def test_s0_models_are_the_series_slots_only(self):
        extra, _ = self._extra()
        cm = SC.t6_comparator_models(self.recs + extra)
        self.assertEqual(cm["S0"], sorted([W.FABLE, W.GPT6, W.CARBON]))
        self.assertEqual(cm["S1"], sorted([W.FABLE, W.GPT6]))
        self.assertNotIn(W.GPT63, cm["S0"])
        self.assertNotIn("claude-opus-5-5", cm["S0"])

    def test_p_and_cstar_are_unchanged_by_the_extra_arms(self):
        extra, ecoded = self._extra()
        base = SC._t6_from(self.recs, self.coded_a, self.coded_b, self.units, self.classes)
        more = SC._t6_from(self.recs + extra, self.coded_a, self.coded_b + ecoded, self.units, self.classes)
        self.assertEqual(base["P"], more["P"])
        self.assertEqual(base["C"], more["C"])
        self.assertEqual(more["comparator_models"]["S0"], sorted([W.FABLE, W.GPT6, W.CARBON]))


class TestDecision1CallList(unittest.TestCase):
    """Decision 1: the P6 arm's call list holds the calls left unsent by the projection pause, the budget stops, a guard stop of one
    model and the close of the window, and none that t6 sent."""
    import p6_arm_v1_34 as P6

    def _design(self):
        out = []
        for model, prov in (("claude-fable-5-2", "anthropic"), ("gpt-6-astra", "openai"), ("gemini-4-carbon", "google")):
            for block in (5, 6, 7):
                for q in range(2):
                    out.append({"call_id": f"{model}|{block}|{q}", "model": model, "provider": prov, "block": block})
        return out

    def test_projection_pause_after_block_5(self):
        d = self._design()
        sent = {c["call_id"] for c in d if c["block"] == 5}
        got = self.P6.unsent_calls(d, sent, {"projection_pause_after_block": 5})
        self.assertEqual({c["block"] for c in got}, {6, 7})
        self.assertEqual({c["provider"] for c in got}, {"anthropic", "openai"})          # never a Google call
        self.assertTrue(all(c["reason"] == "a" for c in got))
        self.assertEqual(len(got), 2 * 2 * 2)

    def test_guard_stopped_model_and_unsent_at_window_close_are_included(self):
        d = self._design()
        sent = {c["call_id"] for c in d if not (c["model"] == "gpt-6-astra" and c["block"] >= 6)
                and not (c["model"] == "claude-fable-5-2" and c["block"] == 7)}
        ev = {"model_guard_stops": ["gpt-6-astra"], "window_closed": True}
        got = self.P6.unsent_calls(d, sent, ev)
        by = {(c["model"], c["block"]): c["reason"] for c in got}
        self.assertEqual(by[("gpt-6-astra", 6)], "d")
        self.assertEqual(by[("gpt-6-astra", 7)], "d")
        self.assertEqual(by[("claude-fable-5-2", 7)], "e")
        self.assertTrue(all(c["stop_model_on_trip"] for c in got))
        self.assertEqual(len(got), 6)

    def test_sent_calls_are_never_sent_again(self):
        d = self._design()
        sent = {c["call_id"] for c in d}                        # t6 sent every call (answered or not)
        self.assertEqual(self.P6.unsent_calls(d, sent, {"window_closed": True, "stop_100": True, "projection_pause_after_block": 5}), [])

    def test_budget_reasons_b_and_c_and_no_reason(self):
        d = self._design()
        self.assertTrue(all(c["reason"] == "b" for c in self.P6.unsent_calls(d, set(), {"pause_80_in_place": True})))
        self.assertTrue(all(c["reason"] == "c" for c in self.P6.unsent_calls(d, set(), {"stop_100": True})))
        self.assertEqual(self.P6.unsent_calls(d, set(), {}), [])                     # no event: not the arm's calls


class TestDecision2Approval(unittest.TestCase):
    """Decision 2: the arm's $80 approval is recorded in advance (as t6's P4); its $100 stop stays."""
    import p6_arm_v1_34 as P6

    def test_record_written_once_before_the_first_call(self):
        with tempfile.TemporaryDirectory() as d:
            ap, raw = Path(d) / "approval.json", Path(d) / "raw.jsonl"
            rec = self.P6.record_approval(ap, raw, now="2027-02-16T00:00:00Z")
            self.assertEqual((rec["approved_line_usd"], rec["hard_stop_usd"]), (80.0, 100.0))
            self.assertEqual(json.loads(ap.read_text())["recorded_utc"], "2027-02-16T00:00:00Z")
            with self.assertRaises(SystemExit):
                self.P6.record_approval(ap, raw)                    # already recorded
        with tempfile.TemporaryDirectory() as d:
            ap, raw = Path(d) / "approval.json", Path(d) / "raw.jsonl"
            raw.write_text('{"call_id": "x"}\n')
            with self.assertRaises(SystemExit):
                self.P6.record_approval(ap, raw)                    # a call was already sent

    def test_budget_action(self):
        self.assertEqual(self.P6.budget_action(79.99, False), "go")
        self.assertEqual(self.P6.budget_action(80.01, False), "pause")
        self.assertEqual(self.P6.budget_action(80.01, True), "go")              # approved in advance: runs 2 and 3 at high are not cut
        self.assertEqual(self.P6.budget_action(100.0, True), "stop")           # the $100 stop stays
        self.assertEqual(self.P6.budget_action(100.0, False), "stop")


class TestDecision3GstarRetest(unittest.TestCase):
    """Decision 3: the like-for-like two-model retest of G* (t4 to t6) on `sources`, seed 134007, descriptive."""

    @classmethod
    def setUpClass(cls):
        cls.units = A.load_brand_domains()
        cls.inp, _ = W.make_world(cls.units, 134101)

    def test_seed_is_the_reserved_134007(self):
        self.assertEqual(CFG.SEED_RETEST_GSTAR_T4T6, 134007)
        self.assertNotIn(134007, CFG.SEEDS.values())
        self.assertNotEqual(CFG.SEED_RETEST_GSTAR_T4T6, CFG.SEED_RETEST_T4T6)

    def test_output_is_like_for_like_on_sources_with_no_verdict_use(self):
        r = SC.descriptive_retest(self.inp["t5"], self.inp["t6"], self.units, CFG.SEED_RETEST_GSTAR_T4T6, 200, 0, field="src")
        self.assertEqual(r["seed"], 134007)
        self.assertIn("rho_pw", r)
        self.assertTrue(r["like_for_like_two_model"])
        self.assertIn("retrieved sources", r["field"])
        self.assertEqual(len(r["panel"]["t6"]), 2)
        cite = SC.descriptive_retest(self.inp["t5"], self.inp["t6"], self.units, CFG.SEED_RETEST_T4T6, 200, 0)
        self.assertIn("citations", cite["field"])
        self.assertNotEqual(r["rho_pw"], cite["rho_pw"])               # the quantity differs from the G*_cite retest

    def test_reads_sources_counts_not_cited_counts(self):
        t5 = dict(self.inp["t5"])
        t5["counts"] = {"cite": t5["counts"]["cite"]}                   # a frozen wave without the sources counts
        r = SC.descriptive_retest(t5, self.inp["t6"], self.units, 134007, 100, 0, field="src")
        self.assertEqual(r["verdict"], U)
        self.assertIn("retrieved sources", r["reason"])

    def test_stage0_wave_bundle_freezes_sources_counts(self):
        w = {"kept": ["m"], "providers": {"m": "anthropic"}, "served": {}, "answered": {}, "dropped": [], "cat": []}
        b = SC.wave_bundle(w, {"cite": {}, "src": {}, "text": {}})
        self.assertEqual(sorted(b["counts"]), ["cite", "src"])
        self.assertEqual(sorted(SC.wave_bundle(w, {"cite": {}})["counts"]), ["cite"])

    def test_the_retest_is_in_stage1_and_not_in_the_gate(self):
        import inspect
        src = inspect.getsource(SC.run_stage1)
        self.assertIn("retest_t4_t6_gstar_descriptive", src)
        self.assertIn("CFG.SEED_RETEST_GSTAR_T4T6", src)
        self.assertNotIn("SEED_RETEST_GSTAR_T4T6", inspect.getsource(SC.evaluate))


class TestS4Undetermined(unittest.TestCase):
    """S4: the UNDETERMINED record of section 10 (a refusal or a lock slip), written once, with no table."""

    def _ns(self, d, reason):
        return type("N", (), {"out": d, "undetermined": reason})()

    def test_refused_needs_a_logged_refusal_and_writes_once(self):
        with tempfile.TemporaryDirectory() as d:
            log = Path(d) / "log.txt"
            with self.assertRaises(SC.Refused):
                SC.run_undetermined(self._ns(d, "refused"), log_path=log)
            SC.log_refusal("REFUSED: example", path=log)
            out = SC.run_undetermined(self._ns(d, "refused"), log_path=log)
            doc = json.loads(Path(out).read_text(encoding="utf-8"))
            self.assertEqual((doc["GR"], doc["status"]), (U, "REFUSED"))
            self.assertEqual(doc["prereg_tag"], CFG.PREREG_TAG)
            self.assertIn("score_v1_34_sha256", doc)
            self.assertNotIn("units_sha256", doc)
            self.assertEqual(doc["consequence"], SC.consequence(U))
            with self.assertRaises(SC.Refused):
                SC.run_undetermined(self._ns(d, "refused"), log_path=log)

    def test_lock_slip_needs_a_slipped_lock_reading(self):
        first, anchor = "2027-02-12T06:00:00Z", "2027-02-01T00:00:00Z"
        ent = lambda tags: {"checks": [{"utc": "2027-02-12T05:00:00+00:00", "origin_check_ok": True, "tags_found": tags}]}
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(SC.Refused):
                SC.run_undetermined(self._ns(d, "lock-slip"), start_check=ent([CFG.PREREG_TAG]), first_call=first, anchor_utc=anchor)
            with self.assertRaises(SC.Refused):                      # no --t6-raw and no first call given
                SC.run_undetermined(self._ns(d, "lock-slip"), start_check=ent([]))
            out = SC.run_undetermined(self._ns(d, "lock-slip"), start_check=ent([]), first_call=first, anchor_utc=anchor)
            self.assertEqual(json.loads(Path(out).read_text(encoding="utf-8"))["status"], "LOCK SLIP")
        with tempfile.TemporaryDirectory() as d:                      # a late anchor is a slip although the check lists the tag
            out = SC.run_undetermined(self._ns(d, "lock-slip"), start_check=ent([CFG.PREREG_TAG]), first_call=first,
                                      anchor_utc="2027-02-12T07:00:00Z")
            self.assertEqual(json.loads(Path(out).read_text(encoding="utf-8"))["status"], "LOCK SLIP")


class TestS6PartialRuns(unittest.TestCase):
    """S6: when the P6 arm stops inside a run, the run is not whole and HG3b reads only the whole runs."""

    def test_whole_runs(self):
        recs = []
        for run, n in ((1, 30), (2, 30), (3, 25)):
            for m in ("claude-fable-5-2", "gpt-6-astra"):
                for i in range(n):
                    recs.append({"call_id": f"{m}|{run}|{i}", "model_requested": m, "provider": "openai" if "gpt" in m else "anthropic",
                                 "condition": "S1", "phase": "B", "run": run, "status": "ok", "text": "x", "served_model": m})
        self.assertEqual(SC.whole_runs(recs, ["claude-fable-5-2", "gpt-6-astra"]), (1, 2))
        self.assertEqual(SC.whole_runs(recs, ["claude-fable-5-2"]), (1, 2))

    def test_hg3b_reads_only_whole_runs_when_the_arm_ran(self):
        units = A.load_brand_domains()
        inp, _ = W.make_world(units, 134111, **W.WORLD_PARAMS["p6_arm"])
        self.assertTrue(inp["t6"]["arm_used"])
        self.assertEqual(inp["t6"]["whole_runs"], (1, 2, 3))
        full = SC.evaluate(inp, n_perm=50, brief=False, with_hg3=False, with_hg4=False)["HG3b"]
        self.assertGreaterEqual(full["n_qualifying_pairs"], 0)
        cut = dict(inp, t6=dict(inp["t6"], whole_runs=(1, 2)))
        part = SC.evaluate(cut, n_perm=50, brief=False, with_hg3=False, with_hg4=False)["HG3b"]
        self.assertLessEqual(part["n_qualifying_pairs"], 1)
        self.assertEqual([p["pair"] for p in part["pairs"] if p["qualifies"]] in ([], [[1, 2]]), True)
        one = dict(inp, t6=dict(inp["t6"], whole_runs=(1,)))
        self.assertEqual(SC.evaluate(one, n_perm=50, brief=False, with_hg3=False, with_hg4=False)["HG3b"]["verdict"], U)


class TestS7ArmProvenance(unittest.TestCase):
    """S7 and S11: files are compared with git objects at a named repository path; the arm's files with the arm's own tag."""

    def test_named_path_compare_in_a_throwaway_repository(self):
        with tempfile.TemporaryDirectory() as d:
            repo = Path(d) / "r"
            repo.mkdir()
            run = lambda *a: subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True)
            run("init", "-q")
            run("config", "user.email", "t@example.org")
            run("config", "user.name", "t")
            (repo / "osf").mkdir()
            (repo / "osf" / "t6_raw.jsonl").write_text('{"a": 1}\n')
            run("add", "-A")
            run("commit", "-q", "-m", "x")
            run("tag", "v0.47-acquisition-locked")
            outside = Path(d) / "copy.jsonl"                            # a file that is NOT inside the repository
            outside.write_text('{"a": 1}\n')
            self.assertEqual(SC.check_named_files_at_ref([(outside, "osf/t6_raw.jsonl")], "v0.47-acquisition-locked", repo), 1)
            outside.write_text('{"a": 2}\n')
            with self.assertRaises(SC.Refused):
                SC.check_named_files_at_ref([(outside, "osf/t6_raw.jsonl")], "v0.47-acquisition-locked", repo)
            with self.assertRaises(SC.Refused):
                SC.check_named_files_at_ref([(outside, "osf/missing.jsonl")], "v0.47-acquisition-locked", repo)

    def test_stage1_refuses_an_arm_whose_tag_is_not_on_origin(self):
        with tempfile.TemporaryDirectory() as d:
            raw, coded, arm_raw, arm_coded = (Path(d) / n for n in ("raw.jsonl", "coded", "arm.jsonl", "armcoded"))
            for f in (raw, arm_raw):
                f.write_text("{}\n")
            for g in (coded, arm_coded):
                g.mkdir()
            (Path(d) / "cov.csv").write_text("x")
            (Path(d) / "s0.json").write_text("{}")
            ns = type("N", (), dict(out=str(Path(d) / "out"), stage0=str(Path(d) / "s0.json"), stage0_commit="0" * 40, t6_tag="t",
                                    t6_raw=str(raw), t6_coded=str(coded), cov=str(Path(d) / "cov.csv"), p6_arm_raw=str(arm_raw),
                                    p6_arm_coded=str(arm_coded), t6_coded_sq=None))()
            with mock.patch.object(SC, "guard_stage1", return_value=("c" * 40, "2027-02-01T00:00:00Z")), \
                    mock.patch.object(SC, "check_named_files_at_ref", return_value=1), \
                    mock.patch.object(S, "tag_commit_on_origin", return_value=None):
                with self.assertRaisesRegex(SC.Refused, "arm's tag"):
                    SC.run_stage1(ns)


class TestR1ArmTwoTags(unittest.TestCase):
    """R1: the arm's raw file is read at its acquisition tag, its coded tables at its coding tag, committed later."""

    def _arm_repo(self, d, coding_tag=True):
        work, git = _throwaway_repo(d, [])
        run = lambda *a: subprocess.run(["git", "-C", str(work), *a], check=True, capture_output=True)
        raw_rel, coded_rel = CFG.P6_ARM_RAW_PATH, f"{CFG.P6_ARM_CODED_DIR}/arm_a.csv"
        (work / raw_rel).parent.mkdir(parents=True, exist_ok=True)
        (work / raw_rel).write_text('{"a": 1}\n')
        run("add", "-A")
        run("commit", "-q", "-m", "raw")
        run("tag", CFG.P6_ARM_TAG)
        run("push", "-q", "origin", f"refs/tags/{CFG.P6_ARM_TAG}")
        (work / coded_rel).parent.mkdir(parents=True, exist_ok=True)
        (work / coded_rel).write_text("call_id,x\n1,2\n")             # coded after the raw file was tagged
        run("add", "-A")
        run("commit", "-q", "-m", "coded")
        if coding_tag:
            run("tag", CFG.P6_ARM_CODED_TAG)
            run("push", "-q", "origin", f"refs/tags/{CFG.P6_ARM_CODED_TAG}")
        raw, coded = Path(d) / "arm_raw.jsonl", Path(d) / "arm_coded"
        coded.mkdir()
        raw.write_text('{"a": 1}\n')
        (coded / "arm_a.csv").write_text("call_id,x\n1,2\n")
        return work, git, raw, coded

    def test_the_two_tags_are_distinct_and_outside_the_prereg_pattern(self):
        self.assertNotEqual(CFG.P6_ARM_TAG, CFG.P6_ARM_CODED_TAG)
        for tag in (CFG.P6_ARM_TAG, CFG.P6_ARM_CODED_TAG):
            self.assertFalse(re.match(r"v1\.34-prereg-r", tag))

    def test_raw_at_the_first_tag_and_coded_tables_at_the_second_pass(self):
        with tempfile.TemporaryDirectory() as d:
            work, git, raw, coded = self._arm_repo(d)
            with mock.patch.object(S, "git", git):
                SC.check_p6_arm(raw, coded, work)

    def test_a_missing_coding_tag_refuses(self):
        with tempfile.TemporaryDirectory() as d:
            work, git, raw, coded = self._arm_repo(d, coding_tag=False)
            with mock.patch.object(S, "git", git):
                with self.assertRaisesRegex(SC.Refused, "coding-locked"):
                    SC.check_p6_arm(raw, coded, work)

    def test_comparing_the_coded_tables_at_the_first_tag_refuses(self):
        with tempfile.TemporaryDirectory() as d:
            work, git, raw, coded = self._arm_repo(d)
            with mock.patch.object(S, "git", git), mock.patch.object(CFG, "P6_ARM_CODED_TAG", CFG.P6_ARM_TAG):
                with self.assertRaisesRegex(SC.Refused, "is not the object"):
                    SC.check_p6_arm(raw, coded, work)

    def test_an_edited_coded_table_refuses(self):
        with tempfile.TemporaryDirectory() as d:
            work, git, raw, coded = self._arm_repo(d)
            (coded / "arm_a.csv").write_text("call_id,x\n1,3\n")
            with mock.patch.object(S, "git", git):
                with self.assertRaisesRegex(SC.Refused, "is not the object"):
                    SC.check_p6_arm(raw, coded, work)

    def test_only_one_of_the_two_arm_arguments_refuses_cleanly(self):
        with self.assertRaises(SC.SchemaFailure):
            SC.check_p6_arm("x.jsonl", None)
        with self.assertRaises(SC.SchemaFailure):
            SC.check_p6_arm(None, "dir")
        with tempfile.TemporaryDirectory() as d:
            raw, coded = Path(d) / "raw.jsonl", Path(d) / "coded"
            raw.write_text("{}\n")
            coded.mkdir()
            (Path(d) / "cov.csv").write_text("x")
            (Path(d) / "s0.json").write_text("{}")
            for arm_raw, arm_coded in ((str(raw), None), (None, str(coded))):
                ns = type("N", (), dict(out=str(Path(d) / "out"), stage0=str(Path(d) / "s0.json"), stage0_commit="0" * 40, t6_tag="t",
                                        t6_raw=str(raw), t6_coded=str(coded), cov=str(Path(d) / "cov.csv"), p6_arm_raw=arm_raw,
                                        p6_arm_coded=arm_coded, t6_coded_sq=None))()
                with mock.patch.object(SC, "guard_stage1", return_value=("c" * 40, "2027-02-01T00:00:00Z")), \
                        mock.patch.object(SC, "check_named_files_at_ref", return_value=1):
                    with self.assertRaises(SC.SchemaFailure):
                        SC.run_stage1(ns)


class TestLockDayAndFrozenInputs(unittest.TestCase):
    """N8 and decision 4: the writer checks that the tag, the header and t6's pins agree; t6's locked text joins the frozen inputs."""

    def _cfg(self, **kw):
        return type("C", (), dict({"PREREG_TAG": "v1.34-prereg-r4", "T6_ACQ_TAG": "a", "T6_SCORED_TAG": "b", "T6_LOCK_TAG": "c"}, **kw))()

    def test_agreement_of_tag_header_and_pins(self):
        locked = "# T\n\n**r4.**\nLocked.\n"
        self.assertEqual(LM.lock_day_problems(locked, "v1.34-prereg-r4", self._cfg()), [])
        self.assertTrue(LM.lock_day_problems(locked, "v1.34-prereg-r5", self._cfg()))             # header names r4, tag names r5
        self.assertTrue(LM.lock_day_problems("# T\n\n**r4 DRAFT.**\nNot locked.\n", "v1.34-prereg-r4", self._cfg()))
        self.assertTrue(LM.lock_day_problems(locked, "v1.34-prereg-rN", self._cfg()))
        late = "# T\n\n**r4.**\nLocked.\n\n" + "x\n" * 2000 + "| Status | r4 DRAFT. Not locked (s14) |\n"       # the old window of 3,000 characters missed this
        self.assertTrue(LM.lock_day_problems(late, "v1.34-prereg-r4", self._cfg()))
        self.assertTrue(LM.lock_day_problems(locked + "1. This file, with the DRAFT header changed.\n", "v1.34-prereg-r4", self._cfg()))
        status = "# T\n\n**r4.**\nLocked.\n\n## §1\n| Status | r4 DRAFT. Not locked (s14) |\n"
        self.assertEqual([p.split(" does not")[0] for p in LM.lock_day_problems(status, "v1.34-prereg-r4", self._cfg())], ["the Status row of §1.1"])
        item1 = locked + "\n## §14\n1. This file at its final revision, with the DRAFT header changed.\n"
        self.assertEqual([p.split(" does not")[0] for p in LM.lock_day_problems(item1, "v1.34-prereg-r4", self._cfg())], ["section 14 item 1"])
        both = "# T\n\n**r4 DRAFT.**\nNot locked.\n\n## §1\n| Status | r4 DRAFT. Not locked (s14) |\n"
        self.assertEqual([p.split(" does not")[0] for p in LM.lock_day_problems(both, "v1.34-prereg-r4", self._cfg())], ["the header", "the Status row of §1.1"])
        self.assertEqual(LM.lock_day_problems(locked + "\n## §20 Change log\n- r0 old path ..._DRAFT_r0.md\n", "v1.34-prereg-r4", self._cfg()), [])
        self.assertTrue(LM.lock_day_problems(locked, "v1.34-prereg-r4", self._cfg(T6_SCORED_TAG=None)))
        self.assertTrue(LM.lock_day_problems(locked, "v1.34-prereg-r4", self._cfg(T6_LOCK_TAG=None)))

    def test_t6_locked_text_is_a_frozen_input_once_pinned(self):
        base = CFG.frozen_inputs_all()
        self.assertEqual(len(base), len(CFG.FROZEN_INPUTS) + len(CFG.FROZEN_INPUTS_T4))
        with mock.patch.object(CFG, "T6_LOCK_TAG", "v0.47-prereg-r6"):
            more = CFG.frozen_inputs_all()
        self.assertEqual(len(more), len(base) + 1)
        self.assertEqual(more[-1], ("v0.47-prereg-r6", CFG.T6_PREREG_PATH))


if __name__ == "__main__":
    unittest.main()
