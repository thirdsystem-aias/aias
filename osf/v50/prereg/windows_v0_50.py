#!/usr/bin/env python3
"""Calendar of v0.50's windows, checked with v0.43's own window functions (DRAFT r0).

Reads no data. Imports `trends_common_v0_43.py` from this branch (unchanged from v0.43's commit
3ed9e1d) and prints every window of the draft with its four Sunday-to-Saturday weeks, the range
end of each monthly snapshot (v0.43 s4.5: "the last Saturday before the pull") and the week
partition between v0.50 and v0.43 Stage 2. Asserts that every window end is a Saturday and that
no v0.50 outcome week overlaps v0.43 Stage 2's end window.

Usage (from the repository root): python3 osf/v50/prereg/windows_v0_50.py [--json OUT.json]
"""
import argparse
import datetime as dt
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "v43", "scripts"))
import trends_common_v0_43 as tc  # noqa: E402

D = dt.date
B = D(2026, 11, 7)                       # base window end = v0.43 Stage 2's W_base
E = {"E1": D(2026, 12, 5), "E2": D(2027, 1, 2), "E3": D(2027, 1, 30)}
PRIOR = D(2026, 8, 15)                   # momentum window end (12 weeks before B)
STAGE2_END = tc.STAGES[2]["end"]         # v0.43 Stage 2's W_end (locked)
SNAPSHOT_DAYS = [D(2026, 12, 1), D(2027, 1, 1), D(2027, 2, 1), D(2027, 3, 1), D(2027, 4, 1),
                 D(2027, 5, 1)]
OWN_PULL_DAYS = [D(2027, 2, 2), D(2027, 2, 3)]   # Design B pulls (proposed)


def weeks(e):
    starts = tc.window_starts(e)
    return [(s.isoformat(), (s + dt.timedelta(days=6)).isoformat()) for s in starts]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    assert tc.STAGES[2]["base"] == B, "Stage 2 base differs from v0.50's B"
    out = {"windows": {}, "snapshots": [], "own_pulls": [], "partition": {}}
    named = {"B": B, **E, "PRIOR": PRIOR, "B_minus52": tc.shift_weeks(B, -52),
             "E3_minus52": tc.shift_weeks(E["E3"], -52), "PRIOR_minus52": tc.shift_weeks(PRIOR, -52),
             "STAGE2_END": STAGE2_END}
    for k, e in named.items():
        assert tc.is_saturday(e), f"{k} {e} is not a Saturday"
        out["windows"][k] = {"end": e.isoformat(), "weeks": weeks(e)}
    for day in SNAPSHOT_DAYS:
        out["snapshots"].append({"pull_date_utc": day.isoformat(),
                                 "range_end": tc.last_saturday_before(day).isoformat()})
    for day in OWN_PULL_DAYS:
        out["own_pulls"].append({"pull_date_utc": day.isoformat(), "range_end": E["E3"].isoformat()})
    own_first = tc.window_starts(E["E1"])[0]
    own_last = E["E3"]
    s2_first = tc.window_starts(STAGE2_END)[0]
    assert own_last < s2_first, "v0.50 outcome weeks overlap Stage 2's end window"
    gap = [(own_last + dt.timedelta(days=1)).isoformat(), (s2_first - dt.timedelta(days=1)).isoformat()]
    out["partition"] = {
        "v0_50_outcome_weeks": [own_first.isoformat(), own_last.isoformat()],
        "v0_50_outcome_weeks_count": (own_last - own_first).days // 7 + 1,
        "stage2_end_window": [s2_first.isoformat(), STAGE2_END.isoformat()],
        "weeks_in_neither": gap,
        "horizon_weeks_B_to_E": {k: (e - B).days // 7 for k, e in E.items()},
        "horizon_weeks_B_to_stage2_end": (STAGE2_END - B).days // 7,
    }
    print(json.dumps(out, indent=1))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump(out, fh, indent=1)
            fh.write("\n")


if __name__ == "__main__":
    main()
