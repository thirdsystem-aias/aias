"""texts_kit.py -- fills and builds the paper, the report and the site entry of the free studies v0.93, v0.95 and v0.96. The file is the same in all three folders.
Written on December 25, 2026, before any of the three had a result. It scores nothing. A study's own words, figures and conditions are in texts_v0_NN.py, which calls run(module).

  python3 texts_v0_NN.py --data DIR --out DIR [--released] [--final] [--date "4 January 2027"] [--layout KIT]

DIR holds the scorer's files. A folder with a MADE_UP file is made up: everything built from it says so, and it can't be built with --released. A real one needs --released.
KIT is a checkout with the program's report layout (reports/ts_layout.py, scripts/chart_style.py, scripts/watermark_v070.py, brand/); without it only the texts are written."""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REGISTER = "https://osf.io/ec6wh, folder registers/free_studies_2026-12-25"
AUTHOR_LINE = "The author takes responsibility for the publication."
EMPLOYER = re.compile("Samsung|Harman|Cheil")
MINUS = "\u2212"


def stop(why):
    raise SystemExit("REFUSED: " + why)


def rnd(x, n=0):
    return str(Decimal(repr(round(float(x), 9))).quantize(Decimal(1).scaleb(-n), ROUND_HALF_UP))


def safe(x, n=0, bars=()):
    """Rounded, with more decimals where rounding would hide on which side of a bar the value is."""
    x = round(float(x), 9)
    for k in range(n, n + 6):
        s = rnd(x, k)
        if all((float(s) > b) == (x > b) and (float(s) < b) == (x < b) for b in bars):
            break
    return (s.lstrip("-") if float(s) == 0 else s).replace("-", MINUS)


def words(xs, last="and"):
    xs = list(xs)
    return "" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {last} " + xs[-1]


cap = lambda s: s[:1].upper() + s[1:]      # noqa: E731
curly = lambda s: re.sub(r'"([^"]*)"', "\u201c\\1\u201d", s).replace("'", "\u2019")      # noqa: E731


class Base:
    """What every study's Result shares: the folder, the printed values and where each comes from."""

    def __init__(self, folder, released):
        self.dir = Path(folder).resolve()
        self.madeup = (self.dir / "MADE_UP").exists()
        if self.madeup == bool(released):
            stop("made-up results are read without --released, and real ones only with it, once the result may be read")
        self.val, self.prov = {}, {}

    def json(self, name, needed=True):
        p = self.dir / name
        if not p.exists():
            return stop(f"{name} is missing") if needed else None
        return json.loads(p.read_text(encoding="utf-8"))

    def set(self, key, value, printed, source):
        self.val[key], self.prov[key] = str(printed), {"value": value, "printed": str(printed), "source": source}


def fill(text, res, used=None):
    def one(m):
        if used is not None:
            used.add(m.group(1))
        return res.val[m.group(1)] if m.group(1) in res.val else stop("no figure for " + m.group(1))
    for _ in range(2):                       # a value may hold another one
        text = re.sub(r"\{\{(\w+)\}\}", one, text)
    text = re.sub(r"(?<![\d.,])1 points\b", "1 point", text)
    if "{{" in text:
        stop("a figure is open: " + text[text.index("{{"):][:60])
    return text


# ---------------------------------------------------------------- the registration, word for word
def section(reg, head):
    """The body of the section whose title starts with head."""
    m = re.search(rf"^## {re.escape(head)}[^\n]*\n(.+?)(?=^## |\Z)", reg, re.S | re.M)
    return m.group(1).strip() if m else stop("the registration has no section " + head)


def pointers(t):
    """The one change to a quoted part: a pointer to a section says that it means the registration's."""
    return re.sub(r"\((sections? \d+)\)", r"(registration, \1)", t)


def group_text(reg, head):
    return pointers(section(reg, head))


def declarations(reg, head, ai_more):
    """Conflicts, money, ethics and the use of AI as registered; the last line is the author's one line."""
    t = section(reg, head).rstrip()
    if not t.endswith(AUTHOR_LINE):
        stop("the registration's declarations don't end with the author's line")
    return pointers(t[:-len(AUTHOR_LINE)].rstrip()) + " " + ai_more + "\n\n" + AUTHOR_LINE


