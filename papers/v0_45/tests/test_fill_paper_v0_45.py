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
import fill_paper_v0_45 as F  # noqa: E402
import brief_v0_45_content as BC  # noqa: E402

CASE = Path(os.environ.get("T5_CASE_DIR", Path.home() / "aias/_worktrees/_runner_tmp/t5r/caseA"))
FACTS = {"MONTH": "December 2026", "DEPOSIT": "ec6wh/v45", "G2": "G2 sentence.", "DEVIATIONS": []}


def base():
    return {"v": json.loads((CASE / "_score/v45_verdicts.json").read_text()),
            "sq": json.loads((CASE / "sq/comparison_SQ.json").read_text()),
            "flips": json.loads((CASE / "sq/flips_t5_SQ.json").read_text()),
            "j1": json.loads((CASE / "extras/SYNTHETIC_j1.json").read_text())}


def run(srcs, synthetic=True):
    vals, cases, flags, prov = F.compute(srcs, FACTS, synthetic, "/tmp/figs", "SYNTHETIC")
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
            H["H_Stab_Drift"]["verdict"] = drift
    if phi:
        if phi.startswith("UNDETERMINED"):
            H["H_Stab_Consistency"]["verdict"] = "UNDETERMINED"
            if phi == "UNDETERMINED_PANEL":
                H["H_Stab_Consistency"]["reason"] = "phi needs all three N3 models at both waves (section 5.4)"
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
        for d_ in ("CONFIRMED", "PARTIAL", "FALSIFIED", "UNDETERMINED_NOISE", "UNDETERMINED_PANEL", "UNDETERMINED_PAIR"):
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
        for k in ("HOLD", "HOLD_MOVED", "HOLD_NODRIFT", "PARTIAL", "BROKE", "UNDET"):
            for table in (BC.TITLES, BC.STANDFIRST, BC.FOUND, BC.MEANS):
                self.assertIn(k, table)
        for k in ("CONFIRMED", "PARTIAL", "FALSIFIED", "UNDET"):
            self.assertIn(k, BC.FOUND_PHI)
        prose = json.dumps([BC.TITLES, BC.STANDFIRST, BC.FOUND, BC.FOUND_PHI, BC.MEANS, BC.HOW, BC.NOTES_P1,
                            BC.NOTES_P2, BC.NUMBERS, BC.DISCLOSURES, BC.FOUND_SEARCH], ensure_ascii=False)
        prose = re.sub(r'"(CONFIRMED|PARTIAL|FALSIFIED|UNDET|HOLD|HOLD_MOVED|HOLD_NODRIFT|BROKE)":', "", prose)
        for word in ("CONFIRMED", "FALSIFIED", "H_Stab", "Samsung", "\u2014"):
            self.assertNotIn(word, prose)


if __name__ == "__main__":
    unittest.main(verbosity=1)
