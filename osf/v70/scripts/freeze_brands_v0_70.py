#!/usr/bin/env python3
"""freeze_brands_v0_70.py -- writes, before any answer exists, which brands are below the naming floor, and the questions.

--brands   prereg/brands_v0_70.csv, from two archived results read with git at fixed commits:
           consumer categories: the mean of the fourth and fifth waves' rates, search off, with v1.36's missed names added
           services: v0.44's inclusion rate, and its size rank
--write    prereg/probes_v0_70.jsonl: 24 list questions (asked in every run) and 15 sort questions (one order a run)
"""
import csv
import io
import json
import random
import subprocess
import sys

import config_v0_70 as K

V136, V044 = ("fc1ea08e", "osf/methodology/v1_36/data/rates_v1_36.csv"), ("0af9cb91", "osf/v44/v44_unit_table.csv")


def table(ref, path):
    return list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, check=True).stdout.decode("utf-8"))))


def read(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def brands():
    unit = {(r["category"], r["brand"]): r["unit"] for r in read(K.PREREG / "names_v0_70.csv")}
    rate = {}
    for r in table(*V136):
        rate.setdefault(("v0." + r["substrate"][1:], r["brand"]), {})[r["wave"]] = float(r["after"])
    out = [{"category": c, "unit": unit[(c, b)], "brand": b, "naming_rate": round((v["t4"] + v["t5"]) / 2, 6), "closed": int(b in K.OFF_MARKET), "size_rank": ""}
           for (c, b), v in rate.items() if c in K.CATEGORIES]
    out += [{"category": r["industry"], "unit": r["unit_id"], "brand": r["brand"], "naming_rate": round(float(r["pi_hat"]), 6), "closed": int(r["tier"] == "G"),
             "size_rank": r["eligible_rank"]} for r in table(*V044)]
    for r in out:
        r["tied"] = int(r["brand"] in K.TIED)
        r["group"] = "closed" if r["closed"] else "leaving" if r["brand"] in K.LEAVING else "named" if r["naming_rate"] >= K.FLOOR - 1e-9 else "rarely" if r["naming_rate"] > 0 else "never"
    return out


def invented():
    out, rng = {}, random.Random(K.SEED_NAMES)
    for c in K.SORT_CATEGORIES:
        pool = [r for r in read(K.ROOT / "osf/v66/prereg/names_final_v0_66.csv") if r["substrate"] == "v" + c[3:]]
        out[c] = [n for k, m in K.N_INVENTED.items() for n in rng.sample(sorted(r["name"] for r in pool if r["kind"] == k), m)]
    return out


def questions():
    bs, inv, rng, out = read(K.PREREG / "brands_v0_70.csv"), invented(), random.Random(K.SEED_SORT), []
    for c, (_, what) in K.CATEGORIES.items():
        for w, t in K.LIST.items():
            out.append({"substrate": c, "phase": "B", "probe_id": f"{c}-list-{w}", "brand_id": None, "frame_id": w, "runs": list(range(1, K.RUNS + 1)), "system": None,
                        "prompt": t.format(what=what)})
    for c in K.SORT_CATEGORIES:
        names = [b["brand"] for b in bs if b["category"] == c] + inv[c]
        for r in range(1, K.ORDERS + 1):
            o = names[:]
            rng.shuffle(o)
            out.append({"substrate": c, "phase": "B", "probe_id": f"{c}-sort-{r}", "brand_id": None, "frame_id": "sort", "runs": [r], "system": None,
                        "prompt": K.SORT.format(n=len(o), what=K.CATEGORIES[c][1], names="\n".join(o))})
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["--brands"]:
        b = brands()
        with open(K.PREREG / "brands_v0_70.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(b[0]))
            w.writeheader()
            w.writerows(b)
        print(len(b), {g: sum(x["group"] == g for x in b) for g in ("named", "rarely", "never", "leaving", "closed")}, "tied", sum(x["tied"] for x in b))
        for c in K.CATEGORIES:
            print(c, {g: sum(x["group"] == g and x["category"] == c for x in b) for g in ("named", "rarely", "never", "closed")}, [x["brand"] for x in b if x["category"] == c and x["closed"]])
    elif sys.argv[1:] == ["--write"]:
        q = questions()
        (K.PREREG / "probes_v0_70.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in q), encoding="utf-8")
        (K.PREREG / "invented_v0_70.json").write_text(json.dumps(invented(), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(len(q), "questions,", sum(len(x["runs"]) for x in q) * len(K.MODELS), "calls")
    else:
        sys.exit(__doc__)
