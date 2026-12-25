#!/usr/bin/env python3
"""made_up_v0_96.py -- made-up results for every ending of v0.96, counted by the study's own scorer, to test the texts. Written on December 25, 2026, before any hit was
counted. What was expected is real. What came out is drawn at random for every test, and the real outcomes are overwritten before anything is counted.
Usage: made_up_v0_96.py OUT      writes one folder a case, each with a MADE_UP file"""
import copy
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "osf/v96/scripts"))
import score_v0_96 as K  # noqa: E402

LAB = [K.YES, K.BETWEEN, K.NO, K.CANT]
A, B, C = ([{**r, "outcome": ""} for r in K.load(K.S / f"prereg/coding_{x}_v0_96.csv")] for x in "abc")      # the real outcomes are gone from here on
MONTH = {r["id"]: r["month"] for r in K.load(K.S / "inputs/tests_v0_96.csv")}
F, META = K.forecasts()


def past(yes, other, seed):
    """yes, other: how often an expectation of yes, or of something else, is made to come true. The rest is drawn evenly from four results."""
    g = random.Random(seed)
    rows = []
    for r in A:
        ls = r["expected"].split(" or ")
        know = K.has(r) and g.random() < (yes if ls == [K.YES] else other)
        rows.append({**r, "outcome": "" if r["scope"] == "out" else g.choice(ls) if know else g.choice(LAB)})
    out = {r["id"]: r["outcome"] for r in rows}
    return K.past(rows, C, [{**r, "outcome": out[r["id"]]} for r in B], MONTH)


def bend(p, **want):
    """The same file with other figures for the main count (m) and for each reading alone (a, b): lead, low, high."""
    p = copy.deepcopy(p)
    for k, x in (("m", p["H_Beats_Yes"]), ("a", p["beside"]["the first reading alone"]), ("b", p["beside"]["the second reading alone"])):
        d = want.get(k, want["m"])
        x["difference"], x["label"] = list(d), K.label_past(d[1], d[2])
        x["yes_right"] = [.5, .4, .6]
        x["forecast_right"] = [.5 + d[0], .4 + d[0], .6 + d[0]]
    return p


def nxt(kind, seed, only=None):
    g, out = random.Random(seed), {}
    for k in F:
        if only and k[0] not in only:
            continue
        ls = list(F[k])
        out[k] = max(ls, key=F[k].get) if kind == "likely" else min(ls, key=F[k].get) if kind == "unlikely" else g.choices(ls, [F[k][x] for x in ls])[0]
    if kind == "no room":
        out[("v0.89", "check with a complaint")] = "NO ROOM"
    r = K.nxt(out)
    r["second set, no label"] = K.nxt(out, "forecasts_second_v0_96.csv")
    r["second set, no label"]["H_Next"].pop("label")
    r["first set less second set"] = K.duel(out)
    return r


BASE = past(.5, .5, 1)
YES, SMALL, NO, WORSE, OPEN = (.18, .06, .30), (.05, .01, .09), (.03, -.03, .09), (-.12, -.2, -.04), (.08, -.02, .18)
CASES = {
    "confirmed": lambda: (bend(past(.6, .9, 2), m=YES), None, None),
    "confirmed_small_reading_differs": lambda: (bend(BASE, m=SMALL, b=OPEN), None, None),
    "falsified": lambda: (bend(BASE, m=NO), None, None),
    "falsified_worse_two_readings_differ": lambda: (bend(past(.9, 0, 3), m=WORSE, a=OPEN, b=OPEN), None, None),
    "undetermined": lambda: (bend(BASE, m=OPEN), None, None),
    "drawn_all_known": lambda: (past(1, 1, 5), None, None),
    "drawn_nothing_known": lambda: (past(0, 0, 6), None, None),
    "drawn_half_known": lambda: (past(.5, .5, 7), None, None),
    "january_and_next_confirmed": lambda: (bend(BASE, m=YES), bend(BASE, m=OPEN), nxt("likely", 8)),
    "january_and_next_falsified": lambda: (bend(BASE, m=NO), bend(BASE, m=NO), nxt("unlikely", 9)),
    "next_few_studies": lambda: (bend(BASE, m=OPEN), None, nxt("drawn", 10, ("v0.80", "v0.81", "v0.85"))),
    "next_no_room": lambda: (bend(BASE, m=OPEN), bend(BASE, m=OPEN), nxt("no room", 11)),
}


def write(out, name):
    d = Path(out) / name
    d.mkdir(parents=True, exist_ok=True)
    for f, x in zip(("past_v0_96.json", "past_january_v0_96.json", "next_v0_96.json"), CASES[name]()):
        if x is not None:
            (d / f).write_text(json.dumps(x, indent=1) + "\n", encoding="utf-8")
    (d / "MADE_UP").write_text("Results drawn at random. Nothing here is a result.\n", encoding="utf-8")
    return d


if __name__ == "__main__":
    for n in CASES:
        print(write(sys.argv[1], n).name)
