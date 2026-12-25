"""expected_from_v0_75.py -- before the lock: what the published answers of v0.75 lead us to expect. Opens no answer of v0.80.

1. The leads of 15 points or more over v0.75's 36 bank questions and three runs (the seven named beforehand come from here).
2. The study's own functions on v0.75: the 36 questions are cut at random into four groups of 9, one run at a time.
3. A forecast of the word: 16 categories are drawn from the five of v0.75, with random weights for the five, because five categories say little about sixteen.
"""
import csv
import io
import subprocess
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import config_v0_94 as K
import favorites_v0_94 as F

NAMES = {"v0.20": "skincare", "v0.21": "makeup", "v0.23": "premium spirits", "HOT": "hotels", "INS": "car insurance"}


def main():
    raw = subprocess.run(["git", "-C", str(K.ROOT), "show", "origin/v0.75:osf/v75/data/v75_coded.csv"], capture_output=True, check=True).stdout.decode()
    rows, rng, draws = [r for r in csv.DictReader(io.StringIO(raw)) if r["kind"] == "bank"], np.random.default_rng(940075), {}
    for c, name in NAMES.items():
        R = [r for r in rows if r["category"] == c]
        q, b = sorted({r["question"] for r in R}), sorted({x for r in R for x in r["named"].split("|") if x})
        y = np.zeros((len(b), len(q), 3, 3))
        for r in R:
            for x in r["named"].split("|"):
                if x:
                    y[b.index(x), q.index(r["question"]), K.AIS.index(r["model"]), int(r["run"]) - 1] = 1
        g = F.lead(y.mean(axis=(1, 3)))
        print(name, "| leads of 15 or more:", [(b[i], K.AIS[m], round(100 * float(g[i, m]), 1)) for i, m in zip(*np.nonzero(g >= 0.15 - F.EPS))])
        draws[c] = []
        for _ in range(300):
            s = np.empty(len(q), int)
            s[rng.permutation(len(q))] = np.arange(len(q)) % 4
            z = y[..., rng.integers(3)]
            draws[c].append((F.finds(z, s), F.finds(z, s, F.behind)))
        for k, side in enumerate(("ahead", "behind")):
            f = [x for d in draws[c] for x in d[k]]
            print("   ", side, "| finds a split", round(len(f) / 1800, 1), "| points when found", round(100 * np.mean([x[3] for x in f]), 1) if f else None, "| left", round(100 * np.mean([x[4] for x in f]), 1) if f else None,
                  "| higher in its own order", round(np.mean([x[5] for x in f]), 2) if f else None)
    words, back, fav = Counter(), Counter(), 0
    for _ in range(4000):
        w = rng.dirichlet(np.ones(5))
        got = [draws[c][rng.integers(300)] for c in rng.choice(list(NAMES), 16, p=w)]
        v = [[np.mean([x[at] for x in d[k]]) for d in got if len(d[k]) >= K.MIN_FINDS] for k, at in ((0, 4), (1, 4), (0, 5))]
        word = [F.word(*F.interval(z)[1:], len(z)) for z in v[:2]]
        words[word[0]] += 1
        back[word[1]] += 1
        fav += word[0] == "THEY REPEAT" and F.interval(v[2])[1] > K.OWN_ORDER + F.EPS
    print("forecast, %, ahead:", {k: round(n / 40) for k, n in words.items()}, "| behind:", {k: round(n / 40) for k, n in back.items()}, "| favorites:", round(fav / 40))


if __name__ == "__main__":
    main()
