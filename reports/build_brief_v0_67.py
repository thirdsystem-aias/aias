#!/usr/bin/env python3
"""The v0.67 report (TS-BR-v0.67-r1): a front page with one chart, a page of findings and advice, then every brand by sales. Texts from
papers/v0_67/texts_v0_67.py, numbers from papers/v0_67/values_v0_67.py, layout from ts_layout.py. Forked from build_brief_v0_73.py.
Every page of a made-up build is watermarked; a real build says DRAFT until --final. Called by papers/v0_67/fill_v0_67.py."""
from __future__ import annotations

import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ["AIAS_ROOT"] = str(ROOT)
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "reports"), str(ROOT / "papers/v0_67")]
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import report_code as RC  # noqa: E402
import small_print as SP  # noqa: E402
import texts_v0_67 as T  # noqa: E402
import ts_layout as L  # noqa: E402
import values_v0_67 as V  # noqa: E402
from reportlab.pdfgen.canvas import Canvas  # noqa: E402
from reportlab.platypus import Paragraph, Table, TableStyle  # noqa: E402

CODE = "TS-BR-v0.67-r1"
DISC_KEYS = {"Conflicts of interest": "conflicts_of_interest", "What we left out": "held_out_brands", "AI use": "ai_use", "Independence": "independence"}
MARK = "\ue001"


def chart(x, out):
    """Six bars, designed before the result: thirds by sales, halves by searches."""
    cs.setup()
    fig = plt.figure(figsize=(7.3, 2.75))
    fig.text(0, .995, T.chart_title(x), fontsize=9, fontweight="bold", color=cs.BLACK, va="top")
    fig.text(0, .912, T.CHART_SUB, fontsize=7, color=cs.INDIGO, va="top")
    ax = fig.add_axes([.215, .075, .765, .74])
    top = max(100 * g["mean"] for g in x.groups if g["brands"])
    ax.set_xlim(0, max(top * 1.32, 5)), ax.set_ylim(-6.7, .6)
    for i, g in enumerate(x.groups):
        y, more = -(i + (i // 2) * .55), g["searches"] == "more searches"
        ax.text(-.012 * max(top * 1.32, 5), y, g["searches"], ha="right", va="center", fontsize=7.6, color=cs.BLACK)
        if more:
            fig.text(0, ax.transData.transform((0, y))[1] / fig.bbox.height, g["sales"], va="center", fontsize=7.6, fontweight="bold", color=cs.BLACK)
        m = 0 if g["mean"] is None else 100 * g["mean"]
        ax.barh([y], [m], height=.82, color=cs.INDIGO if more else "#A8A5D3")
        t = "no brand" if g["mean"] is None else "under 1%" if 0 < m < 1 else V.pct(m / 100)
        ax.text(m + max(top, 4) * .012, y, f"{t}  ({g['brands']} brands)", va="center", fontsize=7.6, color=cs.BLACK)
    ax.set_xticks([]), ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.axvline(0, color="#6E6E6E", lw=.7)
    fig.text(0, .008, T.CHART_NOTE, fontsize=6.6, color="#6E6E6E")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, transparent=True)
    plt.close(fig)
    return Path(out)


def make_table(t, head, rows, width):
    ind, lav = t.colour("indigo"), t.colour("lavender_grey")
    st = L._pstyle(t, {"weight": "Regular", "size_pt": 7, "leading_pt": 8.2, "color": "soft_black"})
    hd = L._pstyle(t, {"weight": "Bold", "size_pt": 7, "leading_pt": 8.2, "color": "indigo"})
    data = [[Paragraph(h, hd) for h in head]] + [[Paragraph(c, st) for c in r] for r in rows]
    sty = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 1.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.1), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
           ("LINEABOVE", (0, 0), (-1, 0), 1.2, ind), ("LINEBELOW", (0, 0), (-1, 0), .5, ind), ("LINEBELOW", (0, 1), (-1, -1), .3, lav)]
    return Table(data, colWidths=[w * width for w in (.56, .17, .27)], style=TableStyle(sty))


def brand_columns(x):
    row = lambda r: [V.NAME[r["unit_id"]].replace("&", "&amp;"), str(int(-r["size"])), str(round(r["inc_all"] * V.ANSWERS[r["category"]]))]      # noqa: E731
    out = []
    for c, h in (("CAR", "Car makes"), ("QSR", "Fast-food chains")):
        rows = [row(r) for r in sorted((r for r in x.rows if r["category"] == c), key=lambda r: -r["size"])]
        half = (len(rows) + 1) // 2
        out += [([h, "Rank", "Answers"], rows[:half]), ([h, "Rank", "Answers"], rows[half:])]
    return out


