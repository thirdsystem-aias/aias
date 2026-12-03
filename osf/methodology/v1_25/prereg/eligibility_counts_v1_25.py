#!/usr/bin/env python3
"""v1.25 (proposed) pre-lock check: can #35 (Coverage identity-load moderator, v1.19 H35) reach its locked floor of
45 units with t5 data? COUNTS OF ELIGIBLE UNITS ONLY.

What it computes: for the 72 trio units (v0.20, v0.21, v0.22), (a) whether Paper A (v1.12) rated the unit on Cov*
(the published `rated` flag only; no Cov* value is read into any statistic), and (b) whether the unit is
identity-load eligible (0 < pi_hat < 1, v1.19 D6) on t4 alone, t5 alone and t4 + t5 pooled. It prints counts and
per-category counts. It never computes or prints an IL value, a Cov* value, a correlation or any outcome.

Inputs are read from git objects (never from another lane's worktree):
  v1.19-paper           osf/methodology/v1_19/scripts/score_v1_19.py, osf/methodology/v1_12/scripts/score_v1_12.py
                        (imported unchanged: il_from_t4, load_channels, t4_excluded, read_t4_coded)
  v1.12                 osf/methodology/v1_12/v112_unit_table.csv (Paper A's unit table)
  v0.42-scoring-locked  osf/v42/data/t4_raw.jsonl, osf/v42/data/coded/*, osf/v42/prereg/probes_v0_42.jsonl
  v0.45-scored          osf/v45/data/t5_raw.jsonl, osf/v45/data/coded/*
Usage: python3 eligibility_counts_v1_25.py --repo ~/aias --cache DIR --out FILE.json
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

REFS = {
    "v1.19-paper": ["osf/methodology/v1_19/scripts/score_v1_19.py", "osf/methodology/v1_12/scripts/score_v1_12.py"],
    "v1.12": ["osf/methodology/v1_12/v112_unit_table.csv"],
    "v0.42-scoring-locked": ["osf/v42/data/t4_raw.jsonl", "osf/v42/prereg/probes_v0_42.jsonl"]
    + [f"osf/v42/data/coded/v{n}_phase_{p}.csv" for n in (19, 20, 21, 22, 23) for p in "ab"],
    "v0.45-scored": ["osf/v45/data/t5_raw.jsonl"]
    + [f"osf/v45/data/coded/v{n}_phase_{p}.csv" for n in (19, 20, 21, 22, 23) for p in "ab"],
}
TRIO = ("v0.20", "v0.21", "v0.22")
FLOOR = 45


def extract(repo, cache):
    rec = {}
    for ref, paths in REFS.items():
        commit = subprocess.check_output(["git", "-C", str(repo), "rev-parse", ref + "^{commit}"], text=True).strip()
        for p in paths:
            dest = cache / ref / p
            dest.parent.mkdir(parents=True, exist_ok=True)
            data = subprocess.check_output(["git", "-C", str(repo), "show", f"{commit}:{p}"])
            dest.write_bytes(data)
            rec[f"{ref}:{p}"] = {"commit": commit, "sha256": hashlib.sha256(data).hexdigest()}
    return rec


def count(il, rated):
    elig = {k for k, v in il.items() if 0 < v["pi_hat"] < 1}
    both = elig & rated
    return {"eligible_il_units": len(elig), "eligible_and_cov_rated": len(both),
            "per_category": {s: sum(1 for k in both if k[0] == s) for s in TRIO},
            "reaches_floor_45": len(both) >= FLOOR and all(sum(1 for k in both if k[0] == s) >= 5 for s in TRIO)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    repo, cache = Path(a.repo).expanduser(), Path(a.cache).expanduser()
    inputs = extract(repo, cache)
    root = cache / "v1.19-paper"
    sys.path.insert(0, str(root / "osf/methodology/v1_12/scripts"))
    sys.path.insert(0, str(root / "osf/methodology/v1_19/scripts"))
    import score_v1_19 as B  # noqa: E402  (v1.19's locked scorer, imported unchanged)
    A = B.A
    ut = A.read_csv_rows(cache / "v1.12/osf/methodology/v1_12/v112_unit_table.csv")
    units = sorted((r["substrate"], r["brand"]) for r in ut)
    trio_units = [u for u in units if u[0] in TRIO]
    rated = {(r["substrate"], r["brand"]) for r in ut if r["substrate"] in TRIO and str(r["rated"]) in ("1", "True", "true")}
    chan = B.load_channels(cache / "v0.42-scoring-locked/osf/v42/prereg/probes_v0_42.jsonl")
    waves = {}
    for w, ref, raw, coded in (("t4", "v0.42-scoring-locked", "osf/v42/data/t4_raw.jsonl", "osf/v42/data/coded"),
                               ("t5", "v0.45-scored", "osf/v45/data/t5_raw.jsonl", "osf/v45/data/coded")):
        excl, _win = A.t4_excluded(A.read_jsonl(cache / ref / raw))
        _ca, cb = A.read_t4_coded(cache / ref / coded)
        waves[w] = (excl, cb)
    out = {"what": "counts of eligible units only (no IL value, no Cov* value, no statistic)",
           "trio_units": len(trio_units), "trio_cov_rated_paperA": len(rated),
           "trio_cov_rated_per_category": {s: sum(1 for k in rated if k[0] == s) for s in TRIO},
           "max_possible_n": len(rated), "floor": FLOOR, "inputs": inputs}
    for w, (excl, cb) in waves.items():
        out[w] = count(B.il_from_t4(cb, chan, units, list(A.T4_N3), excl), rated)
        out[w]["excluded_calls"] = len(excl)
    pooled_rows, pooled_excl = [], set()
    for w, (excl, cb) in waves.items():
        for r in cb:
            r2 = dict(r)
            r2["call_id"] = f"{w}|{r['call_id']}"
            pooled_rows.append(r2)
        pooled_excl |= {f"{w}|{c}" for c in excl}
    out["t4_t5_pooled"] = count(B.il_from_t4(pooled_rows, chan, units, list(A.T4_N3), pooled_excl), rated)
    Path(a.out).write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "inputs"}, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
