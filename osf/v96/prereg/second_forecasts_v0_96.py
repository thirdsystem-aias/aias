"""second_forecasts_v0_96.py -- the second set of forecasts (forecasts_c, typed blind) in the form and with the labels of the first.

Chances aren't changed. Only the names of tests and labels are made alike, by the number of the forecast (f01 to f24). Writes forecasts_second_v0_96.csv.
"""
import csv
from pathlib import Path
P = Path(__file__).resolve().parent
NAME = {"PASS": "PASSES", "FAIL": "DOESN'T PASS", "CHECKABLE MORE": "CHECKABLE CLAIMS LEAD MORE", "MOODS MORE": "MOODS LEAD MORE", "BETTER KNOWN MORE": "BETTER KNOWN LINES LEAD MORE"}
first = {}
for r in csv.DictReader(open(P / "forecasts_v0_96.csv")): first.setdefault(r["id"], (r["study"], r["test"], r["counts"], []))[3].append(r["label"])
seen = {}
with open(P / "forecasts_second_v0_96.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow("id study test counts label chance figure_80_percent_range why".split())
    for r in csv.DictReader(open(P / "forecasts_c_v0_96.csv")):
        s, t, k, labels = first[r["id"]]; l = NAME.get(r["label"], r["label"]); assert s == r["study"] and (l in labels or l == "NO ROOM"), r
        seen.setdefault(r["id"], []).append(l); w.writerow([r["id"], s, t, k, l, round(float(r["chance"]) * 100), r["figure_80_percent_range"], r["why"]])
assert all(set(first[i][3]) <= set(seen[i]) for i in first)
print(len(seen), "forecasts")
