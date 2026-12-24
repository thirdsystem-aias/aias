#!/usr/bin/env python3
"""tune_search_v1_44.py -- how the sizes of the made-up worlds were found, before the lock: 700 random steps from a hand-set start, keeping a step if the made-up
answers to the six questions come closer to seven figures of v0.68's (mean rates, spreads, reliabilities). The drafter's run, on the first version of world(), stopped at
level -2.38, brand 2.53, seat 0.59, question 1.50, cell 1.51, jump 1.11, jump_seat 1.37, jump_question 2.17; rounded, these are power_v1_44.TUNED. world() now draws
its numbers in another order, so a new run stops nearby, at other sizes. It prints and writes nothing. No answer of this study exists."""
import numpy as np

import power_v1_44 as P
import score_v1_44 as S

SCALE = {"mean rate, older": 0.02, "mean rate, newest": 0.02, "spread of the older rates": 0.02, "spread of the jumps": 0.012,
         "reliability of six, older": 0.02, "reliability of six, newest": 0.025, "reliability of six, jumps": 0.04}
START = dict(level=-2.4, brand=2.4, seat=1.0, question=1.6, cell=1.5, jump=1.0, jump_seat=1.2, jump_question=1.8)


def main():
    real, rng = P.moments(S.six_set()[0]), np.random.default_rng(1)

    def miss(sizes):
        P.TUNED.update(sizes)
        got = [P.moments(P.world(np.random.default_rng([7, i]))[0]) for i in range(12)]
        return sum(((np.mean([g[k] for g in got]) - real[k]) / s) ** 2 for k, s in SCALE.items())
    best, low = START, miss(START)
    for step in range(700):
        new = {k: float(v + rng.normal(0, 0.18 if step < 350 else 0.08)) for k, v in best.items()}
        if min(v for k, v in new.items() if k != "level") >= 0.3 and (m := miss(new)) < low:
            best, low = new, m
    print(round(low, 2), {k: round(v, 2) for k, v in best.items()})


if __name__ == "__main__":
    main()
