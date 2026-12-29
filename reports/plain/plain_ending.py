#!/usr/bin/env python3
"""plain_ending.py -- the program's plain report (reports/plain/plain_brief.py) for a study whose words were written before its answers. Page 1 can be read alone
by a brand director, page 2 has the limits and a box called The numbers, and a table of brands follows if the study has one. A study's program hands over its words
and figures as a dict; no word is chosen here. Layout and fonts come from the report kit, a folder with reports/ts_layout.py, scripts/ and brand/.
build(X, out_dir, kit, final, madeup, date) -> one line on what was built. The file is the same for every study that uses it."""
import json
import os
import re
import sys
import tempfile
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(os.environ["TS_KIT"]).resolve()      # the report kit
_was = os.environ.get("AIAS_ROOT")
os.environ["AIAS_ROOT"] = str(ROOT)              # the kit's modules look here; a study's own scripts must not
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "reports"), str(ROOT / "scripts")]
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import chart_style as cs  # noqa: E402,F401
import report_code as RC  # noqa: E402
import small_print as SP  # noqa: E402
import ts_layout as L  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from reportlab.pdfgen.canvas import Canvas  # noqa: E402
from reportlab.platypus import Paragraph, Table, TableStyle  # noqa: E402

os.environ.pop("AIAS_ROOT")
if _was is not None:
    os.environ["AIAS_ROOT"] = _was

for d in (Path.home() / "Library/Fonts", Path.home() / ".fonts/Akkurat"):
    for f in d.glob("AkkuratPro-*.ttf"):
        font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.family": ["Akkurat Pro", "sans-serif"], "savefig.bbox": None, "axes.grid": False})
INK, GREY, IND, SOFT, PALE = "#231F20", "#5E5E5E", "#37237B", "#908EC5", "#E4E2EC"
AUTHOR = "The author takes responsibility for the publication."


def num(x, n=0):
    return str(Decimal(repr(round(float(x), 9))).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP)).replace("-", "−")


def pct(x, n=0):
    return num(100 * float(x), n) + "%"


def esc(s):
    return s.replace("&", "&amp;").replace("'", "’")


def bars(path, title, sub, items, note, right=None, xmax=1.0, height=None, label_w=.27, colours=None):
    """One plain bar chart: items [(label, value 0..xmax, text at the bar's end)]. The title says what the chart shows."""
    n = len(items)
    h = height or .78 + .27 * n
    fig = plt.figure(figsize=(7.5, h))
    fig.text(0, 1 - .02 / h, title, fontsize=11.5, fontweight="bold", color=INK, va="top")
    fig.text(0, 1 - .25 / h, sub, fontsize=8.4, color=IND, va="top")
    ax = fig.add_axes([label_w, .22 / h, 1 - label_w - .01, 1 - (.70 if sub else .5) / h])
    for i, (l, v, s) in enumerate(items):
        ax.barh(-i, xmax, color=PALE, height=.62)
        ax.barh(-i, v, color=(colours[i] if colours else IND), height=.62)
        ax.text(xmax * 1.012, -i, s, fontsize=8.6, va="center", color=INK)
    ax.set_yticks([-i for i in range(n)]), ax.set_yticklabels([x[0] for x in items], fontsize=8.6), ax.set_xticks([])
    ax.set_xlim(0, xmax * (1 + (right or .3))), ax.set_ylim(-n + .5, .5), ax.tick_params(length=0, colors=INK)
    ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)
    fig.text(0, .02 / h, note, fontsize=7, color=GREY, va="bottom")
    fig.savefig(path, transparent=True), plt.close(fig)


def frame(height, title, sub, note, box):
    """An empty chart with the title that says what it shows, its line and its note."""
    fig = plt.figure(figsize=(7.5, height))
    fig.text(0, 1 - .02 / height, title, fontsize=11.5, fontweight="bold", color=INK, va="top")
    fig.text(0, 1 - .25 / height, sub, fontsize=8.4, color=IND, va="top")
    fig.text(0, .02 / height, note, fontsize=7, color=GREY, va="bottom")
    ax = fig.add_axes([box[0], box[1] / height, box[2] - box[0], 1 - (box[1] + box[3]) / height])
    ax.grid(False), ax.tick_params(length=0, colors=INK), ax.set_xticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    return fig, ax


