#!/usr/bin/env python3
"""Figures worked out after the result of v1.44 was known (December 25, 2026). Descriptions only: none is a test and none changes a verdict.
Reads data/jumps_v1_44.csv and data/v144_verdicts.json and writes after_result_v1_44.json beside this file. No random number, no model.

  python3 after_result_v1_44.py"""
import csv
import json
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
CATS = ("skincare", "makeup", "premium spirits")
T = [r for r in csv.DictReader(open(DATA / "jumps_v1_44.csv", encoding="utf-8")) if r["in_the_tests"] == "1"]
V = json.loads((DATA / "v144_verdicts.json").read_text(encoding="utf-8"))
f = lambda r, k: float(r[k])      # noqa: E731
named = lambda r: f(r, "older_other_24") + f(r, "newest_other_24") > 0      # noqa: E731


def order(a, b, rows):
    """Rank correlation within category, pooled over the three."""
    X, Y = [], []
    for c in CATS:
        x, y = (rankdata([f(r, k) for r in rows if r["category"] == c]) for k in (a, b))
        X.append(x - x.mean()), Y.append(y - y.mean())
    x, y = np.concatenate(X), np.concatenate(Y)
    return float(x @ y / np.sqrt((x @ x) * (y @ y)))


def movers(rows):
    j = [f(r, "jump_other_24") for r in rows]
    s = [np.sign(f(r, "jump_six")) for r in rows]
    return {"brands": len(rows), "same_way_on_the_24": sum(a * b > 0 for a, b in zip(s, j)), "same_way_by_ten_points_or_more": sum(a * b >= 10 for a, b in zip(s, j)),
            "other_way": sum(a * b < 0 for a, b in zip(s, j)), "never_named_on_the_24": sum(not named(r) for r in rows)}


big = [r for r in T if abs(f(r, "jump_six")) >= 10]
out = {"moved_ten_points_or_more_on_the_six": movers(big), "of_these_rose": movers([r for r in big if f(r, "jump_six") > 0]), "of_these_fell": movers([r for r in big if f(r, "jump_six") < 0]),
       "older_and_newest_order_the_brands_alike": {"on_the_six": order("older_six", "newest_six", T), "on_the_24": order("older_other_24", "newest_other_24", T), "on_the_24_named_there_only": order("older_other_24", "newest_other_24", [r for r in T if named(r)]), "brands_named_on_the_24": sum(map(named, T))},
       "mean_size_of_a_jump_on_the_24_in_points": {c: float(np.mean([abs(f(r, "jump_other_24")) for r in T if r["category"] == c])) for c in CATS}}
m, b = out["moved_ten_points_or_more_on_the_six"], V["D_Jumps_of_ten_points_or_more_under_the_six"]
assert (m["brands"], m["same_way_on_the_24"], m["same_way_by_ten_points_or_more"]) == (b["brands"], b["same_direction"], b["same_direction_and_ten_points"])
(HERE / "after_result_v1_44.json").write_text(json.dumps(out, indent=1, ensure_ascii=False, default=int) + "\n", encoding="utf-8")
print(json.dumps(out, indent=1, default=int))
