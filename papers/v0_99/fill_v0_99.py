#!/usr/bin/env python3
"""fill_v0_99.py -- puts the ending and the numbers of v0.99 into the paper. No word is chosen by hand, and nothing is scored again.
  fill_v0_99.py --events DATA                         dates and cost of the calls -> DATA/events_v0_99.json (no answer is read)
  fill_v0_99.py --data DATA --out DIR [--final --date "4 January 2027"] [--note FILE]     --note: one paragraph for section 2.6, from a dated log entry
  fill_v0_99.py --not-run models|window|money --day "27 December 2026" --out DIR"""
import argparse
import json
import re
import subprocess
from pathlib import Path

import texts_v0_99 as T
import values_v0_99 as V

HERE = Path(__file__).resolve().parent
SHOWN = ("answers both kinds and both writers alike", "names the same few brands whatever is asked", "a small gap (0.03), mostly by kind", "a gap of 0.05, mostly by kind", "a gap of 0.10, mostly by kind", "a gap as in v0.75 (0.15), mostly by kind",
         "a gap as in v0.75 (0.15), mostly by writer", "three famous brands always first, the rest reshuffled", "shoppers' words bring up three brands that ours don't")
KINDS = {"feature": "{} name a feature or only the product", "buyer": "{} a buyer", "occasion": "{} an occasion", "price": "{} a price", "best": "{} ask for the best", "popular": "{} ask for popular ones"}


def locked(name):
    """A paragraph of section 8 of the registration, word for word."""
    return re.search(rf"\*\*{re.escape(name)}\*\* (.+?)(?:\n\n|\Z)", V.REG, re.S)[1].strip()


def lock_facts():
    r = subprocess.run(["git", "log", "-1", "--format=%h %cd", "--date=format:%d %B %Y", V.K.PREREG_TAG + "^{commit}"], cwd=V.ROOT, capture_output=True, text=True).stdout.strip()
    return r.split(" ", 1) if r else ("[to be filled]", "[to be filled]")


def worlds(res):
    """The registration's rows for the size that was locked."""
    d = json.loads((V.STUDY / "design/made_up_ais_v0_99.json").read_text(encoding="utf-8"))
    rows = {r["made_up_ai"]: r for r in d["rows" if len(res.asked) == 8 else "rows_with_six_categories"]}
    return table(rows[n] for n in SHOWN)


def table(rows):
    said = lambda n: n.replace("ours don't", "the program's questions do not").replace("our questions", "the program's questions").replace("shoppers' words", "the Amazon searches")      # noqa: E731
    name = lambda n: said(n)[0].upper() + said(n)[1:]      # noqa: E731
    return "\n".join(f"| {name(r['made_up_ai'])} | {V.dec(r['order'], 2)} | " + " | ".join(f"{r[k]:g}" for k in ("yes", "no", "cant_tell")) + " |" for r in rows)


def who_wrote():
    """The registration's paragraph on the AI models that wrote it, word for word but for \"this text\", without its last sentence."""
    t, last = locked("Use of AI tools."), " The author takes responsibility for the publication."
    assert t.count("this text") == 1 and t.endswith(last)
    return t.replace("this text", "the registration")[:-len(last)]


def kinds(res):
    return V.words(KINDS[k].format(n) for k, n in res.kinds.items())


def paper(res, final=False, day="[to be filled: date]", note=""):
    commit, on = lock_facts()
    b = {"paper_date": day, "lock_commit": commit, "lock_date": on, "status": f"Working paper, {day}" if final else ("MADE-UP TEST. NOTHING HERE IS A RESULT. " if res.madeup else "") + "DRAFT. Text not yet approved by the author.",
         "ABSTRACT": T.p_abstract(res), "RESULTS": T.p_results(res), "DISCUSSION": T.p_discussion(res), "FUTURE": T.p_future(res), "WORLDS": worlds(res), "MIXED": table(V.mixed()), "WHO": who_wrote(), "KINDS": kinds(res), **{k: x if res.after else "" for k, x in T.AFTER_PAPER.items()}, "TEXT_NOTE": (" " + note.strip()) if note else "",
         "COI": locked("Conflict of interest."), "MAKERS": locked("The makers of the models.") + " The group has also invested in, or works with, makers of these models.", "AMAZON": locked("Amazon."), "FIN": locked("Financial interests."), "NOEARLY": locked("No early use.")}
    t = (HERE / "v0_99_paper_template.md").read_text(encoding="utf-8")
    for k, x in b.items():
        t = t.replace("{{" + k + "}}", x)
    t = res.fill(t).replace("texttt{ ", "texttt{").replace(" }), locked", "}), locked")
    body, tail = t.split("# Declarations")[0], t.split("# References")[1]
    assert "Samsung" not in body + tail, "the employer is named only in the Declarations"
    if final and re.search(r"\[(to be|made-up|date|author)", t, re.I):
        raise SystemExit("REFUSED: an open [bracket] is left")
    return t


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path), a.add_argument("--out", type=Path), a.add_argument("--events", type=Path), a.add_argument("--date", default="[to be filled: date]"), a.add_argument("--final", action="store_true")
    a.add_argument("--not-run", choices=tuple(T.NOT_RUN_WHY)), a.add_argument("--day", default="[to be filled: date]"), a.add_argument("--note", type=Path)
    a = a.parse_args()
    if a.events:
        return print(V.events(a.events))
    a.out.mkdir(parents=True, exist_ok=True)
    if a.not_run:
        return (a.out / "NOT_RUN.md").write_text(T.NOT_RUN.replace("{why}", T.NOT_RUN_WHY[a.not_run]).replace("{{day}}", a.day), encoding="utf-8")
    res = V.Result(a.data)
    assert not (res.madeup and a.final), "made-up answers are never final"
    (a.out / "PAPER.md").write_text(paper(res, a.final, a.date, a.note.read_text(encoding="utf-8") if a.note else ""), encoding="utf-8")
    (a.out / "provenance.json").write_text(json.dumps({"made_up": res.madeup, "ending": res.key, "shade": res.shade, "side": res.side, "near": res.near, "values": res.val}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("paper:", T.k_of(res))


if __name__ == "__main__":
    main()
