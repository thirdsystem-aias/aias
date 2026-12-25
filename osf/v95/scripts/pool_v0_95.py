"""pool_v0_95.py -- the statistics of v0.95. Takes figures handed to it and opens no file."""
import numpy as np
from scipy.optimize import minimize
from scipy.stats import rankdata, t as student

import config_v0_95 as K


def rho(named, size):
    """Rank correlation, ties averaged. None if a side doesn't vary."""
    a, b = (rankdata(np.round(np.asarray(v, float), 10)) for v in (named, size))
    a, b = a - a.mean(), b - b.mean()
    d = np.sqrt((a @ a) * (b @ b))
    return float(a @ b / d) if d > 0 else None


def zv(r, n):
    """Fisher z and its variance for a rank correlation (Bonett and Wright 2000)."""
    r = np.clip(np.asarray(r, float), -0.98, 0.98)
    return np.arctanh(r), (1 + r ** 2 / 2) / (np.asarray(n, float) - 3)


def _gls(y, V):
    with np.errstate(all="ignore"):                 # some builds of numpy warn without cause here; the check below is the real one
        W, ld = np.linalg.inv(V), float(np.linalg.slogdet(V)[1])
        s = W.sum()
        m = W.sum(0) @ y / s
        e = y - m
        q = float(e @ W @ e)
    if not np.isfinite([m, s, q, ld]).all():
        raise ValueError("no finite fit")
    return m, 1 / s, q, ld


def _fit(y, v, parts):
    """REML for the spread(s): one matrix a spread. The lowest of several starts."""
    def V(t):
        return np.diag(v) + sum(x * p for x, p in zip(t, parts))

    def loss(t):
        _, var, q, ld = _gls(y, V(t))
        return ld - np.log(var) + q
    grid = (0.0, 0.01, 0.04, 0.12)
    starts = [(a,) for a in grid] if len(parts) == 1 else [(a, b) for a in grid for b in grid]
    best = min((minimize(loss, s, method="L-BFGS-B", bounds=[(0, 4)] * len(parts)) for s in starts), key=lambda r: r.fun)
    return best.x, V(best.x)


def pool(r, n, study=None):
    """One average and the range for the next category. Without study: every set on its own. With study: sets sit inside studies.

    Hartung-Knapp: the variance of the average is scaled by the spread seen (never down). Average: Student with sets - 1, or studies - 1,
    degrees of freedom. Next category: sets - 2, or studies - 2 (Higgins and others 2009)."""
    y, v = zv(r, n)
    k = len(y)
    parts, df, dfn = [np.eye(k)], k - 1, k - 2
    if study is not None:
        g = np.asarray(study)
        parts = [(g[:, None] == g[None, :]).astype(float), np.eye(k)]
        df, dfn = len(set(study)) - 1, len(set(study)) - 2
    if df < 1 or dfn < 1:
        return None
    t2, V = _fit(y, v, parts)
    m, var, q, _ = _gls(y, V)
    var *= max(1.0, q / (k - 1))
    a, b = student.ppf(0.5 + K.LEVEL / 2, df) * np.sqrt(var), student.ppf(0.5 + K.LEVEL / 2, dfn) * np.sqrt(var + t2.sum())
    f = lambda x: float(np.tanh(x))      # noqa: E731
    return {"average": f(m), "low": f(m - a), "high": f(m + a), "next_low": f(m - b), "next_high": f(m + b), "spread": float(np.sqrt(t2.sum())), "sets": k,
            "studies": None if study is None else df + 1}


def reading(alone, nested):
    """Which of the registered sentences fits: where zero lies for the average and for the next category. Both ways of pooling have to agree.
    This isn't a verdict: v0.95 gives none."""
    if alone is None or nested is None or alone["sets"] < K.MIN_SETS or nested["studies"] < K.MIN_STUDIES:
        return "NOT READ", "NOT READ"

    def side(lo, hi):
        return "ABOVE ZERO" if min(x[lo] for x in (alone, nested)) > 0 else "BELOW ZERO" if max(x[hi] for x in (alone, nested)) < 0 else "ZERO IS INSIDE"
    return side("low", "high"), side("next_low", "next_high")


def slope(r, n, x):
    """How z changes with x between sets: random effects, Knapp-Hartung, Student with sets - 2. For the checks only."""
    y, v = zv(r, n)
    x = np.asarray(x, float)
    k = len(y)
    if k < 4 or np.ptp(x) == 0:
        return None
    X = np.column_stack([np.ones(k), x])

    def parts(t2):
        W = np.diag(1 / (v + t2))
        A = X.T @ W @ X
        b = np.linalg.solve(A, X.T @ W @ y)
        e = y - X @ b
        return b, A, float(e @ W @ e), float(np.log(v + t2).sum() + np.linalg.slogdet(A)[1])
    g = np.linspace(0, 1.5, 3001)
    t2 = g[int(np.argmin([(lambda p: p[3] + p[2])(parts(a)) for a in g]))]
    b, A, q, _ = parts(t2)
    se = np.sqrt(np.linalg.inv(A)[1, 1] * max(1.0, q / (k - 2)))
    h = student.ppf(0.5 + K.LEVEL / 2, k - 2) * se
    return {"difference_in_z": float(b[1]), "low": float(b[1] - h), "high": float(b[1] + h), "sets": k}
