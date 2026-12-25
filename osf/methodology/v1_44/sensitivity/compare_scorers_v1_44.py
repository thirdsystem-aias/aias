#!/usr/bin/env python3
"""compare_scorers_v1_44.py -- sets the second scorer's result beside the locked scorer's. Called by second_scorer_v1_44.py.
Labels, notes and brands have to be the same, and every figure within 0.000001. Last line: THE SAME, or DIFFERENT with exit code 1."""
import math

NAMES = {"v0.20": "skincare", "v0.21": "makeup", "v0.23": "premium spirits"}
NOTE = {None: None, "curve": "jumps repeat on the other questions, and the older rate alone may explain them", "date": "the date can't be ruled out"}
TESTS = ("H_Same_Jump", "H_Bridge_24", "H_Old_Bridge_Helps")


def near(a, b):
    a, b = (float("nan") if v is None else float(v) for v in (a, b))
    return (math.isnan(a) and math.isnan(b)) or abs(a - b) < 1e-6


def compare(mine, locked, say=print):
    pairs, same = [], True
    seats = (locked["older_seats"], locked["newest_seats"])
    if tuple(mine["seats"].values()) != seats:
        say(f"seats: {mine['seats']} against {seats}")
        same = False
    for h in TESTS:
        a, b = mine[h], locked[h]
        ok = a["verdict"] == b["verdict"] and ("estimate" in a) == ("value" in b)
        say(f"{'ok ' if ok else 'NO '} {h}: {a['verdict']} here, {b['verdict']} there")
        same &= ok
        if "estimate" in a and "value" in b:
            pairs += [(f"{h} {k}", a[i], b[k]) for i, k in (("estimate", "value"), ("low", "lo"), ("high", "hi"))]
            pairs.append((f"{h} brands", mine["brands"], b["brands"]))
    a, b = mine["H_Same_Jump"], locked["H_Same_Jump"]
    if "checks" in a and "checks" in b:
        for k, v in a["checks"].items():
            what, _, who = k.partition(" ")
            key = "with a curve in the older rate taken out" if k == "after the curve" else f"without {NAMES.get(who, who)}" if what == "without" else k
            pairs.append((key, v, b["checks"].get(key)))
        pairs.append(("six in December with six on the day", a["six_on_the_day"], b["six_in_december_with_six_on_the_day"]))
        if NOTE[a["note"]] != b.get("note"):
            say(f"NO  note: {a['note']} here, {b.get('note')} there")
            same = False
    for k, x, y in pairs:
        ok = near(x, y)
        say(f"{'ok ' if ok else 'NO '} {k}: {x} here, {y} there")
        same &= ok
    say("THE SAME" if same else "DIFFERENT")
    return 0 if same else 1
