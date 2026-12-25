"""check_reviewer_v0_87.py -- runs the reviewer's scorer on the stored counts and compares it with the first scorer. After score_v0_87.py only.

The reviewer wrote score_reviewer_v0_87.py from section 4 of the draft, before reading any script of the study, and froze it. It still says OWNED and
NOT OWNED, the draft's words for LIFTED ALONE and NOT LIFTED ALONE. The rules are the same.
"""
import csv
import json
import sys

import numpy as np

import config_v0_87 as K
import lock_v0_87 as G
import score_reviewer_v0_87 as R

WORD = {"OWNED": "LIFTED ALONE", "NOT OWNED": "NOT LIFTED ALONE", "UNDETERMINED": "UNDETERMINED"}


def world(stored, path):
    kind = {(r["category"], r["brand"]): (r["type"], int(r["in_test"])) for r in csv.DictReader(path.read_text(encoding="utf-8").splitlines())}
    return {c: (np.array(d["runs_named"]) / K.RUNS, *zip(*[kind[c, b] for b in d["brands"]])) for c, d in stored.items()}


def compare(stored, first):
    word, *both = R.two_labels(*(world(stored, K.PREREG / f) for f in ("types_v0_87.csv", "types_second_v0_87.csv")))
    same = WORD[word] == first["verdict"]
    for mine, theirs in zip(both, (first["main"], first["second_labels"])):
        c = theirs["closest"]
        same = same and mine["finds"] == sum(theirs["finds"].values())
        if c["low"] is not None:
            same = same and all(abs(mine[a] - c[b]) < 1e-9 for a, b in (("mean", "mean"), ("lo", "low"), ("hi", "high")))
    return WORD[word], same


if __name__ == "__main__":
    G.guard()
    word, same = compare(json.loads((K.DATA / "v87_flags.json").read_text()), json.loads((K.DATA / "v87_verdicts.json").read_text()))
    print("reviewer's scorer:", word, "SAME" if same else "DIFFERENT")
    sys.exit(not same)
