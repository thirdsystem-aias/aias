#!/usr/bin/env python3
"""Fills the v0.75 paper from the scored files. No word is chosen by hand and nothing is scored again. Written on December 23, 2026,
before any answer of the study existed.
  fill_paper_v0_75.py --events DATA                  dates, hours and cost of the calls -> events_v0_75.json (no answer text is read)
  fill_paper_v0_75.py --data DATA --out DIR [--released] [--final] [--date "4 January 2027"]
  fill_paper_v0_75.py --not-run served|window --out DIR"""
import argparse
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path

import texts_v0_75 as T
import values_v0_75 as V

HERE = Path(__file__).resolve().parent
TAG = "v0.75-prereg-r1"
SRC = V.STUDY / "prereg/PRE_REGISTRATION_v0_75.md"
SHORT = {"Like the archive; the six are typical": "Nothing leans", "Like the archive; the six lean a little their own way": "The six lean a little", "Like the archive; the six lean more": "The six lean more",
         "Like the archive; the six ask for other brands": "The six ask for other brands", "Like the archive; the other author leans a little": "Other authors lean a little",
         "Like the archive; the other author leans more": "Other authors lean more", "Like the archive; the other author asks for other brands": "Other authors ask for other brands"}

COI = ("I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research.\n\n"
       "This general statement was made public before the answers were coded (`DEVIATIONS.md`, Entry 6). Section 8 of the registration lists the ties known at the lock and explains the marks in the registered table of brands. Both stay as they were locked, and they are not complete. Section 3.7 gives the results without the seven marked brands.")


def locked(start, end):
    """A stretch of section 8, word for word, without its own heading."""
    t = SRC.read_text(encoding="utf-8")
    i = t.index(start) + len(start)
    return t[i:t.index(end, i)].strip()


def lock_facts():
    g = lambda *a: subprocess.run(["git", *a], cwd=V.ROOT, capture_output=True, text=True)      # noqa: E731
    r = g("log", "-1", "--format=%h %cd", "--date=format:%d %B %Y", TAG + "^{commit}")
    return (r.stdout.strip().split(" ", 1) if r.returncode == 0 and r.stdout.strip() else ("[to be filled: not locked yet]", "[to be filled: not locked yet]"))


def main_table(res):
    v, a = res.val, res.h
    L = ["| Test | Statistic | Result |", "|:-----------------------------------|:-------------------------------------------|:-------------|"]
    L.append(f"| H1: other authors' questions | {v['inside']} of {v['n_t']} brands inside the margin ({v['held']}) | {V.WORD[a['H_Transfer']]} |")
    L.append(f"| H2: the six in use | {'loss ' + v['loss'] + ', P ' + v['p'] + ', ' + v['n_y'] + ' brands' if res.typical else 'not computed'} | {V.WORD[a['H_Typical']]} |")
    L.append(f"| H3: six questions order brands | reliability {v['rel6']} ({v['rel6_lo']} to {v['rel6_hi']}) | {V.WORD[a['H_Six']]} |")
    return "\n".join(L)


def margins(res):
    v = res.val
    if res.st == 0:
        return "\n".join(["| Questions | Margin | Smallest gap, points |", "|---:|:-------------|---:|"] + [f"| {q} | {v[f'n{q}']} | {v[f'ngap{q}']} |" for q in (6, 12, 24, 36)])
    return "\n".join(["| Questions | One author | Gap, points | Many authors | Gap, points |", "|---:|:-------------|---:|:-------------|---:|"] + [f"| {q} | {v[f'n{q}']} | {v[f'ngap{q}']} | {v[f'w{q}']} | {v[f'wgap{q}']} |" for q in (6, 12, 24, 36)])


def parts_table(res):
    d = lambda x, n=2: "n/a" if x is None or x != x else V.safe(x, n)      # noqa: E731
    L = ["| Part of the data | Inside the margin | Loss | Reliability |", "|:----------------------------------|---:|---:|---:|"]
    return "\n".join(L + [f"| {n} | {V.pct(h, (.9, .8)) if h is not None else "n/a"} | {d(o)} | {d(r)} |" for n, h, o, r in res.runs])


def power():
    p = json.loads((V.STUDY / "prereg/power_v0_75.json").read_text(encoding="utf-8"))
    f = lambda x: " / ".join(f"{100 * x[k]:.0f}%" for k in ("CONFIRMED", "MARGINAL", "FALSIFIED"))      # noqa: E731
    return "\n".join(f"| {SHORT[r['world']]} | {f(r['H_Transfer'])} | {f(r['H_Typical'])} |" for r in p["rows"] if r["world"] in SHORT)


