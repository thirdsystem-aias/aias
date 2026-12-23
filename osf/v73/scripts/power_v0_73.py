#!/usr/bin/env python3
"""power_v0_73.py -- made-up answers on the real registry, through the scorer's own statistics.
A made-up model has an opinion of each brand: a mix of what it follows (sales, price, growth or nothing) and chance. About half of the brands end
below the level at which naming becomes likely, as in the program's registries. The change after the answers mixes the real carry-over from one
year's change to the next with, in some worlds, a true link to the opinion.  Usage: power_v0_73.py [worlds a row] [--write]"""
import json
import sys
from statistics import NormalDist

import numpy as np

import config_v0_73 as K
import outside_v0_73 as O
import score_v0_73 as S

Q = np.vectorize(NormalDist().inv_cdf)


def scores(x, cat):
    """Normal scores within category; an unknown value sits in the middle."""
    z = np.zeros(len(x))
    for c in K.CATEGORIES:
        i = np.where((cat == c) & np.isfinite(x))[0]
        if len(i) > 1:
            r = Q((S.rank(x[i][None])[0] * len(i) + (len(i) + 1) / 2 - 0.5) / len(i))
            z[i] = (r - r.mean()) / max(r.std(), 1e-9)
    return z


def carry(B):
    """How much a change known before the answers says about the later one, by rank within category, in the real figures of a year earlier: {column: weight}."""
    return {c: round(max(S.h_rank(B[a], {**B, "x": B[b]}, "_carry", draws=10)["value"], 0.0), 3) for c, (a, b) in K.CARRY.items()}


def draw(rng, B, follow, later=0.0, hidden=0.0, momentum=None):
    """-> naming rates, the later change, and the first quarter's growth where a study uses it"""
    n, cat = len(B["brand"]), B["category"]
    if hasattr(K, "FIRST"):
        B = {**B, "first": np.where(np.isfinite(B["past"]), K.FIRST * scores(B["past"], cat) + np.sqrt(1 - K.FIRST ** 2) * rng.normal(size=n), np.nan)}
        momentum = {"first": K.FIRST} if momentum else None
    e, h = rng.normal(size=n), rng.normal(size=n)
    u = sum(w * scores(np.asarray(B[c], float), cat) for c, w in follow.items() if c != "extra")
    if "extra" in follow:                                          # spending that sales don't explain
        a, s = scores(B["ads"], cat), scores(B["sales"], cat)
        u = u + follow["extra"] * scores(np.where(np.isfinite(B["ads"]), a - np.corrcoef(a, s)[0, 1] * s, np.nan), cat)
    rest = 1 - np.var(u) - hidden ** 2 if np.ndim(u) else 1 - hidden ** 2
    own = np.sqrt(max(rest, 0.05)) * e
    u = u + hidden * h + own
    y = rng.binomial(K.ANSWERS, 1 / (1 + np.exp(-(3 * u - 2.5)))) / K.ANSWERS
    m = momentum or {}
    g = later * e + hidden * h + sum(w * scores(B[c], cat) for c, w in m.items())
    g = g + np.sqrt(max(1 - later ** 2 - hidden ** 2 - sum(w * w for w in m.values()), 0)) * rng.normal(size=n)
    return y, np.where(np.isfinite(B["past"]), g, np.nan), B.get("first")


def world(B, k, spec, reps, draws=300):
    lab, val = {t: [] for t in K.TESTS if t[0] != "_"}, {t: [] for t in K.TESTS if t[0] != "_"}
    alone = {t: 0 for t in lab}
    for i in range(reps):
        y, g, q = draw(np.random.default_rng([K.SEED_POWER, k, i]), B, **spec)
        b = {**B, "next": g, "first": q}
        for t in lab:
            m, a, l, _ = S.one_test(y, b, t, np.ones(len(y), bool), draws)
            lab[t].append(l)
            val[t].append(m["value"])
            alone[t] += S.side(m, t) == "CONFIRMED"
    return {t: {"mean": round(float(np.mean(val[t])), 2), **{x: round(lab[t].count(x) / reps, 3) for x in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")}, "confirmed_by_the_main_interval_alone": round(alone[t] / reps, 3)} for t in lab}


def main(reps=300, write=False):
    B = O.brands()
    B.update(K.power_columns(B))
    c = carry(B)
    d = {"worlds_a_row": reps, "weight_of_the_change_known_before": c, "rows": []}
    for k, (name, spec) in enumerate(K.WORLDS.items()):
        d["rows"].append({"world": name, **world(B, k, {**spec, "momentum": c}, reps)})
        print(name, {t: (v["mean"], v["CONFIRMED"], v["UNDETERMINED"], v["FALSIFIED"], v["confirmed_by_the_main_interval_alone"]) for t, v in d["rows"][-1].items() if t != "world"}, flush=True)
    if write:
        (K.PREREG / "power_v0_73.json").write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
    return d


if __name__ == "__main__":
    n = [int(x) for x in sys.argv[1:] if x.isdigit()]
    print("carry-over and worlds")
    main(n[0] if n else 300, "--write" in sys.argv)
