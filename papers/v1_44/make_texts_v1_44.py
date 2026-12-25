#!/usr/bin/env python3
"""Builds the v1.44 note, report, site page and figures from the scored files, in one go. Written on December 24, 2026, before any answer
of the study existed. No sentence is chosen by hand and nothing is scored again.

  make_texts_v1_44.py --events DATA                          dates, hours, cost and counts (no answer is shown) -> events_v1_44.json
  make_texts_v1_44.py --data DATA --out DIR [--released] [--final] [--date "4 January 2027"] [--no-pdf]
  make_texts_v1_44.py --not-run model|window --out DIR       the page for a study that couldn't start
A made-up folder (with a MADE_UP file) gives made-up texts that say so. --final refuses open brackets and takes the word DRAFT away."""
import argparse
import csv
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "scripts"), str(ROOT / "reports")]
import texts_v1_44 as T  # noqa: E402
import values_v1_44 as V  # noqa: E402

CODE = "TS-BR-v1.44-r1"
TITLE = "When AI Models Change, Does a Brand Jump the Same Way Whatever Is Asked? A Pre-Registered Test with 24 Other Questions"
V139 = "When AI Models Are Replaced, Do the Same Brands Jump Again? An Expected Pass on Matched Settings"
SRC = V.STUDY / "prereg/PRE_REGISTRATION_v1_44.md"
MADE = "MADE-UP TEST. NOTHING HERE IS A RESULT."
HEAD = r'''---
title: "%TITLE%"
subtitle: "AIAS™ v1.44"
date: "%DATE%"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  ```{=latex}
  \usepackage{setspace}
  \usepackage{float}
  \usepackage{caption}
  \usepackage{titlesec}
  \usepackage{booktabs}
  \usepackage{array}
  \usepackage{graphicx}
  \providecommand{\xmpquote}[1]{#1}
  \emergencystretch=3em
  \setstretch{1.08}
  \setlength{\parskip}{5pt}
  \setlength{\parindent}{0pt}
  \titlespacing*{\section}{0pt}{10pt}{3pt}
  \titleformat*{\section}{\large\bfseries}
  \captionsetup{font=small,skip=4pt}
  \renewcommand{\maketitle}{}
  \widowpenalty=10000
  \clubpenalty=10000
  \makeatletter\def\fps@figure{H}\makeatother
  ```
---

\begin{center}
{\Large \textbf{When AI Models Change, Does a Brand Jump the Same Way\\ Whatever Is Asked?}\par}\vspace{3pt}
{\large A Pre-Registered Test with 24 Other Questions\par}\vspace{4pt}
{\normalsize Methodology note, AIAS™ v1.44}\\[8pt]
Pablo Ulpiano González Castro\\
{\small School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)\\
pablou@pablou.com · pablou.com · ORCID \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[4pt]
Pre-registration: \texttt{v1.44-prereg-r1}, December 24, 2026. %STATUS%\par}
\end{center}

'''
curly = lambda s: s.replace("'", "\u2019")      # noqa: E731
html = lambda s: curly(re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s))      # noqa: E731
cap = lambda s: s[0].upper() + s[1:]      # noqa: E731
n0 = lambda x: V.safe(float(x), 0)      # noqa: E731


def events(data):
    rows = [json.loads(x) for x in open(data / "v144_raw.jsonl", encoding="utf-8") if x.strip()]
    a, b = min(r["started_utc"] for r in rows if r.get("started_utc")), max(r["finished_utc"] for r in rows if r.get("finished_utc"))
    a, b = datetime.fromisoformat(a), datetime.fromisoformat(b)
    day = lambda t: f"{t:%B} {t.day}, {t.year}"      # noqa: E731
    by = {}
    for r in csv.DictReader(open(data / "v144_coded.csv", encoding="utf-8")):
        by[r["model"]] = by.get(r["model"], 0) + 1
    return {"collected_on": day(a) + " (UTC)" if a.date() == b.date() else f"{day(a)} and {day(b)} (UTC)", "hours": round((b - a).total_seconds() / 3600, 2), "cost_usd": round(sum(r.get("cost_usd") or 0 for r in rows), 4),
            "event_note": f"The first request left at {a:%H:%M} and the last answer came at {b:%H:%M} (UTC).", "answers": sum(by.values()), "answers_by_model": by, "sources": "v144_raw.jsonl: started_utc, finished_utc, cost_usd; v144_coded.csv: rows"}


