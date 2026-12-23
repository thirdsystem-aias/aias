#!/usr/bin/env python3
"""power_v1_39.py -- what the locked rules do in made-up worlds. No answer of v0.68 is read, no model is called.

--run [worlds]   prereg/power_v1_39.json

In the first group of worlds the archive stays as it is and only v0.68's answers are made up, from tendencies estimated on the
archive. In the second group everything is made up, the archive included, with the archive's numbers of answers.
"""
import csv
import json
import sys

import numpy as np

import config_v1_39 as K
import freeze_v1_39 as F
import stats_v1_39 as T

SEED, SPREAD = 296203, 1.45        # SPREAD: a brand's rate over six unequal questions is flatter than its tendency (logistic approximation)


def ex(x):
    return 1 / (1 + np.exp(-x))


def logit(p, n):
    p = (p * n + .3) / (n + .6)
    return np.log(p / (1 - p)) * SPREAD


def rates(rng, L, runs, q):
    e = q[:, None, :] + rng.normal(0, .8, (len(L), 3, K.QUESTIONS))
    return rng.binomial(runs, ex(L[:, :, None] + e)).sum(2) / (runs * K.QUESTIONS)


def real(rng, D, travels=1., settings=False, only=None, only_seat=None, shuffled=False, noise=.4, longer=0.):
    """travels: the part of each brand's archived jump that the change of models makes again. The rest came from the settings and
    is already in the older models' new answers, because all models now have the newest models' settings."""
    o, n, g = D
    Lo, Ln = logit(o, 12), logit(n, 36)
    J = Ln - Lo
    t = np.full((len(g), 3), float(travels))
    if only is not None:
        t[g != only] = 0
    if only_seat is not None:
        t[:, [i for i in range(3) if i != only_seat]] = 0
    if shuffled:
        J = J[np.concatenate([rng.permutation(np.where(g == c)[0]) for c in np.unique(g)])]
        Ln = Lo + J
    Lo2 = Ln - t * J + longer
    q = rng.normal(0, 1.6, (len(g), K.QUESTIONS))
    d = lambda: rng.normal(0, noise, (len(g), 3))      # noqa: E731
    return o, n, rates(rng, Lo2 + d(), K.RUNS, q), rates(rng, Ln + d(), K.RUNS, q), g


def made_up(rng, D, own=0., stretch=1., shift=.3, by_category=0.):
    """No archive value is used. own: the size of the brands' own jumps, which persist; stretch: the newest models are more or less extreme;
    by_category: the spread of a stretch and a shift that differ from one category to another."""
    g, n = D[2], len(D[2])
    th = rng.normal(-1.6, 2.2, n)[:, None] + rng.normal(0, .6, (n, 3))
    if by_category:                                        # each category's scale changes in its own way
        z = {c: rng.normal(0, by_category, 2) for c in np.unique(g)}
        stretch, shift = stretch * np.exp(np.array([z[c][0] for c in g]))[:, None], shift + np.array([z[c][1] for c in g])[:, None]
    Ln = th * stretch + shift + rng.normal(0, own, n)[:, None]
    q = rng.normal(0, 1.6, (n, K.QUESTIONS))
    d = lambda: rng.normal(0, .3, (n, 3))      # noqa: E731
    return rates(rng, th + d(), 2, q), rates(rng, Ln + d(), 6, q), rates(rng, th + d(), K.RUNS, q), rates(rng, Ln + d(), K.RUNS, q), g


WORLDS = [  # (name, maker, options, would CONFIRMED on H_Jump_Travels be wrong?)
    ("Every archived jump comes back", real, {}, False),
    ("Three quarters of each jump come back", real, {"travels": .75}, False),
    ("Half of each jump comes back; the settings made the rest", real, {"travels": .5}, None),
    ("A quarter comes back", real, {"travels": .25}, True),
    ("The settings made all of it", real, {"travels": 0.}, True),
    ("Brands jump as much as before, but other brands", real, {"shuffled": True}, True),
    ("Only the jumps in makeup come back", real, {"travels": 1., "only": "v21"}, True),
    ("Only Google's jumps come back", real, {"travels": 1., "only_seat": 2}, True),
    ("Only OpenAI's jumps come back", real, {"travels": 1., "only_seat": 1}, True),
    ("Only Anthropic's jumps come back", real, {"travels": 1., "only_seat": 0}, True),
    ("No jump of any brand's own; one shift for all", made_up, {}, True),
    ("No jump of any brand's own; the scale is stretched", made_up, {"stretch": 1.6}, True),
    ("No jump of any brand's own; the scale is squeezed", made_up, {"stretch": .6}, True),
    ("No jump of any brand's own; each category's scale changes in its own way", made_up, {"by_category": .5}, True),
    ("The same, and the scale is stretched too", made_up, {"by_category": .5, "stretch": 1.6}, True),
    ("No jump of any brand's own; the scale is stretched very much", made_up, {"stretch": 2.2}, True),
    ("Small jumps of the brands' own", made_up, {"own": .6}, None),
    ("Large jumps of the brands' own", made_up, {"own": 1.6}, False)]


def data():
    t = [b for b in csv.DictReader(open(F.FILES["brands"], encoding="utf-8")) if b["in_the_test"] == "1"]
    return (*F.archive(t), np.array([b["substrate"] for b in t]))


def run(worlds):
    D, rows = data(), []
    for i, (name, make, o, wrong) in enumerate(WORLDS):
        rng, t = np.random.default_rng([SEED, i]), []
        for _ in range(worlds):
            t.append(T.test(*make(rng, D, **o), draws=500))
        a, b = [x["H_Jump_Travels"] for x in t], [x["H_Own_Jump_Helps"] for x in t]
        sh = lambda v, w: sum(x["verdict"] == w for x in v) / worlds      # noqa: E731
        rows.append({"world": name, "a_confirmed_would_be_wrong": wrong, "r": round(float(np.mean([x["r"] for x in a])), 3), **{w.lower(): sh(a, w) for w in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")},
                     "confirmed_by_the_draft_rule": sum(x["r"] >= K.BAR for x in a) / worlds, "gain": round(float(np.mean([x["gain"] for x in b])), 3),
                     **{"gain_" + w.lower(): sh(b, w) for w in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")}})
        print(rows[-1], flush=True)
    return rows


if __name__ == "__main__":
    if sys.argv[1:2] != ["--run"]:
        sys.exit(__doc__)
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    (K.PREREG / "power_v1_39.json").write_text(json.dumps({"worlds_a_row": n, "interval_draws_a_world": 500, "seed": SEED, "rows": run(n)}, indent=1) + "\n", encoding="utf-8")
