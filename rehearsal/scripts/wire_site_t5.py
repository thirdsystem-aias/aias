#!/usr/bin/env python3
"""
wire_site_t5.py -- website hand-off for v0.45 (t5), CLAUDE.md ship step 7 (mechanical part), from the scorer's
outputs and the built PDFs. REHEARSAL: SYNTHETIC PDFs; the site worktree must be on a rehearsal-* branch (local only,
never pushed: a pushed site branch builds a public preview).

  python3 rehearsal/scripts/wire_site_t5.py SITE CASEDIR PAPER_PDF PAPER_MD BRIEF_PDF [--synthetic]
      [--method-src DIR --method-src-out DIR] [--research-repo ~/aias --t5-ref REF]

Does: copies the paper to public/files/papers/v0_45_paper.pdf and the brief to public/files/briefs/TS-BR-v0.45-r1.pdf;
adds the DATA entry (newest first; type Consistency and "interactive": true as v0.42's) to boards/Studies.dc.html;
the abstract (from the filled paper's Abstract) to content/abstracts.json; found/short/ind to content/plain.json; the
LEDGER row (the four H_Stab tests under "verdicts") to scripts/methodology_data.py and the verdict file into a copy of
the --src folder; PLAIN['v0.45'] to scripts/explorers.py and the explorer reader (site_explorer_v45.py); writes the
explorer fixture (--t5-dir CASEDIR/sq/coded_t5 + raw) and runs scripts/explorers.py.
found and short are DRAFTS from the headline class (OUTCOME_CLASSES_t5.md; HOLD_MOVED splits on the drift p as the brief does): on the day they are rewritten by hand in
Pablo's voice from the published abstract.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAG = "SYNTHETIC REHEARSAL, NOT RESULTS: "
ID = "v0.45"

FOUND = {   # the site's one-line limit is 160 characters (tests/unit/plain.test.ts); these stay under 125
    "HOLD": "Three weeks later, the same AI models named brands in much the same order ({PRES_RHO}, 112 brands).",
    "HOLD_MOVED": "Three weeks later, the same AI models kept their brand order ({PRES_RHO}, 112 brands), with a little drift.",
    "HOLD_MOVED_OPEN": "Three weeks later, the same AI models kept their brand order ({PRES_RHO}, 112 brands), with some movement not ruled out.",
    "HOLD_NODRIFT": "Three weeks later, the same AI models named brands in much the same order ({PRES_RHO}, 112 brands).",
    "PARTIAL": "Three weeks later, the same AI models kept part of their brand order ({PRES_RHO}, 112 brands).",
    "BROKE": "Three weeks later, the same AI models put the same 112 brands in a different order ({PRES_RHO}).",
    "UNDET": "Our three-week retest of AI brand Presence couldn't be settled: too few answers came back.",
}
SHORT = ("We asked the same questions about 112 brands in headphones, skincare, cosmetics, cars and spirits a fifth "
         "time, three weeks after the fourth, of the same three models (Claude Fable 5.2, GPT-6 Astra and Gemini 4 "
         "Argon), with every rule fixed in advance. {FOUND_CORE} We also compared every single run of one week with "
         "every run of the other, so real change can be told from run-to-run noise ({DRIFT_SR}). {ANSWERED} of 876 "
         "calls were answered.")


def text_class(head, hd):
    """The class the copy is keyed on, as the brief keys it (build_brief_v0_45.py): HOLD_MOVED with drift PARTIAL at
    p_exact >= .05 (no movement detected, the no-drift bar not cleared; the paper's PARTIAL_OPEN) reads HOLD_MOVED_OPEN."""
    if head == "HOLD_MOVED" and hd["verdict"] == "PARTIAL" and hd.get("p_exact", 0) >= 0.05:
        return "HOLD_MOVED_OPEN"
    return head


def pages(pdf):
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"^Pages:\s+(\d+)", out, re.M).group(1))


