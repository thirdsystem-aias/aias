#!/usr/bin/env python3
"""After the result, without a verdict: how closely search and sales matched for the 18 makes whose search data were on file before the lock.
posthoc_june_search.py STUDY_FOLDER --v043 v43_stage1_verdicts.json        writes posthoc_june_search.json beside this file
Search: the level L of the v0.43 file, the four weeks that end on June 6, 2026. Sales: the ranks of the locked registry."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

a = argparse.ArgumentParser()
a.add_argument("folder", type=Path), a.add_argument("--v043", type=Path, required=True)
a = a.parse_args()
with open(a.folder / "registries/cars.csv", encoding="utf-8", newline="") as fh:
    sales = {r["brand"]: -int(r["size_rank"]) for r in csv.DictReader(fh) if r["scored_before"] == "1"}
level = {u["unit"]: u["L"] for u in json.loads(a.v043.read_text())["unit_table"] if u["sub"] == "v0.22" and u["unit"] in sales}
if set(level) != set(sales) or len(sales) != 18 or None in level.values():
    raise SystemExit("refused: not the 18 makes, or a make without a search level")
names = sorted(sales)
rho = float(np.corrcoef(rankdata([level[n] for n in names]), rankdata([sales[n] for n in names]))[0, 1])
out = {"status": "computed after the result, no verdict", "statistic": "rank correlation of search (four weeks to June 6, 2026) and US sales (2025)", "makes": names, "n": len(names), "rho": rho,
       "highest_correlation_the_correction_takes": 0.8 ** 0.5, "source_sha256": hashlib.sha256(a.v043.read_bytes()).hexdigest()}
(Path(__file__).resolve().parent / "posthoc_june_search.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(rho)
