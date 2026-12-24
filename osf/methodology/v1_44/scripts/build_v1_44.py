#!/usr/bin/env python3
"""build_v1_44.py -- writes, before any answer exists, the questions, the brands, the names and v0.68's answers on the six questions in use.

--questions  prereg/probes_v1_44.jsonl and questions_v1_44.md: 24 of v0.75's 36 grid questions a category, cut by rule, and v0.68's six in the three
             tested categories; text unchanged. Hotels and car insurance carry the phase K, so that they form a block of their own
--brands     prereg/brands_v1_44.csv, v0.75's file with two marks added (Cetaphil and L'Oréal Paris, agency tie), and names_v1_44.csv, v0.75's list with two rules changed (ANY_CASE)
--parity     prereg/reader_check_v1_44.json: that reader beside v0.68's own codes
--six        prereg/six_v1_44.csv: v0.68's archived answers in skincare, makeup and premium spirits, read with this study's reader

The cut. v0.75 has four needs a category and nine questions a need, in which every pair of levels of occasion, budget, buyer and wording comes
up once. For each need, one of those four parts is chosen (each part once a category, in random order) and one of its three levels is left out.
Three questions go, six stay, and in those six the other three parts keep all their levels, two questions each. Chance decides (seed 1440001).
"""
import csv
import json
import random
import subprocess
import sys

import config_v1_44 as K

# v0.75's list reads these two only with their registry capitals. Models also write "Nars" and "rhode" (the brand's own spelling):
# five answers of v0.68 were lost that way. "Rhode Island" still doesn't count.
ANY_CASE = {"v0.21,NARS,NARS,NARS,cs": "v0.21,NARS,NARS,NARS,ci", "v0.20,Rhode,Rhode,Rhode,cs": "v0.20,Rhode,Rhode,Rhode,ci"}
PARTS = ("occasion", "budget", "buyer", "form")


def show(ref, path):
    if "v75/data" in path or "v67" in path:
        sys.exit("REFUSED: answers that are still being collected")
    return subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, check=True).stdout


def questions():
    rng, out = random.Random(K.SEED_CUT), []
    bank = [p for p in map(json.loads, show(K.V75, K.V75_FILES["probes"]).decode("utf-8").splitlines()) if p["frame_id"] == "bank"]
    for c in K.CATEGORY:
        for need, part in enumerate(rng.sample(PARTS, 4)):
            gone = rng.randrange(3)
            out += [{**{k: v for k, v in p.items() if k != "runs"}, "phase": "K" if c in K.KEPT else "B"} for p in bank if p["substrate"] == c and p["levels"]["need"] == need and p["levels"][part] != gone]
    for x in show(*K.V68_PROBES).decode("utf-8").splitlines():
        p = json.loads(x)
        if p["substrate"] in K.V68_SUB:
            c = K.V68_SUB[p["substrate"]]
            out.append({"substrate": c, "phase": "B", "probe_id": f"{c}-six-{p['probe_id']}", "brand_id": None, "frame_id": "six", "levels": None, "system": p["system"], "prompt": p["prompt"]})
    return out


def brands():
    """v0.75's list left out an agency tie of Cetaphil and one of L'Oréal Paris. Their rows get the mark; nothing else changes."""
    out, hit = [], 0
    for x in show(K.V75, K.V75_FILES["brands"]).decode("utf-8").splitlines(keepends=True):
        end = x[len(x.rstrip("\r\n")):]
        f = x.rstrip("\r\n").split(",")
        if (f[0], f[2]) in (("v0.20", "Cetaphil"), ("v0.21", "L'Oréal Paris")):
            f[5], hit = "1", hit + 1
            x = ",".join(f) + end
        out.append(x)
    if hit != 2:
        sys.exit("the two rows weren't found once each")
    return "".join(out).encode("utf-8")


def names():
    t = show(K.V75, K.V75_FILES["names"]).decode("utf-8")
    for a, b in ANY_CASE.items():
        if t.count(a) != 1:
            sys.exit(f"name rule not found once: {a}")
        t = t.replace(a, b)
    return t.encode("utf-8")


def parity():
    """v0.68's own codes beside this study's reader, answer by answer."""
    import io

    import reader_v1_44 as RD
    import score_v1_44 as S
    pats, name, theirs, out = RD.patterns(), S.brand_names(), {}, {"cells": 0, "only this reader": {}, "only v0.68's coder": {}}
    for r in csv.DictReader(io.StringIO(show(*K.V68_CODED).decode("utf-8"))):
        if r["substrate"] in K.V68_SUB:
            theirs.setdefault(r["call_id"], {})[r["brand"]] = r["mentioned"] == "1"
    for x in show(*K.V68_RAW).decode("utf-8").splitlines():
        r = json.loads(x)
        if r["call_id"] in theirs and r["status"] == "ok":
            c = K.V68_SUB[r["substrate"]]
            mine = set(RD.named(r["text"], c, pats))
            for u, hit in theirs[r["call_id"]].items():
                out["cells"] += 1
                if hit != (u in mine):
                    d = out["only v0.68's coder" if hit else "only this reader"]
                    d[name[(c, u)]] = d.get(name[(c, u)], 0) + 1
    return out


def six():
    """One row an answer of v0.68, with the registry brands it names."""
    import reader_v1_44 as RD
    pats, best = RD.patterns(), {}
    for x in show(*K.V68_RAW).decode("utf-8").splitlines():
        r = json.loads(x) if x.strip() else {}
        if r.get("substrate") in K.V68_SUB and r.get("status") == "ok" and (r.get("text") or "").strip() and not r.get("error") and RD.served_ok(r):
            best[r["call_id"]] = r
    rows = [{"category": K.V68_SUB[r["substrate"]], "question": f"{K.V68_SUB[r['substrate']]}-six-{r['probe_id']}", "model": r["model_requested"], "run": r["run"],
             "named": "|".join(RD.named(r["text"], K.V68_SUB[r["substrate"]], pats))} for r in best.values()]
    return sorted(rows, key=lambda r: (r["category"], r["question"], r["model"], r["run"]))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--questions"]:
        q = questions()
        (K.PREREG / "probes_v1_44.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in q), encoding="utf-8")
        L = ["# Every question of the study", "", "24 a category, cut by rule from the 36 of v0.75, and in the three tested categories the six in use, as v0.68 asked them. The text isn't changed. Hotels and car insurance are asked of the older models only.", ""]
        for c, label in K.CATEGORY.items():
            for kind, head in (("bank", "24 from the grid"), ("six", "the six in use")):
                mine = [x["prompt"] for x in q if x["substrate"] == c and x["frame_id"] == kind]
                L += [f"## {label[0].upper() + label[1:]}, {head}", ""] + [f"{i + 1}. {x}" for i, x in enumerate(mine)] + [""] if mine else []
        (K.PREREG / "questions_v1_44.md").write_text("\n".join(L), encoding="utf-8")
        print(len(q), "questions,", len({x["prompt"] for x in q}), "different texts")
    elif a == ["--brands"]:
        (K.PREREG / "brands_v1_44.csv").write_bytes(brands())
        (K.PREREG / "names_v1_44.csv").write_bytes(names())
    elif a == ["--six"]:
        rows = six()
        with open(K.PREREG / "six_v1_44.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
        print(len(rows), "answers of v0.68 read")
    elif a == ["--parity"]:
        out = parity()
        (K.PREREG / "reader_check_v1_44.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(out)
    else:
        sys.exit(__doc__)
