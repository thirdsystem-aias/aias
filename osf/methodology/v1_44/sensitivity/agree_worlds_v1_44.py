#!/usr/bin/env python3
"""agree_worlds_v1_44.py N -- the locked scorer and the second one on N draws of each of the 29 made-up worlds of power_v1_44.py.
Prints how many draws differ in any figure, and for each test how often the label is the same. BLIND=1 runs the second scorer's first version."""
import collections
import os
import sys
import warnings
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "scripts"), str(HERE)]
os.environ.setdefault("AIAS_ROOT", str(HERE.parents[3]))
import numpy as np  # noqa: E402

import compare_scorers_v1_44 as C  # noqa: E402
import power_v1_44 as PW  # noqa: E402
import score_v1_44 as L  # noqa: E402
import second_scorer_v1_44 as S  # noqa: E402

warnings.filterwarnings("ignore")
BRANDS = S.rows_of(HERE.parent / "prereg/brands_v1_44.csv")
UNITS = {c: [b["unit"] for b in BRANDS if b["category"] == c] for c in S.CATS}


def rows(sets, kind, runs):
    """Answers that give exactly the shares of a made-up world. runs: the run numbers of the older and of the newest models."""
    out = []
    for c, pair in zip(S.CATS, sets):
        for side, seats, ids in zip(pair, (S.OLD, S.NEW), runs):
            for q in range(side.shape[1]):
                for m, seat in enumerate(seats):
                    k = np.rint(side[:, q, m] * len(ids)).astype(int)
                    out += [dict(category=c, question=f"{c}-{kind}-{q:05d}", model=seat[0], run=str(r), named="|".join(u for u, x in zip(UNITS[c], k) if x > i)) for i, r in enumerate(ids)]
    return out


def main(n):
    labels, differ = collections.Counter(), 0
    for name, over in PW.ALL.items():
        for s in range(n):
            X, Y, J = PW.world(np.random.default_rng(900 + s), **over)
            six = rows(X, "six", (range(1, 13), range(1, 13)))
            day = rows(Y, "bank", ((1, 2, 4), (1,))) + rows(J, "six", ((1, 2, 4), (1, 3)))
            locked, _ = L.score([dict(r) for r in day], six)
            mine = S.score(day, six, BRANDS)
            differ += C.compare(mine, locked, lambda _: None)
            for h in C.TESTS:
                labels[h] += mine[h]["verdict"] == locked[h]["verdict"]
    print("first version" if S.BLIND else "second scorer", "| draws", n * len(PW.ALL), "| any figure differs in", differ, "| same label:", dict(labels))


if __name__ == "__main__":
    main(int(sys.argv[1]))
