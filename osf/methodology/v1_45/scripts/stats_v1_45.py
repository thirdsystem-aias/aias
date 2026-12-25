"""stats_v1_45.py -- the arithmetic of v1.45. No random draw.

A category is {set: array brand x question}, each cell the share of the three models that named the brand.
"""
import numpy as np
from scipy.stats import t as student

import config_v1_45 as K


def keep(cat):
    """Brands with a mean share of FLOOR or more; the four sets weigh the same."""
    return np.mean([y.mean(axis=1) for y in cat.values()], axis=0) >= K.FLOOR - 1e-9


def misses(cat):
    """Mean squared misses over brands and over the four left-out sets (shares, 0 to 1).
    one    all questions of one writer against the left-out set; mean over the three writers
    mix12  a third of the questions from each of the three writers, expected value over every possible draw
    mix6   the same with a sixth
    twice  what one writer's miss would lose if that writer asked twice as many questions"""
    k = keep(cat)
    m = {s: y[k].mean(axis=1) for s, y in cat.items()}
    v = {s: y[k].var(axis=1, ddof=1) for s, y in cat.items()}
    n = {s: y.shape[1] for s, y in cat.items()}
    out = {"one": [], "mix12": [], "mix6": [], "twice": []}
    for t in cat:
        w = [s for s in cat if s != t]
        out["one"].append(np.mean([(m[s] - m[t]) ** 2 for s in w], axis=0))
        out["twice"].append(np.mean([v[s] / (2 * n[s]) for s in w], axis=0))
        centre = (np.mean([m[s] for s in w], axis=0) - m[t]) ** 2
        for name, part in (("mix12", 1 / len(w)), ("mix6", 1 / (2 * len(w)))):
            draw = sum(v[s] * (1 / (part * n[s]) - 1 / n[s]) for s in w) / len(w) ** 2
            out[name].append(centre + draw)
    return {a: float(np.mean(x)) for a, x in out.items()} | {"brands": int(k.sum())}


def gains(d):
    """Shares of one writer's squared miss: the tested number, and the two printed beside it without a verdict."""
    return {"H_Writers": (d["one"] - d["mix12"] - d["twice"]) / d["one"], "same number of questions": (d["one"] - d["mix12"]) / d["one"], "half the questions": (d["one"] - d["mix6"]) / d["one"]}


def sizes(cats):
    """style (how far writers differ) and kappa (how far questions differ), pooled, as shares of p(1 - p)."""
    a = b = c = 0.0
    for x in cats:
        k = keep(x)
        m, v = np.array([y[k].mean(axis=1) for y in x.values()]), np.array([y[k].var(axis=1, ddof=1) for y in x.values()])
        n, p = np.array([y.shape[1] for y in x.values()])[:, None], m.mean(axis=0)
        a += (m.var(axis=0, ddof=1) - (v / n).mean(axis=0)).sum()
        b += v.mean(axis=0).sum()
        c += (p * (1 - p)).sum()
    return a / c, b / c


def gap(kappa, style, questions, writers):
    """Two brands near one half are level unless this many points apart."""
    return 100 * 1.96 * float(np.sqrt(0.5 * (kappa / questions + max(style, 0.0) / writers)))


def interval(x):
    x = np.asarray(x, float)
    h = student.ppf((1 + K.LEVEL) / 2, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return float(x.mean()), float(x.mean() - h), float(x.mean() + h)


def label(lo, hi):
    return "CONFIRMED" if lo > 0 else "FALSIFIED" if hi < 0 else "UNDETERMINED"


def tests(cats):
    """cats: {category: {set: array}} -> the test, and the two numbers without a verdict."""
    D = {c: misses(x) for c, x in cats.items()}
    D = {c: d for c, d in D.items() if d["brands"] >= K.MIN_BRANDS and d["one"] > 0}
    ok, out = len(D) >= K.MIN_CATEGORIES, {}
    for h in K.NUMBERS:
        x = {c: gains(d)[h] for c, d in D.items()}
        a, lo, hi = interval(list(x.values())) if len(D) > 1 else (None, None, None)
        out[h] = {"value": a, "low": lo, "high": hi, "by_category": x}
    out["H_Writers"]["label"] = label(out["H_Writers"]["low"], out["H_Writers"]["high"]) if ok else "UNDETERMINED"
    out["points"] = {a: 100 * float(np.sqrt(np.mean([d[a] for d in D.values()]))) for a in ("one", "mix12", "mix6")} if D else {}
    out["categories"], out["brands"] = len(D), sum(d["brands"] for d in D.values())
    return out
