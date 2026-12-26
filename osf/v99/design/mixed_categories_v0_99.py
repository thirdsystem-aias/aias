#!/usr/bin/env python3
"""mixed_categories_v0_99.py -- made-up cases added to section 5 on December 26, 2026, before the lock: categories that don't behave alike, and models
that share their habits. The made-up AIs are those of made_up_ais_v0_99.py and the rules are the study's own. Every case that was tried is in the
file. 200 studies a row, seeds 7140 to 7146. Usage: mixed_categories_v0_99.py [--write]"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import made_up_ais_v0_99 as M  # noqa: E402
import rules_v0_99 as R  # noqa: E402

N, SEED, ALIKE = 200, 7140, 0.95      # ALIKE: the spread between questions when the three models nearly always answer alike (0.70 and 0.616 in the main table)
NONE, OTHER, BIG = {}, {"mode": "shuffled"}, {"kind": .13, "writer": .02}
MIXED = [("six categories alike, two with brands reshuffled for our questions", [(6, NONE), (2, OTHER)]),
         ("four categories alike, four with brands reshuffled for our questions", [(4, NONE), (4, OTHER)]),
         ("seven categories alike, one with brands reshuffled for our questions", [(7, NONE), (1, OTHER)]),
         ("six categories alike, two with a gap as in v0.75 (0.15), mostly by kind", [(6, NONE), (2, BIG)])]
HABITS = [("models that share their habits, no gap", NONE), ("models that share their habits, a gap of 0.05, mostly by kind", {"kind": .04, "writer": .01}),
          ("models that share their habits, a gap as in v0.75 (0.15), mostly by kind", BIG)]


def mixed(rng, parts):
    S = {}
    for n, kw in parts:
        for x in M.world(rng, cats=n, **kw)[0].values():
            S[len(S)] = x
    return S


def row(i, name, make):
    rng = np.random.default_rng(SEED + i)
    got = [R.study(make(rng)) for _ in range(N)]
    sh = lambda k, v: round(100 * float(np.mean([g[k] == v for g in got])), 1)      # noqa: E731
    return {"made_up_ai": name, "order": round(float(np.mean([g["order"][0] for g in got])), 2), "move": round(100 * float(np.mean([g["move"][0] for g in got])), 1), "yes": sh("label", "YES"), "no": sh("label", "NO"),
            "cant_tell": sh("label", "CAN'T TELL"), "kind": sh("kind_or_writer", "KIND"), "writer": sh("kind_or_writer", "WRITER")}


def rows():
    out = [row(i, n, lambda g, p=p: mixed(g, p)) for i, (n, p) in enumerate(MIXED)]
    keep = M.KP, M.KO
    M.KP = M.KO = ALIKE
    try:
        out += [row(len(MIXED) + i, n, lambda g, kw=kw: M.world(g, **kw)[0]) for i, (n, kw) in enumerate(HABITS)]
    finally:
        M.KP, M.KO = keep
    return out


if __name__ == "__main__":
    t = json.dumps({"worlds": N, "rows": rows()}, indent=1) + "\n"
    f = HERE / "mixed_categories_v0_99.json"
    if sys.argv[1:] == ["--write"]:
        f.write_text(t, encoding="utf-8")
    same = f.exists() and f.read_text(encoding="utf-8") == t
    print(t + ("comes out the same" if same else "DIFFERENT from the file"))
    sys.exit(0 if same else 1)
