#!/usr/bin/env python3
"""The v0.99 report for brand managers (TS-BR-v0.99-r1), written on December 25, 2026, before the lock and before any model was asked. Two pages, or three when the words of an ending don't fit. The employer is never named.
Words from papers/v0_99/texts_v0_99.py, numbers from values_v0_99.py, chart from scripts/build_charts_v0_99.py, layout from ts_layout.py of the program's report kit.
Usage: build_brief_v0_99.py --data DIR --chart FILE --out DIR --layout DIR [--final]     --layout: the folder that holds reports/ts_layout.py, scripts/ and brand/"""
import argparse
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
a = argparse.ArgumentParser()
a.add_argument("--data", required=True), a.add_argument("--chart", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--layout", type=Path, required=True), a.add_argument("--final", action="store_true")
a = a.parse_args()
KIT = a.layout.resolve()
sys.dont_write_bytecode = True
sys.path[:0] = [str(KIT / "reports"), str(KIT / "scripts"), str(ROOT / "papers/v0_99")]
import report_code as RC  # noqa: E402
import small_print as SP  # noqa: E402
import texts_v0_99 as T  # noqa: E402
import ts_layout as L  # noqa: E402
import values_v0_99 as V  # noqa: E402
from pypdf import PdfReader  # noqa: E402
from reportlab.pdfgen.canvas import Canvas  # noqa: E402

res = V.Result(a.data)
assert not (res.madeup and a.final), "made-up answers are never final"
f = res.fill
STOP = res.key in V.STOPS
STUDY, SUBJECT, KEYS = "v0.99", "Brief: do our questions stand in for the words shoppers typed into Amazon (AIAS v0.99).", ("AI answers", "question lists", "Amazon searches")
CODE, KICKER, KICKER_2 = "TS-BR-v0.99-r1", "BRIEF · WHOSE WORDS", "WHAT WE FOUND AND WHAT IT MEANS"
TITLE, STAND = f(T.pick(T.TITLE, res)), f(T.standfirst(res))
if not STOP:
    NUMBERS = [("{{order}}", "Order of the brands. 1 is the same, 0 is none", "It could be {{order_lo}} to {{order_hi}}. A yes needs 0.70"), ("{{move}}", "Points the typical brand's share moves", "It could be {{move_lo}} to {{move_hi}}. A yes needs 15 or less"),
               ("{{chance_order}}", "Order if only chance set the lists apart", "Both lists mixed and dealt again 200 times")]
else:
    NUMBERS = [("{{n_used}}", "Categories with enough answers", "We needed {{n_need}} of {{n_asked_num}}"), ("{{n_people}}", "Searches that shoppers typed into Amazon", "In the main test, 48 a category"), ("0", "Figures by category in this report", "We don't fill gaps with guesses")]
NOTES = ["Models: {{models}}. Web search off. Asked: {{collected_on}}. The rules were public before the first question: github.com/thirdsystem-aias/aias, tag v0.99-prereg-r1.",
         "Shopping Queries Dataset, published by Amazon in 2022 under the Apache License 2.0. Amazon picked searches that its engine found hard. The file has no dates and no user numbers."]
MARKS = ("three AI models", "Amazon’s search box")
DISC = {"conflicts_of_interest": "The author is employed by a consumer-electronics company. Other companies in the corporate group that employs the author, including its ad agencies, work with many brands, and some may be in this study. "
        "The registration of our study v0.80 lists ties with brands in these categories. The group has also invested in or works with makers of the AI models measured here. The author's employer had no role in this research. "
        "Amazon had no part in it either, and sells products under brands of its own in some of these categories. Third System sells brand diagnostics, and a yes would help to sell them.",
        "held_out_brands": "None. No brand is named in this brief. The shares of all brands are in the public files.",
        "ai_use": "Anthropic's Claude (Claude Opus 5.6) proposed the study, read the searches and wrote the rules, the code, the sentences of the third list and this brief, whose words for every ending were fixed before any answer. "
        "One of the three models that answered is also a Claude model. The author takes responsibility for the publication.",
        "independence": "Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third System is independent of the School of Visual Arts."}
# ---- from here on the same for both studies of this session
FOUND, TODO, CANT, HOW = [f(x) for x in T.findings(res)], ["• " + f(x) for x in T.todo(res)], [f(x) for x in T.cant_show(res)], f(T.how(res))
curly = lambda s: re.sub(r'"(.+?)"', r"“\1”", re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)).replace("'", "’")      # noqa: E731
a.out.mkdir(parents=True, exist_ok=True)
SECTIONS = [("What we found", FOUND), ("What it tells you", TODO), ("What it can't show", CANT), ("How we did it", [HOW.replace("**How it was done.** ", "")])]


