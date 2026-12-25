#!/usr/bin/env python3
"""Fills the v0.67 report, site entry and paper from the scorer's output. The registered outcome picks the text; nobody does. Written before the scoring.

REAL, after the score and the extra reading are committed in the study's worktree (S = .../v0.67/osf/v67):
  fill_v0_67.py --released --folder S --date "December 24, 2026" --out DIR
  add --statement "his words" once the author has given them; add --final too when he has approved the report. Two pulls: --pulls two
  fill_v0_67.py check --released --folder S            reads and checks only
TEST: fill_v0_67.py --results FILE --without13 FILE --out DIR      only a file marked MADE_UP; every page is watermarked

It refuses a missing, altered or made-up value (values_v0_67.py says how) and writes nothing then."""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(ROOT / "scripts"), str(ROOT / "reports")]
import paper_texts_v0_67 as P  # noqa: E402
import texts_v0_67 as T  # noqa: E402
import values_v0_67 as V  # noqa: E402

# Entry 8: the paper says only that the author takes responsibility (first written as finish_paper_v0_67.py)
AUTHOR_OLD = ("On December 22, 2026, the author approved locking and running the study from a short description of the plan. "
              "He did not check the text of the registration, the registries or the code himself. [AUTHOR STATEMENT OPEN]")
AUTHOR = "The author takes responsibility for the publication."
AUTHOR_NEW = "No person checked the text of the registration, the registries or the code. " + AUTHOR


def lint(name, text, allow=()):
    """No half-filled text leaves this script."""
    for pat, why in ((r"\{\w+\}(?!\})|\{\{|\}\}(?=\s)", "an unfilled {key}"), (r"\bNone\b|\bnan\b|\binf\b|@@", "a missing value"), ("\ue001", "a loose note mark"), ("\u2014", "an em dash")):
        t = text if name != "paper" else text.split("\\end{titlepage}")[1].split("\\begingroup")[0]
        m = re.search(pat, t)
        if m and not (why.startswith("an unfilled") and m.group(0) in allow):
            raise V.Refused(f"the {name} holds {why}: ...{t[max(0, m.start() - 50):m.end() + 20]!r}")


def site_page(e):
    d, r = e["data"], e["result"]
    L = (["> MADE-UP TEST, NOT A RESULT.", ""] if e["made_up"] else ["> DRAFT.", ""]) + [f"# {d['title']}", "", d["topic"], "", "**On the Studies list:** " + d["found"], "", "## In short", "", d["short"], "", f"## {r['tableTitle']}", "", r["tableIntro"], ""]
    for x in r["rows"]:
        L += [f"**{x['name']}** ({x['role']}). {x['ask']}", "", f"{x['verdict']}. {x['value']}. {x['bar']} {x['note']}", ""]
    f = e["figure"]
    L += [r["tableCaption"], "", r["gate"], "", f"### {f['title']}", "", f["sub"], ""] + [f"- {x['label']}: {x['text']}" for x in f["rows"]] + ["", f["note"], ""]
    L += [f"- {a}: {b} ({c})" for a, b, c in f["table"]["rows"]] + ["", f"## {r['ruleTitle']}", ""] + [x for p in r["rule"] for x in (p, "")] + [r["source"], ""]
    return "\n".join(L)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("mode", nargs="?", choices=["fill", "check"], default="fill")
    for k in ("--results", "--without13", "--folder", "--out", "--statement"):
        a.add_argument(k)
    a.add_argument("--title", choices=["1", "2"], default="1", help="which of the two proposed titles, when the test has no figure")
    a.add_argument("--date"), a.add_argument("--pulls", choices=["three", "two", "one"], default="three")
    a.add_argument("--released", action="store_true"), a.add_argument("--final", action="store_true"), a.add_argument("--no-pdf", action="store_true"), a.add_argument("--fast", action="store_true", help="tests only: skip the repeat of the scoring")
    a = a.parse_args()
    if a.released:
        V.need(a.folder is not None, "--released needs --folder")
        a.results, a.without13 = (str(Path(a.folder).resolve() / n) for n in ("v67_results.json", "v67_reading_without_13.json"))
        V.need(a.mode == "check" or bool(re.fullmatch(r"[A-Z][a-z]+ \d{1,2}, 20\d\d", a.date or "")), 'give the day of the score, for example --date "December 24, 2026"')
    V.need(bool(a.results and a.without13), "give --results and --without13")
    x = V.Result(a.results, a.without13, a.released, a.folder, fast=a.fast)
    print(f"question 1: {x.q1} ({'exploratory' if x.exp1 else 'registered'}), share: {x.share} | question 2: {x.q2} ({'exploratory' if x.exp2 else 'registered'}), flip {x.v['flip']} | 52 weeks: {x.w52} | without 11: {x.t11} | without 13: {x.t13}")
    if a.mode == "check":
        return
    if x.nc and a.title == "2":
        T.TITLE["none"] = T.TITLE_NONE_2
    V.need(a.out is not None, "give --out")
    out = Path(a.out).resolve()
    # every text first; files only when all of them are whole
    status = "MADE-UP TEST, NOT A RESULT" if x.madeup else "DRAFT, December 2026."
    X = T.report(x)
    lint("report", json.dumps(X, ensure_ascii=False).replace("\ue001", ""))
    lint("site entry", json.dumps(T.site(x), ensure_ascii=False))
    paper = P.paper(x, a.date or "[made-up date]", status).replace("@@PULLS@@", a.pulls).replace("@@FIGURE@@", "brief_fig_01_equal_sales.pdf")
    V.need(paper.count(AUTHOR_OLD) == 1, "the place for the author's sentence is not in the paper")
    paper = paper.replace(AUTHOR_OLD, AUTHOR_NEW)
    lint("paper", paper, allow=("{-}",))
    V.need(not re.search("Samsung", paper.split("# Declarations")[0] + paper.split("# References")[1]), "the paper names the employer outside the Declarations")
    out.mkdir(parents=True, exist_ok=True)
    import build_brief_v0_67 as B
    pdf = B.build(x, out, a.statement, a.final)
    e = T.site(x, V.sha(pdf))
    if a.statement:
        e["result"]["rule"][0] = a.statement if a.statement == AUTHOR else "The author’s statement: “" + a.statement + "”"
    lint("site entry", json.dumps(e, ensure_ascii=False))
    e["report_file"] = pdf.name
    (out / "site_entry.json").write_text(json.dumps(e, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "SITE_PAGE.md").write_text(site_page(e), encoding="utf-8")
    md = out / "v0_67_paper_draft.md"
    md.write_text(paper, encoding="utf-8")
    Path(str(md).replace(".md", "_provenance.json")).write_text(json.dumps({"synthetic": x.madeup, "outcome": [x.q1, x.share, x.q2], "files": x.sha, "values": x.v, "chart": x.groups}, indent=1, ensure_ascii=False) + "\n")
    if not a.no_pdf:
        r = subprocess.run([sys.executable, "-B", str(ROOT / "scripts/build_paper_v0_67.py"), "--source", str(md), "--output", str(out / "v0_67_paper.pdf"), "--watermark", status if x.madeup else "DRAFT, NOT YET APPROVED"], capture_output=True, text=True)
        print(r.stdout.strip(), r.stderr.strip()[-600:])
        V.need(r.returncode == 0, "the paper did not build")
    shutil.copy(a.results, out / "v67_results.json")                            # the site's own tests recompute from it
    print("wrote", out)


if __name__ == "__main__":
    main()
