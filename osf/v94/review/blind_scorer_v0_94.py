"""v0.94: a scorer written from the registration text alone, sections 3 to 5, before any script of the study was opened.

Input: {(category, set, question, ai): iterable of brands, or None when there is no answer}. An empty list is an
answer that names nobody. Exact fractions, no numpy, no random draw. Points are in [0, 100] as fractions of 1 here.
"""
from fractions import Fraction as F
from itertools import combinations
import math

FIND, BAR, MIN_FINDS, MIN_CATS, MIN_Q = F(1, 5), F(1, 10), 3, 8, 10
T975 = {7: 2.364624, 8: 2.306004, 9: 2.262157, 10: 2.228139, 11: 2.200985, 12: 2.178813, 13: 2.160369, 14: 2.144787, 15: 2.131450}


def score(codes, ais, sets):
    ais, sets = sorted(ais), sorted(sets)
    assert len(ais) == 3 and len(sets) == 4
    cats = sorted({k[0] for k in codes})
    fig, left_out, finds_all = {}, {}, []
    for c in cats:
        share, qn = {}, {}
        for s in sets:
            qs = sorted({k[2] for k in codes if k[0] == c and k[1] == s})
            qs = [q for q in qs if all(codes.get((c, s, q, a)) is not None for a in ais)]
            qn[s] = len(qs)
            for a in ais:
                for q in qs:
                    for b in set(codes[(c, s, q, a)]):
                        share[(s, a, b)] = share.get((s, a, b), F(0)) + F(1, len(qs))
        if min(qn.values()) < MIN_Q:
            left_out[c] = "questions"
            continue
        brands = sorted({k[2] for k in share})

        def lead(group, a, b):
            m = {x: sum(share.get((s, x, b), F(0)) for s in group) / len(group) for x in ais}
            return m[a] - max(m[x] for x in ais if x != a)

        kept = []
        for g in combinations(sets, 2):
            h = [s for s in sets if s not in g]
            for a in ais:
                for b in brands:
                    if lead(g, a, b) >= FIND:
                        kept.append(lead(h, a, b))
                        finds_all.append((c, g, a, b, kept[-1]))
        if len(kept) < MIN_FINDS:
            left_out[c] = "finds"
            continue
        fig[c] = sum(kept) / len(kept)
    n = len(fig)
    out = {"n": n, "figures": fig, "left_out": left_out, "finds": len(finds_all), "mean": None, "low": None, "high": None}
    if n:
        out["mean"] = float(sum(fig.values()) / n)
    if n >= 2 and n - 1 in T975:
        m = sum(fig.values()) / n
        sd = math.sqrt(sum((x - m) ** 2 for x in fig.values()) / (n - 1))
        half = T975[n - 1] * sd / math.sqrt(n)
        out["low"], out["high"] = float(m) - half, float(m) + half
    if n < MIN_CATS:
        out["word"] = "CAN'T TELL"
    elif out["low"] >= float(BAR) - 1e-9:
        out["word"] = "THEY REPEAT"
    elif out["high"] < float(BAR) - 1e-9:
        out["word"] = "THEY DON'T REPEAT"
    else:
        out["word"] = "CAN'T TELL"
    return out, finds_all
