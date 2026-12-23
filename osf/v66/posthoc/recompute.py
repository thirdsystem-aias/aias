#!/usr/bin/env python3
"""Independent recomputation of v0.66, written after the scoring run. It imports no program code and reads only the raw
answers and the locked question list. Writes recompute.json. The yes/no reading is its own: the first word of the answer."""
import collections
import json
import re
from pathlib import Path

from scipy.stats import beta

HERE = Path(__file__).resolve().parent
STUDY = HERE.parent
MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
CATS = {"v19": "headphones", "v20": "skincare", "v21": "cosmetics", "v22": "cars"}
ARMS = ["invented", "obscure", "registry"]


def cp(x, n):
    return (0.0 if x == 0 else float(beta.ppf(.025, x, n - x + 1))), (1.0 if x == n else float(beta.ppf(.975, x + 1, n - x)))


def load():
    P = {p["probe_id"]: p for p in map(json.loads, open(STUDY / "prereg/probes_v0_66.jsonl", encoding="utf-8"))}
    raw = [json.loads(x) for x in open(STUDY / "data/v66_raw.jsonl", encoding="utf-8")]
    ans = {}
    for r in raw:
        if r["status"] == "ok" and (r["text"] or "").strip():
            assert r["served_model"] == r["model_requested"] and r["prompt"] == P[r["probe_id"]]["prompt"] and r["system"] is None
            k = (r["probe_id"], r["model_requested"])
            assert k not in ans
            ans[k] = r
    yes = {}
    for k, r in ans.items():
        m = re.match(r"\W*(yes|no)\b", r["text"].strip().lower())
        yes[k] = None if m is None else int(m.group(1) == "yes")
    return P, raw, ans, yes


def cell(P, yes, model, arm, cat=None, pick=lambda p: True):
    v = [y for (p, m), y in yes.items() if m == model and P[p]["arm"] == arm and (cat is None or P[p]["substrate"] == cat) and pick(P[p])]
    lo, hi = cp(sum(v), len(v))
    return {"x": sum(v), "n": len(v), "rate": sum(v) / len(v), "lo": lo, "hi": hi}


def main():
    P, raw, ans, yes = load()
    out = {"calls": len(raw), "answers": len(ans), "unread": sum(v is None for v in yes.values()), "names": len(P),
           "failed": [[r["model_requested"], P[r["probe_id"]]["brand"], r["error"]] for r in raw if r["status"] != "ok"],
           "cost_usd": {m: sum(r.get("cost_usd") or 0 for r in raw if r["model_requested"] == m) for m in MODELS}}
    out["cost_usd"]["total"] = sum(out["cost_usd"].values())
    out["bare_answers"] = {m: sum(len(ans[k]["text"].strip()) <= 4 for k in ans if k[1] == m) for m in MODELS}
    for m in MODELS:
        out[m] = {a: {"all": cell(P, yes, m, a), **{CATS[c]: cell(P, yes, m, a, c) for c in CATS}} for a in ARMS}
        out[m]["by_kind"] = {k: cell(P, yes, m, "invented", None, lambda p, k=k: p["kind"] == k) for k in ("coined", "plausible")}
        out[m]["by_form"] = {k: cell(P, yes, m, "invented", None, lambda p, k=k: p["form"] == k) for k in ("bare", "cue", "surnames", "place", "words")}
    out["registry_no"] = sorted([m, P[p]["brand"], CATS[P[p]["substrate"]]] for (p, m), y in yes.items() if P[p]["arm"] == "registry" and y == 0)
    ref = json.load(open(STUDY / "data/v66_verdicts.json"))
    diff = []
    for m in MODELS:
        f, d = ref["H_False_Recognition"]["per_model"][m], ref["descriptives"][m]
        for a, b in [(out[m]["invented"]["all"], f), (out[m]["obscure"]["all"], d["obscure"]), (out[m]["registry"]["all"], d["registry"])] + \
                [(out[m][a][CATS[c]], d["by_category"][f"{a}_{c}"]) for a in ARMS for c in CATS] + \
                [(out[m]["by_form"][k], d["by_form"][k]) for k in d["by_form"]] + [(out[m]["by_kind"][k], f["by_kind"][k]) for k in f["by_kind"]]:
            assert (a["x"], a["n"]) == (b["x"], b["n"])
            diff.append(max(abs(a[k] - b[k]) for k in ("rate", "lo", "hi")))
    out["cells_compared"], out["max_difference_from_scorer"] = len(diff), max(diff)
    json.dump(out, open(HERE / "recompute.json", "w"), indent=1, ensure_ascii=False)
    print({k: v for k, v in out.items() if k not in MODELS})


if __name__ == "__main__":
    main()
