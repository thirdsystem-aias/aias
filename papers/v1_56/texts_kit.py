"""texts_kit.py -- fills and builds the paper, the plain report and the site entry of v1.56. It comes from the kit of v1.02, with its own copy since December 30, 2026.
It scores nothing. The study's own words, figures and conditions are in texts_v1_56.py, which calls run(module).

  python3 texts_v1_56.py --data DIR --out DIR [--layout KIT] [--final] [--date "January 4, 2027"] [--paper-date "DAY"] [--note FILE]
  python3 texts_v1_56.py --not-scored file|window|money|models --date "December 30, 2026" --out DIR

DIR holds the files of the locked scorer. A folder with a file MADE_UP is made up: everything built from it says so, and it can never be final.
KIT is a checkout with the program's report layout (reports/ts_layout.py, scripts/chart_style.py, scripts/watermark_v070.py, brand/); without it only the texts are written.
--date: the day of the report and of the page. --paper-date: the day the paper goes out.
--note: one paragraph for the paper's order of events, copied from a dated entry in the log."""
import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
AUTHOR_LINE = "The author takes responsibility for the publication."
NOT_PUBLIC = re.compile("Samsung|Harman|Cheil")      # only a paper's Declarations may hold these
MINUS = "\u2212"
MADE = "MADE-UP TEST. NOTHING HERE IS A RESULT."
OPEN = "[to be filled]"


def stop(why):
    raise SystemExit("REFUSED: " + why)


def rnd(x, n=0):
    return str(Decimal(repr(round(float(x), 9))).quantize(Decimal(1).scaleb(-n), ROUND_HALF_UP))


def safe(x, n=0, bars=()):
    """Rounded, with more decimals where rounding would hide on which side of a bar the value is."""
    x = round(float(x), 9)
    for k in range(n, n + 7):
        s = rnd(x, k)
        if all((float(s) > b) == (x > b) and (float(s) < b) == (x < b) for b in bars):
            break
    return (s.lstrip("-") if float(s) == 0 else s).replace("-", MINUS)


def pct(x, *bars):
    """A share or a difference of shares, in percent or points."""
    return safe(100 * x, 0, [100 * b for b in bars])


def words(xs, last="and"):
    xs = list(xs)
    return "" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {last} " + xs[-1]


cap = lambda s: s[:1].upper() + s[1:]      # noqa: E731
curly = lambda s: re.sub(r'"([^"]*)"', "\u201c\\1\u201d", s).replace("'", "\u2019")      # noqa: E731


class Base:
    """What both studies' Result share: the folder, the printed values and where each comes from."""

    def __init__(self, folder):
        self.dir = Path(folder).resolve()
        self.madeup = (self.dir / "MADE_UP").exists()
        self.val, self.prov = {}, {}

    def json(self, name, needed=True):
        p = self.dir / name
        if not p.exists():
            return stop(f"{name} is missing") if needed else None
        return json.loads(p.read_text(encoding="utf-8"))

    def set(self, key, printed, source, value=None):
        self.val[key], self.prov[key] = str(printed), {"printed": str(printed), "source": source, **({} if value is None else {"value": value})}

    def events(self, raw, spent, made):
        """First and last call, and what they cost, from the raw lines. No answer is read. Made-up results bring their own."""
        if self.madeup and not (self.dir / raw).exists():
            e = made
        elif not (self.dir / raw).exists():
            e = {}
        else:
            r = [json.loads(x) for x in (self.dir / raw).read_text(encoding="utf-8").splitlines()]
            t = [datetime.fromisoformat(x[k]) for x in r for k in ("started_utc", "finished_utc") if x.get(k)]
            day = lambda x: f"{x:%B} {x.day}, {x.year}"      # noqa: E731
            e = {"cost": f"{spent(self.dir / raw):.2f}", "sent": f"{len({x['call_id'] for x in r}):,}"}
            if t:
                a, b = min(t), max(t)
                e["collected"] = day(a) if a.date() == b.date() else f"{day(a)} to {day(b)}"
        for k in ("cost", "sent", "collected"):
            self.set(k, e.get(k, OPEN), raw)


