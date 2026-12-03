"""AIAS 4.0 release, pre-registration r1 (choice 5): synthetic operating characteristics
of H4_G_Joint (section 5.2: the Preview's I-test with j = 3 predecessors, P, C* and Cov*).
SYNTHETIC DATA ONLY: no program file is read, no answer, score or verdict of any study is used.
The only program facts used are the category sizes of U4 as counted read-only at r0b
(32 units as 9 / 5 / 8 / 5 / 5) and of v1.13's H6 set (33 as 10 / 5 / 8 / 5 / 5).

Copied from osf/aias_3_0/prereg/precision_aias_3_0.py at tag aias-3-0-prereg-r1 (itself the
Preview's osf/aias_6_0_preview/scoping/precision_aias_6_0_preview.py at tag
aias-6-0-preview-prereg-r1, method unchanged); only the grid (explicit category shapes for
n = 30, 32, 33; k_predecessors = 3) and the seed (404040, this file's own) differ.
n = 30 is U4 less one unit in each of its two largest categories (8 / 5 / 7 / 5 / 5), a
declared shape for "U4 two units smaller", not a count.

Model: 5 categories of the sizes given; k predecessor scores (independent standard normals);
X = sqrt(R2) * (sum of predecessors)/sqrt(k) + sqrt(1 - R2) * noise.
Statistic (as the scorer computes it): centred within-category ranks of every variable;
OLS of X's ranks on the k predecessors' ranks (no intercept); R2_adj = 1 - (1 - R2)(n - C)/(n - C - k),
C = categories entering; R_adj = sqrt(max(0, R2_adj)).

Usage: python3 -I precision_aias_4_0.py OUT.json   (seed 404040; 4,000 reps per cell)
"""
import json
import sys

import numpy as np
from scipy.stats import rankdata

SEED = 404040
REPS = 4000
K = 3
SHAPES = {30: (8, 5, 7, 5, 5), 32: (9, 5, 8, 5, 5), 33: (10, 5, 8, 5, 5)}
R2_GRID = (0.0, 0.04, 0.09, 0.25, 0.49)


def centred_ranks(v, cat):
    out = np.empty(len(v))
    for c in np.unique(cat):
        m = cat == c
        out[m] = rankdata(v[m]) - (m.sum() + 1) / 2.0
    return out


def r_adj_once(rng, sizes, k, r2_true):
    n = sum(sizes)
    c_n = len(sizes)
    cat = np.repeat(np.arange(c_n), sizes)
    z = rng.standard_normal((n, k))
    s = z.sum(axis=1) / np.sqrt(k)
    x = np.sqrt(r2_true) * s + np.sqrt(1.0 - r2_true) * rng.standard_normal(n)
    y = centred_ranks(x, cat)
    xp = np.column_stack([centred_ranks(z[:, j], cat) for j in range(k)])
    beta, *_ = np.linalg.lstsq(xp, y, rcond=None)
    resid = y - xp @ beta
    r2 = 1.0 - (resid @ resid) / (y @ y)
    r2a = 1.0 - (1.0 - r2) * (n - c_n) / (n - c_n - k)
    return float(np.sqrt(max(0.0, r2a)))


def main(out_path):
    rng = np.random.default_rng(SEED)
    rows = []
    for n in (30, 32, 33):
        sizes = SHAPES[n]
        for r2 in R2_GRID:
            v = np.array([r_adj_once(rng, sizes, K, r2) for _ in range(REPS)])
            rows.append({
                "n": n, "shape": list(sizes), "k_predecessors": K, "true_R2": r2,
                "P_CONFIRMED_bands_030_050": float((v <= 0.30).mean()),
                "P_MARGINAL_bands_030_050": float(((v > 0.30) & (v < 0.50)).mean()),
                "P_FALSIFIED_bands_030_050": float((v >= 0.50).mean()),
                "P_R_adj_zero": float((v == 0.0).mean()),
                "median_R_adj": float(np.median(v)),
            })
    json.dump({"what": "synthetic operating characteristics of H4_G_Joint, j = 3 (no program data)",
               "seed": SEED, "reps_per_cell": REPS, "categories": 5, "rows": rows},
              open(out_path, "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
