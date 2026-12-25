"""own_v0_87.py -- the statistics and the verdict of v0.87. Pure functions on naming rates; opens nothing.

A category is (rate, types, names): rate[model, brand, situation] is the share of the runs that name the brand; types[brand] is its type,
or None when the brand is out of the test.
"""
import numpy as np
from scipy import stats

import config_v0_87 as K

EPS = 1e-9


def lift(rate):
    """Named how often in this situation, less the same brand's average over its other situations, in the same AI."""
    s = rate.shape[2]
    return rate - (rate.sum(2, keepdims=True) - rate) / (s - 1)


def mates(types):
    out = {}
    for b, t in enumerate(types):
        m = [j for j, u in enumerate(types) if t is not None and u == t and j != b]
        if len(m) >= K.MIN_MATES:
            out[b] = np.array(m)
    return out


def finds(rate, types, cut=K.CUT, folds=None):
    """Two AIs find the holders, the third judges them. One row a find:
    judge, brand, situation, own lift, gap to the closest rival, gap to the two rivals nearest in fame, gap in plain naming to the most named rival."""
    L, M, rows = lift(rate), mates(types), []
    for h in range(rate.shape[0]):
        o = [m for m in range(rate.shape[0]) if m != h]
        A, F = L[o].mean(0), rate[o].mean(0)
        fame = F.mean(1)
        for b, m in M.items():
            away = np.abs(fame[m] - fame[b])
            alike = m[away <= np.sort(away)[1] + EPS]                    # the two nearest in fame; ties at the edge are averaged in
            for s in np.where(A[b] >= cut - EPS)[0]:
                near = m[A[m, s] >= A[m, s].max() - EPS]                    # the rival that the two finding AIs lift most; ties are averaged
                named = m[F[m, s] >= F[m, s].max() - EPS]
                rows.append((h, b, int(s), L[h, b, s], L[h, b, s] - L[h, near, s].mean(), L[h, b, s] - L[h, alike, s].mean(),
                             rate[h, b, s] - rate[h, named, s].mean()))
    return rows


COL = {"held": 3, "closest": 4, "alike": 5, "plain": 6}


def interval(v, level=K.LEVEL):
    v = np.asarray(v, float)
    n = len(v)
    if n < 2:
        return {"mean": float(v[0]) if n else None, "low": None, "high": None, "categories": n}
    h = stats.t.ppf(0.5 + level / 2, n - 1) * v.std(ddof=1) / n ** 0.5
    return {"mean": float(v.mean()), "low": float(v.mean() - h), "high": float(v.mean() + h), "categories": n}


def summary(cats, cut=K.CUT, judge=None, size=None):
    """cats: {name: (rate, types)} -> an interval over categories for each figure. A category with fewer than K.MIN_PICKS finds leaves."""
    per, n = {}, {}
    for c, (rate, types) in cats.items():
        big = {b: len(m) + 1 > K.SMALL_TYPE for b, m in mates(types).items()}
        r = [x for x in finds(rate, types, cut) if (judge is None or x[0] == judge) and (size is None or big[x[1]] == (size == "large"))]
        n[c] = len(r)
        if len(r) >= K.MIN_PICKS:
            per[c] = {k: float(np.mean([x[i] for x in r])) for k, i in COL.items()}
    return {"finds": n, "by_category": per, **{k: interval([p[k] for p in per.values()]) for k in COL}}


def side(iv):
    """One reading of one interval against the bar. The three words exclude one another."""
    if iv["low"] is None or iv["categories"] < K.MIN_CATEGORIES:
        return "UNDETERMINED"
    return "LIFTED ALONE" if iv["low"] >= K.BAR - EPS else "NOT LIFTED ALONE" if iv["high"] < K.BAR - EPS else "UNDETERMINED"


def verdict(first, second=None):
    """first and second: summaries with the two blind sets of types. Both have to give the same word when a second set was locked."""
    a = side(first["closest"])
    if second is not None and side(second["closest"]) != a:
        return "UNDETERMINED"
    return a


def ahead(s):
    """Only read after LIFTED ALONE: is the brand also named more there than the rival that is named most? Without it nobody may write "own"."""
    p = s["plain"]
    if p["low"] is None:
        return "can't be told"
    return "named more than any rival there" if p["low"] > EPS else "a rival is named there more often" if p["high"] < -EPS else "can't be told"


def too_famous(cats):
    """Brands in the test that can't be picked: named in more than half of the situations on average, so no situation can lift them by 50 points."""
    return sum(int(rate[:, b].mean() > 1 - K.CUT) for rate, types in cats.values() for b in mates(types))


def reading(s):
    """Only read after NOT LIFTED ALONE: where the lift goes when it isn't one brand's."""
    h, a = s["held"], s["alike"]
    if h["low"] is None:
        return "can't be told"
    if h["high"] < K.BAR - EPS:
        return "the links don't carry over to a third AI"
    return "a few brands of the type share it" if a["low"] >= K.BAR - EPS else "brands of the type and of like fame have it too" if a["high"] < K.BAR - EPS else "can't be told"


def owners(rate, types):
    """Brands that hold a situation in every one of the three AIs, 25 points or more above each rival of the type in each AI on average."""
    L, out = lift(rate), []
    for b, m in mates(types).items():
        for s in range(rate.shape[2]):
            if (L[:, b, s] >= K.CUT - EPS).all() and L[:, b, s].mean() - L[:, m, s].mean(0).max() >= 0.25 - EPS:
                out.append((b, s))
    return out


def shuffled(rate, rng):
    """Every brand's situations in a new order, in each AI apart. No situation means the same thing in two AIs any more."""
    m, b, s = rate.shape
    return np.take_along_axis(rate, rng.random((m, b, s)).argsort(2), 2)