def fill(text, res):
    def one(m):
        return res.val[m.group(1)] if m.group(1) in res.val else stop("no figure for " + m.group(1))
    for _ in range(2):                       # a value may hold another one
        text = re.sub(r"\{\{(\w+)\}\}", one, text)
    if "{{" in text:
        stop("a figure is open: " + text[text.index("{{"):][:60])
    return re.sub(rf"(?<![\d.,])({MINUS}?1) points\b", r"\1 point", text)


# ---------------------------------------------------------------- the registration, word for word
def section(reg, head):
    """The body of the section whose title starts with head."""
    m = re.search(rf"^## {re.escape(head)}[^\n]*\n(.+?)(?=^## |\Z)", reg, re.S | re.M)
    return m.group(1).strip() if m else stop("the registration has no section " + head)


def declarations(reg, more):
    """Section 8 as registered, and one more sentence on who wrote these texts."""
    t = section(reg, "§8 Declarations")
    if t.count(AUTHOR_LINE) != 1 or "**Use of AI tools.**" not in t.split("\n\n")[-1]:
        stop("section 8 of the registration isn't as expected")
    return t + " " + more


# ---------------------------------------------------------------- the paper
FRONT = r'''---
title: "%(title)s"
subtitle: "%(sub)s"
date: "%(day)s"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{setspace}
  \usepackage{graphicx}
  \usepackage{float}
  \usepackage{caption}
  \usepackage{titlesec}
  \emergencystretch=3em
  \setstretch{1.36}
  \setlength{\parskip}{8pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \widowpenalty=10000
  \clubpenalty=10000
  \renewcommand{\topfraction}{0.9}
  \makeatletter\def\fps@figure{H}\makeatother
  \usepackage{booktabs}
  \usepackage{array}
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{%(title)s}\par}\vspace{8pt}

{\large %(sub)s\\ (AIAS™ %(id)s)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{%(id)s-prereg-r1} (commit \texttt{%(commit)s}), locked on %(locked)s\\
Questions asked: %(collected)s (UTC)\\
Answers read: %(read_on)s (UTC)\\[16pt]

%(status)s

\end{center}
\end{titlepage}

'''


def lock_facts(tag):
    r = subprocess.run(["git", "log", "-1", "--format=%h|%cd", "--date=format-local:%B %d, %Y", tag + "^{commit}"], cwd=ROOT, capture_output=True, text=True, env={**os.environ, "TZ": "UTC"}).stdout.strip()
    return (r.split("|")[0][:8], r.split("|")[1].replace(" 0", " ")) if r else (OPEN, OPEN)


def paper(M, res, final=False, day="[to be filled: date]", note=""):
    B = {**M.blocks(res), "NOTE": note.strip()}
    t = (HERE / f"{M.U}_paper_template.md").read_text(encoding="utf-8")
    for _ in range(3):                       # a block may hold another block
        t = re.sub(r"\{\{>(\w+)\}\}", lambda m: B[m.group(1)], t)
    t = fill(re.sub(r"\n{3,}", "\n\n", re.sub(r"[ \t]+\n", "\n", t)), res)
    commit, locked = lock_facts(f"{M.ID}-prereg-r1")
    status = f"Working paper, {day}" if final else (MADE + " " if res.madeup else "") + "DRAFT. Text not yet approved by the author."
    t = FRONT % dict(title=M.PAPER, sub=M.PAPER_SUB, id=M.ID, day=day, commit=commit, locked=locked, collected=res.val["collected"], read_on=res.val["read_on"], status=status) + t
    if t.count("# Declarations") != 1 or NOT_PUBLIC.search(t.split("# Declarations")[0]) or NOT_PUBLIC.search(t.split("# References")[1]):
        stop("the employers are named only in the Declarations")
    if final and re.search(r"\[(to be|made-up|date)", t, re.I):
        stop("an open [bracket] is left")
    return t


SUBS = [("™", r"\textsuperscript{TM}"), ("≥", r"$\geq$"), ("≤", r"$\leq$"), ("ρ", r"$\rho$"), ("·", r"$\cdot$"), (MINUS, "-")]


