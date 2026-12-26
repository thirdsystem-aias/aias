"""door_v1_05.py -- the arithmetic of v1.05. Opens no file and draws nothing at random.

y       array brand x question x AI, 1 if the answer names the brand
kinds   list question -> kind
usual   the five brands named most in the answers to the everyday questions, as weights: 1 for a brand on the list, and names that are level at
        its end share the places that are left. An everyday question is always held against a list made without it.
kept    places of five that the usual names have in an answer: 5 x usual names in it / names in it
door    places kept with everyday questions less places kept with questions that state a special need
"""
import numpy as np
from scipy.stats import t as student

import config_v1_05 as K

EPS = 1e-9


def usual(share, n=K.PLACES):
    """Weights of the n most named brands; those level at the border share what is left. A brand nobody names has none."""
    s = np.round(share, 9)
    w = np.zeros(len(s))
    left = n
    for v in sorted({x for x in s if x > EPS}, reverse=True):
        at = s == v
        w[at] = min(1, left / at.sum())
        left -= at.sum()
        if left <= 0:
            break
    return w


def lists(y, everyday):
    """One list for each everyday question, made from the others"""
    return np.array([usual(y[:, [e for e in everyday if e != q]].mean(axis=(1, 2))) for q in everyday])


def kept(y, w, by_ai=False):
    """question (x AI) -> places kept by the names of list w; an answer that names nobody is left out; nan if none names anybody"""
    n = y.sum(axis=0)
    with np.errstate(invalid="ignore", divide="ignore"):
        p = np.where(n > 0, K.PLACES * np.tensordot(w, y, axes=1) / n, np.nan)
        return p if by_ai else np.nansum(p, axis=1) / (n > 0).sum(axis=1)


def average(v):
    v = [x for x in v if not np.isnan(x)]
    return (float(np.mean(v)), len(v)) if v else (None, 0)


def category(y, kinds, special=(K.SPECIAL,), plain=(K.MONEY, K.OTHER)):
    """Places kept by kind, the door, and the door against the same writers' questions without a special need. None if the category is too thin."""
    kinds = np.array(kinds)
    spoke = y.sum(axis=(0, 2)) > 0
    E = [int(q) for q in np.flatnonzero((kinds == K.EVERYDAY) & spoke)]
    S = np.flatnonzero(np.isin(kinds, special) & spoke)
    if len(E) < K.MIN_EVERYDAY or len(S) < K.MIN_SPECIAL:
        return None
    L = lists(y, E)
    each = np.array([kept(y, w) for w in L])
    ai = np.array([kept(y, w, True) for w in L])
    all_, ai_ = each.mean(axis=0), ai.mean(axis=0)
    for i, q in enumerate(E):                                  # an everyday question is held against the list made without it
        all_[q], ai_[q] = each[i, q], ai[i, q]
    P = np.flatnonzero(np.isin(kinds, plain) & spoke)
    out = {"kept": {k: average(all_[(kinds == k)])[0] for k in sorted(set(kinds))}, "special": average(all_[S])[0], "everyday": average(all_[E])[0], "questions": all_, "by_ai": ai_, "E": E, "S": S, "lists": L}
    out["door"] = out["everyday"] - out["special"]
    out["door_in_ai"] = [None if a is None or b is None else a - b for a, b in ((average(ai_[E, m])[0], average(ai_[S, m])[0]) for m in range(y.shape[2]))]
    out["same_writers"] = average(all_[P])[0] - out["special"] if len(P) >= K.MIN_PLAIN else None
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
    return "THE DOOR OPENS" if lo > K.BAR + EPS else "THE DOOR STAYS NARROW" if hi < K.BAR - EPS else "CAN'T TELL"


def verdict(by, same):
    """Word, blocked or not, the main interval and the one against the same writers. by, same: {category: gap}; same holds None where too few questions exist.
    A door that is open by its own figure is a yes only if the same writers' other questions leave clearly some of it, and at least half."""
    main, chk = interval(list(by.values())), interval([v for v in same.values() if v is not None])
    n, w = sum(v is not None for v in same.values()), word(*main[1:], len(by))
    blocked = w == "THE DOOR OPENS" and (n < K.MIN_CATEGORIES or chk[1] <= EPS or chk[0] < K.HALF * main[0] - EPS)
    return "CAN'T TELL" if blocked else w, bool(blocked), main, chk, n


def study(Y, **how):
    """Y: {category: (y, kinds)} -> the main figure with its word, and what each category gave"""
    Z = {c: z for c, z in ((c, category(*v, **how)) for c, v in Y.items()) if z}
    by = {c: z["door"] for c, z in Z.items()}
    w, may, (m, lo, hi), chk, n = verdict(by, {c: z["same_writers"] for c, z in Z.items()})
    return {"door": m, "low": lo, "high": hi, "categories": len(by), "by_category": by, "word": w, "may_be_the_writer": may,
            "same_writers": {"mean": chk[0], "low": chk[1], "high": chk[2], "categories": n}}, Z
