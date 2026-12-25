#!/usr/bin/env python3
"""made_up_v0_93.py -- made-up codes for every kind of result of v0.93, counted by the study's own scorer, to test the texts. Written on December 25, 2026, before any
coverage was counted. No answer is read, and the brands have invented names. Usage: made_up_v0_93.py OUT      writes one folder a case, each with a MADE_UP file"""
import csv
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "osf/v93/scripts"))
import config_v0_93 as K  # noqa: E402
import score_v0_93 as S  # noqa: E402

AIS, OLD = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"), ("claude-opus-4-5", "gpt-4o", "gemini-2.5-flash", "claude-fable-5-2")
OTHER = {"v0.20": 9, "v0.21": 9, "v0.23": 9, "INS": 7, "HOT": 7}      # categories that v1.44 asked about, too


def rows(c, cover, unknown=0.0, seed=1, skew=1.0):
    """cover: the chance that a recommendation is on the list. unknown: names in none of the files. skew: how much the first missing brand stands out."""
    g = random.Random(f"{c}{seed}")
    on, off = [f"Listed Name {i}" for i in range(1, 21)], [f"Missing Name {i} & Co" for i in range(1, 41)]
    w_on, w_off = [1 / i for i in range(1, 21)], [1 / i ** skew for i in range(1, 41)]
    out = []
    for study, qs, ais in (("v0.75", 30, AIS), ("v1.28", 15, AIS), ("v1.44", OTHER.get(c, 0), OLD)):
        for q in range(qs):
            for m in ais:
                for run in range(1, 4):
                    n = g.randint(3, 8)
                    L, U = set(), set()
                    for _ in range(n):
                        (L.add(g.choices(on, w_on)[0]) if g.random() < cover else U.add(g.choices(off, w_off)[0]))
                    X = ["Unsorted"] if g.random() < unknown * n else []
                    out.append({"study": study, "part": S.part(study), "category": c, "question": f"{study}-{q}", "model": m, "run": run, "how": "entries", "listed": sorted(L), "unlisted": sorted(U), "unknown": X})
    return out


OWN = {c: {f"Missing Name {i} & Co": "Listed Name 1" for i in (1, 2)} if c == "HOT" else {} for c in K.CATEGORIES}
mix = lambda *v: dict(zip(K.CATEGORIES, v))      # noqa: E731
CASES = {
    "mixed": (mix(.45, .62, .38, .9, .55, .7, .93, .8, .85, .75, .88), {}, 1),
    "all_high": ({c: .985 for c in K.CATEGORIES}, {}, 1),
    "all_low": ({c: .2 for c in K.CATEGORIES}, {}, .2),
    "nothing_missing": ({c: 1.0 for c in K.CATEGORIES}, {}, 1),
    "two_without_a_figure": (mix(.45, .62, .38, .9, .55, .7, .93, .8, .85, .75, .88), {"HOT": .1, "GRO": .05}, 1),
    "other_names": (mix(.45, .72, .38, .9, .55, .7, .8, .8, .85, .75, .88), {}, 1, {"v0.21": "Anastasia", "QSR": "Panda", "HOT": "Lodge at", "v0.23": "Poli"}),
    "one_with_a_figure": ({c: .6 for c in K.CATEGORIES}, {c: .1 for c in K.CATEGORIES if c != "INS"}, 1),
    "no_figure": ({c: .6 for c in K.CATEGORIES}, {c: .1 for c in K.CATEGORIES}, 1),
}


def result(cover, unknown, skew, swap=None, seed=1):
    """swap: {category: a name of the locked file that is no missing brand of its own}. It stands in the place of the first missing brand."""
    R = [r for c in K.CATEGORIES for r in rows(c, cover[c], unknown.get(c, 0), seed, skew)]
    for r in R:
        r["unlisted"] = [(swap or {}).get(r["category"], b) if b == "Missing Name 1 & Co" else b for b in r["unlisted"]]
    res, tables = S.score(R, OWN)
    g = random.Random(seed)
    some = {c: {k: (None if v[k] is None else min(1, v[k] + g.uniform(-.04, .02))) for k in ("cover", "low", "high")} for c, v in res["categories"].items()}
    return res, tables, some


def write(out, name, seed=1):
    d = Path(out) / name
    d.mkdir(parents=True, exist_ok=True)
    save(d, *result(*CASES[name], seed=seed))
    return d


def save(d, res, tables, some):
    with open(d / "v93_brands.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["category", "brand", "listed", "share", "place_on_list", "place_open"], lineterminator="\n")
        w.writeheader()
        w.writerows({"category": c, **p, "share": round(p["share"], 4)} for c, P in tables.items() for p in P)
    (d / "v93_counts.json").write_text(json.dumps(res) + "\n", encoding="utf-8")
    (d / "v93_anywhere.json").write_text(json.dumps(some) + "\n", encoding="utf-8")
    (d / "MADE_UP").write_text("Made-up codes and invented brands. Nothing here is a result.\n", encoding="utf-8")


if __name__ == "__main__":
    for n in CASES:
        print(write(sys.argv[1], n).name)
