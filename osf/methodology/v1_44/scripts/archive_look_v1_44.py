#!/usr/bin/env python3
"""archive_look_v1_44.py -- what v0.68's answers on the six questions in use already say about jumps from question to question.
Exploratory, before the lock; writes prereg/archive_look_v1_44.json. v0.75's answers aren't read."""
import json
from itertools import combinations

import numpy as np

import config_v1_44 as K
import score_v1_44 as S
import stats_v1_44 as T


def main():
    X, units = S.six_set()
    X = [tuple(a[(p[0].sum((1, 2)) + p[1].sum((1, 2))) > 0] for a in p) for p in X]
    names, D = [K.CATEGORY[c] for c in K.TESTED], [T.jump(p) for p in X]
    half = []
    for ix in combinations(range(6), 3):
        if 0 in ix:
            rest = [j for j in range(6) if j not in ix]
            half.append(T.corr([d[:, ix].mean(1) for d in D], [d[:, rest].mean(1) for d in D]))
    one = {}
    for lab, S_ in (("older", 0), ("newest", 1)):
        one[lab] = {str(q): T.pooled_reliability([(np.zeros_like(p[S_]), p[S_]) for p in X], q) for q in K.SIZES}
    seats = {v: T.pooled_reliability([tuple(a[:, :, [s]] for a in p) for p in X], 6) for s, v in enumerate(K.VENDORS)}
    out = {"source": K.V68_RAW, "brands_named_at_least_once": {n: d.shape[0] for n, d in zip(names, D)},
           "jumps_from_three_questions_against_the_other_three": {"median_of_ten_splits": float(np.median(half)), "lowest": min(half), "highest": max(half)},
           "reliability_of_jumps": {str(q): T.pooled_reliability(X, q) for q in K.SIZES},
           "reliability_of_jumps_from_six_by_category": {n: T.reliability(d, 6)[2] for n, d in zip(names, D)},
           "reliability_of_rates": one, "reliability_of_jumps_from_six_by_vendor": seats,
           "spread_of_the_jumps_in_points": {n: float(100 * d.mean(1).std(ddof=1)) for n, d in zip(names, D)},
           "mean_jump_in_points": {n: float(100 * d.mean()) for n, d in zip(names, D)}}
    (K.PREREG / "archive_look_v1_44.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
