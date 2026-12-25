"""agree_v0_96.py -- agreement of the two codings, field by field. Prints no hit and no hit rate."""
import csv, json, sys
from collections import Counter
from pathlib import Path
P = Path(__file__).resolve().parents[1] / "prereg"
A = {r["id"]: r for r in csv.DictReader(open(P / "coding_a_v0_96.csv"))}
B = {r["id"]: r for r in csv.DictReader(open(P / "coding_b_v0_96.csv"))}

def kappa(p):
    n = len(p); po = sum(a == b for a, b in p) / n
    ca, cb = Counter(a for a, _ in p), Counter(b for _, b in p)
    pe = sum(ca[k] * cb[k] for k in ca) / n / n
    return n, sum(a == b for a, b in p), round(po, 3), round((po - pe) / (1 - pe), 3) if pe < 1 else 1.0

out = {}
order = lambda x: " or ".join(sorted(x.split(" or ")))
for f in ("scope", "outcome", "expected", "known", "kind"):
    ids = [i for i in A if f != "outcome" or A[i]["scope"] == B[i]["scope"] == "in"]
    g = order if f == "expected" else str
    n, same, share, k = kappa([(g(A[i][f]), g(B[i][f])) for i in ids])
    out[f] = {"tests": n, "same": same, "share": share, "kappa": k}
    if "-v" in sys.argv and f in ("scope", "outcome", "expected"):
        for i in ids:
            if g(A[i][f]) != g(B[i][f]): print(f, i, A[i]["study"], A[i]["test"], "| A", A[i][f], "| B", B[i][f], "|", B[i]["passage"][:110])
has = lambda r: r["expected"] not in ("NONE", "DIRECTION")
both = [i for i in A if has(A[i]) or has(B[i])]
out["label_found"] = {"by_either": len(both), "by_both": sum(has(A[i]) and has(B[i]) for i in both),
                      "same_label": sum(has(A[i]) and has(B[i]) and order(A[i]["expected"]) == order(B[i]["expected"]) for i in both)}
json.dump(out, open(P / "agreement_v0_96.json", "w"), indent=1)
print(json.dumps(out, indent=1))
