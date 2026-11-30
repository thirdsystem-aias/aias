#!/usr/bin/env python3
"""
test_fill_paper_v0_45.py -- the t5 paper fill and brief text on SYNTHETIC verdicts (no model call, no real data).

Needs one synthetic scored case (rehearsal/scripts/rehearse_t5.py A DIR): set T5_CASE_DIR=DIR (default
~/aias/_worktrees/_runner_tmp/t5r/caseA). Mutates its verdicts to reach every alternative of every template switch.

  PYTHONDONTWRITEBYTECODE=1 python3 papers/v0_45/tests/test_fill_paper_v0_45.py
"""
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[2] / "reports"))
os.environ.setdefault("AIAS_ROOT", str(HERE.parents[2]))
import fill_paper_v0_45 as F  # noqa: E402
import brief_v0_45_content as BC  # noqa: E402
import build_brief_v0_45 as BB  # noqa: E402
sys.path.insert(0, str(HERE.parents[2] / "rehearsal/scripts"))
import wire_site_t5 as WS  # noqa: E402

CASE = Path(os.environ.get("T5_CASE_DIR", Path.home() / "aias/_worktrees/_runner_tmp/t5r/caseA"))
FACTS = {"MONTH": "December 2026", "DEPOSIT": "ec6wh/v45", "G2": "G2 sentence.", "DEVIATIONS": []}


def base():
    return {"v": json.loads((CASE / "_score/v45_verdicts.json").read_text()),
            "sq": json.loads((CASE / "sq/comparison_SQ.json").read_text()),
            "flips": json.loads((CASE / "sq/flips_t5_SQ.json").read_text()),
            "j1": json.loads((CASE / "extras/SYNTHETIC_j1.json").read_text())}


def run(srcs, synthetic=True, facts=None, budget_state=None):
    vals, cases, flags, prov = F.compute(srcs, facts or FACTS, synthetic, "/tmp/figs", "SYNTHETIC", budget_state)
    return F.render(F.TEMPLATE.read_text(encoding="utf-8"), vals, cases, flags), cases, prov


def variant(pres=None, drift=None, phi=None, search=None, sq_diff=False, drop_model=None, ranking=None):
    s = base()
    H = s["v"]["verdicts"]
    if pres:
        H["H_Stab_Presence"]["verdict"] = pres
        if pres == "UNDETERMINED":
            H["H_Stab_Presence"]["reason"] = "fewer than 2 N3 models retained at both waves (section 5.4)"
    if drift:
        if drift.startswith("UNDETERMINED"):
            H["H_Stab_Drift"]["verdict"] = "UNDETERMINED"
            if drift == "UNDETERMINED_PANEL":
                H["H_Stab_Drift"]["reason"] = "fewer than 2 N3 models retained at both waves"
            elif drift == "UNDETERMINED_PAIR":
                H["H_Stab_Drift"]["reason"] = "gpt-6-astra: a run pair has no computable rho_pw"
            else:
                H["H_Stab_Drift"]["within"] = 0.25
        elif drift.startswith("PARTIAL"):
            H["H_Stab_Drift"]["verdict"] = "PARTIAL"
            H["H_Stab_Drift"]["p_exact"] = 0.01 if drift == "PARTIAL_MOVED" else 0.30
            H["H_Stab_Drift"]["SR"] = 0.85
        else:
            H["H_Stab_Drift"]["verdict"] = drift
    if phi:
        if phi.startswith("UNDETERMINED"):
            H["H_Stab_Consistency"]["verdict"] = "UNDETERMINED"
            if phi == "UNDETERMINED_PANEL":
                H["H_Stab_Consistency"]["reason"] = "phi needs all three N3 models at both waves (section 5.4)"
            else:
                H["H_Stab_Consistency"]["n"] = 30
        else:
            H["H_Stab_Consistency"]["verdict"] = phi
    if search:
        H["H_Stab_Search_Presence"]["verdict"] = search
        if search == "UNDETERMINED":
            H["H_Stab_Search_Presence"]["reason"] = "fewer than 2"
    if sq_diff:
        s["sq"]["all_verdicts_same"] = False
        s["sq"]["tests"][0]["same_verdict"] = False
        s["sq"]["tests"][0]["SQ"]["verdict"] = "PARTIAL"
    if drop_model:
        H["H_Stab_Presence"]["panel"] = "reduced panel"
        H["H_Stab_Presence"]["models"] = [m for m in F.MODELS if m != drop_model]
        del H["H_Stab_Presence"]["per_model"][drop_model]
        s["v"]["models_excluded"]["t5"] = [f"{drop_model}|S0", f"{drop_model}|S1"]
    if ranking:
        s["v"]["parts"]["Ranking"] = ranking
    return s


