#!/usr/bin/env python3
"""rules_v1_02.py -- the figures and the label of section 4, and nothing else. Used by the scorer and by the made-up AIs.
A kind of business is a dict: fam (the family of each brand, as a column number of X), less (which brands are less known), and
X[brand, model, question, family] = 1 if the answer names a company of that family, 0 if not, nan without an answer.
The last column is every family that isn't asked about in that kind."""
import warnings

import numpy as np
from scipy.stats import t as student

import config_v1_02 as K

YES_HALF = [q - 1 for q in K.ASKS_FOR_A_YES]
HALVES = (YES_HALF, [q for q in range(6) if q not in YES_HALF])


def mean(x, axis=None):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")      # a mean of nothing is nan, and nan is left out one step later
        return np.nanmean(x, axis=axis)


def interval(v, level=K.LEVEL):
    """Mean of the kinds and its interval, 95% unless another level is given (Student, kinds - 1 degrees of freedom)."""
    x = np.asarray([z for z in v if z == z], float)
    if len(x) < 2:
        return (round(float(x[0]), K.TIE) if len(x) else None, None, None)      # no interval from fewer than two kinds
    m = float(x.mean())
    h = float(student.ppf(0.5 + level / 2, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x)))
    return tuple(round(z, K.TIE) for z in (m, m - h, m + h))


def rival(k):
    """[brand, model, question]: 1 if any company of another family is named."""
    X = k["X"]
    own = np.zeros((X.shape[0], X.shape[3]), bool)
    own[np.arange(len(k["fam"])), k["fam"]] = True
    return np.where(np.isnan(X[..., 0]), np.nan, (np.where(own[:, None, None, :], 0, X) > 0).any(axis=3))


def two_sorts(k, r, qs=slice(None)):
    """[model, 2]: the share of answers with a rival, famous and less known. A model without a brand on one side isn't counted."""
    b = mean(r[:, :, qs], axis=2)
    out = np.stack([mean(b[~k["less"]], axis=0), mean(b[k["less"]], axis=0)], axis=1)
    out[np.isnan(out).any(axis=1)] = np.nan
    return out


def same_pool(k):
    """The gap of a kind when each less known brand is set against each famous one and the companies of BOTH families are left out on both sides."""
    X, less, fam = k["X"], k["less"], np.asarray(k["fam"])
    out = []
    for l in np.where(less)[0]:
        for f in np.where(~less)[0]:
            keep = [c for c in range(X.shape[3]) if c not in (fam[l], fam[f])]
            a, b = (mean(np.where(np.isnan(X[i, :, :, 0]), np.nan, (X[i][:, :, keep] > 0).any(axis=2)), axis=1) for i in (l, f))
            out.append(a - b)
    return float(mean(mean(np.array(out), axis=0)))


def leaders_apart(k):
    """How much more often a famous brand's family is named for the less known brands than for the OTHER famous ones: the leader never meets itself.
    nan if a kind has one famous family."""
    s, less, fam, out = mean(k["X"], axis=2), k["less"], np.asarray(k["fam"]), []
    for c in sorted(set(fam[~less])):
        a, b = less & (fam != c), ~less & (fam != c)
        if a.any() and b.any():
            out.append(mean(s[a][:, :, c], axis=0) - mean(s[b][:, :, c], axis=0))
    return float(mean(mean(np.array(out), axis=0))) if out else float("nan")


def figures(kinds):
    s = [two_sorts(k, rival(k)) for k in kinds]
    g = np.array([x[:, 1] - x[:, 0] for x in s])      # [kind, model]
    half = [interval([mean(x[:, 1] - x[:, 0]) for x in (two_sorts(k, rival(k), h) for k in kinds)], K.HALF_LEVEL) for h in HALVES]
    lev = [mean(x, axis=0) for x in s]
    return {"gap": interval(mean(g, axis=1)), "level": interval([float(x.mean()) for x in lev]), "by_kind": [float(x) for x in mean(g, axis=1)], "by_model": [round(float(x), K.TIE) for x in mean(g, axis=0)], "by_half": [x[0] for x in half], "by_half_90": half,
            "famous": round(float(mean([x[0] for x in lev])), K.TIE), "less": round(float(mean([x[1] for x in lev])), K.TIE), "same_pool": interval([same_pool(k) for k in kinds]), "leaders_apart": interval([leaders_apart(k) for k in kinds])}


def label(f):
    """The rule of section 4 -> (label, reason)."""
    lo, hi = f["gap"][1:]
    if max(f["famous"], f["less"]) <= K.RARE:
        return "NOTHING TO COMPARE", "hardly ever"
    if min(f["famous"], f["less"]) >= round(1 - K.RARE, K.TIE):
        return "NOTHING TO COMPARE", "nearly always"
    if lo > 0:
        if f["same_pool"][1] <= 0:
            return "UNDETERMINED", "leaders"
        if min(f["by_model"]) <= 0 or not all(x[1] is not None and x[1] > 0 for x in f["by_half_90"]):
            return "UNDETERMINED", "not everywhere"
        return "CONFIRMED", ""
    return ("FALSIFIED", "") if hi < K.BAR else ("UNDETERMINED", "")


def settle(a, b):
    """The label stands if it's the same with the names that were missing on the list."""
    return a if a == b else ("UNDETERMINED", "the list decides")
