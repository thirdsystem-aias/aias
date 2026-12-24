#!/usr/bin/env python3
"""older_us_models_v0_81.py -- how far are older and smaller US models from today's three? The gap of the main test on the program's answers of
December 23, 2026: five categories, six questions, three runs, a fixed list of brands. Few questions, so a rough picture. Source: the table that
v0.80's design used (CELLS=path of cells.csv.gz)."""
import csv
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import likeness_v0_81 as L      # noqa: E402

THREE = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
d = pd.read_csv(os.environ["CELLS"])
d = d[d.wave == "dec23"].drop_duplicates(["cat", "brand", "q", "model", "run"])
rows = []
for m in sorted(set(d.model) - set(THREE)):
    g = {}
    for c, x in d.groupby("cat"):
        P = [x[x.model == a].pivot_table(index="brand", columns="q", values="y", aggfunc="mean").fillna(0) for a in THREE + [m]]
        q = sorted(set.intersection(*[set(p.columns) for p in P]))
        g[c] = L.gap(L.pairs(np.stack([p[q].to_numpy() for p in P], 2)))
    rows.append({"model": m, "gap": round(float(np.mean(list(g.values()))), 3), **{c: round(v, 3) for c, v in g.items()}})
with open(HERE / "older_us_models_v0_81.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print(pd.DataFrame(rows).to_string(index=False))
