#!/usr/bin/env python3
"""
mc_served_v48.py - MC_Served (pre-registered served-model check), study v0.48, section 3.2.

Reads the L5 provenance sidecar. A model's answers count as L5 only if EVERY answered
call returns t3's served ID for it. Any other returned ID (another dated snapshot, or
another model answering for the alias) marks the model NOT_SERVED_AS_T3: it is dropped
under section 5.4 and recorded as a limitation. A model with no answered call is NO_CALLS.

Usage: python3 mc_served_v48.py <v48_provenance.csv> <out.json>
"""
import csv
import json
import sys
from collections import Counter

# t3 served IDs (osf/v41/data/v41_provenance.csv; acquisition_manifest_v41.md)
EXPECTED = {
    "claude-opus-4-5": "claude-opus-4-5-20251101",
    "gpt-4o": "gpt-4o-2024-08-06",
    "gpt-4o-mini": "gpt-4o-mini-2024-07-18",
    "gemini-2.5-flash": "gemini-2.5-flash",
    "gemini-2.5-flash-lite": "gemini-2.5-flash-lite",
}
SLOT = {"claude-opus-4-5": "M1", "gpt-4o": "M3", "gpt-4o-mini": "M4",
        "gemini-2.5-flash": "M5", "gemini-2.5-flash-lite": "M6"}


def check(rows):
    out = {}
    for alias, want in EXPECTED.items():
        got = Counter(r["returned_model_id"] for r in rows if r["alias"] == alias)
        n = sum(got.values())
        verdict = "NO_CALLS" if n == 0 else ("SERVED_AS_T3" if set(got) == {want} else "NOT_SERVED_AS_T3")
        out[alias] = {"slot": SLOT[alias], "expected": want, "answered_calls": n,
                      "returned_ids": dict(got), "verdict": verdict}
    other = sorted({r["alias"] for r in rows} - set(EXPECTED))
    return {"models": out, "unexpected_aliases": other,
            "retained": [a for a, v in out.items() if v["verdict"] == "SERVED_AS_T3"]}


def main():
    rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
    res = check(rows)
    with open(sys.argv[2], "w") as f:
        json.dump(res, f, indent=1)
    for a, v in res["models"].items():
        print(f"{v['slot']} {a:24s} {v['verdict']:18s} n={v['answered_calls']} {v['returned_ids']}")


if __name__ == "__main__":
    main()