# ---------------------------------------------------------------- figures
def charts(res, out):
    import chart_style as cs
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    cs.setup()
    out.mkdir(parents=True, exist_ok=True)

    def panels(fig, axs, fs):
        t = [r for r in res.table if r["in_the_tests"] == "1"]
        m = 10 * (1 + max(abs(float(r[k])) for r in t for k in ("jump_six", "jump_other_24")) // 10)
        for ax, c in zip(axs, V.CATS):
            xy = [(float(r["jump_six"]), float(r["jump_other_24"]), r["brand"]) for r in t if r["category"] == c]
            ax.axhline(0, color="#D0D0D0", lw=.7, zorder=1), ax.axvline(0, color="#D0D0D0", lw=.7, zorder=1)
            ax.plot([-m, m], [-m, m], color="#B9B2DC", lw=.9, zorder=1)
            ax.scatter([p[0] for p in xy], [p[1] for p in xy], s=20, color=cs.INDIGO, alpha=.75, lw=0, zorder=3, clip_on=False)
            boxes, size = [], max(6.6, fs - 1.2)
            unit = 2 * m / (ax.get_position().height * fig.get_figheight() * 72)            # points of jump in one point of type
            for x, y, b in sorted(xy, key=lambda p: -abs(p[0]) - abs(p[1])):               # the largest jumps are named, at most three a panel, and only where the name covers nothing
                b, tall = b.replace(" Professional Makeup", "").replace(" Cosmetics", ""), .75 * size * unit
                wide = (.56 * size * len(b) + 6) * unit
                for left in ((True, False) if x > 0 else (False, True)):
                    a, z = (x - wide, x - 3 * unit) if left else (x + 3 * unit, x + wide)
                    hit = any(a - 3 * unit < u < z + 3 * unit and abs(v - y) < tall + 2 * unit for u, v, w in xy if (u, v) != (x, y)) or any(a < q[1] and z > q[0] and abs(y - q[2]) < 2.2 * tall for q in boxes)
                    if len(boxes) < 3 and not hit and a > -m and z < m and abs(y) > tall and not a < 0 < z:
                        ax.annotate(b, (x, y), xytext=(-4 if left else 4, 0), textcoords="offset points", ha="right" if left else "left", va="center", fontsize=size, color=cs.BLACK, zorder=4)
                        boxes.append((a, z, y))
                        break
            ax.set_xlim(-m, m), ax.set_ylim(-m, m), ax.set_aspect("equal")
            tick = 20 if m <= 50 else 40
            ax.set_xticks([-tick, 0, tick]), ax.set_yticks([-tick, 0, tick])
            ax.set_xticklabels([f"\u2212{tick}", "0", f"+{tick}"], fontsize=fs), ax.set_yticklabels([f"\u2212{tick}", "0", f"+{tick}"], fontsize=fs)
            ax.tick_params(length=0, colors=cs.BLACK), ax.set_title(f"{cap(c)}, {len(xy)} brands", fontsize=fs + .6, loc="left", fontweight="bold", pad=5)
            for s in ax.spines.values():
                s.set_visible(False)

    fig, axs = plt.subplots(1, 3, figsize=(7.5, 3.8), sharey=True)
    fig.subplots_adjust(top=.75, bottom=.17, left=.1, right=.985, wspace=.08)
    panels(fig, axs, 7.6)
    cs.add_header(fig, "Each brand's jump from older to newest AI models", "Six questions in use against 24 other questions, in points", "One circle a brand. On the line, both sets of questions give the same jump.")
    y = 1 - .74 / 3.8
    fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=cs.INDIGO, lw=.6))
    fig.text(.54, .09, "jump on the six questions in use", fontsize=7.8, ha="center"), fig.text(.014, .46, "jump on the 24 other questions", fontsize=7.8, rotation=90, va="center")
    fig.text(cs.LEFT_X, .02, "Source: AIAS\u2122 v1.44 | pre-registration v1.44-prereg-r1 | jumps_v1_44.csv | Third System\u2122" + (" | MADE UP" if res.madeup else ""), fontsize=7, color="#6E6E6E", fontstyle="italic", va="bottom")
    fig.savefig(out / "chart_01_two_jumps.pdf", **cs.SAVEFIG_PARAMS), plt.close(fig)

    fig, axs = plt.subplots(1, 3, figsize=(7.3, 2.95), sharey=True)
    fig.subplots_adjust(top=.76, bottom=.15, left=.085, right=.995, wspace=.06)
    panels(fig, axs, 7.2)
    fig.text(0, .995, "When the AI models changed, how many points did each brand jump?", fontsize=9, fontweight="bold", va="top")
    fig.text(0, .915, "One circle a brand. On the line, our six questions and the 24 others give the same jump.", fontsize=7, color=cs.INDIGO, va="top")
    fig.text(.54, .055, "jump on our six questions, in points", fontsize=7.2, ha="center"), fig.text(0, .455, "jump on 24 others", fontsize=7.2, rotation=90, va="center")
    fig.text(0, .003, "Source: Third System\u2122, AIAS\u2122 v1.44. Older against newest AI models, web search off.", fontsize=6.6, color="#6E6E6E", va="bottom")
    fig.savefig(out / "brief_fig_01_two_jumps.pdf", transparent=True), plt.close(fig)