# ---------------------------------------------------------------- the paper
FRONT = r'''---
title: "%(title)s"
subtitle: "AIAS™ v0.%(nn)s"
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

{\large %(sub)s\\ (AIAS™ v0.%(nn)s)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.%(nn)s-prereg-r1} (commit \texttt{%(commit)s})\\[16pt]

%(status)s

\end{center}
\end{titlepage}

'''


def commit_of(tag):
    r = subprocess.run(["git", "log", "-1", "--format=%h", tag + "^{commit}"], cwd=ROOT, capture_output=True, text=True)
    return r.stdout.strip()[:8] or "[to be filled: commit]"


def paper(M, res, final=False, day="[to be filled: date]"):
    used, B = set(), M.blocks(res)
    t = (HERE / f"v0_{M.NN}_paper_template.md").read_text(encoding="utf-8")
    for _ in range(3):                       # a block may hold another block
        t = re.sub(r"\{\{>(\w+)\}\}", lambda m: B[m.group(1)], t)
    t = re.sub(r"[ \t]+\n", "\n", t)
    t = "\n".join(x if x.startswith("|") else re.sub(r"(?<=\S) {2,}(?=\S)", " ", x) for x in t.split("\n"))
    t = fill(re.sub(r"\n{3,}", "\n\n", t), res, used)
    status = f"Working paper, {day}" if final and not res.madeup else ("MADE-UP TEST. NOTHING HERE IS A RESULT. " if res.madeup else "") + "DRAFT. Text not yet approved by the author."
    t = FRONT % dict(title=M.PAPER, sub=M.PAPER_SUB, nn=M.NN, day=day, commit=commit_of(f"v0.{M.NN}-prereg-r1"), status=status) + t
    if t.count("# Declarations") != 1 or EMPLOYER.search(t.split("# Declarations")[0]):
        stop("the employer is named only in the Declarations")
    if final and re.search(r"\[(to be|made-up|date)", t, re.I):
        stop("an open [bracket] is left")
    return t, used


SUBS = [("™", r"\textsuperscript{TM}"), ("≥", r"$\geq$"), ("≤", r"$\leq$"), ("ρ", r"$\rho$"), ("·", r"$\cdot$"), (MINUS, "-"), ("²", r"$^{2}$")]


def paper_pdf(M, src, out, mark):
    raw = src.read_text(encoding="utf-8")
    m = re.match(r"\A---\n.*?\n---\n", raw, re.S)
    head, body = raw[:m.end()], raw[m.end():]
    for a, b in SUBS:
        body = body.replace(a, b)
    body = re.sub(r"(?<![\w$\-/.])-(\d+(?:\.\d+)?)(?![\d-])", r"\\mbox{-\1}", body)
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
MADE = "MADE-UP TEST. NOTHING HERE IS A RESULT."


def report(M, res):
    """The report's words with every figure in place. Notes are marked [1], [2] in the lines under the title."""
    X = M.report(res)
    f = lambda s: fill(s, res)      # noqa: E731
    X["title"], X["stand"], X["lead"] = f(X["title"]), f(X["stand"]), f(X["lead"])
    X["numbers"] = [tuple(map(f, n)) for n in X["numbers"]]
    X["sections"] = [(h, [f(p) for p in ps if p]) for h, ps in X["sections"]]
    X["notes"], X["disc"] = [f(n) for n in X["notes"]], {k: f(X["disc"][k]) for k in DISC_KEYS}
    return X


def report_md(M, X, res, final):
    labels = {"conflicts_of_interest": "Conflicts of interest", "held_out_brands": "Held-out brands", "ai_use": "Use of AI", "independence": "Independence"}
    out = [] if final and not res.madeup else ["> " + (MADE if res.madeup else "DRAFT, not yet approved by the author."), ""]
    out += [M.KICKER, "", "# " + X["title"], "", X["stand"], "", "| Number | What it is | Beside it |", "|---|---|---|", *(f"| **{v}** | {x} | {s} |" for v, x, s in X["numbers"])]
    for h, ps in X["sections"]:
        out += ["", "## " + h, "", ("\n" if ps[0].startswith("\u2022") else "\n\n").join(p.replace("\u2022 ", "- ") for p in ps)]
    out += ["", "## " + X["table_title"], "", X["lead"]]
    for head, rows, _ in X["tables"]:
        out += ["", "| " + " | ".join(h or " " for h in head) + " |", "|" + "---|" * len(head), *("| " + " | ".join(r) + " |" for r in rows)]
    out += ["", "## Notes", "", *(f"{i}. {n}" for i, n in enumerate(X["notes"], 1)), "", "## Disclosures", "", *(f"**{labels[k]}.** {x}\n" for k, x in X["disc"].items()), f"{M.CODE} · AIAS™ v0.{M.NN}"]
    return "\n".join(out) + "\n"


