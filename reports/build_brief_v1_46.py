#!/usr/bin/env python3
"""The v1.46 brief (TS-BR-v1.46-r1) as PDF and as REPORT.md: a front page with one chart, a page of findings, and a page with the categories (three pages). A study without
categories gives two pages. Text from brief_v1_46_content.py, numbers from papers/v1_46/values_v1_46.py, chart from scripts/build_charts_v1_46.py, layout from ts_layout.py of
the program's report kit. Written on December 25, 2026, before the study had a result. A made-up build is watermarked, and a real one says DRAFT until --final.
Usage: build_brief_v1_46.py --layout KIT --data DIR --out DIR [--released] [--final] [--text-only]      KIT holds reports/ts_layout.py, scripts/ and brand/; OUT holds figs/"""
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
sys.path[:0] = [str(ROOT / "reports"), str(KIT / "reports"), str(KIT / "scripts"), str(ROOT / "papers/v1_46")]
import brief_v1_46_content as C  # noqa: E402
import kit_v1_46 as T  # noqa: E402
import report_code as RC  # noqa: E402
import small_print as SP  # noqa: E402
import ts_layout as L  # noqa: E402
import values_v1_46 as V  # noqa: E402

res = V.Result(a.data, a.released)
X = C.text(res)
ROWS = C.table(res)
F = lambda s: T.fill(s, res)[0]      # noqa: E731
html = lambda s: T.curly(re.sub(r"`([^`]+)`", r"\1", re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", F(s).replace("&", "&amp;"))))      # noqa: E731
LABEL = f"AIAS™ {T.STUDY}"


def markdown():
    note = "> MADE-UP TEST. NOTHING HERE IS A RESULT." if res.madeup else "> DRAFT, not yet approved by the author."
    out = [*([] if a.final and not res.madeup else [note, ""]), C.KICKER, "", "# " + X["title"], "", F(X["stand"]), "", "| Number | What it is | Beside it |", "|---|---|---|", *(f"| **{(F(v) + ' ' + F(u)).strip()}** | {F(x)} | {F(s)} |" for v, u, x, s in X["numbers"])]
    for h, ps in X["sections"]:
        out += ["", "## " + h, "", ("\n" if ps[0].startswith("•") else "\n\n").join(F(p).replace("• ", "- ") for p in ps)]
    if ROWS:
        out += ["", "## The categories", "", re.sub(r"</?b>", "**", re.sub(r"</?i>", "*", F(X["lead"]))), "", "| " + " | ".join(C.TABLE_HEAD) + " |", "|---|" + "---:|" * (len(C.TABLE_HEAD) - 1), *("| " + " | ".join(r) + " |" for r in ROWS)]
    out += ["", "## Notes", "", *(f"{i}. {F(n)}" for i, n in enumerate(X["notes"], 1)), "", "## Disclosures", ""]
    out += [f"**{SP.DEFAULT_LABELS[k]}.** {F(x)}\n" for k, x in X["disc"].items()]
    return "\n".join(out + [f"{C.CODE} · {LABEL}"]) + "\n"


def table_page(c, t, label, no, disc):
    from reportlab.lib.enums import TA_RIGHT
    from reportlab.platypus import Paragraph, Table, TableStyle
    L.running_chrome(c, t, label, no, C.CODE)
    low = SP.foot_blocks(c, t, disclosures=disc)["body_bottom"]           # drawn after the paper, or the paper would cover it
    L._caps(c, t, t.margin, t.y(92), C.KICKER_3, t.style("kicker"))
    y = L._block(c, lambda: [L.paragraph(t, T.curly(F(X["lead"])), "small", space_after=5)], t.margin, t.y(106), t.content_w, low, "table lead") - 8
    ind, lav = t.colour("indigo"), t.colour("lavender_grey")
    st = {(w, r): L._pstyle(t, {"weight": w, "size_pt": 8.4, "leading_pt": 10.4, "color": k}) for w, k in (("Regular", "soft_black"), ("Bold", "indigo")) for r in (0, 1)}
    for (w, r), s in st.items():
        s.alignment = TA_RIGHT if r else s.alignment
    data = [[Paragraph(x, st["Bold", int(i > 0)]) for i, x in enumerate(C.TABLE_HEAD)]] + [[Paragraph(x, st["Regular", int(i > 0)]) for i, x in enumerate(r)] for r in ROWS]
    sty = [("VALIGN", (0, 0), (-1, -1), "BOTTOM"), ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
           ("LINEABOVE", (0, 0), (-1, 0), 1.2, ind), ("LINEBELOW", (0, 0), (-1, 0), .5, ind), *(("LINEBELOW", (0, i), (-1, i), .3, lav) for i in range(1, len(data)))]
    first = .27 if len(C.TABLE_HEAD) > 6 else .32
    tb = Table(data, colWidths=[first * t.content_w] + [(1 - first) / (len(C.TABLE_HEAD) - 1) * t.content_w] * (len(C.TABLE_HEAD) - 1), style=TableStyle(sty))
    h = tb.wrap(t.content_w, 9999)[1]
    if y - h < low:
        raise L.LayoutOverflow(f"table page: {low - y + h:.0f} pt too long")
    tb.drawOn(c, t.margin, y - h)
    return round(y - h - low)


def build():
    from pypdf import PdfReader
    from reportlab.pdfgen.canvas import Canvas
    t = L.Tokens(KIT)
    L.register_fonts(), SP.preflight_styles(t), RC.check_code(C.CODE, t.catalogue)
    for old in a.out.glob(C.CODE + "*.pdf"):
        old.unlink()
    n = 3 if ROWS else 2
    out, label = a.out / RC.file_name(C.CODE, X["title"]), LABEL + ("" if a.final or res.madeup else " · DRAFT")
    fd, base = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    c = Canvas(base, pagesize=(t.page_w, t.page_h))
    c.setTitle(f"{X['title']}: {LABEL}"), c.setAuthor("Pablo Ulpiano González Castro")
    c.setSubject(RC.pdf_subject(C.CODE, C.SUBJECT)), c.setKeywords(RC.pdf_keywords(C.CODE, "Third System", LABEL.replace("™", ""), *C.WORDS, t.website))
    ns, stand = SP.NoteSeq(t), html(X["stand"])
    for note, end in zip(X["notes"], X["marks"]):
        end = T.curly(end)
        assert stand.count(end) == 1, end
        stand = stand.replace(end, end + ns.cite(html(note)))
    chart = a.out / "figs/brief_fig_01.pdf"
    g1 = L.brief_page(c, t, kind="front", label=label, page_no=1, kicker=C.KICKER, title=html(X["title"]), standfirst=stand, numbers=[{"value": html(v), "unit": F(u), "label": html(x), "source": html(s)} for v, u, x, s in X["numbers"]],
                      chart=chart if res.h in "CFU" else None, pointer=SP.disclosure_pointer(n), foot=lambda: SP.foot_blocks(c, t, notes=ns.notes))
    c.showPage()
    disc = {k: html(x) for k, x in X["disc"].items()}
    last = {} if ROWS else {"code": C.CODE, "foot": lambda: SP.foot_blocks(c, t, disclosures=disc)}
    g2 = L.brief_page(c, t, kind="text", label=label, page_no=2, kicker=C.KICKER_2, sections=[(T.curly(h), [html(p) for p in ps]) for h, ps in X["sections"]], split=X["split"], **last)
    c.showPage()
    free = None
    if ROWS:
        free = table_page(c, t, label, 3, disc)
        c.showPage()
    c.save()
    L.overlay_charts(base, [g1["slot"]] if g1.get("slot") else [], out)
    os.unlink(base)
    txt = " ".join(p.extract_text() for p in PdfReader(str(out)).pages)
    assert not re.search(T.EMPLOYER, txt) and "{{" not in txt
    pf = RC.preflight(out, C.CODE, X["title"], t.catalogue, t.website)
    size, dc = SP.check_pdf_min_size(out), SP.check_disclosures(out, t)
    if res.madeup or not a.final:
        import watermark_v070
        watermark_v070.stamp(out, out, "MADE-UP TEST, NOT A RESULT" if res.madeup else "DRAFT, NOT YET APPROVED")
    print(res.h, n, "pages; free", [g["free_pt_above_notes"] for g in (g1, g2)], free, "smallest", size["smallest"], "pre-flight", "PASS" if pf["ok"] else pf["problems"], out.name, "" if dc.get("ok", True) else dc)


a.out.mkdir(parents=True, exist_ok=True)
md = markdown()
assert not re.search(T.EMPLOYER, md) and "{{" not in md
(a.out / "REPORT.md").write_text(md, encoding="utf-8")
if not a.text_only:
    build()
