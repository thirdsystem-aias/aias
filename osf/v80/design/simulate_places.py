#!/usr/bin/env python3
"""simulate_places.py -- design of v0.80. How stable are first place, top three and top five with n questions a category?
Source: published codings of answers of Dec 6 (v1.28) and Dec 19, 2026 (v1.29), in one table (cells.csv.gz). No v0.67 or v0.75 data.
Headphones and cars are left out (employer's field, supplier ties). Registry brands only: names off the list aren't in these files.

One made-up list = n questions drawn with replacement from the archived situations of a category; one run (or all three) of each model;
plus a shift of each brand for every question author, sd = sqrt(style * p(1-p)), which doesn't shrink with more questions by that author.
The pool's own mean is the truth. It rests on 14 or 28 questions, so real gaps are a little smaller than here: read the figures as a ceiling.
Usage: simulate_places.py [repeats] [style]
"""
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
from groups_v0_80 import first_group, most_named      # noqa: E402  the rules of the registration

CELLS = Path(os.environ["CELLS"])      # one row = brand, question, model, run, 0/1; built from the published codings of v1.28 and v1.29
STYLE = float(sys.argv[2]) if len(sys.argv) > 2 else 0.056
rng = np.random.default_rng(800001)
NAMES = ["first_right", "two_lists_same_first", "top3_kept", "top5_kept", "true_first_in_group", "group_size", "most_named_given", "most_named_wrong"]


def cubes():
    d = pd.read_csv(CELLS)
    out = {}
    for g in (d[(d.wave == "sit19") & ~d.cat.isin(["headphones", "cars"])], d[d.wave == "dec06"]):
        for c, x in g.groupby("cat"):
            x = x.drop_duplicates(["brand", "q", "model", "run"])
            idx = [sorted(x[k].unique()) for k in ("brand", "q", "model", "run")]
            a = x.set_index(["brand", "q", "model", "run"]).y.reindex(pd.MultiIndex.from_product(idx)).to_numpy(float).reshape([len(i) for i in idx])
            out[c] = (idx[0], a[:, ~np.isnan(a).any(axis=(0, 2, 3))])
    return out


def one(a, n, runs, authors, style, truth):
    Q, M, R = a.shape[1:]
    q = rng.integers(Q, size=n)
    y = a[:, q].mean(axis=3) if runs == 3 else a[:, q[:, None], np.arange(M)[None], rng.integers(R, size=(n, M))]
    sh = rng.normal(0, 1, (a.shape[0], authors)) * np.sqrt(style * truth * (1 - truth))[:, None]
    who = np.arange(n) % authors
    return y + sh[:, who][:, :, None], who


def top(p, k):
    return set(np.argsort(-(p + rng.uniform(0, 1e-6, len(p))))[:k])


def main(reps):
    C, rows, bycat = cubes(), [], []
    print({c: a.shape for c, (_, a) in C.items()})
    for n, r, k in [(6, 3, 1), (12, 3, 1), (24, 3, 1), (36, 3, 1), (36, 1, 1), (12, 3, 3), (12, 1, 3), (24, 3, 3), (24, 1, 3), (36, 3, 3), (36, 1, 3), (12, 1, 4), (24, 1, 4), (36, 1, 4), (48, 1, 4), (72, 1, 4)]:
        mine = []
        for c, (names, a) in C.items():
            truth = a.mean(axis=(1, 2, 3))
            T1, T3, T5 = set(np.flatnonzero(truth >= truth.max() - 1e-9)), top(truth, 3), top(truth, 5)
            z = np.zeros(8)
            for _ in range(reps):
                y1, w = one(a, n, r, k, STYLE, truth)
                y2, _w = one(a, n, r, k, STYLE, truth)
                p1, p2 = y1.mean(axis=(1, 2)), y2.mean(axis=(1, 2))
                f1, f2 = top(p1, 1), top(p2, 1)
                g, lead = first_group(y1, w), most_named(y1, w)
                z += [bool(f1 & T1), f1 == f2, len(top(p1, 3) & T3) / 3, len(top(p1, 5) & T5) / 5, bool(T1 & set(g)), len(g), lead is not None, lead is not None and lead not in T1]
            s = np.sort(truth)
            mine.append(dict(questions=n, runs=r, authors=k, category=c, first=names[int(truth.argmax())], rate=round(float(s[-1]), 3), gap=round(float(s[-1] - s[-2]), 3), **dict(zip(NAMES, (z / reps).round(3)))))
        bycat += mine
        rows.append(dict(questions=n, runs=r, authors=k, calls_a_category=n * r * 3, **pd.DataFrame(mine)[NAMES].mean().round(3).to_dict()))
    t = "" if STYLE == 0.056 else f"_style{STYLE}"
    pd.DataFrame(rows).to_csv(HERE / f"places_by_design{t}.csv", index=False)
    pd.DataFrame(bycat).to_csv(HERE / f"places_by_category{t}.csv", index=False)
    pd.set_option("display.width", 250)
    print(pd.DataFrame(rows).to_string(index=False))
    b = pd.DataFrame(bycat)
    print(b[(b.questions == 48) & (b.runs == 1) & (b.authors == 4)].drop(columns=["questions", "runs", "authors"]).to_string(index=False))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 400)
