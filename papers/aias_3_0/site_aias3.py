#!/usr/bin/env python3
"""
site_aias3.py -- after the final paper and report builds: read the build facts from the built files, add them to the
values file, and fill the website study-page content (papers/aias_3_0/site/aias-3-0.json) for the hand-off.

  python3 papers/aias_3_0/site_aias3.py --values V.json --paper-dir DIR --report-dir DIR --out-dir DIR [--synthetic]

Facts (nothing typed): PAPER_PAGES and REPORT_PAGES from the PDFs; REPORT_CODE and REPORT_FILE from the report
build record (<report>_build.json); COVER_IMAGE from the report builder's cover id; ABSTRACT_VERBATIM from the built
paper's "# Abstract" section, markdown removed; PLAIN_FOUND and PLAIN_SHORT from the site file's plain_draft (built
only from the abstract's own values: REPORT_HEADLINE, CAL_COMPOSITE_SENTENCE, PRED_SENTENCE and Paper A's locked
values), re-checked by hand against the abstract at the hand-off (CLAUDE.md step 7).
Writes <out-dir>/build_facts.json, <out-dir>/aias-3-0.filled.json and updates the values file in place (via
datalock_aias3.add_facts).
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import tokens_aias3 as T  # noqa: E402
import datalock_aias3 as DL  # noqa: E402

SITE = HERE / "site" / "aias-3-0.json"
COVER_ID = "AIAS-3.0-curved-slats"         # reports/build_report_aias3.py COVER_PHOTO


def md_to_plain(s):
    s = re.sub(r"\$R_\{adj\}\$", "R_adj", s)
    s = re.sub(r"\$\\rho_w\$", "ρ_w", s)
    s = s.replace("\\*", "*").replace("**", "")
    if "$" in s or "\\" in s:
        raise SystemExit(f"REFUSED: markup left in the abstract: {s[s.find('$') if '$' in s else s.find(chr(92)):][:40]}")
    return re.sub(r"\s+", " ", s).strip()


def abstract(md):
    m = re.search(r"^# Abstract \{-\}\n(.*?)\n\*\*Keywords:\*\*", md, re.S | re.M)
    if not m:
        raise SystemExit("REFUSED: no abstract in the built paper")
    return md_to_plain(m.group(1))


def pages(pdf):
    from pypdf import PdfReader
    return str(len(PdfReader(str(pdf)).pages))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--values", type=Path, required=True)
    ap.add_argument("--paper-dir", type=Path, required=True)
    ap.add_argument("--report-dir", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--synthetic", action="store_true")
    a = ap.parse_args(argv)
    d = json.loads(a.values.read_text(encoding="utf-8"))
    if bool(d.get("synthetic")) != a.synthetic:
        raise SystemExit("REFUSED: --synthetic must match the values file")
    if a.synthetic and str(a.out_dir.resolve()).startswith(str(ROOT.resolve())):
        raise SystemExit("REFUSED: synthetic site content is written outside the repository")
    builds = sorted(a.report_dir.glob("*_build.json"))
    if len(builds) != 1:
        raise SystemExit(f"REFUSED: expected one report build record in {a.report_dir}, found {len(builds)}")
    rb = json.loads(builds[0].read_text())
    rpdf = Path(rb["output"])
    paper_pdf = a.paper_dir / "aias_3_0_release_paper.pdf"
    file_name = rpdf.name.removeprefix("SYNTHETIC_").removeprefix("DRAFT_")
    facts = {"_source": f"site_aias3.py from {paper_pdf} and {rpdf}",
             "PAPER_PAGES": pages(paper_pdf), "REPORT_PAGES": pages(rpdf), "REPORT_CODE": rb["code"],
             "REPORT_FILE": file_name, "COVER_IMAGE": COVER_ID,
             "ABSTRACT_VERBATIM": abstract((a.paper_dir / "aias_3_0_release_paper.md").read_text(encoding="utf-8"))}
    d = DL.add_facts(d, facts)
    site = json.loads(SITE.read_text(encoding="utf-8"))
    plain = T.fill_content(site["plain_draft"], "final", d)
    facts["PLAIN_FOUND"] = re.sub(r"\s+", " ", plain["found"]).strip()
    facts["PLAIN_SHORT"] = re.sub(r"\s+", " ", " ".join(plain["short"]).replace("\\*", "*")).strip()
    d = DL.add_facts(d, {k: facts[k] for k in ("PLAIN_FOUND", "PLAIN_SHORT")})
    a.values.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    filled = T.fill_content(site, "final", d)
    filled["studies_entry"] = {k: (v.replace("\\*", "*") if isinstance(v, str) else v)
                               for k, v in filled["studies_entry"].items()}
    se = filled["studies_entry"]                 # the Studies board's DATA format: "Nov 2026", page counts as numbers
    mon, yr = se["date"].split()
    se["date"] = f"{mon[:3]} {yr}"
    for k in ("reportPages", "paperPages"):
        se[k] = int(se[k])
    for k in ("found", "short"):                 # the site's typography: typographic apostrophe in plain copy
        se[k] = se[k].replace("'", "\u2019")
    if a.synthetic:
        filled["_SYNTHETIC"] = "SYNTHETIC rehearsal content: NOT RESULTS; never copy into the website's main"
    a.out_dir.mkdir(parents=True, exist_ok=True)
    (a.out_dir / "build_facts.json").write_text(json.dumps(facts, indent=1, ensure_ascii=False) + "\n")
    (a.out_dir / "aias-3-0.filled.json").write_text(json.dumps(filled, indent=1, ensure_ascii=False) + "\n")
    left = sorted(k for k in T.PENDING if not d["values"].get(k) and k not in T.EMPTY_OK)
    print(f"facts: paper {facts['PAPER_PAGES']} pp, report {facts['REPORT_PAGES']} pp, {facts['REPORT_CODE']}, "
          f"{facts['REPORT_FILE']}; site content -> {a.out_dir / 'aias-3-0.filled.json'}; empty keys: {', '.join(left)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
