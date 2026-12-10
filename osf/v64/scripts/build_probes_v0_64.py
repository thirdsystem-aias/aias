#!/usr/bin/env python3
"""build_probes_v0_64.py -- AIAS(TM) v0.64 "Muse Spark" (r2): the probe file, one row per call, 454 rows in
collection order (PRE_REGISTRATION_v0_64.md sections 4.1, 4.2; checks MC_Probes and MC_Design of section 2.7).

Fork of osf/v46/scripts/build_probes_v0_46.py by import (its functions are used unchanged): live units, registries,
OPEN / LIST templates, briefs, cyclic Latin squares, brief rotation. New: the one-model matrix and the seed 640010.
  Part 1 (blocks M1, M2, M3, M4): the rows of osf/v45/prereg/probes_v0_45.jsonl, the source rows copied field for
      field (the builder asserts the SHA-256 of the source file and, per call, that the prompt and every source field
      equal the source row); M1-M3 = the 30 Phase B rows, runs 1, 2, 3; M4 = the 112 Phase A rows, run 1.
  Part 2 (blocks C1, C2, C3): v0.46's final named-to-chosen design (Stage 1 manuscript r10, commit 0f63f07b): C1 LIST
      Latin square 1 (90), C2 OPEN (72), C3 LIST Latin square 2 (90); new squares (seed 640010).
Deterministic; NEVER calls a model API. Writes probes_v0_64.jsonl and probes_v0_64.sha256.

FILE (review W36 item 19): ONE file, probes_v0_64.jsonl: the first 142 lines are osf/v45/prereg/probes_v0_45.jsonl byte for
byte and in order (source SHA-256 asserted, line identity asserted), then the 252 Part 2 rows. The 202 Part 1 calls
are derived from the 142 lines (probe_rows_v0_64.expand_part1). No separate part1 file is written.

Usage: python3 build_probes_v0_64.py [--check] [--out PATH]
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "v46" / "scripts"))
import config_v0_64 as CFG  # noqa: E402
import probe_rows_v0_64 as PR1  # noqa: E402
import build_probes_v0_46 as B  # noqa: E402  (unchanged: registries, templates, squares)

ROOT = B.ROOT
SRC_PROBES = ROOT / "osf/v45/prereg/probes_v0_45.jsonl"
OUT_DEFAULT = ROOT / "osf/v64/prereg" / CFG.PROBES_NAME
SLOT = "M1_muse"          # the single model slot of this study
PHASE = CFG.PHASE


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def source_rows():
    """The v0.45 probe rows, after asserting the source file's SHA-256 (MC_Probes)."""
    raw = SRC_PROBES.read_bytes()
    got = sha256_bytes(raw)
    if got != CFG.PROBES_V45_SHA256:
        raise SystemExit(f"[v64] MC_Probes FAIL: {SRC_PROBES} sha256 {got} != {CFG.PROBES_V45_SHA256}")
    return [json.loads(ln) for ln in raw.split(b"\n") if ln.strip()]


def part1_rows():
    return PR1.expand_part1(source_rows(), SLOT)


