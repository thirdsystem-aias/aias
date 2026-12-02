#!/usr/bin/env python3
"""
AIAS 1.0 synthesis report, revision r4 (TS-SY-AIAS1.0-r4): the Tier 1 restyle in report design system v2.

Pablo's go (Sun Nov 29, 2026, 10:29 pm): the AIAS 1.0 report restyled as the AIAS 2.0 report was on
Nov 12 (design v2; model: build_report_aias_2_0_r3.py as on branch aias-2.0-r4, 026a154), with every
word of substance, every number and every figure unchanged from the current report, r3
(TS-SY-AIAS1.0-r3, tag aias-1-0-report-locked-r3, fd89ee6, built by build_report_aias_1_0.py).

  - Cover C2 on the night ground (SY; 464c9df) with the AI image "light slit" (photo library v2,
    AIAS-1.0-light-slit, manifest G-AIAS-1.0-light-slit); the colophon carries the AI credit.
  - Text: aias_1_0_content.py, r3's figure captions (build_report_aias_1_0.HERO_FIGURE_CAPTIONS) and
    the shared boilerplate, through the voice rewrites in aias_1_0_r4_voice.py (book voice guide v1.4:
    no em dashes, no flagged words, no "X, not Y"). No r3 sentence is retyped here.
  - One dated line under the What's next heading (WHATS_NEXT_DATED_LINE): the section is as first
    published in May 2026.
  - Charts: r3's four chart PDFs, merged unchanged (two-pass: footprints reserved from the PDF
    mediaboxes, the PDFs overlaid in pass 2).
  - Order as in the design v2 model: findings and the scored propositions in Part 1, Limitations and
    What's next in Part 2 (r3 set Limitations and What's next before the propositions table).

r3's text is about 10,000 words (the AIAS 2.0 report's is about 3,000), so findings, the introduction,
the proposition interpretation, Limitations and What's next run on over continuation pages in two
columns (flow_columns() below); design v2's one-page templates are used for everything else.

Report code (decision 14): the code is printed in the closing band, in the Citation block and in the
PDF metadata (Subject, Keywords), and names the file TS-SY-AIAS1.0-r4_ai-availability-as-a-third-
measurable-layer.pdf. A code already registered is refused.

Run (from the worktree root):
    AIAS_ROOT=$PWD ~/aias/venv/bin/python reports/build_report_aias_1_0_r4.py --code TS-SY-AIAS1.0-r4 \
        --out-dir osf/aias_1_0/report_r4 [--report-json <record.json>] [--test]
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import re
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

import aias_1_0_content as C0  # noqa: E402  (r3 text, unchanged)
import build_report_aias_1_0 as r3  # noqa: E402  (r3 captions and chart table)
import tsboilerplate  # noqa: E402
import aias_1_0_r4_voice as VOICE  # noqa: E402
import report_code as RC  # noqa: E402
import ts_layout as L  # noqa: E402
from reportlab.pdfgen.canvas import Canvas  # noqa: E402
from types import SimpleNamespace  # noqa: E402

AIAS_ROOT = Path(os.environ.get("AIAS_ROOT", SCRIPT_DIR.parent)).resolve()

# ---------------------------------------------------------------------------
# Text: r3's strings, through the r4 voice rewrites
# ---------------------------------------------------------------------------

_NAMES = ["COVER", "STANDFIRST", "LEAD_DECK", "EXEC_SUMMARY", "WHAT_WE_MEASURED", "PATTERNS",
          "PROPOSITION_SCORING", "PROPOSITION_DETAILS", "LIMITATIONS", "WHATS_NEXT", "CLOSING"]


def _plain(o):
    """Deep copy with tuples as lists, so every string has a settable path."""
    if isinstance(o, dict):
        return {k: _plain(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_plain(v) for v in o]
    return copy.copy(o)


def _walk(o, path, out):
    if isinstance(o, str):
        out[path] = o
    elif isinstance(o, dict):
        for k, v in o.items():
            _walk(v, path + (k,), out)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            _walk(v, path + (i,), out)


def _set(root, path, value):
    for p in path[:-1]:
        root = root[p]
    root[path[-1]] = value


_BRAND = json.loads((AIAS_ROOT / "brand" / "third_system_brand.json").read_text(encoding="utf-8"))
_ABOUT_R3 = tsboilerplate.SYSTEM_OVERVIEW["medium"]
if not _ABOUT_R3.startswith("The Third System describes") or _ABOUT_R3.count("Third System") != 1:
    raise SystemExit("SYSTEM_OVERVIEW changed; check the 'Third System' wording by hand")
# r3 printed the methodology disclaimer with "(current: v1.6)" (build_report_aias_1_0.build_closing_story)
_METHOD_R3 = _BRAND["disclaimers"]["methodology_standard"].replace("(current: v0.3)", "(current: v1.6)")

_SRC = {n: _plain(getattr(C0, n)) for n in _NAMES}
_SRC["CAPTIONS"] = dict(r3.HERO_FIGURE_CAPTIONS)
# Design v2 naming, as in the AIAS 2.0 report (Pablo, Nov 11, 11:32 pm): "Third System" used as a
# name; the author's name with its accent (as on the cover and in the byline).
_SRC["ABOUT"] = _ABOUT_R3.replace("The Third System describes", "Third System describes", 1)
_SRC["METHODOLOGY"] = _METHOD_R3.replace("Gonzalez Castro", "González Castro")

_FLAT = {}
_walk(_SRC, (), _FLAT)
_NEW, VOICE_LOG = VOICE.apply(_FLAT)
TEXT = _plain(_SRC)
for _p, _s in _NEW.items():
    _set(TEXT, _p, _s)

# Four symbols r3 prints that the Akkurat Pro files lack or map wrongly (the TTF conversion's cmap
# gives a pointing-hand glyph for U+2264 and U+2265, and none for U+03B4 and U+2227, so r3 shows hands
# and blanks): r4 sets just these characters in DejaVu Sans (bundled with matplotlib, free licence),
# so the symbols print. The text is unchanged.
SYMBOL_FONT = "TSSymbol-DejaVuSans"
_SYMBOLS = re.compile("[\u03b4\u2227\u2264\u2265]")


def _symbols(o):
    if isinstance(o, str):
        return _SYMBOLS.sub(lambda m: f'<font name="{SYMBOL_FONT}">{m.group(0)}</font>', o)
    if isinstance(o, dict):
        return {k: _symbols(v) for k, v in o.items()}
    if isinstance(o, list):
        return [_symbols(v) for v in o]
    return o


def register_symbol_font() -> str:
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    import matplotlib
    path = Path(matplotlib.get_data_path()) / "fonts" / "ttf" / "DejaVuSans.ttf"
    if SYMBOL_FONT not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont(SYMBOL_FONT, str(path)))
    return str(path)


TEXT_SET = _symbols(TEXT)
content = SimpleNamespace(**{n: TEXT_SET[n] for n in _NAMES})
CAPTIONS = TEXT_SET["CAPTIONS"]
ABOUT = TEXT["ABOUT"]
METHODOLOGY = TEXT["METHODOLOGY"]

# The one new sentence of substance (Pablo's spec, Nov 29, 10:29 pm): a dated line under What's next,
# which stays as first published in May 2026.
WHATS_NEXT_DATED_LINE = (
    "Dated note, November 29, 2026: this section is as first published in May 2026. Since then v0.22 "
    "and later phases have reported and AIAS 2.0 was published in November 2026; the current plan is "
    "at thirdsystem.ai."
)
# r5 (Tue Dec 1, 2026): a dated note under the propositions table, in the What's next line's format,
# for the P4 row fix (Cells A and B; δ's signed CI; Cell C not evaluable after the drop).
# Same note, second sentence: the v0.20 H_IdentityLoad_Direct wording fix (INDETERMINATE; r3 paper).
# Then the r3-alignment changes (aias_1_0_r4_voice.py, last block), same date.
P4_DATED_NOTE = (
    "Dated note, December 1, 2026: the P4 row now gives Cell A’s post-attrition δ with its signed CI "
    "(−3.57, CI [−6.57, −0.57], n 7) and says the Cell C check is not evaluable after the drop (n 4), "
    "so the gradient match rests on Cells A and B. This revision also corrects the v0.20 "
    "H_IdentityLoad_Direct verdict wording to INDETERMINATE under the locked attrition rule (PARTIAL "
    "being the verdict first reported), matching the r3 paper. Later that day it took "
    "in r3’s other corrections, in r3’s wording: P2’s signatures (descriptive), the Glossier check "
    "(could not fail), v0.20’s cells, v0.21’s exploratory CONFIRMED, panel, overlap, phantom "
    "vocabulary. No number changed. The corrections log records the changes."
)

# ---------------------------------------------------------------------------
# Cover photo, credit, register
# ---------------------------------------------------------------------------

REPORT_ID = "AIAS 1.0 synthesis report, revision r4 (Tier 1 restyle in design v2), TS-SY-AIAS1.0-r4"
COVER_PHOTO = "AIAS-1.0-light-slit"
AI_CREDIT = "Cover image generated with AI; art direction by Third System"

# ---------------------------------------------------------------------------
# New presentational strings (everything else on the page is r3 text)
# ---------------------------------------------------------------------------
RUNNING_LABEL = "AIAS™ 1.0 Synthesis · May 2026"
PRESENTATIONAL = {
    "running_header": RUNNING_LABEL,
    "cover_kicker": RUNNING_LABEL,
    "cover_byline": "Pablo Ulpiano González Castro · thirdsystem.ai",
    "glance_kicker": "AT A GLANCE",
    "contents_kicker": "CONTENTS",
    "intro_kicker": "INTRODUCTION",
    "continued": "{what} · CONTINUED",
    "part_1": ("PART 1", "Five findings"),
    "part_2": ("PART 2", "Limitations and what’s next"),
    "finding_kicker": "FINDING {nn} · {verdict}",
    "scored_kicker": "THE FIVE PROPOSITIONS",
    "limits_kicker": "LIMITATIONS",
    "next_kicker": "WHAT’S NEXT",
    "about_heading": "About Third System",  # r3: "About the Third System"
    "declarations": "Declarations, including conflicts of interest, are in the paper.",
    "closing_band": "thirdsystem.ai",
}
TABLE_HEADER = ["<b>P</b>", "<b>Proposition</b>", "<b>What the data shows</b>", "<b>Status</b>"]  # r3's headers

CLOSING_PAGE = L.Tokens(AIAS_ROOT).pages["closing_page"]
# r3's citation title; the where-line points to OSF and the study page (as in the AIAS 2.0 report since
# r3), keeping r3's academic-companion pointer. r3: "thirdsystem.ai/aias-1-0 (academic companion: SSRN
# 6817841)"; the live study page is /studies/aias-1-0 (website boards/Studies.dc.html SLUGS, bcc78dc).
CITATION_TITLE = ("AI Availability as a Third Measurable Layer of Brand Availability: Five-Substrate "
                  "Empirical Anchoring of the AIAS™ Presence Measurement Protocol (AIAS 1.0)")
CITATION_WHERE = ("osf.io/ec6wh (folder aias_1_0); thirdsystem.ai/studies/aias-1-0 "
                  "(academic companion: SSRN 6817841)")
# r3's cover subtitle (68 words) is longer than the C2 deck holds (100 pt; it needs 124): the cover
# carries its first sentence and the rest opens the Introduction's text, so every word still prints.
COVER_DECK, COVER_DECK_REST = re.split(r"(?<=\.)\s+", content.COVER["subtitle"], maxsplit=1)
PDF_SUBJECT = content.COVER["tagline"]  # r3's Subject, "Independent measurement for the AI mediation layer."
# r3 printed no closing statement; its cover tagline closes the report here, as the C2 cover has no tagline.
CLOSING_STATEMENT = content.COVER["tagline"]


def citation_text(code: str) -> str:
    return RC.cite("González Castro, P. U. (2026).", CITATION_TITLE, code, CITATION_WHERE)


# At a glance: three numbers r3 states, labels and sources quoted from r3.
GLANCE_NUMBERS = [
    {"value": "5", "unit": "", "label": "Substrate families anchored",
     "source": "v0.16 to v0.21; locked methodology v1.6", "icon": None,
     "r3": "Finding 01: 'Six pre-registered measurement events between March and May 2026 anchor the "
           "AIAS Presence Measurement Protocol across five substrate families'; 'locked at v1.6'."},
    {"value": "1:17", "unit": "", "label": "Rare Beauty, canonical to cultural Recall",
     "source": "v0.21 cosmetics; R_cat 1, R_cult 17", "icon": None,
     "r3": "Finding 03: 'canonical-channel Recall is 1/18 while its cultural-channel Recall is 17/18. "
           "The 1:17 split ...'"},
    {"value": "+7.13", "unit": "", "label": "Cell B, cultural channel lead",
     "source": "v0.21; 95% CI [+4.75, +10.25]", "icon": None,
     "r3": "Finding 04: 'Cell B δ = +7.13 with 95% bootstrap CI [+4.75, +10.25]'."},
]


def extra_strings() -> list[str]:
    """Every printed string that is not in the content module (for the voice check)."""
    out = [ABOUT, METHODOLOGY, WHATS_NEXT_DATED_LINE, P4_DATED_NOTE, CLOSING_STATEMENT, citation_text("TS-SY-AIAS1.0-r4"),
           AI_CREDIT, RUNNING_LABEL]
    out += [v if isinstance(v, str) else " ".join(v) for v in PRESENTATIONAL.values()]
    for n in GLANCE_NUMBERS:
        out += [n["label"], n["source"]]
    return out


# ---------------------------------------------------------------------------
# Layout helpers: page bookkeeping and two-column text that runs on over pages
# ---------------------------------------------------------------------------

class Pager:
    """Page bookkeeping on one canvas: page numbers, continuation pages, the page record."""

    def __init__(self, c: Canvas, t: L.Tokens):
        self.c, self.t = c, t
        self.pages: list[dict] = []
        self.slots: list = []

    @property
    def page_no(self) -> int:
        return len(self.pages) + 1

    def done(self, kind: str, info: dict | None = None, note: str = "") -> None:
        self.pages.append({"page": self.page_no, "kind": kind, "note": note, "info": info or {}})
        self.c.showPage()

    def text_top(self, kicker: str | None) -> float:
        """Start an inside page (running header, footer, optional kicker); returns the text top."""
        t = self.t
        tp = t.pages["text_page"]
        L.running_chrome(self.c, t, RUNNING_LABEL, self.page_no)
        if kicker:
            L._caps(self.c, t, t.margin, t.y(tp["kicker_baseline_from_top_pt"]), kicker, t.style("kicker"))
        return t.y(tp["heading_top_from_top_pt"])


def _two_columns(t: L.Tokens) -> tuple[list[float], float]:
    gw = t.pages["text_page"]["gutter_pt"]
    colw = (t.content_w - gw) / 2
    return [t.margin, t.margin + colw + gw], colw


MIN_START_PT = 40  # a body never starts with fewer than three lines of room
TAIL_MIN = 0.4    # a run-on page carries at least about 40% of a page of text


def flow_columns(pg: Pager, make, top: float, kind: str, cont_kicker: str) -> float:
    """Two columns of flowables from y=top down to the body bottom; what does not fit runs on to
    continuation pages (running header, footer, cont_kicker). The last page is balanced. Returns
    the y of the text's bottom edge on the last page (the page stays open)."""
    t, c = pg.t, pg.c
    bottom = t.pages["finding_page"]["body"]["bottom_from_bottom_pt"]
    xs, colw = _two_columns(t)
    queue = make()
    if top - bottom < MIN_START_PT:  # too little room left: the text starts on the next page
        pg.done(f"{kind} (runs on)")
        top = pg.text_top(cont_kicker) - 4
    next_full = pg.t.y(t.pages["text_page"]["heading_top_from_top_pt"]) - 4 - bottom
    while True:
        frames = [(x, bottom, colw, top - bottom) for x in xs]
        left, _ = L._flow(L._scratch(), list(queue), frames)
        if not left:
            res = L._columns(c, lambda: list(queue), top, bottom, xs, colw, kind)
            return res["bottom"]
        # No short tail: when what runs on would fill less than TAIL_MIN of the next page, this
        # page's columns stop higher, so the last two pages share the text.
        full = top - bottom

        def rest(h: float) -> float:
            lf, _ = L._flow(L._scratch(), list(queue), [(x, top - h, colw, h) for x in xs])
            return L._height(lambda: list(lf), colw) / 2 if lf else 0.0
        target = TAIL_MIN * next_full
        r_full = rest(full)
        if r_full < target:
            lo, hi = 0.0, full
            for _ in range(16):
                mid = (lo + hi) / 2
                if rest(mid) >= target:
                    lo = mid
                else:
                    hi = mid
            h_use = lo if lo >= MIN_START_PT else 0.0
            frames = [(x, top - h_use, colw, h_use) for x in xs] if h_use else []
        left, _ = L._flow(c, list(queue), frames) if frames else (list(queue), None)
        if frames and full >= next_full - 1 and len(left) == len(queue) and left[0] is queue[0]:
            raise L.LayoutOverflow(f"{kind}: a block does not fit an empty column")
        queue = left
        pg.done(f"{kind} (runs on)")
        top = pg.text_top(cont_kicker) - 4


