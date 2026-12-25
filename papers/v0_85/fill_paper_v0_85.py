#!/usr/bin/env python3
"""Fills the v0.85 paper from the scorer's files. No word is chosen by hand and nothing is scored again. Written on December 25, 2026, before any answer of the
study existed.
  fill_paper_v0_85.py --events DATA                  dates, hours and cost of the calls -> events_v0_85.json (no answer text is read)
  fill_paper_v0_85.py --data DATA --out DIR [--released] [--final] [--date "4 January 2027"]"""
import argparse
import csv
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True
import texts_v0_85 as T  # noqa: E402
import values_v0_85 as V  # noqa: E402

HERE = Path(__file__).resolve().parent
TAG = "v0.85-prereg-r1"
WORLDS = {"picks at random": "Picks at random", "guesses the leader": "Guesses the leader", "fame only": "Knows only fame", "knows the slogans by heart, not what they say": "Knows slogans word for word only",
          "each idea pulls to some brand, any brand": "Each idea leads to some brand at random", "weak link to the owner": "Weak link to the owner", "link to the owner between weak and clear": "Link between weak and clear",
          "clear link to the owner": "Clear link to the owner", "link in one brand of five only, strong": "Strong link in one brand of five only", "clear link, only in cars and fast food": "Clear link in cars and fast food only",
          "knows what companies are like: only claims that can be checked lead to them": "Knows what companies are like"}
cap = lambda s: s[0].upper() + s[1:]      # noqa: E731


def lock_commit():
    r = subprocess.run(["git", "log", "-1", "--format=%h", TAG + "^{commit}"], cwd=V.ROOT, capture_output=True, text=True)
    return r.stdout.strip()[:8] or "[to be filled: commit]"


def worlds():
    r = {x["made_up_ai"]: x for x in json.loads((V.STUDY / "design/made_up_ais_v0_85.json").read_text(encoding="utf-8"))["rows"]}
    p = lambda x: V.rnd(x, 1)      # noqa: E731
    return "\n".join(f"| {n} | {V.pts(r[k]['lift'])} | {p(r[k]['confirmed'])} | {p(r[k]['undetermined'])} | {p(r[k]['falsified'])} |" for k, n in WORLDS.items())


def kinds(res):
    out = []
    for k, x in sorted(res.v["lift_by_kind"].items(), key=lambda x: (-x[1], x[0])):
        t = [t for t in res.table if t["kind"] == k]
        m = lambda c: V.pct(sum(y[c] for y in t) / len(t))      # noqa: E731,B023
        out.append(f"| {cap(k)} | {len(t)} | {m('own_idea')} | {m('other_ideas')} | {V.pts(x)} | {V.shown(res.v['leaders'][k])} |")
    return "\n".join(out)


def table(res):
    L = []
    for k in V.KINDS:
        some = [t for t in res.table if t["kind"] == k]
        for i in range(0, len(some), 18):                          # a table can't break over a page
            L += [f"Table: {cap(k)}{', continued' if i else ''}. What three AI models answered, shares in percent, lift in points.", "", "| Brand | Line | Own | Others | Lift | Known | Named most |", "|:-----------|:-----------------------------------|---:|---:|---:|---:|:-----------------|"]
            L += [f"| {t['brand']} | {t['line']} | {V.pts(t['own_idea'])} | {V.pts(t['other_ideas'])} | {V.pts(t['lift'])} | {V.pts(t['fame'])} | {res.most(t)} |" for t in some[i:i + 18]] + [""]
    return "\n".join(L).strip()


