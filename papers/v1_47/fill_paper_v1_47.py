#!/usr/bin/env python3
"""Fills the v1.47 paper from the scorer's files. No word is chosen by hand and nothing is scored again. Written on December 25, 2026, before any answer of the test existed.
  fill_paper_v1_47.py --data DATA --out DIR [--released] [--final] [--date "4 January 2027"]"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import kit_v1_47 as K  # noqa: E402
import texts_v1_47 as T  # noqa: E402
import values_v1_47 as V  # noqa: E402

HERE = Path(__file__).resolve().parent
TAG = "v1.47-prereg-r1"
TWELVE = 'This is one of fifteen studies that make no new calls. Twelve were begun together on December 25, 2026, and three joined them later that day. Five of them (v0.94, v1.04, v1.05, v1.45 and v1.47) are tested on the same answers of v0.80. They are not independent of each other: an odd week or a habit of the three models would touch them all, and two that agree are not two independent confirmations. The results are not corrected for their number. A public register lists all fifteen with their question and state: <https://osf.io/ec6wh>, folder `registers/free_studies_2026-12-25`.'
WORLDS = {"fame alone": "Knows only fame", "each writer moves the brands, price does nothing": "The writer moves the brands, price does nothing", "price counts only in our own wording": "Price counts only in our own wording",
          "price counts a third as much for other writers": "Price counts a third as much for other writers", "price counts half as much for other writers": "Price counts half as much for other writers", "like the archive": "Like the older answers",
          "price counts in every second category only": "Price counts in every second category only", "one AI of three follows the price": "One model of three follows the price", "price counts more": "Price counts more than in the older answers", "names at random": "Names at random"}


def lock_commit():
    r = subprocess.run(["git", "log", "-1", "--format=%h", TAG + "^{commit}"], cwd=K.ROOT, capture_output=True, text=True)
    return r.stdout.strip()[:8] or "[to be filled: commit]"


def worlds():
    r = json.loads((V.STUDY / "prereg/power_v1_47.json").read_text(encoding="utf-8"))["rows"]
    return "\n".join(f"| {n} | {K.safe(r[k]['miss_points']['same_kind'], 1)} | {K.safe(r[k]['miss_points']['average'], 1)} | {' | '.join(K.safe(x) for x in r[k]['H_Same_Price'])} |" for k, n in WORLDS.items())


def paper(res, final=False, day="[to be filled: date]"):
    line = lambda xs: "| " + " | ".join(map(str, xs)) + " |"      # noqa: E731
    r = res.reg
    text = {"paper_date": day, "lock_commit": lock_commit(), "lock_day": r["LOCK"], "WORLDS": worlds(), "COI": r["COI"], "INTERESTS": r["INTERESTS"], "EARLY": r["EARLY"], "AI": r["AI"],
            "status": f"Working paper, {day}" if final and not res.madeup else ("MADE-UP TEST. NOTHING HERE IS A RESULT. " if res.madeup else "") + "DRAFT."}
    if res.h not in "TN":
        text |= {"CATEGORIES": "\n".join(map(line, res.categories())), "SIDE": "\n".join(map(line, res.side))}
    for k, x in text.items():
        res.set(k, "text", x, "set at the build")
    t = (HERE / "v1_47_paper_template.md").read_text(encoding="utf-8")
    keep, drop = ("X", "R") if res.h in "TN" else ("R", "X")
    t = re.sub(r"\{\{\?%s\}\}.*?\{\{/%s\}\}" % (drop, drop), "", t, flags=re.S)
    t = t.replace("{{?%s}}" % keep, "").replace("{{/%s}}" % keep, "").replace("\\texttt{ {{lock_commit}} }", "\\texttt{{{lock_commit}}}")
    head, body = t.split("# Abstract", 1)
    t, used = K.fill(head + K.expand("# Abstract" + body, {**T.blocks(res), "twelve": TWELVE}), res)
    assert not re.search(K.EMPLOYER, t.split("# Declarations")[0] + t.split("# References")[1]), "the employer is named only in the Declarations"
    if final and re.search(r"\[(to be|made-up|date)", t, re.I):
        K.stop("an open [bracket] is left")
    return t, used


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--date", default="[to be filled: date]")
    a.add_argument("--released", action="store_true"), a.add_argument("--final", action="store_true")
    a = a.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    res = V.Result(a.data, a.released)
    t, used = paper(res, a.final, a.date)
    (a.out / "PAPER.md").write_text(t, encoding="utf-8")
    (a.out / "provenance.json").write_text(json.dumps({"made_up": res.madeup, "outcome": res.h, "counted_here": V.ADDED, "values": {k: res.prov[k] for k in sorted(used) if res.prov[k]["value"] != "text"}}, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    print("paper:", res.h, len(used), "values")


if __name__ == "__main__":
    main()
