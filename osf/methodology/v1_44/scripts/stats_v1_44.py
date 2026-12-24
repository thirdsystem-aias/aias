#!/usr/bin/env python3
"""stats_v1_44.py -- the statistics, their intervals and the labels (pre-registration sections 3 and 4). No file is read here, and no
random number is drawn: every interval leaves out one brand and one question at a time (the delete-one jackknife).

A set of questions is a pair of arrays, older and newest: brand x question x seat (Anthropic, OpenAI, Google), the share of runs that name the brand.
A jump is the newest seats' mean share minus the older seats' mean share. X holds one pair a category for the six questions in use, Y for the other 24.
"""
import numpy as np

import config_v1_44 as K


def jump(p):
    """brand x question"""
    return p[1].mean(2) - p[0].mean(2)


def keep(X, Y):
    """Brands that at least one of the six models named at least once, under either set of questions."""
    return [(x[0].sum((1, 2)) + x[1].sum((1, 2)) + y[0].sum((1, 2)) + y[1].sum((1, 2))) > 0 for x, y in zip(X, Y)]


def cut(S, ix):
    return [(o[i], n[i]) for (o, n), i in zip(S, ix)]


def centred(V):
    return np.concatenate([v - v.mean() for v in V])


def corr(A, B):
    a, b = centred(A), centred(B)
    d = np.sqrt((a @ a) * (b @ b))
    return float(a @ b / d) if d > 1e-12 else np.nan


def size(A, B):
    """How many points a brand jumps under the other questions for each point of its jump under the six in use."""
    a, b = centred(A), centred(B)
    return float(a @ b / (a @ a)) if a @ a > 1e-12 else np.nan


def left(j, o):
    """What is left of a category's jumps once a cubic curve in the older rate is taken out (v1.39)."""
    M = np.column_stack([o ** k for k in range(4)])
    return j - M @ np.linalg.lstsq(M, j, rcond=None)[0]


def reliability(D, q):
    """How alike two sets of q questions would order the jumps of the brands of one category. D: brand x question."""
    B, Q = D.shape
    e = ((D - D.mean(1, keepdims=True) - D.mean(0) + D.mean()) ** 2).sum() / ((B - 1) * (Q - 1))
    t = D.mean(1).var(ddof=1) - e / Q
    return t, e, (t / (t + e / q) if t + e / q > 1e-12 else np.nan)


def pooled_reliability(S, q):
    """One figure for all categories: the brands' own jumps and the noise of the questions are added up over categories, weighted by brands."""
    T = [reliability(jump(p), q)[:2] for p in S]
    w = np.array([p[0].shape[0] - 1 for p in S], float)
    t, e = (sum(a * x[i] for a, x in zip(w, T)) / w.sum() for i in (0, 1))
    return float(t / (t + e / q)) if t + e / q > 1e-12 else np.nan


def misses(X, Y):
    """The newest rate under the other questions, guessed from their older rate: with the category's mean jump under the six, or with the brand's own."""
    a, b = [jump(x).mean(1) for x in X], [jump(y).mean(1) for y in Y]
    return np.concatenate([np.abs(v - u.mean()) for u, v in zip(a, b)]), np.concatenate([np.abs(v - u) for u, v in zip(a, b)])


def gain(X, Y):
    m, o = misses(X, Y)
    return float(1 - o.mean() / m.mean()) if m.mean() > 1e-12 else np.nan


def means(S):
    return [jump(p).mean(1) for p in S]


def three(X, Y):
    return {"same": corr(means(X), means(Y)), "bridge": pooled_reliability(Y, 24), "gain": gain(X, Y)}


LINE = {"same": (np.arctanh, np.tanh), "bridge": (np.arctanh, np.tanh), "gain": (lambda x: x, lambda x: x)}      # intervals on a scale without ends