def _body(t: L.Tokens, paras) -> list:
    return L._body_paras(t, paras)


def _subheading(t: L.Tokens, text: str) -> L.Paragraph:
    p = L.paragraph(t, text, "subheading", space_after=4, space_before=8)
    p.keepWithNext = 1
    return p


def _contents_title(t: L.Tokens, title: str) -> str:
    """A finding headline for the contents row: whole if it fits the row, else its first sentence
    (r3 headlines are two sentences; the contents row holds one line)."""
    from reportlab.pdfbase import pdfmetrics
    room = t.page_w - t.margin - 30 - t.col_left(2)
    size = float(t.pages["contents"]["entry_size_pt"])
    fits = lambda s: pdfmetrics.stringWidth(s, L.font_name("Light"), size) <= room
    if fits(title):
        return title
    first = re.split(r"(?<=\.)\s+", title)[0]
    if fits(first):
        return first
    raise L.LayoutOverflow(f"contents: even the first sentence is too long: {first!r}")


def _finding_head(pg: Pager, number: int, kicker: str, headline: str) -> float:
    """The top of a finding page as ts_layout.finding_page() draws it (number, kicker, headline,
    Indigo rule), except that the rule moves down when the headline is taller than the template's
    72 pt: r3's headlines are two sentences, three to five lines at 28/31 pt, and are kept whole.
    Returns the y of the rule."""
    t, c = pg.t, pg.c
    fp = t.pages["finding_page"]
    L.running_chrome(c, t, RUNNING_LABEL, pg.page_no)
    nspec = t.style("finding_number")
    c.setFillColor(t.colour(nspec["color"]))
    c.setFont(L.font_name(nspec["weight"]), nspec["size_pt"])
    c.drawString(fp["number_x_pt"], t.y(fp["number_baseline_from_top_pt"]), f"{number:02d}")
    L._caps(c, t, fp["text_x_pt"], t.y(fp["kicker_baseline_from_top_pt"]), kicker, t.style("kicker"))
    htop = t.y(fp["headline_top_from_top_pt"])
    hbot = L._block(c, lambda: [L._para(t, headline, t.style("finding_headline"))], fp["text_x_pt"], htop,
                    fp["headline_width_pt"], htop - 200, "finding headline", runt=True)
    ry = min(t.y(fp["rule_from_top_pt"]), hbot - 10)
    c.setStrokeColor(t.colour("indigo"))
    c.setLineWidth(fp["rule_stroke_pt"])
    c.line(t.margin, ry, t.page_w - t.margin, ry)
    return ry


