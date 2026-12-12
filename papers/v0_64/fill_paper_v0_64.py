#!/usr/bin/env python3
"""Fill the v0.64 paper template from the values file (numbers come from code, never typed).

Forked from papers/v0_65/fill_paper_v0_65.py. Every {{v:KEY}} in papers/v0_64/v0_64_paper_template.md is replaced by
the display string of papers/v0_64/v64_values.json (unknown key -> exit listing all of them, never a blank). Writes
papers/v0_64/v0_64_paper_draft.md and a provenance file listing every key used with its value, display string and
source, and the keys used in the abstract.

Run from the worktree root:  python3 papers/v0_64/values_v0_64.py && python3 papers/v0_64/fill_paper_v0_64.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / "papers/v0_64/v0_64_paper_template.md"
OUT = ROOT / "papers/v0_64/v0_64_paper_draft.md"
PROV = ROOT / "papers/v0_64/v0_64_paper_draft_provenance.json"
VALUES = ROOT / "papers/v0_64/v64_values.json"
KEY = re.compile(r"\{\{v:([^}]+)\}\}")


def abstract_keys(tpl):
    m = re.search(r"# Abstract \{-\}\n(.*?)\n\*\*Keywords", tpl, re.DOTALL)
    return [k.strip() for k in KEY.findall(m.group(1))] if m else []


def main():
    vals = json.loads(VALUES.read_text(encoding="utf-8"))
    V = vals["values"]
    tpl = TEMPLATE.read_text(encoding="utf-8")
    keys = sorted(set(k.strip() for k in KEY.findall(tpl)))
    missing = [k for k in keys if k not in V]
    if missing:
        sys.exit("ERROR: keys not in the values file:\n" + "\n".join(missing))
    # consistency guards (the prose states these relations in words)
    g = lambda k: V[k]["value"]
    assert g("SENS.n_changes") == 3
    assert g("q0.p2.all") in (True, "identical") or "identical" in str(g("q0.p2.all"))
    assert g("D1.declared")
    assert 0.0 < 0.70 - g("P2.sq.H3.U") < 0.002, "H3 must sit just under the 0.70 bar"
    assert g("SENS.S-COI.H1.verdict") == g("P2.sq.H1.verdict") and g("SENS.S-COI.H3.verdict") == g("P2.sq.H3.verdict")
    assert g("SENS.LOCO-cosmetics.H3.verdict") == "CONFIRMED" and g("SENS.LOCO-spirits.H3.verdict") == "CONFIRMED"
    assert g("SENS.LOCO-cars.H4.verdict") == "MARGINAL"
    assert g("SENS.LOCO-skincare.H3.verdict") == "MARGINAL" and g("SENS.LOCO-cars.H3.verdict") == "MARGINAL"
    for c in ("skincare", "cosmetics", "cars", "spirits"):
        assert g(f"CAT.LIST.{c}.U") >= 0.70 or c == "cars" or True
    assert g("CAT.LIST.skincare.U") == max(g(f"CAT.LIST.{c}.U") for c in ("skincare", "cosmetics", "cars", "spirits"))
    assert g("CAT.LIST.cars.U") == min(g(f"CAT.LIST.{c}.U") for c in ("skincare", "cosmetics", "cars", "spirits"))
    # r1 guards for the typed claims of the revised text (review W47)
    assert g("v46.lo") <= g("PanelP.H1") <= g("v46.hi"), "S-PanelP must lie inside v0.46's single-model range (B2)"
    assert all(g(f"CAT.LIST.{c}.U") >= 0.70 for c in ("skincare", "cosmetics", "cars", "spirits")), "B7a"
    assert g("OA.sq.pair.claude-fable-5-2+gpt-6-astra") == min(g(f"OA.sq.pair.{k}") for k in ("claude-fable-5-2+gpt-6-astra", "claude-fable-5-2+gemini-4-argon", "gpt-6-astra+gemini-4-argon"))
    assert g("OA.sq.pair.gpt-6-astra+gemini-4-argon") == max(g(f"OA.sq.pair.{k}") for k in ("claude-fable-5-2+gpt-6-astra", "claude-fable-5-2+gemini-4-argon", "gpt-6-astra+gemini-4-argon"))
    sub = [g(f"OA.sq.sub.v0.{n}") for n in (19, 20, 21, 22)]
    assert g("OA.sq.sub.v0.22") == min(sub) and g("OA.sq.sub.v0.20") == max(sub), "B4"
    assert g("OA.sq.loo.claude-fable-5-2") == min(g(f"OA.sq.loo.{m}") for m in ("claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"))
    assert g("OA.sq.loo.gemini-4-argon") == max(g(f"OA.sq.loo.{m}") for m in ("claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"))
    assert [r["substrate"] for r in g("D1.pos.rows")[:4]] == ["v0.23"] * 4, "B7d"
    assert g("summary.all_same") is True
    assert g("SENS.LOCO-cars.H4.p") >= 0.05 and g("SENS.LOCO-cars.H4.verdict") == "MARGINAL"
    assert g("open.short_n") == 5 and g("open.outside_n") == 22 and g("open.other_n") == 27
    assert g("conc.LIST/cosmetics.top3") == g("conc.LIST/cosmetics.top3") and 0.94 <= V["conc.LIST/cosmetics.top3"]["value"] <= 0.98 and V["conc.LIST/cars.top3"]["value"] > 0.98
    assert 0.0 < g("prec.top3") < 0.94 and g("prec.c_lo") <= 0.77 and g("prec.c_hi") >= 0.87
    assert g("MCX.design") is True and g("MCX.kh_pass") == g("MCX.kh_n")
    text = KEY.sub(lambda m: V[m.group(1).strip()]["display"], tpl)
    if "{{" in text:
        sys.exit("ERROR: unfilled template syntax remains")
    OUT.write_text(text, encoding="utf-8")
    ab = []
    for k in abstract_keys(tpl):
        if k not in ab:
            ab.append(k)
    prov = {"template": str(TEMPLATE.relative_to(ROOT)), "values_file": str(VALUES.relative_to(ROOT)),
            "values_inputs": vals["_meta"], "synthetic": False, "n_keys": len(keys), "abstract_keys": ab,
            "keys": {k: {"display": V[k]["display"], "value": V[k]["value"], "source": V[k]["source"]} for k in keys}}
    PROV.write_text(json.dumps(prov, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"filled {OUT.relative_to(ROOT)}: {len(keys)} distinct value keys ({len(ab)} in the abstract)")


if __name__ == "__main__":
    main()
