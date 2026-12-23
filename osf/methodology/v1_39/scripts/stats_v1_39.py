#!/usr/bin/env python3
"""stats_v1_39.py -- the two statistics, their intervals and verdicts (pre-registration section 5). No file is read here.

o1, n1: archive, older and newest models; o2, n2: v0.68, older and newest. Each is brands x three seats (Anthropic, OpenAI,
Google), a naming rate. g: category of each brand. A jump is the newest models' mean rate minus the older models' mean rate.
"""
import numpy as np

import config_v1_39 as K


def centre(v, g):
    v, out = np.asarray(v, float), np.empty(len(v))
    for c in np.unique(g):
        out[g == c] = v[g == c] - v[g == c].mean()
    return out


def corr(x, y, g):
    a, b = centre(x, g), centre(y, g)
    d = np.sqrt((a @ a) * (b @ b))
    return float(a @ b / d) if d > 1e-12 else np.nan


def left(j, o, g):
    """What is left of a jump once a cubic curve in the older rate is taken out, one curve for each category.
    If the newest models only stretched or squeezed a category's scale, the jump would follow such a curve."""
    o, X = np.asarray(o, float), []
    for c in np.unique(g):
        X += [(g == c) * o ** k for k in (0, 1, 2, 3)]
    X = np.column_stack(X)
    return j - X @ np.linalg.lstsq(X, j, rcond=None)[0]


def size(a, b, g):
    """How large v0.68's jumps are for an archived jump of one point: 1 if they come back whole, 0 if not at all."""
    x, y = centre(a, g), centre(b, g)
    return float(x @ y / (x @ x)) if x @ x > 1e-12 else np.nan


def jumps(o1, n1, o2, n2, seats=slice(None)):
    m = lambda v: v[:, seats].mean(1)      # noqa: E731
    return m(n1) - m(o1), m(n2) - m(o2), m(o1), m(o2)


def checks(o1, n1, o2, n2, g):
    a, b, x, y = jumps(o1, n1, o2, n2)
    out = {"without " + K.CATEGORY.get(c, str(c)): corr(a[g != c], b[g != c], g[g != c]) for c in np.unique(g)}
    for i, v in enumerate(("Anthropic", "OpenAI", "Google")):
        c, d, _, _ = jumps(o1, n1, o2, n2, [k for k in range(3) if k != i])
        out["without " + v] = corr(c, d, g)
    out["with a curve in the older rate taken out"] = corr(left(a, x, g), left(b, y, g), g)
    out["size"] = size(a, b, g)
    return out


def errors(a, b, g):
    """Misses when v0.68's newest rate is guessed from its older rate plus the category's mean archive jump, or the brand's own."""
    return np.abs(b - (a - centre(a, g))), np.abs(b - a)


def gain(a, b, g):
    s, o = errors(a, b, g)
    return float(1 - o.mean() / s.mean()) if s.mean() > 1e-12 else np.nan


def intervals(a, b, g, seed, draws):
    """95% percentile intervals of the correlation and of the gain: brands drawn again within category, centred again in every draw."""
    rng, xy, xx, yy, shift, own = np.random.default_rng(seed), 0, 0, 0, 0, 0
    for c in np.unique(g):
        q = np.where(g == c)[0]
        i = q[rng.integers(0, len(q), (draws, len(q)))]
        x, y = a[i], b[i]
        shift, own = shift + np.abs(y - x.mean(1, keepdims=True)).sum(1), own + np.abs(y - x).sum(1)
        x, y = x - x.mean(1, keepdims=True), y - y.mean(1, keepdims=True)
        xy, xx, yy = xy + (x * y).sum(1), xx + (x * x).sum(1), yy + (y * y).sum(1)
    with np.errstate(all="ignore"):
        return [[float(v) for v in np.nanpercentile(z, [2.5, 97.5])] for z in (np.where(xx * yy > 1e-20, xy / np.sqrt(xx * yy), np.nan), np.where(shift > 1e-12, 1 - own / shift, np.nan))]


def verdict_jump(r, hi, ch, n):
    if n < K.MIN_BRANDS or not np.isfinite(r):
        return "UNDETERMINED"
    if r < K.LOW:
        return "FALSIFIED" if hi < K.BAR else "UNDETERMINED"
    return "CONFIRMED" if r >= K.BAR and all(np.isfinite(x) and x >= (K.BAR if k in K.STRICT else K.HOLD) for k, x in ch.items()) else "UNDETERMINED"


def verdict_gain(x, lo, hi, n):
    if n < K.MIN_BRANDS or not np.isfinite(x):
        return "UNDETERMINED"
    if x < K.NO_GAIN:
        return "FALSIFIED" if hi < K.GAIN else "UNDETERMINED"
    return "CONFIRMED" if x >= K.GAIN and lo > 0 else "UNDETERMINED"


def test(o1, n1, o2, n2, g, draws=K.DRAWS):
    a, b, _, _ = jumps(o1, n1, o2, n2)
    r, ch, n = corr(a, b, g), checks(o1, n1, o2, n2, g), len(g)
    x, rci, ci = gain(a, b, g), intervals(a, b, g, K.SEED_JUMP, draws)[0], intervals(a, b, g, K.SEED_GAIN, draws)[1]
    s, o = errors(a, b, g)
    return {"H_Jump_Travels": {"brands": n, "r": r, "interval_95": rci, "checks": ch, "verdict": verdict_jump(r, rci[1], ch, n)},
            "H_Own_Jump_Helps": {"brands": n, "gain": x, "interval_95": ci, "miss_with_the_category_mean": float(s.mean()), "miss_with_the_brands_own_jump": float(o.mean()), "verdict": verdict_gain(x, *ci, n)}}