# ---------------------------------------------------------------- the note
def locked_declarations():
    """Section 8 of the locked registration, word for word, up to the paragraph on AI tools."""
    t = SRC.read_text(encoding="utf-8")
    i = t.index("## 8. Declarations") + len("## 8. Declarations")
    return t[i:t.index("**Use of AI tools.**", i)].strip()


def appendix(res):
    L = []
    for c in V.CATS:
        L += [f"| {cap(c)} | Six: older, newest | Jump | 24: older, newest | Jump |", "|:------------------------------|:-------------------|-----:|:-------------------|-----:|"]
        for r in sorted((r for r in res.table if r["category"] == c), key=lambda r: (-float(r["jump_other_24"]), r["brand"])):
            on = r["in_the_tests"] == "1"
            g = lambda k: f"{n0(r['older_' + k])}%, {n0(r['newest_' + k])}% | **{n0(r['jump_' + k])}**" if on else "none | none"      # noqa: E731,B023
            L.append(f"| {r['brand']} | {g('six')} | {g('other_24')} |")
        L.append("")
    return "\n".join(L)


def note(res, final, day):
    bl = T.blocks(res)
    bl["BIG_P"] = "Of the {{big_n}} brands with a jump of ten points or more on the six, {{big_same}} go the same way on the 24, and {{big_ten}} by ten points or more.{{B:MOVERS}}" if int(res.val["big_n"]) else "No brand jumps ten points or more on the six."
    bl["MOVERS"], bl["ORDER"] = (T.P_MOVERS, T.P_ORDER) if res.has_after else ("", "")
    c = json.loads((HERE / "text_choices_v1_44.json").read_text())
    one = json.loads((res.dir if res.madeup else V.STUDY / "sensitivity").joinpath("first_version_v1_44.json").read_text())
    moved = [n for n, t in zip(("first", "second", "third"), V.TESTS) if one[t]["verdict"] != res.h[t]]
    bl["CHOICES"] = "On the answers of this study, the first version gives the same three labels." if not moved else f"On the answers of this study, the first version gives another label on the {V.words(moved)} test: " + V.words(V.WORD[one[t]["verdict"]] for t in V.TESTS if one[t]["verdict"] != res.h[t]) + ". The registered label is the locked scorer's."
    rows = ["| Condition | Found |", "|:-----------------------------------------------------|------:|", f"| All {res.val['n']} brands | {res.val['r']} |"] + [f"| {k} | {V.safe(x, 2, (.5,))} |" for k, x in res.checks]
    for k, x in (("CHECKS", "\n".join(rows)), ("LOCKED", locked_declarations()), ("TABLE", appendix(res)), ("TITLE_V139", V139), ("CHN", c["worlds"]), ("CH1", c["primary"]), ("CH2", c["bridge"]), ("CH3", c["gain"])):
        res.set(k, "text", x, "set at the build")
    status = f"Working paper, {day}." if final else (MADE + " " if res.madeup else "") + "DRAFT, text not yet approved by the author."
    head = HEAD.replace("%TITLE%", TITLE).replace("%DATE%", day).replace("%STATUS%", status)
    t, used = V.fill((HERE / "note_template_v1_44.md").read_text(encoding="utf-8"), res, bl)
    a, z = t.split("# Declarations")[0], t.split("# References")[1]
    if re.search("Samsung|Cheil", a + z) or "{{" in t:
        raise SystemExit("REFUSED: the employer is named outside the Declarations, or a number is open")
    if final and re.search(r"\[(to be|made-up|date|author|the author)", head + t, re.I):
        raise SystemExit("REFUSED: an open [bracket] is left")
    return head + t, used


