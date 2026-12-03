#!/usr/bin/env python3
"""inputs_v1_30.py: v1.30 DRAFT r0 input manifest (hashes and counts only).

Pins every archived input of the two v1.30 method notes (Note A, score-change
split; Note B, transition tables) to a commit and a path, and records each
file's git blob id and SHA-256. It then counts units and waves: rows per wave,
units per substrate, which (substrate, brand) units appear in which waves,
models per wave, and coded Phase B rows per (substrate, model, condition, run).

Blindness (v1.30 r0 section 12): this script reads no value column beyond
counting its fields. It never sums `mentioned`, never reads k, pi, phi, C_P or
P as numbers, and computes no rate, change, band, rank, transition or split.
No network and no model call.

Usage:
  python3 inputs_v1_30.py [--repo /Users/pablou/aias] [--out inputs_v1_30.json]
"""
import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

SUBS = ("19", "20", "21", "22", "23")

# (label, ref, path). Refs are tags or commits; each is resolved to a commit.
PINNED = [
    ("t1_t3_three_wave_table", "v0.41-scoring-locked", "osf/v41/v41_three_wave_table.csv"),
    ("t1_t3_scorer", "v0.41-scoring-locked", "osf/v41/scripts/score_v41.py"),
    ("t4_brand_table_published", "v0.42-scoring-locked", "osf/v42/v42_brand_table.csv"),
    ("t4_verdicts_published", "v0.42-scoring-locked", "osf/v42/v42_verdicts.json"),
    ("t4_brand_table_corrected", "b3eb526", "osf/v42/v42_brand_table_corrected_2026-11-25.csv"),
    ("t4_erratum_2026_11_25", "b3eb526", "osf/v42/ERRATUM_2026-11-25.md"),
    ("t4_scorer", "v0.42-scoring-locked", "osf/v42/scripts/score_v0_42.py"),
    ("t4_coder", "v0.42-scoring-locked", "osf/v42/scripts/code_t4_v0_42.py"),
    ("t5_unit_table_published", "v0.45-scoring-locked", "osf/v45/v45_unit_table.csv"),
    ("t5_verdicts_published", "v0.45-scoring-locked", "osf/v45/v45_verdicts.json"),
    ("t5_unit_table_SQ", "v0.45-scored", "osf/v45/sensitivity/out/v45_unit_table_SQ.csv"),
    ("t5_flips_SQ", "v0.45-scored", "osf/v45/sensitivity/out/flips_t5_SQ.json"),
    ("t4_flips_SQ", "v0.45-scored", "osf/v45/sensitivity/t4_SQ/flips_t4_SQ.json"),
    ("SQ_recoder", "v0.45-scored", "osf/v45/sensitivity/quotes_v0_45.py"),
    ("t5_DEVIATIONS", "v0.45-scored", "osf/v45/anchor/DEVIATIONS.md"),
]
for s in SUBS:
    PINNED += [
        (f"t4_coded_published_v{s}", "v0.42-scoring-locked", f"osf/v42/data/coded/v{s}_phase_b.csv"),
        (f"t4_coded_SQ_v{s}", "v0.45-scored", f"osf/v45/sensitivity/t4_SQ/coded/v{s}_phase_b.csv"),
        (f"t5_coded_published_v{s}", "v0.45-scoring-locked", f"osf/v45/data/coded/v{s}_phase_b.csv"),
        (f"t5_coded_SQ_v{s}", "v0.45-scored", f"osf/v45/sensitivity/out/coded_t5/v{s}_phase_b.csv"),
    ]

# Records that sit outside the phase branches (hashed if present).
ON_DISK = [
    ("coding_note_v41_2026_11_25", "_worktrees/_runner_tmp/r1125/stage_note_v41/CODING_NOTE_2026-11-25.md"),
    ("coding_note_v20_2026_11_25", "_worktrees/_runner_tmp/r1125/stage_note_v20/CODING_NOTE_2026-11-25.md"),
]
TIE_ERRATA_REF = "0874027"   # branch audit-phase-nov30 (drafts, not posted at r0)
TIE_ERRATA = [
    "papers/phase_audit_2026-11-30/osf/v41/paper/ERRATUM_2026-11-30.md",
    "papers/phase_audit_2026-11-30/osf/methodology/v1_8/ERRATUM_TIES_2026-11-30.md",
    "papers/phase_audit_2026-11-30/corrections_log_rows_12-17_DRAFT.md",
]


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True,
                          capture_output=True).stdout