def with_intervals(X, Y):
    """Leave out each brand, each of the six questions and each of the 24 in turn; add the variances."""
    point, var = three(X, Y), dict.fromkeys(LINE, 0.0)
    z = lambda k, v: LINE[k][0](np.clip(v, -0.999, 0.999) if k != "gain" else v)      # noqa: E731
    without = lambda S, i, j, ax: S[:i] + [tuple(np.delete(a, j, ax) for a in S[i])] + S[i + 1:]      # noqa: E731
    for i in range(len(X)):
        for n, one in ((X[i][0].shape[0], lambda j: (without(X, i, j, 0), without(Y, i, j, 0))), (X[i][0].shape[1], lambda j: (without(X, i, j, 1), Y)),
                       (Y[i][0].shape[1], lambda j: (X, without(Y, i, j, 1)))):
            got = [three(*one(j)) for j in range(n)]
            for k in var:
                v = np.array([z(k, g[k]) for g in got], float)
                var[k] += (n - 1) / n * float(((v - v.mean()) ** 2).sum())
    out = {}
    for k, x in point.items():
        m, se = z(k, x), var[k] ** 0.5
        out[k] = {"value": x, "lo": float(LINE[k][1](m - K.Z * se)), "hi": float(LINE[k][1](m + K.Z * se))}
    return out


def checks(X, Y, names):
    """What a CONFIRMED of the primary test has to survive."""
    a, b, out = means(X), means(Y), {}
    for i, c in enumerate(names):
        out["without " + c] = corr(a[:i] + a[i + 1:], b[:i] + b[i + 1:])
    for s, v in enumerate(K.VENDORS):
        two = lambda S: means([tuple(np.delete(p, s, 2) for p in q) for q in S])      # noqa: E731
        out["without " + v] = corr(two(X), two(Y))
    old = lambda S: [p[0].mean((1, 2)) for p in S]      # noqa: E731
    out["with a curve in the older rate taken out"] = corr([left(j, o) for j, o in zip(a, old(X))], [left(j, o) for j, o in zip(b, old(Y))])
    out["size"] = size(a, b)
    return out


# ---- labels: the conditions of each row exclude one another
def label_same(x, ch, n):
    if n < K.MIN_BRANDS or not np.isfinite(x["value"]):
        return "UNDETERMINED"
    if x["value"] < K.LOST:
        return "FALSIFIED" if x["hi"] < K.TRAVELS else "UNDETERMINED"
    return "CONFIRMED" if x["value"] >= K.TRAVELS and x["lo"] > K.LOST and all(np.isfinite(v) and v >= K.HOLD for v in ch.values()) else "UNDETERMINED"


def label_bridge(x, n):
    if n < K.MIN_BRANDS or not np.isfinite(x["value"]):
        return "UNDETERMINED"
    if x["value"] >= K.SAME and x["lo"] > K.OTHER:
        return "CONFIRMED"
    return "FALSIFIED" if x["hi"] < K.SAME else "UNDETERMINED"


def label_gain(x, n):
    if n < K.MIN_BRANDS or not np.isfinite(x["value"]):
        return "UNDETERMINED"
    if x["value"] < K.NO_GAIN:
        return "FALSIFIED" if x["hi"] < K.GAIN else "UNDETERMINED"
    return "CONFIRMED" if x["value"] >= K.GAIN and x["lo"] > 0 else "UNDETERMINED"


def test(X, Y, names):
    ix = keep(X, Y)
    X, Y = cut(X, ix), cut(Y, ix)
    n, est = int(sum(i.sum() for i in ix)), with_intervals(X, Y)
    ch = checks(X, Y, names)
    m, o = misses(X, Y)
    return {"H_Same_Jump": {"brands": n, **est["same"], "checks": ch, "verdict": label_same(est["same"], ch, n)},
            "H_Bridge_24": {"brands": n, **est["bridge"], "verdict": label_bridge(est["bridge"], n)},
            "H_Old_Bridge_Helps": {"brands": n, **est["gain"], "miss_with_the_category_mean": float(m.mean()), "miss_with_the_brands_own_jump": float(o.mean()), "verdict": label_gain(est["gain"], n)}}
