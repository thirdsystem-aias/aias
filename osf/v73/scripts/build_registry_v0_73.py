#!/usr/bin/env python3
"""build_registry_v0_73.py -- brands, names and questions from the frozen inputs. Without an argument it checks that everything comes out the same.
  --write   writes prereg/brands, names and probes"""
import csv
import io
import json
import sys
from collections import Counter

import config_v0_73 as K
import outside_v0_73 as O


def text(rows):
    b = io.StringIO()
    w = csv.DictWriter(b, list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return b.getvalue()


def registry():
    F, out = O.figures(), []
    num = lambda x: "" if x != x else round(x, 5)      # noqa: E731
    for c in O.read("companies_v0_73.csv"):
        f, i = F[int(c["cik"])], c["industry"]
        t = O.sales_tag(f, K.YEAR, i)
        if t is None:
            sys.exit(f"STOP: no sales for {c['brand']}")
        a = next((x for x in K.AD_TAGS if (x, K.YEAR) in f), None)
        out.append({"category": i, "brand": c["brand"], "cik": c["cik"], "entity": f[t, K.YEAR][1], "sales_tag": t, "sales": f[t, K.YEAR][0], "ads_tag": a or "", "ads": f[a, K.YEAR][0] if a else "",
                    "past": num(O.growth(f, t, 2026)), "past2": num(O.growth(f, t, 2025)), "franchised": int(c["brand"] in K.FRANCHISED), "online": int(c["brand"] in K.ONLINE), "tie": int(c["brand"] in K.TIED)})
    out.sort(key=lambda r: (K.CATEGORIES.index(r["category"]), -r["sales"]))
    short = [k for k, n in Counter(r["category"] for r in out).items() if n < K.MIN_IN_CATEGORY]
    if short:
        sys.exit(f"STOP: too few brands in {short}")
    return out


def check_read(reg):
    """The company name behind every figure has been read by eye: inputs/names_read_v0_73.csv holds it with the same brand and the same figures."""
    seen = {r["cik"]: r for r in O.read("names_read_v0_73.csv") if r["reading"] == "yes"}
    for r in reg:
        s = seen.get(r["cik"])
        if not s or (s["brand"], s["entity"], s["sales"], s["ads"]) != (r["brand"], r["entity"], str(r["sales"]), str(r["ads"])):
            sys.exit(f"STOP: not read by eye: {r['brand']} < {r['entity']}")
    return len(reg)


def names(reg):
    a = {c["cik"]: c["accepted_names"].split("|") for c in O.read("companies_v0_73.csv")}
    return [{"category": r["category"], "brand": r["brand"], "name": x.rstrip("$"), "whole_line": int(x.endswith("$"))} for r in reg for x in a[r["cik"]]]


def questions():
    return [{"substrate": c, "phase": "B", "probe_id": f"{q}-{c}", "frame_id": q, "brand_id": None, "runs": list(range(1, K.RUNS + 1)), "system": None, "prompt": t.format(w=K.WORD[c], k=K.SPELL[K.ASK[c]])} for q, t in K.QUESTIONS.items() for c in K.CATEGORIES]


def build():
    reg = registry()
    n = check_read(reg)
    return {"brands_v0_73.csv": text(reg), "names_v0_73.csv": text(names(reg)), "probes_v0_73.jsonl": "".join(json.dumps(q, ensure_ascii=False) + "\n" for q in questions())}, n, reg


if __name__ == "__main__":
    files, n, reg = build()
    print(f"{n} brands, the company behind every figure read by eye; {sum(r['ads'] != '' for r in reg)} report advertising, {sum(r['past'] != '' for r in reg)} have quarterly growth")
    if sys.argv[1:] == ["--write"]:
        for f, t in files.items():
            (K.PREREG / f).write_text(t, encoding="utf-8")
        print("written")
    else:
        bad = [f for f, t in files.items() if (K.PREREG / f).read_text(encoding="utf-8") != t]
        print("registry DIFFERS: " + ", ".join(bad) if bad else "registry comes out the same")
        sys.exit(1 if bad else 0)
