#!/usr/bin/env python3
"""
t5 stability brief (AIAS™ v0.45, programme study #59), report code TS-BR-v0.45-r1 (Tier 3 brief).
Adapted from reports/build_brief_v0_46.py (branch brief-v0-46-r2: same layout, checks and digit audit); only the
study inputs and the outcome switch differ.

2 pages, report design system v2, ts_layout.brief_page(): page 1 title block, standfirst, three numbers, one chart;
page 2 findings in words, notes, Disclosures, the report code. Managerial register, no hypothesis labels or verdict
words. The text variant is picked from the verdicts by the same cases as papers/v0_45/fill_paper_v0_45.py; every
number is read by code from osf/v45/v45_verdicts.json (and the S-Q comparison), and after the build every digit
group in the PDF's text is matched to a value in the provenance or to a listed non-result token.

  AIAS_ROOT=$PWD python3 reports/build_brief_v0_45.py [--verdicts F] [--sq-dir D] [--chart PDF] [--out-dir DIR]
  --synthetic: synthetic verdicts only; stamps every page "SYNTHETIC REHEARSAL - NOT RESULTS" and writes the PDF
  under a SYNTHETIC_ file name (never registered, never deposited).
"""
from __future__ import annotations

import argparse
import ast
import json
import os
import re
import sys
import tempfile
from datetime import datetime
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AIAS_ROOT") or SCRIPT_DIR.parent).resolve()
os.environ["AIAS_ROOT"] = str(ROOT)
sys.path.insert(0, str(SCRIPT_DIR))
sys.path.insert(0, str(ROOT / "scripts"))

import brief_v0_45_content as C  # noqa: E402
import report_code as RC  # noqa: E402
import small_print as SP  # noqa: E402
import ts_layout as L  # noqa: E402
from reportlab.pdfgen.canvas import Canvas  # noqa: E402

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]
PDF_SUBJECT = "Brief: three-week retest of AI brand Presence on the newest flagship models (AIAS v0.45, study #59)."
SCORER = ROOT / "osf/v45/scripts/score_v0_45.py"
PROBES = ROOT / "osf/v45/prereg/probes_v0_45.jsonl"


def consts():
    out = {}
    for node in ast.parse(SCORER.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Tuple):
            try:
                vals = ast.literal_eval(node.value)
            except Exception:
                continue
            for e, x in zip(node.targets[0].elts, vals):
                out[e.id] = x
    return out


class Vals:
    def __init__(self):
        self.vals, self.prov = {}, {}

    def put(self, k, s, src):
        self.vals[k] = s
        self.prov[k] = {"printed": s, "source": src}


