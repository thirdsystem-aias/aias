#!/usr/bin/env python3
"""After the result, without a verdict: naming and sales by kind of question, with the locked functions, and the first test's share over other seeds.
posthoc_by_question.py STUDY_FOLDER --cars-wave4 F --cars-wave5 F --chains F        writes posthoc_by_question.json beside this file
Questions 1 to 3 are the standing ones of the program (best, recommended, most reliable). For cars, 4 to 6 ask about heritage, affluent buyers and
iconic identity. For chains, 4 asks which are popular. The registration asks for the two halves, and the scorer gives them for both categories together."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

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
rows, units = S.complete(json.loads((a.folder / "v67_results.json").read_text())["unit_table"]), S.load_units()
np.seterr(all="ignore")


def parts(c, keep):
    inc = S.inclusion([u for u in units if u["category"] == c], [q for q in ans[c] if int(str(q["frame_id"])[1]) in keep])
    return S.strata([{**r, "inc_all": inc[r["unit_id"]]["all"]} for r in rows if r["category"] == c], "inc_all", "search_4w", "size")


def match(c, keep):
    p = parts(c, keep)
    return {"rho": float(S.pooled([q[:, None, :] for q in p])[1][0]), "ci95": S.pct(S.boot(p, 10000, np.random.default_rng(S.SEEDS["size"]))[1])}


out = {"status": "computed after the result, no verdict", "statistic": "rank correlation of naming and sales, 95% interval from 10,000 draws, seed 960001"}
for c, n in (("CAR", "cars"), ("QSR", "chains")):
    out[n] = {"all six": match(c, range(1, 7)), "questions 1 to 3": match(c, (1, 2, 3)), "questions 4 to 6": match(c, (4, 5, 6)), "each": {str(i): match(c, (i,))["rho"] for i in range(1, 7)}}
out["chains"]["without question 4"] = match("QSR", (1, 2, 3, 5, 6))
p = parts("CAR", range(1, 7))
hi = [S.share_interval(*S.pct(S.boot(p, 10000, np.random.default_rng(s))[1]))[1] for s in range(200)]
out["first_test_share_upper_end_over_200_other_seeds"] = {"min": min(hi), "max": max(hi), "at_or_above_one_half": sum(h >= .5 for h in hi)}
(Path(__file__).resolve().parent / "posthoc_by_question.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
