#!/usr/bin/env python3
"""The two readings of the primary drop declared in DEVIATIONS Entry 3 before any answer existed. No verdict.

1. Without every brand named in section 8, Entry 0 or Entry 3 as having a tie (87 of 112 brands left).
2. Without each vendor in turn: its older and its newest model leave together. The ratio is taken over two models and the floor
   is four mentions of 36, which is one in nine, as six of 54 is with three models.

Both use the locked code: its coded file, seats, rounds, correlations, bootstrap and seed.
Usage: declared_runs_v0_68.py --data DIR --out FILE.json [--released]"""
import argparse
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
os.environ["AIAS_ROOT"] = str(ROOT)
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "osf/v68/scripts"), str(HERE)]
import numpy as np  # noqa: E402

import config_v0_68 as K  # noqa: E402
import score_v0_68 as S  # noqa: E402
import stats_v0_68 as T  # noqa: E402
import values_v0_68 as V  # noqa: E402

FLOOR_2 = 4
TIED = V.OWNED | V.AGENCY | V.SUPPLY
VENDORS = ("Anthropic", "OpenAI", "Google")


def two_models(X):
    """The score's formula for two models: 100 x (1 - ratio / 12), 12 being the largest ratio that two models can give."""
    n = np.maximum(X, 0).sum((1, 2, 3))
    return np.where(n >= FLOOR_2, np.where(T.inclusion(X) >= 1, 100.0, 100 * (1 - T.ratio(X) / 12)), np.nan)


def runs(rows, res, draws=K.DRAWS):
    c, old, new = S.cubes(rows), res["old_seats"], res["new_seats"]
    rounds = tuple(tuple(r) for r in res["rounds_used"])
    keep = np.array([(K.CATEGORY[s], S.NAME[(s, k)]) not in TIED for s, k in S.KEYS])
    assert keep.sum() == 87, keep.sum()

    def one(fn, mask=None, o=old, n=new):
        v = S.values(c, o, fn, rounds) + S.values(c, n, fn, rounds)
        x = T.analyse([np.where(mask, y, np.nan) if mask is not None else y for y in v], S.G, K.SEED_BOOT, draws)
        x["again"] = None if x["old_again"]["est"] is None else T.again(x["old_again"]["est"], x["new_again"]["est"])
        return x
    out = {"Without every brand with a declared tie": one(T.score, keep)}
    three = T.M
    try:
        T.M = 2
        for i, w in enumerate(VENDORS):
            out[f"Without {w}'s two models"] = one(two_models, None, [m for j, m in enumerate(old) if j != i], [m for j, m in enumerate(new) if j != i])
    finally:
        T.M = three
    return {"declared": "osf/v68/DEVIATIONS.md, Entry 3, before any answer", "verdict": None, "draws": draws, "seed": K.SEED_BOOT, "floor_with_two_models": FLOOR_2, "runs": out}


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
    a = a.parse_args()
    if not (a.data / "MADE_UP").exists() and not a.released:
        sys.exit("REFUSED: these aren't made-up results. Add --released once the result may be read")
    res = json.loads((a.data / "v68_verdicts.json").read_text(encoding="utf-8"))
    if "drop" not in res["H_Model_Change"]:
        sys.exit("The study gives no result by its own rule: nothing to repeat")
    out = runs(V.read(a.data / "v68_coded.csv"), res)
    a.out.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for k, x in out["runs"].items():
        print(k, x["n"], {q: round(x[q]["est"], 3) for q in ("across", "drop")}, [round(x["drop"][q], 3) for q in ("lo", "hi")])
