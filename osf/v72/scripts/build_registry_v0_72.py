#!/usr/bin/env python3
"""build_registry_v0_72.py -- brands, names and questions from the frozen inputs. Without an argument it checks that everything comes out the same.
  --write   writes prereg/brands, names and probes"""
import csv
import io
import json
import sys
from collections import defaultdict

import config_v0_72 as K
import outside_v0_72 as O


def text(rows):
    b = io.StringIO()
    w = csv.DictWriter(b, list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return b.getvalue()


def registry():
    ord_ = O.frozen()
    now, _ = O.sums(ord_, K.NOW_MONTHS)
    level, lt = O.sums(ord_, K.LEVEL)
    base, before, before2 = (O.sums(ord_, s) for s in (K.BASE, K.BEFORE, K.BEFORE2))
    recent, recent0, recent1 = (O.sums(ord_, s) for s in (K.RECENT, K.RECENT0, ("2024-08", "2024-11")))
    use, dol, st = set(O.months(*K.NOW_MONTHS)), defaultdict(float), defaultdict(int)
    for k, b, m, _, _, d, s in ord_:
        if m in use and b:
            dol[k, b] += d
            st[k, b] += s
    out, cut = [], {}
    num = lambda x: "" if x != x else round(x, 5)      # noqa: E731
    for k in K.CATEGORIES:
        v = sorted(((x, b) for (kk, b), x in now.items() if kk == k and x >= K.MIN_LITERS and (k, b) not in K.OUT), key=lambda z: (-z[0], z[1]))
        cut[k] = v[:K.TOP][-1][0]
        for x, b in v[:K.TOP]:
            g, g2 = O.change(base, before, (k, b)), O.change(before, before2, (k, b))
            out.append({"category": k, "brand": b, "liters": round(x, 1), "dollars": round(dol[k, b]), "stores": st[k, b], "price": round(dol[k, b] / x, 3), "level": round(level[k, b] / lt[k], 8),
                        "past": "" if g != g else round(g, 5), "past2": "" if g2 != g2 else round(g2, 5), "recent": num(O.change(recent, recent0, (k, b))), "recent_before": num(O.change(recent0, recent1, (k, b))), "iowa": int(b in K.IOWA), "store_brand": int(b in K.STORE), "tie": int(b in K.TIED)})
    return out, cut


def check_unlisted(cut):
    """No group of products without a rule may outsell the last brand taken."""
    use, v = set(O.months(*K.NOW_MONTHS)), defaultdict(float)
    kind = {r["item_no"]: r for r in O.rows_of("iowa_products_v0_72.csv.gz")}
    for r in O.rows_of("iowa_months_v0_72.csv.gz"):
        p = kind[r["item_no"]]
        if r["month"] in use and O.brand(p["im_desc"], p["kind"]) is None:
            v[p["kind"], " ".join(O.MARKS.sub("", p["im_desc"].upper()).split()[:2])] += float(r["liters"])
    bad = [(k, x) for k, x in v.items() if x >= cut[k[0]]]
    if bad:
        sys.exit(f"STOP: products without a rule outsell the last brand taken: {bad}")


def check_read(reg):
    """Every product behind a figure has been read by eye: its description is in inputs/names_read_v0_72.csv with the same brand."""
    seen = {(r["kind"], r["description"]): r["brand"] for r in csv.DictReader((K.INPUTS / "names_read_v0_72.csv").read_text(encoding="utf-8").splitlines()) if r["reading"] == "yes"}
    mine = {(r["category"], r["brand"]) for r in reg}
    n = 0
    for p in O.rows_of("iowa_products_v0_72.csv.gz"):
        b = O.brand(p["im_desc"], p["kind"])
        if (p["kind"], b) in mine:
            n += 1
            if seen.get((p["kind"], p["im_desc"])) != b:
                sys.exit(f"STOP: not read by eye: {p['kind']} {b}: {p['im_desc']}")
    return n


def names(reg):
    r = {(x["kind"], x["brand"]): x["accepted_names"].split("|") for x in csv.DictReader((K.INPUTS / "brand_rules_v0_72.csv").read_text(encoding="utf-8").splitlines())}
    return [{"category": x["category"], "brand": x["brand"], "name": a.rstrip("$"), "whole_line": int(a.endswith("$"))} for x in reg for a in r[x["category"], x["brand"]]]


def questions():
    return [{"substrate": c, "phase": "B", "probe_id": f"{q}-{c}", "frame_id": q, "brand_id": None, "runs": list(range(1, K.RUNS + 1)), "system": None, "prompt": t.format(w=K.WORD[c])}
            for q, t in K.QUESTIONS.items() for c in K.CATEGORIES]


def build():
    reg, cut = registry()
    check_unlisted(cut)
    n = check_read(reg)
    return {"brands_v0_72.csv": text(reg), "names_v0_72.csv": text(names(reg)), "probes_v0_72.jsonl": "".join(json.dumps(q, ensure_ascii=False) + "\n" for q in questions())}, n, len(reg)


if __name__ == "__main__":
    files, n, b = build()
    print(f"{b} brands; {n} products behind them, every description read by eye")
    if sys.argv[1:] == ["--write"]:
        for f, t in files.items():
            (K.PREREG / f).write_text(t, encoding="utf-8")
        print("written")
    else:
        bad = [f for f, t in files.items() if (K.PREREG / f).read_text(encoding="utf-8") != t]
        print("registry DIFFERS: " + ", ".join(bad) if bad else "registry comes out the same")
        sys.exit(1 if bad else 0)