def build(x, out_dir, statement=None, final=False):
    """Writes the PDF and returns its path. statement: the author's own words; without them the PDF is a draft that the site refuses to publish."""
    X, open_ = T.report(x), statement is None
    if final and (x.madeup or open_):
        raise SystemExit("REFUSED: a final report needs the real result and the author's own statement")
    disc = {DISC_KEYS[k]: s.format(statement=statement or T.STATEMENT) for k, s in T.disclosures(x).items()}
    N, t = T.notes(x), L.Tokens(ROOT)
    L.register_fonts()
    SP.preflight_styles(t)
    RC.check_code(CODE, t.catalogue)
    out_dir = Path(out_dir)
    out = out_dir / RC.file_name(CODE, X["title"])
    fig = chart(x, out_dir / "brief_fig_01_equal_sales.pdf")
    label = T.LABEL.upper().replace("V0.67", "v0.67") + ("" if final or x.madeup else " · DRAFT")
    fd, base = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    c = Canvas(base, pagesize=(t.page_w, t.page_h))
    c.setTitle(f"{X['title']}: AIAS™ v0.67"), c.setAuthor("Pablo Ulpiano González Castro")
    c.setSubject(RC.pdf_subject(CODE, "Brief: whether AI answers say more than brand size (AIAS v0.67)."))
    c.setKeywords(RC.pdf_keywords(CODE, *([] if final else ["APPROVAL DATE OPEN"]), "Third System", "AIAS v0.67", "AI answers", "brand size", "search interest", t.website))
    # page 1
    ns = SP.NoteSeq(t)
    stand = X["standfirst"]
    for end, n in (("place in its answers", N[0]), ("only repeats its sales.", N[1])):      # where the two notes hang
        assert stand.count(end) == 1
        stand = stand.replace(end, end + ns.cite(n))
    g1 = L.brief_page(c, t, kind="front", label=label, page_no=1, kicker=T.KICKER, title=X["title"], standfirst=stand, numbers=[{"unit": "", **n} for n in X["numbers"]], chart=fig,
                      pointer=X["under"] + " " + SP.disclosure_pointer(3), foot=lambda: SP.foot_blocks(c, t, notes=ns.notes))
    c.showPage()
    # page 2
    ns2 = SP.NoteSeq(t)
    m = ns2.cite(N[2])
    secs = [(h, [p.replace(MARK, m) for p in ps]) for h, ps in X["sections"]]
    k = next(i for i, (h, _) in enumerate(secs) if h == "How firm it is")
    secs[k] = (secs[k][0] + ns2.cite(N[3]), secs[k][1])
    best = None
    for split in (1, 2):                                                        # the split that leaves more room
        try:
            probe = Canvas(os.devnull, pagesize=(t.page_w, t.page_h))
            g = L.brief_page(probe, t, kind="text", label=label, page_no=2, kicker="WHAT WE FOUND AND WHAT IT MEANS", sections=secs, split=split, foot=lambda: SP.foot_blocks(probe, t, notes=ns2.notes, source_line=T.source_line(x)))
            best = max(best or (-1, 0), (g["free_pt_above_notes"], split))
        except L.LayoutOverflow as e:
            why = e
    if best is None:
        raise why
    g2 = L.brief_page(c, t, kind="text", label=label, page_no=2, kicker="WHAT WE FOUND AND WHAT IT MEANS", sections=secs, split=best[1], foot=lambda: SP.foot_blocks(c, t, notes=ns2.notes, source_line=T.source_line(x)))
    c.showPage()
    # page 3
    L.running_chrome(c, t, label, 3, CODE)
    L._caps(c, t, t.margin, t.y(92), T.TABLE_KICKER.format(**x.v), t.style("kicker"))
    y = L._block(c, lambda: [L.paragraph(t, T.TABLE_LEAD, "body", space_after=3)], t.margin, t.y(106), t.content_w, 100, "table lead") - 6
    ns3 = SP.NoteSeq(t)
    ns3.cite(N[4])
    low = SP.foot_blocks(c, t, notes=ns3.notes, disclosures=disc)["body_bottom"]
    cols, gut = brand_columns(x), 14
    w = (t.content_w - gut * (len(cols) - 1)) / len(cols)
    free = 999
    for i, (head, rows) in enumerate(cols):
        head = [head[0] + (SP.marker(t, 1) if i in (0, 2) else "")] + head[1:]
        tb = make_table(t, head, rows, w)
        _, h = tb.wrap(w, 9999)
        free = min(free, y - h - low)
        if y - h < low - 1:
            raise L.LayoutOverflow(f"table page: {low - y + h:.0f} pt too long")
        tb.drawOn(c, t.margin + i * (w + gut), y - h)
    c.showPage()
    c.save()
    L.overlay_charts(base, [g1["slot"]], out)
    os.unlink(base)
    # checks
    from pypdf import PdfReader, PdfWriter
    txt = " ".join(p.extract_text() for p in PdfReader(str(out)).pages)
    bad = "the employer" if re.search("Samsung|Cheil|Harman", txt) else "an unfilled {key} or None" if re.search(r"[{}]|\bNone\b|\bnan\b|\ue001", txt) else "an open [bracket]" if final and re.search(r"\[[A-Za-z]", txt) else ""
    if bad:
        out.unlink()
        raise SystemExit(f"REFUSED: the report holds {bad}")
    pf, size = RC.preflight(out, CODE, X["title"], t.catalogue, t.website), SP.check_pdf_min_size(out)
    SP.check_disclosures(out, t)
    if x.madeup or not final:
        import watermark_v070
        meta = dict(PdfReader(str(out)).metadata)
        watermark_v070.stamp(out, out, "MADE-UP TEST, NOT A RESULT" if x.madeup else "DRAFT, NOT YET APPROVED")
        w = PdfWriter(clone_from=str(out))                                      # the stamp drops the metadata, and the site reads the open approval there
        w.add_metadata(meta)
        w.write(str(out))
        if b"APPROVAL DATE OPEN" not in out.read_bytes():
            raise SystemExit("REFUSED: the draft does not say that it waits for approval")
    print(f"report: free p1 {g1['free_pt_above_notes']}, p2 {g2['free_pt_above_notes']} (split {best[1]}), p3 {free:.0f} pt; smallest text {size['smallest']}; pre-flight {'PASS' if pf['ok'] else pf['problems']}")
    if not pf["ok"]:
        raise SystemExit("REFUSED: pre-flight")
    return out
