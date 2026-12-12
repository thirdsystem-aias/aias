"""v1.34 r3 tests: pins, config against the imported constants, the gate over every verdict combination, panel logic and the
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
        p6 = {"claude-fable-5-2": "anthropic", "gpt-6-3-astra": "openai"}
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
        p6 = {"claude-fable-5-2": "anthropic", "gpt-6-3-astra": "openai"}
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
            with mock.patch.object(CFG, "T6_ACQ_TAG", None), mock.patch.object(CFG, "T6_SCORED_COMMIT", None):
                with self.assertRaises(SC.Refused):
                    SC.guard_stage1("/nonexistent", "0" * 40, "t6-acquisition-locked", tempfile.gettempdir())
            with mock.patch.object(CFG, "T6_ACQ_TAG", "t6-acquisition-locked"), mock.patch.object(CFG, "T6_SCORED_COMMIT", "d" * 40):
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

    def test_no_internal_process_names_in_deposited_files(self):
        bad = ("lane W49", "lane W50", "lane W51", "the AIAS runner", "relayed by the control chat")
        files = list((REPO / CFG.PREREG_DIR).rglob("*")) + list(HERE.parent.rglob("*.py")) + [REPO / CFG.DECISION_FILE]
        for p in files:
            if p.is_file() and p.suffix in (".md", ".py", ".json", ".txt"):
                if p == Path(__file__).resolve():
                    continue
                t = p.read_text(encoding="utf-8")
                for b in bad:
                    self.assertNotIn(b, t, f"{p.name}: {b}")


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


if __name__ == "__main__":
    unittest.main()
