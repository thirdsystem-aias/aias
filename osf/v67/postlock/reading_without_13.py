#!/usr/bin/env python3
"""Question 2 once more, without 13 units (DEVIATIONS.md, Entry 4). No verdict. Runs after the scorer, once.

Leaves out the 11 units with an agency tie (Entry 0) plus Dunkin' and Subway (Entry 4). Statistic, interval,
number of draws and seed (960002, started afresh) are those of the registered question 2: the function
`analyze` of the locked scorer is called unchanged on the unit table that the scorer wrote.
First it repeats the registered run on all complete units and stops if a single figure differs.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "scripts"))
import score_brand_size as S  # noqa: E402

ADDED = {"CHN06": "Dunkin'", "CHN09": "Subway"}


def main():
    src, out = HERE / "v67_results.json", HERE / "v67_reading_without_13.json"
    if not src.exists():
        raise SystemExit("refused: the registered scoring has not run")
    if out.exists():
        raise SystemExit("refused: this reading exists; it runs once")
    lines = (HERE / "prereg/LOCK_MANIFEST.sha256").read_text().splitlines()
    listed = dict(reversed(x.split(maxsplit=1)) for x in lines)
    if S.sha256(HERE / "scripts/score_brand_size.py") != listed["scripts/score_brand_size.py"]:
        raise SystemExit("refused: the scorer is not the locked one")
    units = {u["unit_id"]: u["brand"] for u in S.load_units()}
    if any(units[k] != v for k, v in ADDED.items()):
        raise SystemExit("refused: a unit id does not match its brand")
    res = json.loads(src.read_text(encoding="utf-8"))
    ok = S.complete(res["unit_table"])
    if json.loads(json.dumps(S.analyze(ok))) != res["all_units"]:
        raise SystemExit("refused: the registered run is not reproduced from its unit table")
    tied = {r["unit_id"] for r in res["unit_table"] if r["agency_tie"]} | set(ADDED)
    if len(tied) != 13:
        raise SystemExit(f"refused: {len(tied)} units listed, expected 13")
    keep = [r for r in ok if r["unit_id"] not in tied]
    a = S.analyze(keep)
    b, reg = a["beyond_size"], res["question_2_all"]
    d = {"status": "declared before scoring (Entry 4), no verdict",
         "units_named": sorted(units[i] for i in tied),
         "already_out": sorted(units[i] for i in tied - {r["unit_id"] for r in ok}),
         "n": len(keep), "n_by_category": a["n_by_category"], "question_2": b,
         "would_read": b["result"], "registered_result": reg["result"],
         "points_another_way": b["result"] != reg["result"] or b["grade"] != reg["grade"]}
    out.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("without 13 | n", d["n"], "| would read:", b["result"], "|", b["grade"],
          "| registered:", reg["result"], "|", reg["grade"])


if __name__ == "__main__":
    main()