def paper_pdf(M, src, out, mark):
    raw = src.read_text(encoding="utf-8")
    m = re.match(r"\A---\n.*?\n---\n", raw, re.S)
    head, body = raw[:m.end()], raw[m.end():]
    for a, b in SUBS:
        body = body.replace(a, b)
    body = re.sub(r"(?<![\w$\-/.])-(\d+(?:\.\d+)?)(?![\d-])", r"\\mbox{-\1}", body)      # a negative number never breaks over two lines
    tmp = src.with_name("_tmp.md")
    tmp.write_text(head + body, encoding="utf-8")
    r = subprocess.run(["pandoc", str(tmp), "-o", str(out), "--pdf-engine=xelatex", f"--resource-path={src.parent}", "--standalone", f"--lua-filter={HERE / 'tables_as_tabular.lua'}"], capture_output=True, text=True, cwd=src.parent)
    tmp.unlink()
    miss = sorted(set(re.findall(r"Missing character: There is no (.) ", r.stderr)))
    if r.returncode or miss:
        stop(f"the paper's PDF: {r.stderr[-800:]} missing signs {miss}")
    if mark:
        import watermark_v070
        watermark_v070.stamp(out, out, mark)
    from pypdf import PdfReader
    return len(PdfReader(str(out)).pages)


# ---------------------------------------------------------------- the report
DISC_KEYS = ("conflicts_of_interest", "held_out_brands", "ai_use", "independence")
INDEPENDENCE = "Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third System is independent of the School of Visual Arts."


def html(s):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", curly(s.replace("&", "&amp;")))


def report(M, res):
    """The report's words with every figure in place, as plain_ending.py wants them."""
    X = M.report(res)
    f = lambda s: html(fill(s, res))      # noqa: E731
    two = lambda v: [(f(h), [f(p) for p in ps if p]) for h, ps in v]      # noqa: E731
    X["title"], X["line"] = curly(fill(X["title"], res)), f(X["line"])
    X["first"] = two([X["first"]])[0]
    X["left"], X["right"], X["limits"] = two(X["left"]), two(X["right"]), two(X["limits"])
    X["numbers"] = [(f("**" + a + "**").replace("<b>", "").replace("</b>", ""), f(b)) for a, b in X["numbers"] if b]
    X["disc"] = {k: f(X["disc"][k]) for k in DISC_KEYS}
    X["must"] = [f(x) for x in X["must"]]
    if X.get("table"):
        T = X["table"]
        T["title"], T["lead"], T["head"] = f(T["title"]), [f(x) for x in T["lead"]], [f(x) for x in T["head"]]
        if T.get("end"):
            T["end"] = f(T["end"])
        T["rows"] = [(k, f(x) if k == "cat" else [f(y) for y in x]) for k, x in T["rows"]]
    X["code"], X["kicker"] = M.CODE, M.KICKER
    if X.get("pointer"):
        X["pointer"] = f(X["pointer"])
    return X