def part2_rows(fisker_defunct=B.FISKER_DEFUNCT_DEFAULT, seed=CFG.SEED_SQUARES):
    """v0.46's build_choice_rows with one slot and the new seed (same loops, same RNG order, same templates)."""
    live = B.live_units(fisker_defunct)
    rng = np.random.default_rng(seed)
    rows = []
    for cat, _sub, item in B.CATEGORIES:
        for sq in range(1, CFG.N_SQUARES + 1):
            units = live[cat]
            L = len(units)
            orders = B.cyclic_latin_square(units, rng)
            briefs = B.assign_briefs(L, 0)          # L = 24 and 18 are multiples of 3: no rotation offset
            assert L % 3 == 0
            for r, (order, brief) in enumerate(zip(orders, briefs), start=1):
                opts = "\n".join(f"- {b}" for b in order)
                rows.append({
                    "phase": PHASE, "part": "choice", "block": "C1" if sq == 1 else "C3", "condition": "LIST",
                    "category": cat, "substrate": B.CAT_SUB[cat], "model_slot": SLOT, "brief": brief, "square": sq,
                    "row": r, "run": None, "L": L, "order": order,
                    "probe_id": f"LIST__{cat}__{SLOT}__s{sq}__r{r:02d}", "system": None,
                    "prompt": B.LIST_TEMPLATE.format(item=item, need=B.BRIEF_TEXT[brief], options=opts)})
        for brief in B.BRIEF_IDS:
            for run in range(1, CFG.OPEN_RUNS + 1):
                rows.append({
                    "phase": PHASE, "part": "choice", "block": "C2", "condition": "OPEN", "category": cat,
                    "substrate": B.CAT_SUB[cat], "model_slot": SLOT, "brief": brief, "square": None, "row": None,
                    "run": run, "L": None, "order": None,
                    "probe_id": f"OPEN__{cat}__{SLOT}__{brief}__run{run}", "system": None,
                    "prompt": B.OPEN_TEMPLATE.format(item=item, need=B.BRIEF_TEXT[brief])})
    cat_ix = {c: i for i, (c, _, _) in enumerate(B.CATEGORIES)}
    rows.sort(key=lambda d: (d["block"], cat_ix[d["category"]], B.BRIEF_IDS.index(d["brief"]),
                             d["square"] or 0, d["row"] or 0, d["run"] or 0))
    return rows


def dump_row(d):
    return json.dumps(d, ensure_ascii=False, sort_keys=True, separators=(", ", ": "))


def build(fisker_defunct=B.FISKER_DEFUNCT_DEFAULT):
    """(file bytes, rows). FILE = v0.45's 142 lines byte for byte and in order, then the 252 Part 2 rows (seq 203..454).
    rows = the 454 CALL rows in collection order (Part 1 derived from the 142 lines), for the checks."""
    src_bytes = SRC_PROBES.read_bytes()
    source_rows()                                   # asserts the source SHA-256
    if not src_bytes.endswith(b"\n"):
        src_bytes += b"\n"
    p2 = part2_rows(fisker_defunct)
    for i, r in enumerate(p2, start=CFG.PART1_CALLS + 1):
        r["seq"] = i
    body = src_bytes + "\n".join(dump_row(d) for d in p2).encode("utf-8") + b"\n"
    return body, part1_rows() + p2


def line_identity(body):
    """MC_Probes / G1: the first 142 lines of the file equal the source file's lines (line by line, in order)."""
    got = body.split(b"\n")[:142]
    want = SRC_PROBES.read_bytes().split(b"\n")[:142]
    return [] if got == want else ["the first 142 lines differ from osf/v45/prereg/probes_v0_45.jsonl"]


