"""favorites_v0_94.py -- the arithmetic of v0.94. Opens no file and draws nothing at random.

y      array brand x question x AI, 1 if the answer names the brand
sets   array question -> 0 to 3, who wrote it
lead   the AI's share of answers that name the brand, less the higher share of the two other AIs
"""
from itertools import combinations

import numpy as np
from scipy.stats import t as student

import config_v0_94 as K

EPS = 1e-9
SPLITS = [(a, tuple(x for x in range(4) if x not in a)) for a in combinations(range(4), 2)]     # six: two sets find, the two others test


def share(y, sets, use):
    """Brand x AI. The two or four sets count alike, whatever the number of answered questions."""
    return np.mean([y[:, sets == a].mean(axis=1) for a in use], axis=0)


def lead(p):
    return np.stack([p[:, m] - np.delete(p, m, axis=1).max(axis=1) for m in range(p.shape[1])], axis=1)


def finds(y, sets):
    """[(brand, AI, split, lead where it was found, lead in the other two sets)]"""
    out = []
    for k, (a, b) in enumerate(SPLITS):
        found, test = lead(share(y, sets, a)), lead(share(y, sets, b))
        out += [(int(i), int(m), k, float(found[i, m]), float(test[i, m])) for i, m in zip(*np.nonzero(found >= K.FIND - EPS))]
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
    """Y: {category: (y, sets)} -> main figure, word, and the finds"""
    F = {c: finds(*v) for c, v in Y.items()}
    by = {c: float(np.mean([x[4] for x in f])) for c, f in F.items() if len(f) >= K.MIN_FINDS}
    m, lo, hi = interval(list(by.values()))
    return {"lead_left": m, "low": lo, "high": hi, "categories": len(by), "by_category": by, "word": word(lo, hi, len(by))}, F