# ---------------------------------------------------------------- charts: rows of dots, with an interval where there is one
def charts(M, res, out_dir):
    """M.charts(res): file name -> what to draw, for the paper. The report draws its own."""
    from importlib.util import module_from_spec, spec_from_file_location
    import matplotlib.pyplot as plt
    spec = spec_from_file_location("paper_chart_style", Path(os.environ["TS_KIT"]) / "scripts/chart_style.py")      # the kit has another file of that name for its reports
    cs = module_from_spec(spec)
    spec.loader.exec_module(cs)
    from matplotlib.lines import Line2D
    cs.setup()
    ink, grey, ind, pale, warm = cs.BLACK, "#6E6E6E", cs.INDIGO, "#B9B2DC", cs.PALETTE["warm_t1"]
    tag = "MADE-UP TEST. " if res.madeup else ""
    d = out_dir / "figs"
    d.mkdir(parents=True, exist_ok=True)

    def draw(ax, C, fs):
        lo, hi = C["span"]
        right = hi + (hi - lo) * C.get("room", .24)
        for x, name in C["lines"]:
            ax.axvline(x, color="#9A9A9A" if x == 0 else warm, lw=.9, ls="-" if x == 0 else (0, (3, 2)), zorder=1)
            ax.text(x, -.78, name, fontsize=fs - .5, color=grey if x == 0 else warm, ha="center", va="center")
        for i, r in enumerate(C["rows"]):
            if r.get("interval"):
                a, b = (min(max(x, lo), hi) for x in r["interval"])
                ax.plot([a, b], [i, i], color=ind if r.get("bold") else "#8F86C4", lw=2 if r.get("bold") else 1.3, zorder=2, solid_capstyle="butt")
            if r.get("two"):                                                   # two groups: a filled dot and an open one
                a, b = r["two"]
                ax.plot([a, b], [i, i], color=pale, lw=1.6, zorder=2)
                ax.scatter([b], [i], s=30, facecolor="white", edgecolor=ind, linewidth=1.1, zorder=3)
                ax.scatter([a], [i], s=22, color=ind, zorder=4, lw=0)
            if r.get("at") is not None:
                ax.scatter([r["at"]], [i], s=46 if r.get("bold") else 24, marker="D" if r.get("bold") else "o", color=ind, zorder=4, lw=0)
            ax.text(right, i, r["text"], fontsize=fs, ha="right", va="center", color=ink, fontweight="bold" if r.get("bold") else "normal")
            if r.get("rule"):
                ax.axhline(i - .5, color="#D5D5D5", lw=.6, zorder=0)
        ax.set_yticks(range(len(C["rows"]))), ax.set_yticklabels([r["name"].replace("'", "’") for r in C["rows"]], fontsize=fs)
        for lab, r in zip(ax.get_yticklabels(), C["rows"]):
            lab.set_fontweight("bold" if r.get("bold") else "normal")
        ax.set_ylim(len(C["rows"]) - .4, -1.2), ax.set_xlim(lo - (hi - lo) * .015, right)
        ax.set_xticks(C["ticks"]), ax.set_xticklabels([str(x).replace("-", MINUS) + (C.get("unit", "") if x == C["ticks"][-1] else "") for x in C["ticks"]], fontsize=fs - .4)
        ax.tick_params(length=0, colors=ink), ax.grid(axis="x", color="#EAEAEA", lw=.5), ax.set_axisbelow(True)
        for s in ax.spines.values():
            s.set_visible(False)

    for name, C in M.charts(res).items():
        h = 1.6 + .25 * len(C["rows"])
        fig = plt.figure(figsize=(7.5, h))
        cs.add_header(fig, C["title"], C["sub"], C["note"])
        y = 1 - .74 / h
        fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=ind, lw=.6))
        draw(fig.add_axes([C.get("left", .27), .5 / h, .985 - C.get("left", .27), 1 - 1.3 / h]), C, 8)
        fig.text(cs.LEFT_X, .1 / h, f"{tag}Source: AIAS™ {M.ID} | pre-registration {M.ID}-prereg-r1 | {C['file']} | Third System™", fontsize=7, color=grey, fontstyle="italic", ha="left", va="bottom")
        fig.savefig(d / f"{name}.pdf", **cs.SAVEFIG_PARAMS)
        plt.close(fig)


# ---------------------------------------------------------------- the site entry
def site(M, res):
    S = M.site(res)
    f = lambda s: curly(fill(s, res).strip())      # noqa: E731
    ident = M.ID
    e = {"note": (MADE + " " if res.madeup else "") + "DRAFT, not yet approved by the author. Copy into a site branch only after his yes. Every TO_FILL is open.",
         "plain.json": {ident: {"found": f(S["found"]), "short": f(S["short"]), "ind": S["ind"]}},
         "study-results.json": {ident: {
             "tableTitle": S["table_title"], "columns": ["Test", "Result and verdict"], "tableIntro": f(S["intro"]), "rows": [{k: f(x) for k, x in r.items()} for r in S["rows"]], "gate": f(S["more"]), "limits": f(S["limits"]),
             "tableCaption": f(S["caption"]), "ruleTitle": curly("The author's statement and interests"), "ruleNote": "The interests are in the words of the report.",
             "rule": [AUTHOR_LINE, f(M.INTERESTS), INDEPENDENCE],
             "records": [{"label": "Registration on GitHub", "href": f"https://github.com/thirdsystem-aias/aias/blob/{ident}-prereg-r1/osf/{M.FOLDER}/prereg/PRE_REGISTRATION_{M.U}.md", "note": "TO_FILL"},
                         {"label": "Paper, report and code on GitHub", "href": "TO_FILL", "note": "TO_FILL"}, {"label": "Data on OSF", "href": "https://osf.io/ec6wh/files/osfstorage", "note": f"Folder {M.FOLDER}"}],
             "models": list(M.NAMES.values()),
             "source": f"Source: Third System, AIAS\u2122 {ident}, pre-registration tag {ident}-prereg-r1, scored once. Registration, answers and results: osf.io/ec6wh, folder {M.FOLDER}. Report {M.CODE}, SHA-256 TO_FILL. Paper, SHA-256 TO_FILL."}},
         "so-what.json": {ident: f(S["so_what"])}, "titles.json": {ident: {"title": f(S["title"]), "line": f(S["line"]), "was": f(S["title"]), "paper": f"{M.PAPER} {M.PAPER_SUB}"}}, "study-figures.json": {ident: S["figure"](f)} if S["figure"] else {},
         "Studies list": {"id": ident, "date": "TO_FILL", "type": "Validity", "title": f(S["title"]), "paperTitle": f"{M.PAPER} {M.PAPER_SUB}", "topic": f(S["topic"]), "paper": "TO_FILL", "paperPages": "TO_FILL", "report": "TO_FILL", "reportPages": 3, "found": f(S["found"])}}
    p = e["plain.json"][ident]
    s = re.split(r"(?<=[.?!])\s+(?=[A-Z])", p["short"])
    n = len(p["short"].split()), max(len(x.split()) for x in s)
    if not (60 < len(p["found"]) <= 160 and 2 <= len(s) <= 11 and n[0] <= 258 and n[1] <= 45):      # the site's own tests
        stop(f"the site's limits: found {len(p['found'])}, sentences {len(s)}, words {n[0]}, longest {n[1]}: {p['found']}")
    if re.search(r"\d", e["so-what.json"][ident]):
        stop("the line for the reader's brand holds a figure")
    if re.search("['\"]", p["found"] + p["short"]) or NOT_PUBLIC.search(json.dumps(e, ensure_ascii=False)):
        stop("a straight quote or an employer's name")
    return e


