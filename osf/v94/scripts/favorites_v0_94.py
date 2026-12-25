"""favorites_v0_94.py -- the arithmetic of v0.94. Opens no file and draws nothing at random.

y      array brand x question x AI, 1 if the answer names the brand
sets   array question -> 0 to 3, who wrote it
lead   the AI's share of answers that name the brand, less the higher share of the two other AIs
behind the lower share of the two others, less the AI's share
place  the brand's place in one AI's own order: 1 + the brands named more often + half of the others named as often
"""
from itertools import combinations

import numpy as np
from scipy.stats import rankdata, t as student

import config_v0_94 as K

EPS = 1e-9
SPLITS = [(a, tuple(x for x in range(4) if x not in a)) for a in combinations(range(4), 2)]     # six: two sets find, the two others test


def share(y, sets, use):
    """Brand x AI. The two or four sets count alike, whatever the number of answered questions."""
    return np.mean([y[:, sets == a].mean(axis=1) for a in use], axis=0)


def lead(p):
    return np.stack([p[:, m] - np.delete(p, m, axis=1).max(axis=1) for m in range(p.shape[1])], axis=1)


def behind(p):
    return np.stack([np.delete(p, m, axis=1).min(axis=1) - p[:, m] for m in range(p.shape[1])], axis=1)


def ahead_in_order(p):
    """1 where the AI places the brand higher in its own order than both others do in theirs. An AI that keeps to famous names has the same order as the
    others and a steeper one, so it passes this no more often than by luck, about one time in three."""
    place = np.stack([rankdata(-np.round(p[:, m], 9)) for m in range(p.shape[1])], axis=1)
    return np.stack([place[:, m] < np.delete(place, m, axis=1).min(axis=1) for m in range(p.shape[1])], axis=1)


def finds(y, sets, gap=lead):
    """[(brand, AI, split, gap where it was found, gap in the other two sets, higher in the AI's own order there, distance to the average of the two others there)]"""
    out = []
    for k, (a, b) in enumerate(SPLITS):
        q = share(y, sets, b)
        found, test, order = gap(share(y, sets, a)), gap(q), ahead_in_order(q)
        out += [(int(i), int(m), k, float(found[i, m]), float(test[i, m]), int(order[i, m]), float(1.5 * q[i, m] - q[i].sum() / 2)) for i, m in zip(*np.nonzero(found >= K.FIND - EPS))]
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
    return "THEY REPEAT" if lo >= K.BAR - EPS else "THEY DON'T REPEAT" if hi < K.BAR - EPS else "CAN'T TELL"


def study(Y):
    """Y: {category: (y, sets)} -> the main figure and its word, the rule for the name "favorite", the other side, and the finds of both"""
    F, B = {c: finds(*v) for c, v in Y.items()}, {c: finds(*v, behind) for c, v in Y.items()}
    average = lambda G, at: {c: float(np.mean([x[at] for x in f])) for c, f in G.items() if len(f) >= K.MIN_FINDS}
    by, own, back = average(F, 4), average(F, 5), average(B, 4)
    m, lo, hi = interval(list(by.values()))
    o, olo, ohi = interval(list(own.values()))
    b, blo, bhi = interval(list(back.values()))
    w = word(lo, hi, len(by))
    return {"lead_left": m, "low": lo, "high": hi, "categories": len(by), "by_category": by, "word": w,
            "own_order": {"share": o, "low": olo, "high": ohi, "may_be_called_favorites": bool(w == "THEY REPEAT" and olo > K.OWN_ORDER + EPS)},
            "behind": {"gap_left": b, "low": blo, "high": bhi, "categories": len(back), "by_category": back, "finds": sum(map(len, B.values())), "word": word(blo, bhi, len(back))}}, F, B