def signed(path, title, sub, items, note, height, lo, hi, at=0.0, mark=None, label_w=.27, size=8.6):
    """Bars that start at a value (at), for figures that can lie on both sides of it: [(label, value, text)]. The other side has the paler color."""
    fig, ax = frame(height, title, sub, note, (label_w, .22, .99, .62 if mark else .5))
    for i, (l, v, s) in enumerate(items):
        ax.barh(-i, v - at, left=at, color=IND if v >= at else SOFT, height=.62)
        ax.text(v + (hi - lo) * (.008 if v >= at else -.008), -i, s, fontsize=size, va="center", ha="left" if v >= at else "right", color=INK)
    ax.axvline(at, color=INK, lw=.7)
    if mark:
        ax.text(at, .62, mark, fontsize=7.6, color=INK, ha="center", va="bottom")
    ax.set_yticks([-i for i in range(len(items))]), ax.set_yticklabels([x[0] for x in items], fontsize=size)
    ax.set_xlim(lo, hi), ax.set_ylim(-len(items) + .5, .5)
    fig.savefig(path, transparent=True), plt.close(fig)


def pairs(path, title, sub, items, names, note, height, label_w=.2, fmt=pct):
    """Two bars a row: [(label, first, second)] from 0 to 1, with the names of the two."""
    fig, ax = frame(height, title, sub, note, (label_w, .22, .99, .78))
    for j, (n, col) in enumerate(zip(names, (SOFT, IND))):
        x = label_w + .27 * j
        fig.add_artist(plt.Rectangle((x, 1 - .60 / height), .012, .09 / height, color=col, transform=fig.transFigure))
        fig.text(x + .02, 1 - .555 / height, n, fontsize=8, color=INK, va="center")
    for i, (l, a, b) in enumerate(items):
        for y, v, col in ((-i + .19, a, SOFT), (-i - .19, b, IND)):
            ax.barh(y, v, color=col, height=.34)
            if height > 2.55:
                ax.text(v + .008, y, fmt(v), fontsize=7.4, va="center", color=INK)
        if height <= 2.55:                                                       # a low chart has one text a row, first and second
            ax.text(max(a, b) + .008, -i, f"{fmt(a)} / {fmt(b)}", fontsize=7.4, va="center", color=INK)
    ax.set_yticks([-i for i in range(len(items))]), ax.set_yticklabels([x[0] for x in items], fontsize=8.6)
    ax.set_xlim(0, 1.08 if height > 2.55 else 1.14), ax.set_ylim(-len(items) + .5, .5)
    fig.savefig(path, transparent=True), plt.close(fig)


def flow(t, secs, big=True):
    """[(heading, [paragraphs])]; a paragraph that opens with '• ' hangs."""
    body = {"weight": "Regular", "size_pt": 9.9 if big else 9.4, "leading_pt": 14 if big else 13.2, "color": "soft_black"}
    head = {"weight": "Bold", "size_pt": 11.2 if big else 10.4, "leading_pt": 14.4, "color": "indigo"}
    out = []
    for i, (h, ps) in enumerate(secs):
        out.append(Paragraph(h, L._pstyle(t, head, spaceBefore=0 if i == 0 else 9, spaceAfter=3)))
        for p in ps:
            if p.startswith("• "):
                out.append(Paragraph(p[2:], L._pstyle(t, body, spaceAfter=4.5, leftIndent=11), bulletText="•"))
            else:
                out.append(Paragraph(p, L._pstyle(t, body, spaceAfter=5.5)))
    return out


def box(t, title, items, width, size=8.1):
    """The box called The numbers: [(what, figure and range)], small, on a pale ground."""
    hd = L._pstyle(t, {"weight": "Bold", "size_pt": 10.4, "leading_pt": 13, "color": "indigo"})
    st = L._pstyle(t, {"weight": "Regular", "size_pt": size, "leading_pt": size + 2.7, "color": "soft_black"})
    data = [[Paragraph(title, hd)]] + [[Paragraph(f"<b>{a}</b> {b}", st)] for a, b in items]
    sty = [("BACKGROUND", (0, 0), (-1, -1), t.colour(PALE)), ("LEFTPADDING", (0, 0), (-1, -1), 11), ("RIGHTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
           ("TOPPADDING", (0, 0), (-1, 0), 9), ("BOTTOMPADDING", (0, -1), (-1, -1), 10), *(("LINEABOVE", (0, i), (-1, i), .4, t.colour("lavender_grey")) for i in range(2, len(data)))]
    return Table(data, colWidths=[width], style=TableStyle(sty))


def grid(t, head, rs, widths, width):
    ind, lav = t.colour("indigo"), t.colour("lavender_grey")
    st, hd = (L._pstyle(t, {"weight": w, "size_pt": 7.2, "leading_pt": 8.7, "color": c}) for w, c in (("Regular", "soft_black"), ("Bold", "indigo")))
    data, sty = [[Paragraph(h, hd) for h in head]], [("LINEABOVE", (0, 0), (-1, 0), 1.2, ind), ("LINEBELOW", (0, 0), (-1, 0), .5, ind), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 1.1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5),
                                                     ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 5)]
    for i, (k, x) in enumerate(rs, 1):
        if k == "cat":
            data.append([Paragraph(x, hd)] + [""] * (len(head) - 1))
            sty += [("SPAN", (0, i), (-1, i)), ("TOPPADDING", (0, i), (-1, i), 4), ("FONTSIZE", (1, i), (-1, i), 1), ("LEADING", (1, i), (-1, i), 1)]
        else:
            data.append([Paragraph(v, st) for v in x])
        sty.append(("LINEBELOW", (0, i), (-1, i), .3, lav))
    return Table(data, colWidths=[w * width for w in widths], style=TableStyle(sty))


