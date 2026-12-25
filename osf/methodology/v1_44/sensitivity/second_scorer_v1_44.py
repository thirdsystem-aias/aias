#!/usr/bin/env python3
"""second_scorer_v1_44.py -- the three tests of v1.44, worked out a second time from the registration's text (sections 3 and 4).

Its first version was written before its author had read the maths of the locked scorer. It imports nothing from the study's scripts.
Where the text leaves a choice open, the line is marked OPEN. Four choices were then changed to the locked scorer's (ALIGNED), because
the text doesn't settle them. SECOND_SCORER.md lists them and what they change. With BLIND=1 in the environment the first version's choices run.

  second_scorer_v1_44.py CODED.csv PREREG_DIR                  prints its own result as JSON
  second_scorer_v1_44.py CODED.csv PREREG_DIR VERDICTS.json    compares it with the locked scorer's; exit 1 if anything differs
"""
import csv
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

CATS = ("v0.20", "v0.21", "v0.23")
OLD = [("claude-opus-4-5",), ("gpt-4o", "gpt-4o-mini"), ("gemini-2.5-flash-lite",)]
NEW = [("claude-fable-5-2",), ("gpt-6-astra",), ("gemini-4-carbon",)]
VENDORS = ("Anthropic", "OpenAI", "Google")
Z = 1.959964
BLIND = os.environ.get("BLIND") == "1"