def _finding_chart(pg: Pager, rule_y: float, chart_path: Path, caption: str) -> tuple[float, str]:
    """r3's chart under the rule (reserved from its mediabox, at most the content width, scaled
    down only as far as the page needs so the caption fits) and its caption. Returns the y where
    the body starts, and a note."""
    t, c = pg.t, pg.c
    fp = t.pages["finding_page"]
    cap = fp["caption"]
    cspec = {"weight": cap["weight"], "size_pt": cap["size_pt"], "leading_pt": cap["leading_pt"], "color": cap["color"]}
    bottom = fp["body"]["bottom_from_bottom_pt"]
    ctop = rule_y - (fp["chart_top_from_top_pt"] - fp["rule_from_top_pt"])  # 10 pt, as in the template
    cap_h = L._height(lambda: [L._para(t, caption, cspec)], t.content_w)
    room_h = ctop - bottom - cap["gap_below_chart_pt"] - cap_h
    w0, h0, _ = L.reserve_chart(chart_path, t.content_w)
    max_w = t.content_w if h0 <= room_h else t.content_w * room_h / h0
    cw, ch, sc = L.reserve_chart(chart_path, max_w)
    cx = t.margin + (t.content_w - cw) / 2
    pg.slots.append(L.ChartSlot(pg.page_no - 1, Path(chart_path), cx, ctop - ch, cw, ch, sc))
    capb = L._block(c, lambda: [L._para(t, caption, cspec)], t.margin, ctop - ch - cap["gap_below_chart_pt"],
                    t.content_w, bottom, "chart caption")
    return capb - fp["body"]["gap_below_caption_pt"], f"chart {chart_path.name} {cw:.0f} x {ch:.0f} pt (scale {sc:.3f})"


