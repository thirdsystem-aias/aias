#!/usr/bin/env python3
"""Fills v1_37_paper_template.md. Every {{key}} is read from a recorded file and logged with its source, full value and
printed form in v1_37_paper_draft_provenance.json. Nothing is re-scored. The conflict-of-interest and employment texts are
copied from the locked registration. Usage: python3 papers/v1_37/fill_paper_v1_37.py"""
import hashlib
import json
import math
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
S = HERE.parents[1] / "osf/methodology/v1_37"
F = {"results": S / "outputs/v137_results.json", "checks": S / "posthoc/explain_clubs.json", "examples": S / "posthoc/examples.json",
     "recompute": S / "posthoc/recompute.json"}
D = {k: json.loads(p.read_text()) for k, p in F.items()}
PRE = (S / "prereg/PRE_REGISTRATION_v1_37.md").read_text(encoding="utf-8")
VAL, PROV = {}, {}


def rnd(x, n):
    return str(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP)).replace("-", "−")


def put(key, src, path, fmt=lambda x: rnd(x, 3), how=None):
    o = D[src]
    for p in path:
        o = next(v for k, v in o.items() if k.startswith(p[:-1])) if isinstance(p, str) and p.endswith("*") else o[p]
    VAL[key] = fmt(o)
    PROV[key] = {"source": F[src].name, "path": list(path), "value": o, "printed": VAL[key], **({"how": how} if how else {})}


r2, r3 = (lambda x: rnd(x, 2)), (lambda x: rnd(x, 3))
i0, pc = (lambda x: f"{int(x):,}"), (lambda x: rnd(100 * x, 0) + "%")
R, C, E = "results", "checks", "examples"
put("answers", "recompute", ["answers"], i0)
put("h1", R, ["H1_size", "median_r2"]); put("h1lo", R, ["intervals", "H1_median_r2", 0]); put("h1hi", R, ["intervals", "H1_median_r2", 1])
put("rel", R, ["H2_clubs", "rel"]); put("rho", R, ["H2_clubs", "rho"]); put("p2", R, ["H2_clubs", "p"], lambda x: rnd(x, 4))
put("same", R, ["H2_clubs", "rel_same_questions"]); put("brands2", R, ["H2_clubs", "n_brands"], i0); put("pairs2", R, ["H2_clubs", "pairs"], i0)
put("h3", R, ["H3_tier", "ratio"], r2); put("p3", R, ["H3_tier", "p"])
cats = R, ["H1_size", "categories"]
allr = {c: v["r2"] for c, v in D[R]["H1_size"]["categories"].items()}
assert min(allr, key=allr.get) == "HOT" and max(allr, key=allr.get) == "v0.19"
put("h1min", R, ["H1_size", "categories", "HOT", "r2"]); put("h1max", R, ["H1_size", "categories", "v0.19", "r2"])
put("pairs1", E, ["spread", "pairs"], i0); put("within25", E, ["spread", "within25"], pc); put("beyond2", E, ["spread", "beyond2"], pc)
ex = {(e["a"], e["b"]): i for i, e in enumerate(D[E]["examples"])}
for k, a, b in (("wb", "Wyndham", "Best Western"), ("wf", "Wyndham", "Four Seasons"), ("lp", "Love's", "Pilot Flying J"), ("gh", "Grey Goose", "Hendrick's")):
    put(k + "_both", E, ["examples", ex[a, b], "all", "both"], i0); put(k + "_exp", E, ["examples", ex[a, b], "all", "expected"], lambda x: rnd(x, 0))
    e = D[E]["examples"][ex[a, b]]
    if k != "wf":
        assert e["A"]["both"] > e["A"]["expected"] and e["B"]["both"] > e["B"]["expected"] and e["all"]["models"] == 3
    else:
        assert e["all"]["both"] == 0
put("c_hot", C, ["per_category_rho", "HOT"], r2); put("c_qsr", C, ["per_category_rho", "QSR"], r2)
for k, p in (("upA", "up150_A"), ("upAB", "up150_A_above1_B"), ("upBoth", "up150_both"), ("dnA", "dn150_A"), ("dnBoth", "dn150_both")):
    put(k, E, ["signs", p], i0)
sens = D[R]["sensitivities"]
loo = {k: v["H2_clubs"]["rel"] for k, v in sens.items() if k.startswith("without_")}
lo, hi = min(loo, key=loo.get), max(loo, key=loo.get)
put("loo_lo", R, ["sensitivities", lo, "H2_clubs", "rel"]); put("loo_hi", R, ["sensitivities", hi, "H2_clubs", "rel"])
for k, p in (("coi", "coi"), ("claude", "only_claude"), ("gpt", "only_gpt"), ("gemini", "only_gemini"), ("floor", "floor_5pct")):
    put(k, R, ["sensitivities", p, "H2_clubs", "rel"])