def blob(repo, ref, path):
    data = git(repo, "show", f"{ref}:{path}")
    return {"ref": ref,
            "commit": git(repo, "rev-parse", f"{ref}^{{commit}}").decode().strip(),
            "path": path,
            "blob": git(repo, "rev-parse", f"{ref}:{path}").decode().strip(),
            "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data)}, data


def sub_key(label):
    m = re.search(r"(19|20|21|22|23)\b", str(label))
    return m.group(1) if m else str(label)


def n_fields(cell):
    """Number of per-model entries in a k_per_model cell (the length only)."""
    cell = (cell or "").strip()
    if cell.startswith("["):
        return len(json.loads(cell))
    return len([x for x in re.split(r"[|;, ]+", cell) if x != ""])


def units(rows):
    return {(sub_key(r["substrate"]), r["brand"]) for r in rows}


def read_rows(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="/Users/pablou/aias")
    ap.add_argument("--out", default=str(Path(__file__).with_name("inputs_v1_30.json")))
    a = ap.parse_args()
    repo = Path(a.repo)

    inputs, data = [], {}
    for label, ref, path in PINNED:
        rec, raw = blob(repo, ref, path)
        rec["label"] = label
        inputs.append(rec)
        data[label] = raw
    on_disk = []
    for label, rel in ON_DISK:
        p = repo / rel
        on_disk.append({"label": label, "path": rel, "present": p.exists(),
                        "sha256": hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None})
    tie = []
    for path in TIE_ERRATA:
        rec, _ = blob(repo, TIE_ERRATA_REF, path)
        tie.append(rec)

    counts, checks = {}, {}
    # t1-t3: the v0.41 three-wave table (wave column; k_per_model length only)
    tw = read_rows(data["t1_t3_three_wave_table"])
    by_wave = defaultdict(list)
    for r in tw:
        by_wave[r["wave"]].append(r)
    wave_units = {w: units(rs) for w, rs in by_wave.items()}
    counts["three_wave_table"] = {
        "rows": len(tw),
        "rows_per_wave": {w: len(rs) for w, rs in sorted(by_wave.items())},
        "units_per_wave_per_substrate": {
            w: dict(sorted(Counter(s for s, _ in u).items())) for w, u in sorted(wave_units.items())},
        "models_per_row_per_wave": {
            w: dict(Counter(n_fields(r["k_per_model"]) for r in rs)) for w, rs in sorted(by_wave.items())},
    }
    t1u = wave_units.get("t1", set())
    # brands named in more than one substrate (by brand string)
    multi = Counter(b for _, b in t1u)
    counts["brands_in_more_than_one_substrate"] = sorted(b for b, n in multi.items() if n > 1)

    # t4 and t5 unit-level tables
    for label in ("t4_brand_table_published", "t4_brand_table_corrected",
                  "t5_unit_table_published", "t5_unit_table_SQ"):
        rows = read_rows(data[label])
        u = units(rows)
        counts[label] = {"rows": len(rows), "units": len(u),
                         "units_per_substrate": dict(sorted(Counter(s for s, _ in u).items())),
                         "columns": list(rows[0].keys()) if rows else []}
        checks[f"{label}_units_equal_t1"] = (u == t1u)
        checks[f"{label}_units_missing_vs_t1"] = sorted(map(list, t1u - u))
        checks[f"{label}_units_extra_vs_t1"] = sorted(map(list, u - t1u))
        if "t3_k_per_model" in counts[label]["columns"]:
            counts[label]["t3_models_per_row"] = dict(Counter(n_fields(r["t3_k_per_model"]) for r in rows))
    for w in sorted(wave_units):
        checks[f"three_wave_{w}_units_equal_t1"] = (wave_units[w] == t1u)

    # coded Phase B tables (t4, t5; published and S-Q): row counts only
    coded = {}
    for s in SUBS:
        for kind in ("t4_coded_published", "t4_coded_SQ", "t5_coded_published", "t5_coded_SQ"):
            rows = read_rows(data[f"{kind}_v{s}"])
            cells = Counter((r["model"], r["condition"], r["run"]) for r in rows)
            coded[f"{kind}_v{s}"] = {
                "rows": len(rows),
                "brands": len({r["brand"] for r in rows}),
                "probe_ids": len({r["probe_id"] for r in rows}),
                "models": sorted({r["model"] for r in rows}),
                "conditions": sorted({r["condition"] for r in rows}),
                "runs": sorted({r["run"] for r in rows}),
                "rows_per_model_condition_run": sorted(set(cells.values())),
                "answers_per_model_condition_run": sorted(set(
                    len({r["probe_id"] for r in rows if (r["model"], r["condition"], r["run"]) == c})
                    for c in cells)),
            }
            sub_units = {(s, r["brand"]) for r in rows}
            checks[f"{kind}_v{s}_brands_equal_t1"] = (sub_units == {u for u in t1u if u[0] == s})
            if kind.endswith("_SQ"):
                pub = read_rows(data[f"{kind.replace('_SQ', '_published')}_v{s}"])
                key = lambda r: (r["call_id"], r["brand"])
                checks[f"{kind}_v{s}_same_cells_as_published"] = (
                    sorted(map(key, rows)) == sorted(map(key, pub)))
    counts["coded_phase_b"] = coded

    out = {"script": "inputs_v1_30.py (v1.30 DRAFT r0)",
           "blindness": "hashes and counts only; no value column read as a number; "
                        "no rate, change, band, rank, transition or split computed",
           "inputs": inputs, "on_disk_records": on_disk,
           "tie_errata_drafts": {"ref": TIE_ERRATA_REF, "files": tie},
           "counts": counts, "checks": checks}
    Path(a.out).write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    bad = [k for k, v in checks.items() if v is False or (isinstance(v, list) and v)]
    print(f"inputs: {len(inputs)} pinned, {len(on_disk)} on disk, {len(tie)} tie-errata drafts")
    print("three-wave rows per wave:", counts["three_wave_table"]["rows_per_wave"])
    print("checks not passing:", bad if bad else "none")
    print("wrote", a.out)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