def markdown():
    out = [*([] if a.final else ["> " + ("MADE-UP TEST. NOTHING HERE IS A RESULT. " if res.madeup else "") + "DRAFT, not yet approved by the author.", ""]), KICKER, "", "# " + TITLE, "", STAND, "", "| Number | What it is | Beside it |", "|---|---|---|", *(f"| **{f(v)}** | {f(x)} | {f(s)} |" for v, x, s in NUMBERS)]
    for h, ps in SECTIONS:
        out += ["", "## " + h, "", ("\n" if ps[0].startswith("•") else "\n\n").join(p.replace("• ", "- ") for p in ps)]
    out += ["", "## Notes", "", *(f"{i}. {f(n)}" for i, n in enumerate(NOTES, 1)), "", "## Disclosures", ""]
    return "\n".join(out + [f"**{SP.DEFAULT_LABELS[k]}.** {f(x)}\n" for k, x in DISC.items()] + [f"{CODE} · AIAS™ {STUDY}"]) + "\n"


BAN = "Samsung|Harman|Cheil|JBL|SDS"
md = markdown()
assert not re.search(BAN, md)
assert not (a.final and re.search(r"\[to be|stand-in", md)), "REFUSED: an open [bracket] or a stand-in is left"
(a.out / "REPORT.md").write_text(md, encoding="utf-8")
t = L.Tokens(KIT)
L.register_fonts(), SP.preflight_styles(t), RC.check_code(CODE, t.catalogue)
for old in a.out.glob(CODE + "*.pdf"):
    old.unlink()
out, title, label = a.out / RC.file_name(CODE, TITLE), curly(TITLE), f"AIAS™ {STUDY}" + ("" if a.final else " · DRAFT")
fd, base = tempfile.mkstemp(suffix=".pdf")
os.close(fd)
FIND, DO, CANNOT, METHOD = [(h.replace("'", "’"), [curly(p) for p in ps]) for h, ps in SECTIONS]


def build(pages):
    """Two pages; three when the words of an ending don't fit on two."""
    c = Canvas(base, pagesize=(t.page_w, t.page_h))
    c.setTitle(f"{TITLE}: AIAS™ {STUDY}"), c.setAuthor("Pablo Ulpiano González Castro")
    c.setSubject(RC.pdf_subject(CODE, SUBJECT)), c.setKeywords(RC.pdf_keywords(CODE, "Third System", f"AIAS {STUDY}", *KEYS, t.website))
    ns, stand = SP.NoteSeq(t), curly(STAND)
    for n, end in zip(NOTES, MARKS):
        assert stand.count(end) >= 1, (end, stand)
        stand = stand.replace(end, end + ns.cite(curly(f(n))), 1)
    g = [L.brief_page(c, t, kind="front", label=label, page_no=1, kicker=KICKER, title=title, standfirst=stand, numbers=[{"value": curly(f(v)), "unit": "", "label": curly(f(x)), "source": curly(f(s))} for v, x, s in NUMBERS],
                      chart=a.chart, pointer=SP.disclosure_pointer(pages), foot=lambda: SP.foot_blocks(c, t, notes=ns.notes))]
    c.showPage()
    last = dict(code=CODE, foot=lambda: SP.foot_blocks(c, t, disclosures={k: curly(f(x)) for k, x in DISC.items()}))
    if pages == 2:
        g.append(L.brief_page(c, t, kind="text", label=label, page_no=2, kicker=KICKER_2, sections=[FIND, DO, CANNOT, METHOD], split=2 if STOP else 1, **last))
    else:
        g.append(L.brief_page(c, t, kind="text", label=label, page_no=2, kicker=KICKER_2, sections=[FIND, DO], split=1))
        c.showPage()
        g.append(L.brief_page(c, t, kind="text", label=label, page_no=3, kicker="HOW FAR IT GOES", sections=[CANNOT, METHOD], split=1, **last))
    c.showPage()
    c.save()
    return g


try:
    g = build(2)
except L.LayoutOverflow:
    g = build(3)
pages = len(g)
L.overlay_charts(base, [g[0]["slot"]], out)
os.unlink(base)
txt = " ".join(p.extract_text() for p in PdfReader(str(out)).pages)
assert not re.search(BAN, txt) and "{{" not in txt
pf = RC.preflight(out, CODE, TITLE, t.catalogue, t.website)
size, dc = SP.check_pdf_min_size(out), SP.check_disclosures(out, t)
if not a.final:
    import watermark_v070
    watermark_v070.stamp(out, out, "MADE-UP TEST, NOT A RESULT" if res.madeup else "DRAFT, NOT YET APPROVED")
print("report:", pages, "pages; free", [round(x["free_pt_above_notes"]) if x.get("free_pt_above_notes") is not None else None for x in g], "smallest", size["smallest"], "pre-flight", "PASS" if pf["ok"] else pf["problems"], dc if not dc.get("ok", True) else "")