def _heading_top(pg: Pager, heading: str, top: float) -> float:
    """A section heading in the finding-headline style across the page; returns the y below it."""
    t = pg.t
    bottom = t.pages["finding_page"]["body"]["bottom_from_bottom_pt"]
    return L._block(pg.c, lambda: [L._para(t, heading, t.style("finding_headline"))], t.margin, top,
                    t.content_w, bottom, "section heading", runt=True) - 12


def _render(c: Canvas, t: L.Tokens, code: str, pno: dict, photo_path: Path, credit: bool) -> tuple[Pager, dict]:
    """Draw every page. pno: section -> page number for the contents (a first pass finds them).
    Returns the pager and the page each section starts on."""
    pg = Pager(c, t)
    starts: dict = {}
    findings = content.PATTERNS
    scoring = content.PROPOSITION_SCORING
    details = content.PROPOSITION_DETAILS
    verdicts = [row[3] for row in scoring["rows"]]
    wwm = content.WHAT_WE_MEASURED
    lim, nxt, clo = content.LIMITATIONS, content.WHATS_NEXT, content.CLOSING
    P = PRESENTATIONAL
    cont = lambda what: P["continued"].format(what=what)

    # 1 Cover (C2, night ground for SY)
    starts["cover"] = pg.page_no
    g = L.cover_c2(c, t, photo_path=photo_path, kicker=P["cover_kicker"], title=content.COVER["title"],
                   deck=COVER_DECK, byline=P["cover_byline"], code=code)
    pg.done("cover C2", g, note=f"photo {COVER_PHOTO}; ground {g['ground']}")

    # 2 At a glance: r3's standfirst, three numbers r3 states, What we measured (first sentence), summary 1
    starts["glance"] = pg.page_no
    measured = " ".join(re.split(r"(?<=[.?!])\s+(?=[A-Z])", wwm["paragraphs"][0])[:1])
    g = L.at_a_glance(c, t, label=RUNNING_LABEL, page_no=pg.page_no, standfirst=content.STANDFIRST,
                      numbers=GLANCE_NUMBERS, measured=measured, summary=[content.EXEC_SUMMARY[0]],
                      kicker=P["glance_kicker"], measured_heading=wwm["heading"].upper(), icons=False)
    pg.done("at a glance", g, note=f"words {g['words']}")

    # 3 Contents
    starts["contents"] = pg.page_no
    rows = [{"kind": "entry", "label": "", "title": "At a glance", "page": pno.get("glance")},
            {"kind": "entry", "label": "", "title": "Introduction", "page": pno.get("intro")},
            {"kind": "part", "label": P["part_1"][0], "title": P["part_1"][1], "page": pno.get("part1")}]
    for i, f in enumerate(findings, start=1):
        rows.append({"kind": "entry", "label": f"{i:02d}", "title": _contents_title(t, f["title"]),
                     "page": pno.get(f"f{i}")})
    rows.append({"kind": "entry", "label": "", "title": scoring["heading"], "page": pno.get("scored")})
    rows.append({"kind": "part", "label": P["part_2"][0], "title": P["part_2"][1], "page": pno.get("part2")})
    rows.append({"kind": "entry", "label": "", "title": lim["heading"], "page": pno.get("limits")})
    rows.append({"kind": "entry", "label": "", "title": nxt["heading"], "page": pno.get("next")})
    rows.append({"kind": "entry", "label": "", "title": P["about_heading"], "page": pno.get("closing")})
    L.contents_page(c, t, label=RUNNING_LABEL, page_no=pg.page_no, rows=rows, kicker=P["contents_kicker"])
    pg.done("contents", note="; ".join(r["title"] for r in rows))

    # 4 Introduction: r3's lead deck, the rest of the cover subtitle, summary paragraphs 2-9, What we measured
    starts["intro"] = pg.page_no
    top = pg.text_top(P["intro_kicker"])
    y = L._block(c, lambda: [L._para(t, content.LEAD_DECK, t.style("standfirst"))], t.margin, top,
                 t.content_w, t.pages["finding_page"]["body"]["bottom_from_bottom_pt"], "lead", runt=True) - 22
    c.setStrokeColor(t.colour("indigo"))
    c.setLineWidth(t.pages["finding_page"]["rule_stroke_pt"])
    c.line(t.margin, y + 6, t.page_w - t.margin, y + 6)
    y -= 8
    intro = lambda: (_body(t, [COVER_DECK_REST] + content.EXEC_SUMMARY[1:]) + [_subheading(t, wwm["heading"])] +
                     _body(t, wwm["paragraphs"]))
    flow_columns(pg, intro, y, "introduction", cont(P["intro_kicker"]))
    pg.done("introduction")

    # Part 1 opener
    starts["part1"] = pg.page_no
    L.section_opener(c, t, part=1, title=P["part_1"][1], part_label=P["part_1"][0])
    pg.done("section opener")

    # Findings 01-05: chart, caption, body; the body runs on where it is longer than the page
    fp = t.pages["finding_page"]
    for i, f in enumerate(findings, start=1):
        starts[f"f{i}"] = pg.page_no
        kicker = P["finding_kicker"].format(nn=f"{i:02d}", verdict=verdicts[i - 1])
        if f.get("chart_slot"):
            rel, _ = r3._slot_lookup(f["chart_slot"])
            chart_path = AIAS_ROOT / "reports" / rel
            if not chart_path.is_file():
                raise SystemExit(f"missing chart {chart_path}")
            ry = _finding_head(pg, i, kicker, f["title"])
            top, note = _finding_chart(pg, ry, chart_path, CAPTIONS[f["chart_slot"]])
        else:
            top = _finding_head(pg, i, kicker, f["title"]) - 18
            note = "no chart (as r3)"
        flow_columns(pg, lambda f=f: _body(t, f["paragraphs"]), top, f"finding {i:02d}",
                     cont(f"FINDING {i:02d}"))
        pg.done(f"finding {i:02d}", note=note)

    # Five propositions, anchored: heading, intro and r3's table across the page; then the
    # proposition interpretation in two columns
    starts["scored"] = pg.page_no
    top = pg.text_top(None)
    y = _heading_top(pg, scoring["heading"], top)
    rows_t = []
    for p_id, prop, result, status, cls in scoring["rows"]:
        st = f"<b>{status}</b>" if cls == "confirmed" else (f"<i>{status}</i>" if cls == "descriptive" else status)
        rows_t.append([p_id, prop, result, st])
    bottom = t.pages["finding_page"]["body"]["bottom_from_bottom_pt"]
    y = L._block(c, lambda: [L.paragraph(t, scoring["intro"], "body", space_after=10),
                             L.table_flowable(t, TABLE_HEADER, rows_t, [44, 165, 195, 136]),
                             L.paragraph(t, _symbols(P4_DATED_NOTE), "body", space_before=8)],
                 t.margin, y, t.content_w, bottom, "propositions table") - 18
    interp = lambda: ([_subheading(t, details["heading"]), L.paragraph(t, details["intro"], "body", space_after=6.5)] +
                      _body(t, [body for _pid, body in details["items"]]))
    flow_columns(pg, interp, y, "propositions", cont(PRESENTATIONAL["scored_kicker"]))
    pg.done("five propositions")

    # Part 2 opener
    starts["part2"] = pg.page_no
    L.section_opener(c, t, part=2, title=P["part_2"][1], part_label=P["part_2"][0])
    pg.done("section opener")

    # Limitations
    starts["limits"] = pg.page_no
    y = _heading_top(pg, lim["heading"], pg.text_top(None))
    flow_columns(pg, lambda: _body(t, lim["paragraphs"]), y, "limitations", cont(P["limits_kicker"]))
    pg.done("limitations")

    # What's next: the heading, the dated line (Nov 29, 2026), then the section as first published
    starts["next"] = pg.page_no
    y = _heading_top(pg, nxt["heading"], pg.text_top(None))
    y = L._block(c, lambda: [L.paragraph(t, WHATS_NEXT_DATED_LINE, "body")], t.margin, y,
                 t.content_w, bottom, "dated line") - 14
    flow_columns(pg, lambda: _body(t, nxt["paragraphs"]), y, "what's next", cont(P["next_kicker"]))
    pg.done("what's next")

    # Closing: statement, colophon (About, Authored by, Citation, Methodology, datasets, log), band
    starts["closing"] = pg.page_no
    cite = citation_text(code)
    cpara = L.colophon_paragraphs(t)
    gap = CLOSING_PAGE["colophon_block_gap_pt"]
    sa = CLOSING_PAGE["colophon_space_after_pt"]
    credit_fl = [cpara(AI_CREDIT, before=gap - sa, after=0)] if credit else []
    left = lambda: ([cpara(P["about_heading"], "head"), cpara(ABOUT, after=gap), cpara("Authored by", "head")] +
                    [cpara(ln) for ln in clo["byline_long"]] +
                    [cpara("Citation", "head", before=gap - sa), cpara(cite),
                     cpara(P["declarations"], after=0)] + credit_fl)
    right = lambda: ([cpara("Methodology", "head"), cpara(METHODOLOGY, after=gap), cpara("Underlying datasets", "head")] +
                     [cpara(ds) for ds in clo["datasets"]] +
                     [cpara(f"<b>Methodology log:</b> {clo['methodology_log']}.", before=gap - sa),
                      cpara("<b>Inquiries:</b> hello@thirdsystem.ai", after=0)])
    g = L.closing_page(c, t, label=RUNNING_LABEL, page_no=pg.page_no, statement=CLOSING_STATEMENT,
                       left=left, right=right, code=code)
    pg.done("closing", g, note=f"colophon rule {t.page_h - g['colophon']['rule_y']:.0f} pt from top; "
                               f"band: {g['band']['website']['text']} · {g['band']['code']['text']}")
    return pg, starts


