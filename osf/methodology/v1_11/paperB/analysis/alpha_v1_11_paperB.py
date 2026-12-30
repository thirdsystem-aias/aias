"""Krippendorff's alpha (nominal, ordinal, interval) for sparse multi-coder data.

Written for v1.11 Paper B (PRE_REGISTRATION_v1_11_paperB.md section 2) and tested on synthetic data
and on the published worked example (Krippendorff 2011, "Computing Krippendorff's Alpha-Reliability")
BEFORE the label file is read. Input: dict unit -> list of values (one per coder; missing values omitted).
Units with fewer than two values are not pairable and are dropped.
"""
from collections import Counter, defaultdict
from itertools import permutations
import random


def coincidences(units):
    o = defaultdict(float)
    for vals in units.values():
        m = len(vals)
        if m < 2:
            continue
        for i, j in permutations(range(m), 2):
            o[(vals[i], vals[j])] += 1.0 / (m - 1)
    return o


def _delta2(metric, values, n_c):
    vs = sorted(values)
    if metric == "nominal":
        return lambda a, b: 0.0 if a == b else 1.0
    if metric == "interval":
        return lambda a, b: float(a - b) ** 2
    if metric == "ordinal":
        idx = {v: i for i, v in enumerate(vs)}
        def d(a, b):
            if a == b:
                return 0.0
            lo, hi = sorted((idx[a], idx[b]))
            s = sum(n_c[vs[g]] for g in range(lo, hi + 1)) - (n_c[vs[lo]] + n_c[vs[hi]]) / 2.0
            return s * s
        return d
    raise ValueError(metric)


def alpha(units, metric="ordinal"):
    o = coincidences(units)
    if not o:
        return float("nan")
    n_c = Counter()
    for (c, k), w in o.items():
        n_c[c] += w
    n = sum(n_c.values())
    values = list(n_c)
    if len(values) < 2:
        return float("nan")
    d = _delta2(metric, values, n_c)
    Do = sum(w * d(c, k) for (c, k), w in o.items())
    De = sum(n_c[c] * n_c[k] * d(c, k) for c in values for k in values) / (n - 1)
    return 1.0 - Do / De if De else float("nan")


def n_pairable(units):
    return sum(1 for v in units.values() if len(v) >= 2)


def bootstrap(stat_fn, unit_ids, n_boot=2000, seed=111024):
    """Percentile bootstrap over units: stat_fn(list_of_unit_ids) -> float. Units resampled with
    replacement; all labels of a resampled unit move together. Returns (lo, hi) 95%."""
    rng = random.Random(seed)
    ids = list(unit_ids)
    out = []
    for _ in range(n_boot):
        s = [ids[rng.randrange(len(ids))] for _ in ids]
        v = stat_fn(s)
        if v == v:
            out.append(v)
    out.sort()
    if not out:
        return (float("nan"), float("nan"))
    lo = out[int(0.025 * (len(out) - 1))]
    hi = out[int(round(0.975 * (len(out) - 1)))]
    return (lo, hi)


def resample_units(units, ids):
    """Units dict for a bootstrap sample: duplicated units get distinct keys."""
    return {f"{u}#{i}": units[u] for i, u in enumerate(ids) if u in units}
