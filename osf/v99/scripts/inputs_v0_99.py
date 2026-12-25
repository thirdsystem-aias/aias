#!/usr/bin/env python3
"""inputs_v0_99.py -- the one step that waits for v0.80's score. It copies v0.80's answers for the eight categories and fixes the lists of brands,
the spellings and the number of categories. After it no choice is open. Nothing is asked and nothing is spent.
Usage: inputs_v0_99.py --from REF     a commit, branch or tag that holds v0.80's result (osf/v80/data/v80_verdicts.json)"""
import csv
import io
import json
import subprocess
import sys
from collections import Counter

import config_v0_99 as K
import read_v0_99 as RD

D = "osf/v80/data/"


def show(ref, path, need=True):
    r = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, text=True)
    if r.returncode and need:
        sys.exit(f"STOP: {path} isn't in {ref}. v0.80 has to be scored first")
    return "" if r.returncode else r.stdout


def table(rows, names):
    f = io.StringIO()
    w = csv.DictWriter(f, names, extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return f.getvalue()


def size(raw):
    """v0.80's cost of an answered call by model, from its own ledger lines, and the categories that follow."""
    usd, n = Counter(), {}
    for x in raw.splitlines():
        r = json.loads(x)
        if r["probe_id"].split("-")[1] in ("six", "six5"):      # running text, another kind of answer
            continue
        usd[r["model_requested"]] += r["cost_usd"]
        if r["status"] == "ok" and (r["text"] or "").strip():
            n.setdefault(r["model_requested"], set()).add(r["call_id"])
    per = {m: round(usd[m] / len(n[m]), 6) for m in K.MODELS}
    mean = round(sum(per.values()) / 3, 6)
    return per, mean, len(K.NAMES) if mean <= K.MOST_USD_PER_CALL else K.FEW


def top(rows, category):
    """The 24 brands named in the most answers of the four sets; of equals, the first in the alphabet."""
    c = Counter(b for r in rows if r["category"] == category for b in set(r["brands"].split("|")) if b)
    return sorted(c, key=lambda b: (-c[b], RD.key(b), b))[:K.N_BRANDS], c


def spellings(category, listed, known, joins):
    """Every spelling that v0.80 knew in the category, the ones it joined, and the plain form of names it met for the first time. Brands outside the
    list stay in, so that a longer name (another brand) isn't read as the shorter one."""
    t = {}
    for r in known:
        if r["category"] == category:
            t.setdefault(RD.key(r["name"]), r["brand"])
    for (c, n), b in joins.items():
        if c == category and b:
            t[RD.key(n)] = b
    for b in listed:
        t.setdefault(RD.key(b), b)
    return [{"category": category, "spelling": k, "brand": b, "listed": int(b in listed)} for k, b in sorted(t.items()) if k]


def build(files):
    """files: the texts of v0.80's coded answers, joins, raw answers and spellings -> {file name: text}"""
    joins = {(r["category"], "~" + r["name"].lstrip("~")): r["brand"] for r in csv.DictReader(io.StringIO(files["joins"]))}
    rows = [r for r in csv.DictReader(io.StringIO(files["coded"])) if r["set"] in K.OLD_SETS and r["category"] in K.NAMES]
    for r in rows:
        r["brands"] = "|".join(b for b in dict.fromkeys(joins.get((r["category"], x), x) for x in r["brands"].split("|") if x) if b)
    per, mean, n = size(files["raw"])
    answered = Counter((r["category"], r["model"]) for r in rows)
    good = [c for c in K.NAMES if min(answered[c, m] for m in K.MODELS) >= K.MIN_ANSWERED * 48]
    if len(good) < K.FEW:
        sys.exit(f"STOP: only {len(good)} of the eight categories are usable in v0.80")
    cats = good if len(good) == n == 8 else good[:K.FEW]
    known, B, L = list(csv.DictReader(io.StringIO(files["known"]))), [], []
    for c in cats:
        listed, count = top(rows, c)
        first = set(listed[:3])
        B += [{"category": c, "brand": b, "top_three": int(b in first)} for b in sorted(listed, key=RD.key)]
        L += spellings(c, set(listed), known, joins)
    return {"size_v0_99.json": json.dumps({"categories": cats, "usd_per_call": per, "mean_usd_per_call": mean, "from": files["commit"]}, indent=1) + "\n",
            "brands_v0_99.csv": table(B, ["category", "brand", "top_three"]), "spellings_v0_99.csv": table(L, ["category", "spelling", "brand", "listed"]),
            "inputs/v80_coded.csv": table([r for r in rows if r["category"] in cats], ["category", "set", "question", "model", "lines"])}


def fetch(ref):
    show(ref, D + "v80_verdicts.json")
    commit = subprocess.run(["git", "rev-parse", ref + "^{commit}"], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout.strip()
    return {"coded": show(ref, D + "v80_coded.csv"), "joins": show(ref, D + "joins_v0_80.csv", False) or "category,name,brand\n", "raw": show(ref, D + "v80_raw.jsonl"), "known": show(ref, "osf/v80/prereg/names_v0_80.csv"), "commit": commit}


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "--from":
        sys.exit(__doc__)
    got = build(fetch(sys.argv[2]))
    for f, t in got.items():
        (K.PREREG / f).write_text(t, encoding="utf-8")
    s = json.loads(got["size_v0_99.json"])
    print(len(s["categories"]), "categories; v0.80 paid", s["mean_usd_per_call"], "a call;", got["brands_v0_99.csv"].count("\n") - 1, "brands")
