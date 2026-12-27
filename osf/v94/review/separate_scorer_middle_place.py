"""One more scorer for v0.94, v1.04, v1.45 and v1.47, before v0.80's first call. It was made from separate_scorer_best_place.py after that one had been compared with the locked scorers, and follows them where the texts leave something open. Brands that are level in one model's answers share the middle of the places they take (the locked scorer's reading, Entry 3).
A cleaned copy: only the file name and this note differ from the program whose sum is in Entry 3 of the log.
use: separate_scorer_middle_place.py FOLDER TRAITS   FOLDER is osf/v80/data of the branch v0.80, TRAITS is osf/methodology/v1_47/prereg/traits_v1_47.csv of the branch v1.47"""
import csv, json, sys
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
import numpy as np
from scipy.stats import t as T
AIS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
SETS = ["grid", "claude", "openai", "google"]


def load(d):
    rows = list(csv.DictReader(open(f"{d}/v80_coded.csv", encoding="utf-8")))
    try:
        J = {(r["category"], "~" + r["name"].lstrip("~")): r["brand"] for r in csv.DictReader(open(f"{d}/joins_v0_80.csv", encoding="utf-8"))}
    except FileNotFoundError:
        J = {}
    usable = json.load(open(f"{d}/v80_verdicts.json"))["usable_categories"]
    a, where = defaultdict(dict), {}
    for r in rows:
        if r["set"] in SETS:
            names = {J.get((r["category"], x), x) for x in r["brands"].split("|") if x} - {""}
            a[(r["category"], r["question"])][r["model"]] = names
            where[(r["category"], r["question"])] = r["set"]
    out = {c: {s: {} for s in SETS} for c in usable}
    for (c, q), m in a.items():
        if c in out and all(x in m for x in AIS):
            out[c][where[(c, q)]][q] = [m[x] for x in AIS]
    return out


def student(x):
    x = np.array([float(v) for v in x]); n = len(x)
    if n < 2:
        return (float(x.mean()) if n else None), None, None
    h = T.ppf(.975, n - 1) * x.std(ddof=1) / n ** .5
    return x.mean(), x.mean() - h, x.mean() + h


def splits():
    for g in combinations(SETS, 2):
        yield g, tuple(s for s in SETS if s not in g)


# ---------- v0.94
def v094(D):
    if len(D) < 14:
        return {"word": "NO RESULT"}
    out = {}
    for side in ("ahead", "behind"):
        cats, finds, placed = {}, 0, {}
        for c, S in D.items():
            if min(len(S[s]) for s in SETS) < 10:
                continue
            brands = sorted({b for s in SETS for q in S[s].values() for m in q for b in m})
            sh = {s: {(b, k): F(sum(b in q[k] for q in S[s].values()), len(S[s])) for b in brands for k in range(3)} for s in SETS}
            left, high = [], []
            for A, B in splits():
                p = {x: (sh[A[0]][x] + sh[A[1]][x]) / 2 for x in sh["grid"]}
                r = {x: (sh[B[0]][x] + sh[B[1]][x]) / 2 for x in sh["grid"]}
                def gap(z, b, k):
                    o = [z[(b, j)] for j in range(3) if j != k]
                    return z[(b, k)] - max(o) if side == "ahead" else min(o) - z[(b, k)]
                for b in brands:
                    for k in range(3):
                        if gap(p, b, k) >= F(1, 5):
                            left.append(gap(r, b, k))
                            pl = [sum(r[(x, j)] > r[(b, j)] for x in brands) + F(sum(r[(x, j)] == r[(b, j)] for x in brands) - 1, 2) for j in range(3)]
                            high.append(all(pl[k] < pl[j] for j in range(3) if j != k))
            if len(left) >= 3:
                cats[c] = sum(left) / len(left); placed[c] = F(sum(high), len(high)); finds += len(left)
        m, lo, hi = student(cats.values())
        w = "CAN'T TELL" if len(cats) < 8 else "THEY REPEAT" if lo >= .10 else "THEY DON'T REPEAT" if hi < .10 else "CAN'T TELL"
        out[side] = {"word": w, "mean": m, "low": lo, "high": hi, "categories": len(cats), "finds": finds, "by": {c: float(v) for c, v in cats.items()}}
        if side == "ahead":
            f = student(placed.values()); out["favorite"] = bool(w == "THEY REPEAT" and f[1] > .5); out["placed"] = f
    return out


