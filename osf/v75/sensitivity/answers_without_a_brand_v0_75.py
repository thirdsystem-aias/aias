"""Only if the coder reports that more than one answer in ten of a category names no listed brand. Counts the names that those answers bring up (list items, bold text,
headings, first cells) and sets each beside the accepted names of that category. It changes nothing. Usage: answers_without_a_brand_v0_75.py CATEGORY RAW.jsonl CODED.csv PREREG_DIR"""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

cat, raw, coded, pre = sys.argv[1], sys.argv[2], sys.argv[3], Path(sys.argv[4])
empty = {r["call_id"] for r in csv.DictReader(open(coded, encoding="utf-8")) if r["category"] == cat and not r["named"]}
names = {re.sub(r"[^a-z0-9]", "", r["name"].lower()) for r in csv.DictReader(open(pre / "names_v0_75.csv", encoding="utf-8")) if r["category"] == cat}
seen, none = Counter(), 0
for r in map(json.loads, filter(str.strip, open(raw, encoding="utf-8"))):
    if r["call_id"] in empty and r.get("status") == "ok":
        t = r.get("text") or ""
        got = {x.strip(" *_#:.|") for x in re.findall(r"\*\*(.+?)\*\*", t) + re.findall(r"(?m)^\s*(?:[-*\u2022]|\d+[.)]|#+)\s+([^:\n(\u2013\u2014-]{2,50})", t) + re.findall(r"(?m)^\|\s*([^|\n]{2,50}?)\s*\|", t)}
        seen.update(x for x in got if x)
        none += not got
        empty.discard(r["call_id"])
print(cat, "|", sum(seen.values()), "names in lists,", len(seen), "different |", none, "answers without a list: read them one by one")
for x, n in seen.most_common():
    k = re.sub(r"[^a-z0-9]", "", x.lower())
    near = "  <-- LOOK: holds an accepted name" if any(len(a) > 3 and a in k for a in names) else ""
    print(f"{n:4d}  {x}{near}")
