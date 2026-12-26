"""compare_v1_05.py [N] -- the three scorers on made-up studies: every world, with holes, empty answers, short answers, level names and shuffled rows. Opens no answer."""
import sys
from collections import Counter
from pathlib import Path

import numpy as np

H = Path(__file__).resolve().parent
sys.path[:0] = [str(H.parent / "scripts"), str(H.parent / "scripts/tests"), str(H)]
import score2_v1_05 as S2
import score_v1_05 as S
import test_v1_05 as T
from third_v1_05 import third

kind, words, bad = {q: r["kind"] for q, r in T.KIND.items()}, Counter(), 0
for i in range(int(sys.argv[1]) if len(sys.argv) > 1 else 2):
    for j, (world, _) in enumerate(T.P.WORLDS):
        g = np.random.default_rng([105, i, j])
        n = int(g.choice([7, 9, 14, 16]))
        R = T.rows(T.made(world, 1000 * i + j, n), g.choice([0, .03, .12]), g)
        empty, short = g.choice([0, .1]), g.choice([0, .3])
        R = [{**r, "brands": [] if g.random() < empty else r["brands"][:g.integers(1, 5)] if g.random() < short else r["brands"]} for r in R]
        R = [R[k] for k in g.permutation(len(R))]
        res, _ = S.score(R)
        mine = third({(r["category"], r["question"], r["model"]): r["brands"] for r in R}, kind)
        d = S2.same(mine, res) + S2.same(T.second(R), res)
        bad += bool(d)
        words[res["word"] + (" (blocked)" if res["may_be_the_writer"] else "")] += 1
        if d:
            print("DIFFERENT", world, i, d)
print(sum(words.values()), "made-up studies;", bad, "differ;", dict(words))
