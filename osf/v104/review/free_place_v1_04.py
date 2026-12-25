#!/usr/bin/env python3
"""free_place_v1_04.py -- two questions of the review, on made-up answers, 100 studies a line.
1. An answer without brand A has a free place, so the other names rise by arithmetic. Does that alone help A's own list?
   The same famous brands, once with five places an answer (naming one pushes another out), once with no places at all (each brand is named or not by itself).
2. If AIs only differ in their habits, how often is the word a yes, and how often does the check against each AI's own leaders then take the lead away?"""
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import instead_v1_04 as I      # noqa: E402
import power_v1_04 as P      # noqa: E402

N = 100


def loose(g, y):
    """The same brands and questions, no places: each answer names a brand by its own chance, the brand's average share in the study with five places"""
    p = y.mean(axis=(1, 2))[:, None, None]
    return (g.random(y.shape) < p).astype(float)


for name, turn in (("five places", False), ("no places", True)):
    pts, lift, words = [], [], []
    for s in range(N):
        g = np.random.default_rng(777000 + s)
        Y = {}
        for c in range(16):
            y, q = P.category(g, c)
            Y[c] = (loose(g, y) if turn else y, q)
        r, _ = I.study(Y)
        pts.append(r["points"])
        words.append(r["word"])
        for y, _ in Y.values():
            z = y.reshape(len(y), -1)
            a = int(np.argmin(np.abs(z.mean(axis=1) - .5)))
            rest = [i for i in np.argsort(-z.mean(axis=1)) if i != a][:3]
            lift.append(z[rest][:, z[a] == 0].mean() - z[rest].mean())
    print(name, "| the three leaders rise when a middling brand is out, points:", round(100 * np.mean(lift), 1), "| points for the own list:", round(100 * np.mean(pts), 1),
          "| yes, %:", round(100 * np.mean([w[0] == "Y" for w in words])), "| leaderboard, %:", round(100 * np.mean([w[0] == "T" for w in words])))

for h in (1.2, 1.6, 2.0, 2.5):
    yes = gone = 0
    for s in range(N):
        g = np.random.default_rng(778000 + s)
        r, Z = I.study({c: P.category(g, c, habit=h) for c in range(16)})
        lo = I.interval(list(I.by_category(Z, "points_against_ai_mix").values()))[1]
        yes += r["word"][0] == "Y"
        gone += r["word"][0] == "Y" and lo <= 0
    print("habits of each AI", h, "| yes, %:", yes, "| of these, no lead against each AI's own leaders:", gone, flush=True)