def cut(t, T, width, rooms):
    """The table's rows in columns: a heading never ends a column, and a category that runs over repeats its heading."""
    hgt = lambda r: grid(t, T["head"], r, T["widths"], width).wrap(width, 9999)[1]      # noqa: E731
    cols, cur, last = [], [], ""
    for i, (k, x) in enumerate(T["rows"]):
        ahead = T["rows"][i + 1:i + 2] if k == "cat" else []
        if cur and hgt(cur + [(k, x)] + ahead) > rooms[min(len(cols), len(rooms) - 1)]:
            cols.append(cur)
            cur = [] if k == "cat" or not last else [("cat", last + ", continued")]
        last = x if k == "cat" else last
        cur.append((k, x))
    return cols + [cur], hgt


def table_pages(c, t, T, label, first, disc, code):
    n, gut = T.get("cols", 2), 18
    colw = (t.content_w - (n - 1) * gut) / n
    foot = t.pages["footer"]["rule_from_bottom_pt"] + SP.spec(t)["layout"]["foot_gap_above_footer_pt"]
    top = t.y(94)
    lead = lambda: [L._para(t, T["title"], {"weight": "Bold", "size_pt": 12.5, "leading_pt": 16, "color": "indigo"}, spaceAfter=3), *(L.paragraph(t, p, "small", space_after=3) for p in T["lead"])]      # noqa: E731
    lh, end = L._height(lead, t.content_w) + 6, (lambda: [L.paragraph(t, T["end"], "small")]) if T.get("end") else None
    dh = SP.disclosures_height(t, disc) + 16 + (L._height(end, t.content_w) + 8 if end else 0)
    for pages in range(1, 6):
        rooms = [min(top - foot - lh, T.get("first_page_max", 9999))] * n + [top - foot] * (n * (pages - 1))      # first_page_max: rows move to the last page, so that the disclosures don't stand alone there
        rooms[-n:] = [rooms[-1] - dh] * n
        cols, hgt = cut(t, T, colw, rooms)
        if len(cols) <= n * pages and all(hgt(x) <= r + .5 for x, r in zip(cols, rooms)):
            break
    lo, hi = 40.0, rooms[-1]
    for _ in range(16):                                                          # even out the columns of the last page
        mid = (lo + hi) / 2
        k, _h = cut(t, T, colw, rooms[:-n] + [mid] * n)
        lo, hi = (lo, mid) if len(k) <= n * pages and all(hgt(x) <= r + .5 for x, r in zip(k, rooms[:-n] + [mid] * n)) else (mid, hi)
    cols, _h = cut(t, T, colw, rooms[:-n] + [hi] * n)
    for p in range(pages):
        last = p == pages - 1
        L.running_chrome(c, t, label, first + p, code if last else None)
        y = L._block(c, lead, t.margin, top, t.content_w, foot, "table lead") - 6 if p == 0 else top
        low = [y]
        for k, x in enumerate(cols[n * p:n * p + n]):
            tb = grid(t, T["head"], x, T["widths"], colw)
            h = tb.wrap(colw, 9999)[1]
            tb.drawOn(c, t.margin + k * (colw + gut), y - h)
            low.append(y - h)
        if last:
            b = SP.foot_blocks(c, t, disclosures=disc)["body_bottom"]
            if end:
                L._block(c, end, t.margin, min(low) - 6, t.content_w, b - 12, "note under the table")
            elif min(low) < b - 12:
                raise L.LayoutOverflow("the table runs into the disclosures")
        c.showPage()
    return pages


