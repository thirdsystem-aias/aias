"""power_v1_04.py -- made-up AIs that name five of 40 brands a question, 16 categories, through the study's own functions. Opens no answer.

An AI names the five brands with the highest: fame + what this question asks for (the same for the three AIs) + luck, and by line:
the AI's own habit with a brand; the taste of the writer of the questions; two kinds of brands, of which a question wants one;
twins (every brand has one, and the AI is less ready to name both) or companions (readier to name both).
The truth of a line is the average over its studies; "covered" is how often the 95% interval holds it."""
import json
import sys
from collections import Counter

import numpy as np

import config_v1_04 as K
import instead_v1_04 as I

SETS = np.repeat(np.arange(4), 12)
BASE = {"fame": 1.5, "need": 0.8, "luck": 1.0, "habit": 0, "writer": 0, "kinds": 0, "twins": 0, "narrow": 0, "some": 1}
WORLDS = [
    ("Only fame and luck", {}),
    ("Only fame, more luck", {"luck": 2.0}),
    ("Only fame, less luck", {"luck": 0.4}),
    ("Only fame, and every question asks for something else", {"need": 2.0}),
    ("Names at random", {"fame": 0, "need": 0}),
    ("Only fame, one AI keeps to the famous", {"narrow": 1}),
    ("The writer of the questions has a taste", {"writer": 1.0}),
    ("Weak habits of each AI", {"habit": 0.4}),
    ("Middling habits of each AI", {"habit": 0.7}),
    ("Strong habits of each AI", {"habit": 1.2}),
    ("Two kinds of brands, weak", {"kinds": 0.5}),
    ("Two kinds of brands, middling", {"kinds": 1.0}),
    ("Two kinds of brands, strong", {"kinds": 2.0}),
    ("Every brand has a twin that replaces it", {"twins": -2.0}),
    ("Every brand has a companion", {"twins": 2.0}),
    ("Two kinds of brands, strong, in one category of four", {"kinds": 2.0, "some": 4}),
    ("Two kinds of brands, strong, in half of the categories", {"kinds": 2.0, "some": 2}),
    ("Two kinds of brands, strong, in one category of sixteen", {"kinds": 2.0, "some": 16}),
    ("Very strong habits of each AI", {"habit": 2.0})]
BRANDS, CATS = 40, 16


def category(rng, c=0, **w):
    w = {**BASE, **w}
    on = c % w["some"] == 0
    f = rng.normal(0, 1, BRANDS) * w["fame"]
    f = np.sort(f) if w["twins"] else f                                     # twins are about equally famous
    x = np.repeat((f[:, None] + rng.normal(0, w["need"], (BRANDS, 48)))[:, :, None], 3, axis=2)
    x += (rng.normal(0, 1, (BRANDS, 3)) * w["habit"])[:, None, :] + (rng.normal(0, 1, (BRANDS, 4)) * w["writer"])[:, SETS, None]
    if w["kinds"] and on:
        x += (w["kinds"] * rng.choice([-1, 1], BRANDS)[:, None] * rng.choice([-1, 1], 48)[None])[:, :, None]
    x[:, :, 0] += w["narrow"] * f[:, None]
    x += rng.gumbel(0, w["luck"], x.shape)
    if w["twins"]:                                                          # brand 0 with 1, 2 with 3 ...: the lower of a pair moves
        a, b = x[0::2].copy(), x[1::2].copy()
        x[0::2], x[1::2] = np.where(a < b, a + w["twins"], a), np.where(b <= a, b + w["twins"], b)
    y = np.zeros(x.shape)
    np.put_along_axis(y, np.argsort(-x, axis=0)[:5], 1, axis=0)
    return y, SETS


def main(n):
    out, mean = [], lambda v: float(np.mean(v)) if len(v) else float("nan")
    for i, (name, w) in enumerate(WORLDS):
        rng, words, left, spans, rows = np.random.default_rng(1040001 + i), Counter(), [], [], []
        for _ in range(n):
            r, Z = I.study({c: category(rng, c, **w) for c in range(CATS)})
            z = [x for v in Z.values() for x in v]
            words[r["word"]] += 1
            words["only"] += r["only_which_ai"]
            left.append(r["points"])
            spans.append((r["low"], r["high"]))
            rows.append((r["categories"], len(z) / 6 / CATS, mean([x["won"] is not None for x in z]), mean([x["won"] for x in z if x["won"] is not None]),
                         mean([x["points_against_ai_mix"] for x in z if x["points_against_ai_mix"] is not None]), mean([x["own_in_five"] for x in z]), mean([x["board_in_five"] for x in z])))
        a = np.nanmean(rows, axis=0)
        out.append({"world": name, "brands": round(a[1], 1), "lists_differ": round(100 * a[2]), "points": round(100 * mean(left), 1), "swaps_won": round(100 * a[3]), "points_against_ai_mix": round(100 * a[4], 1),
                    "own_in_five": round(100 * a[5]), "board_in_five": round(100 * a[6]), **{k: round(100 * words[k] / n) for k in ("YOUR LIST TELLS MORE", "CAN'T TELL", "THE LEADERBOARD TELLS MORE")},
                    "yes_but_only_which_ai": round(100 * words["only"] / n), "covered": round(100 * mean([lo is not None and lo <= mean(left) <= hi for lo, hi in spans])), "categories": round(a[0], 1)})
        print(*out[-1].values(), sep=" | ", flush=True)
    if n >= 200:
        (K.PREREG / "power_v1_04.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 200)