SUBS = [("\u2026", r"\ldots{}"), ("™", r"\textsuperscript{TM}"), ("\u2212", "-"), ("·", r"$\cdot$"), ("÷", r"$\div$"), ("×", r"$\times$")]


def note_pdf(md, out, stamp):
    i = md.index("---\n", 4) + 4
    head, body = md[:i], md[i:]
    for a, b in SUBS:
        body = body.replace(a, b)
    body = re.sub(r"(?<![\w$\-])-(\d)", r"\\mbox{-}\1", body)
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "note.md"
        p.write_text(head + body, encoding="utf-8")
        r = subprocess.run(["pandoc", str(p), "-o", str(out), "--pdf-engine=xelatex", f"--resource-path={out.parent}", f"--lua-filter={HERE / 'tables_as_tabular.lua'}"], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("pandoc: " + r.stderr[-1500:])
    if "Missing character" in r.stderr:
        print("WARNING, a letter is missing in the font:", sorted(set(re.findall(r"There is no (.)", r.stderr))))
    if stamp:
        import watermark_v070
        watermark_v070.stamp(out, out, stamp)
    from pypdf import PdfReader
    return len(PdfReader(str(out)).pages)


# ---------------------------------------------------------------- the report
def make_table(t, L, res, c, width):
    from reportlab.platypus import Paragraph, Table, TableStyle
    st, hd = (L._pstyle(t, {"weight": w, "size_pt": 7, "leading_pt": 8.4, "color": k}) for w, k in (("Regular", "soft_black"), ("Bold", "indigo")))
    sty = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
           ("LINEBELOW", (0, 0), (-1, 0), .5, t.colour("indigo")), ("LINEABOVE", (0, 0), (-1, 0), 1.2, t.colour("indigo"))]
    data = [[Paragraph(x, hd) for x in (cap(c), "Our six", "24 others")]]
    for r in sorted((r for r in res.table if r["category"] == c), key=lambda r: (-float(r["jump_other_24"]), r["brand"])):
        g = lambda k: f"{n0(r['older_' + k])}% to {n0(r['newest_' + k])}%" if r["in_the_tests"] == "1" else "never named"      # noqa: E731,B023
        data.append([Paragraph(x, st) for x in (curly(r["brand"]).replace("&", "&amp;"), g("six"), g("other_24"))])
        sty.append(("LINEBELOW", (0, len(data) - 1), (-1, len(data) - 1), .3, t.colour("lavender_grey")))
    return Table(data, colWidths=[w * width for w in (.44, .28, .28)], style=TableStyle(sty))


