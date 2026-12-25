#!/usr/bin/env python3
"""score3_v1_45.py -- a third scorer of v1.45, written from the text of the registration alone, before any other script of the kit was opened.

Exact fractions from the counts to the two numbers of a category; floats only for the interval. No function shared with the kit, no numpy, no scipy.

DEVIATIONS.md, Entries 1 and 2: the version frozen first, and what was changed after the comparison because the text had changed.

  score3_v1_45.py --compare                                       after the first scorer: the same answers, every number beside the test too
  score3_v1_45.py CODED.csv [JOINS.csv or -] [TIES.csv or -]      prints JSON, writes nothing
"""
import csv
import json
import math
import os
import sys
import unicodedata
from collections import defaultdict
from fractions import Fraction as F

SETS = ("grid", "claude", "openai", "google")
MODELS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
MIN_Q, MIN_BRANDS, MIN_CATEGORIES = 8, 4, 14


def read(path):
    if not path or path == "-" or not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def bare(name):
    """Letters and digits only, for the marks of a tie."""
    return "".join(ch for ch in unicodedata.normalize("NFKD", name.casefold()) if ch.isalnum())


def answers(coded, joins):
    """{category: {set: {question: {model: set of brands}}}}, the joins applied as v0.80 publishes them (an empty brand is no brand)."""
    to = {(j["category"], "~" + j["name"].lstrip("~")): j["brand"] for j in joins}
    out = defaultdict(lambda: defaultdict(lambda: defaultdict(dict)))
    for r in coded:
        if r["set"] in SETS and r["model"] in MODELS:
            names = {to.get((r["category"], b), b) for b in r["brands"].split("|") if b}
            out[r["category"]][r["set"]][r["question"]][r["model"]] = {b for b in names if b}
    return out


def usable(data):
    """v0.80's rule (90% of a model's 48 answers) and 8 questions a set that all three answered."""
    share = lambda m: F(sum(m in a for s in SETS for a in data.get(s, {}).values()), 48)
    return all(share(m) >= F(9, 10) for m in MODELS) and all(sum(len(a) == 3 for a in data.get(s, {}).values()) >= MIN_Q for s in SETS)


def category(data, sets, models, floor, skip):
    """The misses of one category as fractions, or None if it can't be used."""
    full = {s: [a for a in data.get(s, {}).values() if all(m in a for m in models)] for s in sets}
    if any(len(full[s]) < MIN_Q for s in sets):
        return None
    names = {b for s in sets for a in full[s] for m in models for b in a[m]}
    mean, var, size = {}, {}, {s: len(full[s]) for s in sets}
    kept = []
    for b in sorted(names):
        if bare(b) in skip:
            continue
        for s in sets:
            x = [F(sum(b in a[m] for m in models), len(models)) for a in full[s]]
            mean[b, s] = sum(x) / len(x)
            var[b, s] = sum((y - mean[b, s]) ** 2 for y in x) / (len(x) - 1)
        if sum(mean[b, s] for s in sets) / len(sets) >= floor:
            kept.append(b)
    if len(kept) < MIN_BRANDS:
        return None
    total = dict.fromkeys(("one", "mix12", "mix6", "doubling"), F(0))
    for b in kept:
        for left in sets:
            others = [s for s in sets if s != left]
            k, truth = len(others), mean[b, left]
            far = (sum(mean[b, s] for s in others) / k - truth) ** 2
            total["one"] += sum((mean[b, s] - truth) ** 2 for s in others) / k
            total["doubling"] += sum(var[b, s] / (2 * size[s]) for s in others) / k
            for name, part in (("mix12", k), ("mix6", 2 * k)):
                total[name] += far + sum(var[b, s] * (F(part, size[s]) - F(1, size[s])) for s in others) / k ** 2
    return {n: t / (len(kept) * len(sets)) for n, t in total.items()} | {"brands": len(kept)}


def t975(df):
    """The 97.5% point of Student's t, by Simpson's rule and bisection."""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)

    def area(x, n=4000):
        h = x / n
        f = [c * (1 + (i * h) ** 2 / df) ** (-(df + 1) / 2) for i in range(n + 1)]
        return h / 3 * (f[0] + f[-1] + 4 * sum(f[1:-1:2]) + 2 * sum(f[2:-1:2]))
    lo, hi = 0.0, 20.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if area(mid) < 0.475 else (lo, mid)
    return (lo + hi) / 2


