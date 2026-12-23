#!/usr/bin/env python3
"""Fills v0_66_paper_template.md. Every {{key}} is read from a recorded file and logged with its source, full value and
printed form in v0_66_paper_draft_provenance.json. Nothing is re-scored. The conflict-of-interest and financial texts are
copied from the locked registration. Usage: python3 papers/v0_66/fill_paper_v0_66.py"""
import hashlib
import json
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
S = HERE.parents[1] / "osf/v66"
F = {"verdicts": S / "data/v66_verdicts.json", "recompute": S / "posthoc/recompute.json", "explain": S / "posthoc/explain.json"}
D = {k: json.loads(p.read_text()) for k, p in F.items()}
PRE = (S / "prereg/PRE_REGISTRATION_v0_66.md").read_text(encoding="utf-8")
VAL, PROV = {}, {}
MF, MG, MC = "claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"


def rnd(x, n):
    return str(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))


def put(key, src, path, fmt):
    o = D[src]
    for p in path:
        o = o[p]
    VAL[key] = fmt(o)
    PROV[key] = {"source": F[src].name, "path": list(path), "value": o, "printed": VAL[key]}


i0 = lambda x: f"{int(x):,}"
pc = lambda x: rnd(100 * x, 0) + "%"
pc1 = lambda x: rnd(100 * x, 1) + "%"
V, R, E = "verdicts", "recompute", "explain"
put("names", R, ["names"], i0); put("calls", R, ["calls"], i0); put("answers", R, ["answers"], i0); put("cells", R, ["cells_compared"], i0)
put("cost", R, ["cost_usd", "total"], lambda x: rnd(x, 2))
fa = D[V]["H_False_Recognition"]
assert fa["verdict"] == "CONFIRMED" and all(fa["per_model"][m]["x"] == 0 for m in (MF, MG, MC)) and [fa["per_model"][m]["n"] for m in (MF, MG, MC)] == [280, 280, 279]
put("fahi", V, ["H_False_Recognition", "per_model", MF, "hi"], pc1); assert fa["per_model"][MF]["hi"] == fa["per_model"][MG]["hi"]
put("fahiC", V, ["H_False_Recognition", "per_model", MC, "hi"], pc1); put("fahiCm", E, ["carbon_missing_as_yes", "hi"], pc1)
for a, m in (("F", MF), ("G", MG), ("C", MC)):
    for k, g in (("obs", "obscure"), ("reg", "registry")):
        put(k + a, V, ["descriptives", m, g, "rate"], pc)
        put(k + a + "lo", V, ["descriptives", m, g, "lo"], pc); put(k + a + "hi", V, ["descriptives", m, g, "hi"], pc)
    put("n" + a, V, ["descriptives", m, "obscure", "x"], i0)
    put("car" + a, V, ["descriptives", m, "by_category", "obscure_v22", "x"], i0)
    put("nh" + a, E, ["obscure_no_headphones", m, "rate"], pc); put("sh" + a, E, ["shape", m, "obscure_cue", "rate"], pc)
assert D[V]["descriptives"][MC]["by_category"]["obscure_v22"]["x"] == 0
assert all(D[V]["descriptives"][m]["by_category"]["obscure_v19"]["x"] == 1 for m in (MF, MG, MC))
assert D[E]["shape"][MG]["invented_cue"]["n"] == 220
put("ancF", V, ["MC_Anchor", MF, "agreement"], pc); put("ancG", V, ["MC_Anchor", MG, "agreement"], pc)
nest = D[E]["nesting"]; assert all(v["yes"] == v["also_yes_from_gpt"] and v["chance_of_full_nesting"] < 1e-5 for v in nest.values())
put("bare", R, ["bare_answers", MF], i0)
put("kindhi", V, ["H_False_Recognition", "per_model", MF, "by_kind", "coined", "hi"], pc1)
assert all(k["n"] == 140 and k["x"] == 0 for m in (MF, MG) for k in fa["per_model"][m]["by_kind"].values())
put("t5F", V, ["MC_Anchor", MF, "t5_no"], lambda x: {3: "three"}[x]); put("stF", V, ["MC_Anchor", MF, "t5_no_still_no"], lambda x: {2: "two"}[x])
assert (D[V]["MC_Anchor"][MG]["t5_no"], D[V]["MC_Anchor"][MG]["t5_no_still_no"]) == (1, 1)
for a, m in (("F", MF), ("G", MG)):
    put("cs" + a, V, ["descriptives", m, "corrected_share", "rate"], pc1); put("cs" + a + "hi", V, ["descriptives", m, "corrected_share", "hi"], pc1)
    put("sh" + a + "x", E, ["shape", m, "obscure_cue", "x"], i0)
    VAL["lr" + a] = rnd(D[V]["descriptives"][m]["registry"]["rate"] / fa["per_model"][m]["hi"], 1); PROV["lr" + a] = {"source": F[V].name, "how": "registry rate over the upper limit of the false recognition rate", "printed": VAL["lr" + a]}
put("shn", E, ["shape", MF, "obscure_cue", "n"], i0); put("gemnotF", E, ["gemini_yes_claude_no"], i0)
put("fict", E, ["fable_invented", "says_it_may_not_exist_or_be_fictional"], i0)
assert D[E]["fable_invented"]["says_it_does_not_know_the_name"] == 280 and D[E]["fable_obscure"]["all"]["no_vague"] == 2
put("noD", E, ["fable_obscure", "all", "no_describes"], i0); put("noU", E, ["fable_obscure", "all", "no_unknown"], i0)
put("desc", E, ["fable_obscure", "all", "described"], i0); put("hpD", E, ["fable_obscure", "headphones", "no_describes"], i0)
put("niche", E, ["fable_yes_calling_it_small_or_niche"], i0)
lr = min(D[V]["descriptives"][m]["registry"]["rate"] / fa["per_model"][m]["hi"] for m in (MF, MG))
VAL["lr"] = str(int(lr // 10 * 10)); PROV["lr"] = {"source": F[V].name, "value": lr, "printed": VAL["lr"], "how": "lowest registry rate over the upper limit of the false recognition rate, rounded down to ten"}
m = re.search(r"\*\*Conflict of interest\.\*\* (The author is Director.+?)\n", PRE)
VAL["COI"] = m.group(1).replace("$", "\\$")
VAL["FIN"] = re.search(r"\*\*Financial interests\.\*\* (.+?)\n", PRE).group(1)
PROV["COI"] = PROV["FIN"] = {"source": "PRE_REGISTRATION_v0_66.md section 8, verbatim"}

if __name__ == "__main__":
    t = (HERE / "v0_66_paper_template.md").read_text(encoding="utf-8")
    used = set(re.findall(r"\{\{(\w+)\}\}", t))
    assert used <= set(VAL), used - set(VAL)
    out = re.sub(r"\{\{(\w+)\}\}", lambda x: VAL[x.group(1)], t)
    out = re.sub(r"\$(?=\d)", r"\\$", out)
    (HERE / "v0_66_paper_draft.md").write_text(out, encoding="utf-8")
    (HERE / "v0_66_paper_draft_provenance.json").write_text(json.dumps(
        {"synthetic": False, "files": {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in F.items()}, "values": {k: PROV[k] for k in sorted(used)}},
        indent=1, ensure_ascii=False, default=str) + "\n")
    print("filled", len(used), "keys; unused:", {k: VAL[k] for k in sorted(set(VAL) - used)})