def report_pdf(res, chart, out_dir, final):
    import report_code as RC
    import small_print as SP
    import ts_layout as L
    from pypdf import PdfReader
    from reportlab.pdfgen.canvas import Canvas
    X, bl = T.report(res), T.blocks(res)
    fl = lambda s: html(V.fill(s, res, bl)[0])      # noqa: E731
    t = L.Tokens(ROOT)
    L.register_fonts(), SP.preflight_styles(t), RC.check_code(CODE, t.catalogue)
    out, label = Path(out_dir) / RC.file_name(CODE, X["title"]), "AIAS™ v1.44" + ("" if final or res.madeup else " · DRAFT")
    fd, base = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    c = Canvas(base, pagesize=(t.page_w, t.page_h))
    c.setTitle(f"{X['title']}: AIAS™ v1.44"), c.setAuthor("Pablo Ulpiano González Castro")
    c.setSubject(RC.pdf_subject(CODE, "Brief: does a brand's jump at a change of AI models repeat on other questions (AIAS v1.44).")), c.setKeywords(RC.pdf_keywords(CODE, "Third System", "AIAS v1.44", "AI answers", "change of models", "questions", t.website))
    foot_h = t.pages["footer"]["rule_from_bottom_pt"] + SP.spec(t)["layout"]["foot_gap_above_footer_pt"]
    ns = SP.NoteSeq(t)
    marks = [ns.cite(fl(x)) for x in T.NOTES]
    stand = fl(X["standfirst"])
    for m, end in zip(marks, ("on the same day.", stand[-24:])):
        i = stand.rindex(end) + len(end)
        stand = stand[:i] + m + stand[i:]
    numbers = [{"value": "{{r}}", "label": "How well a brand’s two jumps match, where 1 is perfect", "source": "Our six questions against 24 others. Our bar is 0.50"},
               {"value": "{{diff_mean}}", "label": "Points between a brand’s two jumps, on average", "source": "{{n}} brands"},
               {"value": "{{rel}}", "label": "How alike two sets of 24 questions rank the jumps", "source": "Out of 1. Our bar is 0.70"}]
    g1 = L.brief_page(c, t, kind="front", label=label, page_no=1, kicker="BRIEF · WHEN AI MODELS CHANGE", title=html(X["title"]), standfirst=stand, numbers=[{"unit": "", **{k: html(V.fill(x, res)[0]) for k, x in n.items()}} for n in numbers],
                      chart=chart, pointer=SP.disclosure_pointer(3), foot=lambda: SP.foot_blocks(c, t, notes=ns.notes))
    c.showPage()
    P = lambda xs: [fl(x) for x in xs]      # noqa: E731
    keep = [("What to keep in mind", P(X["keep"]))] if X["keep"] else []
    g2 = L.brief_page(c, t, kind="text", label=label, page_no=2, kicker="WHAT WE FOUND AND WHAT IT MEANS", split=2 if res.has_after else 3 + len(keep),
                      sections=[("The main test", P(X["main"])), ("How many questions are enough", P(X["bridge"])), ("Old scores", P(X["gain"])), *keep, ("What to do", ["• " + x for x in P(X["do"])]), ("What it can’t show", ["• " + x for x in P(X["cant"])])])
    tests = ["**Do jumps repeat on other questions?** This is the main test. {{r}} (95% interval {{r_lo}} to {{r_hi}}): **{{v1}}**. Our rule: yes from 0.50, if the lower end is above 0.30 and every check reaches 0.50. No under 0.30, if the upper end is under 0.50 and the date can be ruled out.",
             "**Are 24 questions enough to rank the jumps?** {{rel}} ({{rel_lo}} to {{rel_hi}}): **{{v2}}**. Our rule: yes from 0.70, if the lower end is above 0.50. No if the upper end is under 0.70.",
             "**Does a brand’s own jump carry an old score over?** {{B:GAIN_T}}: **{{v3}}**. Our rule: yes from 20%, if the whole interval is above 0. No under 10%, if the upper end is under 20%.",
             "Before we asked, older answers made a yes on the first two likely."]
    L._block(c, lambda: [L.paragraph(t, "The three tests", "subheading", space_after=4), *(L.paragraph(t, fl(x), "body", space_after=4) for x in tests)], t.margin, g2["bottom"] - 14, t.content_w, foot_h, "the three tests")
    c.showPage()
    gut = 14
    colw = (t.content_w - 2 * gut) / 3
    L.running_chrome(c, t, label, 3, CODE)
    L._caps(c, t, t.margin, t.y(92), "EVERY BRAND, OLDER TO NEWEST AI MODELS", t.style("kicker"))
    y = L._block(c, lambda: [L.paragraph(t, html("**A description, with no test in any row.** Each cell goes from the older models' share of answers that name the brand to the newest models' share. The table describes what AI models said on the days of the study. It's no statement about any company or its products."), "body", space_after=5)], t.margin, t.y(106), t.content_w, foot_h, "table lead") - 6
    low = SP.foot_blocks(c, t, disclosures={k: fl(x) for k, x in T.DISCLOSURE.items()})["body_bottom"]
    for k, cat in enumerate(V.CATS):
        tb = make_table(t, L, res, cat, colw)
        _, h = tb.wrap(colw, 9999)
        if y - h < low - 1:
            raise L.LayoutOverflow(f"table page: {low - y + h:.0f} pt too long")
        tb.drawOn(c, t.margin + k * (colw + gut), y - h)
    c.showPage()
    c.save()
    L.overlay_charts(base, [g1["slot"]], out)
    os.unlink(base)
    txt = " ".join(p.extract_text() for p in PdfReader(str(out)).pages)
    if re.search("Samsung|Cheil", txt) or "{{" in txt:
        out.unlink()
        raise SystemExit("REFUSED: the employer is named, or a number is open")
    pf, size = RC.preflight(out, CODE, X["title"], t.catalogue, t.website), SP.check_pdf_min_size(out)
    if res.madeup or not final:
        import watermark_v070
        watermark_v070.stamp(out, out, "MADE-UP TEST, NOT A RESULT" if res.madeup else "DRAFT, NOT YET APPROVED")
    print(f"report: 3 pages, room left {[g.get('free_pt_above_notes') for g in (g1, g2)]}, smallest type {size['smallest']}, pre-flight {'PASS' if pf['ok'] else pf['problems']}: {out.name}")


