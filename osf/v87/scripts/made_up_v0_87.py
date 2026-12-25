"""made_up_v0_87.py -- made-up AIs with known habits, through the study's own statistics. No real answer is read.

python3 made_up_v0_87.py 300            writes prereg/power_v0_87.json
python3 made_up_v0_87.py --sketch 300   the rule that was given up: the gap to the average of the type
The numbers of brands, types and situations are the study's. How famous brands are and how strong a habit is are chosen here.
"""
import json
import sys

import numpy as np

import config_v0_87 as K
import own_v0_87 as O
from inputs_v0_87 import types

L = lambda x: 1 / (1 + np.exp(-x))      # noqa: E731
WORLDS = {
    "only fame: situations change nothing": {},
    "each AI has habits of its own": dict(ai=2.0),
    "the type wins, softly": dict(typ=1.5),
    "the type wins, strongly": dict(typ=2.5),
    "the type wins, strongly, fame very uneven": dict(typ=2.5, fame=2.8),
    "a type wins a few situations clearly, fame very uneven": dict(tpr=0.15, amp=4.0, fame=2.8),
    "types within our types win": dict(sub=2.5),
    "the type wins, one label in five wrong": dict(typ=2.5, wrong=0.2),
    "the type wins, one label in three wrong": dict(typ=2.5, wrong=0.33),
    "three brands of a type share a product fact": dict(pr=0.6, amp=4.5, mates=2),
    "two brands of a type share a product fact": dict(pr=0.6, amp=4.5, mates=1),
    "one or two brands of a type share a fact, half each": dict(pr=0.6, amp=4.5, mates=0.5),
    "brands own, weakly, and types win": dict(brd=1.0, typ=1.5),
    "brands own, middling": dict(brd=1.3, typ=0.8),
    "brands own, strongly": dict(brd=2.0, typ=0.8),
    "few brands own, clearly": dict(pr=0.5, amp=4.5),
    "very few brands own, clearly": dict(pr=0.15, amp=4.5),
    "few brands own, clearly, and types win": dict(pr=0.5, amp=4.5, typ=1.0),
    "few brands own, one label in five wrong": dict(pr=0.5, amp=4.5, wrong=0.2),
    "half of the AIs' habits come from text they share": dict(ai=1.41, brd=1.41),
    "all of the AIs' habits come from text they share": dict(ai=0.05, brd=2.0),
    "a giant in each type, situations lift lesser brands": dict(giant=3.0, pr=0.6, amp=5.0),
}


def world(w, T, R):
    cats = {}
    for c, bt in T.items():
        t = [x[1] for x in bt]
        B, S = len(t), K.SITUATIONS[c]
        kinds = sorted({x for x in t if x is not None})
        code = np.array([kinds.index(x) if x is not None else -1 for x in t])
        if w.get("wrong"):                                   # the truth differs from the label
            code = np.where(R.random(B) < w["wrong"], R.integers(0, len(kinds), B), code)
        x = R.normal(-1.5, w.get("fame", 1.8), B)[:, None] + w.get("brd", 0) * R.normal(0, 1, (B, S))
        if w.get("giant"):                                   # one brand a type is named nearly everywhere, the others hardly at all
            x = R.normal(-3, 0.8, B)[:, None] + np.zeros((B, S))
            x[[np.where(code == k)[0][0] for k in range(len(kinds)) if (code == k).any()]] = w["giant"]
        x = x + w.get("typ", 0) * R.normal(0, 1, (len(kinds) + 1, S))[code]
        if w.get("sub"):                                     # each type is really two
            x = x + w["sub"] * R.normal(0, 1, (2 * len(kinds) + 2, S))[2 * code + R.integers(0, 2, B)]
        for s in range(S):
            for _ in range(R.poisson(w.get("pr", 0))):
                b = R.integers(B)
                m = [j for j in range(B) if code[j] == code[b] and j != b]
                n = w.get("mates", 0)
                n = int(R.random() < n) if n < 1 else n
                x[[b, *R.choice(m, min(len(m), n), replace=False)] if n and m else [b], s] += w["amp"]
            for k in range(len(kinds)):
                if R.random() < w.get("tpr", 0):
                    x[code == k, s] += w["amp"]
        rate = np.stack([R.binomial(K.RUNS, L(x + R.normal(0, 0.7, (B, 1)) + R.normal(0, w.get("ai", 0.7), (B, S)))) for _ in range(K.MODELS)]) / K.RUNS
        cats[c] = (rate, t)
    return cats


def main(n):
    T, out = types("types_v0_87.csv"), {}
    for i, (name, w) in enumerate(WORLDS.items()):
        R, got, mean, fin, share, top = np.random.default_rng([K.SEED, i]), [], [], [], [], []
        for _ in range(n):
            s = O.summary(world(w, T, R))
            got.append(O.verdict(s))
            mean.append(s["closest"]["mean"] if s["closest"]["mean"] is not None else np.nan)
            fin.append(sum(s["finds"].values()))
            share.append(O.reading(s))
            top.append(got[-1] == "LIFTED ALONE" and O.ahead(s) == "named more than any rival there")
        out[name] = {"finds": round(float(np.mean(fin))), "gap": round(float(np.nanmean(mean)), 3),
                     **{v: round(got.count(v) / n, 3) for v in ("LIFTED ALONE", "UNDETERMINED", "NOT LIFTED ALONE")},
                     "LIFTED ALONE and named most": round(float(np.mean(top)), 3),
                     "reading": {r: round(share.count(r) / n, 3) for r in sorted(set(share))}}
        print(name, out[name], flush=True)
    (K.PREREG / "power_v0_87.json").write_text(json.dumps({"worlds": n, "seed": K.SEED, "parameters": WORLDS, "chances": out}, indent=1) + "\n")


def sketch(n):
    """The first rule, for the record: the brand's lift less the average lift of the whole type."""
    T = types("types_v0_87.csv")
    for i, name in enumerate(("a type wins a few situations clearly, fame very uneven", "three brands of a type share a product fact")):
        R, passed = np.random.default_rng([K.SEED, 99, i]), 0
        for _ in range(n):
            v = []
            for rate, t in world(WORLDS[name], T, R).values():
                L, M = O.lift(rate), O.mates(t)
                g = [L[h, b, s] - L[h, M[b], s].mean() for h, b, s, *_ in O.finds(rate, t)]
                v += [np.mean(g)] if len(g) >= K.MIN_PICKS else []
            passed += O.side(O.interval(v)) == "LIFTED ALONE"
        print(name, "passed", passed, "of", n)


if __name__ == "__main__":
    sketch(int(sys.argv[2])) if sys.argv[1] == "--sketch" else main(int(sys.argv[1]))
