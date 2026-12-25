#!/usr/bin/env python3
"""After the result (Entry 8): question 2 with the search ranks of pulls 2 and 3 only. No verdict.

In pull 1 one request (QSR_b06, five chains) came back without data, and the registered rule counts those chains as zero in that pull.
Uses the locked functions of acquire_search.py and score_brand_size.py. First it rebuilds the ranks from all three pulls and stops if one differs
from data/search_interest.csv. Usage: posthoc_without_pull_1.py STUDY_FOLDER [OUT.json]"""
import csv
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
F = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(F / "scripts"))
import acquire_search as A  # noqa: E402
import score_brand_size as S  # noqa: E402

bundles, ranks, empty = json.loads((F / "data/bundles.json").read_text()), {}, []
for n in (1, 2, 3):
    for c in A.CATS:
        recs = [json.loads((F / f"data/raw/main{n}/{c}_b{j:02d}.json").read_text()) for j in range(len(bundles[c]))]
        empty += [(n, c, j, r["units"]) for j, r in enumerate(recs) if A.EMPTY in str(r["tries"][-1]["response"].get("error"))]
        for k, last in (("search_4w", A.WAVE_E), ("search_52w", None)):
            got = A.tc.rank_levels(A.levels(bundles[c], [A.series(r) for r in recs], last))
            for u, r in got.items():
                ranks.setdefault((u, k), {})[n] = (r - .5) / len(got)
with open(F / "data/search_interest.csv", encoding="utf-8", newline="") as fh:
    for r in csv.DictReader(fh):
        for k in ("search_4w", "search_52w"):
            v = ranks.get((r["unit_id"], k))
            if (v is None) != (r[k] == "") or v and abs(sum(v.values()) / 3 - float(r[k])) > 1e-12:
                raise SystemExit(f"refused: {r['unit_id']} {k} is not rebuilt from the three pulls")
rows = S.complete(json.loads((F / "v67_results.json").read_text())["unit_table"])
for r in rows:
    for k in ("search_4w", "search_52w"):
        v = ranks[r["unit_id"], k]
        r[k] = (v[2] + v[3]) / 2
a = S.analyze(rows)
b = a["beyond_size"]
name = {u["unit_id"]: u["brand"] for u in S.load_units()}
d = {"status": "computed after the result, no verdict", "requests_without_data": [{"pull": n, "bundle": f"{c}_b{j:02d}", "brands": [name[u] for u in us]} for n, c, j, us in empty],
     "n": a["n"], "search_and_size": a["search_and_size"], "uncorrected": b["uncorrected"], "at_0.80": b["by_reliability_of_size"]["0.8"], "would_read": b["result"]}
if len(sys.argv) > 2:
    Path(sys.argv[2]).write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps(d, indent=1, ensure_ascii=False))