def verdict(values):
    n = len(values)
    if n < 2:
        return {"mean": float(values[0]) if n else None, "low": None, "high": None, "label": "UNDETERMINED"}
    m = sum(values) / n
    half = t975(n - 1) * math.sqrt(float(sum((v - m) ** 2 for v in values) / (n - 1)) / n)
    lo, hi = float(m) - half, float(m) + half
    word = "UNDETERMINED" if n < MIN_CATEGORIES else "CONFIRMED" if lo > 0 else "FALSIFIED" if hi < 0 else "UNDETERMINED"
    return {"mean": float(m), "low": lo, "high": hi, "label": word}


def bare_interval(x):
    return {k: v for k, v in verdict(list(x.values())).items() if k != "label"}


def run(data, sets=SETS, models=MODELS, floor=F(1, 10), skip=frozenset()):
    rows = {c: category(data[c], sets, models, floor, skip) for c in sorted(data) if usable(data[c])}
    use = {c: r for c, r in rows.items() if r and r["one"]}
    writers = {c: (r["one"] - r["mix12"] - r["doubling"]) / r["one"] for c, r in use.items()}
    half = {c: (r["one"] - r["mix6"]) / r["one"] for c, r in use.items()}
    even = {c: (r["one"] - r["mix12"]) / r["one"] for c, r in use.items()}
    return {"categories": len(use), "H_Writers": verdict(list(writers.values())), "same number of questions": bare_interval(even), "half the questions": bare_interval(half),
            "by_category": {c: {n: float(r[n]) for n in ("one", "mix12", "mix6", "doubling", "brands")} | {"writers": float(writers[c]), "half": float(half[c])} for c, r in use.items()}}


def score(coded, joins=(), ties=()):
    data = answers(coded, joins)
    out = run(data)
    data = {c: data[c] for c in out["by_category"]}
    beside = {f"without set {s}": run(data, sets=tuple(x for x in SETS if x != s)) for s in SETS}
    beside |= {f"without {m}": run(data, models=tuple(x for x in MODELS if x != m)) for m in MODELS}
    beside |= {"floor 5%": run(data, floor=F(1, 20)), "floor 20%": run(data, floor=F(1, 5)), "without the marked brands": run(data, skip=frozenset(bare(t["brand"]) for t in ties))}
    out["beside"] = {k: {n: v[n] for n in ("categories", "H_Writers", "same number of questions", "half the questions")} for k, v in beside.items()}
    return out


def differences(first, mine):
    """Every place where the first scorer's file and this program part: labels, counts, and numbers by more than 0.000001."""
    names = {"brands named in 5% or more": "floor 5%", "brands named in 20% or more": "floor 20%", "without the brands with a tie": "without the marked brands"}
    names |= {f"without the set {s}": f"without set {s}" for s in SETS} | {f"without {m}": f"without {m}" for m in MODELS}
    out = []
    pairs = [("the test", first, mine)] + [(k, first.get("beside", {}).get(k), mine["beside"][v]) for k, v in names.items() if first["categories"]]
    for where, a, b in pairs:
        if a is None or a["categories"] != b["categories"] or a["H_Writers"]["label"] != b["H_Writers"]["label"]:
            out.append((where, "label or categories"))
            continue
        for h in ("H_Writers", "same number of questions", "half the questions"):
            for x, y in (("value", "mean"), ("low", "low"), ("high", "high")):
                if b["categories"] > 1 and abs(a[h][x] - b[h][y]) > 1e-6:
                    out.append((where, h, x, a[h][x], b[h][y]))
    return out


def compare():
    import inputs_v1_45 as I        # only to read the files that the first scorer read
    import lock_v1_45 as L
    L.guard()
    p = I.K.DATA / "v145_verdicts.json"
    if not p.exists():
        sys.exit("REFUSED: the first scorer hasn't run")
    first = json.loads(p.read_text())
    I.K.TEST_REF = first["v0_80_commit"]
    _, coded, joins, ties = I.fetch()
    d = differences(first, score(coded, joins, ties))
    print("THIRD SCORER: SAME" if not d else f"THIRD SCORER: DIFFERENT {d}")
    sys.exit(bool(d))


if __name__ == "__main__":
    if sys.argv[1:] == ["--compare"]:
        compare()
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    a = sys.argv[1:] + ["-", "-"]
    print(json.dumps(score(read(a[0]), read(a[1]), read(a[2])), indent=1, ensure_ascii=False))