assert sorted(k for k, v in sens.items() if v["changed"]) == ["floor_5pct", "only_claude", "only_gemini", "only_gpt"]
put("pub", R, ["coding_published", "H2_clubs", "rel"]); put("prod", R, ["split", "products", "rel"]); put("serv", R, ["split", "services", "rel"])
put("blo", R, ["intervals", "H2_rel", 0]); put("bhi", R, ["intervals", "H2_rel", 1])
VAL["added"] = "190"
VAL["addedpct"] = rnd(100 * 190 / (D["recompute"]["namings"] - 190), 1) + "%"
PROV["added"] = PROV["addedpct"] = {"source": "PRE_REGISTRATION_v1_37.md section 3 and recompute.json", "value": [190, D["recompute"]["namings"]]}
assert "adds 190 namings to 11,972 (1.6%)" in PRE and D["recompute"]["namings"] == 11972 + 190
wq = D[R]["within_question"]
ratio = lambda x: rnd(100 * (math.exp(x) - 1), 0) + "%"
for key, f, fld in (("w_max", max, "median_abs_within"), ("o_min", min, "median_abs_overall"), ("o_max", max, "median_abs_overall")):
    c = f(wq, key=lambda c: wq[c][fld]); put(key, R, ["within_question", c, fld], ratio, "exp of the median absolute log ratio, minus one")
put("within", C, ["1a*", "rel"]); put("withinp", C, ["1a*", "p"]); put("sim_lo", C, ["1b*", 0]); put("sim_hi", C, ["1b*", 2]); put("sim_q", C, ["1b*", 1]); put("sim_m", C, ["1c*", 1])
put("cue_s", C, ["1f", "rho 3 cue types A vs same 3 in B"], r2); put("cue_o", C, ["1f", "vs other 4 in B"], r2)
for k, p in (("len", "2a*"), ("short", "2b*"), ("long", "2c*"), ("owner", "3a*"), ("type", "3d*"), ("block", "3e*"), ("tier", "3g*"), ("loose", "4a*"),
             ("forms", "4b*"), ("noC", "5a without claude"), ("noG", "5a without gpt"), ("noM", "5a without gemini"), ("dedupe", "6a*"), ("thin", "7*"), ("top10", "5c the 10*")):
    put(k, C, [p, "rel"], r3)
put("typer", C, ["3f*", "ratio"], r2); put("x_diff", C, ["5b", "other_model_other_questions"], r2); put("x_same", C, ["5b", "same_model_other_questions"], r2)
put("half", C, ["8c*", 1], r2); put("halflo", C, ["8c*", 0], r2); put("halfpass", C, ["8c*", 3], pc); put("jlo", C, ["8 jack*", "lo"], r2); put("jhi", C, ["8 jack*", "hi"], r2)
assert D[E]["influence_below_half"] == 0
put("within25n", E, ["spread", "within25"], lambda x: str(round(x * D[E]["spread"]["pairs"])))
for k in ("dedupe", "noC"):
    x = PROV[k]["value"]
    VAL[k + "side"] = "just under" if x < 0.5 else "just over"
    PROV[k + "side"] = {"source": "explain_clubs.json", "value": x}
for k, src in (("rel_2", "rel"), ("h1_2", "h1"), ("within_2", "within"), ("rho_2", "rho"), ("blo_2", "blo"), ("bhi_2", "bhi")):
    VAL[k] = r2(PROV[src]["value"])
    PROV[k] = dict(PROV[src], printed=VAL[k])
m = re.search(r"\*\*Conflict of interest\.\*\* (The author is Director.+?)\n\n\(Copied from.+?\)\n\n(The employer's group also sells headphones.+?)\n", PRE, re.S)
VAL["COI"] = (m.group(1) + "\n\n" + m.group(2)).replace("$", "\\$")
VAL["FIN"] = re.search(r"\*\*Financial interests\.\*\* (.+?)\n", PRE).group(1)
PROV["COI"] = PROV["FIN"] = {"source": "PRE_REGISTRATION_v1_37.md section 11, verbatim"}

if __name__ == "__main__":
    t = (HERE / "v1_37_paper_template.md").read_text(encoding="utf-8")
    used = set(re.findall(r"\{\{(\w+)\}\}", t))
    assert used <= set(VAL), used - set(VAL)
    out = re.sub(r"\{\{(\w+)\}\}", lambda x: VAL[x.group(1)], t)
    (HERE / "v1_37_paper_draft.md").write_text(out, encoding="utf-8")
    (HERE / "v1_37_paper_draft_provenance.json").write_text(json.dumps(
        {"synthetic": False, "files": {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in F.items()}, "values": {k: PROV[k] for k in sorted(used)}},
        indent=1, ensure_ascii=False, default=str) + "\n")
    print("filled", len(used), "keys; unused:", sorted(set(VAL) - used))
