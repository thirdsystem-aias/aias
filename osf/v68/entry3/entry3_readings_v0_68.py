#!/usr/bin/env python3
"""entry3_readings_v0_68.py -- the two extra readings of the primary drop that DEVIATIONS.md, Entry 3 declared before the
first request. Neither has a verdict. Written and committed before the scorer ran.

  1. without every brand named in section 8, in Entry 0 or in Entry 3 (25 brands; 87 of 112 left);
  2. without each vendor in turn: its older and its newest model leave together, so a round has two models. The ratio is
     taken over two models and the floor is four mentions of 36.

--check   counts the brands and runs on made-up answers; reads no data
--run     data/v68_coded.csv -> entry3/v68_entry3.json; needs v68_verdicts.json, and refuses twice
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import config_v0_68 as K        # noqa: E402
import score_v0_68 as S         # noqa: E402
import stats_v0_68 as T         # noqa: E402

NAMED = {"v19": ["Denon"], "v23": ["Jack Daniel's"],
         "v20": ["Eucerin", "Lancôme", "SkinCeuticals", "La Roche-Posay", "CeraVe"],
         "v21": ["Maybelline", "L'Oréal Paris", "NYX Professional Makeup", "Giorgio Armani Beauty"],
         "v22": ["BMW", "Bentley", "Cadillac", "Chevrolet", "Ford", "Hyundai", "Lucid", "Mercedes-Benz", "Polestar", "Porsche",
                 "Rivian", "Tesla", "Toyota", "Volkswagen"]}
OUT = HERE / "v68_entry3.json"


def plain(x):
    return x.replace("\u2019", "'").casefold()


def keep_mask():
    """True for the 87 brands that stay. Stops if a name isn't in its category."""
    want = {(s, plain(n)) for s, v in NAMED.items() for n in v}
    have = {(k[0], plain(S.NAME[k])) for k in S.KEYS}
    if want - have:
        sys.exit(f"STOP: not in the registry: {sorted(want - have)}")
    m = np.array([(k[0], plain(S.NAME[k])) not in want for k in S.KEYS])
    if (len(m), int(m.sum())) != (112, 87):
        sys.exit(f"STOP: {int(m.sum())} of {len(m)} brands stay; Entry 3 says 87 of 112")
    return m


def vendor(m):
    return "Anthropic" if m.startswith("claude") else "Google" if m.startswith("gemini") else "OpenAI"


def panel(c):
    """The rounds and seats of the registered scorer, by its own rule."""
    rounds = tuple(rd for rd in S.ROUNDS if not K.blocking([m for m in c if S.answered(c[m], (rd,)) >= K.MIN_ANSWERED]))
    good = [m for m in c if rounds and S.answered(c[m], rounds) >= K.MIN_ANSWERED]
    old, new = ([K.seat(s, good) for s in seats] for seats in (K.OLD_SEATS, K.NEW_SEATS))
    if None in old + new or len(rounds) < K.MIN_ROUNDS:
        sys.exit("a seat is empty or fewer than two rounds are complete: no reading")
    return rounds, old, new


def score_two(X):
    """The score over two models. The bound of the ratio is 12 here (9 with three models); ranks don't depend on it."""
    n = np.maximum(X, 0).sum((1, 2, 3))
    ratio = T.ratio(X) * (T.M - 1)                                       # undo the division by M - 1 = 2; it is 1 here
    return np.where(n >= 4, np.where(T.inclusion(X) >= 1, 100.0, 100 * (1 - ratio / 12)), np.nan)


def readings(c, draws=K.DRAWS):
    rounds, old, new = panel(c)
    mask = keep_mask()
    vals = S.values(c, old, T.score, rounds) + S.values(c, new, T.score, rounds)
    res = {"rounds": [list(r) for r in rounds], "older": old, "newest": new,
           "primary_as_registered": T.analyse(vals, S.G, K.SEED_BOOT, draws),
           "without_named_brands": T.analyse([np.where(mask, v, np.nan) for v in vals], S.G, K.SEED_BOOT, draws),
           "without_vendor": {}}
    for v in ("Anthropic", "OpenAI", "Google"):
        o, n = ([m for m in g if vendor(m) != v] for g in (old, new))
        if len(o) != 2 or len(n) != 2:
            sys.exit(f"STOP: leaving {v} out doesn't leave two models a side: {o} {n}")
        res["without_vendor"][v] = {"older": o, "newest": n, **T.analyse(S.values(c, o, score_two, rounds) + S.values(c, n, score_two, rounds), S.G, K.SEED_BOOT, draws)}
    return res


def made_up(seed=1):
    rng = np.random.default_rng(seed)
    models = [s[0] if isinstance(s, (list, tuple)) else s for s in list(K.OLD_SEATS) + list(K.NEW_SEATS)]
    p = rng.beta(1.5, 1.5, (len(S.KEYS), 1, 1))
    return {m: (rng.random((len(S.KEYS), K.RUNS, T.F)) < np.clip(p + rng.normal(0, .15, p.shape), .02, .98)).astype(int) for m in models}


def main():
    if sys.argv[1:] == ["--check"]:
        r = readings(made_up(), 200)
        for k in ("primary_as_registered", "without_named_brands"):
            print("MADE UP", k, r[k]["n"], r[k]["drop"])
        for v, x in r["without_vendor"].items():
            print("MADE UP without", v, x["older"], x["newest"], x["n"], x["drop"])
        return
    if sys.argv[1:] != ["--run"]:
        sys.exit(__doc__)
    if OUT.exists():
        sys.exit("REFUSED: already run once")
    verdicts = json.loads((K.DATA / "v68_verdicts.json").read_text(encoding="utf-8"))
    with open(K.DATA / "v68_coded.csv", encoding="utf-8") as f:
        r = readings(S.cubes(list(csv.DictReader(f))))
    a, b = r["primary_as_registered"], verdicts["H_Model_Change"]
    if (a["n"], round(a["drop"]["est"], 9)) != (b["n"], round(b["drop"]["est"], 9)):
        sys.exit("STOP: this program doesn't reproduce the registered drop")
    OUT.write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: r[k]["drop"] for k in ("primary_as_registered", "without_named_brands")}), json.dumps({v: x["drop"] for v, x in r["without_vendor"].items()}))


if __name__ == "__main__":
    main()
