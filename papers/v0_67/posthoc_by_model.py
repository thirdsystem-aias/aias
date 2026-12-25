#!/usr/bin/env python3
"""After the result, without a verdict: the rank correlation of naming and sales for each model, with the locked functions. No interval is computed.
posthoc_by_model.py STUDY_FOLDER --cars-wave4 F --cars-wave5 F --chains F        writes posthoc_by_model.json beside this file"""
import argparse
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
a = argparse.ArgumentParser()
a.add_argument("folder", type=Path)
for k in ("--cars-wave4", "--cars-wave5", "--chains"):
    a.add_argument(k, required=True)
a = a.parse_args()
sys.path.insert(0, str(a.folder / "scripts"))
import score_brand_size as S  # noqa: E402

for k, f in (("cars_wave4", a.cars_wave4), ("cars_wave5", a.cars_wave5), ("chains", a.chains)):
    if S.sha256(f) != S.RAW[k]:
        sys.exit(f"refused: {k} is not the archived file")
ans = {"CAR": S.read_answers(a.cars_wave4, "v22") + S.read_answers(a.cars_wave5, "v22"), "QSR": S.read_answers(a.chains, "QSR")}
rows = S.complete(json.loads((a.folder / "v67_results.json").read_text())["unit_table"])
units = S.load_units()


def rho(rows):
    return float(S.pooled([p[:, None, :] for p in S.strata(rows, "inc_all", "search_4w", "size")])[1][0])


out = {"status": "computed after the result, no verdict", "statistic": "rank correlation of naming and sales", "cars": {}, "all": {}}
for m in (None, "anthropic", "openai", "google"):
    inc = {}
    for c in ans:
        inc.update(S.inclusion([u for u in units if u["category"] == c], [q for q in ans[c] if m in (None, q["provider"])]))
    new = [{**r, "inc_all": inc[r["unit_id"]]["all"]} for r in rows]
    out["cars"][m or "all three"], out["all"][m or "all three"] = rho([r for r in new if r["category"] == "CAR"]), rho(new)
(Path(__file__).resolve().parent / "posthoc_by_model.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
