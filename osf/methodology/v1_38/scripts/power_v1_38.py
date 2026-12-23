#!/usr/bin/env python3
"""power_v1_38.py -- what the locked rule does in made-up worlds. No answer of v0.68 is read, no model is called.

--run [worlds]   prereg/power_v1_38.json

Part A keeps the 34 real brands with their real standing and past counts, and makes up only the new answers. A brand's tendency
starts from its past count, model by model (Google's from the older Google model), moves by a random amount, and, where the bench
matters, moves further with its standing. Part B makes up everything, standing and past rate included, for the rival stories.
"""
import csv
import json
import sys

import numpy as np

import config_v1_38 as K
import stats_v1_38 as T

SEED = 296403
KIND = {  # made only for the simulation: brands of one kind or owner that could move together
    "luxury beauty": "Chanel Beauty|Clé de Peau Beauté|Dior Beauty|Estée Lauder|La Prairie|Lancôme|Sisley|Chantecaille|Tom Ford Beauty|Hourglass|Laura Mercier",
    "drugstore makeup": "CoverGirl|Milani Cosmetics|Revlon|Wet n Wild", "young beauty": "Glossier|Goop|Rare Beauty|Tower 28|Kylie Cosmetics|Anastasia Beverly Hills|Bioderma",
    "electric cars": "Lucid|Rivian", "other car": "Nissan", "large spirits": "Bacardi|Bombay Sapphire|Jameson|Hendrick's|Woodford Reserve", "connoisseur spirits": "Clase Azul|The Balvenie|Compass Box|St. George Spirits"}
OWNER = ["Estée Lauder|Tom Ford Beauty", "Hendrick's|The Balvenie", "Bacardi|Bombay Sapphire"]


def ex(x):
    return 1 / (1 + np.exp(-x))


def real():
    b = list(csv.DictReader(open(K.PREREG / "brands_v1_38.csv", encoding="utf-8")))
    S = np.array([[float(r["standing_" + q]) for q in K.SEATS] for r in b])
    X = np.array([[int(r["past_named_" + q]) for q in K.SEATS] for r in b])
    kind = np.array([next(i for i, v in enumerate(KIND.values()) if r["brand"] in v.split("|")) for r in b])
    own = np.array([next((i for i, v in enumerate(OWNER) if r["brand"] in v.split("|")), 10 + j) for j, r in enumerate(b)])
    return S, X, np.array([r["substrate"] for r in b]), kind, own


def z(v, g):
    """Standing in units of its spread, centred within category."""
    c = np.array([v[g == k].mean() for k in g])
    return (v - c) / (v - c).std()


def answers(rng, L, runs):
    """L: tendency (log-odds), brands x models. Six questions that suit a brand unequally, `runs` answers each -> shares."""
    q = rng.normal(0, 1.6, (len(L), 1, K.QUESTIONS)) + rng.normal(0, .8, (len(L), L.shape[1], K.QUESTIONS))
    return rng.binomial(runs, ex(L[:, :, None] - 1.0 + q)).sum(2) / (runs * K.QUESTIONS)


def tendency(X):
    """From past counts to log-odds: the brand's pooled count, and half of each model's own departure from it."""
    pool = np.log((X.sum(1) + .4) / (108.8 - X.sum(1) - .4))
    own = np.log((X + .4) / (36.8 - X - .4))
    return pool[:, None] + .5 * (own - own.mean(1, keepdims=True))


def part_a(rng, D, link=0., drift=.6, only_google=0., kind=0., owner=0.):
    S, X, g, kd, ow = D
    L = tendency(X) + rng.normal(0, drift, (len(g), 1)) + rng.normal(0, .5, (len(g), 3)) + link * z(S.mean(1), g)[:, None]
    L[:, 2] += rng.normal(0, .8, len(g)) + only_google * z(S[:, 2], g)
    if kind:
        L += kind * rng.normal(size=20)[kd][:, None]
    if owner:
        L += owner * rng.normal(size=60)[ow][:, None]
    return S, X / 36, answers(rng, L, K.RUNS), g


def part_c(rng, D, habit):
    """As part A without a link, but each model has habits of its own that show both in its lists and in its new answers.
    The real standing values are dealt out again, model by model, in the order of past tendency plus habit."""
    S, X, g, _, _ = D
    h, L = rng.normal(size=(len(g), 3)), tendency(X)
    lat, out = z(L.mean(1), g)[:, None] * .5 + h, np.empty_like(S)
    for k in np.unique(g):
        i = np.where(g == k)[0]
        for m in range(3):
            out[i[np.argsort(lat[i, m])], m] = np.sort(S[i, m])
    L = L + rng.normal(0, .6, (len(g), 1)) + habit * h
    return out, X / 36, answers(rng, L, K.RUNS), g


