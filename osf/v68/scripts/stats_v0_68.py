#!/usr/bin/env python3
"""stats_v0_68.py -- the statistics of the same-day study (pre-registration section 5). No file is read here.

Cubes are brand x model x run x question, 0/1, -1 for an answer that is missing. Three models a generation, six questions a
category. A round is three runs. Every rank is taken within its category and centred there, exact ties sharing a rank.
"""
import numpy as np
from scipy.stats import rankdata

F, M = 6, 3


def ratio(X):
    """Dispersion ratio per brand: one ratio a run (six questions, three models), averaged over the runs where it exists.
    It needs two of the three runs. A question that a model left unanswered is dropped from that run for all three
    models; a run that lost two questions isn't used."""
    X = np.asarray(X)
    out = []
    for r in range(X.shape[2]):
        q = (X[:, :, r] >= 0).all(axis=(0, 1))
        f = int(q.sum())
        if f < F - 1:
            out.append(np.full(len(X), np.nan))
            continue
        k = X[:, :, r][:, :, q].sum(2).astype(float)
        p = k.mean(1) / f
        with np.errstate(all="ignore"):
            v = ((k - f * p[:, None]) ** 2).sum(1) / (f * p * (1 - p)) / (M - 1)
        out.append(np.where((p > 0) & (p < 1), v, np.nan))
    return _mean_of_runs(out)


def _mean_of_runs(out):
    d = np.isfinite(out).sum(0)
    return np.where(d >= 2, np.nansum(out, 0) / np.maximum(d, 1), np.nan)


def inclusion(X):
    """Share of answers that name the brand."""
    X = np.asarray(X)
    ok = X >= 0
    return np.where(ok, X, 0).sum((1, 2, 3)) / np.maximum(ok.sum((1, 2, 3)), 1)


def score(X, floor=6):
    """Consistency, 0 to 100: 100 x (1 - ratio / 9), for brands named at least six times in the round; 100 if always named."""
    n = np.maximum(X, 0).sum((1, 2, 3))
    return np.where(n >= floor, np.where(inclusion(X) >= 1, 100.0, 100 * (1 - ratio(X) / 9)), np.nan)


def kappa(X):
    """Agreement question by question (Fleiss), averaged over runs. Descriptive."""
    X, out = np.asarray(X), []
    for r in range(X.shape[2]):
        Y = X[:, :, r]
        Y = Y[:, :, (Y >= 0).all(axis=(0, 1))]
        if Y.shape[2] < F - 1:
            out.append(np.full(len(X), np.nan))
            continue
        n, p = Y.sum(1), Y.mean((1, 2))
        with np.errstate(all="ignore"):
            out.append(np.where((p > 0) & (p < 1), 1 - (n * (M - n)).sum(1) / (Y.shape[2] * M * (M - 1) * p * (1 - p)), np.nan))
    return _mean_of_runs(out)


def centred(v, g):
    v, out = np.round(v, 9), np.empty(len(v))
    for s in np.unique(g):
        i = g == s
        r = rankdata(v[i])
        out[i] = r - r.mean()
    return out


def corr(x, y, g):
    a, b = centred(x, g), centred(y, g)
    d = np.sqrt((a * a).sum() * (b * b).sum())
    return float((a * b).sum() / d) if d > 0 else np.nan


def again(b, d):
    """What two rounds of unlike noise would show with no change of order: the geometric mean; a negative value counts as 0."""
    return float(np.sqrt(max(b, 0.0) * max(d, 0.0))) if np.isfinite(b) and np.isfinite(d) else np.nan


def four(*a):
    """four(old rounds..., new rounds..., g) -> [across, old again, new again, drop], all on one set of brands. across: the mean
    over every pairing of an older with a newest round. old again, new again: the mean over every pair of rounds of the same
    models. drop: again (the geometric mean of the two) minus across."""
    v, g = a[:-1], np.asarray(a[-1])
    return [float(x[0]) for x in _pairs(v, {s: np.where(g == s)[0][None] for s in np.unique(g)})]


def _pairs(v, rows):
    """rows: {category: draws x brands, positions of the brands drawn}. Ranks within category and draw, centred there."""
    K, h = len(v), len(v) // 2
    S = np.zeros((K, K, len(next(iter(rows.values())))))
    for ix in rows.values():
        R = [rankdata(np.round(x, 9)[ix], axis=1) for x in v]
        R = [r - r.mean(1, keepdims=True) for r in R]
        for i in range(K):
            for j in range(i, K):
                S[i, j] += (R[i] * R[j]).sum(1)

    def c(i, j):
        with np.errstate(all="ignore"):
            return np.where(S[i, i] * S[j, j] > 0, S[i, j] / np.sqrt(S[i, i] * S[j, j]), np.nan)
    a = np.mean([c(i, j) for i in range(h) for j in range(h, K)], 0)
    b, d = [np.mean([c(i, j) for i in q for j in q if i < j], 0) for q in (range(h), range(h, K))]
    return a, b, d, np.sqrt(np.maximum(b, 0) * np.maximum(d, 0)) - a


def analyse(vals, g, seed, draws=10000):
    """vals: one array a round, the older rounds first and then as many newest ones. Only brands with a value in every round.
    Intervals: 95% percentile; brands are resampled within category and ranked again in every draw."""
    ok = np.all([np.isfinite(v) for v in vals], 0)
    v, g = [np.asarray(x)[ok] for x in vals], np.asarray(g)[ok]
    names = ("across", "old_again", "new_again", "drop")
    if ok.sum() < 10:
        return {"n": int(ok.sum()), **{k: {"est": None, "lo": None, "hi": None} for k in names}}
    est = four(*v, g)
    rng, idx = np.random.default_rng(seed), {s: np.where(g == s)[0] for s in np.unique(g)}
    bs = np.concatenate([np.array(_pairs(v, {s: q[rng.integers(0, len(q), (n, len(q)))] for s, q in idx.items()}))
                         for n in [500] * (draws // 500) + ([draws % 500] if draws % 500 else [])], axis=1)
    ci = np.nanpercentile(bs, [2.5, 97.5], axis=1)
    return {"n": int(ok.sum()), **{k: {"est": est[i], "lo": float(ci[0, i]), "hi": float(ci[1, i])} for i, k in enumerate(names)}}
