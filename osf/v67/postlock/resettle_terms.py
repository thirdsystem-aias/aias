#!/usr/bin/env python3
"""v0.67, DEVIATIONS Entry 2. Settles the search terms again from the saved look-up replies.

The locked step reads a topic's identifier from the field "mid". The live replies carry it in "q" (for example
"/m/0h5xl4x"), so no topic could be chosen. This script copies "q" into "mid" when it is a topic identifier and
then calls the locked functions choose_topic() and settle(), unchanged and in the locked order of names.
It sends no request. It refuses to run once any volume has been requested.

    python3 -B resettle_terms.py           shows the terms
    python3 -B resettle_terms.py --write   keeps the first file as data/terms_as_run.json and writes data/terms.json
"""
import copy
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "scripts"))
import acquire_search as A  # noqa: E402

data = HERE / "data"
if (data / "bundles.json").exists() or (data / "raw").exists():
    sys.exit("REFUSED: volumes have been requested")
first = data / "terms_as_run.json"
src = json.loads((first if first.exists() else data / "terms.json").read_text())
out = copy.deepcopy(src)
units = [u for f in ("cars", "fast_food_chains") for u in csv.DictReader(open(HERE / f"registries/{f}.csv"))]
for u in units:
    i, b = u["unit_id"], u["brand"]
    if A.archived(u):
        continue
    found = None
    for q in dict.fromkeys(x for x in (A.LOOKUP.get(b, b), A.AMBIGUOUS.get(b)) if x):
        replies = [dict(s, mid=s["q"]) if str(s.get("q", "")).startswith(("/m/", "/g/")) and not s.get("mid") else s
                   for s in src[i]["asked"][q]]
        found = A.choose_topic(b, q, replies, u["category"])
        if found:
            break
    out[i]["term"], out[i]["kind"], out[i]["suggestion"] = A.settle(b, found)
    out[i]["settled"] = "DEVIATIONS Entry 2"
for u in units:
    v = out[u["unit_id"]]
    s = v.get("suggestion") or {}
    print(u["unit_id"], u["brand"], "|", v["kind"], "|", v["term"], "|", s.get("title", v.get("source")), "|", s.get("type", ""))
kinds = [v["kind"] for v in out.values()]
print({k: kinds.count(k) for k in ("topic", "plain", "none")})
if "--write" in sys.argv:
    if not first.exists():
        first.write_text(json.dumps(src, indent=1, ensure_ascii=False) + "\n")
    (data / "terms.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print("written")
