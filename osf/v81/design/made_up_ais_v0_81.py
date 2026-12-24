#!/usr/bin/env python3
"""made_up_ais_v0_81.py -- the main test of v0.81 on made-up AIs. 16 categories, 48 questions (4 sets of 12), 40 brands, three AIs and a fourth.
An answer = the five brands with the highest score. Score = fame of the brand (shared) + the AI's own taste + what the question asks for (shared)
+ who wrote it (shared) + chance of the single answer. Taste differs by category, so that the three are alike as in the archive (0.63 to 1.0, mean 0.93).
Usage: made_up_ais_v0_81.py [worlds a row]"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import likeness_v0_81 as L      # noqa: E402

REPS = int(sys.argv[1]) if len(sys.argv) > 1 else 200
CATS, NB, NQ, CHANCE = 16, 40, 48, 0.15      # CHANCE: the same model gives about 0.9 of the same names when asked again, as in v0.73
WHO = np.repeat(np.arange(4), 12)


def world(rng, taste=1.0, noise=1.0, names=5, copy=None, fame_only=False, share_taste=None, spell=0.0, some=1.0, outlier=None, odd=0.0, none=False, own_mean=None):
    out, twice = [], []
    scale = np.exp(rng.normal(0, odd, 4)) if odd else np.ones(4)      # every AI has its own degree of oddness, in all categories
    for c in range(CATS):
        fame = np.sort(rng.gumbel(0, 1.0, NB))[::-1]
        sd = 0.0 if none else rng.uniform(0.1, 0.8)
        own = rng.normal(0, 1, (NB, 4)) * sd * scale
        if outlier is not None:
            own[:, 0] *= outlier
        if copy is not None:
            own[:, 3] = own[:, copy]
        elif share_taste is not None:
            own[:, 3] = share_taste * own[:, :3].mean(axis=1)
        elif rng.random() < some:
            own[:, 3] *= taste
        q = rng.normal(0, 0.8, (NB, NQ)) + rng.normal(0, 0.3, (NB, 4))[:, WHO]
        e = rng.gumbel(0, CHANCE, (NB, NQ, 4))
        s = fame[:, None, None] + own[:, None, :] + q[:, :, None] + e
        s4 = fame[:, None] + (0 if fame_only else own[:, None, 3] + q)
        s[:, :, 3] = s4 + rng.gumbel(0, CHANCE * noise, (NB, NQ))
        r = (-s).argsort(axis=0).argsort(axis=0)
        r2 = (-(s4 + rng.gumbel(0, CHANCE * noise, (NB, NQ)))).argsort(axis=0).argsort(axis=0)
        twice.append(((r[:, :, 3] < 5) & (r2 < 5)).sum() / (5 * NQ))
        k = np.full((NQ, 4), 5)
        k[:, 3] = rng.integers(names[0], names[1] + 1, NQ) if isinstance(names, tuple) else names
        k = np.minimum(k, k.min(axis=1, keepdims=True))      # every answer to a question is cut to the shortest (likeness_v0_81.even)
        y = (r < k[None]).astype(float)
        if spell:      # one brand in ten of the fourth AI goes under another spelling that nobody joined
            z = np.zeros_like(y)
            b = rng.random(NB) < spell
            z[b, :, 3], y[b, :, 3] = y[b, :, 3], 0
            y = np.concatenate([y, z])
        out.append(y)
    return out, float(np.mean(twice))


ROWS = [("A fourth AI like the three", {}), ("The four have the same taste; only chance differs", dict(none=True)), ("A copy of one of the three, answering anew", dict(copy=1)),
        ("Names three brands", dict(names=3)), ("Names one to five brands", dict(names=(1, 5))), ("Follows fame alone", dict(fame_only=True)),
        ("Follows what the three have in common", dict(share_taste=1.0)),
        ("Like the three, chance 3 times as large", dict(noise=3.0)), ("Like the three, chance 6 times as large", dict(noise=6.0)), ("Like the three, chance 10 times as large", dict(noise=10.0)), ("Like the three, chance 15 times as large", dict(noise=15.0)),
        ("One of the three is the odd one (taste x 2), the fourth isn't", dict(outlier=2.0)),
        ("Every AI has its own degree of oddness, the fourth by luck", dict(odd=0.35)),
        ("One spelling in ten isn't joined", dict(spell=0.10)),
        ("Really different: taste x 1.25", dict(taste=1.25)), ("Really different: taste x 1.5", dict(taste=1.5)), ("Really different: taste x 2", dict(taste=2.0)), ("Really different: taste x 3", dict(taste=3.0)),
        ("Really different (x 3) in 4 of 16 categories", dict(taste=3.0, some=0.25)), ("Really different (x 1.5) and chance 3 times as large", dict(taste=1.5, noise=3.0))]


def main():
    rows = []
    for i, (name, kw) in enumerate(ROWS):
        rng = np.random.default_rng([810001, i])
        V, us, five, tw = [], [], [], []
        for _ in range(REPS):
            Y, t = world(rng, **kw)
            S = [L.pairs(y) for y in Y]
            V.append(L.verdict(S, t))
            tw.append(t)
            us.append(np.mean([(s[0, 1] + s[0, 2] + s[1, 2]) / 3 for s in S]))
            five.append(np.mean([[L.top_five_shared(y[:, :, a], y[:, :, b]) for a, b in ((0, 1), (0, 2), (1, 2))] for y in Y]) - np.mean([[L.top_five_shared(y[:, :, 3], y[:, :, b]) for b in range(3)] for y in Y]))
        pc = [100 * np.mean([v["label"] == k for v in V]) for k in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")]
        rows.append({"made-up fourth AI": name, "the three among themselves": f"{np.mean(us):.3f}", "gap": f"{np.mean([v['gap'] for v in V]):.3f}", "gap, 5th to 95th": "{:.3f} to {:.3f}".format(*np.percentile([v["gap"] for v in V], [5, 95])), "top five: gap": f"{np.mean(five):.3f}", "same names when asked twice": f"{np.mean(tw):.2f}",
                     "confirmed %": f"{pc[0]:.1f}", "undetermined %": f"{pc[1]:.1f}", "falsified %": f"{pc[2]:.1f}"})
        print(rows[-1], flush=True)
    with open(HERE / "made_up_ais_v0_81.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
