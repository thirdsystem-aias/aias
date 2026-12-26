#!/usr/bin/env python3
"""posthoc_fame_v0_85.py -- after publication (log, Entry 5): people's score of a line against the models' knowledge of it, inside the categories,
with and without the brand's usual naming rate held. Writes two correlations with their intervals to posthoc_fame_v0_85.json and no score of a line.

  python3 posthoc_fame_v0_85.py SCORES.csv      the survey firm's public table; it belongs to that firm and isn't in this repository"""
import csv
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parents[1] / "osf/v85/scripts"))
import rules_v0_85 as R  # noqa: E402

key = lambda s: re.sub("[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())      # noqa: E731
v = json.loads((HERE.parents[1] / "osf/v85/data/v85_verdicts.json").read_text(encoding="utf-8"))
people = {}
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")):
    people.setdefault(key(r["Tagline"]), []).append((key(r["Brand"])[:4], float(r["BAT Score"])))
score = []
for x in v["lines"]:
    c = people[key(x["line"])]
    score.append(next(s for b, s in c if len(c) == 1 or b == key(x["brand"])[:4]))
kinds, fame, rate = ([x[k] for x in v["lines"]] for k in ("kind", "fame", "naming_rate"))
held = R.link(score, fame, rate, kinds)
if max(abs(a - b) for a, b in zip(held, v["known_to_people_and_known_to_ai"])) > 1e-9:
    sys.exit("STOP: the published figure doesn't come out")
a, b = R.inside(score, kinds), R.inside(fame, kinds)
r = float(a @ b / math.sqrt((a @ a) * (b @ b)))
e = 1.959964 / math.sqrt(len(score) - len(set(kinds)) - 2)
out = {"naming rate held, as published": held, "naming rate not held": [r, math.tanh(math.atanh(r) - e), math.tanh(math.atanh(r) + e)]}
(HERE / "posthoc_fame_v0_85.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(out)