# ---------- v1.04
def v104(D):
    if len(D) < 14:
        return {"word": "NO RESULT"}
    alpha = lambda b: (b.startswith("~"), b)
    figs, figs2 = {}, {}
    for c, S in D.items():
        if min(len(S[s]) for s in SETS) < 10:
            continue
        one, two = [], []
        for A, B in splits():
            fa = [(k, q[k]) for s in A for q in S[s].values() for k in range(3)]
            fb = [(k, q[k]) for s in B for q in S[s].values() for k in range(3)]
            n1 = defaultdict(int); by = defaultdict(int); tot = [sum(k == j for k, _ in fa) for j in range(3)]
            for k, m in fa:
                for b in m:
                    n1[b] += 1; by[(b, k)] += 1
            for a in sorted(n1):
                out_a, out_b = [(k, m) for k, m in fa if a not in m], [m for _, m in fb if a not in m]
                if 10 * n1[a] < len(fa) or len(out_a) < 12 or len(out_b) < 12:
                    continue
                own = defaultdict(int)
                for _, m in out_a:
                    for b in m:
                        own[b] += 1
                gone = [sum(k == j for k, _ in out_a) for j in range(3)]
                others = [b for b in n1 if b != a]
                mixd = {b: sum(F(by[(b, j)] * gone[j], tot[j]) for j in range(3)) for b in others}
                for rival, box in ((n1, one), (mixd, two)):
                    top = lambda x, y: [b for b in sorted(others, key=lambda b: (-x[b], -y[b], alpha(b)))[:3] if x[b] > 0]
                    L, R = top(own, rival), top(rival, own)
                    o, r = [b for b in L if b not in R], [b for b in R if b not in L]
                    if o and r:
                        cnt = {b: sum(b in m for m in out_b) for b in o + r}
                        box.append(F(sum(cnt[x] - cnt[y] for x in o for y in r), len(o) * len(r) * len(out_b)))
        if len(one) >= 3: figs[c] = sum(one) / len(one)
        if len(two) >= 3: figs2[c] = sum(two) / len(two)
    m, lo, hi = student(figs.values())
    w = "CAN'T TELL" if len(figs) < 8 or not (lo > 0 or hi < 0) else "YOUR LIST TELLS MORE" if lo > 0 else "THE LEADERBOARD TELLS MORE"
    s = student(figs2.values()); yes = w == "YOUR LIST TELLS MORE"
    return {"word": w, "mean": m, "low": lo, "high": hi, "categories": len(figs), "by_little": bool(yes and m < .05), "only_which_ai": bool(yes and not (s[1] is not None and s[1] > 0)), "second_rival": s, "by": {c: float(v) for c, v in figs.items()}}


# ---------- v1.45
def v145(D):
    P, same, half = {}, {}, {}
    for c, S in D.items():
        if min(len(S[s]) for s in SETS) < 8:
            continue
        brands = {b for s in SETS for q in S[s].values() for m in q for b in m}
        M, V, N = {}, {}, {s: len(S[s]) for s in SETS}
        for b in brands:
            for s in SETS:
                x = [F(sum(b in m for m in q), 3) for q in S[s].values()]
                M[(b, s)] = sum(x) / N[s]; V[(b, s)] = sum((i - M[(b, s)]) ** 2 for i in x) / (N[s] - 1)
        keep = [b for b in brands if sum(M[(b, s)] for s in SETS) / 4 >= F(1, 10)]
        if len(keep) < 4:
            continue
        o = x12 = x6 = d = F(0)
        for b in keep:
            for s in SETS:
                R = [z for z in SETS if z != s]; t = M[(b, s)]; mean = sum(M[(b, z)] for z in R) / 3
                o += sum((M[(b, z)] - t) ** 2 for z in R) / 3
                x12 += (mean - t) ** 2 + sum(V[(b, z)] * (F(3, N[z]) - F(1, N[z])) for z in R) / 9
                x6 += (mean - t) ** 2 + sum(V[(b, z)] * (F(6, N[z]) - F(1, N[z])) for z in R) / 9
                d += sum(V[(b, z)] / (2 * N[z]) for z in R) / 3
        if not o:
            continue
        P[c] = (o - x12 - d) / o if o else F(0); same[c] = (o - x12) / o if o else F(0); half[c] = (o - x6) / o if o else F(0)
    m, lo, hi = student(P.values())
    w = "UNDETERMINED" if len(P) < 14 or not (lo > 0 or hi < 0) else "CONFIRMED" if lo > 0 else "FALSIFIED"
    return {"label": w, "mean": m, "low": lo, "high": hi, "categories": len(P), "same": student(same.values()), "half": student(half.values()), "by": {c: float(v) for c, v in P.items()}}


