#!/usr/bin/env python3
"""
check_h6_ranks_v1_21.py - explains why H6_t5 equals H2_t5 to every digit (written for the r0 paper draft, after
Stage C; descriptive only, changes no verdict). For the units rated on TONE at t5 that have P_S0, it compares, per
category, the ranks of n_named (answers with a t5 window in the U0 unit table, plus U0 extraction misses, which are
0 at t5: v1_21_verdicts.json inputs.t5_u0_misses) with the ranks of P_S0 (v0.45's unit table, column P_t5_S0, the
file Stage C pinned by SHA-256). Writes papers/v1_21/h6_rank_identity_v1_21.json.

Usage: python3 papers/v1_21/check_h6_ranks_v1_21.py --v45-unit-table <v0.45 checkout>/osf/v45/v45_unit_table.csv
"""
import argparse, collections, csv, hashlib, json
from pathlib import Path
from scipy.stats import rankdata

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "osf/methodology/v1_21"
ap = argparse.ArgumentParser(); ap.add_argument("--v45-unit-table", type=Path, required=True); a = ap.parse_args()
V = json.loads((D / "outputs/v1_21_verdicts.json").read_text())
sha = hashlib.sha256(a.v45_unit_table.read_bytes()).hexdigest()
if sha != V["inputs"]["t5_presence_sha256"]:
    raise SystemExit("REFUSED: v0.45 unit table differs from the one Stage C pinned")
if V["inputs"]["t5_u0_misses"]["n_misses"] != 0:
    raise SystemExit("REFUSED: this check assumes 0 U0 misses")
T = json.loads((D / "outputs/stage_j_v1_21.json").read_text())["values"]["t5"]["TONE"]
nn = collections.defaultdict(set)
for r in csv.DictReader((D / "prereg/units_v1_21.csv").open(encoding="utf-8")):
    if r["wave"] == "t5":
        nn[(r["category"], r["brand"])].add(r["answer_id"])
P = {(r["substrate"], r["brand"]): r["P_t5_S0"] for r in csv.DictReader(a.v45_unit_table.open(encoding="utf-8"))}
by = collections.defaultdict(list)
for k, v in T.items():
    c, b = k.split("|", 1)
    if v["rated"] and P.get((c, b)) not in (None, ""):
        by[c].append((float(P[(c, b)]), len(nn[(c, b)])))
res = {c: {"units": len(l), "identical_ranks": list(rankdata([x[0] for x in l])) == list(rankdata([x[1] for x in l]))}
       for c, l in sorted(by.items())}
out = {"what": "within-category ranks of n_named vs P_S0 on units rated on TONE at t5 with P (descriptive)",
       "v45_unit_table_sha256": sha, "units": sum(r["units"] for r in res.values()), "per_category": res,
       "all_identical": all(r["identical_ranks"] for r in res.values())}
(Path(__file__).resolve().parent / "h6_rank_identity_v1_21.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out))
