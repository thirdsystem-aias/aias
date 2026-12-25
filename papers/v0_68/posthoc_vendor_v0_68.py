#!/usr/bin/env python3
"""Post hoc, no verdict: does it carry over WHICH vendor's model favors a brand? For each brand, a model's naming rate over all its answers, less the mean
of the three models of its set and less the model's own mean in the category. Correlation, over brands and seats, of the older set with the newest one.
Seats are matched by vendor, and then in the five other ways. Own code, nothing imported from the study. Usage: posthoc_vendor_v0_68.py (writes the .json beside it)"""
import csv
import itertools
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OLD, NEW, MINI = ['claude-opus-4-5', 'gpt-4o', 'gemini-2.5-flash-lite'], ['claude-fable-5-2', 'gpt-6-astra', 'gemini-4-carbon'], 'gpt-4o-mini'
SEED, DRAWS = 395, 10000
rows = list(csv.DictReader(open(HERE.parents[1] / 'osf/v68/data/v68_coded.csv', encoding='utf-8')))
keys = sorted({(r['substrate'], r['brand']) for r in rows})
at, cat = {k: i for i, k in enumerate(keys)}, np.array([k[0] for k in keys])
rate = {m: np.zeros((len(keys), 12)) for m in OLD + NEW + [MINI]}
for r in rows:
    rate[r['model']][at[r['substrate'], r['brand']], int(r['run']) - 1] += int(r['mentioned']) / 6


def lean(models, runs=slice(0, 12)):
    x = np.stack([rate[m][:, runs].mean(1) for m in models], 1)
    x = x - x.mean(1, keepdims=True)
    for c in set(cat):
        x[cat == c] -= x[cat == c].mean(0)
    return x


def corr(a, b):
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))


def often(models):      # six mentions in every round of three runs
    return np.all([sum(rate[m][:, q:q + 3].sum(1) for m in models) * 6 > 5.5 for q in (0, 3, 6, 9)], 0)


def test(old, new, keep):
    a, b, c = lean(old)[keep], lean(new)[keep], cat[keep]
    ways = list(itertools.permutations(range(3)))
    f = lambda i: [corr(a[i], b[i][:, list(w)]) for w in ways]      # noqa: E731
    rng, one = np.random.default_rng(SEED), f(np.arange(len(c)))
    groups = [np.where(c == s)[0] for s in sorted(set(c))]
    d = np.array([f(np.concatenate([g[rng.integers(0, len(g), len(g))] for g in groups])) for _ in range(DRAWS)])
    ci = lambda v: [round(float(z), 4) for z in np.percentile(v, [2.5, 97.5])]      # noqa: E731
    return {'brands': len(c), 'same vendor': round(one[0], 4), 'interval': ci(d[:, 0]), 'mean of the other five ways to pair': round(float(np.mean(one[1:])), 4),
            'difference': round(one[0] - float(np.mean(one[1:])), 4), 'difference interval': ci(d[:, 0] - d[:, 1:].mean(1))}


main = often(OLD) & often(NEW)
out = {'label': 'post hoc, no verdict', 'seed': SEED, 'draws': DRAWS, 'the 51 brands of H1': test(OLD, NEW, main),
       'brands that any of the six named': test(OLD, NEW, sum(rate[m].sum(1) for m in OLD + NEW) > 0),
       'GPT-4o mini in the older seat of OpenAI, the 51 brands': test([OLD[0], MINI, OLD[2]], NEW, main),
       'the same models, runs 1 to 6 against 7 to 12, the 51 brands': {'older': round(corr(lean(OLD, slice(0, 6))[main], lean(OLD, slice(6, 12))[main]), 4), 'newest': round(corr(lean(NEW, slice(0, 6))[main], lean(NEW, slice(6, 12))[main]), 4)}}
Path(__file__).with_suffix('.json').write_text(json.dumps(out, indent=1) + '\n', encoding='utf-8')
print(json.dumps(out, indent=1))
