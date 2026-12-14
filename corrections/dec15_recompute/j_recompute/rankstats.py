"""Rank statistics used by the v0.41 / v1.9 checks, written from the locked definitions.
TIES[0] = True applies the Nov 30 ties rule: every input is rounded to 9 decimals before ranking."""
import numpy as np
from scipy import stats

TIES = [False]


def R(v):
    v = np.asarray(v, float)
    return np.round(v, 9) if TIES[0] else v


def rank(v):
    return stats.rankdata(R(v))


def pearson(a, b):
    a = np.asarray(a, float) - np.mean(a)
    b = np.asarray(b, float) - np.mean(b)
    d = np.sqrt((a * a).sum() * (b * b).sum())
    return float((a * b).sum() / d) if d > 0 else float("nan")


def spearman(x, y):
    if len(x) < 3:
        return float("nan")
    return pearson(rank(x), rank(y))


def within_ranks(v, g):
    v = np.asarray(v, float)
    g = np.asarray(g)
    out = np.empty(len(v))
    for grp in dict.fromkeys(g):
        idx = np.where(g == grp)[0]
        out[idx] = rank(v[idx])
    return out


def within_pct(v, g):
    g = np.asarray(g)
    r = within_ranks(v, g)
    n = np.array([np.sum(g == x) for x in g], float)
    return r / n


def pw_rho(x, y, g):
    if len(x) < 3:
        return float("nan")
    return pearson(within_ranks(x, g), within_ranks(y, g))


def group_index(g):
    g = np.asarray(g)
    return [np.where(g == x)[0] for x in dict.fromkeys(g)]


def perm_p(x, y, g, obs, seed, sided, n_draws=10_000):
    """Same procedure as the locked perm_p: y permuted within groups, (hits + 1) / (N + 1)."""
    rng = np.random.default_rng(seed)
    rx, ry = rank(x), rank(y)
    gidx = group_index(g)
    idx = np.arange(len(y))
    hits = 0
    for _ in range(n_draws):
        for gi in gidx:
            idx[gi] = rng.permutation(gi)
        r = pearson(rx, ry[idx])
        hits += (r >= obs - 1e-12) if sided == "one" else (abs(r) >= abs(obs) - 1e-12)
    return (hits + 1) / (n_draws + 1)
