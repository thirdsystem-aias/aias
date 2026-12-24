#!/usr/bin/env python3
"""build_registry_v0_79.py -- brands, names and questions from the frozen inputs. Without an argument it checks that everything comes out the same.
  --write   writes prereg/brands, names and probes"""
import csv
import io
import json
import sys
from collections import Counter

import config_v0_79 as K

COPY = ["owner_today", "status_today", "asked_before", "known", "known_raters", "liked", "liked_raters", "familiarity", "views_2024", "language_editions", "since", "price_step"]


def read(name, folder=K.INPUTS):
    return list(csv.DictReader((folder / name).read_text(encoding="utf-8").splitlines()))


def text(rows):
    b = io.StringIO()
    w = csv.DictWriter(b, list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return b.getvalue()


def registry():
    src, sign, term = read("sources_v0_79.csv"), {}, {r["brand"]: r for r in read("search_terms_v0_79.csv")}
    for r in read("ties_v0_79.csv"):
        if r["sign"] and r["sign"] not in sign.get(r["brand"], ""):
            sign[r["brand"]] = sign.get(r["brand"], "") + r["sign"]
    price = {r["brand"]: r["confirmed"] for r in src if r["what"] == "price step"}
    other = {r["brand"]: r["other_value"] for r in src if r["what"] == "year"}
    out = []
    for b in read("brand_sheet_v0_79.csv"):
        n = b["brand"]
        out.append({"category": b["question"], "brand": n, **{c: b[c] if c != "since" or n not in K.NO_AGE else "" for c in COPY}, "since_other": "" if n in K.NO_AGE else other[n] or b["since"], "price_confirmed": price.get(n, ""),
                    "mark": sign.get(n, ""), "search_term": term[n]["term"], "search_words": term[n]["words"]})
    out.sort(key=lambda r: (K.CATEGORIES.index(r["category"]), -float(r["known"])))
    if dict(Counter(r["category"] for r in out)) != K.BRANDS_IN or len({(r["category"], r["brand"]) for r in out}) != K.N_BRANDS:
        sys.exit("STOP: the list isn't the one the questions were set for")
    return out


def questions():
    return [{"substrate": c, "phase": "B", "probe_id": f"{q}-{c}", "frame_id": q, "brand_id": None, "runs": list(range(1, K.RUNS + 1)), "system": None,
             "prompt": t.format(w=K.WORD[c], k=K.SPELL[K.ASK[c]])} for q, t in K.QUESTIONS.items() for c in K.CATEGORIES]


def build():
    reg = registry()
    names = read("accepted_names_v0_79.csv")
    if {(r["category"], r["brand"]) for r in names} != {(r["category"], r["brand"]) for r in reg}:
        sys.exit("STOP: a brand has no accepted name, or a name has no brand")
    return {"brands_v0_79.csv": text(reg), "names_v0_79.csv": text(names), "probes_v0_79.jsonl": "".join(json.dumps(q, ensure_ascii=False) + "\n" for q in questions())}, reg


if __name__ == "__main__":
    files, reg = build()
    print(len(reg), "brands,", sum(r["price_step"] != "" for r in reg), "with a price step,", sum(bool(r["mark"]) for r in reg), "marked,", sum(bool(r["asked_before"]) for r in reg), "asked about before")
    if sys.argv[1:] == ["--write"]:
        for f, t in files.items():
            (K.PREREG / f).write_text(t, encoding="utf-8")
        print("written")
    else:
        bad = [f for f, t in files.items() if (K.PREREG / f).read_text(encoding="utf-8") != t]
        print("registry DIFFERS: " + ", ".join(bad) if bad else "registry comes out the same")
        sys.exit(1 if bad else 0)