# --------------------------------------------------------------------------- checks
def mc_design(choice_rows, fisker_defunct=B.FISKER_DEFUNCT_DEFAULT):
    """MC_Design (one model): every live unit at every position exactly once per Latin square and category; brief
    counts; LIST 180 and OPEN 72. Returns failures (empty = pass). v0.46's logic with one slot."""
    live = B.live_units(fisker_defunct)
    fails, sq = [], {}
    for d in choice_rows:
        if d["condition"] == "LIST":
            sq.setdefault((d["category"], d["square"]), []).append(d)
    for (cat, s), rs in sorted(sq.items()):
        L = len(live[cat])
        if len(rs) != L:
            fails.append(f"{cat}/sq{s}: {len(rs)} rows != {L}")
            continue
        for pos in range(L):
            if sorted(r["order"][pos] for r in rs) != sorted(live[cat]):
                fails.append(f"{cat}/sq{s}: position {pos + 1} is not a permutation of the live units")
        for r in rs:
            if sorted(r["order"]) != sorted(live[cat]):
                fails.append(f"{cat}/sq{s}/row{r['row']}: order is not a permutation")
        counts = sorted(sum(1 for r in rs if r["brief"] == b) for b in B.BRIEF_IDS)
        want = sorted([L // 3 + (1 if k < L % 3 else 0) for k in range(3)])
        if counts != want:
            fails.append(f"{cat}/sq{s}: brief counts {counts} != {want}")
    n_live = sum(len(v) for v in live.values())
    n_list = sum(1 for d in choice_rows if d["condition"] == "LIST")
    n_open = sum(1 for d in choice_rows if d["condition"] == "OPEN")
    if n_list != CFG.N_SQUARES * n_live:
        fails.append(f"LIST {n_list} != {CFG.N_SQUARES * n_live}")
    if n_open != len(B.CATEGORIES) * len(B.BRIEFS) * CFG.OPEN_RUNS:
        fails.append(f"OPEN {n_open} != 72")
    if fisker_defunct and any("Fisker" in (d.get("order") or []) for d in choice_rows):
        fails.append("Fisker is on a LIST although it is Cell D")
    return fails


def mc_probes(rows):
    """MC_Probes: Part 1 prompts and source fields equal the v0.45 source rows; Part 2 prompts equal v0.46's templates."""
    fails = []
    src = {(r["substrate"], r["phase"], r["probe_id"]): r for r in source_rows()}
    for r in rows:
        if r["part"] != "predictor":
            continue
        s = src.get((r["substrate"], r["phase"], r["probe_id"]))
        if s is None:
            fails.append(f"seq {r['seq']}: no source row")
            continue
        if r["prompt"] != s["prompt"]:
            fails.append(f"seq {r['seq']}: prompt differs from the source row")
        for k, v in s.items():
            if r.get(k) != v:
                fails.append(f"seq {r['seq']}: field {k} differs from the source row")
    item = dict((c, i) for c, _s, i in B.CATEGORIES)
    for r in rows:
        if r["part"] != "choice":
            continue
        need = B.BRIEF_TEXT[r["brief"]]
        if r["condition"] == "OPEN":
            want = B.OPEN_TEMPLATE.format(item=item[r["category"]], need=need)
        else:
            want = B.LIST_TEMPLATE.format(item=item[r["category"]], need=need,
                                          options="\n".join(f"- {b}" for b in r["order"]))
        if r["prompt"] != want:
            fails.append(f"seq {r['seq']}: choice prompt differs from v0.46's template")
        if r["system"] is not None:
            fails.append(f"seq {r['seq']}: a system prompt is set")
    return fails


def block_counts(rows):
    out = {b: 0 for b in CFG.BLOCK_ORDER}
    for r in rows:
        out[r["block"]] += 1
    return out


def check_all(rows):
    fails = mc_probes(rows)
    fails += mc_design([r for r in rows if r["part"] == "choice"])
    if block_counts(rows) != CFG.EXPECTED_BLOCKS:
        fails.append(f"block counts {block_counts(rows)} != {CFG.EXPECTED_BLOCKS}")
    if len(rows) != CFG.EXPECTED_TOTAL:
        fails.append(f"{len(rows)} rows != {CFG.EXPECTED_TOTAL}")
    if len({r["seq"] for r in rows}) != len(rows):
        fails.append("duplicate seq")
    ids = [call_id_of(r) for r in rows]
    if len(set(ids)) != len(ids):
        fails.append("duplicate call ids")
    return fails


def call_id_of(r, model_id="MODEL"):
    """The raw file's call_id: t4's form for Part 1, v0.46's `probe_id|model` for Part 2."""
    if r["part"] == "predictor":
        return f"{r['substrate']}|{r['phase']}|{r['probe_id']}|{model_id}|S0|{r['run']}"
    return f"{r['probe_id']}|{model_id}"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=str(OUT_DEFAULT))
    ap.add_argument("--check", action="store_true", help="build in memory only; do not write")
    a = ap.parse_args(argv)
    body, rows = build()
    fails = check_all(rows) + line_identity(body)
    sha = sha256_bytes(body)
    print(f"[v64] D7: Fisker {'Cell D' if B.FISKER_DEFUNCT_DEFAULT else 'live'} (v0.46 D7 record, carried)")
    print(f"[v64] rows {len(rows)}; calls per block {json.dumps(block_counts(rows))}")
    print(f"[v64] MC_Probes + MC_Design {'PASS' if not fails else 'FAIL: ' + '; '.join(fails[:5])}")
    print(f"[v64] probe file sha256 {sha}")
    if fails:
        return 1
    if not a.check:
        out = Path(a.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(body)
        out.with_suffix(".sha256").write_text(f"{sha}  {out.name}\n", encoding="utf-8")
        print(f"[v64] wrote {out} and {out.with_suffix('.sha256').name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
