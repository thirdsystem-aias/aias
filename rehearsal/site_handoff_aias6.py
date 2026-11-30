#!/usr/bin/env python3
"""
Website hand-off for the AIAS 6.0 Preview (CLAUDE.md ship step 7): fill papers/aias_6_0_preview/site/aias-6-0-preview.json
from the scorer's outputs ({{v:KEY}}, through tokens_aias6) and from the built PDFs ({{build:KEY}}), then apply it to a
website worktree: Studies DATA entry and SLUGS (boards/Studies.dc.html, scripts/convert-boards.mjs), content/abstracts.json,
content/plain.json, the LEDGER rows (scripts/methodology_data.py) and the PDFs under public/files/.

  python3 rehearsal/site_handoff_aias6.py --outputs DIR --paper PDF --paper-md MD --report PDF --site WEBSITE_WORKTREE
        [--synthetic] [--month "Dec 2026"] [--out filled.json]

--synthetic (REHEARSAL): every printed line is prefixed "SYNTHETIC REHEARSAL" and the website worktree must be on a
branch whose name starts with "rehearsal-"; without it the outputs must be real (tokens_aias6 refuses synthetic files).
The abstract is taken from the filled paper's Abstract section; on the real day re-derive it with the site's own
scripts/abstracts.py from the served PDF after the first build and check that both agree.
"""
import argparse, json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "papers/aias_6_0_preview"))
import tokens_aias6 as T  # noqa: E402

SITE_JSON = ROOT / "papers/aias_6_0_preview/site/aias-6-0-preview.json"
ID = "AIAS 6.0 Preview"
TAG = "SYNTHETIC REHEARSAL, NOT RESULTS: "
PAPER_FILE = "aias_6_0_preview_paper.pdf"          # fixed in the site JSON
REPORT_FILE = "aias_6_0_preview_report.pdf"        # rehearsal choice, after aias_2_0_synthesis_report.pdf


def pages(pdf):
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"^Pages:\s+(\d+)", out, re.M).group(1))


def abstract_from_md(md):
    t = Path(md).read_text(encoding="utf-8")
    m = re.search(r"\\section\*\{Abstract\}|^#+\s*Abstract.*$", t, re.M)
    if not m:
        raise SystemExit("no Abstract heading in the paper draft")
    body = t[m.end():]
    body = re.split(r"\n\s*\*\*Keywords|\n#|\\section|\\newpage|\\clearpage", body)[0]
    body = re.sub(r"\$([^$]*)\$", r"\1", body)
    body = re.sub(r"\\[a-zA-Z]+\{([^}]*)\}", r"\1", body).replace("\\", "")
    return " ".join(body.split())


def title_from_md(md):
    t = Path(md).read_text(encoding="utf-8")
    m = re.search(r"\{\\(?:Large|large)[^}]*?\\bfseries\s*([^}]*)\}", t) or re.search(r"^title:\s*\"?(.*?)\"?$", t, re.M)
    return " ".join(m.group(1).split()) if m else None


def pick(items):
    """A filled list of alternatives: strings and {"text"} dicts that survived their 'requires'."""
    return [x["text"] if isinstance(x, dict) else x for x in items]


def fill(a):
    ctx = T.context(a.outputs, a.synthetic)
    doc = json.loads(SITE_JSON.read_text(encoding="utf-8"))
    f = T.fill_content(doc, ctx)
    md_title = title_from_md(a.paper_md) or ""
    paper_title = md_title.split(": ", 1)[1] if ": " in md_title else md_title   # the question after "AIAS 6.0 Preview (provisional): "
    found = " ".join(pick(f["plain_draft"]["found"]))
    short = " ".join(pick(f["plain_draft"]["short"]))
    build = {"month": a.month, "paper_title": paper_title, "report_file": REPORT_FILE, "report_pages": pages(a.report),
             "report_code": "TS-SY-AIAS6.0Preview-r1", "paper_pages": pages(a.paper), "plain_found": found,
             "plain_short": short, "abstract_verbatim": abstract_from_md(a.paper_md)}
    if a.synthetic:
        for k in ("paper_title", "plain_found", "plain_short", "abstract_verbatim"):
            build[k] = TAG + build[k]

    def sub(o):
        if isinstance(o, str):
            def rep(m):
                v = build[m.group(1)]
                return str(v)
            s = T.BUILD_TOKEN.sub(rep, o)
            if re.fullmatch(r"\d+", s) and re.fullmatch(r"\{\{build:[a-z_]+\}\}", o):
                return int(s)          # page counts are numbers in DATA
            return s
        if isinstance(o, dict):
            return {k: sub(v) for k, v in o.items()}
        if isinstance(o, list):
            return [sub(v) for v in o]
        return o
    f = sub(f)
    if a.synthetic:
        f["studies_entry"]["topic"] = TAG + f["studies_entry"]["topic"]
    left = re.findall(r"\{\{[^}]*\}\}", json.dumps(f))
    if left:
        raise SystemExit(f"unfilled tokens: {left}")
    return f


