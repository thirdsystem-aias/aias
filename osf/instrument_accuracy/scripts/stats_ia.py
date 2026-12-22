#!/usr/bin/env python3
"""stats_ia.py -- intervals and three-way labels used by the power note and the scorer."""
from scipy.stats import beta


def cp(x, n, conf=0.95):
    """Clopper-Pearson interval; x and n may be fractional (effective counts, Korn and Graubard)."""
    if n <= 0:
        return (0.0, 1.0)
    a = (1 - conf) / 2
    lo = 0.0 if x <= 0 else float(beta.ppf(a, x, n - x + 1))
    hi = 1.0 if x >= n else float(beta.ppf(1 - a, x + 1, n - x))
    return lo, hi


def label_low(lo, hi, bar):
    """Is a rate low? CONFIRMED if the whole interval is at or below the bar, FALSIFIED if it is wholly above."""
    return "CONFIRMED" if hi <= bar else ("FALSIFIED" if lo > bar else "UNDETERMINED")


def label_high(lo, hi, bar):
    return "CONFIRMED" if lo >= bar else ("FALSIFIED" if hi < bar else "UNDETERMINED")


def ratio_with_design(strata, deff_floor, conf=0.95):
    """strata: {key: [(y, x), ...]} per sampled answer (y hits of x cells). Ratio sum(y)/sum(x), its design effect from
    the linearized variance over answers within strata (never below deff_floor), and a Clopper-Pearson interval on the
    effective sample size."""
    Y = sum(y for v in strata.values() for y, _ in v)
    X = sum(x for v in strata.values() for _, x in v)
    if X == 0:
        return {"y": 0, "x": 0, "ratio": None, "lo": 0.0, "hi": 1.0, "deff": None, "n_eff": 0.0}
    r = Y / X
    var = 0.0
    for v in strata.values():
        n = len(v)
        if n < 2:
            continue
        e = [y - r * x for y, x in v]
        m = sum(e) / n
        var += n / (n - 1) * sum((z - m) ** 2 for z in e)
    var /= X * X
    srs = r * (1 - r) / X
    raw = var / srs if srs > 0 else None
    deff = max(deff_floor, raw or 0.0)
    ne = X / deff
    lo, hi = cp(r * ne, ne, conf)
    return {"y": Y, "x": X, "ratio": r, "lo": lo, "hi": hi, "deff": deff, "deff_estimated": raw, "n_eff": ne}
