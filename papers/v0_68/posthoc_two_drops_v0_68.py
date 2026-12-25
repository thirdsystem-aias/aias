#!/usr/bin/env python3
"""Post hoc, no verdict: on the 51 brands of H1, how much more order the score loses than the inclusion rate, with an interval that draws the brands within category.
Own code, nothing imported from the study. Usage: posthoc_two_drops_v0_68.py (writes the .json beside it)"""
import csv
import json
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE.parents[1] / "osf/v68/data/v68_coded.csv", encoding="utf-8")))
OLD, NEW = ["claude-opus-4-5", "gpt-4o", "gemini-2.5-flash-lite"], ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
brands = sorted({(r["substrate"], r["brand"]) for r in rows})
row = {b: i for i, b in enumerate(brands)}
cat = np.array([b[0] for b in brands])
frame = {}
for r in rows:
    frame.setdefault(r["substrate"], set()).add(r["frame_id"])
frame = {k: sorted(v) for k, v in frame.items()}
X = {m: np.full((len(brands), 12, 6), -1) for m in OLD + NEW}
for r in rows:
    if r["model"] in X:
        X[r["model"]][row[r["substrate"], r["brand"]], int(r["run"]) - 1, frame[r["substrate"]].index(r["frame_id"])] = int(r["mentioned"])
assert all((x >= 0).all() for x in X.values())


def both(models, q):
    x = np.stack([X[m][:, 3 * q:3 * q + 3] for m in models], 1)      # brand, model, run, question
    k = x.sum(3).astype(float)
    p = k.sum(1) / 18
    with np.errstate(all="ignore"):
        phi = ((k - 6 * p[:, None]) ** 2).sum(1) / (12 * p * (1 - p))
    phi[(p == 0) | (p == 1)] = np.nan
    n, total = np.isfinite(phi).sum(1), x.sum((1, 2, 3))
    s = np.where(n >= 2, 100 * (1 - np.nansum(phi, 1) / np.maximum(n, 1) / 9), np.nan)
    s = np.where(total == 54, 100.0, s)
    return np.where(total >= 6, s, np.nan), total / 54


V = [both(m, q) for m in (OLD, NEW) for q in range(4)]
S, I = np.array([v[0] for v in V]), np.array([v[1] for v in V])
ok = np.isfinite(S).all(0)
assert ok.sum() == 51


def drop(M, ix):
    C = 0
    for g in ix:
        r = np.array([rankdata(np.round(v[g], 9)) for v in M])
        r -= r.mean(1, keepdims=True)
        C = C + r @ r.T
    c = C / np.sqrt(np.outer(np.diag(C), np.diag(C)))
    t = np.triu_indices(4, 1)
    old, new = c[:4, :4][t].mean(), c[4:, 4:][t].mean()
    return np.sqrt(max(old, 0) * max(new, 0)) - c[:4, 4:].mean()


groups = [np.where(ok & (cat == s))[0] for s in sorted(set(cat[ok]))]
rng = np.random.default_rng(377)
point = (drop(S, groups), drop(I, groups))
assert round(point[0], 4) == 0.4274
D = []
for _ in range(10000):
    ix = [g[rng.integers(0, len(g), len(g))] for g in groups]
    D.append((drop(S, ix), drop(I, ix)))
D = np.array(D)
lo, hi = np.nanpercentile(D[:, 0] - D[:, 1], [2.5, 97.5])
out = {"label": "post hoc, no verdict", "brands": 51, "draws": 10000, "seed": 377, "score_drop": round(point[0], 4), "inclusion_drop": round(point[1], 4),
       "difference": {"est": round(point[0] - point[1], 4), "lo": round(float(lo), 4), "hi": round(float(hi), 4)}}
Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(out)