def apply(f, a):
    site = Path(a.site)
    br = subprocess.run(["git", "-C", str(site), "branch", "--show-current"], capture_output=True, text=True).stdout.strip()
    if a.synthetic and not br.startswith("rehearsal-"):
        raise SystemExit(f"REFUSED: synthetic hand-off into branch {br!r} (needs a rehearsal-* branch)")
    e = f["studies_entry"]
    # 1. Studies DATA (newest first) and SLUGS in both places the site keeps them
    p = site / "boards/Studies.dc.html"
    s = p.read_text(encoding="utf-8")
    if f'"id":"{ID}"' in s:
        raise SystemExit("Studies already lists the Preview")
    s = s.replace("const DATA = [", "const DATA = [" + json.dumps(e, ensure_ascii=False, separators=(",", ":")) + ",", 1)
    slug_add = f"'AIAS 2.0': 'aias-2-0', {f['slugs_line']}, "
    for q in (p, site / "scripts/convert-boards.mjs"):
        t = s if q == p else q.read_text(encoding="utf-8")
        assert t.count("'AIAS 2.0': 'aias-2-0', ") == 1, q
        t = t.replace("'AIAS 2.0': 'aias-2-0', ", slug_add, 1)
        q.write_text(t, encoding="utf-8")
    # 2. abstract and plain summary
    p = site / "content/abstracts.json"; d = json.loads(p.read_text(encoding="utf-8"))
    d["abstracts"] = {ID: [f["abstract"]], **d["abstracts"]}          # newest first, the file's own layout (indent 1)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    p = site / "content/plain.json"; d = json.loads(p.read_text(encoding="utf-8"))
    d["studies"] = {ID: {"found": e["found"], "short": e["short"], "ind": e["ind"]}, **d["studies"]}
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    # 3. PDFs
    shutil.copyfile(a.paper, site / "public/files/papers" / PAPER_FILE)
    shutil.copyfile(a.report, site / "public/files/reports" / REPORT_FILE)
    # 4. LEDGER rows (H_Structure, H_PC_N3 from the deposited results file) and the Methodology data
    if a.method_src:
        led = site / "scripts/methodology_data.py"
        t = led.read_text(encoding="utf-8")
        line = ("    # AIAS 6.0 Preview: osf/aias_6_0_preview/outputs/results_aias_6_0_preview.json, the headline test and H_PC_N3 "
                "under \"structure\" (Preview call 8: Methodology group 'all')\n"
                "    ('AIAS 6.0 Preview', [(('structure', 'H_Structure'), 'H_Structure'), (('structure', 'H_PC_N3'), 'H_PC_N3')]),\n")
        if "('AIAS 6.0 Preview', [" not in t:
            anchor = "    ('v0.46', _h('H1', 'H2', 'H3', 'H4', 'H5', base=('tests',))),\n"
            assert t.count(anchor) == 1, "LEDGER anchor (v0.46 row) not found"
            led.write_text(t.replace(anchor, anchor + line), encoding="utf-8")
        dst = Path(a.method_src_out)
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(a.method_src, dst)
        shutil.copyfile(Path(a.outputs) / "results_aias_6_0_preview.json", dst / "verdicts" / f"{ID}.json")
        r = subprocess.run(["python3", "scripts/methodology_data.py", "--src", str(dst)], cwd=site, capture_output=True, text=True)
        print("methodology_data.py --src rc", r.returncode, (r.stdout + r.stderr).strip()[-300:])
        print("  (rc 1 with 'src/generated/studies.json' missing is expected before the first build: the fixtures are "
              "written; run `npm run build`, then `python3 scripts/methodology_data.py` once more, then build again)")
    print("applied to", site, "branch", br)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("--outputs", "--paper", "--paper-md", "--report", "--site"):
        ap.add_argument(k, required=k != "--site")
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--month", default="Dec 2026")
    ap.add_argument("--out")
    ap.add_argument("--method-src", help="the methodology_data.py --src folder of the last site upload (verdicts/, v23_waves.json, aias_2_0_profiles.csv)")
    ap.add_argument("--method-src-out", help="where to copy it with the Preview's verdict file added (outside both repositories)")
    a = ap.parse_args()
    a.outputs = Path(a.outputs)
    f = fill(a)
    if a.out:
        Path(a.out).write_text(json.dumps(f, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("wrote", a.out)
    if a.site:
        apply(f, a)
