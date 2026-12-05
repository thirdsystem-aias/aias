"""v1.33 DRAFT r1: gate PG3 (matcher). Counts the cells in which v0.45's apostrophe-corrected re-coding (S-Q)
differs from the locked coding, at t4 and t5, from the coded tables at their tags. Reads the columns call_id,
substrate, brand, model, condition, probe_id and the code (mentioned in Phase B, recognized in Phase A); prints and writes COUNTS ONLY (no cell value,
no answer text). Expected (pre-registration section 2): searched-off Phase B cells turned to "named",
t4 30 (erratum table) and t5 32 (flips_t5_SQ.json, by_cell S0), and no other cell of those blocks.

Run from the repository root: python3 osf/methodology/v1_33/prereg/pg3_matcher_v1_33.py
"""
import csv
import hashlib
import io
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OUT = HERE / "pg3_matcher_v1_33.json"
SUBS = ("v19", "v20", "v21", "v22", "v23")
PAIRS = {
    "t4": (("v0.42-scoring-locked", "osf/v42/data/coded/{s}_phase_{p}.csv"),
           ("v0.45-scored", "osf/v45/sensitivity/t4_SQ/coded/{s}_phase_{p}.csv")),
    "t5": (("v0.45-scored", "osf/v45/data/coded/{s}_phase_{p}.csv"),
           ("v0.45-scored", "osf/v45/sensitivity/out/coded_t5/{s}_phase_{p}.csv")),
}
KEEP = ("call_id", "substrate", "brand", "model", "condition", "probe_id", "mentioned")


def show(ref, path):
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{ref}:{path}"], capture_output=True, check=True).stdout


def rows(data):
    """Phase B tables code `mentioned`, Phase A tables `recognized`; either is read as the cell's code."""
    out = {}
    for r in csv.DictReader(io.StringIO(data.decode("utf-8"))):
        code = r["mentioned"] if "mentioned" in r else r["recognized"]
        r = {k: r[k] for k in KEEP if k != "mentioned"}
        r["mentioned"] = code
        out[(r["call_id"], r["brand"])] = r
    return out


def main():
    rec = {"files": {}, "waves": {}}
    for wave, ((ref_a, pat_a), (ref_b, pat_b)) in PAIRS.items():
        diff = Counter()
        directions = Counter()
        only = 0
        for s in SUBS:
            for p in ("a", "b"):
                da, db = show(ref_a, pat_a.format(s=s, p=p)), show(ref_b, pat_b.format(s=s, p=p))
                rec["files"][f"{wave}|{ref_a}:{pat_a.format(s=s, p=p)}"] = hashlib.sha256(da).hexdigest()
                rec["files"][f"{wave}|{ref_b}:{pat_b.format(s=s, p=p)}"] = hashlib.sha256(db).hexdigest()
                A, B = rows(da), rows(db)
                only += len(set(A) ^ set(B))
                for k in set(A) & set(B):
                    if A[k]["mentioned"] != B[k]["mentioned"]:
                        r = A[k]
                        diff[f"{p.upper()}|{r['substrate']}|{r['brand']}|{r['model']}|{r['condition']}"] += 1
                        directions[f"{A[k]['mentioned']}->{B[k]['mentioned']}"] += 1
        s0b = {k: v for k, v in diff.items() if k.startswith("B|") and k.endswith("|S0")}
        rec["waves"][wave] = {"cells_differ": sum(diff.values()), "by_cell": dict(sorted(diff.items())),
                              "directions": dict(directions), "keys_in_one_table_only": only,
                              "phase_b_S0_cells_differ": sum(s0b.values()), "phase_b_S0_by_cell": dict(sorted(s0b.items()))}
    exp = {"t4": 30, "t5": 32}
    rec["expected_phase_b_S0"] = exp
    rec["PG3"] = "PASS" if all(rec["waves"][w]["phase_b_S0_cells_differ"] == exp[w]
                               and set(rec["waves"][w]["directions"]) <= {"0->1"}
                               and rec["waves"][w]["keys_in_one_table_only"] == 0 for w in exp) else "FAIL"
    OUT.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({w: {k: v for k, v in rec["waves"][w].items() if k != "by_cell"} for w in rec["waves"]},
                     indent=1, ensure_ascii=False))
    print("PG3", rec["PG3"])
    return 0 if rec["PG3"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
