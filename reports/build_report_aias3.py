#!/usr/bin/env python3
"""
AIAS 3.0 (Coverage) release report (Tier 1, report design system v2), managerial register (P1-P5).

Forked from reports/build_report_aias6_preview.py (branch preview-6.0-draft, itself a fork of build_report_v44_r1.py):
same layout module (reports/ts_layout.py: C2 cover, at a glance, contents, intro, Indigo section openers, one finding
page per finding with its chart, scored table, limitations with the small-print Disclosures block, closing page with
colophon and Indigo band), same two-pass chart overlay, same pre-flight (report_code.preflight,
small_print.check_pdf_min_size, word budgets). What changes:
  - Text: reports/aias3_release_report_content.py, filled by papers/aias_3_0/tokens_aias3.py from the values file
    (values_aias3.py reads the release outputs; the paper reads the same values, so both print one outcome in the
    same words). Items with "requires" are kept only when the values file's flags hold.
  - Charts: scripts/build_charts_aias3.py (one per finding).
  - PRELOCK mode (now, before the data lock): placeholders left for inputs that do not exist yet are printed as
    [[P:KEY]]; the cover is the AI image "Curved slats" (Nov 29, 2026); the report code is the
    catalogue's next code for the study (TS-SY-AIAS3.0-r1 unless --code), provisional; every page is stamped
    "DRAFT BEFORE THE DATA LOCK: NOT PUBLIC"; the output folder must be outside the repository.
  - FINAL mode (after the data lock): every placeholder filled or refused; --cover-photo optional (default: the AI image "Curved slats").

  AIAS_ROOT=$PWD ~/aias/venv/bin/python reports/build_report_aias3.py --mode prelock --out-dir DIR
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
import importlib.util
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AIAS_ROOT") or SCRIPT_DIR.parent).resolve()
sys.path.insert(0, str(SCRIPT_DIR))
sys.path.insert(0, str(ROOT / "papers/aias_3_0"))
sys.path.insert(0, str(ROOT / "scripts"))

import report_code as RCODE  # noqa: E402
import small_print as SP  # noqa: E402
import ts_layout as L  # noqa: E402
import tokens_aias3 as T  # noqa: E402
import watermark_v112 as WM  # noqa: E402
from reportlab.pdfgen.canvas import Canvas  # noqa: E402

_spec = importlib.util.spec_from_file_location("aias3_report_content",
                                               ROOT / "reports" / "aias3_release_report_content.py")
C = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(C)

REPORT_ID = "AIAS 3.0 release"
# Cover (Pablo, Sun Nov 29, 2026, 1:14 pm, "ai set"): the AI image "Curved slats" (photo library v2 id
# AIAS-3.0-curved-slats, manifest G-AIAS-3.0-curved-slats), through pool_photo() and cover_c2() (C2 treatment).
# Credit in the colophon per photography.credit_rule. The usage record entry is added with the real build.
COVER_PHOTO = "AIAS-3.0-curved-slats"
AI_CREDIT = "Cover image generated with AI; art direction by Third System"
KICKER = "AIAS™ 3.0 · The Coverage release"
CITATION_WHERE = "osf.io/ec6wh (folder aias_3_0); thirdsystem.ai"
PDF_SUBJECT = "Independent measurement for the AI mediation layer."
STAMP_PRELOCK = "DRAFT BEFORE THE DATA LOCK: NOT PUBLIC"
STAMP_SYNTHETIC = "SYNTHETIC TEST — NOT RESULTS"
NUMBER_WORDS = ["", "One", "Two", "Three", "Four", "Five", "Six"]
STUDY = "AIAS3.0"


class BuildError(SystemExit):
    pass


def placeholder_cover(w_px=3072, h_px=2048) -> str:
    from PIL import Image
    fd, p = tempfile.mkstemp(suffix=".jpg", prefix="aias3_cover_")
    os.close(fd)
    Image.new("RGB", (w_px, h_px), (196, 192, 186)).save(p, quality=90)
    return p


def fill_all(mode, values):
    used: set = set()
    F = {name: T.fill_content(getattr(C, name), mode, values, used)
         for name in ("DECK", "STANDFIRST", "GLANCE_NUMBERS", "MEASURED", "SUMMARY", "INTRO_LEAD", "INTRO",
                      "MEASURED_HEAD", "MEASURED_PARAS", "CHARTS", "FINDINGS", "SCORED_HEAD", "SCORED_INTRO",
                      "SCORED_ROWS", "LIMITS_HEAD", "LIMITS", "NEXT_HEAD", "NEXT", "DISCLOSURES", "CLOSING_STATEMENT")}
    # markdown escapes in values shared with the paper; Akkurat Pro has no Greek rho, so the managerial text says it
    unesc = lambda s: s.replace("\\*", "*").replace("ρ = ", "rank correlation ").replace("ρ", "rank correlation")  # noqa: E731,E501
    F["FINDINGS"] = [{"title": f["title"], "chart": f["chart"], "caption": unesc(f["caption"]),
                      "body": [unesc(b) for b in f["body"]]} for f in F["FINDINGS"]]
    if len(F["STANDFIRST"]) != 1 or len(F["CLOSING_STATEMENT"]) != 1:
        raise BuildError("standfirst and closing statement: exactly one each")
    F["STANDFIRST"] = unesc(F["STANDFIRST"][0])
    F["CLOSING_STATEMENT"] = unesc(F["CLOSING_STATEMENT"][0])
    F["SUMMARY"] = [unesc(s) for s in F["SUMMARY"]]
    F["LIMITS"] = [unesc(s) for s in F["LIMITS"]]
    F["SCORED_ROWS"] = [r["row"] if isinstance(r, dict) else r for r in F["SCORED_ROWS"]]
    return F, used


def build(mode: str, values_path: Path | None, charts: Path, out_dir: Path, code: str | None = None,
          cover_photo: str | None = None, synthetic: bool = False) -> dict:
    out_dir = Path(out_dir).resolve()
    prelock = mode == "prelock"
    if (prelock or synthetic) and str(out_dir).startswith(str(ROOT)):
        raise BuildError(f"REFUSED: a pre-lock or synthetic report is written outside the repository ({out_dir})")
    values = T.load_values(values_path or (T.PRELOCK_DEFAULT if prelock else T.VALUES_DEFAULT))
    if values["synthetic"] and not (synthetic and mode == "final"):
        raise BuildError("REFUSED: synthetic values file (only a --synthetic final rehearsal reads one)")
    if synthetic and not values["synthetic"]:
        raise BuildError("REFUSED: --synthetic given but the values file is not marked synthetic")
    cover_photo = cover_photo or COVER_PHOTO               # Nov 29, 2026, 1:14 pm: the AI image, set at scaffolding
    if values["values"].get("CLASS") == "C":
        raise BuildError("REFUSED: class C has no report; drafting pauses (pre-registration section 6.2)")
    F, used = fill_all(mode, values)

    t = L.Tokens(ROOT)
    L.register_fonts()
    SP.preflight_styles(t)
    code = code or (values["values"].get("REPORT_CODE") or RCODE.make_code(
        "SY", STUDY, RCODE.next_revision(STUDY, t.catalogue, "SY")))
    RCODE.check_code(code, t.catalogue)
    name = RCODE.file_name(code, C.TITLE)
    used_by = L.photo_in_use(t, cover_photo, exclude_report=REPORT_ID)
    if used_by:
        raise BuildError(f"cover photo {cover_photo} already used by {used_by}")
    photo = L.pool_photo(t, cover_photo, cover="C2")
    label = ("DRAFT · " if prelock else "") + KICKER
    year = "2026"

    findings = F["FINDINGS"]
    nf = len(findings)
    plan = ["cover", "glance", "contents", "intro", "part1"] + [f"f{i}" for i in range(1, nf + 1)] + \
           ["scored", "part2", "limits", "closing"]
    pno = {k: i + 1 for i, k in enumerate(plan)}
    part1_title = f"{NUMBER_WORDS[nf]} result{'s' if nf != 1 else ''}"

    work = Path(tempfile.mkdtemp(prefix="aias3_report_"))
    base_pdf = work / "base.pdf"
    built = work / name
    c = Canvas(str(base_pdf), pagesize=(t.page_w, t.page_h))
    c.setTitle(("DRAFT — " if prelock else "") + f"{C.TITLE} — AIAS 3.0")
    c.setAuthor("Pablo Ulpiano González Castro")
    c.setSubject(RCODE.pdf_subject(code, PDF_SUBJECT))
    c.setKeywords(RCODE.pdf_keywords(code, "Third System", "AIAS 3.0", t.website))
    slots: list = []
    pages: list[dict] = []

    def done(kind, elements=(), words=None, note=""):
        pages.append({"page": len(pages) + 1, "kind": kind, "elements": list(elements), "words": words, "note": note})
        c.showPage()

    L.cover_c2(c, t, photo_path=photo, kicker=label, title=C.TITLE, deck=F["DECK"],
               byline="Pablo Ulpiano González Castro · thirdsystem.ai", code=code)
    done("cover C2", note=f"photo {cover_photo}")

    g = L.at_a_glance(c, t, label=label, page_no=pno["glance"], standfirst=F["STANDFIRST"],
                      numbers=[dict(n, icon=None) for n in F["GLANCE_NUMBERS"]], measured=F["MEASURED"],
                      summary=F["SUMMARY"], measured_heading=C.MEASURED_HEAD.upper(), icons=False)
    done("at a glance", ("number_row",), sum(g["words"].values()))

    rows = [{"kind": "entry", "label": "", "title": "At a glance", "page": pno["glance"]},
            {"kind": "entry", "label": "", "title": "Introduction", "page": pno["intro"]},
            {"kind": "part", "label": "PART 1", "title": part1_title, "page": pno["part1"]}]
    for i, fi in enumerate(findings, start=1):
        if len(fi["title"]) >= 58:
            raise BuildError(f"finding title too long for the contents: {fi['title']}")
        rows.append({"kind": "entry", "label": f"{i:02d}", "title": fi["title"], "page": pno[f"f{i}"]})
    rows += [{"kind": "entry", "label": "", "title": F["SCORED_HEAD"], "page": pno["scored"]},
             {"kind": "part", "label": "PART 2", "title": "Limits and what's next", "page": pno["part2"]},
             {"kind": "entry", "label": "", "title": "Limitations · What's next · Disclosures", "page": pno["limits"]},
             {"kind": "entry", "label": "", "title": "About Third System", "page": pno["closing"]}]
    L.contents_page(c, t, label=label, page_no=pno["contents"], rows=rows)
    done("contents")

    def intro_flow():
        fl = [L.paragraph(t, p, "body", space_after=6.5) for p in F["INTRO"]]
        fl.append(L.paragraph(t, F["MEASURED_HEAD"], "subheading", space_after=4, space_before=8))
        fl += [L.paragraph(t, p, "body", space_after=6.5) for p in F["MEASURED_PARAS"]]
        return fl
    g = L.text_page(c, t, label=label, page_no=pno["intro"], kicker="INTRODUCTION", lead=F["INTRO_LEAD"],
                    sections=[{"rule": True, "flowables": intro_flow, "paras": [], "columns": 2}])
    done("intro", ("section_opener",), g["words"])

    L.section_opener(c, t, part=1, title=part1_title, part_label="PART 1")
    done("section opener")

    for i, fi in enumerate(findings, start=1):
        chart = Path(charts) / fi["chart"]
        if not chart.is_file():
            raise BuildError(f"missing chart {chart}")
        g = L.finding_page(c, t, label=label, page_no=pno[f"f{i}"], page_index=pno[f"f{i}"] - 1, number=i,
                           kicker=f"FINDING {i:02d}", headline=fi["title"], chart_path=chart, caption=fi["caption"],
                           body=fi["body"], slots=slots)
        el = L.chart_element(t, g["chart"]["w"], g["chart"]["h"])
        done(f"finding {i:02d}", ("section_opener", el), g["words"]["head"] + g["words"]["body"])

    tbl = lambda: [L.table_flowable(t, ["<b>#</b>", "<b>What we tested</b>", "<b>Outcome</b>"],  # noqa: E731
                                    F["SCORED_ROWS"], [36, 250, 254])]
    L.text_page(c, t, label=label, page_no=pno["scored"],
                sections=[{"heading": F["SCORED_HEAD"], "paras": [], "columns": 1,
                           "flowables": lambda: [L.paragraph(t, F["SCORED_INTRO"], "body", space_after=10)] + tbl()}])
    done("scored table")

    L.section_opener(c, t, part=2, title="Limits and what's next", part_label="PART 2")
    done("section opener")

    L.running_chrome(c, t, label, pno["limits"])
    tp = t.pages["text_page"]
    fb = SP.foot_blocks(c, t, disclosures=F["DISCLOSURES"])
    bottom = fb["body_bottom"]
    y = t.y(tp["heading_top_from_top_pt"])
    colw = (t.content_w - tp["gutter_pt"]) / 2
    xs = [t.margin, t.margin + colw + tp["gutter_pt"]]
    for head, paras in ((F["LIMITS_HEAD"], F["LIMITS"]), (F["NEXT_HEAD"], F["NEXT"])):
        y = L._block(c, lambda h=head: [L._para(t, h, t.style("finding_headline"))], t.margin, y, t.content_w,
                     bottom, "heading", runt=True) - 12
        res = L._columns(c, lambda ps=paras: L._body_paras(t, ps), y, bottom, xs, colw, head)
        y = res["bottom"] - 22
    done("limitations, what's next, disclosures")

    cp = L.colophon_paragraphs(t)
    CLOSING = t.pages["closing_page"]
    gap = CLOSING["colophon_block_gap_pt"]
    cite = RCODE.cite(f"González Castro, P. U. ({year}).", f"{C.TITLE}: AIAS 3.0, the Coverage release", code,
                      CITATION_WHERE)
    about = ("Third System is an independent research entity that measures how AI answers represent brands. It does "
             "not accept compensation contingent on improving a brand's AI Availability Score or securing favorable "
             "AI recommendations.")
    tag = T.resolve("P", "PREREG_TAG", mode, values)
    meth = (f"Pre-registered release, locked at git tag {tag} and deposited on OSF before any of its statistics "
            "existed. Every result number and outcome word in this report is read from the release scorer's outputs "
            "and the locked study files, through the same values as the academic paper, which gives every test in "
            "full.")
    data = ("Plan, scorer, outputs and deviations record: OSF ec6wh, folder aias_3_0; the brand-level profile (one row "
            "per brand, the three scores side by side) is deposited there. Code: github.com/thirdsystem-aias/aias.")
    left = lambda: [cp("About Third System", "head"), cp(about, after=gap), cp("Authored by", "head"),  # noqa: E731
                    cp("Pablo Ulpiano González Castro"),
                    cp("School of Visual Arts, MPS Branding Program, New York (primary academic affiliation)"),
                    cp("Citation", "head", before=gap - CLOSING["colophon_space_after_pt"]), cp(cite, after=0)]
    credit = AI_CREDIT
    right = lambda: [cp("Methodology", "head"), cp(meth, after=gap), cp("Underlying data", "head"),  # noqa: E731
                     cp(data), cp(credit, before=gap - CLOSING["colophon_space_after_pt"]),
                     cp("<b>Inquiries:</b> hello@thirdsystem.ai", after=0)]
    L.closing_page(c, t, label=label, page_no=pno["closing"], statement=F["CLOSING_STATEMENT"], left=left,
                   right=right, code=code)
    done("closing")

    c.save()
    L.overlay_charts(str(base_pdf), slots, built)
    pf = RCODE.preflight(built, code, C.TITLE, t.catalogue, t.website)
    sizes = SP.check_pdf_min_size(built)
    budget = []
    for p in pages:
        if p["words"] is None:
            budget.append({**p, "budget": None, "ok": True})
            continue
        chk = L.check_page_budget(t, p["words"], p["elements"])
        budget.append({**p, "budget": chk["budget"], "ok": chk["ok"]})
    out_dir.mkdir(parents=True, exist_ok=True)
    final = out_dir / (("DRAFT_" if prelock else "SYNTHETIC_" if synthetic else "") + name)
    if prelock or synthetic:
        # never unlink `photo`: since the cover is set to the library image (Nov 29, 1:14 pm), pool_photo() returns the
        # photo library's own print file, and the unlink inherited from the Preview fork (where it removed a
        # placeholder temp file) deleted selected/print/AIAS-3.0-curved-slats.png on every pre-lock build
        WM.stamp(built, final, STAMP_PRELOCK if prelock else STAMP_SYNTHETIC)
    else:
        built.replace(final)
    for p in work.iterdir():
        p.unlink()
    work.rmdir()
    left_keys = sorted(k for kind, k in used if kind == "P" and not values["values"].get(k))
    return {"output": str(final), "pages": len(pages), "plan": plan, "budget": budget, "preflight": pf,
            "min_size": sizes, "value_keys": sorted(f"{a}:{b}" for a, b in used), "pending_shown": left_keys,
            "code": code}


def main(argv=None):
    ap = argparse.ArgumentParser(description="AIAS 3.0 release report")
    ap.add_argument("--mode", choices=("prelock", "final"), required=True)
    ap.add_argument("--values", type=Path, default=None)
    ap.add_argument("--charts", type=Path, default=ROOT / "reports/figs/aias3/report")
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--code", default=None)
    ap.add_argument("--cover-photo", default=None)
    ap.add_argument("--synthetic", action="store_true", help="final rehearsal on a synthetic values file (stamped)")
    a = ap.parse_args(argv)
    res = build(a.mode, a.values, a.charts, a.out_dir, a.code, a.cover_photo, a.synthetic)
    for b in res["budget"]:
        print(f"p{b['page']:>2} {b['kind']:<40} words={b['words']!s:>4} budget={b['budget']!s:>4} "
              f"{'' if b['ok'] else 'OVER'}")
    print("pre-flight:", "PASS" if res["preflight"]["ok"] else "FAIL", res["preflight"]["problems"] or "")
    print("min text size:", res["min_size"])
    print("code:", res["code"], "| pending shown:", ", ".join(res["pending_shown"]) or "none")
    out = Path(res["output"])
    (out.parent / (out.stem + "_build.json")).write_text(json.dumps({k: v for k, v in res.items()
                                                                     if k != "budget"}, indent=1) + "\n")
    print("wrote", res["output"], res["pages"], "pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
