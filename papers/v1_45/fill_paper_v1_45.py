#!/usr/bin/env python3
"""Fills the v1.45 paper from the scorer's file. No word is chosen by hand and nothing is scored again. Written on December 25, 2026, before v0.80 had an answer.
  fill_paper_v1_45.py --data DATA --out DIR [--released] [--final] [--date "4 January 2027"]"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_v1_45 as T  # noqa: E402
import texts_v1_45 as X  # noqa: E402
import values_v1_45 as V  # noqa: E402
from kit_v1_45 import pct, safe  # noqa: E402

WORLDS = {"Writers don't differ (fame and chance alone)": "They do not differ (fame and chance alone)", "Writers don't differ, questions do": "They do not differ, their questions do",
          "Writers don't differ, each model leans its own way on its maker's questions": "They do not differ, each model leans on its maker's questions", "Writers differ a little": "They differ a little",
          "Writers differ exactly at the bar": "They differ exactly at the bar", "Writers differ somewhat": "They differ somewhat", "Writers differ about as in the archive": "They differ about as in v0.75",
          "Writers differ in 8 of 16 categories": "They differ in 8 of the 16 categories"}


def lock_commit():
    r = subprocess.run(["git", "log", "-1", "--format=%h", T.TAG + "^{commit}"], cwd=T.ROOT, capture_output=True, text=True)
    return r.stdout.strip()[:8] or "[to be filled: commit]"


def worlds():
    r = json.loads((T.REG.parent / f"power_{T.S_}.json").read_text(encoding="utf-8"))
    return "\n".join(f"| {n} | {safe(r[k]['style'], 2)} | {' | '.join(map(str, r[k][V.TEST]))} |" for k, n in WORLDS.items())


def ci(x):
    return "none" if x.get("low") is None else f"{pct(x['value'], (0,))} ({pct(x['low'], (0,))} to {pct(x['high'], (0,))})"


def categories(res):
    return "\n".join(f"| {r['name']} | {r['brands']} | {' | '.join(safe(r[k], 1) for k in ('one', 'mix12', 'one24', 'mix6'))} | {pct(r['gain'], (0,))} | {pct(r['same'], (0,))} |" for r in res.rows)


def sides(res):
    rows = [("As registered", {k: res.v[k] for k in (V.TEST, V.SAME, V.HALF)}), *((T.cap(n), x) for n, x in res.sides)]
    return "\n".join(f"| {n} | {ci(x[V.TEST])} | {ci(x[V.SAME])} | {ci(x[V.HALF])} |" for n, x in rows)


def gaps(res):
    return "\n".join(f"| {n} | {' | '.join(safe(w[k]) for k in '1234')} |" for n, w in res.v["smallest gap, these answers"].items())


def paper(res, final=False, day="[to be filled: date]"):
    for k, x in (("paper_date", day), ("lock_commit", lock_commit()), ("WORLDS", worlds()),
                 ("status", f"Working paper, {day}" if final and not res.madeup else ("MADE-UP TEST. NOTHING HERE IS A RESULT. " if res.madeup else "") + "DRAFT.")):
        res.set(k, "text", x, "set at the build")
    if res.h in "CFU":
        res.set("SIDES", "text", sides(res), "beside"), res.set("GAPS", "text", gaps(res), "smallest gap, these answers")
    if res.rows:
        res.set("CATEGORIES", "text", categories(res), "by_category")
    keep = {"A": res.h != "N", "N": res.h == "N", "X": res.h == "X", "R": res.h in "CFU", "T": bool(res.rows)}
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
