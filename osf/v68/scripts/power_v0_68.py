#!/usr/bin/env python3
"""power_v0_68.py -- what the registered rule says in made-up worlds. Answers are drawn from naming probabilities estimated on
archived answers (prereg/power_inputs_v0_68.csv), put through the study's own statistics and rule. No real answer of this
study exists. Usage: power_v0_68.py [WORLDS] [BOOTSTRAP DRAWS]

Older models: four archived runs of Claude Opus 4.5, GPT-4o and Gemini 2.5
Flash-Lite (waves one to three and December 3). Newest:
six archived runs of the t4 and t5 models (Gemini 4 Argon stands in for Carbon). A cell's probability is its share of runs,
shrunk toward the brand's average with that model.
"""
import csv
import json
import sys
from multiprocessing import Pool

import numpy as np

import config_v0_68 as K
import stats_v0_68 as T

ROUNDS = range(K.RUNS // 3)

ROWS = list(csv.DictReader(open(K.PREREG / "power_inputs_v0_68.csv", encoding="utf-8")))
G = np.array([r["substrate"] for r in ROWS if (r["model"], r["question"], r["generation"]) == ("0", "0", "old")])


def table(gen):
    P = np.array([float(r["p"]) for r in ROWS if r["generation"] == gen])
    return P.reshape(len(G), T.M, T.F)




def shuffled(p, rng):
    q = p.copy()
    for s in np.unique(G):
        i = np.where(G == s)[0]
        q[i] = p[rng.permutation(i)]
    return q


def relabelled(p, rng):
    q = p.copy()
    for s in np.unique(G):
        i = np.where(G == s)[0]
        for f in range(T.F):
            q[i, :, f] = p[i][:, rng.permutation(T.M), f]
    return q


def mixed(w, rng):
    q, keep = shuffled(NEW, rng), rng.random(len(G)) < w
    q[keep] = OLD[keep]
    return q


def sharper(p, k):
    """The same pattern with answers more fixed (k > 1) or noisier (k < 1)."""
    x = np.clip(p, 0.005, 0.995)
    return 1 / (1 + ((1 - x) / x) ** k)


# Drawn as they stand, single runs of the newest models agree at 0.28 (ratio, brands with a value in three runs); recorded
# ones agreed at 0.47 in the fourth wave and 0.42 in the fifth. SHARP brings the made-up ones to 0.43.
SHARP = 1.3
OLD, NEW = sharper(table("old"), SHARP), sharper(table("new"), SHARP)
NOISE = "Same pattern; older answers nearly fixed, newest noisy"
WORLDS = {
    "Nothing changes: the new models name brands as the old ones do": lambda r: OLD,
    "Nine brands in ten keep their pattern": lambda r: mixed(0.9, r),
    "Three brands in four keep it": lambda r: mixed(0.75, r),
    "Half of the brands keep it": lambda r: mixed(0.5, r),
    "The change seen in the archive is all due to the models": lambda r: NEW,
    "Same questions and naming rates, model names dealt again": lambda r: relabelled(OLD, r),
    "No brand keeps its pattern": lambda r: shuffled(NEW, r),
    NOISE: lambda r: sharper(OLD, 0.4),
}


def one(a):
    name, seed, draws = a
    rng = np.random.default_rng(seed)
    new, old = WORLDS[name](rng), sharper(OLD, 2.5) if name == NOISE else OLD
    X = [(rng.random((len(G), T.M, 3, T.F)) < p[:, :, None, :]).astype(int) for p in [old] * len(ROUNDS) + [new] * len(ROUNDS)]
    out = []
    for fn in (T.score, T.ratio, T.kappa):
        r = T.analyse([fn(x) for x in X], G, seed, draws)
        out.append((r["n"], *[r[k]["est"] for k in ("across", "old_again", "new_again", "drop")], r["drop"]["lo"], r["drop"]["hi"]))
    return out


if __name__ == "__main__":
    from score_v0_68 import level_label, primary_label
    n, draws = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (400, 500)
    res = {"worlds_per_row": n, "bootstrap_draws": draws, "rows": []}
    with Pool(4) as pool:
        for i, name in enumerate(WORLDS):
            R = np.array(pool.map(one, [(name, 681000 + 1000 * i + j, draws) for j in range(n)], chunksize=5), float)
            for k, st in enumerate(("score", "ratio", "kappa")):
                v = R[:, k]
                ag = np.array([T.again(a, b) for a, b in v[:, 2:4]])
                lab = [primary_label(a, b, g, K.ITEM_SMALL if st == "kappa" else K.SMALL) for (a, b), g in zip(v[:, 5:7], ag)]
                lev = [level_label(x, K.CARRY, K.LOST) for x in v[:, 1]]
                res["rows"].append({"world": name, "statistic": st, "brands": round(float(v[:, 0].mean()), 1), "across": round(float(v[:, 1].mean()), 3), "again": round(float(ag.mean()), 3),
                                    "drop": round(float(v[:, 4].mean()), 3), **{x: round(lab.count(x) / n, 3) for x in ("CONFIRMED", "SMALL CHANGE", "UNDETERMINED", "FALSIFIED")},
                                    "carry": {x: round(lev.count(x) / n, 3) for x in ("CONFIRMED", "MARGINAL", "FALSIFIED")}})
                print(res["rows"][-1], flush=True)
    (K.PREREG / "power_v0_68.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
