#!/usr/bin/env python3
"""Post hoc, no verdict: two cities of one state, is the bank named more where its adjusted share is larger? Under the registered rule (at least twice the share) and with any larger share.
Own code, nothing imported from the study. Usage: posthoc_same_state_v0_71.py (writes the .json beside it)"""
import csv
import json
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
rd = lambda p: list(csv.DictReader(open(HERE.parents[1] / "osf/v71" / p, encoding="utf-8")))      # noqa: E731
state = {int(i): c["state"] for i, c in enumerate(rd("prereg/cities_v0_71.csv"))}
named = Counter((c, int(r["city"])) for r in rd("data/v71_coded.csv") if r["city"] != "" for c in set(r["codes"].split("|")))
at = defaultdict(list)
for r in rd("prereg/pairs_v0_71.csv"):
    if float(r["offices"]) > 0 and float(r["share"]) > 0 and r["name_clash"] != "1":
        at[r["bank"]].append((int(r["city"]), float(r["share"])))
out = {"label": "post hoc, no verdict"}
for label, k in (("at least twice the share", 2.0), ("any larger share", 1.0)):
    n = Counter()
    for bank, places in at.items():
        for (c1, s1), (c2, s2) in combinations(places, 2):
            if state[c1] != state[c2] or s1 == s2 or max(s1, s2) < k * min(s1, s2):
                continue
            big, small = (c1, c2) if s1 > s2 else (c2, c1)
            d = named[bank, big] - named[bank, small]
            n["larger share named more" if d > 0 else "smaller share named more" if d < 0 else "tie"] += 1
    out[label] = dict(n)
Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(out)