def build(output: Path, code: str, photo_id: str = COVER_PHOTO, test: bool = False) -> dict:
    t = L.Tokens(AIAS_ROOT)
    L.register_fonts()
    register_symbol_font()
    RC.check_code(code, t.catalogue)
    want = RC.file_name(code, content.COVER["title"])
    if output.name != want:
        raise SystemExit(f"the PDF must be named {want} (decision 14), not {output.name}")
    if output.exists():
        registered = set().union(*(RC.registered_hashes(e) for e in t.catalogue)) if t.catalogue else set()
        if RC.sha256_file(output) in registered:
            raise SystemExit(f"{output} is a registered (published) PDF; it is never overwritten")
    if test:
        published_dirs = [AIAS_ROOT / "osf", AIAS_ROOT / "reports" / "output"]
        if any(output.resolve().is_relative_to(d.resolve()) for d in published_dirs):
            raise SystemExit("--test renders go to a scratch folder, not osf/ or reports/output/")
    used = L.photo_in_use(t, photo_id, exclude_report=REPORT_ID)
    if used:
        raise SystemExit(f"cover photo {photo_id} already used by {used}")
    from_library = any(p["id"] == photo_id for p in t.photography.get("library_v2", []))
    record = "library_usage_record" if from_library else "usage_record"
    if any(u["photo"] == photo_id and u["report"] != REPORT_ID for u in t.photography.get(record, [])):
        raise SystemExit(f"cover photo {photo_id} already used by another report ({record})")
    if not any(u["report"] == REPORT_ID and u["photo"] == photo_id for u in t.photography.get(record, [])):
        raise SystemExit(f"record {photo_id} for this report in photography.{record} first")
    photo_path = L.pool_photo(t, photo_id, cover="C2")

    # Pass 0: find the page each section starts on (for the contents), on a scratch canvas
    import io
    scratch = Canvas(io.BytesIO(), pagesize=(t.page_w, t.page_h))
    _, pno = _render(scratch, t, code, {}, photo_path, from_library)

    fd, base_pdf = tempfile.mkstemp(suffix=".pdf", prefix="aias10_r4_base_")
    os.close(fd)
    c = Canvas(base_pdf, pagesize=(t.page_w, t.page_h))
    c.setTitle(f"{content.COVER['title']}: AIAS™ 1.0 synthesis")  # r3: "AIAS™ 1.0 — Five-Substrate Synthesis"
    c.setAuthor("Pablo Ulpiano González Castro")
    c.setSubject(RC.pdf_subject(code, PDF_SUBJECT))
    c.setKeywords(RC.pdf_keywords(code, "Third System", "AIAS 1.0", t.website))
    pg, starts = _render(c, t, code, pno, photo_path, from_library)
    if starts != pno:
        raise SystemExit(f"page plan changed between passes: {pno} vs {starts}")
    c.save()
    output.parent.mkdir(parents=True, exist_ok=True)
    L.overlay_charts(base_pdf, pg.slots, output)
    os.unlink(base_pdf)
    pf = RC.preflight(output, code, content.COVER["title"], t.catalogue, t.website)
    return {"output": str(output), "pages": len(pg.pages), "starts": starts,
            "page_record": [{k: v for k, v in p.items() if k != "info"} for p in pg.pages],
            "slots": [(s.page_index + 1, f"{s.chart_path.parent.name}/{s.chart_path.name}", round(s.scale, 4))
                      for s in pg.slots],
            "presentational": PRESENTATIONAL, "glance_numbers": GLANCE_NUMBERS, "photo": photo_id,
            "voice_rewrites": [{"where": "/".join(map(str, k)), "old": o, "new": n} for k, o, n in VOICE_LOG],
            "dated_line": WHATS_NEXT_DATED_LINE, "p4_dated_note": P4_DATED_NOTE, "code": code, "test": test, "preflight": pf,
            "catalogue_entry": {"code": code, "title": content.COVER["title"], "date": None, "tier": 1,
                                "design": "v2", "git_tag": None, "osf_path": None, "sha256": pf["sha256"],
                                "file": output.name, "test": test}}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--code", required=True, help="the report code of this render, e.g. TS-SY-AIAS1.0-r4")
    ap.add_argument("--test", action="store_true", help="a check render with a code that is not registered")
    ap.add_argument("--out-dir", type=Path, default=AIAS_ROOT / "reports" / "output")
    ap.add_argument("--output", type=Path, default=None, help="full path; its name must be CODE_<title-slug>.pdf")
    ap.add_argument("--report-json", type=Path, default=None, help="write the page record here")
    a = ap.parse_args()
    output = a.output or a.out_dir / RC.file_name(a.code, content.COVER["title"])
    res = build(output, a.code, test=a.test)
    for p in res["page_record"]:
        print(f"p{p['page']:>2} {p['kind']:<28} {p['note']}")
    print("section starts:", res["starts"])
    print("charts:", res["slots"])
    print("voice rewrites applied:", len(res["voice_rewrites"]))
    print("wrote", res["output"], res["pages"], "pages", "(test render, code not registered)" if a.test else "")
    pf = res["preflight"]
    print("pre-flight:", "PASS" if pf["ok"] else "FAIL", pf["checks"], pf["problems"] or "")
    print("sha256:", pf["sha256"])
    if a.report_json:
        a.report_json.write_text(json.dumps(res, indent=2, ensure_ascii=False, default=str), encoding="utf-8")


if __name__ == "__main__":
    main()
