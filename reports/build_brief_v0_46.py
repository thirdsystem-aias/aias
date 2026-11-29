#!/usr/bin/env python3
"""
AI choice brief, From Named to Chosen (AIAS™ v0.46, study #76), report code TS-BR-v0.46-r2 (Tier 3 brief; r1 reworded to the voice rule, numbers unchanged).
Adapted from reports/build_brief_v0_62.py (same layout, checks and digit audit; only the study inputs differ).

Short designed brief, in the format Pablo approved on Sun Nov 22, 2026, 10:47 am (decisions 1-7): 2 pages,
report design system v2 (brand v1.6 / report specs v1.2), Tier 3 elements (no cover; title block, standfirst, three
numbers, one chart), managerial register, small-print notes and a Disclosures block (reports/small_print.py), the
registered report code on the last page, in the PDF metadata and in the file name (reports/report_code.py).

Both pages are drawn by ts_layout.brief_page() (decision 2): kind="front" and kind="text"; geometry in
report_specs page_templates.brief_page, standfirst style typography.number_scale.brief_standfirst (decision 3).

Numbers: reports/brief_v0_46_values.py (read by code, with git show at 73d4ed5 of branch v0.46-stage2, from the
Stage 2 report's numbers ledger osf/v46/stage2/stage2_numbers_v0_46.json and the locked scorer's constants); text: reports/brief_v0_46_content.py with {KEY} placeholders; chart:
scripts/build_chart_brief_v0_46.py. After the build, every digit group in the PDF's text is matched to a value in
the provenance or to a listed non-result token (versions, model names, dates, code, page numbers, axis ticks).

Run from the worktree root:
    AIAS_ROOT=$PWD ~/aias/venv/bin/python reports/build_brief_v0_46.py [--code TS-BR-v0.46-r2] [--out-dir DIR]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AIAS_ROOT") or SCRIPT_DIR.parent).resolve()
os.environ["AIAS_ROOT"] = str(ROOT)
sys.path.insert(0, str(SCRIPT_DIR))
sys.path.insert(0, str(ROOT / "scripts"))

import brief_v0_46_content as C  # noqa: E402
import brief_v0_46_values as BV  # noqa: E402
import report_code as RC  # noqa: E402
import small_print as SP  # noqa: E402
import ts_layout as L  # noqa: E402
from reportlab.pdfgen.canvas import Canvas  # noqa: E402

CHART = ROOT / "reports/figs/v46/brief/brief_fig_01_choice_by_model.pdf"
OUT_DIR = ROOT / "reports/briefs/v0_46"
PDF_SUBJECT = "Brief: From Named to Chosen (AIAS v0.46, study #76): AI Presence and the brand an AI model chooses for a buyer."


class Filler:
    def __init__(self, vals):
        self.vals = vals
        self.used = set()

    def __call__(self, text, notes=None):
        def rep(m):
            k = m.group(1)
            if re.fullmatch(r"N\d+", k):
                if notes is None:
                    raise KeyError(f"note marker {k} outside a page")
                return notes[int(k[1:]) - 1]
            self.used.add(k)
            return self.vals[k]
        return re.sub(r"\{([A-Za-z0-9_]+)\}", rep, text)


def build(output: Path, code: str) -> dict:
    v, src = BV.load()
    F = Filler(v.vals)
    t = L.Tokens(ROOT)
    L.register_fonts()
    SP.preflight_styles(t)
    RC.check_code(code, t.catalogue)
    want = RC.file_name(code, C.TITLE)
    if output.name != want:
        raise SystemExit(f"the PDF must be named {want}, not {output.name}")
    if not CHART.is_file():
        raise SystemExit(f"missing chart {CHART}; run scripts/build_chart_brief_v0_46.py")

    fd, base_pdf = tempfile.mkstemp(suffix=".pdf", prefix="brief_v0_46_base_")
    os.close(fd)
    c = Canvas(base_pdf, pagesize=(t.page_w, t.page_h))
    c.setTitle(f"{C.TITLE} — AIAS™ v0.46")
    c.setAuthor("Pablo Ulpiano González Castro")
    c.setSubject(RC.pdf_subject(code, PDF_SUBJECT))
    c.setKeywords(RC.pdf_keywords(code, "Third System", "AIAS v0.46", "From Named to Chosen", t.website))
    slots, pages = [], []

    # ---------------------------------------------------------------- page 1: title block, standfirst, numbers, chart
    ns1 = SP.NoteSeq(t)
    marks = [ns1.cite(F(n)) for n in C.NOTES_P1]
    standfirst = F(C.STANDFIRST, marks)
    numbers = [{k: F(x) for k, x in n.items()} for n in C.NUMBERS]
    g1 = L.brief_page(c, t, kind="front", label=C.RUNNING_LABEL, page_no=1, kicker=C.KICKER, title=C.TITLE,
                      standfirst=standfirst, numbers=numbers, chart=CHART, pointer=SP.disclosure_pointer(2),
                      foot=lambda: SP.foot_blocks(c, t, notes=ns1.notes))
    slots.append(g1["slot"])
    pages.append({"page": 1, "words": g1["words"], "elements": g1["elements"],
                  "free_pt_above_notes": g1["free_pt_above_notes"]})
    c.showPage()

    # ---------------------------------------------------------------- page 2: findings in words, notes, Disclosures
    ns2 = SP.NoteSeq(t)
    for n in C.NOTES_P2:
        ns2.cite(F(n))
    disclosures = {k: F(x) for k, x in C.DISCLOSURES.items()}
    if "Samsung" in json.dumps(disclosures):
        raise SystemExit("the employer is named only in the paper's Declarations")
    marks2 = [SP.marker(t, i) for i in range(1, len(ns2.notes) + 1)]
    secs = [(h, [F(p) for p in ps]) for h, ps in C.SECTIONS]
    # note markers: data note on the first section heading, OSF note on "How the result was reached"
    secs[0] = (secs[0][0] + marks2[0], secs[0][1])
    hi = [h for h, _ in secs].index("How the result was reached")  # OSF note
    secs[hi] = (secs[hi][0] + marks2[1], secs[hi][1])
    # left column: what we found; right column: how firm it is, what it means, how the result was reached
    g2 = L.brief_page(c, t, kind="text", label=C.RUNNING_LABEL, page_no=2, kicker=C.KICKER_P2, sections=secs,
                      split=1, code=code,
                      foot=lambda: SP.foot_blocks(c, t, notes=ns2.notes, source_line=C.SOURCE_LINE,
                                                  disclosures=disclosures))
    pages.append({"page": 2, "words": g2["words"], "elements": [], "free_pt_above_notes": g2["free_pt_above_notes"]})
    c.showPage()
    c.save()

    output.parent.mkdir(parents=True, exist_ok=True)
    L.overlay_charts(base_pdf, slots, output)
    os.unlink(base_pdf)

    # ---------------------------------------------------------------- checks
    from pypdf import PdfReader
    if any("Samsung" in (pg.extract_text() or "") for pg in PdfReader(str(output)).pages) \
            or "Samsung" in json.dumps({k: getattr(C, k) for k in dir(C) if k.isupper()}):
        output.unlink()
        raise SystemExit("the employer is named only in the paper's Declarations; the brief must not name it")
    pf = RC.preflight(output, code, C.TITLE, t.catalogue, t.website)
    sizes = SP.check_pdf_min_size(output)
    disc = SP.check_disclosures(output, t)
    notes_ok = SP.check_notes_same_page(output, [(C.SOURCE_LINE[:60], C.SOURCE_LINE[:60])])
    for p in pages:
        chk = L.check_page_budget(t, p["words"], p["elements"])
        p.update(budget=chk["budget"], ok=chk["ok"])
    digits = digit_audit(output, v)
    prov = BV.write_provenance(v, {"report_code": code, "pdf": str(output.relative_to(ROOT)),
                                   "keys_used_in_text": sorted(F.used),
                                   "digit_audit": digits})
    return {"output": str(output), "pages": pages, "preflight": pf, "min_size": sizes, "disclosures": disc,
            "notes": notes_ok, "digits": digits, "provenance": str(prov), "unused": sorted(set(v.vals) - F.used)}


# Digit groups that are not results: identifiers, model names, dates, page numbers, chart axis ticks, the code.
NON_RESULT = {
    "code": r"TS-BR-v0\.46-r[12]", "tag": r"v0\.46-stage1-ipa", "folders": r"v46-stage1-lock|v46-stage2",
    "files": r"osf/v46/stage2/stage2_numbers_v0_46\.json|osf/v46|stage2_numbers_v0_46", "versions": r"v\d+\.\d+",
    "osf": r"ec6wh", "pct": r"\b90%", "models": r"Fable 5\.2|GPT-6\.2|Gemini 4", "years": r"\b20(?:25|26)\b",
    "dates": r"November 27|November 28", "tier": r"tier 2/3", "entries": r"Entry 10", "study": r"#76",
}


def digit_audit(pdf, v) -> dict:
    """Every digit group in the PDF text is a provenance value, a chart axis tick, a page number or note marker, or
    one of the NON_RESULT tokens. Raises on anything else. Returns counts per kind of match."""
    from pypdf import PdfReader
    src_vals = set(v.vals.values())
    ticks = {"0.50", "0.60", "0.70", "0.80", "0.90", "1.00"}
    found, unknown, kinds, nonres = [], [], {}, {}
    for pno, page in enumerate(PdfReader(str(pdf)).pages, 1):
        text = re.sub(r"\s+", " ", page.extract_text())
        text = re.sub(r"(?<![\d.])(\d\.) (\d)", r"\1\2", text)  # pypdf splits some chart labels ("0. 149")
        text = re.sub(r"(?<![\d.])([1-3])\.(\d\.\d+)", r"\1. \2", text)  # a note marker before a big number
        for name, pat in NON_RESULT.items():
            nonres[name] = nonres.get(name, 0) + len(re.findall(pat, text, flags=re.I))
            text = re.sub(pat, " ", text, flags=re.I)
        for m in re.finditer(r"[−-]?\d+(?:[.,]\d+)*%?", text):
            tok = m.group(0).rstrip(".,")
            if tok in src_vals or tok.lstrip("−-") in src_vals or "+" + tok in src_vals or "$" + tok in src_vals \
                    or "US$" + tok in src_vals:
                kind = "provenance value"
            elif tok in ticks:
                kind = "chart axis tick"
            elif tok == str(pno) or tok in {"1", "2", "3"}:
                kind = "page number or note marker"
            else:
                kind = None
            if kind:
                found.append((pno, tok))
                kinds[kind] = kinds.get(kind, 0) + 1
            else:
                unknown.append((pno, tok))
    if unknown:
        raise SystemExit(f"digit groups without a source: {unknown}")
    return {"checked": len(found), "unknown": unknown, "by_kind": kinds, "non_result_tokens_removed": nonres}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--code", default="TS-BR-v0.46-r2")
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    a = ap.parse_args()
    out = a.out_dir / RC.file_name(a.code, C.TITLE)
    res = build(out, a.code)
    for p in res["pages"]:
        print(f"p{p['page']} words={p['words']} budget={p['budget']} {'ok' if p['ok'] else 'OVER'} "
              f"free above notes={p['free_pt_above_notes']} pt")
    print("pre-flight:", "PASS" if res["preflight"]["ok"] else "FAIL", res["preflight"]["problems"] or "",
          res["preflight"]["sha256"])
    print("min text size:", res["min_size"], "| disclosures:", res["disclosures"], "| digits checked:",
          res["digits"]["checked"])
    print("values not printed:", res["unused"])
    print("wrote", res["output"])


if __name__ == "__main__":
    main()