def load(verdicts: Path, sq_dir: Path):
    d = json.loads(verdicts.read_text(encoding="utf-8"))
    sq = json.loads((sq_dir / "comparison_SQ.json").read_text(encoding="utf-8"))
    H = d["verdicts"]
    hp, hd, hc, hs = H["H_Stab_Presence"], H["H_Stab_Drift"], H["H_Stab_Consistency"], H["H_Stab_Search_Presence"]
    v = Vals()
    k = consts()
    f2 = lambda x: f"{x:.2f}".replace("-0.00", "0.00")
    v.put("BAR", f2(k["STAB_CONF"]), "score_v0_45.py STAB_CONF")
    v.put("FALS", f2(k["STAB_FALS"]), "score_v0_45.py STAB_FALS")
    v.put("ONE", "1", "constant: a correlation of 1")
    v.put("QUESTIONS", str(sum(1 for l in PROBES.read_text(encoding="utf-8").splitlines() if l.strip())),
          "osf/v45/prereg/probes_v0_45.jsonl line count")
    mc = d["manipulation_checks_t5"]
    v.put("CALLS", f"{mc['MC_Complete']['expected']:,}", "MC_Complete/expected")
    v.put("ANSWERED", f"{mc['MC_Complete']['answered']:,}", "MC_Complete/answered")
    first = datetime.fromisoformat(mc["MC_Window"]["first_call_utc"])
    v.put("T5_FIRST", first.strftime("%B %-d, %Y"), "MC_Window/first_call_utc")
    v.put("MONTH", first.strftime("%B %Y"), "MC_Window/first_call_utc")
    n_a = sum(1 for l in PROBES.read_text(encoding="utf-8").splitlines() if l.strip() and json.loads(l).get("phase") == "A")
    v.put("BRANDS", str(n_a), "osf/v45/prereg/probes_v0_45.jsonl Phase A line count (one brand question per brand)")
    for key, h, path in (("PRES_RHO", hp, "rho"), ("S_RHO", hs, "rho"), ("PHI_RHO", hc, "rho"), ("DRIFT_SR", hd, "SR")):
        x = h.get(path)
        v.put(key, f2(x) if isinstance(x, (int, float)) and x == x else "n/a", f"verdicts/{key}")
    v.put("PHI_N", str(hc.get("n", "")), "H_Stab_Consistency/n")
    pm = [x["rho"] for x in (hp.get("per_model") or {}).values() if x.get("rho") == x.get("rho")]
    v.put("MODEL_MIN", f2(min(pm)) if pm else "n/a", "H_Stab_Presence/per_model min")
    v.put("MODEL_MAX", f2(max(pm)) if pm else "n/a", "H_Stab_Presence/per_model max")
    fl = d["descriptives"]["floor_persistence"].get("S0") or {}
    v.put("FLOOR_BELOW", str(fl.get("below_t4", "n/a")), "floor_persistence/S0/below_t4")
    sh = fl.get("share_still_below")
    v.put("FLOOR_STILL", f"{100 * sh:.0f}%" if sh is not None else "n/a", "floor_persistence/S0/share_still_below")
    n_diff = sum(1 for t in sq["tests"] if not t["same_verdict"])
    words = {1: "one result's label", 2: "two results' labels", 3: "three results' labels", 4: "four results' labels"}
    v.put("SQ_WORD", "left every result as it was" if sq["all_verdicts_same"] else
          f"changed {words.get(n_diff, 'some results' + chr(39) + ' labels')}, which the paper reports",
          "comparison_SQ.json tests/same_verdict")
    v.put("UNDET_REASON", "Fewer than two of the three models answered enough questions at both times."
          if hp["verdict"] == "UNDETERMINED" else "", "H_Stab_Presence/reason")
    sys.path.insert(0, str(ROOT / "papers/v0_45"))
    import fill_paper_v0_45 as FP
    dropped = sorted({x.split("|")[0] for w in ("t4", "t5") for x in d["models_excluded"][w] if x.endswith("|S0")},
                     key=MODELS.index)
    names = [FP.MNAME[m] for m in dropped]
    v.put("DROPPED", " and ".join(names), "models_excluded (search off)")
    v.put("DROPPED_VERB", "are" if len(names) > 1 else "is", "models_excluded (search off)")
    head = FP.headline(hp["verdict"], hd["verdict"])
    # same guard as the paper's fill: the PARTIAL text says the order fell short of the bar
    if (hp["verdict"] == "PARTIAL" and isinstance(hp.get("rho"), (int, float)) and hp["rho"] >= k["STAB_CONF"]
            and isinstance(hp.get("p_perm"), (int, float)) and hp["p_perm"] >= 0.05):
        raise SystemExit("Presence PARTIAL with rho >= the bar and p >= .05: the PARTIAL text doesn't fit; write it by hand")
    # drift PARTIAL with p >= .05: the no-drift rule was not cleared, but no movement was detected (prereg 2.4)
    text_head = head
    if head == "HOLD_MOVED" and hd["verdict"] == "PARTIAL" and hd.get("p_exact", 0) >= 0.05:
        text_head = "HOLD_MOVED_OPEN"
    # the drift tile reads the ratio only when the test could (not when it is UNDETERMINED)
    if hd["verdict"] == "UNDETERMINED":
        noise = not hd.get("reason") and isinstance(hd.get("within"), (int, float)) and hd["within"] < 0.30
        v.put("DRIFT_TILE", "n/a", "H_Stab_Drift UNDETERMINED: ratio not shown")
        v.put("DRIFT_TILE_SOURCE", C.DRIFT_TILE_SOURCE["NOISE" if noise else "OTHER"], "H_Stab_Drift/within, reason")
    else:
        v.put("DRIFT_TILE", v.vals["DRIFT_SR"], "verdicts/DRIFT_SR")
        v.put("DRIFT_TILE_SOURCE", C.DRIFT_TILE_SOURCE["READ"].replace("{ONE}", v.vals["ONE"]), "text")
    pmc = mc["MC_Complete"].get("per_model_condition") or {}
    s1_not_sent = sum(max(0, x.get("expected", 0) - x.get("calls", 0)) for kk, x in pmc.items() if kk.endswith("|S1"))
    phi = hc["verdict"] if hc["verdict"] != "UNDETERMINED" else "UNDET"
    s_case = hs["verdict"] if not (hs["verdict"] == "UNDETERMINED" and s1_not_sent) else "NOT_SENT"
    return d, v, text_head, phi, s_case


