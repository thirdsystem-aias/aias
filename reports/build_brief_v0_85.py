#!/usr/bin/env python3
"""The v0.85 report (TS-BR-v0.85-r1) as PDF and as REPORT.md: a front page with one chart, a page of findings and advice, and every line on two pages (four pages in all).
A study with too few answers gives two pages and no table. Text from brief_v0_85_content.py, numbers from papers/v0_85/values_v0_85.py, chart from scripts/build_charts_v0_85.py,
layout from ts_layout.py of the program's report kit. Written on December 25, 2026, before any answer of the study existed. A made-up build is watermarked, and a real one says DRAFT until --final.
Usage: build_brief_v0_85.py --layout KIT --data DIR --out DIR [--released] [--final]      KIT holds reports/ts_layout.py, scripts/ and brand/; OUT holds figs/"""
import argparse
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
a = argparse.ArgumentParser()
a.add_argument("--layout", type=Path, required=True), a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True)
a.add_argument("--released", action="store_true"), a.add_argument("--final", action="store_true"), a.add_argument("--text-only", action="store_true")
a = a.parse_args()
KIT = a.layout.resolve()
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "reports"), str(KIT / "reports"), str(KIT / "scripts"), str(ROOT / "papers/v0_85")]
import brief_v0_85_content as C  # noqa: E402
import report_code as RC  # noqa: E402
import small_print as SP  # noqa: E402
import ts_layout as L  # noqa: E402
import values_v0_85 as V  # noqa: E402

res = V.Result(a.data, a.released)
X = C.text(res)
F = lambda s: V.fill(s, res)[0]      # noqa: E731
html = lambda s: re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", F(s)).replace("'", "’")      # noqa: E731
cap = lambda s: s[0].upper() + s[1:]      # noqa: E731
HEAD = ("", "Own", "Others", "Known", "Named most")


def markdown():
    note = "> MADE-UP TEST. NOTHING HERE IS A RESULT." if res.madeup else "> DRAFT, not yet approved by the author."
    out = [*([] if a.final and not res.madeup else [note, ""]), C.KICKER, "", "# " + X["title"], "", F(X["stand"]), "", "| Number | What it is | Beside it |", "|---|---|---|", *(f"| **{(F(v) + ' ' + u).strip()}** | {F(x)} | {F(s)} |" for v, u, x, s in X["numbers"])]
    for h, ps in (("What we found", X["found"]), *([("Beside the main result", X["beside"])] if X["beside"] else []), ("What to do", X["do"]), ("What it can't show", X["limits"])):
        out += ["", "## " + h, "", ("\n" if ps[0].startswith("•") else "\n\n").join(F(p).replace("• ", "- ") for p in ps)]
    if res.h != "X":
        out += ["", "## Every line", "", re.sub(r"</?b>", "**", re.sub(r"</?i>", "*", C.TABLE_LEAD))]
        for k in V.KINDS:
            out += ["", f"| {cap(k)} | Own | Others | Known | Named most |", "|---|---:|---:|---:|---|"]
            out += [f"| {t['brand']}: {t['line']} | {V.pts(t['own_idea'])} | {V.pts(t['other_ideas'])} | {V.pts(t['fame'])} | {res.most(t)} |" for t in res.table if t["kind"] == k]
    out += ["", "## Notes", "", *(f"{i}. {F(n)}" for i, n in enumerate(X["notes"], 1)), "", "## Disclosures", ""]
    out += [f"**{SP.DEFAULT_LABELS[k]}** {F(x)}\n" for k, x in X["disc"].items()]
    return "\n".join(out + [f"{C.CODE} · AIAS™ v0.85"]) + "\n"


