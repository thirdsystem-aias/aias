"""v1.32 DRAFT r1: cost of the study from cited figures only (no estimate model, no call).

Archived re-scoring costs US$0. The only paid step is the judge batch (pre-registration r1 section 3.3):
the windows the v0.42 erratum's apostrophe correction adds and the 60-window judge-run check sample.
Planning figure = windows x v1.15's recorded spend per judged window (both judges, the 5% repeat and
retries), the rate v1.21 section 12 derives. Worst case = what v1.11's guard reserves for one batch per
judge (windows plus a 5% repeat) at review R45's read of v1.15's batch log (per-request maxima).
Writes cost_v1_32.json beside this file.
Run from anywhere: python3 osf/methodology/v1_32/prereg/cost_v1_32.py
"""
import json
import math
from pathlib import Path

V115_SPEND_USD = 7.514511      # v1.15 recorded spend; postlock/DEVIATIONS_continued_v1_15.md Entry 2 (as v1.21 s12)
V115_JUDGED_WINDOWS = 1547     # v1.15 judged t4 windows; prereg/u0_v1_15.json (as v1.21 s12)
ADDED = {                      # searched-off category cells the correction turns to "named"
    "t1": (1, "osf/v42/ERRATUM_2026-11-25.md (branch v0.42, b3eb526), 'Earlier waves'"),
    "t2": (0, "same note: none at t2 (v0.34)"),
    "t3": (2, "same note: 2 at t3 (v0.41)"),
    "t4": (30, "same note, table, search off: Paula's Choice 13 + 11, L'Or\u00e9al Paris 6"),
    "t5": (32, "osf/v45/sensitivity/out/flips_t5_SQ.json at v0.45-scored (f6827c7), by_cell S0: 13 + 10 + 7 + 2"),
}
CHECK_SAMPLE = 60              # judge-run check sample, 6 per category at t3 and t4 (section 3.3)
REPEAT_SHARE = 0.05            # v1.11's self-consistency repeat
R45_MAX_PER_REQUEST = {"J1": 0.0513, "J2": 0.02562}   # review R45, v1.15 batch log (worst case reserved)
CAP_USD, PAUSE_USD = 15.00, 12.00
PROGRAM_CAP_USD = 100.00       # v1.11 section 7, as v1.21 section 12 quotes it


def main() -> dict:
    per_window = V115_SPEND_USD / V115_JUDGED_WINDOWS
    n_added = sum(n for n, _ in ADDED.values())
    n_windows = n_added + CHECK_SAMPLE
    n_requests = n_windows + math.ceil(REPEAT_SHARE * n_windows)
    worst = n_requests * sum(R45_MAX_PER_REQUEST.values())
    out = {
        "phase": "v1.32 (proposed)",
        "status": "DRAFT r1; arithmetic on cited figures only; no model call",
        "archived_rescoring_usd": 0.0,
        "per_window_usd": round(per_window, 9),
        "added_windows": {k: {"n": n, "source": s} for k, (n, s) in ADDED.items()},
        "added_windows_total": n_added,
        "check_sample_windows": CHECK_SAMPLE,
        "batch_windows": n_windows,
        "planning_batch_usd": round(per_window * n_windows, 6),
        "planning_added_only_usd": round(per_window * n_added, 6),
        "requests_per_judge": n_requests,
        "worst_case_reserved_usd": round(worst, 5),
        "worst_case_source": "review R45 (Sat 2026-12-05), v1.15 batch log: per-request maxima J1 0.0513, J2 0.02562",
        "program_cap_usd": PROGRAM_CAP_USD,
        "planning_t5_share_usd": round(per_window * ADDED["t5"][0], 6),
        "cap_usd": CAP_USD,
        "pause_usd": PAUSE_USD,
        "alternative_no_batch_usd": 0.0,
        "inputs": {"v1_15_spend_usd": V115_SPEND_USD, "v1_15_judged_windows": V115_JUDGED_WINDOWS},
    }
    path = Path(__file__).resolve().parent / "cost_v1_32.json"
    path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    return out


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