def appendix(res):
    L = []
    for c in dict.fromkeys(r["category"] for r in res.table):
        L += [f"| {c[0].upper() + c[1:]} | Bank | In use | Differ? |", "|:------------------------------|:---------------------|:---------------------|:-------|"]
        for r in sorted((r for r in res.table if r["category"] == c), key=lambda r: (-float(r["rate_36"]), r["brand"])):
            x = lambda k: V.rnd(float(r[k]), 0)      # noqa: E731,B023
            L.append(f"| {r['brand']} | {x('rate_36')}% [{x('low_36')}, {x('high_36')}] | {x('rate_current_six')}% [{x('low_6')}, {x('high_6')}] | {'yes' if r['current_six_differs'] == '1' else 'no'} |")
        L.append("")
    return "\n".join(L)


def paper(res, final=False, day="[to be filled: date]"):
    commit, locked_on = lock_facts()
    for k, x in (("paper_date", day), ("lock_commit", commit), ("lock_date", locked_on), ("POWER", power()), ("MAIN", main_table(res)), ("MARGINS", margins(res)), ("PARTS_TABLE", parts_table(res)), ("TABLE", appendix(res)),
                 ("MARGIN_NOTE", "H1 is confirmed, so one set of margins is given." if res.st == 0 else "The columns under many authors contain the author term, and those are the margins to print."),
                 ("status", f"Working paper, {day}" if final else ("MADE-UP TEST. NOTHING HERE IS A RESULT. " if res.madeup else "") + "DRAFT. Text not yet approved by the author."),
                 ("COI", COI), ("MAKERS", locked("**Ties with the makers of the models.**", "Samsung Electronics had no role in the design")), ("NOEARLY", locked("**No early use.**", "**Financial interests.**")), ("FIN", locked("**Financial interests.**", "**Funding.**"))):
        res.set(k, "text", x, "set at the build")
    t, used = V.fill(V.expand((HERE / "v0_75_paper_template.md").read_text(encoding="utf-8"), T.blocks(res)), res)
    body, tail = t.split("# Declarations")[0], t.split("# References")[1]
    assert "Samsung" not in body + tail, "the employer is named only in the Declarations"
    assert "{{" not in t
    if final and re.search(r"\[(to be|made-up|date|author|the author)", t, re.I):
        raise SystemExit("REFUSED: an open [bracket] is left")
    return t, used


def events(data):
    rows = [json.loads(x) for x in open(data / "v75_raw.jsonl", encoding="utf-8") if x.strip()]
    a, b = (datetime.fromisoformat(f(r[k] for r in rows if r.get(k))) for f, k in ((min, "started_utc"), (max, "finished_utc")))
    day = lambda t: f"{t.day} {t:%B %Y}"      # noqa: E731
    out = {"first_day": a.date().isoformat(), "collected_on": day(a) + " (UTC)" if a.date() == b.date() else f"{day(a)} to {day(b)} (UTC)", "cost_usd": round(sum(r.get("cost_usd") or 0 for r in rows), 4),
           "hours": round((b - a).total_seconds() / 3600, 2), "event_note": f"The first request left at {a:%H:%M} and the last answer came at {b:%H:%M} (UTC).",
           "author_read": "[The author's own statement on what he read and approved goes here.]", "sources": "v75_raw.jsonl: started_utc, finished_utc, cost_usd"}
    (HERE / "events_v0_75.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(out)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path), a.add_argument("--out", type=Path), a.add_argument("--events", type=Path), a.add_argument("--date", default="[to be filled: date]")
    a.add_argument("--not-run", dest="not_run", choices=tuple(T.NOT_RUN_WHY)), a.add_argument("--released", action="store_true"), a.add_argument("--final", action="store_true")
    a = a.parse_args()
    if a.events:
        return events(a.events)
    a.out.mkdir(parents=True, exist_ok=True)
    if a.not_run:
        return (a.out / "NOT_RUN.md").write_text(T.NOT_RUN.format(why=T.NOT_RUN_WHY[a.not_run]) + "\n", encoding="utf-8")
    res = V.Result(a.data, a.released)
    if res.short:
        (a.out / "SHORT.md").write_text(T.SHORT.format(why=V.fill(T.SHORT_WHY[res.why], res)[0]) + "\n", encoding="utf-8")
        return print("no result by the study's own rule: SHORT.md")
    t, used = paper(res, a.final, a.date)
    (a.out / "PAPER.md").write_text(t, encoding="utf-8")
    (a.out / "provenance.json").write_text(json.dumps({"made_up": res.madeup, "outcome": res.h, "values": {k: res.prov[k] for k in sorted(used) if res.prov[k]["value"] != "text"}}, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    print(list(res.h.values()), len(used), "keys")


if __name__ == "__main__":
    main()