def site_page(M, e):
    ident = M.ID
    r, l = e["study-results.json"][ident], e["Studies list"]
    return "\n".join(["> " + e["note"], "", f"# {l['title']}", "", "**For your brand.** " + e["so-what.json"][ident], "", l["found"], "", f"AIAS\u2122 {ident}. The paper: {l['paperTitle']}", "", "## In short", "", e["plain.json"][ident]["short"], "", f"## {r['tableTitle']}", "", r["tableIntro"], "",
                      "| " + " | ".join(r["columns"]) + " |", "|---|---|", *(f"| **{x['name']}** ({x['role'].lower()}). {x['bar']} | {x['value']} **{x['shown']}.** {x['note']} |" for x in r["rows"]), "", r["tableCaption"], "", "**More on this result.** " + r["gate"], "",
                      "**What it can’t show.** " + r["limits"], "", f"## {r['ruleTitle']}", "", "\n\n".join(r["rule"]), "", r["source"]]) + "\n"


NOT_SCORED_WHY = {"file": "The scorer refused the file of verdicts, by a rule that was set before the first answer.", "models": "One of its five AI models was no longer served, and the rules allow no swap.", "window": "Its answers had to be in by {{window}}, and too many weren't.", "money": "It couldn't be finished within its limit of {{cap}}."}


def not_scored(M, why, day):
    w = NOT_SCORED_WHY[why].replace("{{window}}", M.WINDOW).replace("{{cap}}", M.CAP)
    return f"# {M.PAPER} This study has no result\n\n**For your brand.** Don't change anything because of this study. Open the brand's page before you act on a flag in any fact check made by AI.\n\nAIAS™ {M.ID} was registered on December 29, 2026, and it began to ask on that day. {w} Nothing was scored, as of {day}, and the question stays open. The answers that came in are public, and the log says what happened.\n\n{AUTHOR_LINE}\n"