def page_of_lines(path, title, sub, items, note, height):
    """For a study that stopped: what was asked, as lines of text in the place of the chart. items: [(small head or "", text)]."""
    fig = plt.figure(figsize=(7.5, height))
    fig.text(0, 1 - .02 / height, title, fontsize=11.5, fontweight="bold", color=INK, va="top")
    fig.text(0, 1 - .25 / height, sub, fontsize=8.4, color=IND, va="top")
    fig.text(0, .02 / height, note, fontsize=7, color=GREY, va="bottom")
    top, step = 1 - .62 / height, (height - .62 - .28) / height / len(items)
    for i, (h, x) in enumerate(items):
        y = top - i * step
        fig.add_artist(plt.Rectangle((0, y - step + .05 / height), 1, step - .05 / height, color=PALE, transform=fig.transFigure))
        fig.text(.02, y - step / 2 + .025 / height, h, fontsize=8.4, fontweight="bold", color=IND, va="center")
        fig.text(.055 if h else .02, y - step / 2 + .025 / height, x, fontsize=9, color=INK, va="center", linespacing=1.45)
    fig.savefig(path, transparent=True), plt.close(fig)


def flat(s):
    return re.sub(r"\s+", " ", s.replace("’", "'").replace("“", '"').replace("”", '"').replace("\u00a0", " "))


def bare(s):
    return re.sub(r"</?\w+[^>]*>", "", s).replace("&amp;", "&")


def markdown(X, final, madeup):
    md = [] if final else ["> " + ("MADE-UP TEST. NOTHING HERE IS A RESULT. " if madeup else "") + "DRAFT, not yet approved by the author.", ""]
    md += [X["kicker"], "", "# " + bare(X["title"]), "", bare(X["line"])]
    if X.get("first"):
        md[-1:] = ["## " + bare(X["first"][0]), "", *[bare(p).replace("• ", "- ") for p in X["first"][1]], "", bare(X["line"])]
    for h, ps in X["left"] + X["right"] + X["limits"]:
        md += ["", "## " + bare(h), ""]
        for p in ps:
            md += [bare(p).replace("• ", "- ")] + ([] if p.startswith("•") else [""])
    md += ["", "## The numbers", "", *(f"- {bare(a)} {bare(b)}" for a, b in X["numbers"])]
    if X.get("table"):
        T = X["table"]
        md += ["", "## " + bare(T["title"]), "", *map(bare, T["lead"]), "", "| " + " | ".join(map(bare, T["head"])) + " |", "|" + "---|" * len(T["head"])]
        md += ["| " + " | ".join(map(bare, x if k == "row" else [x] + [""] * (len(T["head"]) - 1))) + " |" for k, x in T["rows"]] + (["", bare(T["end"])] if T.get("end") else [])
    md += ["", "## Disclosures", "", *(f"**{SP.DEFAULT_LABELS[k]}.** {bare(x)}\n" for k, x in X["disc"].items()), X["code"]]
    return "\n".join(md) + "\n"