def report_pdf(M, X, res, out_dir, kit, final):
    import report_code as RC
    import small_print as SP
    import ts_layout as L
    from pypdf import PdfReader
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.platypus import Paragraph, Table, TableStyle

    def html(s):
        s = re.sub(r"\*\*(.+?)\*\*", r"\1", s) if s.count("**") % 2 else s.replace("&", "&amp;")
        return re.sub(r'"([^"]*)"', "\u201c\\1\u201d", s).replace("'", "’") if "**" not in s else re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", re.sub(r'"([^"]*)"', "\u201c\\1\u201d", s).replace("'", "’"))
    t = L.Tokens(kit)
    L.register_fonts(), SP.preflight_styles(t), RC.check_code(M.CODE, t.catalogue)
    for old in out_dir.glob(M.CODE + "*.pdf"):
        old.unlink()
    out, label = out_dir / RC.file_name(M.CODE, X["title"]), f"AIAS™ v0.{M.NN}" + ("" if final or res.madeup else " · DRAFT")
    fd, base = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    c = Canvas(base, pagesize=(t.page_w, t.page_h))
    c.setTitle(f"{X['title']}: AIAS™ v0.{M.NN}"), c.setAuthor("Pablo Ulpiano González Castro")
    c.setSubject(RC.pdf_subject(M.CODE, M.SUBJECT)), c.setKeywords(RC.pdf_keywords(M.CODE, "Third System", f"AIAS v0.{M.NN}", "AI answers", t.website))
    ns, stand = SP.NoteSeq(t), html(X["stand"])
    for i, note in enumerate(X["notes"], 1):
        assert stand.count(f"[{i}]") == 1, i
        stand = stand.replace(f"[{i}]", ns.cite(html(note)))
    g1 = L.brief_page(c, t, kind="front", label=label, page_no=1, kicker=M.KICKER, title=html(X["title"]), standfirst=stand, numbers=[{"value": html(v), "unit": "", "label": html(x), "source": html(s)} for v, x, s in X["numbers"]],
                      chart=out_dir / "figs/report_chart.pdf" if X["chart"] else None, pointer=SP.disclosure_pointer(3), foot=lambda: SP.foot_blocks(c, t, notes=ns.notes))
    c.showPage()
    secs, g2, why = [(html(h), [html(p) for p in ps]) for h, ps in X["sections"]], None, None
    for split in X.get("splits", (1, 2, 3)):                    # the first way that fits
        try:
            L.brief_page(Canvas(os.devnull, pagesize=(t.page_w, t.page_h)), t, kind="text", label=label, page_no=2, kicker=M.KICKER_2, sections=secs, split=split)
        except L.LayoutOverflow as e:
            why = e
            continue
        g2 = L.brief_page(c, t, kind="text", label=label, page_no=2, kicker=M.KICKER_2, sections=secs, split=split)
        break
    if g2 is None:
        raise why
    c.showPage()
    # the third page: a table in one or two columns, and the disclosures
    L.running_chrome(c, t, label, 3, M.CODE)
    low = SP.foot_blocks(c, t, disclosures={k: html(x) for k, x in X["disc"].items()})["body_bottom"]
    L._caps(c, t, t.margin, t.y(92), X["table_title"].upper(), t.style("kicker"))
    top = L._block(c, lambda: [L.paragraph(t, html(X["lead"]), "small", space_after=5)], t.margin, t.y(106), t.content_w, low, "table lead") - 6
    n, gut, free = len(X["tables"]), 20, []
    w = (t.content_w - gut * (n - 1)) / n
    st, hd = (L._pstyle(t, {"weight": a, "size_pt": 7.4, "leading_pt": 8.9, "color": b}) for a, b in (("Regular", "soft_black"), ("Bold", "indigo")))
    for i, (head, rows, widths) in enumerate(X["tables"]):
        data = [[Paragraph(html(x), hd) for x in head]] + [[Paragraph(html(x), st) for x in r] for r in rows]
        tb = Table(data, colWidths=[x * w for x in widths], style=TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 1.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                   ("LINEABOVE", (0, 0), (-1, 0), 1.2, t.colour("indigo")), ("LINEBELOW", (0, 0), (-1, 0), .5, t.colour("indigo")), ("LINEBELOW", (0, 1), (-1, -1), .3, t.colour("lavender_grey"))]))
        h = tb.wrap(w, 9999)[1]
        if top - h < low - 1:
            raise L.LayoutOverflow(f"the table is {low - top + h:.0f} pt too long")
        tb.drawOn(c, t.margin + i * (w + gut), top - h)
        free.append(round(top - h - low))
    c.showPage()
    c.save()
    L.overlay_charts(base, [g1["slot"]] if g1.get("slot") else [], out)
    os.unlink(base)
    txt = " ".join(p.extract_text() for p in PdfReader(str(out)).pages)
    assert not EMPLOYER.search(txt) and "{{" not in txt and "**" not in txt
    pf, size, _ = RC.preflight(out, M.CODE, X["title"], t.catalogue, t.website), SP.check_pdf_min_size(out), SP.check_disclosures(out, t)
    if res.madeup or not final:
        import watermark_v070
        watermark_v070.stamp(out, out, "MADE-UP TEST, NOT A RESULT" if res.madeup else "DRAFT, NOT YET APPROVED")
    return f"3 pages; free {[g['free_pt_above_notes'] for g in (g1, g2)]} {free}; smallest {size['smallest']}; pre-flight {'PASS' if pf['ok'] else pf['problems']}; {out.name}"


