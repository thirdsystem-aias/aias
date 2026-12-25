"""precision_v0_93.py -- made-up answers through the scorer's own functions: how wide is the interval and how often does it hold the truth? Opens no answer.
Every question has a coverage of its own around the category's (a beta draw with the standard deviation `sd`), and each of the nine answers to it
repeats part of the same names (`same`: the share of an answer's names that all nine have in common)."""
import json

import numpy as np

import config_v0_93 as K
import score_v0_93 as S

rng = np.random.default_rng(930001)


def category(c, q, sd, same=0.5, names=7, answers=9):
    rows = []
    for j in range(q):
        v = c * (1 - c)
        k = v / min(sd ** 2, 0.9 * v) - 1 if 0 < c < 1 else 1
        p = rng.beta(c * k, (1 - c) * k) if 0 < c < 1 else c
        base = rng.random(names) < p
        for _ in range(answers):
            own = rng.random(names) < p
            x = np.where(rng.random(names) < same, base, own)
            n = max(3, rng.poisson(names))
            y = int(round(x.mean() * n))
            rows.append({"question": j, "listed": [0] * y, "unlisted": [0] * (n - y)})
    return S.cover(rows)


def main():
    out = []
    for q in (15, 42, 57):
        for c in (0.40, 0.60, 0.70, 0.80, 0.90, 0.95, 0.98):
            x = [category(c, q, 0.10) for _ in range(1000)]
            out.append({"questions": q, "true": c, "points_each_way": round(100 * float(np.median([(v["high"] - v["low"]) / 2 for v in x])), 1),
                        "holds_the_truth": round(100 * float(np.mean([v["low"] <= c <= v["high"] for v in x])))})
            print(out[-1])
    (K.PREREG / "precision_v0_93.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
