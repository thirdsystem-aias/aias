"""model_v1_47.py -- the figure for questions of the same price, its rivals, the model, the margin and the rules. No file is opened here and nothing is drawn by chance.

Same price: the plain average of a brand over our own questions of that price (low price, or ready to pay more).
The model, for the second test:

A brand's share of answers on a question = the brand's own level + the sum, over the question's traits, of the brand's part for that trait.
The parts are found by least squares with their sum of squares held back (K.SHRINK). The level isn't held back.
The share on a set of questions is the mean over its questions, kept between 0 and 1."""
import math

import numpy as np
from scipy.stats import t as student

import config_v1_47 as K


def fit(x, y, shrink=None):
    """x: questions x traits (0/1). y: questions x brands (share of the three models' answers that name the brand)."""
    s = K.SHRINK if shrink is None else shrink
    mx, my = x.mean(0), y.mean(0)
    parts = np.linalg.solve((x - mx).T @ (x - mx) + s * np.eye(x.shape[1]), (x - mx).T @ (y - my))
    return my - mx @ parts, parts


def predict(model, z):
    level, parts = model
    return np.clip(level + z @ parts, 0, 1).mean(0)


def groups(z):
    """The others' questions by price: the two stated mixes of the main test, and the rest."""
    low, more = z[:, 0] == 1, z[:, 1] == 1
    return {"low_price": low, "pay_more": more, "neither": ~low & ~more}


def half_width(p):
    q = np.clip(p, 0.1, 0.9)
    return K.WIDE * np.sqrt(q * (1 - q))


def category(x, y, z, t, shrink=None):
    """Our questions (x traits, y shares) and the others' (z traits, t shares). -> one row a judged brand and group."""
    judged = np.flatnonzero(np.round(y.mean(0), 9) >= K.FLOOR)
    m, usual = fit(x, y, shrink), y.mean(0)
    out = []
    ours, theirs = groups(x), groups(z)
    kind = {g: y[k].mean(0) for g, k in ours.items() if k.sum() >= K.MIN_GROUP}
    todo = {g: k for g, k in theirs.items() if k.sum() >= K.MIN_GROUP and g in kind}
    if len(z) and all(g in kind for g, k in theirs.items() if k.any()):
        todo["all"] = np.ones(len(z), bool)                                   # each question gets the figure of its own price
        kind["all"] = sum(kind[g] * k.sum() for g, k in theirs.items() if k.any()) / len(z)
    for g, k in todo.items():
        p, seen = predict(m, z[k]), t[k].mean(0)
        same = kind[g]
        for b in judged:
            out.append({"group": g, "questions": int(k.sum()), "brand": int(b), "seen": seen[b], "model": p[b], "average": usual[b], "category": usual[judged].mean(), "same_kind": same[b], "half": half_width(same)[b]})
    return out


def miss(rows, who, gs):
    """Mean distance between the prediction and what was seen, over brands and then over groups."""
    v = [np.mean([abs(r[who] - r["seen"]) for r in rows if r["group"] == g]) for g in gs if any(r["group"] == g for r in rows)]
    return float(np.mean(v)) if v else None


def interval(values, f):
    """f over the categories, with a 95% interval that leaves out one category at a time (Student's t)."""
    n, v = len(values), f(values)
    d = np.array([f(values[:i] + values[i + 1:]) for i in range(n)])
    h = student.ppf(0.975, n - 1) * math.sqrt((n - 1) / n * ((d - d.mean()) ** 2).sum())
    return float(v), float(v - h), float(v + h)


def cut(pairs):
    """Share of the rival's miss that a figure takes away: 1 - sum of its misses / sum of the rival's. A rival that never misses leaves nothing to take: 0."""
    rival = sum(b for _, b in pairs)
    return 1 - sum(a for a, _ in pairs) / rival if rival else 0.0


def verdicts(cats, gs=("low_price", "pay_more")):
    """cats: {category: rows of category()}"""
    m = {w: [miss(r, w, gs) for r in cats.values()] for w in ("model", "average", "category", "same_kind")}
    use = [i for i, v in enumerate(m["model"]) if v is not None]
    out = {"categories": len(use), "miss_points": {w: round(100 * float(np.mean([v[i] for i in use])), 2) for w, v in m.items()} if use else {}}
    if len(use) < K.MIN_CATEGORIES:
        return out | {"H_Same_Price": "UNDETERMINED", "H_Model_Adds": "UNDETERMINED", "H_Margin": "UNDETERMINED"}
    c = {f"{f}, against {w}": interval([(m[f][i], m[w][i]) for i in use], cut) for f, w in (("same_kind", "average"), ("same_kind", "category"), ("model", "same_kind"), ("model", "average"))}
    a, k, s, _ = c.values()
    first = "CONFIRMED" if a[1] > K.BAR and k[1] > 0 else "FALSIFIED" if a[2] < K.BAR or k[2] < 0 else "UNDETERMINED"
    second = "CONFIRMED" if s[1] > 0 else "FALSIFIED" if s[2] < 0 else "UNDETERMINED"
    rows = list(cats.values())
    cov = interval([float(np.mean([abs(r["same_kind"] - r["seen"]) <= r["half"] + 1e-9 for r in rows[i] if r["group"] in gs])) for i in use], lambda v: float(np.mean(v)))
    third = "CONFIRMED" if cov[1] > K.COVER_BAR else "FALSIFIED" if cov[2] < K.COVER_BAR else "UNDETERMINED"
    off = np.sort([abs(r["same_kind"] - r["seen"]) for i in use for r in rows[i] if r["group"] in gs])
    need = float(off[math.ceil(0.9 * len(off)) - 1])
    return out | {"needed_for_90_points": round(100 * need, 1), "H_Same_Price": first, "H_Model_Adds": second, "H_Margin": third, "cut_against": {w: dict(zip(("value", "low", "high"), v)) for w, v in c.items()},
                  "inside_margin": dict(zip(("value", "low", "high"), cov)), "median_half_width_points": round(100 * float(np.median([r["half"] for i in use for r in rows[i] if r["group"] in gs])), 1)}
