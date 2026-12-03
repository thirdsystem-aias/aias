#!/usr/bin/env python3
"""
fakes_v48.py - FAKE L5 folders for the coder-wrapper and scorer tests (study v0.48). Stdlib only.

A fake L5 folder is t3's locked data (osf/v41/data, the legacy six at t3) with every Claude Sonnet 4.5 (M2) record
removed: the same files, formats and 5 x 142 = 710 answered calls that L5's runners write. No L5 file is read
(only budget_state_v48.json and probe_hash_check_v48.json, which hold no answer text, are copied). The provenance
sidecar is generated: one row per call with the t3 served ID, or an override (to test MC_Served drops).

Usage: fakes_v48.py raw|coded <dst> [served-override JSON]
  raw    the files the acquisition writes (what the coder reads)
  coded  raw + the coded files (v19 results, v23 scored, coding record), as after code_v48.py --code
"""
import csv
import json
import shutil
import sys
from pathlib import Path

WT = Path(__file__).resolve().parents[4]
T3 = WT / "osf/v41/data"
L5_REAL = WT / "osf/v48/data"
M2 = "claude-sonnet-4-5"
SERVED = {"claude-opus-4-5": "claude-opus-4-5-20251101", "gpt-4o": "gpt-4o-2024-08-06",
          "gpt-4o-mini": "gpt-4o-mini-2024-07-18", "gemini-2.5-flash": "gemini-2.5-flash",
          "gemini-2.5-flash-lite": "gemini-2.5-flash-lite"}
COUNTS = {("v19", "A"): 16, ("v19", "B"): 6, ("v20", "A"): 24, ("v20", "B"): 6, ("v21", "A"): 24,
          ("v21", "B"): 6, ("v22", "A"): 24, ("v22", "B"): 6, ("v23", "A"): 24, ("v23", "B"): 6}
ORDER = ["v20", "v21", "v22", "v23", "v19"]


def _csv_minus_m2(src, dst, col):
    rows = list(csv.DictReader(open(src, newline="", encoding="utf-8")))
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows([r for r in rows if r[col] != M2])


def _json_minus_m2(src, dst):
    d = json.load(open(src, encoding="utf-8"))
    json.dump([r for r in d if r.get("model_id") != M2], open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def provenance(dst, served=None):
    served = {**SERVED, **(served or {})}
    fields = ["substrate", "phase", "call_index", "alias", "returned_model_id", "finish_reason", "input_tokens",
              "output_tokens", "thinking_tokens", "max_tokens_requested", "cost_usd", "cum_spend_usd", "timestamp"]
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        minute = 0
        for sub in ORDER:
            for ph in ("A", "B"):
                idx = 0
                for m in SERVED:
                    for _ in range(COUNTS[(sub, ph)]):
                        idx += 1
                        minute += 1
                        w.writerow({"substrate": sub, "phase": ph, "call_index": idx, "alias": m,
                                    "returned_model_id": served[m], "finish_reason": "end_turn", "input_tokens": 20,
                                    "output_tokens": 5, "thinking_tokens": "", "max_tokens_requested": "",
                                    "cost_usd": "0.00000100", "cum_spend_usd": "",
                                    "timestamp": f"2026-12-03T{20 + minute // 3600:02d}:{(minute // 60) % 60:02d}:"
                                                 f"{minute % 60:02d}+00:00"})


def build_raw(dst, served=None):
    dst = Path(dst)
    if dst.exists():
        shutil.rmtree(dst)
    for sub in ("v20", "v21", "v22"):
        (dst / sub).mkdir(parents=True)
        for fn in ("phase_a_results.csv", "phase_b_results.csv"):
            _csv_minus_m2(T3 / sub / fn, dst / sub / fn, "model")
    (dst / "v19").mkdir(parents=True)
    for fn in ("phase_a_responses.jsonl", "phase_b_responses.jsonl"):
        with open(T3 / "v19" / fn, encoding="utf-8") as fi, open(dst / "v19" / fn, "w", encoding="utf-8") as fo:
            for line in fi:
                if line.strip() and json.loads(line).get("panel_model") != M2:
                    fo.write(line)
    (dst / "v23").mkdir(parents=True)
    for fn in ("v23_phase_a_raw.json", "v23_phase_b_raw.json"):
        _json_minus_m2(T3 / "v23" / fn, dst / "v23" / fn)
    for fn in ("budget_state_v48.json", "probe_hash_check_v48.json", "run_summary_v48.json"):
        shutil.copy(L5_REAL / fn, dst / fn)
    provenance(dst / "v48_provenance.csv", served)


def build_coded(dst, served=None):
    build_raw(dst, served)
    dst = Path(dst)
    for fn in ("phase_a_results.csv", "phase_b_results.csv"):
        _csv_minus_m2(T3 / "v19" / fn, dst / "v19" / fn, "panel_model")
    for fn in ("v23_phase_a_scored.json", "v23_phase_b_scored.json"):
        _json_minus_m2(T3 / "v23" / fn, dst / "v23" / fn)
    (dst / "coding").mkdir()
    (dst / "coding/coding_record_v48.json").write_text(json.dumps({
        "status": "done", "requests": {"probe_sent": 1, "recognition_sent": 120, "elaboration_not_sent": 0},
        "spend_after_usd": 2.34, "coding_spend_usd": 0.35, "guard_state_after": "running",
        "probe_returned_model": "fake"}, indent=1))


if __name__ == "__main__":
    kind, dst = sys.argv[1], sys.argv[2]
    served = json.loads(sys.argv[3]) if len(sys.argv) > 3 else None
    (build_raw if kind == "raw" else build_coded)(dst, served)
    print(f"fake L5 ({kind}) -> {dst}")
