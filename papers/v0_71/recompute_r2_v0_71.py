#!/usr/bin/env python3
"""The reviewer's v0.71 figures, computed again from the committed answers with code of its own (nothing imported from the study).
Post hoc, no verdict. Usage: recompute_71.py REPO OUT.json"""
import csv, io, json, re, subprocess, sys
from collections import Counter, defaultdict
import numpy as np

REPO, OUT = sys.argv[1:3]
REF = "dabd3197"
show = lambda p: subprocess.run(["git", "-C", REPO, "show", f"{REF}:{p}"], capture_output=True, check=True).stdout.decode("utf-8")
tab = lambda p: list(csv.DictReader(io.StringIO(show(p))))
rows, pairs, leaders = tab("osf/v71/data/v71_coded.csv"), tab("osf/v71/prereg/pairs_v0_71.csv"), tab("osf/v71/prereg/leaders_v0_71.csv")
cities = tab("osf/v71/prereg/cities_v0_71.csv")
raw = [json.loads(x) for x in show("osf/v71/data/v71_raw.jsonl").splitlines()]
banks = [b["bank"] for b in tab("osf/v71/prereg/banks_v0_71.csv")]
P = {(r["bank"], int(r["city"])): r for r in pairs}
M = len(cities)
ans, named = Counter(), Counter()
for r in rows:
    if r["city"] != "":
        ans[int(r["city"])] += 1
        for c in set(r["codes"].split("|")):
            named[c, int(r["city"])] += 1
clash = lambda b, j: P[b, j]["name_clash"] == "1"
office = lambda b, j: int(P[b, j]["offices"]) > 0 and not clash(b, j)
share = lambda b, j: float(P[b, j]["share"])
rate = lambda b, j: 0.0 if clash(b, j) else named[b, j] / ans[j]
out = {"source": f"commit {REF}", "banks": len(banks), "cities": M, "answers_per_city": sorted(set(ans.values()))}

W, L, T = (np.zeros((len(banks), M, M)) for _ in range(3))
for i, b in enumerate(banks):
    js = [j for j in range(M) if office(b, j) and share(b, j) > 0]
    for j in js:
        for k in js:
            if share(b, j) >= 2 * share(b, k):
                d = rate(b, j) - rate(b, k)
                (W if d > 1e-9 else L if d < -1e-9 else T)[i, j, k] = 1


def stat(w, use):
    f = lambda A: np.einsum("ijk,j,k->i", A[use], w, w)
    g, x, t = f(W), f(L), f(T)
    a, b = g + x > 0, g + x + t > 0
    return (g[a] / (g + x)[a]).mean(), ((g + t / 2)[b] / (g + x + t)[b]).mean()


n_un, n_all = (W + L).sum((1, 2)), (W + L + T).sum((1, 2))
inn = n_un >= 10
rng = np.random.default_rng(349)
B = [np.bincount(rng.integers(0, M, M), minlength=M).astype(float) for _ in range(4000)]
ci = lambda v: [round(float(z), 4) for z in np.percentile(v, [2.5, 97.5])]
for nm, use in (("26 banks of H1", inn), ("all banks", n_all > 0), ("22 banks left out", ~inn & (n_all > 0))):
    e, bs = stat(np.ones(M), use), np.array([stat(w, use) for w in B])
    out[nm] = {"banks": int(use.sum()), "comparisons": int(n_all[use].sum()), "untied": int(n_un[use].sum()), "ties": int(T[use].sum()), "without_ties": round(float(e[0]), 4), "without_ties_ci": ci(bs[:, 0]), "ties_as_half": round(float(e[1]), 4), "ties_as_half_ci": ci(bs[:, 1])}
out["all comparisons pooled over the 48 banks, ties as half"] = round(float((W.sum() + T.sum() / 2) / n_all.sum()), 4)

never = [b for b in banks if not any(rate(b, j) > 0 for j in range(M) if office(b, j))]
out["never named in a city where they have an office"] = {"count": len(never), "banks": {b: {"cities": sum(office(b, j) for j in range(M)), "largest_share": round(max(share(b, j) for j in range(M) if office(b, j)), 4), "named_anywhere": sum(named[b, j] for j in range(M) if not clash(b, j))} for b in never}}
out["left out of H1"] = [b for i, b in enumerate(banks) if not inn[i]]
out["left out of H1 but named somewhere"] = [b for i, b in enumerate(banks) if not inn[i] and b not in never]

# names of panel banks with no office in the metropolitan area; names are counted once a line
away, panel = Counter(), 0
for r in rows:
    if r["city"] != "":
        for c in r["codes"].split("|"):
            if c in banks and not clash(c, int(r["city"])):
                panel += 1
                if P[c, int(r["city"])]["in_metro"] != "1":
                    away[r["question"], c] += 1
out["names with no office in the area"] = {"panel_names": panel, "away": sum(away.values()), "by": {f"{q}: {b}": n for (q, b), n in away.most_common()}}
# Capital One straight from the raw text, without the study's codes
place = {c["place"]: int(c["city"]) for c in cities}
hit = Counter()
for r in raw:
    if r["status"] != "ok" or not re.search(r"capital\s*one", r["text"], re.I):
        continue
    j = next((v for k, v in place.items() if f" {k}" in r["prompt"]), None)
    if j is not None:
        hit["account" if "checking" in r["prompt"] else "branch", "office" if P["Capital One", j]["in_metro"] == "1" else "no office"] += 1
out["Capital One in the raw text"] = {f"{a}, {b}": n for (a, b), n in hit.items()}

cc = [j for j in range(M) if office("Chase", j) and share("Chase", j) > 0]
out["Chase"] = {"cities": len(cc), "mean_adjusted_share": round(float(np.mean([share("Chase", j) for j in cc])), 4), "mean_naming": round(float(np.mean([rate("Chase", j) for j in cc])), 4), "answers_naming": sum(named["Chase", j] for j in cc), "answers": sum(ans[j] for j in cc)}
lead = {int(r["city"]): r for r in leaders}
top = under = 0
for j in range(M):
    d = {b: (share(b, j), rate(b, j)) for b in banks if office(b, j)}
    if j in lead:
        d[lead[j]["leader"]] = (float(lead[j]["leader_share"]), named[lead[j]["leader"], j] / ans[j])
    x = max(d, key=lambda b: d[b][0])
    top += d[x][1] >= max(v[1] for v in d.values()) - 1e-9
    under += d[x][1] < .5
out["largest bank of a city"] = {"most named or tied": top, "named in fewer than half": under, "cities": M}
out["cities with a leader"] = {"all": len(lead), "with a giant": sum(bool(r["giant"]) for r in leaders)}
bu = place["Buffalo, New York"]
out["Buffalo"] = {b: [named[b, bu], round(share(b, bu), 4)] for b in banks if named[b, bu]}
json.dump(out, open(OUT, "w"), indent=1)
print(json.dumps(out, indent=1))