def fill(text, vals, used, notes=None):
    def rep(m):
        key = m.group(1)
        if re.fullmatch(r"N\d+", key):
            return notes[int(key[1:]) - 1] if notes else ""
        used.add(key)
        return vals[key]
    return re.sub(r"\{([A-Za-z0-9_]+)\}", rep, text)


NON_RESULT = {"code": r"TS-BR-v0\.45-r1", "tag": r"v0\.45-prereg-r1", "versions": r"v\d+\.\d+", "osf": r"ec6wh",
              "models": r"Fable 5\.2|GPT-6|Gemini 4", "years": r"\b20(?:26|27)\b", "t4date": r"November 11",
              "tier": r"tier 2/3", "study": r"#59", "file": r"v45_verdicts", "folder": r"\bv45\b"}


def digit_audit(pdf, vals):
    from pypdf import PdfReader
    src = set(vals.values())
    ticks = {"0.0", "0.2", "0.4", "0.6", "0.8", "1.0"}
    unknown, n = [], 0
    for pno, page in enumerate(PdfReader(str(pdf)).pages, 1):
        text = re.sub(r"\s+", " ", page.extract_text() or "")
        for name, pat in NON_RESULT.items():
            text = re.sub(pat, " ", text, flags=re.I)
        for m in re.finditer(r"[−-]?\d+(?:[.,]\d+)*%?", text):
            tok = m.group(0).rstrip(".,")
            if tok in src or tok in ticks or tok in {str(pno), "1", "2", "3", "4"}:
                n += 1
            else:
                unknown.append((pno, tok))
    return {"checked": n, "unknown": unknown}


