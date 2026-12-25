"""power_v1_46.py -- made-up AIs with known habits, through the scorer's own functions, with the test's eight categories, questions, AIs and runs.
Opens no answer. Writes prereg/power_v1_46.json. Seed 1460001; how strong each habit is was set by hand.
"""
import json
from collections import Counter

import numpy as np

import config_v1_46 as K
import score_v1_46 as S

SETS = [(20, 6, 14), (21, 6, 14), (16, 6, 14), (16, 6, 14), (19, 6, 14), (24, 6, 14), (16, 14, 14), (24, 14, 14)]
#  name: (level: one set brings up more listed brands; by question: the same from question to question; brands: a set favors its own brands; famous: one set lifts famous brands)
WORLDS = {
    "The writer changes nothing; questions favor different brands": (0, 0, 0, 0),
    "Same, and some questions bring up more listed brands than others": (0, 1.0, 0, 0),
    "One set brings up a few more listed brands": (0.6, 0.6, 0.4, 0),
    "One set brings up many more listed brands": (1.5, 0.6, 0.4, 0),
    "Many more, and each set favors its own brands": (1.5, 0.6, 1.0, 0),
    "Each set favors its own brands, equally many": (0, 0.3, 1.2, 0),
    "One set lifts famous brands and drops the others": (0, 0.3, 0.3, 0.6),
    "Many more, all of them famous": (1.0, 0.3, 0.3, 0.6),
    "Questions differ a little in how many listed brands they bring up": (0, 0.6, 0, 0),
    "As the second line, with four times as many questions": (0, 1.0, 0, 0, 4),
    "As the fourth line, with four times as many questions": (1.5, 0.6, 0.4, 0, 4),
    "One set brings up more in the six services, not in headphones and cars": (1.0, 0.3, 0.4, 0, 1, True),
}


def made_up(rng, level, by_question, brands, famous, times=1, services_only=False, base=-0.9):
    out = {}
    for c, (B, *Q) in enumerate(SETS):
        Q = [q * times for q in Q]
        fame, habit, T = rng.normal(0, 1.6, B), rng.normal(0, 0.5, (B, 1, 3)), []
        size, z = level * rng.uniform(0.4, 1.6), (fame - fame.mean()) / fame.std()
        if services_only and c > 5:
            size = 0.0
        for s, q in enumerate(Q):
            side = 0.5 - s
            x = base + fame + side * size + side * famous * 2 * z + rng.normal(0, brands / 2 ** 0.5, B)
            x = x[:, None, None] + habit + rng.normal(0, 0.9, (B, q, 1)) + rng.normal(0, by_question, (1, q, 1))
            y = rng.binomial(K.RUNS, 1 / (1 + np.exp(-x))) / K.RUNS
            T.append(({"share": y.mean(2)}, y.mean(2).sum(0)))
        out[c] = S.from_tables(T)
    return out


def main(n=1000):
    out = {}
    for i, (name, w) in enumerate(WORLDS.items()):
        rng = np.random.default_rng([1460001, i])
        worlds = [made_up(rng, *w) for _ in range(n)]
        rs = [S.result(x) for x in worlds]
        mid = np.mean([np.log(r["ratio"]) for r in rs])
        words = Counter(r["word"] for r in rs)
        out[name] = {"ratio": float(np.exp(np.mean([np.log(r["ratio"]) for r in rs]))), "loss_of_separation": float(np.mean([r["separates"]["share"] - r["separates"]["mentions"] for r in rs])),
                     "move": {k: float(np.mean([c["move"][k] for x in worlds for c in x.values() if c])) for k in ("share", "mentions")},
                     "interval_holds_the_mean": round(100 * float(np.mean([np.log(r["low"]) <= mid <= np.log(r["high"]) for r in rs])), 1),
                     **{k: round(100 * words[k] / n, 1) for k in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")}}
        print(name, out[name])
    (K.PREREG / "power_v1_46.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
