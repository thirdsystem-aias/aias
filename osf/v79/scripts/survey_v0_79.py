#!/usr/bin/env python3
"""survey_v0_79.py -- how steady the survey is, question by question, from the averages in prereg/inputs/brand_sheet_v0_79.csv.
--write   prereg/survey_v0_79.json"""
import json
import sys

import numpy as np
from scipy.stats import rankdata

import build_registry_v0_79 as R
import config_v0_79 as K

FOUR = ["familiarity", "logo_familiarity", "familiarity_2020", "logo_familiarity_2020"]


def alpha(X):
    k = X.shape[1]
    return float(k / (k - 1) * (1 - X.var(0, ddof=1).sum() / X.sum(1).var(ddof=1)))


def main():
    r = R.read("brand_sheet_v0_79.csv")
    X = np.array([[float(x[c]) if x[c] else np.nan for c in FOUR] for x in r])
    known, q, full = np.array([float(x["known"]) for x in r]), np.array([x["question"] for x in r]), np.isfinite(X).all(1)
    Z, rows = np.zeros(X.shape), []
    for c in K.CATEGORIES:
        m = (q == c) & full
        Z[m] = np.array([(v - v.mean()) / m.sum() for v in (rankdata(X[m][:, j]) for j in range(4))]).T
        rows.append({"question": c, "brands": int((q == c).sum()), "with_all_four": int(m.sum()), "lowest": round(float(known[q == c].min()), 1), "highest": round(float(known[q == c].max()), 1), "reliability": round(alpha(Z[m]), 2)})
    move = sorted(((round(float(x[0] - x[2]), 1), b["brand"], round(float(x[2]), 1), round(float(x[0]), 1)) for x, b in zip(X, r) if np.isfinite(x[2])), key=lambda t: -abs(t[0]))[:6]
    return {"reliability_of_the_mean_of_four": round(alpha(Z[full]), 3), "brands_with_all_four": int(full.sum()), "rows": rows, "largest_moves_of_the_name_rating_2020_to_2024": [{"brand": b, "in_2020": a, "in_2024": z} for _, b, a, z in move]}


if __name__ == "__main__":
    d = main()
    print(json.dumps(d, indent=1))
    if "--write" in sys.argv:
        (K.PREREG / "survey_v0_79.json").write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
