"""power_v0_93.py -- made-up answers through the scorer's own functions: how often does each word come out? Opens no answer.
Every question has a coverage of its own around the category's (a beta draw with the standard deviation `sd`), and each of the nine answers to it
repeats part of the same names (`same`: the share of an answer's names that all nine have in common)."""
import json
from collections import Counter

import numpy as np

import config_v0_93 as K
import score_v0_93 as S

QUESTIONS = {"v0.20": 42, "v0.21": 42, "v0.23": 42, "INS": 57, "HOT": 57, **{c: 15 for c in K.REGISTRY44}}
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
    return S.word(S.cover(rows))


def main():
    out = {"one_category": [], "study": []}
    for q in (15, 42, 57):
        for sd in (0.08, 0.15):
            for c in (0.75, 0.80, 0.85, 0.88, 0.90, 0.92, 0.95, 0.98):
                n = Counter(category(c, q, sd) for _ in range(300))
                out["one_category"].append({"questions": q, "sd": sd, "true": c, **{w: round(100 * n[w] / 300) for w in ("COVERS", "CAN'T TELL", "MISSES")}})
    worlds = {"All lists cover 97%": [0.97] * 8, "All lists cover 95%": [0.95] * 8, "All lists cover 90%": [0.90] * 8, "All lists cover 85%": [0.85] * 8,
              "Six cover 97%, two cover 70%": [0.97] * 6 + [0.70] * 2, "Five cover 97%, three cover 80%": [0.97] * 5 + [0.80] * 3, "Half cover 97%, half 75%": [0.97, 0.75] * 4}
    for name, cs in worlds.items():
        n = Counter()
        for _ in range(200):
            o = rng.permutation(cs)
            n[S.verdict([category(c, q, 0.10) for c, q in zip(o, [q for k, q in QUESTIONS.items() if k not in K.SEEN])])] += 1
        out["study"].append({"world": name, **{w: round(n[w] / 2) for w in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")}})
    (K.PREREG / "power_v0_93.json").write_text(json.dumps(out, indent=1) + "\n")
    for x in out["one_category"] + out["study"]:
        print(x)


if __name__ == "__main__":
    main()
