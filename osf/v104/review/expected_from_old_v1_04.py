#!/usr/bin/env python3
"""expected_from_old_v1_04.py INPUT_FOLDER -- what older public answers would give, through the study's own functions. A forecast, no test.

INPUT_FOLDER holds, from the public branches: v0.93 at 2ddbc8f4 (data/v93_coded.csv; prereg/listed, others and not_brands; scripts/read_v0_93.py)
and data/v129_raw.jsonl of branch v1.29-paper. Five categories, free answers (6 to 15 brands each), the three AIs of v0.80.
Each draw takes four sets of 12 questions (two of the grid and one from each of two writers of situations, or three of the grid and one of situations)
and one answer a question and AI. Then 16 categories are drawn from the five, with random weights."""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
I = Path(sys.argv[1])
sys.path[:0] = [str(I), str(Path(__file__).resolve().parents[1] / "scripts")]
import config_v1_04 as K      # noqa: E402
import instead_v1_04 as F      # noqa: E402
import read_v0_93 as RD      # noqa: E402

CATS = {"v0.20": "skincare", "v0.21": "makeup", "v0.23": "premium spirits", "HOT": "hotels", "INS": "car insurance"}
S = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))      # category -> set -> (question, AI) -> answers
split = lambda s: {x for x in s.split("|") if x}      # noqa: E731
for r in csv.DictReader(open(I / "v93_coded.csv", encoding="utf-8")):
    if r["category"] in CATS and r["part"] == "main":
        w = "grid" if "-bank-" in r["question"] else "one" if r["study"] == "v1.28" and not r["question"].endswith("-C0") else None
        if w:
            S[r["category"]][w][r["question"], r["model"]].append(split(r["listed"]) | split(r["unlisted"]))
names = RD.load(I, [c for c in CATS if c.startswith("v")])
for line in open(I / "v129_raw.jsonl", encoding="utf-8"):
    r = json.loads(line)
    c, w = r["substrate"], {"P0": "one", "P1": "two"}.get(r["probe_id"][:2])
    if c in names and w and r["role"] == "CEP" and r["status"] == "ok" and r["text"]:
        L, U, *_ = RD.recommended(r["text"], names[c])
        S[c][w][r["probe_id"], r["model_requested"]].append(set(L) | set(U))


def draw(c, g):
    s, rows, sets = S[c], [], []
    left = {w: list(g.permutation(sorted({q for q, _ in v if all((q, m) in v for m in K.AIS)}))) for w, v in s.items()}
    for k, w in enumerate(["grid", "one", "two", "grid"] if "two" in s else ["grid", "one", "grid", "grid"]):
        for q in left[w][:12]:
            rows.append([s[w][q, m][g.integers(len(s[w][q, m]))] for m in K.AIS])
            sets.append(k)
        left[w] = left[w][12:]
    b = sorted({x for r in rows for a in r for x in a})
    return np.array([[[x in a for a in r] for r in rows] for x in b], float), np.array(sets)


g, M = np.random.default_rng(1049001), {}
print("category | brands a split | lists differ, % | points | swaps won, % | against the AI mix, points | own list in the first five, % | leaderboard in the first five, %")
for c, name in CATS.items():
    t = []
    for _ in range(30):
        z = F.cases(*draw(c, g))
        v = [x for x in z if x["points"] is not None]
        t.append([len(z) / 6, 100 * len(v) / len(z), 100 * np.mean([x["points"] for x in v]), 100 * np.mean([x["won"] for x in v]),
                  100 * np.mean([x["points_against_ai_mix"] for x in v if x["points_against_ai_mix"] is not None]), 100 * np.mean([x["own_in_five"] for x in z]), 100 * np.mean([x["board_in_five"] for x in z])])
    M[c] = np.array(t)
    print(name, *M[c].mean(axis=0).round(1), sep=" | ")
for gone in [None, *CATS]:                                                # all five, and then each one left out
    n, cs = Counter(), [c for c in CATS if c != gone]
    for _ in range(4000):
        v = [M[cs[i]][g.integers(30), 2] / 100 for i in g.choice(len(cs), 16, p=g.dirichlet(np.ones(len(cs))))]
        _, lo, hi = F.interval(v)
        n[F.word(lo, hi, 16)] += 1
    print("without", CATS.get(gone, "none"), "| mean", round(np.mean([M[c][:, 2].mean() for c in cs]), 1), "|", {k: round(v / 40) for k, v in sorted(n.items())})