# ---------------------------------------------------------------- the chart: rows of dots with intervals, in the paper and in the report
def charts(M, res, out_dir):
    import chart_style as cs
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    cs.setup()
    C = M.chart(res)
    ink, grey, ind, pale = cs.BLACK, "#6E6E6E", cs.INDIGO, "#B9B2DC"

    def draw(ax, fs):
        lo, hi = C["span"]
        right = hi + (hi - lo) * .30
        for j, (x, name) in enumerate(C["lines"]):
            ax.axvline(x, color="#9A9A9A" if x == 0 else cs.PALETTE["warm_t1"], lw=.9, ls="-" if x == 0 else (0, (3, 2)), zorder=1)
            ax.text(x + (hi - lo) * (.008 if j else -.008), -.72, name, fontsize=fs - .6, color=grey if x == 0 else cs.PALETTE["warm_t1"], ha="left" if j else "right", va="center")
        for i, r in enumerate(C["rows"]):
            if r.get("interval"):
                ax.plot(r["interval"], [i, i], color=ind if r.get("bold") else "#8F86C4", lw=2 if r.get("bold") else 1.3, zorder=2, solid_capstyle="butt")
            for x in r.get("dots", []):
                ax.scatter([x], [i], s=17, color=pale, edgecolor=ind, linewidth=.4, zorder=3)
            if r.get("at") is not None:
                ax.scatter([r["at"]], [i], s=46 if r.get("bold") else 26, marker="D", color=ind, zorder=4, lw=0)
            ax.text(right, i, r["text"], fontsize=fs, ha="right", va="center", color=ink, fontweight="bold" if r.get("bold") else "normal")
        ax.set_yticks(range(len(C["rows"]))), ax.set_yticklabels([r["name"] for r in C["rows"]], fontsize=fs)
        for lab, r in zip(ax.get_yticklabels(), C["rows"]):
            lab.set_fontweight("bold" if r.get("bold") else "normal")
        ax.set_ylim(len(C["rows"]) - .4, -1.1), ax.set_xlim(lo, right)
        ax.set_xticks(C["ticks"]), ax.set_xticklabels([C["tick"](x) for x in C["ticks"]], fontsize=fs - .4)
        ax.tick_params(length=0, colors=ink), ax.grid(axis="x", color="#EAEAEA", lw=.5), ax.set_axisbelow(True)
        for s in ax.spines.values():
            s.set_visible(False)

    d = out_dir / "figs"
    d.mkdir(parents=True, exist_ok=True)
    h = 1.6 + .3 * len(C["rows"])
    fig = plt.figure(figsize=(7.5, h))
    cs.add_header(fig, C["title"], C["sub"], C["note"])
    y = 1 - .74 / h
    fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=ind, lw=.6))
    draw(fig.add_axes([.30, .5 / h, .68, 1 - 1.35 / h]), 8)
    fig.text(cs.LEFT_X, .1 / h, f"Source: AIAS™ v0.{M.NN} | pre-registration v0.{M.NN}-prereg-r1 | {C['file']} | Third System™", fontsize=7, color=grey, fontstyle="italic", ha="left", va="bottom")
    fig.savefig(d / "chart_01.pdf", **cs.SAVEFIG_PARAMS)
    plt.close(fig)
    fig = plt.figure(figsize=(7.3, C.get("report_height", 2.95)))
    fig.text(0, .995, C["question"], fontsize=9, fontweight="bold", color=ink, va="top")
    draw(fig.add_axes([.28, .13, .71, .77]), 7.6)
    fig.text(0, .005, f"Source: Third System™, AIAS™ v0.{M.NN}. " + C["note"], fontsize=6.6, color=grey)
    fig.savefig(d / "report_chart.pdf", transparent=True)
    plt.close(fig)


