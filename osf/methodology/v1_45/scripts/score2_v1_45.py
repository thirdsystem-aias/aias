#!/usr/bin/env python3
"""score2_v1_45.py -- second scorer, with other arithmetic: plain Python; every pair of questions with the chance that a draw holds both.
Shares no function with the first (paths and numbers come from the config). Compares itself with data/v145_verdicts.json."""
import json
import math
import sys
from itertools import product

import config_v1_45 as K

T975 = {13: 2.160369, 14: 2.144787, 15: 2.131450}


def table(coded, joins):
    join = {}
    for r in joins:                                          # printed without the ~ that the codes carry
        n = r["name"]
        join[r["category"], n if n[:1] == "~" else "~" + n] = r["brand"]
    said = {}
    for r in coded:
        if r["set"] not in ("grid", "claude", "openai", "google"):
            continue
        names = set()
        for b in filter(None, r["brands"].split("|")):
            b = join.get((r["category"], b), b)
            if b:
                names.add(b)
        said[r["category"], r["set"], r["question"], r["model"]] = names
    return said


def second_moment(rows, k):
    """E[(mean of a draw of k)^2] and E[mean] for one brand; rows are its shares by question."""
    n = len(rows)
    same, two = k / n, (k * (k - 1)) / (n * (n - 1))
    s = sum(a * b * (same if i == j else two) for (i, a), (j, b) in product(enumerate(rows), repeat=2))
    return s / k ** 2


def category(said, c):
    sets, brands = {}, set()
    for m in K.MODELS:
        if 10 * len([1 for k in said if k[0] == c and k[3] == m]) < 9 * 48:      # v0.80's rule: 90% of 48
            return None
    for s in K.SETS:
        qs = sorted({k[2] for k in said if k[0] == c and k[1] == s})
        qs = [q for q in qs if all((c, s, q, m) in said for m in K.MODELS)]
        if len(qs) < K.MIN_PER_SET:
            return None
        sets[s] = qs
        for q in qs:
            for m in K.MODELS:
                brands |= said[c, s, q, m]
    one = m12 = m6 = twice = kept = 0
    for b in sorted(brands):
        y = {s: [sum(b in said[c, s, q, m] for m in K.MODELS) / 3 for q in qs] for s, qs in sets.items()}
        mean = {s: sum(v) / len(v) for s, v in y.items()}
        if sum(mean.values()) / 4 < 0.10 - 1e-9:
            continue
        kept += 1
        for t in K.SETS:
            w, T = [s for s in K.SETS if s != t], mean[t]
            one += sum((mean[s] - T) ** 2 for s in w) / 3 / 4
            twice += sum(sum((a - mean[s]) ** 2 for a in y[s]) / (len(y[s]) - 1) / len(y[s]) / 2 for s in w) / 3 / 4
            for size in (3, 6):
                k = {s: len(y[s]) / size for s in w}                 # 4 of 12, or 2 of 12
                e2 = sum(second_moment(y[s], k[s]) for s in w)
                cross = sum(mean[a] * mean[d] for a in w for d in w if a != d)
                miss = (e2 + cross) / 9 - 2 * T * sum(mean[s] for s in w) / 3 + T * T
                if size == 3:
                    m12 += miss / 4
                else:
                    m6 += miss / 4
    return (one, m12, m6, twice, kept) if kept >= K.MIN_BRANDS and one > 0 else None


def verdict(x):
    n = len(x)
    if n < K.MIN_CATEGORIES:
        return None, None, None, "UNDETERMINED"
    a = sum(x) / n
    h = T975[n - 1] * math.sqrt(sum((v - a) ** 2 for v in x) / (n - 1) / n)
    return a, a - h, a + h, "CONFIRMED" if a - h > 0 else "FALSIFIED" if a + h < 0 else "UNDETERMINED"


def score(coded, joins):
    said, R = table(coded, joins), {}
    for c in K.CATEGORIES:
        r = category(said, c)
        if r:
            R[c] = r
    return {"H_Writers": verdict([(o - m - d) / o for o, m, _, d, _ in R.values()]), "same number of questions": verdict([(o - m) / o for o, m, _, _, _ in R.values()]),
            "half the questions": verdict([(o - m) / o for o, _, m, _, _ in R.values()])}


def same(first, second):
    return first["H_Writers"]["label"] == second["H_Writers"][3] and all((second[h][0] is None or all(abs(first[h][a] - second[h][i]) < 1e-5 for i, a in enumerate(("value", "low", "high")))) for h in second)


if __name__ == "__main__":
    import inputs_v1_45 as I
    import lock_v1_45 as L
    L.guard()
    if not (K.DATA / "v145_verdicts.json").exists():
        sys.exit("REFUSED: the first scorer hasn't run")
    first = json.loads((K.DATA / "v145_verdicts.json").read_text())
    I.K.TEST_REF = first["v0_80_commit"]
    _, coded, joins, _ = I.fetch()
    r = score(coded, joins)
    print(json.dumps({h: v if h == "H_Writers" else v[:3] for h, v in r.items()}, indent=1))
    ok = same(first, r)
    print("SAME" if ok else "DIFFERENT")
    sys.exit(not ok)