# ---------- v1.47
def v147(D, traits):
    if len(D) < 14:
        return {"label": "NO RESULT"}
    TR = {r["question"]: r for r in csv.DictReader(open(traits, encoding="utf-8"))}
    six = ["low_price", "pay_more", "trusted_name", "any_state", "unlike_others", "sixty_plus"]
    miss, inside = {}, {}
    for c, S in D.items():
        ours, theirs = {**S["grid"], **S["claude"]}, {**S["openai"], **S["google"]}
        if len(ours) < 20:
            continue
        val = lambda q, b: sum(b in m for m in q) / 3
        brands = sorted({b for q in ours.values() for m in q for b in m})
        judged = [b for b in brands if round(np.mean([val(q, b) for q in ours.values()]), 9) >= .1]
        G = []
        for price in ("low_price", "pay_more"):
            a, z = [q for q in ours if TR[q][price] == "1"], [q for q in theirs if TR[q][price] == "1"]
            if len(a) >= 3 and len(z) >= 3:
                G.append((a, z))
        if not G or not judged:
            continue
        X = np.array([[1] + [int(TR[q][k]) for k in six] for q in ours], float)
        H = np.linalg.solve(X.T @ X + np.diag([0] + [1] * 6), X.T)
        avg = {b: np.mean([val(q, b) for q in ours.values()]) for b in judged}; cat = np.mean(list(avg.values()))
        rows, ins = [], []
        for a, z in G:
            Z = np.array([[1] + [int(TR[q][k]) for k in six] for q in z], float); e = []
            for b in judged:
                seen, fig = np.mean([val(theirs[q], b) for q in z]), np.mean([val(ours[q], b) for q in a])
                mod = np.clip(Z @ (H @ np.array([val(q, b) for q in ours.values()])), 0, 1).mean()
                e.append([abs(x - seen) for x in (fig, avg[b], cat, mod)])
                p = min(max(fig, .1), .9); ins.append(abs(fig - seen) <= .96 * (p * (1 - p)) ** .5 + 1e-12)
            rows.append(np.mean(e, axis=0))
        miss[c], inside[c] = np.mean(rows, axis=0), np.mean(ins)
    n = len(miss)
    if n < 12:
        return {"label": "UNDETERMINED", "model": "UNDETERMINED", "margin": "UNDETERMINED", "categories": n}
    E = np.array(list(miss.values()))
    def cut(i, j):
        f = lambda e: 1 - e[:, i].sum() / e[:, j].sum() if e[:, j].sum() > 0 else 0.
        x = np.array([f(np.delete(E, k, 0)) for k in range(n)]); h = T.ppf(.975, n - 1) * ((n - 1) / n * ((x - x.mean()) ** 2).sum()) ** .5
        return f(E), f(E) - h, f(E) + h
    a, b, m, g = cut(0, 1), cut(0, 2), cut(3, 0), student(inside.values())
    lab = lambda lo, hi, bar: "CONFIRMED" if lo > bar else "FALSIFIED" if hi < bar else "UNDETERMINED"
    return {"label": "CONFIRMED" if a[1] > .1 and b[1] > 0 else "FALSIFIED" if a[2] < .1 or b[2] < 0 else "UNDETERMINED", "model": lab(m[1], m[2], 0), "margin": lab(g[1], g[2], .8),
            "categories": n, "cut_average": a, "cut_category": b, "cut_model": m, "inside": g}


if __name__ == "__main__":
    D = load(sys.argv[1])
    print(json.dumps({"v0.94": v094(D), "v1.04": v104(D), "v1.45": v145(D), "v1.47": v147(D, sys.argv[2])}, indent=1, default=float))
