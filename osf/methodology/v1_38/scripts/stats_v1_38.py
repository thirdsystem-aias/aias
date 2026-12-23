#!/usr/bin/env python3
"""stats_v1_38.py -- the statistic, its p value, its interval and the verdict (pre-registration section 5). No file is read here.

S, P, N: brands x three seats (Anthropic, OpenAI, Google): standing, past naming rate, new naming rate. g: category of each brand.
"""
import numpy as np
from scipy.stats import rankdata

import config_v1_38 as K


def centred(v, g):
    """Ranks within category, ties sharing a rank, centred on the category."""
    v, out = np.round(np.asarray(v, float), 9), np.empty(len(v))
    for c in np.unique(g):
        i = g == c
        r = rankdata(v[i])
        out[i] = r - r.mean()
    return out


def _r(a, b):
    d = np.sqrt((a * a).sum(-1) * (b * b).sum(-1))
    with np.errstate(all="ignore"):
        return np.where(d > 1e-12, (a * b).sum(-1) / d, np.nan)


def _partial(xy, xz, yz):
    with np.errstate(all="ignore"):
        d = (1 - xz ** 2) * (1 - yz ** 2)
        return np.where(d > 1e-12, (xy - xz * yz) / np.sqrt(np.maximum(d, 1e-300)), np.nan)


def partial(s, n, p, g):
    """Rank correlation of standing with the new rate, given the past rate."""
    a, b, c = centred(s, g), centred(n, g), centred(p, g)
    return float(_partial(_r(a, b), _r(a, c), _r(b, c)))


def plain(s, n, g):
    return float(_r(centred(s, g), centred(n, g)))


def p_value(s, n, p, g, draws=K.DRAWS, seed=K.SEED_PERM):
    """One-sided: standing is shuffled within category."""
    a, b, c = centred(s, g), centred(n, g), centred(p, g)
    obs, rng, A = float(_partial(_r(a, b), _r(a, c), _r(b, c))), np.random.default_rng(seed), np.empty((draws, len(a)))
    if not np.isfinite(obs):
        return np.nan
    for k in np.unique(g):
        i = np.where(g == k)[0]
        A[:, i] = a[i][np.argsort(rng.random((draws, len(i))), axis=1)]
    r = _partial(_r(A, b), _r(A, c), _r(b, c))
    return float((1 + np.sum(r >= obs - 1e-12)) / (1 + draws))


def interval(s, n, p, g, draws=K.DRAWS, seed=K.SEED_BOOT):
    """95% percentile interval: brands drawn again within category and ranked again."""
    rng, V = np.random.default_rng(seed), [[], [], []]
    for k in np.unique(g):
        q = np.where(g == k)[0]
        i = q[rng.integers(0, len(q), (draws, len(q)))]
        for x, v in zip(V, (s, n, p)):
            r = rankdata(np.round(np.asarray(v, float), 9)[i], axis=1)
            x.append(r - r.mean(1, keepdims=True))
    a, b, c = (np.concatenate(x, 1) for x in V)
    out = _partial(_r(a, b), _r(a, c), _r(b, c))
    if not np.isfinite(out).any():
        return [np.nan, np.nan]
    return [float(x) for x in np.nanpercentile(out, [2.5, 97.5])]


def checks(S, P, N, g):
    """The estimates that CONFIRMED has to survive: each category left out in turn; the two seats whose model is the same in the
    past answers, in the lists and in the new answers (Anthropic and OpenAI); and each model's standing against the new rate of
    the other two, a mean of six."""
    s, p, n = S.mean(1), P.mean(1), N.mean(1)
    out = {"without " + K.CATEGORY.get(k, str(k)): partial(s[g != k], n[g != k], p[g != k], g[g != k]) for k in np.unique(g)}
    out["the two unchanged models"] = partial(S[:, :2].mean(1), N[:, :2].mean(1), P[:, :2].mean(1), g)
    out["the other models"] = float(np.mean([partial(S[:, i], N[:, j], p, g) for i in range(3) for j in range(3) if i != j]))
    return out


def verdict(r, p, ch, brands, upper, named):
    """upper: the upper end of the interval. named: brands named at least once in the new answers."""
    if brands < K.MIN_BRANDS or named < K.MIN_NAMED or not np.isfinite(r):
        return "UNDETERMINED"
    if r < K.LOW and upper < K.BAR:
        return "FALSIFIED"
    if r >= K.BAR and p < K.ALPHA and all(np.isfinite(x) and x >= K.HOLD for x in ch.values()):
        return "CONFIRMED"
    return "UNDETERMINED"


def test(S, P, N, g, draws=K.DRAWS, boot=None):
    S, P, N, g = (np.asarray(x) for x in (S, P, N, g))
    s, p, n = S.mean(1), P.mean(1), N.mean(1)
    r, pv, ch = partial(s, n, p, g), p_value(s, n, p, g, draws), checks(S, P, N, g)
    ci, named = interval(s, n, p, g, boot or draws), int((n > 0).sum())
    return {"brands": len(g), "brands_named_in_the_new_answers": named, "partial_r": r, "interval_95": ci, "p_one_sided": pv, "checks": ch, "verdict": verdict(r, pv, ch, len(g), ci[1], named)}
