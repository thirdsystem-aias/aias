#!/usr/bin/env python3
"""build_questions_v0_75.py -- writes, before any answer exists, the brands and the questions.

--brands   prereg/brands_v0_75.csv: every registry brand of the five categories with its archived naming rate, read with git at
           fixed commits (v1.36's corrected rates for skincare, makeup and spirits; v0.44's rates for hotels and car insurance)
--write    prereg/probes_v0_75.jsonl: 36 questions a category drawn from the grid, and the six the program uses today, copied

The draw. The grid has a need (4 levels) and four parts with 3 levels: occasion, budget, buyer, form. For each need, 9 of the 81
combinations are taken so that every pair of levels of any two parts comes up equally often (an orthogonal array of nine rows):
occasion o and budget b run over all nine pairs, buyer = s - o - b and form = t + o - b, both modulo 3. Chance decides s and t, once for each
category and need (seed 297001). So nobody picks a question, and each level is asked equally often in every category.
"""
import csv
import io
import json
import random
import subprocess
import sys

import config_v0_75 as K

V136, V044 = ("fc1ea08e", "osf/methodology/v1_36/data/rates_v1_36.csv"), ("0af9cb91", "osf/v44/v44_unit_table.csv")
SIX = {"v0.20": ("v0.45-prereg-r1", "osf/v45/prereg/probes_v0_45.jsonl", "v20"), "v0.21": ("v0.45-prereg-r1", "osf/v45/prereg/probes_v0_45.jsonl", "v21"),
       "v0.23": ("v0.45-prereg-r1", "osf/v45/prereg/probes_v0_45.jsonl", "v23"), "HOT": ("v0.44-prereg-r1", "osf/v44/prereg/probes_v0_44.jsonl", "HOT"),
       "INS": ("v0.44-prereg-r1", "osf/v44/prereg/probes_v0_44.jsonl", "INS")}


def show(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, check=True).stdout.decode("utf-8")


def read(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def brands():
    unit = {(r["category"], r["brand"]): r["unit"] for r in read(K.PREREG / "names_v0_75.csv")}
    rate, out = {}, []
    for r in csv.DictReader(io.StringIO(show(*V136))):
        rate.setdefault(("v0." + r["substrate"][1:], r["brand"]), {})[r["wave"]] = float(r["after"])
    rows = [(c, unit[(c, b)], b, (v["t4"] + v["t5"]) / 2) for (c, b), v in rate.items() if c in K.CATEGORIES]
    rows += [(r["industry"], r["unit_id"], r["brand"], float(r["pi_hat"])) for r in csv.DictReader(io.StringIO(show(*V044))) if r["industry"] in K.CATEGORIES]
    for c, u, b, p in rows:
        out.append({"category": c, "unit": u, "brand": b, "archived_rate": round(p, 6), "judged": int(b not in K.CLOSED | K.LEAVING), "agency_tie": int(b in K.AGENCY), "supply_tie": int(b in K.SUPPLY)})
    return out


def draw():
    """[(category, need, occasion, budget, buyer, form)] in grid order"""
    rng, out = random.Random(K.SEED_GRID), []
    for c in K.CATEGORIES:
        for n in range(len(K.GRID["need"])):
            s, t = rng.randrange(3), rng.randrange(3)
            out += [(c, n, o, b, (s - o - b) % 3, (t + o - b) % 3) for o in range(3) for b in range(3)]
    return out


def text(c, *levels):
    _, what, field = K.CATEGORIES[c]
    part = {f: K.GRID[f][i].format(what=what, field=field) for f, i in zip(K.FACTORS, levels)}
    return K.SENTENCE.format(**part)


def questions():
    out = [{"substrate": c, "phase": "B", "probe_id": f"{c}-bank-" + "".join(map(str, lv)), "brand_id": None, "frame_id": "bank", "levels": dict(zip(K.FACTORS, lv)),
            "runs": list(range(1, K.RUNS + 1)), "system": None, "prompt": text(c, *lv)} for c, *lv in draw()]
    for c, (ref, path, sub) in SIX.items():
        ps = [p for p in map(json.loads, filter(str.strip, show(ref, path).splitlines())) if p["phase"] == "B" and p["substrate"] == sub]
        out += [{"substrate": c, "phase": "B", "probe_id": f"{c}-six-{i + 1}", "brand_id": None, "frame_id": "six", "levels": None, "runs": list(range(1, K.RUNS + 1)),
                 "system": p["system"], "prompt": p["prompt"]} for i, p in enumerate({p["probe_id"]: p for p in ps}.values())]
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["--brands"]:
        b = brands()
        with open(K.PREREG / "brands_v0_75.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(b[0]))
            w.writeheader()
            w.writerows(b)
        print(len(b), "brands,", sum(x["judged"] for x in b), "judged", {c: sum(x["judged"] for x in b if x["category"] == c) for c in K.CATEGORIES})
    elif sys.argv[1:] == ["--write"]:
        q = questions()
        (K.PREREG / "probes_v0_75.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in q), encoding="utf-8")
        L = ["# Every question of the study", "", "36 a category from the grid, then the six that the program uses today, copied byte for byte.", ""]
        for c, (label, *_) in K.CATEGORIES.items():
            for k, h in (("bank", "from the grid"), ("six", "in use today")):
                L += [f"## {label[0].upper() + label[1:]}, {h}", ""] + [f"{i + 1}. {x['prompt']}" for i, x in enumerate(y for y in q if y["substrate"] == c and y["frame_id"] == k)] + [""]
        (K.PREREG / "questions_v0_75.md").write_text("\n".join(L), encoding="utf-8")
        print(len(q), "questions,", len(q) * K.RUNS * len(K.MODELS), "calls;", len({x["prompt"] for x in q}), "different texts")
    else:
        sys.exit(__doc__)
