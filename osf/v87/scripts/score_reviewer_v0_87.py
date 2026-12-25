#!/usr/bin/env python3
"""v0.87, the separate reviewer's scorer.

Written from section 4 of the registration alone, before any script of the
study was opened. It takes shares, so it can't read an answer by itself.

    score(world, cut=0.5, bar=0.10)
    world = {category: (S, types, in_test)}
    S[a, b, s] = share of the runs in which AI a names brand b in situation s

Readings chosen where the text leaves room:
  - rivals are the other brands of the type that are in the test
  - several rivals tied at the top: the mean of their lifts in the judge
  - "fame" is the mean share over all situations in the two finding AIs, and
    the "two nearest" are by absolute distance, all ties at the edge averaged in
"""
import numpy as np
from scipy import stats

EPS = 1e-9


def lift(S):
    n = S.shape[2]
    return S - (S.sum(axis=2, keepdims=True) - S) / (n - 1)


def finds(S, types, in_test, cut=0.5):
    """One row a find: judge, brand, situation, gap, own lift, lead on two like in fame."""
    L, out = lift(S), []
    types = np.asarray(types)
    ok = np.asarray(in_test).astype(bool)
    for j in range(3):
        two = [a for a in range(3) if a != j]
        M = L[two].mean(axis=0)
        fame = S[two].mean(axis=(0, 2))
        for b in np.where(ok)[0]:
            riv = [r for r in np.where(ok & (types == types[b]))[0] if r != b]
            if len(riv) < 2:
                continue
            riv = np.array(riv)
            d = np.abs(fame[riv] - fame[b])
            near = riv[d <= np.sort(d)[1] + EPS]
            for s in np.where(M[b] >= cut - EPS)[0]:
                top = riv[M[riv, s] >= M[riv, s].max() - EPS]
                own = L[j, b, s]
                out.append((j, b, s, own - L[j, top, s].mean(), own,
                            own - L[j, near, s].mean()))
    return out


def interval(v):
    v = np.asarray(v, float)
    m = v.mean()
    if len(v) < 2:
        return m, -np.inf, np.inf
    h = stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v))
    return m, m - h, m + h


def score(world, cut=0.5, bar=0.10, least=3, cats=8):
    per, n = {}, 0
    for c, (S, t, i) in world.items():
        f = finds(np.asarray(S, float), t, i, cut)
        n += len(f)
        if len(f) >= least:
            per[c] = np.array([x[3:] for x in f]).mean(axis=0)
    if not per:
        return dict(word="UNDETERMINED", finds=n, categories=0)
    A = np.array(list(per.values()))
    m, lo, hi = interval(A[:, 0])
    word = "UNDETERMINED"
    if len(per) >= cats:
        if lo >= bar - EPS:
            word = "OWNED"
        elif hi < bar - EPS:
            word = "NOT OWNED"
    return dict(word=word, finds=n, categories=len(per), mean=m, lo=lo, hi=hi,
                own=interval(A[:, 1]), like_fame=interval(A[:, 2]),
                per={c: v[0] for c, v in per.items()})


def two_labels(w1, w2, **k):
    a, b = score(w1, **k), score(w2, **k)
    return (a["word"] if a["word"] == b["word"] else "UNDETERMINED"), a, b
