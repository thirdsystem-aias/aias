#!/usr/bin/env python3
"""stats_v1_44.py -- the statistics, their intervals and the labels (pre-registration sections 3 and 4). No file is read here, and no
random number is drawn: every interval leaves out one brand and one question at a time (the delete-one jackknife). For the correlation and the gain, the
noise of one brand on one question, which is in both, is taken out once (two-way clustering). The bridge's interval keeps the plain sum.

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
    return pooled([jump(p) for p in S], q)


def pooled(D, q):
    """One figure for all categories: the brands' own jumps and the noise of the questions are added up over categories, weighted by brands."""
    T = [reliability(d, q)[:2] for d in D]
    w = np.array([d.shape[0] - 1 for d in D], float)
    t, e = (sum(a * x[i] for a, x in zip(w, T)) / w.sum() for i in (0, 1))
    return float(t / (t + e / q)) if t + e / q > 1e-12 else np.nan


def misses(X, Y):
    """The newest rate under the other questions, guessed from their older rate: with the category's mean jump under the six, or with the brand's own."""
    return misses_of(means(X), means(Y))


def misses_of(a, b):
    return np.concatenate([np.abs(v - u.mean()) for u, v in zip(a, b)]), np.concatenate([np.abs(v - u) for u, v in zip(a, b)])


def gain_of(a, b):
    m, o = misses_of(a, b)
    return float(1 - o.mean() / m.mean()) if m.mean() > 1e-12 else np.nan


def means(S):
    return [jump(p).mean(1) for p in S]


def three(X, Y):
    return three_of([jump(p) for p in X], [jump(p) for p in Y])


def three_of(DX, DY):
    a, b = [d.mean(1) for d in DX], [d.mean(1) for d in DY]
    return {"same": corr(a, b), "bridge": pooled(DY, 24), "gain": gain_of(a, b)}


LINE = {"same": (np.arctanh, np.tanh), "bridge": (np.arctanh, np.tanh), "gain": (lambda x: x, lambda x: x)}      # intervals on a scale without ends


def pulls(a, b):
    """How much Fisher's z of the correlation, and the gain, move when one brand's mean jump moves: one pair of vectors each, in the order of the brands."""
    A, B = centred(a), centred(b)
    aa, bb = A @ A, B @ B
    r = A @ B / np.sqrt(aa * bb)
    s = 1 / (1 - min(r * r, 0.998))
    same = (s * (B / np.sqrt(aa * bb) - r * A / aa), s * (A / np.sqrt(aa * bb) - r * B / bb))
    m, o, n = *(v.mean() for v in misses_of(a, b)), len(A)
    ga, gb = [], []
    for x, y in zip(a, b):
        own, mean = np.sign(np.round(y - x, 12)), np.sign(np.round(y - x.mean(), 12))      # two equal jumps are a tie on every computer
        ga.append((own / m - o / m ** 2 * mean.mean()) / n)
        gb.append((-own / m + o / m ** 2 * mean) / n)
    return {"same": same, "gain": (np.concatenate(ga), np.concatenate(gb))}


def cells(D, g):
    """The variance that the noise of single cells (one brand, one question) brings to a statistic with pull g on each brand's mean jump."""
    out, i = 0.0, 0
    for d in D:
        B, Q = d.shape
        e = d - d.mean(1, keepdims=True) - d.mean(0) + d.mean()
        out += float(((g[i:i + B, None] * e) ** 2).sum()) / (Q * (Q - 1))
        i += B
    return out


