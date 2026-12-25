"""Recount of December 24, 2026, by a session that had written none of the paper. Rank correlations pooled over categories, with the bootstrap written through weights: in a draw where brand a comes w_a
times, the mid-rank of brand b is the sum of w_a over the brands below it plus half the sum over its ties. So ranks are one matrix product.
Nothing is imported from the studies, the papers or another recount."""
import csv, re, unicodedata
import numpy as np
csv.field_size_limit(10**8)
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8')))


def below(v):
    v = np.round(np.asarray(v, float), 9)
    return (v[:, None] < v[None]) + .5 * (v[:, None] == v[None])


def wts(rng, n, draws):
    ix = rng.integers(0, n, (draws, n))                      # the same call as in the registered scorers, so a seed gives the same draws
    return np.stack([(ix == j).sum(1) for j in range(n)], 1).astype(float)


def sums(V, w, scale=True):
    """V: variables x brands of one category; w: draws x brands -> draws x variables x variables, cross products of centered ranks"""
    n = V.shape[1]
    R = np.stack([(w @ below(v) - n / 2) / (n if scale else 1) for v in V], 1)
    return np.einsum('dn,din,djn->dij', w, R, R, optimize=True)


def part(S):
    """correlation of 0 and 1 with the other variables held constant, from the matrix of cross products"""
    if S.shape[1] > 2:
        a, b, c = S[:, :2, :2], S[:, :2, 2:], S[:, 2:, 2:]
        S = a - b @ np.linalg.pinv(c) @ b.transpose(0, 2, 1)
    with np.errstate(all='ignore'):
        return S[:, 0, 1] / np.sqrt(S[:, 0, 0] * S[:, 1, 1])


def pooled(V, cat, keep=None, draws=4000, seed=1, least=5, q=(2.5, 97.5)):
    V = np.array(V, float)
    ok = np.isfinite(V).all(0) & (True if keep is None else keep)
    G = [np.where(ok & (cat == c))[0] for c in dict.fromkeys(cat)]
    G = [g for g in G if len(g) >= least]
    est = part(sum(sums(V[:, g], np.ones((1, len(g)))) for g in G))[0]
    rng = np.random.default_rng(seed)
    b = part(sum(sums(V[:, g], wts(rng, len(g), draws)) for g in G))
    lo, hi = np.nanpercentile(b, q)
    return float(est), float(lo), float(hi), sum(map(len, G))


def fold(s):
    s = unicodedata.normalize('NFKD', s.replace('\u2019', "'").replace('\u2018', "'"))
    return ''.join(c for c in s if not unicodedata.combining(c))


key = lambda s: re.sub('[^a-z0-9]', '', re.sub(r'&|\+', 'and', fold(s).lower()))