def ideas():
    rows, L = list(csv.DictReader((V.STUDY / "prereg/lines_v0_85.csv").open(encoding="utf-8"))), []
    for k in (*V.KINDS[:5], "clothing stores", "spirits", "clothing brands"):
        some = [r for r in rows if r["kind"] == k]
        n = {"cars": 14, "fast food": 13}.get(k, 18)                  # a table can't break over a page, and these cuts fill the pages
        for i in range(0, len(some), n):
            L += [f"Table: {cap(k)}{', continued' if i else ''}. The buyer's wish made from each line.", "", "| Line of | First idea | Second idea | Can be checked |", "|:-----------|:-----------------------------|:-----------------------------|:---|"]
            L += [f"| {r['brand']} | {r['idea_a']} | {r['idea_b']} | {'yes' if r['can_be_checked'] == '1' else 'no'} |" for r in some[i:i + n]] + [""]
    return "\n".join(L).strip()


def paper(res, final=False, day="[to be filled: date]"):
    for k, x in (("paper_date", day), ("lock_commit", lock_commit()), ("WORLDS", worlds()), ("IDEAS", ideas()), ("ideas_letter", "A" if res.h == "X" else "B"),
                 ("status", f"Working paper, {day}" if final and not res.madeup else ("MADE-UP TEST. NOTHING HERE IS A RESULT. " if res.madeup else "") + "DRAFT. Text not yet approved by the author.")):
        res.set(k, "text", x, "set at the build")
    if res.h != "X":
        res.set("KINDS", "text", kinds(res), "lift_by_kind, leaders"), res.set("LINES", "text", table(res), "lines, codes")
    t = (HERE / "v0_85_paper_template.md").read_text(encoding="utf-8")
    keep, drop = ("X", "R") if res.h == "X" else ("R", "X")
    t = re.sub(r"\{\{\?%s\}\}.*?\{\{/%s\}\}" % (drop, drop), "", t, flags=re.S)
    t = t.replace("{{?%s}}" % keep, "").replace("{{/%s}}" % keep, "").replace("\\texttt{ {{lock_commit}} }", "\\texttt{{{lock_commit}}}")
    if res.h == "X":
        t = t.replace("Appendix B lists all of them", "The appendix lists all of them")
    t, used = V.fill(re.sub(r"(?<=\S) {2,}(?=\S)", " ", V.expand(t, T.blocks(res))), res)
    t = re.sub(r"[ \t]+\n", "\n", t)
    body, tail = t.split("# Declarations")[0], t.split("# References")[1]
    assert "Samsung" not in body + tail, "the employer is named only in the Declarations"
    if final and re.search(r"\[(to be|made-up|date)", t, re.I):
        V.stop("an open [bracket] is left")
    return t, used


def events(data):
    rows = [json.loads(x) for x in open(data / "v85_raw.jsonl", encoding="utf-8") if x.strip()]
    a, b = (datetime.fromisoformat(f(r[k] for r in rows if r.get(k))) for f, k in ((min, "started_utc"), (max, "finished_utc")))
    day = lambda t: f"{t.day} {t:%B %Y}"      # noqa: E731
    out = {"collected_on": day(a) + " (UTC)" if a.date() == b.date() else f"{day(a)} to {day(b)} (UTC)", "cost_usd": round(sum(r.get("cost_usd") or 0 for r in rows), 4), "hours": round((b - a).total_seconds() / 3600, 2),
           "sources": "v85_raw.jsonl: started_utc, finished_utc, cost_usd"}
    (HERE / "events_v0_85.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(out)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path), a.add_argument("--out", type=Path), a.add_argument("--events", type=Path), a.add_argument("--date", default="[to be filled: date]")
    a.add_argument("--released", action="store_true"), a.add_argument("--final", action="store_true")
    a = a.parse_args()
    if a.events:
        return events(a.events)
    a.out.mkdir(parents=True, exist_ok=True)
    res = V.Result(a.data, a.released)
    t, used = paper(res, a.final, a.date)
    (a.out / "PAPER.md").write_text(t, encoding="utf-8")
    (a.out / "provenance.json").write_text(json.dumps({"made_up": res.madeup, "outcome": res.h, "counted_here": V.ADDED, "values": {k: res.prov[k] for k in sorted(used) if res.prov[k]["value"] != "text"}}, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    print("paper:", res.h, len(used), "values")


if __name__ == "__main__":
    main()
