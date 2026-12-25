#!/usr/bin/env python3
"""The v0.75 report (TS-BR-v0.75-r1): a front page with one chart, a page of findings and advice, then every brand with its margin and the three tests.
Text from brief_v0_75_content.py, numbers from papers/v0_75/values_v0_75.py, chart from scripts/build_charts_v75.py, layout from ts_layout.py. Forked from build_brief_v0_73.py on
December 24, 2026, before any answer of the study was read. A made-up build is watermarked; a released one says DRAFT until --final.
Usage: build_brief_v0_75.py --data DIR --chart FILE --out DIR [--released] [--final]"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "reports"), str(ROOT / "scripts"), str(ROOT / "papers/v0_75")]
import brief_v0_75_content as C  # noqa: E402
import report_code as RC  # noqa: E402
import small_print as SP  # noqa: E402
import ts_layout as L  # noqa: E402
import values_v0_75 as V  # noqa: E402
from reportlab.pdfgen.canvas import Canvas  # noqa: E402
from reportlab.platypus import Paragraph, Table, TableStyle  # noqa: E402

NUMBERS = [{"value": "{{held}}", "label": "Brands inside our first margin with somebody else’s questions", "source": "{{inside}} of {{n_t}} brands. It should be 95%"},
           {"value": "{{mgap36}}", "label": "Points that must separate two brands near the middle", "source": "With 36 questions"},
           {"value": "{{mgap6}}", "label": "The same with six questions", "source": "As most of our scores have today"}]
KICKER_P2, KICKER_T = "WHAT WE FOUND AND WHAT IT MEANS", "EVERY BRAND WITH ITS MARGIN"
LEAD = "<b>A description, with no test in any row.</b> Each figure is the share of answers that name the brand. The margin beside it says how far the share could move with other questions. The table describes what the AI models said. It’s no statement about any company or its products."
HEAD = ["36 questions", "Our six"]
KEYS = ("conflicts_of_interest", "held_out_brands", "ai_use", "independence")
html = lambda s: re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s).replace("'", "’")      # noqa: E731


def make_table(t, res, cats, width):
    ind, lav = t.colour("indigo"), t.colour("lavender_grey")
    st, hd = (L._pstyle(t, {"weight": w, "size_pt": 7, "leading_pt": 8.4, "color": c}) for w, c in (("Regular", "soft_black"), ("Bold", "indigo")))
    data, sty = [], [("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 4)]
    n = lambda r, k: V.rnd(float(r[k]), 0)      # noqa: E731
    for c in cats:
        i = len(data)
        data.append([Paragraph(x, hd) for x in (c[0].upper() + c[1:], *HEAD)])
        sty += [("LINEBELOW", (0, i), (-1, i), .5, ind), ("LINEABOVE", (0, i), (-1, i), 1.2, ind)]
        for r in sorted((r for r in res.table if r["category"] == c), key=lambda r: (-float(r["rate_36"]), r["brand"])):
            data.append([Paragraph(x, st) for x in (r["brand"].replace("&", "&amp;").replace("'", "’"), f"{n(r, 'rate_36')}% ({n(r, 'low_36')} to {n(r, 'high_36')})", f"{n(r, 'rate_current_six')}% ({n(r, 'low_6')} to {n(r, 'high_6')})")])
            sty.append(("LINEBELOW", (0, len(data) - 1), (-1, len(data) - 1), .3, lav))
    return Table(data, colWidths=[w * width for w in (.44, .28, .28)], style=TableStyle(sty))


def build(res, chart, out_dir, final=False):
    X = C.text(res)
    fl = lambda s: html(V.fill(s, res)[0])      # noqa: E731
    secs = {h: [fl(p) for p in ps] for h, ps in X["sections"]}
    t = L.Tokens(ROOT)
    L.register_fonts(), SP.preflight_styles(t), RC.check_code(C.CODE, t.catalogue)
    title = html(X["title"])
    out = Path(out_dir) / RC.file_name(C.CODE, X["title"])
    label = "AIAS™ v0.75" + ("" if final or res.madeup else " · DRAFT")
    disc = {k: re.sub(r"^<b>.*?</b> ", "", fl(p)) for k, p in zip(KEYS, C.DISCLOSURE.split("\n\n"))}
    fd, base = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    c = Canvas(base, pagesize=(t.page_w, t.page_h))
    c.setTitle(f"{X['title']}: AIAS™ v0.75"), c.setAuthor("Pablo Ulpiano González Castro")
    c.setSubject(RC.pdf_subject(C.CODE, "Brief: how far a brand's share of AI answers moves with other questions (AIAS v0.75).")), c.setKeywords(RC.pdf_keywords(C.CODE, "Third System", "AIAS v0.75", "AI answers", "margin of error", "questions", t.website))
    cats = list(dict.fromkeys(r["category"] for r in res.table))
    n_pages, foot_h = 4, t.pages["footer"]["rule_from_bottom_pt"] + SP.spec(t)["layout"]["foot_gap_above_footer_pt"]
    ns = SP.NoteSeq(t)
    marks = [ns.cite(fl(n)) for n in C.NOTES]
    stand = fl(X["standfirst"])
    for m, end in zip(marks, ("three times each", "somebody else had written.")):
        assert stand.count(end) == 1, end
        stand = stand.replace(end, end + m)
    g1 = L.brief_page(c, t, kind="front", label=label, page_no=1, kicker=C.KICKER.replace("'", "’"), title=title, standfirst=stand, numbers=[{"unit": "", **{k: html(V.fill(x, res)[0]) for k, x in n.items()}} for n in NUMBERS], chart=chart,
                      pointer=SP.disclosure_pointer(n_pages), foot=lambda: SP.foot_blocks(c, t, notes=ns.notes))
    c.showPage()
    f = secs["What we found"]                                                   # main, print, six, order, trend, earlier scores
    left, right = [("The main test", f[:2])], [("Our six questions", f[2:4]), ("Your trend, and our earlier scores", f[4:])]
    keep = [("What to keep in mind", secs["What to keep in mind"])] if "What to keep in mind" in secs else []
    g2 = L.brief_page(c, t, kind="text", label=label, page_no=2, kicker=KICKER_P2, sections=[*left, *keep, ("What to do", ["• " + x for x in secs["What to do"]]), *right, ("What it can’t show", ["• " + x for x in secs["What it can't show"]])], split=2 + len(keep))
    c.showPage()
    y1, y2, y3 = ("{{" + k + "}}" for k in ("v1", "v2", "v3"))
    tests = [f"**Does the margin hold when somebody else writes the questions?** This is the main test. {{{{inside}}}} of {{{{n_t}}}} brands, {{{{held}}}}: **{y1}**. Our rule: yes from 90%, no under 80%.",
             "**Do our six questions rank hotels and car insurers like six picked at random?** " + (f"A loss of {{{{loss}}}}, P {{{{p}}}}: **{y2}**. " if res.typical else f"The result is **{y2}**. ") + "Our rule: yes if the loss is 0.05 or less and P is 0.10 or more, no if it’s above 0.05 and P is under 0.025.",
             f"**Do six questions rank a category reliably?** {{{{rel6}}}} (95% interval {{{{rel6_lo}}}} to {{{{rel6_hi}}}}): **{y3}**. Our rule: yes from 0.70, if the lower end is above 0.50, and no if the upper end is under 0.70.",
             "We expected yes on the second and third from older answers. On the first, older answers pointed to a miss."]
    gut = 20
    colw = (t.content_w - gut) / 2
    # page 3: up to four categories, two and two. Page 4: the last one, the three tests beside it, and the Disclosures
    for i, some in enumerate((cats[:4], cats[4:])):
        L.running_chrome(c, t, label, 3 + i, C.CODE if i else None)
        L._caps(c, t, t.margin, t.y(92), KICKER_T, t.style("kicker"))
        y = t.y(106)
        if not i:
            y = L._block(c, lambda: [L.paragraph(t, LEAD, "body", space_after=5)], t.margin, y, t.content_w, foot_h, "table lead") - 4
        low = SP.foot_blocks(c, t, disclosures=disc)["body_bottom"] if i else foot_h
        for j in range(0, len(some), 2):
            hs = []
            for k, cat in enumerate(some[j:j + 2]):
                tb = make_table(t, res, [cat], colw)
                _, h = tb.wrap(colw, 9999)
                if y - h < low - 1:
                    raise L.LayoutOverflow(f"table page {3 + i}: {low - y + h:.0f} pt too long")
                tb.drawOn(c, t.margin + k * (colw + gut), y - h)
                hs.append(h)
            y -= max(hs) + 12 if not i else 0
        if i:
            L._block(c, lambda: [L.paragraph(t, "The three tests", "subheading", space_after=4), *(L.paragraph(t, fl(x), "body", space_after=5) for x in tests)], t.margin + (colw + gut if some else 0), y, colw, low, "the three tests")
        c.showPage()
    c.save()
    out.parent.mkdir(parents=True, exist_ok=True)
    L.overlay_charts(base, [g1["slot"]], out)
    os.unlink(base)
    from pypdf import PdfReader
    txt = " ".join(p.extract_text() for p in PdfReader(str(out)).pages)
    if re.search("Samsung|Cheil", txt) or "{{" in txt:
        out.unlink()
        raise SystemExit("REFUSED: the employer is named, or a number is open")
    if final and re.search(r"\[[^\]]*(?:to be|made-up|author|statement|date)[^\]]*\]", txt, re.I):
        out.unlink()
        raise SystemExit("REFUSED: an open [bracket] is left")
    pf = RC.preflight(out, C.CODE, X["title"], t.catalogue, t.website)
    size, dc = SP.check_pdf_min_size(out), SP.check_disclosures(out, t)
    if res.madeup or not final:
        import watermark_v070
        watermark_v070.stamp(out, out, "MADE-UP TEST, NOT A RESULT" if res.madeup else "DRAFT, NOT YET APPROVED")
    (Path(out_dir) / "brief_v0_75_provenance.json").write_text(json.dumps({"code": C.CODE, "made_up": res.madeup, "outcome": res.h, "title": X["title"], "values": res.prov}, indent=1, ensure_ascii=False, default=str) + "\n")
    print("".join(x[0] for x in res.h.values()), f"{n_pages} pages; free", [g.get("free_pt_above_notes") for g in (g1, g2)], "smallest", size["smallest"], "pre-flight", "PASS" if pf["ok"] else pf["problems"], out.name, dc if not isinstance(dc, dict) or not dc.get("ok", True) else "")
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--data", required=True), a.add_argument("--chart", type=Path, required=True), a.add_argument("--out", type=Path, required=True)
    a.add_argument("--released", action="store_true"), a.add_argument("--final", action="store_true")
    a = a.parse_args()
    r = V.Result(a.data, a.released)
    if r.short:
        sys.exit("The study gives no result by its own rule: no report is built")
    build(r, a.chart, a.out, a.final)
