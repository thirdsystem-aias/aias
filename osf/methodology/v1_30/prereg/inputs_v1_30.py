#!/usr/bin/env python3
"""inputs_v1_30.py: v1.30 input manifest (hashes and counts only). Revised for DRAFT r1.

Pins every archived input of the two v1.30 method notes (Note A, score-change
split; Note B, transition tables) to a commit and a path and records each
file's git blob id and SHA-256. It counts units and waves: rows per wave, units
per substrate, which (substrate, brand) units appear in which waves, models per
wave, coded Phase B rows per (substrate, model, condition, run), and for v0.32
rows, slots, questions and answers per slot in each arm.

r1 changes (review R30, item S9 and B3): the two verdict files of v0.42 and
v0.45 are no longer pinned (the study reads no verdict); v0.32's Phase A and
Phase B files, its pre-registration content and its verdict file (read only by
gate G8 for the per-unit, per-slot counts) are pinned; `--import` copies every
record that sits on an untagged commit or outside git into prereg/imported/,
and every run checks those copies byte for byte against their sources.

Blindness (v1.30 section 12): no value column is read as a number; the script
never sums `mentioned` or counts, never reads k, pi, phi, C_P, P or CPC, and
computes no rate, change, band, rank, transition or split. No network, no model.

Usage:
  python3 inputs_v1_30.py [--repo /Users/pablou/aias] [--out inputs_v1_30.json] [--import]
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
HERE = Path(__file__).resolve().parent
IMPORTED = HERE / "imported"

# (label, ref, path). Refs are tags or commits; each is resolved to a commit.
PINNED = [
    ("t1_t3_three_wave_table", "v0.41-scoring-locked", "osf/v41/v41_three_wave_table.csv"),
    ("t1_t3_scorer", "v0.41-scoring-locked", "osf/v41/scripts/score_v41.py"),
    ("t4_brand_table_published", "v0.42-scoring-locked", "osf/v42/v42_brand_table.csv"),
    ("t4_brand_table_corrected", "b3eb526", "osf/v42/v42_brand_table_corrected_2026-11-25.csv"),
    ("t4_erratum_2026_11_25", "b3eb526", "osf/v42/ERRATUM_2026-11-25.md"),
    ("t4_scorer", "v0.42-scoring-locked", "osf/v42/scripts/score_v0_42.py"),
    ("t4_coder", "v0.42-scoring-locked", "osf/v42/scripts/code_t4_v0_42.py"),
    ("t5_unit_table_published", "v0.45-scoring-locked", "osf/v45/v45_unit_table.csv"),
    ("t5_unit_table_SQ", "v0.45-scored", "osf/v45/sensitivity/out/v45_unit_table_SQ.csv"),
    ("t5_flips_SQ", "v0.45-scored", "osf/v45/sensitivity/out/flips_t5_SQ.json"),
    ("t4_flips_SQ", "v0.45-scored", "osf/v45/sensitivity/t4_SQ/flips_t4_SQ.json"),
    ("SQ_recoder", "v0.45-scored", "osf/v45/sensitivity/quotes_v0_45.py"),
    ("t5_DEVIATIONS_record", "v0.45-scored", "osf/v45/anchor/DEVIATIONS.md"),
    ("v032_prereg_content_r2", "v0.32-prereg-r2", "prereg/v0_32_cpc_version_stability_content.py"),
    ("v032_phase_a_A", "e28c456", "osf/v32/data/phase_a_A.csv"),
    ("v032_phase_a_B", "e28c456", "osf/v32/data/phase_a_B.csv"),
    ("v032_phase_b_A", "e28c456", "osf/v32/data/phase_b_A.csv"),
    ("v032_phase_b_B", "e28c456", "osf/v32/data/phase_b_B.csv"),
    ("v032_verdicts_gate_G8_only", "e500894", "osf/v32/v32_verdicts.json"),
]
for s in SUBS:
    PINNED += [
        (f"t4_coded_published_v{s}", "v0.42-scoring-locked", f"osf/v42/data/coded/v{s}_phase_b.csv"),
        (f"t4_coded_SQ_v{s}", "v0.45-scored", f"osf/v45/sensitivity/t4_SQ/coded/v{s}_phase_b.csv"),
        (f"t5_coded_published_v{s}", "v0.45-scoring-locked", f"osf/v45/data/coded/v{s}_phase_b.csv"),
        (f"t5_coded_SQ_v{s}", "v0.45-scored", f"osf/v45/sensitivity/out/coded_t5/v{s}_phase_b.csv"),
    ]

TIE_ERRATA_REF = "0874027"   # branch audit-phase-nov30 (drafts, not posted at r1)
TIE_ERRATA = [
    "papers/phase_audit_2026-11-30/osf/v41/paper/ERRATUM_2026-11-30.md",
    "papers/phase_audit_2026-11-30/osf/methodology/v1_8/ERRATUM_TIES_2026-11-30.md",
    "papers/phase_audit_2026-11-30/corrections_log_rows_12-17_DRAFT.md",
]
# Records outside git (the runner's staging copies).
ON_DISK = [
    ("coding_note_v41_2026_11_25", "_worktrees/_runner_tmp/r1125/stage_note_v41/CODING_NOTE_2026-11-25.md"),
    ("coding_note_v20_2026_11_25", "_worktrees/_runner_tmp/r1125/stage_note_v20/CODING_NOTE_2026-11-25.md"),
]
# What goes into prereg/imported/ (untagged commits and files outside git): (label, imported name).
IMPORT_FROM_GIT = {
    "t4_brand_table_corrected": "v42_brand_table_corrected_2026-11-25.csv",
    "t4_erratum_2026_11_25": "v42_ERRATUM_2026-11-25.md",
    "v032_phase_a_A": "v32_phase_a_A.csv",
    "v032_phase_a_B": "v32_phase_a_B.csv",
    "v032_phase_b_A": "v32_phase_b_A.csv",
    "v032_phase_b_B": "v32_phase_b_B.csv",
    "v032_verdicts_gate_G8_only": "v32_verdicts.json",
}
IMPORT_TIE_NAMES = ["v41_paper_ERRATUM_2026-11-30_DRAFT.md", "v1_8_ERRATUM_TIES_2026-11-30_DRAFT.md",
                    "corrections_log_rows_12-17_DRAFT.md"]
IMPORT_DISK_NAMES = {"coding_note_v41_2026_11_25": "v41_CODING_NOTE_2026-11-25.md",
                     "coding_note_v20_2026_11_25": "v20_CODING_NOTE_2026-11-25.md"}


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True).stdout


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
    ap.add_argument("--out", default=str(HERE / "inputs_v1_30.json"))
    ap.add_argument("--import", dest="do_import", action="store_true",
                    help="write the copies into prereg/imported/ (idempotent)")
    a = ap.parse_args()
    repo = Path(a.repo)

    inputs, data = [], {}
    for label, ref, path in PINNED:
        rec, raw = blob(repo, ref, path)
        rec["label"] = label
        inputs.append(rec)
        data[label] = raw
    tie, tie_raw = [], []
    for path in TIE_ERRATA:
        rec, raw = blob(repo, TIE_ERRATA_REF, path)
        tie.append(rec)
        tie_raw.append(raw)
    on_disk, disk_raw = [], {}
    for label, rel in ON_DISK:
        p = repo / rel
        raw = p.read_bytes() if p.exists() else None
        disk_raw[label] = raw
        on_disk.append({"label": label, "path": rel, "present": raw is not None,
                        "sha256": hashlib.sha256(raw).hexdigest() if raw is not None else None})

    # prereg/imported/: copies of records on untagged commits or outside git
    planned = [(name, data[label]) for label, name in IMPORT_FROM_GIT.items()]
    planned += list(zip(IMPORT_TIE_NAMES, tie_raw))
    planned += [(name, disk_raw[label]) for label, name in IMPORT_DISK_NAMES.items()]
    if a.do_import:
        IMPORTED.mkdir(exist_ok=True)
        for name, raw in planned:
            (IMPORTED / name).write_bytes(raw)
    imported = []
    for name, raw in planned:
        p = IMPORTED / name
        here = p.read_bytes() if p.exists() else None
        imported.append({"file": f"prereg/imported/{name}", "sha256": hashlib.sha256(raw).hexdigest(),
                         "present": here is not None, "equals_source": here == raw})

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
    multi = defaultdict(list)
    for s, b in sorted(t1u):
        multi[b].append(s)
    counts["brands_in_more_than_one_substrate"] = {b: v for b, v in multi.items() if len(v) > 1}
    for w in sorted(wave_units):
        checks[f"three_wave_{w}_units_equal_t1"] = (wave_units[w] == t1u)

    for label in ("t4_brand_table_published", "t4_brand_table_corrected",
                  "t5_unit_table_published", "t5_unit_table_SQ"):
        rows = read_rows(data[label])
        u = units(rows)
        counts[label] = {"rows": len(rows), "units": len(u),
                         "units_per_substrate": dict(sorted(Counter(s for s, _ in u).items())),
                         "columns": list(rows[0].keys()) if rows else []}
        checks[f"{label}_units_equal_t1"] = (u == t1u)
        if "t3_k_per_model" in counts[label]["columns"]:
            counts[label]["t3_models_per_row"] = dict(Counter(n_fields(r["t3_k_per_model"]) for r in rows))

    coded = {}
    for s in SUBS:
        for kind in ("t4_coded_published", "t4_coded_SQ", "t5_coded_published", "t5_coded_SQ"):
            rows = read_rows(data[f"{kind}_v{s}"])
            cells = Counter((r["model"], r["condition"], r["run"]) for r in rows)
            answers = defaultdict(set)
            for r in rows:
                answers[(r["model"], r["condition"], r["run"])].add(r["probe_id"])
            coded[f"{kind}_v{s}"] = {
                "rows": len(rows), "brands": len({r["brand"] for r in rows}),
                "probe_ids": len({r["probe_id"] for r in rows}),
                "models": sorted({r["model"] for r in rows}),
                "conditions": sorted({r["condition"] for r in rows}),
                "runs": sorted({r["run"] for r in rows}),
                "rows_per_model_condition_run": sorted(set(cells.values())),
                "answers_per_model_condition_run": sorted({len(v) for v in answers.values()}),
            }
            checks[f"{kind}_v{s}_brands_equal_t1"] = (
                {(s, r["brand"]) for r in rows} == {u for u in t1u if u[0] == s})
            if kind.endswith("_SQ"):
                pub = read_rows(data[f"{kind.replace('_SQ', '_published')}_v{s}"])
                key = lambda r: (r["call_id"], r["brand"])
                checks[f"{kind}_v{s}_same_cells_as_published"] = (
                    sorted(map(key, rows)) == sorted(map(key, pub)))
    counts["coded_phase_b"] = coded

    # v0.32: two arms on the v0.22 registry (rows, slots, questions, answers per slot)
    v32 = {}
    for arm in ("A", "B"):
        for ph in ("a", "b"):
            rows = read_rows(data[f"v032_phase_{ph}_{arm}"])
            rec = {"rows": len(rows), "columns": list(rows[0].keys()) if rows else []}
            for k in ("slot", "model_id", "frame_id", "brand", "arm"):
                if rows and k in rows[0]:
                    rec[f"distinct_{k}"] = len({r[k] for r in rows})
            if ph == "b":
                per_slot = Counter(r["slot"] for r in rows)
                rec["answers_per_slot"] = sorted(set(per_slot.values()))
                rec["answers_per_frame"] = sorted(set(Counter(r["frame_id"] for r in rows).values()))
            v32[f"phase_{ph}_{arm}"] = rec
    v32_units = sorted(json.loads(data["v032_verdicts_gate_G8_only"])["per_brand_cpc"].keys())  # keys only
    v32["registry_units"] = len(v32_units)
    counts["v032"] = v32
    checks["v032_units_equal_omnibus_v0_22"] = (set(v32_units) == {b for s, b in t1u if s == "22"})
    checks["v032_phase_b_36_answers_per_arm"] = all(v32[f"phase_b_{x}"]["rows"] == 36 for x in "AB")
    checks["v032_phase_b_6_answers_per_slot"] = all(v32[f"phase_b_{x}"]["answers_per_slot"] == [6] for x in "AB")
    checks["imported_copies_present_and_equal"] = all(i["present"] and i["equals_source"] for i in imported)

    out = {"script": "inputs_v1_30.py (v1.30 DRAFT r1)",
           "blindness": "hashes and counts only; no value column read as a number; "
                        "no rate, change, band, rank, transition or split computed",
           "inputs": inputs, "tie_errata_drafts": {"ref": TIE_ERRATA_REF, "files": tie},
           "on_disk_records": on_disk, "imported": imported,
           "counts": counts, "checks": checks}
    Path(a.out).write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    bad = [k for k, v in checks.items() if v is not True]
    print(f"inputs: {len(inputs)} pinned, {len(tie)} tie-errata drafts, {len(on_disk)} on disk, "
          f"{len(imported)} imported copies")
    print("checks:", len(checks), "| not passing:", bad if bad else "none")
    print("wrote", a.out)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
