#!/usr/bin/env python3
"""power_v1_44.py -- made-up AIs: what do the three rules say when the truth is known? Writes prereg/power_v1_44.json.

Every world makes up both sets of questions, the six in use (twelve runs) and the 24 (three runs of the older models, two of the newest), for 72 brands in three
categories. The log-odds that a model names a brand in answer to a question are the sum of: the brand, the brand with that model, the brand with that question,
the brand with that question and model; and for the newest models a jump: the brand's own, the brand's own with that vendor, and the brand's own with that
question. TUNED holds the sizes with which made-up answers to the six look like v0.68's (--tune prints both).

--tune   moments of made-up answers beside those of v0.68
--run    all worlds
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import config_v1_44 as K
import stats_v1_44 as T

B, WORLDS = 24, 400
TUNED = dict(level=-2.4, brand=2.5, seat=0.6, question=1.5, cell=1.5, jump=1.1, jump_seat=1.35, jump_question=2.15, stretch=1.0)
W = {
    "Like the archive: a brand's jump is partly its own, partly the question's": {},
    "Every brand's jump is the same whatever the question": dict(jump_question=0.0),
    "The jump depends more on the question than on the brand": dict(jump_question=3.2, jump=0.6, jump_seat=0.8),
    "The jump belongs to the question; no brand has one of its own": dict(jump=0.0, jump_seat=0.0, jump_question=3.5),
    "The six in use lean their own way: half of a brand's jump is shared": dict(shared=0.5),
    "The six in use jump one way and the other questions another": dict(shared=0.0),
    "Noise only: the newest models answer as the older ones do": dict(jump=0.0, jump_seat=0.0, jump_question=0.0),
    "Noise only, and the newest answers are two weeks older": dict(jump=0.0, jump_seat=0.0, jump_question=0.0, drift=0.35),
    "Fame only: the newest models name the famous more and the others less": dict(jump=0.0, jump_seat=0.0, jump_question=0.3, stretch=1.6),
    "Fame only, the other way round": dict(jump=0.0, jump_seat=0.0, jump_question=0.3, stretch=0.6),
    "Fame only, in a different way in each category": dict(jump=0.0, jump_seat=0.0, jump_question=0.3, stretch=(1.7, 0.6, 1.3)),
    "Only OpenAI's jumps are the brands' own": dict(jump=0.0, jump_seat=(0.0, 2.6, 0.0)),
    "Only makeup's jumps are the brands' own": dict(jump=(0.0, 2.0, 0.0), jump_seat=0.0),
}


def world(rng, **over):
    p = {**TUNED, "shared": 1.0, "drift": 0.0, **over}
    each = lambda v, i: v[i] if isinstance(v, tuple) else v      # noqa: E731
    X, Y = [], []
    for c in range(3):
        n = lambda *s: rng.standard_normal((B, *s))      # noqa: E731
        base = p["level"] + p["brand"] * n(1, 1) + p["seat"] * n(1, 3)
        sd = np.array(p["jump_seat"] if isinstance(p["jump_seat"], tuple) else (p["jump_seat"],) * 3)
        j = [each(p["jump"], c) * n(1, 1) + sd * n(1, 3) for _ in range(2)]
        j[1] = p["shared"] * j[0] + np.sqrt(1 - p["shared"] ** 2) * j[1]
        for S, Q, (ro, rn), own in ((X, 6, (12, 12), j[0]), (Y, K.N_BANK, (K.OLD_RUNS, K.NEW_RUNS), j[1])):
            old = base + p["question"] * n(Q, 1) + p["cell"] * n(Q, 3)
            new = p["level"] + each(p["stretch"], c) * (old - p["level"]) + own + p["jump_question"] * n(Q, 1)
            if S is Y and p["drift"]:
                new = new + p["drift"] * n(1, 3)
            S.append(tuple(rng.binomial(r, 1 / (1 + np.exp(-z))) / r for r, z in ((ro, old), (rn, new))))
    return X, Y


def moments(X):
    X = T.cut(X, [(p[0].sum((1, 2)) + p[1].sum((1, 2))) > 0 for p in X])
    z = lambda s: T.pooled_reliability([(np.zeros_like(p[s]), p[s]) for p in X], 6)      # noqa: E731
    return {"brands": sum(p[0].shape[0] for p in X), "mean rate, older": np.mean([p[0].mean() for p in X]), "mean rate, newest": np.mean([p[1].mean() for p in X]),
            "spread of the older rates": np.mean([p[0].mean((1, 2)).std(ddof=1) for p in X]), "spread of the jumps": np.mean([m.std(ddof=1) for m in T.means(X)]), "reliability of six, older": z(0), "reliability of six, newest": z(1),
            "reliability of six, jumps": T.pooled_reliability(X, 6), **{f"the same, {v}": T.pooled_reliability([tuple(a[:, :, [s]] for a in p) for p in X], 6) for s, v in enumerate(K.VENDORS)}}


NAMES = [K.CATEGORY[c] for c in K.TESTED]


def one(a):
    name, i = a
    X, Y = world(np.random.default_rng([1440100, list(W).index(name), i]), **W[name])
    r = T.test(X, Y, NAMES)
    out = {h: (v["value"], v["lo"], v["hi"], v["verdict"]) for h, v in r.items()}
    c = r["H_Same_Jump"]
    out["alone"] = c["value"] >= K.TRAVELS and c["lo"] > K.LOST
    return out


def main():
    if sys.argv[1:] == ["--tune"]:
        import score_v1_44 as S
        real = moments(S.six_set()[0])
        got = [moments(world(np.random.default_rng([7, i]))[0]) for i in range(100)]
        for k, v in real.items():
            print(f"{k:32s} v0.68 {v:7.3f}   made up {np.mean([g[k] for g in got]):7.3f}  (sd {np.std([g[k] for g in got]):.3f})")
        return
    if sys.argv[1:] != ["--run"]:
        sys.exit(__doc__)
    res = {}
    with ProcessPoolExecutor(2) as ex:
        for name in W:
            R = list(ex.map(one, [(name, i) for i in range(WORLDS)], chunksize=20))
            d = {}
            for h in ("H_Same_Jump", "H_Bridge_24", "H_Old_Bridge_Helps"):
                v = np.array([r[h][:3] for r in R], float)
                m = v[:, 0].mean()
                d[h] = {"mean": float(m), "interval_holds_the_mean": float(((v[:, 1] <= m) & (v[:, 2] >= m)).mean()), **{x: sum(r[h][3] == x for r in R) / WORLDS for x in ("CONFIRMED", "UNDETERMINED", "FALSIFIED")}}
            d["H_Same_Jump"]["CONFIRMED_without_the_checks"] = sum(r["alone"] for r in R) / WORLDS
            res[name] = d
            print(name, *(f"| {h[2:12]} {x['mean']:.2f} c{x['CONFIRMED']:.0%} u{x['UNDETERMINED']:.0%} f{x['FALSIFIED']:.0%} cov{x['interval_holds_the_mean']:.0%}" for h, x in d.items()), f"alone {d['H_Same_Jump']['CONFIRMED_without_the_checks']:.0%}", flush=True)
    (K.PREREG / "power_v1_44.json").write_text(json.dumps({"worlds_a_row": WORLDS, "tuned": TUNED, "rows": res}, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