def report_md(res):
    X, bl = T.report(res), T.blocks(res)
    L = ["# " + X["title"], "", X["standfirst"], "", "## The main test", "", *(x + "\n" for x in X["main"]), "## How many questions are enough", "", *X["bridge"], "", "## Old scores", "", *X["gain"], ""]
    if X["keep"]:
        L += ["## What to keep in mind", "", *(x + "\n" for x in X["keep"])]
    L += ["## What to do", "", *("- " + x for x in X["do"]), "", "## What it can't show", "", *("- " + x for x in X["cant"]), "", *(x + "\n" for x in T.NOTES), *(x + "\n" for x in T.DISCLOSURE.values())]
    return ([MADE][:res.madeup] and f"> {MADE}\n\n" or "") + "> DRAFT, held back until the paper and the full table are public.\n\n" + V.fill("\n".join(L), res, bl)[0]


# ---------------------------------------------------------------- the site
def site(res):
    X = T.site(res)
    f = lambda s: curly(V.fill(s, res, T.blocks(res))[0]).strip()      # noqa: E731
    v = {k: w.capitalize() for k, w in ((k, res.val[k]) for k in ("v1", "v2", "v3"))}
    rows = [{"id": "1", "name": "The jumps repeat on other questions", "role": "Main test", "ask": "Do brands jump the same way between older and newest models on 24 other questions?", "bar": "Holds from 0.50, if the lower end is above 0.30 and every check reaches 0.50. Fails under 0.30, if the upper end is under 0.50 and the date can be ruled out.", "value": f("{{r}} (95% interval {{r_lo}} to {{r_hi}}). {{n}} brands."), "verdict": v["v1"]},
            {"id": "2", "name": "24 questions are enough", "role": "Second test", "ask": "Would another 24 questions of the same kind rank the jumps alike?", "bar": "Holds from 0.70, if the lower end is above 0.50. Fails if the upper end is under 0.70.", "value": f("{{rel}} (95% interval {{rel_lo}} to {{rel_hi}})."), "verdict": v["v2"]},
            {"id": "3", "name": "A brand\u2019s own jump carries an old score over", "role": "Third test", "ask": "Does it miss by less than the category\u2019s average jump?", "bar": "Holds from 20%, if the whole interval is above 0. Fails under 10%, if the upper end is under 20%.", "value": f("{{B:GAIN_T}}."), "verdict": v["v3"]}]
    two, short, found = [f(x) for x in X["two"]], f(X["short"]), f(X["two"][0])
    title = curly(X["title"])
    e = {"note": "DRAFT. Copy into a site branch only after the paper and the full table are public. Every TO_FILL is open.", "made_up": res.madeup, "outcome": res.h, "plain.json": {"v1.44": {"found": found, "short": short, "ind": ["Skincare", "Cosmetics", "Spirits"]}},
         "study-results.json": {"v1.44": {"tableTitle": "Three tests", "columns": ["Test", "Result and verdict"], "gate": f(T.SITE_GATE) if res.has_after else "", "tableCaption": T.SITE_CAPTION, "ruleTitle": "The author’s statement and interests", "ruleNote": "25 December 2026. The interests are in the words of the report.", "rule": ["The author takes responsibility for the publication.", f(T.DISCLOSURE["conflicts_of_interest"]), curly(T.DISCLOSURE["held_out_brands"]), curly(T.DISCLOSURE["independence"])], "records": [{"label": "Registration on GitHub", "href": "https://github.com/thirdsystem-aias/aias/blob/v1.44-prereg-r1/osf/methodology/v1_44/prereg/PRE_REGISTRATION_v1_44.md", "note": "24 December 2026"}, {"label": "Answers, codes and result on GitHub", "href": "https://github.com/thirdsystem-aias/aias/tree/v1.44/osf/methodology/v1_44", "note": "25 December 2026"}], "models": [V.MODELS[m] for m in ("claude-opus-4-5", "gpt-4o", "gemini-2.5-flash-lite", "claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")], "tableIntro": "The questions, the brands and the rules were public before the first question. Older answers made a yes on the first two likely.", "rows": [{**x, "verdict": x["verdict"].upper(), "note": ""} for x in rows], "source": "Source: Third System, AIAS™ v1.44, pre-registration tag v1.44-prereg-r1, scored once. Registration: osf.io/ec6wh, methodology/v1_44. Answers and result: TO_FILL."}},
         "Studies list": {"id": "v1.44", "type": "Validity", "title": title, "paperTitle": TITLE, "topic": "Whether a brand\u2019s jump at a change of AI models depends on the questions", "paper": "TO_FILL", "brief": "TO_FILL", "found": found}}
    r = e["study-results.json"]["v1.44"]
    L = [f"> {MADE}", ""] * res.madeup + ["> DRAFT, held back until the paper and the full table are public.", "", f"# {title}", "", f"AIAS™ v1.44. The paper: {TITLE}", "", "**Two-line summary for managers**", "", *(x + "  " for x in two), "", "## In short", "", short, "", "![Each brand\u2019s jump on two sets of questions](figs/chart_01_two_jumps.pdf)", "", "## Three tests", "", r["tableIntro"], "", "| Test | Result and verdict |", "|---|---|"]
    L += [f"| **{x['name']}** ({x['role'].lower()}). {x['ask']} {x['bar']} | {x['value']} **{x['verdict']}.** |" for x in rows]
    L += ["", r["source"], "", "## If your brand isn\u2019t in the study", "", "The study covers skincare, makeup and premium spirits, with brands from lists I\u2019d fixed before. For any other brand, have the older and the newest models asked the same questions on the same day, and start from the new number.", "", "The author\u2019s interests are in the paper\u2019s Declarations. Third System sells brand diagnostics and can gain from any of the possible results.", ""]
    page = "\n".join(L)
    if re.search("Samsung|Cheil|\\{\\{", page + json.dumps(e)):
        raise SystemExit("REFUSED: the employer is named, or a number is open")
    return page, e


