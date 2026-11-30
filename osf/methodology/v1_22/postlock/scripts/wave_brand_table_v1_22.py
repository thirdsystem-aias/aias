#!/usr/bin/env python3
"""v1.22 post-lock pipeline: a wave's brand table in v0.42's schema (written 2026-11-29, before any t5 answer exists).

Why this file exists. v1.22 section 2 computes P_t5 and C*_t5 "by v1.13 section 2.2's formulas on t5's brand table".
v1.13's formulas (score_v1_13.p_t4 / c_star_t4, imported by score_v1_22.load_wave_real) read v0.42's brand-table
columns pi_N3_<c>, phi_N3_<c>, phi_partition_N3_<c> for c in S0, S1. v0.45's scorer writes no table in that schema:
its v45_unit_table.csv carries pi_t5_S0, pi_t5_S1, phi_t5_S0 and phi_partition_t5_S0 only (no phi on S1, which
HB4's S1 leg needs). This script writes the table v1.13's formulas expect, with v0.42's OWN functions
(score_v0_42.manipulation_checks, excluded_set, Data, brand_rows, write_outputs -- the same code v0.42 used for
t4's table and v0.45 uses for t5), taken from the v0.45 tag tree that score_v1_22.load_v045 already extracts.
No formula is written here.

Checks (all printed and written to <out>.check.json):
  * --reproduce-t4: on t4's archived raw + coded tables the output must equal osf/v42/v42_brand_table.csv byte for
    byte (the table Paper A and B-P1 read);
  * --v045-unit-table: for every brand, pi_N3_S0 / pi_N3_S1 / phi_N3_S0 / phi_partition_N3_S0 equal v0.45's
    pi_t5_S0 / pi_t5_S1 / phi_t5_S0 / phi_partition_t5_S0 (tolerance 1e-12) -- binding only when v0.45 excluded no
    model (v0.45's pi uses the models common to both waves; v0.42's N3 columns are always on all of N3, v0.42 N17);
    otherwise reported, not failed.

Usage
  python3 wave_brand_table_v1_22.py --raw T5_RAW --coded T5_CODED_DIR --out OUT.csv --v045-unit-table CSV
         --v045-verdicts JSON
  python3 wave_brand_table_v1_22.py --raw T4_RAW --coded T4_CODED_DIR --out OUT.csv --reproduce-t4 V42_TABLE
Computes no v1.22 statistic.
"""
import argparse
import csv
import hashlib
import json
import math
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASE = HERE.parents[1]
sys.path.insert(0, str(PHASE / "scripts"))
import score_v1_22 as S122  # noqa: E402  (locked scorer; only its load_v045 is used here)

TOL = 1e-12
CHECK_COLS = (("pi_N3_S0", "pi_t5_S0"), ("pi_N3_S1", "pi_t5_S1"), ("phi_N3_S0", "phi_t5_S0"))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def build(raw_path, coded_dir, out_csv):
    SC = S122.load_v045()
    S42, C = SC.S, SC.C
    raw = C.read_raw(raw_path)
    A_, B_ = C.read_tables(coded_dir)
    calls = C.dedupe_calls(raw)
    mcs, served_excl = S42.manipulation_checks(calls)
    excl = S42.excluded_set(mcs["MC_Complete"])
    t3 = S42.load_t3_table()
    D = S42.Data(list(t3), A_, B_, excluded=served_excl)
    rows = S42.brand_rows(D, t3, excl)
    Path(out_csv).parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="v122_bt_") as d:
        S42.write_outputs({}, rows, Path(d) / "unused_verdicts.json", out_csv)
    return {"rows": len(rows), "served_excluded_calls": len(served_excl),
            "drop_rule_excluded": sorted(f"{m}|{c}" for m, c in excl),
            "v045_commit": S122._V045["commit"], "v042_scorer_sha256": sha(Path(S42.__file__)),
            "inputs_sha256": {"raw": sha(raw_path), **{p.name: sha(p) for p in sorted(Path(coded_dir).glob("*.csv"))}},
            "output_sha256": sha(out_csv)}


def _num(v):
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def check_v045(out_csv, unit_table, full_panel=True):
    mine = {(r["substrate"], r["brand"]): r for r in csv.DictReader(open(out_csv, newline="", encoding="utf-8"))}
    theirs = {(r["substrate"], r["brand"]): r for r in csv.DictReader(open(unit_table, newline="", encoding="utf-8"))}
    bad, n = [], 0
    for k, t in theirs.items():
        m = mine.get(k)
        if m is None:
            bad.append((k, "brand missing from the built table"))
            continue
        for a, b in CHECK_COLS:
            x, y = _num(m.get(a)), _num(t.get(b))
            if x is None and y is None:
                continue
            n += 1
            if x is None or y is None or abs(x - y) > TOL:
                bad.append((k, a, x, b, y))
        pa, pb = (m.get("phi_partition_N3_S0") or ""), (t.get("phi_partition_t5_S0") or "")
        if pa != pb:
            bad.append((k, "phi_partition_N3_S0", pa, "phi_partition_t5_S0", pb))
    return {"compared_values": n, "brands": len(theirs), "mismatches": [str(b) for b in bad[:20]],
            "n_mismatches": len(bad), "binding": full_panel, "passed": (not bad) if full_panel else None,
            "v045_unit_table_sha256": sha(unit_table)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--raw", required=True)
    ap.add_argument("--coded", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--v045-unit-table")
    ap.add_argument("--v045-verdicts", help="v45_verdicts.json: its models_excluded decides whether the check binds")
    ap.add_argument("--reproduce-t4", metavar="V42_TABLE")
    a = ap.parse_args(argv)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    rec = {"script": "wave_brand_table_v1_22.py", "script_sha256": sha(__file__), "build": build(a.raw, a.coded, a.out)}
    ok = True
    if a.reproduce_t4:
        same = Path(a.out).read_bytes() == Path(a.reproduce_t4).read_bytes()
        rec["reproduce_t4"] = {"passed": same, "reference": str(a.reproduce_t4), "reference_sha256": sha(a.reproduce_t4)}
        ok &= same
    if a.v045_unit_table:
        full = True
        if a.v045_verdicts:
            ex = (json.load(open(a.v045_verdicts, encoding="utf-8")).get("models_excluded") or {})
            full = not (ex.get("t4") or ex.get("t5"))
        rec["v045_check"] = check_v045(a.out, a.v045_unit_table, full)
        ok &= rec["v045_check"]["passed"] is not False
    Path(str(a.out) + ".check.json").write_text(json.dumps(rec, indent=2, default=str), encoding="utf-8")
    print(json.dumps({**{k: v for k, v in rec.items() if k != "build"}, "rows": rec["build"]["rows"]}, default=str))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
