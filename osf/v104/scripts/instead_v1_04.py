"""instead_v1_04.py -- the arithmetic of v1.04. Opens no file and draws nothing at random.

y      array brand x question x AI, 1 if the answer names the brand
sets   array question -> 0 to 3, who wrote it
own list      the three other brands named most in the answers that leave the brand out
leaderboard   the three other brands named most in all the answers
A swap is a pair of names: one that is only on the own list, one that is only on the leaderboard. The own list wins it if its name comes up in more
of the answers of the other half that leave the brand out; as many is half a win. The main figure is the distance between the two, in points.
"""
from itertools import combinations

import numpy as np
from scipy.stats import t as student

import config_v1_04 as K

EPS = 1e-9
SPLITS = [(a, tuple(x for x in range(4) if x not in a)) for a in combinations(range(4), 2)]     # six: two sets find, the two others test


def first(main, other, n):
    """The n highest by main; level ones by the other list's figure, then by the order of the names (the brands stand in alphabetical order).
    A name that none of the answers behind the list holds isn't on it, so a list can be shorter than n."""
    return [int(i) for i in np.lexsort((np.arange(len(main)), -np.round(other, 9), -np.round(main, 9))) if main[i] > EPS][:n]


def won(own, rival, there):
    """Averages over the swaps of one brand, or None if the two lists hold the same names: share won, and points between the two names."""
    a, b = [i for i in own if i not in rival], [i for i in rival if i not in own]
    if not a:
        return None, None
    d = np.array([there[i] - there[j] for i in a for j in b])
    return float(np.mean((d > EPS) + 0.5 * (np.abs(d) <= EPS))), float(d.mean())


def in_five(names, there):
    """Share of the names that fewer than five others beat"""
    return float(np.mean([(there > there[i] + EPS).sum() < 5 for i in names])) if names else None


def cases(y, sets, n=K.LENGTH):
    """One dict a brand and split that can be looked at"""
    out = []
    if not y.size:
        return out
    for k, (a, b) in enumerate(SPLITS):
        here, away = y[:, np.isin(sets, a)], y[:, np.isin(sets, b)]
        ai = np.tile(np.arange(y.shape[2]), here.shape[1])
        here, away = here.reshape(len(y), -1), away.reshape(len(y), -1)
        each = np.stack([here[:, ai == m].mean(axis=1) for m in range(y.shape[2])], axis=1)
        for i in np.flatnonzero(here.mean(axis=1) >= K.FROM - EPS):
            out_here, out_away = here[i] == 0, away[i] == 0
            if out_here.sum() < K.LEFT_OUT or out_away.sum() < K.LEFT_OUT:
                continue
            absent, board, there = here[:, out_here].mean(axis=1), here.mean(axis=1), away[:, out_away].mean(axis=1)
            weight = np.array([(ai[out_here] == m).mean() for m in range(y.shape[2])])
            mix = each @ weight                                             # each AI's own leaderboard, counted as often as that AI leaves the brand out
            for v in (absent, board, mix, there):
                v[i] = -1
            own, rival = first(absent, board, n), first(board, absent, n)
            w, d = won(own, rival, there)
            out.append({"brand": int(i), "split": k, "own": own, "board": rival, "won": w, "points": d, "differ": float(d is not None), "points_against_ai_mix": won(first(absent, mix, n), first(mix, absent, n), there)[1],
                        "own_in_five": in_five(own, there), "board_in_five": in_five(rival, there)})
    return out


def interval(v):
    v = np.asarray(v, float)
    if len(v) < 2:
        return (float(v.mean()) if len(v) else None), None, None
    h = student.ppf(0.5 + K.LEVEL / 2, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v))
    return float(v.mean()), float(v.mean() - h), float(v.mean() + h)


def word(lo, hi, n):
    if n < K.MIN_CATEGORIES or lo is None:
        return "CAN'T TELL"
    return "YOUR LIST TELLS MORE" if lo > K.BAR + EPS else "THE LEADERBOARD TELLS MORE" if hi < K.BAR - EPS else "CAN'T TELL"


def by_category(Z, key="points"):
    """Average of a figure over a category's cases that have one; a category with fewer than three leaves"""
    v = {c: [x[key] for x in z if x[key] is not None] for c, z in Z.items()}
    return {c: float(np.mean(x)) for c, x in v.items() if len(x) >= K.MIN_CASES}


def study(Y):
    """Y: {category: (y, sets)} -> the main figure with its word, and the cases"""
    Z = {c: cases(*v) for c, v in Y.items()}
    by = by_category(Z)
    m, lo, hi = interval(list(by.values()))
    w, mix = word(lo, hi, len(by)), interval(list(by_category(Z, "points_against_ai_mix").values()))[1]
    only = w == "YOUR LIST TELLS MORE" and (mix is None or mix <= EPS)          # no clear lead over each AI's own leaders: the yes is a difference between the AIs
    return {"points": m, "low": lo, "high": hi, "categories": len(by), "by_category": by, "word": w, "only_which_ai": bool(only)}, Z