def build(X, out_dir, kit, final=False, madeup=False, date=""):
    """date: the month and year at the top of the pages; empty in a draft."""
    name = X["code"]
    for old in out_dir.glob(X["code"] + "*.pdf"):
        old.unlink()
    t = L.Tokens(ROOT)
    L.register_fonts(), SP.preflight_styles(t)
    study, rev = RC.parse_code(X["code"])["study"], RC.parse_code(X["code"])["rev"]
    cat = [e for e in t.catalogue if RC.parse_code(e["code"])["study"] != study] + [{"code": f"TS-BR-{study}-r{i}", "sha256": f"r{i}"} for i in range(1, rev)]
    RC.check_code(X["code"], cat)
    title, out = X["title"], out_dir / RC.file_name(X["code"], X["title"])
    label = f"AIAS™ {study}" + (f" · {date}" if date else "") + ("" if final else " · DRAFT")
    up = lambda s: s.upper().replace(study.upper(), study)      # noqa: E731
    fd, base = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    c = Canvas(base, pagesize=(t.page_w, t.page_h))
    c.setTitle(f"{title} (AIAS™ {study})"), c.setAuthor("Pablo Ulpiano González Castro")
    c.setSubject(RC.pdf_subject(X["code"], X["line"])), c.setKeywords(RC.pdf_keywords(X["code"], "Third System", "AIAS " + study, "AI answers", t.website))
    foot = t.pages["footer"]["rule_from_bottom_pt"] + SP.spec(t)["layout"]["foot_gap_above_footer_pt"]
    # page 1
    T, colw, gut, free = X.get("table"), 252, 36, []
    L.running_chrome(c, t, up(label), 1)
    L._caps(c, t, t.margin, t.y(92), X["kicker"], t.style("kicker"))
    y = L._block(c, lambda: [L._para(t, esc(title), t.style("finding_headline"))], t.margin, t.y(104), t.content_w, foot, "title", runt=True)
    if X.get("first"):                                                           # what to do, in a box before the result
        b = Table([[flow(t, [X["first"]])]], colWidths=[t.content_w], style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), t.colour(PALE)), ("LEFTPADDING", (0, 0), (-1, -1), 14), ("RIGHTPADDING", (0, 0), (-1, -1), 14), ("TOPPADDING", (0, 0), (-1, -1), 11), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
        h_ = b.wrap(t.content_w, 9999)[1]
        b.drawOn(c, t.margin, y - 14 - h_)
        y -= 14 + h_ + 6
    y = L._block(c, lambda: [L._para(t, X["line"], t.style("brief_standfirst"))], t.margin, y - 10, 520, foot, "line", runt=True) - 20
    lows = [L._block(c, lambda s=s: flow(t, s), t.margin + k * (colw + gut), y, colw, foot, f"page 1 column {k + 1}") for k, s in enumerate((X["left"], X["right"]))]
    point = lambda: [L.paragraph(t, X.get("pointer") or "The next page says what this study can’t tell you and has the numbers with their ranges." + (" Every brand is in the table after that." if T else ""), "small")]      # noqa: E731
    ph = L._height(point, t.content_w)
    room, bh, big = min(lows) - 14 - (foot + ph + 8), 0, X.get("big", True)
    for c_ in X["chart"] if isinstance(X["chart"], (list, tuple)) else [X["chart"]]:      # charts of several heights: the first that fits
        cw, ch, sc = L.reserve_chart(c_, t.content_w)
        if ch <= room:
            break
    else:
        raise L.LayoutOverflow(f"{name} page 1 chart: needs {ch:.0f} pt, {room:.0f} pt available")
    gap = min((room - ch) / 2, 22)
    cy = min(lows) - 14 - gap - ch
    slot = L.ChartSlot(0, Path(c_), t.margin, cy, cw, ch, sc)
    L._block(c, point, t.margin, cy - 8, t.content_w, foot - 1, "pointer")
    free.append(round(room - ch))
    c.showPage()
    # page 2
    L.running_chrome(c, t, up(label), 2, None if T else X["code"])
    low = foot if T else SP.foot_blocks(c, t, disclosures=X["disc"])["body_bottom"]
    top = t.y(94)
    if big and L._height(lambda: flow(t, X["limits"]), colw) > top - low:
        big = False                                                              # long limits take the smaller letter
    yl = L._block(c, lambda: flow(t, X["limits"], big=big), t.margin, top, colw, low, "limits")
    for size in (8.1, 7.7, 7.3):                                                 # a long box takes a smaller letter
        bx = box(t, "The numbers", X["numbers"], colw, size)
        bh = bx.wrap(colw, 9999)[1]
        if top - bh >= low:
            break
    if top - bh < low:
        raise L.LayoutOverflow(f"{name} box: {low - top + bh:.0f} pt too long")
    bx.drawOn(c, t.margin + colw + gut, top - bh)
    free += [round(yl - low), round(top - bh - low)]
    c.showPage()
    n = 2 + (table_pages(c, t, T, up(label), 3, X["disc"], X["code"]) if T else 0)
    c.save()
    L.overlay_charts(base, [slot], out)
    os.unlink(base)
    from pypdf import PdfReader
    txt = flat(" ".join(p.extract_text() for p in PdfReader(str(out)).pages))
    bad = [w for w in ("Samsung", "Harman", "Cheil", "—", "{", "**", "DRAFT" if final else "—") if w in txt]
    bad += [f"registered words are missing: {x[:60]}" for x in X["must"] if flat(bare(x)) not in txt]
    if bad:
        out.unlink()
        raise SystemExit(f"{name} REFUSED: {bad}")
    pf, size = RC.preflight(out, X["code"], title, cat, t.website), SP.check_pdf_min_size(out)
    SP.check_disclosures(out, t)
    if not final:
        import watermark_v070
        watermark_v070.stamp(out, out, "MADE-UP TEST, NOT A RESULT" if madeup else "DRAFT, NOT YET APPROVED")
    return f"report: {n} pages; free {free}; smallest {size['smallest']}; pre-flight {'PASS' if pf['ok'] else pf['problems']}; {out.name}"