# ---------------------------------------------------------------- the site entry
INTERESTS = ("The author is employed by a consumer-electronics company. Other companies in the corporate group that employs the author, including its ad agencies, work with many brands, and some of those brands are in {0}. {1}"
             "The author's employer had no role in this research. {2}")


def site(M, res):
    S = M.site(res)
    f = lambda s: curly(fill(s, res).strip())      # noqa: E731
    ident = f"v0.{M.NN}"
    e = {"note": (MADE + " " if res.madeup else "") + "DRAFT, not yet approved by the author. Copy into a site branch only after his yes. Every TO_FILL is open.",
         "plain.json": {ident: {"found": f(S["found"]), "short": f(S["short"]), "ind": S["ind"]}},
         "study-results.json": {ident: {
             "tableTitle": S["table_title"], "columns": S["columns"], "tableIntro": f(S["intro"]), "rows": [{k: f(x) for k, x in r.items()} for r in S["rows"]], "tableCaption": f(S["caption"]), "gate": f(S["more"]),
             "ruleTitle": curly("The author's statement and interests"), "ruleNote": "The interests are in the words of the report.", "rule": [curly(AUTHOR_LINE), f(M.INTERESTS), "Self-funded. Third System is independent of the School of Visual Arts."],
             "records": [{"label": "Registration on GitHub", "href": f"https://github.com/thirdsystem-aias/aias/blob/{ident}-prereg-r1/osf/v{M.NN}/prereg/PRE_REGISTRATION_v0_{M.NN}.md", "note": "TO_FILL"},
                         {"label": "Paper, report and code on GitHub", "href": "TO_FILL", "note": "TO_FILL"}, {"label": "Data on OSF", "href": "https://osf.io/ec6wh/files/osfstorage", "note": f"Folder v{M.NN}"},
                         {"label": "Register of the twelve studies", "href": "https://osf.io/ec6wh/files/osfstorage", "note": "Folder registers/free_studies_2026-12-25"}],
             "source": f"Source: Third System, AIAS\u2122 {ident}, pre-registration tag {ident}-prereg-r1. Report {M.CODE}, SHA-256 TO_FILL. Paper, SHA-256 TO_FILL."}},
         "Studies list": {"id": ident, "date": "TO_FILL", "type": "Validity", "title": f(S["title"]), "paperTitle": curly(M.PAPER), "topic": f(S["topic"]), "paper": "TO_FILL", "paperPages": "TO_FILL", "report": "TO_FILL", "reportPages": 3, "found": f(S["found"])}}
    p = e["plain.json"][ident]
    s = re.split(r"(?<=[.?!])\s+(?=[A-Z])", p["short"])
    n = len(p["short"].split()), max(len(x.split()) for x in s)
    if not (60 < len(p["found"]) <= 160 and 2 <= len(s) <= 11 and n[0] <= 258 and n[1] <= 45):      # the site's own tests, tests/unit/plain.test.ts
        stop(f"the site's limits: found {len(p['found'])}, sentences {len(s)}, words {n[0]}, longest {n[1]}")
    if re.search("['\"]", p["found"] + p["short"]) or EMPLOYER.search(json.dumps(e)):
        stop("a straight quote or the employer's name")
    return e