def build(out_dir: Path, code: str, verdicts: Path, sq_dir: Path, chart: Path, synthetic: bool) -> dict:
    d, v, head, phi, s_case = load(verdicts, sq_dir)
    if bool(d.get("synthetic")) != synthetic:
        raise SystemExit("synthetic verdicts need --synthetic, and real verdicts must not get it")
    used = set()
    t = L.Tokens(ROOT)
    L.register_fonts()
    SP.preflight_styles(t)
    RC.check_code(code, t.catalogue)
    title = C.TITLES[head]
    name = RC.file_name(code, title)
    output = out_dir / (("SYNTHETIC_" + name) if synthetic else name)
    fd, base_pdf = tempfile.mkstemp(suffix=".pdf", prefix="brief_v0_45_base_")
    os.close(fd)
    c = Canvas(base_pdf, pagesize=(t.page_w, t.page_h))
    c.setTitle(f"{title} — AIAS™ v0.45")
    c.setAuthor("Pablo Ulpiano González Castro")
    c.setSubject(RC.pdf_subject(code, PDF_SUBJECT))
    c.setKeywords(RC.pdf_keywords(code, "Third System", "AIAS v0.45", "t5 stability", t.website))
    label = fill(C.RUNNING_LABEL, v.vals, used)
    # page 1
    ns1 = SP.NoteSeq(t)
    marks = [ns1.cite(fill(n, v.vals, used)) for n in C.NOTES_P1]
    standfirst = fill(C.STANDFIRST[head], v.vals, used, marks)
    numbers = [{k: fill(x, v.vals, used) for k, x in n.items()} for n in C.NUMBERS]
    g1 = L.brief_page(c, t, kind="front", label=label, page_no=1, kicker=C.KICKER, title=title,
                      standfirst=standfirst, numbers=numbers, chart=chart, pointer=SP.disclosure_pointer(2),
                      foot=lambda: SP.foot_blocks(c, t, notes=ns1.notes))
    slots = [g1["slot"]]
    pages = [{"page": 1, "words": g1["words"], "elements": g1["elements"], "free": g1["free_pt_above_notes"]}]
    c.showPage()
    # page 2
    ns2 = SP.NoteSeq(t)
    for n in C.NOTES_P2:
        ns2.cite(fill(n, v.vals, used))
    found = [C.FOUND[head] + (C.FOUND_REDUCED if v.vals["DROPPED"] and head != "UNDET" else "")]
    found.append({"UNDETERMINED": C.FOUND_SEARCH_UNDET, "NOT_SENT": C.FOUND_SEARCH_NOT_SENT}.get(s_case, C.FOUND_SEARCH))
    found.append(C.FOUND_PHI[phi])
    secs = [("What we found", [fill(p, v.vals, used) for p in found]),
            ("What it means for brands", [fill(C.MEANS[head], v.vals, used)]),
            ("How the result was reached", [fill(C.HOW, v.vals, used)])]
    m2 = [SP.marker(t, i) for i in range(1, len(ns2.notes) + 1)]
    secs[0] = (secs[0][0] + m2[0], secs[0][1])
    secs[2] = (secs[2][0] + m2[1], secs[2][1])
    disclosures = {k: fill(x, v.vals, used) for k, x in C.DISCLOSURES.items()}
    g2 = L.brief_page(c, t, kind="text", label=label, page_no=2, kicker=C.KICKER_P2, sections=secs, split=1, code=code,
                      foot=lambda: SP.foot_blocks(c, t, notes=ns2.notes, source_line=C.SOURCE_LINE,
                                                  disclosures=disclosures))
    pages.append({"page": 2, "words": g2["words"], "elements": [], "free": g2["free_pt_above_notes"]})
    c.showPage()
    c.save()
    out_dir.mkdir(parents=True, exist_ok=True)
    L.overlay_charts(base_pdf, slots, output)
    os.unlink(base_pdf)
    from pypdf import PdfReader
    if any("Samsung" in (pg.extract_text() or "") for pg in PdfReader(str(output)).pages):
        output.unlink()
        raise SystemExit("the employer is named only in the paper's Declarations")
    if synthetic:
        import watermark_v42
        watermark_v42.stamp(output, output, "SYNTHETIC REHEARSAL - NOT RESULTS")
    disc = SP.check_disclosures(output, t)
    for p in pages:
        chk = L.check_page_budget(t, p["words"], p["elements"])
        p.update(budget=chk["budget"], ok=chk["ok"])
    audit = digit_audit(output, v.vals)
    prov = output.with_suffix(".provenance.json")
    prov.write_text(json.dumps({"synthetic": synthetic, "code": code, "headline_case": head, "values": v.prov,
                                "keys_used": sorted(used), "digit_audit": audit,
                                "verdicts": str(verdicts)}, indent=1, ensure_ascii=False), encoding="utf-8")
    return {"output": str(output), "pages": pages, "disclosures": disc, "digits": audit, "case": head}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--code", default="TS-BR-v0.45-r1")
    ap.add_argument("--verdicts", type=Path, default=ROOT / "osf/v45/v45_verdicts.json")
    ap.add_argument("--sq-dir", type=Path, default=ROOT / "osf/v45/sensitivity/out")
    ap.add_argument("--chart", type=Path, default=ROOT / "papers/v0_45/figs/brief_fig_01.pdf")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "reports/briefs/v0_45")
    ap.add_argument("--synthetic", action="store_true")
    a = ap.parse_args()
    r = build(a.out_dir, a.code, a.verdicts, a.sq_dir, a.chart, a.synthetic)
    for p in r["pages"]:
        print(f"p{p['page']} words={p['words']} budget={p['budget']} {'ok' if p['ok'] else 'OVER'} free={p['free']} pt")
    print("case:", r["case"], "| disclosures:", r["disclosures"], "| digits:", r["digits"])
    if r["digits"]["unknown"]:
        print("DIGIT AUDIT: groups without a source:", r["digits"]["unknown"])
        sys.exit(2)
    print("wrote", r["output"])


if __name__ == "__main__":
    main()
