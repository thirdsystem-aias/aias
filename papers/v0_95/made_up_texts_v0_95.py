#!/usr/bin/env python3
"""made_up_texts_v0_95.py -- made-up records for every ending of v0.95, pooled by the study's own scorer, to test the texts. Written on December 25, 2026, before any average
was worked out. Naming, size and the four printed correlations are drawn at random. Of the real inputs only the counts of brands and of brands ever named are used.
Usage: made_up_texts_v0_95.py OUT      writes one folder a case, each with a MADE_UP file"""
import copy
import csv
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "osf/v95/scripts"), str(ROOT / "osf/v95/scripts/tests")]
import score_v0_95 as S  # noqa: E402
import test_v0_95 as OWN  # noqa: E402   the study's own maker of made-up records

ONE_OUT = [f"without {g}" for g in ("v0.26 (Amazon ranks)", "v0.40", "v0.44", "v0.67", "v0.72", "v0.73")]


def drawn(seed, mean, between, within):
    _, _, b, p = OWN.made_up(np.random.default_rng(seed), mean, between, within)
    sets = S.sets(b, p)
    return sets, json.loads(json.dumps(S.analyse(sets)))


def bend(v, average, nxt, only=None):
    """The same record with other intervals for the main sum, or for one repeat."""
    v = copy.deepcopy(v)
    lohi = {"ABOVE ZERO": (.21, .61), "ZERO IS INSIDE": (-.12, .6), "BELOW ZERO": (-.5, -.1)}
    for k, x in [("main", v["result"]), *v["repeats"].items()]:
        if only and k not in only or k == "the four newest studies alone":
            continue
        for q in (x["sets_alone"], x["sets_in_studies"]):
            q["low"], q["high"] = lohi[average]
            q["average"] = sum(lohi[average]) / 2
            q["next_low"], q["next_high"] = (.04, .78) if nxt == "ABOVE ZERO" else (-.62, .74) if nxt == "ZERO IS INSIDE" else (-.8, -.02)
        x["average_reading"], x["next_reading"] = average, nxt
    return v


def recognition(v, average, nxt):
    x = copy.deepcopy(bend(v, average, nxt)["result"])
    x["same_sentence"] = (average, nxt) == (v["result"]["average_reading"], v["result"]["next_reading"])
    return x


SETS, BASE = drawn(1, .5, .1, .1)
A, Z, N = "ABOVE ZERO", "ZERO IS INSIDE", "BELOW ZERO"


def few():
    v = bend(BASE, A, A)
    v["result"]["average_reading"] = v["result"]["next_reading"] = "NOT READ"
    v["result"]["sets_in_studies"]["studies"] = 4
    return v


CASES = {
    "range_above_zero": lambda: (SETS, bend(BASE, A, A), None),
    "average_above_zero": lambda: (SETS, bend(BASE, A, Z), None),
    "average_above_zero_hangs_on_two": lambda: (SETS, bend(bend(bend(BASE, A, Z), A, A, ONE_OUT[:1]), Z, Z, ONE_OUT[4:5]), None),
    "zero_is_inside": lambda: (SETS, bend(BASE, Z, Z), None),
    "average_below_zero": lambda: (SETS, bend(BASE, N, Z), None),
    "average_below_zero_hangs_on_all": lambda: (SETS, bend(bend(BASE, N, N), Z, Z, ONE_OUT), None),
    "only_figures": lambda: (SETS, few(), None),
    "recognition_same": lambda: (SETS, bend(BASE, A, Z), recognition(bend(BASE, A, Z), A, Z)),
    "recognition_other": lambda: (SETS, bend(BASE, A, A), recognition(bend(BASE, A, A), Z, Z)),
    "drawn_strong": lambda: (*drawn(11, .65, .05, .05), None),
    "drawn_mixed": lambda: (*drawn(12, .45, .2, .15), None),
    "drawn_nothing": lambda: (*drawn(13, 0, .1, .1), None),
    "drawn_reversed": lambda: (*drawn(14, -.5, .05, .05), None),
}


def save(d, sets, v, rec):
    d.mkdir(parents=True, exist_ok=True)
    (d / "v95_verdicts.json").write_text(json.dumps(v, indent=1) + "\n", encoding="utf-8")
    with (d / "sets_v0_95.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ["set", *next(iter(sets.values()))], lineterminator="\n")
        w.writeheader()
        w.writerows({"set": s, **x} for s, x in sets.items())
    (d / "recognition_repeat_v0_95.json").unlink(missing_ok=True)
    if rec:
        (d / "recognition_repeat_v0_95.json").write_text(json.dumps(rec) + "\n", encoding="utf-8")
    (d / "MADE_UP").write_text("Naming and size drawn at random. Nothing here is a result.\n", encoding="utf-8")
    return d


if __name__ == "__main__":
    for n in CASES:
        print(save(Path(sys.argv[1]) / n, *CASES[n]()).name)