def site_page(M, e):
    ident = f"v0.{M.NN}"
    r, l = e["study-results.json"][ident], e["Studies list"]
    return "\n".join(["> " + e["note"], "", f"# {l['title']}", "", l["found"], "", f"AIAS\u2122 {ident}. The paper: {l['paperTitle']}", "", "## In short", "", e["plain.json"][ident]["short"], "", f"## {r['tableTitle']}", "", r["tableIntro"], "",
                      "| " + " | ".join(r["columns"]) + " |", "|---|---|", *(f"| **{x['name']}** {x['bar']} | {x['value']}. **{x['verdict'].capitalize()}.** |" for x in r["rows"]), "", r["tableCaption"], "", "**More on this.** " + r["gate"], "", f"## {r['ruleTitle']}", "", "\n\n".join(r["rule"]), "", r["source"]]) + "\n"


def run(M):
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--layout", type=Path), a.add_argument("--date", default="[to be filled: date]")
    a.add_argument("--released", action="store_true"), a.add_argument("--final", action="store_true")
    a = a.parse_args()
    res = M.Result(a.data, a.released)
    a.out.mkdir(parents=True, exist_ok=True)
    t, used = paper(M, res, a.final, a.date)
    X, e = report(M, res), site(M, res)
    (a.out / "PAPER.md").write_text(t, encoding="utf-8")
    (a.out / "REPORT.md").write_text(report_md(M, X, res, a.final), encoding="utf-8")
    (a.out / "site_entries.json").write_text(json.dumps(e, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (a.out / "SITE_PAGE.md").write_text(site_page(M, e), encoding="utf-8")
    (a.out / "provenance.json").write_text(json.dumps({"made_up": res.madeup, "ending": res.ending, "values": {k: res.prov[k] for k in sorted(res.prov)}}, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    line = f"v0.{M.NN} {res.ending}: texts"
    if a.layout:
        kit = a.layout.resolve()
        sys.path[:0] = [str(kit / "scripts"), str(kit / "reports")]
        if X["chart"]:
            charts(M, res, a.out)
        mark = "MADE-UP TEST, NOT A RESULT" if res.madeup else None if a.final else "DRAFT, NOT YET APPROVED"
        line += f"; paper {paper_pdf(M, a.out / 'PAPER.md', a.out / f'v0_{M.NN}_paper.pdf', mark)} pages; report {report_pdf(M, X, res, a.out, kit, a.final)}"
    print(line)


# ---------------------------------------------------------------- what every test of the three studies looks at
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


def look(case, M, res, wanted, unwanted, own=()):
    """One result through the paper, the report and the site entry. own: patterns that no text may hold."""
    P, X = paper(M, res)[0], report(M, res)
    R, e = report_md(M, X, res, False), site(M, res)
    W = site_page(M, e)
    plain = lambda s: s.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')      # noqa: E731
    def hit(rx, t):
        m = re.search(rx, t)
        return m and t[max(0, m.start() - 60):m.end() + 60]
    for name, t in (("paper", P), ("report", R), ("site", plain(W))):
        head = (res.ending, name)
        for rx in (r"\{\{|\}\}|\bnan\b|\bNone\b(?! of)|\binf\b", r"\b(I|I'm|my|me|mine)\b", *own):
            case.assertIsNone(hit(rx, t.split("# Declarations")[0]), (*head, rx))        # the declarations hold the statement of the registration, word for word
        case.assertEqual([s for s in wanted if s not in t], [], head)
        case.assertEqual([s for s in unwanted if s in t], [], head)
        case.assertTrue(AUTHOR_LINE in t and "registers/free_studies_2026-12-25" in t and hit("[Oo]ne of (a group of )?twelve|group of twelve studies", t), head)
        if name != "paper":
            case.assertIsNone(hit(EMPLOYER.pattern + "|I work for", t), head)
        case.assertEqual(voice(t), [], head)
    return P, R, W
