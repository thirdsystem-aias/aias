"""Compare every verdict label and pass/fail flag across the four variants."""
import sys, csv, json
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import collect as K
KEYS = ("verdict", "selected", "passes_all", "/pass", "headline_cell", "downgrade", "nonsurvival", "label", "class", "fragile", "flag_ge", "gain_nonempty", "status", "make_or_break", "escalation_triggered", "seed_sensitive")
EXCL = ("/rule", "threshold", "note", "escalation_status", "escalation_path", "p_mc", "/reason")
rows, changed = [], []
for name in ("v17", "v18", "v37", "core", "v42"):
    S = K.SRC[name]
    for k in S["pub"]:
        if not any(t in k for t in KEYS) or any(t in k for t in EXCL):
            continue
        vals = [S[v].get(k) for v in K.VARS]
        if all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in vals):
            continue
        same = len({json.dumps(x) for x in vals}) == 1
        rows.append((name, k, vals, same))
        if not same: changed.append((name, k, vals))
with open(K.O + "/labels.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["source", "path", "published", "ties_only", "apostrophe_only", "combined", "same_in_all"])
    for n, k, v, s in rows: w.writerow([n, k] + [json.dumps(x) for x in v] + ["yes" if s else "NO"])
print("labels/flags compared:", len(rows), " differing:", len(changed))
for c in changed: print(c)