def part_b(rng, D, story):
    """Everything made up. size: large or small brand; tend: the brand's real tendency to be named."""
    g, n = D[2], len(D[2])
    size, e = rng.normal(size=n), lambda s: rng.normal(0, s, n)      # noqa: E731
    tend = -3.6 + (1.1 * size + e(1.0) if story == "size" else e(1.5))
    P = answers(rng, tend[:, None] + rng.normal(0, .4, (n, 3)), 6)
    if story == "past":                                  # standing only repeats the past rate as measured, with noise
        base = z(T.centred(P.mean(1), g), g) + e(.8)
    elif story == "finer":                               # standing is a finer gauge of the same tendency
        base = z(tend, g) + e(.8)
    elif story == "size":                                # size drives naming and standing
        base = size + e(.6)
    elif story == "noise":
        base = e(1.)
    S = np.maximum(0, base[:, None] * .3 + .25 + rng.normal(0, .08, (n, 3)))
    return S, P, answers(rng, (tend + e(.6))[:, None] + rng.normal(0, .5, (n, 3)), K.RUNS), g


WORLDS = [  # (name, part, options, is a CONFIRMED wrong here?)
    ("Standing adds nothing; brands move a little", "A", {}, True),
    ("Standing adds nothing; brands move a lot", "A", {"drift": 1.2}, True),
    ("Standing adds nothing; brands of one kind move together", "A", {"kind": 1.0}, True),
    ("Standing adds nothing; brands of one owner move together", "A", {"owner": 1.2}, True),
    ("Standing matters only for the new Google model", "A", {"only_google": 1.2}, True),
    ("Each model only agrees with itself", "C", {"habit": 1.2}, True),
    ("Standing matters a little", "A", {"link": .4}, False),
    ("Standing matters", "A", {"link": .8}, False),
    ("Standing matters a lot", "A", {"link": 1.2}, False),
    ("Standing is noise", "B", {"story": "noise"}, True),
    ("Standing is only the past rate plus noise", "B", {"story": "past"}, True),
    ("Standing is a finer gauge of the same past tendency", "B", {"story": "finer"}, None),
    ("Size drives both naming and standing", "B", {"story": "size"}, None)]


def run(worlds):
    D, rows = real(), []
    for i, (name, part, o, wrong) in enumerate(WORLDS):
        rng, t = np.random.default_rng([SEED, i]), []
        for _ in range(worlds):
            t.append(T.test(*{"A": part_a, "B": part_b, "C": part_c}[part](rng, D, **o), draws=499, boot=300))
        v = [x["verdict"] for x in t]
        r = np.array([x["partial_r"] for x in t])
        two = np.array([x["partial_r"] >= K.BAR and x["p_one_sided"] < K.ALPHA for x in t])
        c = np.array([list(x["checks"].values()) for x in t])
        rows.append({"world": name, "part": part, "a_confirmed_would_be_wrong": wrong, "mean_r": round(float(np.nanmean(r)), 3), "sd_r": round(float(np.nanstd(r)), 3),
                     "confirmed": v.count("CONFIRMED") / worlds, "undetermined": v.count("UNDETERMINED") / worlds, "falsified": v.count("FALSIFIED") / worlds,
                     "confirmed_by_the_draft_rule": float(two.mean()), "confirmed_with_categories_check_only": float((two & (c[:, :-2] >= K.HOLD).all(1)).mean()),
                     "confirmed_with_same_models_check_only": float((two & (c[:, -2] >= K.HOLD)).mean()), "confirmed_with_other_models_check_only": float((two & (c[:, -1] >= K.HOLD)).mean()),
                     "falsified_by_the_estimate_alone": float((r < K.LOW).mean()), "p_below_05": float(np.mean([x["p_one_sided"] < .05 for x in t]))})
        print(rows[-1], flush=True)
    return rows


if __name__ == "__main__":
    if sys.argv[1:2] != ["--run"]:
        sys.exit(__doc__)
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    S, X, g, _, _ = real()
    facts = {"standing_with_past_rate": round(T.plain(S.mean(1), X.sum(1) / 108, g), 3), "brands_with_standing_above_0": int((S.sum(1) > 0).sum()), "brands_named_in_the_past": int((X.sum(1) > 0).sum())}
    rows = run(n)
    (K.PREREG / "power_v1_38.json").write_text(json.dumps({"worlds_a_row": n, "permutations_a_world": 499, "interval_draws_a_world": 300, "seed": SEED, "frozen_inputs": facts, "rows": rows}, indent=1) + "\n", encoding="utf-8")