class TestFill(unittest.TestCase):
    def test_every_switch_alternative_renders(self):
        alts = F.switch_alternatives(F.TEMPLATE.read_text(encoding="utf-8"))
        seen = {k: set() for k in alts}
        variants = [variant()]
        for p in ("CONFIRMED", "PARTIAL", "FALSIFIED", "UNDETERMINED"):
            variants.append(variant(pres=p))
            variants.append(variant(search=p))
        for d_ in ("CONFIRMED", "PARTIAL_MOVED", "PARTIAL_OPEN", "FALSIFIED", "UNDETERMINED_NOISE", "UNDETERMINED_PANEL",
                   "UNDETERMINED_PAIR"):
            variants.append(variant(drift=d_))
            variants.append(variant(pres="CONFIRMED", drift=d_))
        for ph in ("CONFIRMED", "PARTIAL", "FALSIFIED", "UNDETERMINED_FLOOR", "UNDETERMINED_PANEL"):
            variants.append(variant(phi=ph))
        variants.append(variant(sq_diff=True))
        variants.append(variant(drop_model="gpt-6-astra"))
        variants.append(variant(ranking={"verdict": "PENDING", "reason": "not supplied"}))
        for s in variants:
            body, cases, prov = run(s)
            for k, v in cases.items():
                seen.setdefault(k, set()).add(v)
            self.assertNotIn("{{", body)
            self.assertNotIn("{%", body)
            self.assertIn("SYNTHETIC REHEARSAL, NOT RESULTS", body)
        for var, a in alts.items():
            self.assertTrue(a <= seen[var], f"{var}: alternatives never reached: {a - seen[var]}")

    def test_results_numbers_have_provenance(self):
        body, _, prov = run(variant())
        traced = {p["text"] for p in prov}
        res = body[body.index("# 3. Results"):body.index("# 4. Discussion")]
        res = re.sub(r"\$[^$]*\$|`[^`]*`|^#+ .*$|Table: .*$|!\[.*$|^\|.*$|20\d\d-\d\d-\d\d \d\d:\d\d|\bv\d+\.\d+|"
                     r"^\*\*SYNTHETIC REHEARSAL.*$", " ", res, flags=re.M)
        design = {"876", "14", "35", "0.70", "0.50", "0.30", "90", "100", "20", "2", "6", "9", "15", "8,000", "0.001",
                  "4", "5", "1", "0.05", "2019", "2018"}
        bad = []
        for tok in re.findall(r"[−+-]?\d+(?:[.,]\d+)*", res):
            t = tok.lstrip("−+-")
            if not (tok in traced or t in traced or t in design or ("−" + t) in traced or ("+" + t) in traced
                    or any(x.endswith(t) for x in traced)):
                bad.append(tok)
        self.assertEqual(bad, [], f"Results numbers with no provenance: {bad}")

    def test_real_mode_refuses_synthetic(self):
        with tempfile.TemporaryDirectory() as td:
            facts = Path(td) / "f.json"
            facts.write_text(json.dumps(FACTS))
            with self.assertRaises(F.FillError):
                F.main(["--verdicts", str(CASE / "_score/v45_verdicts.json"), "--sq-dir", str(CASE / "sq"),
                        "--j1", str(CASE / "extras/SYNTHETIC_j1.json"), "--facts", str(facts),
                        "--out", str(Path(td) / "x.md")])

    def test_no_employer_outside_declarations(self):
        body, _, _ = run(variant())
        decl = body.index("# Declarations")
        self.assertNotIn("Samsung", body[:decl])
        self.assertNotIn("Samsung", body[body.index("## Funding"):])

    def test_brief_text_covers_every_headline(self):
        for k in ("HOLD", "HOLD_MOVED", "HOLD_MOVED_OPEN", "HOLD_NODRIFT", "PARTIAL", "BROKE", "UNDET"):
            for table in (BC.TITLES, BC.STANDFIRST, BC.FOUND, BC.MEANS):
                self.assertIn(k, table)
        for k in ("CONFIRMED", "PARTIAL", "FALSIFIED", "UNDET"):
            self.assertIn(k, BC.FOUND_PHI)
        prose = json.dumps([BC.TITLES, BC.STANDFIRST, BC.FOUND, BC.FOUND_PHI, BC.MEANS, BC.HOW, BC.NOTES_P1,
                            BC.NOTES_P2, BC.NUMBERS, BC.DISCLOSURES, BC.FOUND_SEARCH, BC.FOUND_SEARCH_NOT_SENT,
                            BC.DRIFT_TILE_SOURCE], ensure_ascii=False)
        prose = re.sub(r'"(CONFIRMED|PARTIAL|FALSIFIED|UNDET|HOLD|HOLD_MOVED|HOLD_MOVED_OPEN|HOLD_NODRIFT|BROKE|READ|'
                       r'NOISE|OTHER)":', "", prose)
        for claim in ("comes from the models themselves", "changes inside the models"):
            self.assertNotIn(claim, prose)
        for word in ("CONFIRMED", "FALSIFIED", "H_Stab", "Samsung", "\u2014"):
            self.assertNotIn(word, prose)

    # ---------------------------------------------------------------- Fable review (r1) conditionals
    def test_drift_partial_split_on_p(self):
        body, cases, _ = run(variant(pres="CONFIRMED", drift="PARTIAL_OPEN"))
        self.assertEqual(cases["CASE_DRIFT"], "PARTIAL_OPEN")
        self.assertIn("so movement beyond run-to-run noise is not ruled out", body)
        self.assertNotIn("still found more movement", body)
        body, cases, _ = run(variant(pres="CONFIRMED", drift="PARTIAL_MOVED"))
        self.assertEqual(cases["CASE_DRIFT"], "PARTIAL_MOVED")
        self.assertIn("still found more movement", body)
        self.assertNotIn("is not ruled out", body)
        body, _, _ = run(variant(pres="PARTIAL", drift="PARTIAL_OPEN"))
        self.assertIn("did not clear its no-drift rule either", body)

    def test_consistency_sentence_follows_its_own_verdict(self):
        for pres in ("CONFIRMED", "PARTIAL", "FALSIFIED"):
            for phi in ("PARTIAL", "FALSIFIED", "UNDETERMINED_PANEL"):
                body, _, _ = run(variant(pres=pres, phi=phi))
                disc = body[body.index("# 4. Discussion"):body.index("# 5. Limitations")]
                self.assertNotIn("Consistency kept its brand order", disc)
                self.assertNotIn("both parts", disc)
        body, _, _ = run(variant(pres="PARTIAL", phi="CONFIRMED"))
        disc = body[body.index("# 4. Discussion"):body.index("# 5. Limitations")]
        self.assertIn("Consistency kept its brand order (§3.3).", disc)
        self.assertNotIn("also", disc.split("Consistency kept")[1][:40])

    def test_fallbacks_refuse_when_no_rule_fits(self):
        s = variant(drift="UNDETERMINED_NOISE")
        s["v"]["verdicts"]["H_Stab_Drift"]["within"] = 0.5
        with self.assertRaises(F.FillError):
            run(s)
        s = variant(phi="UNDETERMINED_FLOOR")
        s["v"]["verdicts"]["H_Stab_Consistency"]["n"] = 80
        with self.assertRaises(F.FillError):
            run(s)
        body, _, _ = run(variant(phi="UNDETERMINED_PANEL"))
        self.assertIn("at least one was dropped", body)

    def test_presence_partial_above_bar_without_significance_refuses(self):
        s = variant(pres="PARTIAL")
        s["v"]["verdicts"]["H_Stab_Presence"].update(rho=0.75, p_perm=0.08)
        with self.assertRaises(F.FillError):
            run(s)

    def test_sq_differs_in_abstract_and_plural(self):
        body, _, _ = run(variant(sq_diff=True))
        abstract = body[body.index("# Abstract"):body.index("**Keywords:**")]
        self.assertIn("coding-sensitive", abstract)
        self.assertIn("so that test is reported", body)
        s = variant(sq_diff=True)
        for t in s["sq"]["tests"][:2]:
            t["same_verdict"] = False
        body, _, _ = run(s)
        self.assertIn("the labels of", body)
        self.assertIn("so those tests are reported", body)

    def test_ranking_pending_and_carried(self):
        body, _, _ = run(variant(ranking={"verdict": "PENDING", "reason": "not supplied"}))
        self.assertIn("not yet available", body)
        self.assertIn("| Ranking | pending | v1.14 Stage 2 `H3_Retest_Reliability`: not yet available |",
                      re.sub(r" +", " ", body))
        body, _, _ = run(variant())
        sha = base()["v"]["parts"]["Ranking"]["sha256"]
        self.assertIn(sha, body)

    def test_budget_gap_panel_and_judge_slots(self):
        body, _, _ = run(variant())
        self.assertIn("The budget guard recorded no pause or stop, and every design call was sent", body)
        s = variant(search="UNDETERMINED")
        pmc = s["v"]["manipulation_checks_t5"]["MC_Complete"]["per_model_condition"]
        for m in F.MODELS:
            pmc[f"{m}|S1"]["calls"] = 30
        facts = dict(FACTS, BUDGET_EVENTS=["a projection pause after search-on run 1 was not approved"])
        body, _, _ = run(s, facts=facts, budget_state={"approvals": {"past_80": {"note": "x"}}})
        self.assertIn("180 search-on calls were not sent after a budget stop", body)
        self.assertIn("180 design calls were not sent (all search-on)", body)
        self.assertIn("approved continuing past the US$80 pause", body)
        s = variant()
        s["v"]["manipulation_checks_t5"]["MC_Gap"]["pass"] = False
        self.assertIn("outside that range and is flagged", run(s)[0])
        s = variant(drift="CONFIRMED")
        s["v"]["verdicts"]["H_Stab_Drift"]["panel"] = "reduced panel"
        s["v"]["verdicts"]["H_Stab_Search_Presence"]["panel"] = "reduced panel"
        body = run(s)[0]
        self.assertIn("so the exact test enumerated", body)
        self.assertIn("kept in the search-on condition at both waves", body)
        s = variant()
        s["v"]["verdicts"]["H_Stab_Presence"]["P_alongside"]["v23_t4_codes"] = "v0.42 Sonnet 4.5 codes (mixed judges; flagged)"
        body = run(s)[0]
        self.assertNotIn("one judge at both waves", body)
        self.assertIn("P mixes the two judges' codes", body)

    def test_real_mode_needs_budget_events(self):
        with tempfile.TemporaryDirectory() as td:
            facts = Path(td) / "f.json"
            facts.write_text(json.dumps(FACTS))
            with self.assertRaises(F.FillError):
                F.main(["--verdicts", str(CASE / "_score/v45_verdicts.json"), "--sq-dir", str(CASE / "sq"),
                        "--j1", str(CASE / "extras/SYNTHETIC_j1.json"), "--facts", str(facts),
                        "--out", str(Path(td) / "x.md")])

    def _brief(self, s):
        with tempfile.TemporaryDirectory() as td:
            vp = Path(td) / "v.json"
            vp.write_text(json.dumps(s["v"]))
            (Path(td) / "sq").mkdir()
            (Path(td) / "sq/comparison_SQ.json").write_text(json.dumps(s["sq"]))
            return BB.load(vp, Path(td) / "sq")

    def test_brief_drift_tile_and_variants(self):
        _, v, head, _, _ = self._brief(variant(drift="UNDETERMINED_NOISE"))
        self.assertEqual(v.vals["DRIFT_TILE"], "n/a")
        self.assertEqual(v.vals["DRIFT_TILE_SOURCE"], "runs varied too much to read this number")
        _, v, head, _, _ = self._brief(variant(drift="CONFIRMED"))
        self.assertEqual(v.vals["DRIFT_TILE"], v.vals["DRIFT_SR"])
        _, v, head, _, _ = self._brief(variant(pres="CONFIRMED", drift="PARTIAL_OPEN"))
        self.assertEqual(head, "HOLD_MOVED_OPEN")
        self.assertTrue(BC.TITLES[head].endswith("with some movement not ruled out"))
        _, v, head, _, _ = self._brief(variant(pres="CONFIRMED", drift="PARTIAL_MOVED"))
        self.assertEqual(head, "HOLD_MOVED")
        s = variant(sq_diff=True)
        for t in s["sq"]["tests"][:2]:
            t["same_verdict"] = False
        _, v, _, _, _ = self._brief(s)
        self.assertIn("two results' labels", v.vals["SQ_WORD"])
        self.assertEqual(self._brief(variant())[1].vals["BRANDS"], "112")

    def test_site_found_line_keyed_like_the_brief(self):
        for pres, drift in (("CONFIRMED", "PARTIAL_OPEN"), ("CONFIRMED", "PARTIAL_MOVED"), ("CONFIRMED", "FALSIFIED"),
                            ("CONFIRMED", "CONFIRMED"), ("CONFIRMED", "UNDETERMINED_NOISE"), ("PARTIAL", "PARTIAL_OPEN")):
            s = variant(pres=pres, drift=drift)
            _, _, brief_head, _, _ = self._brief(s)
            hp, hd = s["v"]["verdicts"]["H_Stab_Presence"], s["v"]["verdicts"]["H_Stab_Drift"]
            key = WS.text_class(F.headline(hp["verdict"], hd["verdict"]), hd)
            self.assertEqual(key, brief_head, (pres, drift))
            self.assertIn(key, WS.FOUND)
        self.assertIn("with some movement not ruled out", WS.FOUND["HOLD_MOVED_OPEN"])
        for k, line in WS.FOUND.items():
            self.assertLessEqual(len(line.format(PRES_RHO="0.000")), 125, k)


if __name__ == "__main__":
    unittest.main(verbosity=1)