def no_result(why, madeup, got, out, rule="all three tests are undetermined"):
    out.mkdir(parents=True, exist_ok=True)
    t = T.NO_RESULT.format(madeup=MADE if madeup else "Held back until the author has seen it.", why=why[0].upper() + why[1:], got=got, rule=rule)
    (out / "NO_RESULT.md").write_text(t, encoding="utf-8")
    print("no result by the study's own rule: NO_RESULT.md is the only text")


def main():
    a = argparse.ArgumentParser()
    for x in ("--data", "--out", "--events"):
        a.add_argument(x, type=Path)
    a.add_argument("--not-run", dest="not_run", choices=tuple(T.NOT_RUN_WHY)), a.add_argument("--date", default="December 2026")
    for x in ("--released", "--final", "--no-pdf"):
        a.add_argument(x, action="store_true")
    a = a.parse_args()
    if a.events:
        e = events(a.events)
        (HERE / "events_v1_44.json").write_text(json.dumps(e, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return print(json.dumps(e, ensure_ascii=False))
    if a.not_run:
        return no_result("The study wasn't run: " + T.NOT_RUN_WHY[a.not_run], False, "No question of the study was sent.", a.out, "the study is recorded as not run")
    res = V.Result(a.data, a.released)
    print("labels:", ", ".join(res.h.values()), "| texts:", res.short or f"{res.same}{res.bridge}{res.gain}")
    if res.short:
        return no_result(V.fill(T.SHORT_WHY[res.short], res)[0], res.madeup, f"The {res.val['n_answers']} answers that arrived are public.", a.out)
    a.out.mkdir(parents=True, exist_ok=True)
    md, used = note(res, a.final, a.date)
    page, entries = site(res)
    for f, x in (("NOTE.md", md), ("REPORT.md", report_md(res)), ("SITE_PAGE.md", page), ("site_entries.json", json.dumps(entries, indent=1, ensure_ascii=False) + "\n"),
                 ("provenance.json", json.dumps({"made_up": res.madeup, "outcome": res.h, "values": {k: x for k, x in res.prov.items() if x["value"] != "text"}}, indent=1, ensure_ascii=False, default=str) + "\n")):
        (a.out / f).write_text(x, encoding="utf-8")
    print("wrote NOTE.md, REPORT.md, SITE_PAGE.md, site_entries.json, provenance.json;", len(used), "numbers in the note")
    if a.no_pdf:
        return
    charts(res, a.out / "figs")
    report_pdf(res, a.out / "figs/brief_fig_01_two_jumps.pdf", a.out, a.final)
    n = note_pdf(md, a.out / "v1_44_note.pdf", "MADE-UP TEST, NOT A RESULT" if res.madeup else None if a.final else "DRAFT, NOT YET APPROVED")
    print("note:", n, "pages")


if __name__ == "__main__":
    main()