def with_intervals(X, Y):
    """Leave out each brand, each of the six questions and each of the 24 in turn. V = V_brands + max(0, V_questions - V_cells) for the correlation and the gain,
    V_brands + V_questions for the bridge. `lo_sum` and `hi_sum` are the ends with the plain sum, the draft's interval, kept for section 6."""
    DX, DY = [jump(p) for p in X], [jump(p) for p in Y]
    point, brands, questions = three_of(DX, DY), dict.fromkeys(LINE, 0.0), dict.fromkeys(LINE, 0.0)
    z = lambda k, v: LINE[k][0](np.clip(v, -0.999, 0.999) if k != "gain" else v)      # noqa: E731
    without = lambda D, i, j, ax: D[:i] + [np.delete(D[i], j, ax)] + D[i + 1:]      # noqa: E731
    for i in range(len(DX)):
        for var, n, one in ((brands, DX[i].shape[0], lambda j: (without(DX, i, j, 0), without(DY, i, j, 0))), (questions, DX[i].shape[1], lambda j: (without(DX, i, j, 1), DY)),
                            (questions, DY[i].shape[1], lambda j: (DX, without(DY, i, j, 1)))):
            got = [three_of(*one(j)) for j in range(n)]
            for k in var:
                v = np.array([z(k, g[k]) for g in got], float)
                var[k] += (n - 1) / n * float(((v - v.mean()) ** 2).sum())
    p = pulls([d.mean(1) for d in DX], [d.mean(1) for d in DY])
    out = {}
    for k, x in point.items():
        twice = cells(DX, p[k][0]) + cells(DY, p[k][1]) if k in p else 0.0
        m, se, wide = z(k, x), (brands[k] + max(0.0, questions[k] - twice)) ** 0.5, (brands[k] + questions[k]) ** 0.5
        end = lambda s: float(LINE[k][1](m + K.Z * s))      # noqa: E731
        out[k] = {"value": x, "lo": end(-se), "hi": end(se), "lo_sum": end(-wide), "hi_sum": end(wide)}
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
    out[CURVE] = corr([left(j, o) for j, o in zip(a, old(X))], [left(j, o) for j, o in zip(b, old(Y))])
    out["size"] = size(a, b)
    return out


# ---- labels: the conditions of each row exclude one another
CURVE = "with a curve in the older rate taken out"


def label_same(x, ch, n, same_day):
    """same_day: the correlation of December's jumps on the six with those of the day of this study, or nan."""
    if n < K.MIN_BRANDS or not np.isfinite(x["value"]):
        return "UNDETERMINED"
    if x["value"] < K.LOST:
        return "FALSIFIED" if x["hi"] < K.TRAVELS and np.isfinite(same_day) and same_day >= K.SAME_DAY else "UNDETERMINED"
    return "CONFIRMED" if x["value"] >= K.TRAVELS and x["lo"] > K.LOST and all(np.isfinite(v) and v >= K.HOLD for v in ch.values()) else "UNDETERMINED"


def note_same(x, ch, n, same_day):
    """The two UNDETERMINED that say something: jumps repeat but may be fame; and a low value whose date can't be ruled out."""
    if n < K.MIN_BRANDS or not np.isfinite(x["value"]):
        return None
    low = [k for k, v in ch.items() if not (np.isfinite(v) and v >= K.HOLD)]
    if x["value"] >= K.TRAVELS and x["lo"] > K.LOST and low == [CURVE]:
        return "jumps repeat on the other questions, and the older rate alone may explain them"
    if x["value"] < K.LOST and x["hi"] < K.TRAVELS and not (np.isfinite(same_day) and same_day >= K.SAME_DAY):
        return "the date can't be ruled out"
    return None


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


def test(X, Y, names, day=None):
    """X: December's six; Y: the 24; day: the six asked again on the day of the 24."""
    ix = keep(X, Y)
    X, Y = cut(X, ix), cut(Y, ix)
    same_day = corr(means(X), means(cut(day, ix))) if day is not None else np.nan
    n, est = int(sum(i.sum() for i in ix)), with_intervals(X, Y)
    ch = checks(X, Y, names)
    m, o = misses(X, Y)
    return {"H_Same_Jump": {"brands": n, **est["same"], "checks": ch, "six_in_december_with_six_on_the_day": same_day, "verdict": label_same(est["same"], ch, n, same_day), "note": note_same(est["same"], ch, n, same_day)},
            "H_Bridge_24": {"brands": n, **est["bridge"], "verdict": label_bridge(est["bridge"], n)},
            "H_Old_Bridge_Helps": {"brands": n, **est["gain"], "miss_with_the_category_mean": float(m.mean()), "miss_with_the_brands_own_jump": float(o.mean()), "verdict": label_gain(est["gain"], n)}}