def make_table(t, kinds, width):
    from reportlab.platypus import Paragraph, Table, TableStyle
    ind, lav = t.colour("indigo"), t.colour("lavender_grey")
    st, hd = (L._pstyle(t, {"weight": w, "size_pt": 7.4, "leading_pt": 8.9, "color": c}) for w, c in (("Regular", "soft_black"), ("Bold", "indigo")))
    data, sty = [], [("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.8), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 4)]
    p = lambda s: s.replace("&", "&amp;").replace("'", "’")      # noqa: E731
    for k in kinds:
        i = len(data)
        data.append([Paragraph(x, hd) for x in (cap(k), *HEAD[1:])])
        sty += [("LINEBELOW", (0, i), (-1, i), .5, ind), ("LINEABOVE", (0, i), (-1, i), 1.2, ind)] + ([("TOPPADDING", (0, i), (-1, i), 3)] if i else [])
        for r in (r for r in res.table if r["kind"] == k):
            data.append([Paragraph(x, st) for x in (f"<b>{p(r['brand'])}</b> {p(r['line'])}", V.pts(r["own_idea"]), V.pts(r["other_ideas"]), V.pts(r["fame"]), p(res.most(r)))])
            sty.append(("LINEBELOW", (0, len(data) - 1), (-1, len(data) - 1), .3, lav))
    return Table(data, colWidths=[w * width for w in (.47, .08, .11, .11, .23)], style=TableStyle(sty))


def table_page(c, t, label, no, left, right, low, lead=None, code=None):
    L.running_chrome(c, t, label, no, code)
    low = low() if callable(low) else low                 # the small print is drawn after the paper, or the paper would cover it
    L._caps(c, t, t.margin, t.y(92), C.KICKER_3, t.style("kicker"))
    y = t.y(106)
    if lead:
        y = L._block(c, lambda: [L.paragraph(t, lead, "small", space_after=5)], t.margin, y, t.content_w, low, "table lead") - 6
    gut = 20
    w, free = (t.content_w - gut) / 2, []
    for i, ks in enumerate((left, right)):
        tb = make_table(t, ks, w)
        h = tb.wrap(w, 9999)[1]
        if y - h < low - 1:
            raise L.LayoutOverflow(f"table page {no}, column {i + 1}: {low - y + h:.0f} pt too long")
        tb.drawOn(c, t.margin + i * (w + gut), y - h)
        free.append(round(y - h - low))
    return free


def build():
    from pypdf import PdfReader
    from reportlab.pdfgen.canvas import Canvas
    t = L.Tokens(KIT)
    L.register_fonts(), SP.preflight_styles(t), RC.check_code(C.CODE, t.catalogue)
    for old in a.out.glob(C.CODE + "*.pdf"):
        old.unlink()
    out, label, n = a.out / RC.file_name(C.CODE, X["title"]), "AIAS™ v0.85" + ("" if a.final or res.madeup else " · DRAFT"), 2 if res.h == "X" else 4
    fd, base = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    c = Canvas(base, pagesize=(t.page_w, t.page_h))
    c.setTitle(f"{X['title']}: AIAS™ v0.85"), c.setAuthor("Pablo Ulpiano González Castro")
    c.setSubject(RC.pdf_subject(C.CODE, "Brief: does the idea of an advertising line lead an AI to its brand (AIAS v0.85).")), c.setKeywords(RC.pdf_keywords(C.CODE, "Third System", "AIAS v0.85", "AI answers", "advertising lines", "slogans", t.website))
    ns, stand = SP.NoteSeq(t), html(X["stand"])
    for note, end in zip(X["notes"], X["marks"]):
        end = end.replace("'", "’")
        assert stand.count(end) == 1, end
        stand = stand.replace(end, end + ns.cite(html(note)))
    g1 = L.brief_page(c, t, kind="front", label=label, page_no=1, kicker=C.KICKER, title=html(X["title"]), standfirst=stand, numbers=[{"value": html(v), "unit": u, "label": html(x), "source": html(s)} for v, u, x, s in X["numbers"]],
                      chart=None if res.h == "X" else a.out / "figs/brief_fig_01_lift.pdf", pointer=SP.disclosure_pointer(n), foot=lambda: SP.foot_blocks(c, t, notes=ns.notes))
    c.showPage()
    found, side, do, lim = ([html(p) for p in X[k]] for k in ("found", "beside", "do", "limits"))
    disc = {k: html(x) for k, x in X["disc"].items()}
    main, todo, rest = ("What we found", found), ("What to do", do), [*([("Beside the main result", side)] if side else []), ("What it can’t show", lim)]
    last = {"code": C.CODE, "foot": lambda: SP.foot_blocks(c, t, disclosures=disc)} if res.h == "X" else {}
    page = lambda c, secs, split: L.brief_page(c, t, kind="text", label=label, page_no=2, kicker=C.KICKER_2, sections=secs, split=split, **last)      # noqa: E731
    plan = [main, todo, *rest], 2
    try:
        page(Canvas(os.devnull, pagesize=(t.page_w, t.page_h)), *plan)
    except L.LayoutOverflow:                                                          # many cautions: the advice moves to the right column
        plan = [main, *rest[:-1], todo, rest[-1]], 1
    g2 = page(c, *plan)
    c.showPage()
    free = []
    if res.h != "X":
        foot = t.pages["footer"]["rule_from_bottom_pt"] + SP.spec(t)["layout"]["foot_gap_above_footer_pt"]
        free.append(table_page(c, t, label, 3, ["fast food"], ["cars", "car insurance"], foot, C.TABLE_LEAD.replace("'", "’")))
        c.showPage()
        free.append(table_page(c, t, label, 4, ["hotels", "airlines", "clothing brands"], ["spirits", "clothing stores"], lambda: SP.foot_blocks(c, t, disclosures=disc)["body_bottom"], code=C.CODE))
        c.showPage()
    c.save()
    L.overlay_charts(base, [g1["slot"]] if g1.get("slot") else [], out)
    os.unlink(base)
    txt = " ".join(p.extract_text() for p in PdfReader(str(out)).pages)
    assert not re.search("Samsung|Cheil|Harman", txt) and "{{" not in txt
    pf = RC.preflight(out, C.CODE, X["title"], t.catalogue, t.website)
    size, dc = SP.check_pdf_min_size(out), SP.check_disclosures(out, t)
    if res.madeup or not a.final:
        import watermark_v070
        watermark_v070.stamp(out, out, "MADE-UP TEST, NOT A RESULT" if res.madeup else "DRAFT, NOT YET APPROVED")
    print(res.h, n, "pages; free", [g["free_pt_above_notes"] for g in (g1, g2)], free, "smallest", size["smallest"], "pre-flight", "PASS" if pf["ok"] else pf["problems"], out.name, "" if dc.get("ok", True) else dc)


a.out.mkdir(parents=True, exist_ok=True)
md = markdown()
assert not re.search("Samsung|Harman|Cheil", md) and "{{" not in md
(a.out / "REPORT.md").write_text(md, encoding="utf-8")
if not a.text_only:
    build()