def abstract_from_md(md):
    t = Path(md).read_text(encoding="utf-8")
    body = t[t.index("# Abstract"):].split("\n", 1)[1]
    body = re.split(r"\n\s*\*\*Keywords", body)[0]
    body = re.sub(r"\*\*SYNTHETIC REHEARSAL, NOT RESULTS \(case [A-Z]\)\.\*\*", "", body)
    body = re.sub(r"\$\\rho\$", "ρ", body)
    body = re.sub(r"\$\\varphi\$", "φ", body)
    body = re.sub(r"\$t_(\d)\$", lambda m: "t" + "₀₁₂₃₄₅₆₇₈₉"[int(m.group(1))], body)
    body = re.sub(r"\$\\geq\$|\\geq", "≥", body)
    body = re.sub(r"\$\\rightarrow\$|\\rightarrow", "→", body)
    body = re.sub(r"\$([^$]*)\$", r"\1", body).replace("`", "").replace("--", "–")
    return " ".join(body.split())


def edit(path, pairs):
    t = path.read_text(encoding="utf-8")
    for a, b in pairs:
        if t.count(a) != 1:
            raise SystemExit(f"{path.name}: anchor {a[:60]!r} found {t.count(a)} times")
        t = t.replace(a, b, 1)
    path.write_text(t, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    for k in ("site", "case", "paper", "paper_md", "brief"):
        ap.add_argument(k, type=Path)
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--method-src", type=Path)
    ap.add_argument("--method-src-out", type=Path)
    ap.add_argument("--research-repo", type=Path, default=Path.home() / "aias")
    ap.add_argument("--t5-ref", default="rehearsal-t5")
    ap.add_argument("--month", default="Dec 2026")
    a = ap.parse_args()
    site = a.site
    br = subprocess.run(["git", "-C", str(site), "branch", "--show-current"], capture_output=True, text=True).stdout.strip()
    if a.synthetic and not br.startswith("rehearsal-"):
        raise SystemExit(f"REFUSED: synthetic hand-off into branch {br!r}")
    v = json.loads((a.case / "_score/v45_verdicts.json").read_text(encoding="utf-8"))
    if bool(v.get("synthetic")) != a.synthetic:
        raise SystemExit("synthetic outputs need --synthetic and real outputs must not get it")
    H = v["verdicts"]
    hp, hd = H["H_Stab_Presence"], H["H_Stab_Drift"]
    sys.path.insert(0, str(HERE.parents[1] / "papers/v0_45"))
    import fill_paper_v0_45 as FP
    head = FP.headline(hp["verdict"], hd["verdict"])
    f2 = lambda x: f"{x:.3f}" if isinstance(x, (int, float)) and x == x else "n/a"
    vals = {"PRES_RHO": f2(hp.get("rho")), "DRIFT_SR": f"cross-week agreement {f2(hd.get('SR'))} of the same-week level",
            "ANSWERED": f"{v['manipulation_checks_t5']['MC_Complete']['answered']:,}"}
    text_head = text_class(head, hd)
    found = FOUND[text_head].format(**vals)
    if len(found) > 125:
        raise SystemExit(f"found line is {len(found)} characters; the site allows 160 with the prefix")
    short = SHORT.format(FOUND_CORE=found, **vals)
    pre = TAG if a.synthetic else ""
    md_title = re.search(r'^title: "(.*)"$', a.paper_md.read_text(encoding="utf-8"), re.M).group(1)
    entry = {"id": ID, "date": a.month, "type": "Consistency", "title": pre + md_title,
             "topic": pre + "Five categories, the same newest models three weeks later",
             "paper": "files/papers/v0_45_paper.pdf", "paperPages": pages(a.paper),
             "brief": "files/briefs/TS-BR-v0.45-r1.pdf", "briefPages": pages(a.brief),
             "found": pre + found, "short": pre + short, "ind": ["Headphones", "Skincare", "Cosmetics", "Cars", "Spirits"],
             "interactive": True}
    shutil.copyfile(a.paper, site / "public/files/papers/v0_45_paper.pdf")
    (site / "public/files/briefs").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(a.brief, site / "public/files/briefs/TS-BR-v0.45-r1.pdf")
    b = site / "boards/Studies.dc.html"
    if f'"id":"{ID}"' in b.read_text(encoding="utf-8"):
        raise SystemExit("v0.45 already in DATA")
    edit(b, [("const DATA = [", "const DATA = [" + json.dumps(entry, ensure_ascii=False, separators=(",", ":")) + ",")])
    p = site / "content/abstracts.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    d["abstracts"] = {ID: [pre + abstract_from_md(a.paper_md)], **d["abstracts"]}
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    p = site / "content/plain.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    d["studies"] = {ID: {"found": entry["found"], "short": entry["short"], "ind": entry["ind"]}, **d["studies"]}
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    # LEDGER: the four pre-registered tests, verdict words as deposited
    led = site / "scripts/methodology_data.py"
    t = led.read_text(encoding="utf-8")
    if f"('{ID}', _h(" not in t:
        anchor = "    ('v0.46', _h('H1', 'H2', 'H3', 'H4', 'H5', base=('tests',))),\n"
        line = ("    # v0.45 (t5, the same newest models three weeks later): osf/v45/v45_verdicts.json, the four H_Stab tests\n"
                "    ('v0.45', _h('H_Stab_Presence', 'H_Stab_Consistency', 'H_Stab_Drift', 'H_Stab_Search_Presence', "
                "base=('verdicts',))),\n")
        if t.count(anchor) != 1:
            raise SystemExit("LEDGER anchor (v0.46 row) not found once")
        led.write_text(t.replace(anchor, anchor + line), encoding="utf-8")
    if a.method_src:
        dst = a.method_src_out
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(a.method_src, dst)
        shutil.copyfile(a.case / "_score/v45_verdicts.json", dst / "verdicts" / f"{ID}.json")
    # explorer: reader, labels, fixture
    subprocess.run([sys.executable, str(HERE / "site_explorer_v45.py"), str(site)], check=True)
    ex = site / "scripts/explorers.py"
    t = ex.read_text(encoding="utf-8")
    if "PLAIN['v0.45']" not in t:
        plain = ("\n# t5: v0.42's questions, models and brands asked again three weeks later; v0.42's labels\n"
                 "PLAIN['v0.45'] = {**PLAIN['v0.42'],\n"
                 f"                  'collected': {(pre + 'December 2026')!r},\n"
                 "                  'intro': 'Three weeks after the fourth round (v0.42), the same three AI models answered the same "
                 "recognition question about each of the 112 brands, then six open questions about each category, three times "
                 "over. The bars show how many of those answers named each brand. Pick a category, or tap a brand to see each question.',\n"
                 f"                  'note': {(pre + 'Answers with web search off, the study’s main condition. Recognition of the spirits brands was judged by Claude Sonnet 5.5, which replaced the retired judge after a parity check.')!r}}}\n")
        anchor = "\nORDER = ["
        if t.count(anchor) != 1:
            raise SystemExit("explorers.py ORDER anchor")
        ex.write_text(t.replace(anchor, plain + anchor, 1), encoding="utf-8")
    sq_dir = a.case / "_explorer_t5"
    if sq_dir.exists():
        shutil.rmtree(sq_dir)
    (sq_dir).mkdir()
    shutil.copytree(a.case / "sq/coded_t5", sq_dir / "coded")
    shutil.copyfile(a.case / "t5/t5_raw.jsonl", sq_dir / "t5_raw.jsonl")
    subprocess.run(["python3", "scripts/explorer_fixtures.py", "--only", "v0-45", "--t5-git", str(a.research_repo),
                    "--t5-ref", a.t5_ref] + (["--t5-dir", str(sq_dir)] if a.synthetic else []), cwd=site, check=True)
    subprocess.run(["python3", "scripts/explorers.py"], cwd=site, check=True)
    json.dump({"entry": entry, "headline": head, "text_class": text_head}, open(a.case / "site_entry.json", "w"), ensure_ascii=False, indent=1)
    print("wired", ID, "headline", head, "text", text_head, "| paper", entry["paperPages"], "pp | brief", entry["briefPages"], "pp")


if __name__ == "__main__":
    main()
