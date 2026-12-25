#!/usr/bin/env python3
"""score_v1_45.py -- the test and the numbers beside it, once, on v0.80's published answers. No random draw. Writes data/v145_verdicts.json."""
import json
import sys
import unicodedata

import numpy as np

import config_v1_45 as K
import inputs_v1_45 as I
import lock_v1_45 as L
import stats_v1_45 as S


def best_writer(x):
    """The closest single writer for each left-out set, picked after the fact, against the mixed 12: mean squared misses."""
    k, m = S.keep(x), {s: y.mean(axis=1) for s, y in x.items()}
    return float(np.mean([min(((m[s] - m[t])[k] ** 2).mean() for s in x if s != t) for t in x]))


def short(t):
    return {h: {a: t[h][a] for a in ("value", "low", "high", "label") if a in t[h]} for h in K.NUMBERS} | {"points": t["points"], "categories": t["categories"]}


def plain(b):
    b = unicodedata.normalize("NFKD", b.lower())
    return "".join(ch for ch in b if ch.isalnum())


def score(coded, joins, ties):
    named = I.cubes(coded, joins)
    X = {c: x for c, (_, x) in named.items()}
    out = S.tests(X)
    if out["categories"] == 0:
        return out
    X = {c: X[c] for c in out["H_Writers"]["by_category"]}              # every number below uses the categories of the test
    out["by_category"] = {c: {a: (v if a == "brands" else round(100 * v ** 0.5, 2)) for a, v in S.misses(x).items()} for c, x in X.items()}
    out["closest single writer, picked after the fact, points"] = 100 * float(np.sqrt(np.mean([best_writer(x) for x in X.values()])))
    style, kappa = S.sizes(list(X.values()))
    out["style"], out["kappa"] = style, kappa
    out["smallest gap, these answers"] = {str(n): {str(w): round(S.gap(kappa, style, n, w), 1) for w in (1, 2, 3, 4)} for n in (6, 12, 24, 36, 48)}
    out["style by pair of sets"] = {f"{a} and {b}": S.sizes([{a: x[a], b: x[b]} for x in X.values()])[0] for i, a in enumerate(K.SETS) for b in K.SETS[i + 1:]}
    side = {f"without the set {s}": short(S.tests({c: {a: y for a, y in x.items() if a != s} for c, x in X.items()})) for s in K.SETS}
    for m in K.MODELS:
        side[f"without {m}"] = short(S.tests({c: x for c, (_, x) in I.cubes(coded, joins, [a for a in K.MODELS if a != m]).items() if c in X}))
    tied = {plain(r["brand"]) for r in ties}
    side["without the brands with a tie"] = short(S.tests({c: {s: y[[plain(b) not in tied for b in names]] for s, y in x.items()} for c, (names, x) in named.items() if c in X}))
    floor = K.FLOOR
    for f in (0.05, 0.20):
        K.FLOOR = f
        side[f"brands named in {100 * f:.0f}% or more"] = short(S.tests(X))
    K.FLOOR = floor
    out["beside"] = side
    return out


def main():
    lock = L.guard()
    out = K.DATA / "v145_verdicts.json"
    if out.exists():
        sys.exit("REFUSED: scored already")
    commit, coded, joins, ties = I.fetch()
    r = {"lock": lock, "v0_80_commit": commit, "times": I.in_time(commit)} | score(coded, joins, ties)
    K.DATA.mkdir(exist_ok=True)
    out.write_text(json.dumps(r, indent=1, default=float) + "\n")
    print(json.dumps(short(r), indent=1, default=float))


if __name__ == "__main__":
    main()