def rows_of(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def shares(rows, units):
    """{category: {question: {model: vector of naming shares over the category's brands}}}"""
    got = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    for r in rows:
        if r["category"] in units:
            names = set(filter(None, r["named"].split("|")))
            got[r["category"]][r["question"]][r["model"]].append([u in names for u in units[r["category"]]])
    return {c: {q: {m: np.mean(v, axis=0) for m, v in ms.items()} for q, ms in qs.items()} for c, qs in got.items()}


def matrix(sh, seats_old, seats_new, keep=(0, 1, 2)):
    """Older and newest rates, brand by question, over the questions that every seat answered."""
    qs = sorted(q for q, ms in sh.items() if all(m in ms for m in seats_old + seats_new))
    side = lambda seats: np.array([np.mean([sh[q][seats[k]] for k in keep], axis=0) for q in qs]).T.reshape(-1, len(qs))
    return qs, side(seats_old), side(seats_new)


def left_over(M):
    return M - M.mean(1, keepdims=True) - M.mean(0, keepdims=True) + M.mean()


def center(v, cat):
    v = v.astype(float).copy()
    for c in np.unique(cat):
        v[cat == c] -= v[cat == c].mean()
    return v


def corr(x, y, cat):
    a, b = center(x, cat), center(y, cat)
    d = np.sqrt((a @ a) * (b @ b))
    return float(a @ b / d) if d > 1e-15 else float("nan")


def fisher(r):
    return np.arctanh(np.clip(r, -0.999, 0.999))


def gain(x, y, cat):
    """How much smaller the average miss is with the brand's own jump than with the category's mean jump."""
    mean = x - center(x, cat)
    miss = np.abs(y - mean).mean()
    return float(1 - np.abs(y - x).mean() / miss) if miss > 1e-15 else float("nan")


def reliability(blocks, size):
    t = e = 0.0
    for J in blocks:
        n, q = J.shape
        if n < 2 or q < 2:
            return float("nan")
        ec = (left_over(J) ** 2).sum() / ((n - 1) * (q - 1))
        w = 1 if BLIND else n - 1                                     # ALIGNED 1: categories are added up weighted by their brands (less one)
        t, e = t + w * (J.mean(1).var(ddof=1) - ec / q), e + w * ec
    d = t + e / size
    return float(t / d) if abs(d) > 1e-15 else float("nan")


def jack(vals):
    v = np.array(vals, float)
    return float((len(v) - 1) / len(v) * ((v - v.mean()) ** 2).sum())


def by_category(vals, cat):
    """ALIGNED 4: the brands of each category are a jackknife of their own, like its questions; the first version had one for all brands."""
    v = np.array(vals, float)
    return jack(v) if BLIND else sum(jack(v[cat == c]) for c in np.unique(cat))


def slopes_corr(x, y, cat):
    """How Fisher's z moves with a brand's mean jump on either side."""
    a, b = center(x, cat), center(y, cat)
    sa, sb, r = a @ a, b @ b, corr(x, y, cat)
    k = 1 / (1 - r * r)
    return k * (b / np.sqrt(sa * sb) - r * a / sa), k * (a / np.sqrt(sa * sb) - r * b / sb)


def slopes_gain(x, y, cat):
    n, mean = len(x), x - center(x, cat)
    s1, s2 = np.sign(np.round(y - x, 12)), np.sign(np.round(y - mean, 12))
    A, B = np.abs(y - x).mean(), np.abs(y - mean).mean()
    dBx = np.array([-s2[cat == c].sum() / (n * (cat == c).sum()) for c in cat])
    return s1 / n / B + A * dBx / B ** 2, -s1 / n / B + A * s2 / n / B ** 2


def interval(f, slopes, six, bank, cat, z=False):
    """Section 4: V = V_brands + max(0, V_questions - V_cells)."""
    T = fisher if z else (lambda v: v)
    x, y = (np.concatenate([J.mean(1) for J in S]) for S in (six, bank))
    n = len(x)
    vb = by_category([T(f(np.delete(x, i), np.delete(y, i), np.delete(cat, i))) for i in range(n)], cat)
    gx, gy = slopes(x, y, cat)
    vq = vc = 0.0
    for S, g, first in ((six, gx, True), (bank, gy, False)):
        at = 0
        for k, J in enumerate(S):                                     # OPEN: questions belong to a category, so each category's set is its own jackknife
            m, q = J.shape
            out = []
            for d in range(q):
                T2 = [np.delete(J, d, 1) if j == k else S[j] for j in range(len(S))]
                v = np.concatenate([M.mean(1) for M in T2])
                out.append(T(f(v, y, cat) if first else f(x, v, cat)))
            vq += jack(out)
            vc += float(((g[at:at + m, None] * left_over(J)) ** 2).sum() / (q * (q - 1)))
            at += m
    half = Z * np.sqrt(vb + max(0.0, vq - vc))
    mid = T(f(x, y, cat))
    return tuple(float(v) for v in ((np.tanh(mid - half), np.tanh(mid + half)) if z else (mid - half, mid + half)))


def without_curve(v, rate, cat):
    out = np.zeros(len(v))
    for c in np.unique(cat):
        k = cat == c
        X = np.vander(rate[k] - rate[k].mean(), 4)
        out[k] = v[k] - X @ np.linalg.lstsq(X, v[k], rcond=None)[0]
    return out


def score(coded, six, brands):
    units = {c: [b["unit"] for b in brands if b["category"] == c] for c in CATS}
    coded = [r for r in coded if r["category"] in CATS]
    bank, day = [r for r in coded if "-bank-" in r["question"]], [r for r in coded if "-six-" in r["question"]]
    res = {"seats": {}, "H_Same_Jump": {}, "H_Bridge_24": {}, "H_Old_Bridge_Helps": {}}

    # section 4.5: 90% of the answers to the 24, over the first two repeats of the older models (runs 1 and 2) and the only one of the newest
    def full(m, old):
        return len({(r["question"], r["run"]) for r in bank if r["model"] == m and int(r["run"]) in ((1, 2) if old else (1,))}) >= 0.9 * 72 * (2 if old else 1)
    so = [next((m for m in s if full(m, True)), None) for s in OLD]
    sn = [next((m for m in s if full(m, False)), None) for s in NEW]
    res["seats"] = {"older": so, "newest": sn}

    def nothing(why):
        for h in ("H_Same_Jump", "H_Bridge_24", "H_Old_Bridge_Helps"):
            res[h] = {"verdict": "UNDETERMINED", "reason": why}
        return res
    if None in so + sn:
        return nothing("an empty seat")
    six_old = ["claude-opus-4-5", "gpt-4o", "gemini-2.5-flash-lite"]    # OPEN: December's OpenAI seat stays GPT-4o when the stand-in sits on the day
    if any(r["model"] == so[1] for r in six):
        six_old = so
    B, S, D = shares(bank, units), shares(six, units), shares(day, units)

    def build(keep=(0, 1, 2)):
        o = {}
        for c in CATS:
            qb, ob, nb = matrix(B.get(c, {}), so, sn, keep)
            qs, os_, ns = matrix(S[c], six_old, sn, keep)
            o[c] = dict(qb=qb, ob=ob, nb=nb, qs=qs, os=os_, ns=ns)
        return o
    M = build()
    res["questions"] = {c: len(M[c]["qb"]) for c in CATS}
    if min(res["questions"].values()) < 20:
        return nothing("a category with fewer than 20 usable questions")
    seen = {c: (np.hstack([M[c][k] for k in ("ob", "nb", "os", "ns")]) > 0).any(1) for c in CATS}   # OPEN: "the six" are December's; the seats' models count
    n = int(sum(v.sum() for v in seen.values()))
    res["brands"] = n
    if n < 40:
        return nothing("fewer than 40 brands")

    def sides(M, cats=CATS):
        k = [seen[c] for c in cats]
        g = lambda a, b=None: [(M[c][a] - (M[c][b] if b else 0))[s] for c, s in zip(cats, k)]
        return g("ns", "os"), g("nb", "ob"), g("os"), g("ob"), np.repeat(np.arange(len(cats)), [int(s.sum()) for s in k])
    J6, J24, O6, O24, cat = sides(M)
    flat = lambda S_: np.concatenate([a.mean(1) for a in S_])
    x, y = flat(J6), flat(J24)

    r = corr(x, y, cat)
    lo, hi = interval(corr, slopes_corr, J6, J24, cat, z=True)
    checks = {}
    for c in CATS:
        a, b, _, _, k = sides(M, [d for d in CATS if d != c])
        checks[f"without {c}"] = corr(flat(a), flat(b), k)
    for i, v in enumerate(VENDORS):
        a, b, _, _, k = sides(build([j for j in range(3) if j != i]))
        checks[f"without {v}"] = corr(flat(a), flat(b), k)
    checks["after the curve"] = corr(without_curve(x, flat(O6), cat), without_curve(y, flat(O24), cat), cat)   # OPEN: each side's own older rate
    a, b = center(x, cat), center(y, cat)
    checks["size"] = float(a @ b / (a @ a)) if a @ a > 1e-15 else float("nan")

    # December's jumps on the six with those of the day, over the questions every seat answered on the day
    dx, dy, enough = [], [], True
    for c in CATS:
        q, od, nd = matrix(D.get(c, {}), so, sn)
        enough &= len(q) >= 5
        if not q:
            continue
        at = [M[c]["qs"].index(v) for v in (q if BLIND else M[c]["qs"])]
        dx.append((M[c]["ns"] - M[c]["os"])[seen[c]][:, at].mean(1))    # ALIGNED 3: December over all six, even if the day has five
        dy.append((nd - od)[seen[c]].mean(1))
    same = corr(np.concatenate(dx), np.concatenate(dy), cat) if len(dx) == 3 and (enough or BLIND) else float("nan")
    date_ok = bool(enough and same >= 0.70)
    good, low = bool(r >= 0.50 and lo > 0.30), bool(r < 0.30 and hi < 0.50)
    fails = [k for k, v in checks.items() if not v >= 0.50]             # the text: "every check below at 0.50 or more", the size among them
    v = "CONFIRMED" if good and not fails else "FALSIFIED" if low and date_ok else "UNDETERMINED"
    note = "curve" if good and fails == ["after the curve"] else "date" if low and not date_ok else None
    res["H_Same_Jump"] = {"verdict": v, "estimate": r, "low": lo, "high": hi, "checks": checks, "failed": fails, "six_on_the_day": same, "note": note}

    rel = reliability(J24, 24)
    scale = (lambda v: v) if BLIND else fisher                          # ALIGNED 2: the bridge's interval is made on Fisher's scale too
    pos = [(k, i) for k, J in enumerate(J24) for i in range(len(J))]
    vb = by_category([scale(reliability([np.delete(J, i, 0) if j == k else J for j, J in enumerate(J24)], 24)) for k, i in pos], cat)
    vq = sum(jack([scale(reliability([np.delete(J, d, 1) if j == k else J for j, J in enumerate(J24)], 24)) for d in range(J24[k].shape[1])]) for k in range(3))
    h = Z * np.sqrt(vb + vq)
    lo, hi = (float(rel - h), float(rel + h)) if BLIND else (float(np.tanh(scale(rel) - h)), float(np.tanh(scale(rel) + h)))
    res["H_Bridge_24"] = {"verdict": "CONFIRMED" if rel >= 0.70 and lo > 0.50 else "FALSIFIED" if hi < 0.70 else "UNDETERMINED", "estimate": rel, "low": lo, "high": hi}

    g = gain(x, y, cat)
    lo, hi = interval(gain, slopes_gain, J6, J24, cat)
    res["H_Old_Bridge_Helps"] = {"verdict": "CONFIRMED" if g >= 0.20 and lo > 0 else "FALSIFIED" if g < 0.10 and hi < 0.20 else "UNDETERMINED",
                                 "estimate": g, "low": lo, "high": hi}
    res["six_reliability"] = {str(q): reliability(J6, q) for q in (6, 12, 24)}
    return res


def run(coded, prereg):
    p = Path(prereg)
    return score(rows_of(coded), rows_of(p / "six_v1_44.csv"), rows_of(p / "brands_v1_44.csv"))


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    mine = run(*sys.argv[1:3])
    if len(sys.argv) == 3:
        print(json.dumps(mine, indent=1, ensure_ascii=False))
        sys.exit()
    from compare_scorers_v1_44 import compare                            # the locked file's key names, added after this scorer was written
    sys.exit(compare(mine, json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))))
