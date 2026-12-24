#!/usr/bin/env python3
"""level_pair.py -- two brands that are really level, twelve lower ones: how often does the rule call one of the two "named most"? (It should never.)
Answers depend on the question (kappa 0.5) and on its writer (style). Opposed: what one brand gains with a writer, the other tends to lose (correlation -0.7).
The case was proposed by the review before the lock; this is a second program for it, through the functions of the scorer."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import groups_v0_80 as G      # noqa: E402

rng, W, REPS = np.random.default_rng(800003), np.repeat(np.arange(4), 12), int(sys.argv[1]) if len(sys.argv) > 1 else 1000
rows = []
for at in (.4, .6, .8):
    for style in (.056, .125, .25):
        for rho in (0., -.7):
            n = 0
            for _ in range(REPS):
                p = np.r_[at, at, rng.uniform(.02, .6 * at, 12)]
                e = rng.normal(0, 1, (14, 4))
                e[1] = rho * e[0] + np.sqrt(1 - rho ** 2) * e[1]
                q = np.clip(rng.beta(p[:, None], 1 - p[:, None], (14, 48)) + (e * np.sqrt(style * p * (1 - p))[:, None])[:, W], 0, 1)
                n += G.most_named((rng.random((14, 48, 3)) < q[:, :, None]).astype(float), W) is not None
            rows.append({"both at": at, "writers differ by": style, "opposed": rho < 0, "called named most, %": round(100 * n / REPS, 1)})
t = pd.DataFrame(rows)
t.to_csv(HERE / "level_pair.csv", index=False)
print(t.to_string(index=False))
