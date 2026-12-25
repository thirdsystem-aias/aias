#!/usr/bin/env python3
"""Fills the v1.46 paper from the scorer's file. No word is chosen by hand and nothing is scored again. Written on December 25, 2026, before the study was scored.
  fill_paper_v1_46.py --data DATA --out DIR [--released] [--final] [--date "4 January 2027"]"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_v1_46 as T  # noqa: E402
import texts_v1_46 as X  # noqa: E402
import values_v1_46 as V  # noqa: E402
from kit_v1_46 import pct, safe  # noqa: E402

WORLDS = {"The writer changes nothing; questions favor different brands": "The sets do not differ, and questions favor different brands", "Questions differ a little in how many listed brands they bring up": "The same, and questions differ a little in how many listed brands they bring up",
          "Same, and some questions bring up more listed brands than others": "The same, and they differ much in it", "One set brings up a few more listed brands": "One set brings up a few more listed brands", "One set brings up many more listed brands": "One set brings up many more listed brands",
          "Each set favors its own brands, equally many": "Each set favors its own brands, equally many", "One set lifts famous brands and drops the others": "One set lifts famous brands and drops the others", "Many more, all of them famous": "One set brings up many more, all of them famous"}


def lock_commit():
    r = subprocess.run(["git", "log", "-1", "--format=%h", T.TAG + "^{commit}"], cwd=T.ROOT, capture_output=True, text=True)
    return r.stdout.strip()[:8] or "[to be filled: commit]"


def worlds():
    r = json.loads((T.REG.parent / f"power_{T.S_}.json").read_text(encoding="utf-8"))
    return "\n".join(f"| {n} | {safe(r[k]['ratio'], 2)} | {' | '.join(safe(r[k][w]) for w in ('CONFIRMED', 'UNDETERMINED', 'FALSIFIED'))} |" for k, n in WORLDS.items())


def categories(res):
    star = lambda r: "*" if r["apart"] else ""      # noqa: E731
    return "\n".join(f"| {r['name']} | {r['brands']} | {safe(r['share'], 2)} | {safe(r['mentions'], 2)} | {V.fig(r['ratio'])} | {safe(r['a'], 1)} | {safe(r['b'], 1)}{star(r)} |".replace("*", "\\*") for r in res.rows)


def sides(res):
    out = []
    for n, x in [("As registered", res.m), *((T.cap(n), x) for n, x in res.sides)]:
        out.append(f"| {n} | {x['categories']} | " + ("none | none | none |" if "ratio" not in x else f"{V.fig(x['ratio'])} ({V.fig(x['low'])} to {V.fig(x['high'])}) | {pct(x['separates']['share'])} | {pct(x['separates']['mentions'])} |"))
    return "\n".join(out)


def seven(res):
    return "\n".join(f"| {n} | {V.fig(res.seven[k]['move_against_plain_share'])} | {pct(res.seven[k]['separates'])} |" for k, n in V.WAYS.items() if k in res.seven)


def paper(res, final=False, day="[to be filled: date]"):
    for k, x in (("paper_date", day), ("lock_commit", lock_commit()), ("WORLDS", worlds()),
                 ("status", f"Working paper, {day}" if final and not res.madeup else ("MADE-UP TEST. NOTHING HERE IS A RESULT. " if res.madeup else "") + "DRAFT. Text not yet approved by the author.")):
        res.set(k, "text", x, "set at the build")
    if res.h in "CFU":
        res.set("SIDES", "text", sides(res), "beside"), res.set("SEVEN", "text", seven(res), "all_seven_in_the_services")
    if res.rows:
        res.set("CATEGORIES", "text", categories(res), "by_category")
    keep = {"X": res.h == "X", "R": res.h in "CFU", "T": bool(res.rows)}
    t = (T.HERE / f"{T.S_}_paper_template.md").read_text(encoding="utf-8")
    for k, yes in keep.items():
        t = t.replace("{{?%s}}" % k, "").replace("{{/%s}}" % k, "") if yes else re.sub(r"\{\{\?%s\}\}.*?\{\{/%s\}\}" % (k, k), "", t, flags=re.S)
    t = t.replace("\\texttt{ {{lock_commit}} }", "\\texttt{{{lock_commit}}}")
    t, used = T.fill(T.expand(t, X.blocks(res)), res)
    a, b = t.split("# Declarations {-}")
    if re.search(T.EMPLOYER, a + b.split("# References")[1]):
        T.stop("the employer is named only in the Declarations")
    if final and re.search(r"\[(to be|made-up|date)", t, re.I):
        T.stop("an open [bracket] is left")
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
    (a.out / "provenance.json").write_text(json.dumps({"made_up": res.madeup, "outcome": res.h, "worked_out_here": V.ADDED, "values": {k: res.prov[k] for k in sorted(used) if res.prov[k]["value"] != "text"}}, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    print("paper:", res.h, len(used), "values")


if __name__ == "__main__":
    main()