def run(M):
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path), a.add_argument("--out", type=Path, required=True), a.add_argument("--layout", type=Path), a.add_argument("--date", default="[to be filled: date]")
    a.add_argument("--final", action="store_true"), a.add_argument("--note", type=Path), a.add_argument("--paper-date"), a.add_argument("--not-scored", choices=tuple(NOT_SCORED_WHY)), a.add_argument("--no-paper-pdf", action="store_true")
    a = a.parse_args()
    a.out = a.out.resolve()
    a.out.mkdir(parents=True, exist_ok=True)
    if a.not_scored:
        return (a.out / "NOT_SCORED.md").write_text(not_scored(M, a.not_scored, a.date), encoding="utf-8")
    res = M.Result(a.data)
    if res.madeup and a.final:
        stop("made-up answers are never final")
    t = paper(M, res, a.final, a.paper_date or a.date, a.note.read_text(encoding="utf-8") if a.note else "")
    e = site(M, res)
    (a.out / "PAPER.md").write_text(t, encoding="utf-8")
    (a.out / "site_entries.json").write_text(json.dumps(e, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (a.out / "SITE_PAGE.md").write_text(site_page(M, e), encoding="utf-8")
    (a.out / "provenance.json").write_text(json.dumps({"made_up": res.madeup, "ending": res.ending, "values": {k: res.prov[k] for k in sorted(res.prov)}}, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    line = f"{M.ID} {res.ending}: paper and site texts"
    if a.layout:
        P = layout(a.layout)
        X = report(M, res)
        X["chart"] = M.report_chart(res, P, a.out, lambda s: curly(fill(s, res)))
        md = P.markdown(X, a.final, res.madeup)
        if a.final and OPEN in md:
            stop("an open [bracket] is left in the report")
        (a.out / "REPORT.md").write_text(md, encoding="utf-8")
        line += "; " + P.build(X, a.out, P.ROOT, a.final, res.madeup, " ".join(a.date.split()[::2]).replace(",", "") if a.final else "")
        if not a.no_paper_pdf:
            charts(M, res, a.out)
            mark = "MADE-UP TEST, NOT A RESULT" if res.madeup else None if a.final else "DRAFT, NOT YET APPROVED"
            line += f"; paper {paper_pdf(M, a.out / 'PAPER.md', a.out / f'{M.U}_paper.pdf', mark)} pages"
    print(line)


def layout(kit):
    """plain_ending.py with the program's report kit."""
    os.environ["TS_KIT"] = str(Path(kit).resolve())
    sys.path[:0] = [str(ROOT / "reports/plain")]
    import plain_ending
    return plain_ending


# ---------------------------------------------------------------- what the tests of both studies look at
def voice(text):
    """Hard findings of the program's voice check, if VOICE_CHECK gives its path."""
    p = Path(os.environ.get("VOICE_CHECK", "none"))
    if not p.exists():
        return []
    if "vc" not in globals():
        import importlib.util
        s = importlib.util.spec_from_file_location("vc", p)
        globals()["vc"] = importlib.util.module_from_spec(s)
        s.loader.exec_module(globals()["vc"])
    return globals()["vc"].check("x", text)["hard"]


def look(M, res):
    """One result through the paper, the report and the site entry: the three texts, and what is wrong with any of them."""
    texts = {"paper": paper(M, res), "report": layout(os.environ["TS_KIT"]).markdown(report(M, res), False, res.madeup), "site": site_page(M, site(M, res))}
    said = {k: re.sub(r"\s+", " ", re.sub(r"(?m)^>.*$", "", t).translate({0x2019: 39, 0x201c: 34, 0x201d: 34})) for k, t in texts.items()}      # without the quoted questions, which are in the buyer's words
    bad = []
    for name, t in texts.items():
        t = texts[name] = re.sub(r"\s+", " ", t.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"'))
        body = said[name].split("# Declarations")[0]
        for pat, why in ((r"\{\{|\}\}|\bnan\b|\bNone\b|\binf\b", "something open"), ("\u2014", "an em dash"), (rf"(?<![\d.,]){MINUS}?1 points", "1 points"), (r"\b(I|I'm|my|me|mine)\b", "the first person"), (r"\bproves?\b", "a claim of proof")):
            q = re.sub(r"\"[^\"]*\"", " ", body)      # quoted questions are in the buyer's words
            m = re.search(pat, q)
            if m:
                bad.append(f"{name}: {why}: {q[max(0, m.start() - 50):m.end() + 40]}")
        if t.count(AUTHOR_LINE) != 1:
            bad.append(f"{name}: the author's line, {t.count(AUTHOR_LINE)} times")
        if name != "paper" and NOT_PUBLIC.search(t):
            bad.append(f"{name}: an employer's name")
        if name == "paper" and re.search(r"\b\w+n't\b", q):
            bad.append(f"paper: a contraction: {re.search(r'.{30}n.t.{20}', q)}")
        bad += [f"{name}: voice: {x}" for x in voice(body)]
    return texts, bad
