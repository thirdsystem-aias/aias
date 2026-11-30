#!/usr/bin/env python3
"""Website hand-off for AIAS 4.0 (CLAUDE.md step 7, mechanical part), from site_aias4.py's filled content.
REHEARSAL: SYNTHETIC PDFs; local branch only (never main, never pushed: a pushed site branch builds a public preview).

  python3 wire_site_aias4.py SITE_WORKTREE FILLED_JSON PAPER_PDF REPORT_PDF

Copies the two PDFs; adds the DATA entry (with found/short/ind) to boards/Studies.dc.html; adds 'AIAS 4.0':
'aias-4-0' to SLUGS in boards/Studies.dc.html and scripts/convert-boards.mjs; adds the plain summary to
content/plain.json; PART_BY_ID 'AIAS 4.0': 'grounding' and the Grounding row (Published, AIAS 4.0) in
scripts/methodology_data.py. The 'short' line is cut to its first three sentences for the test (the site allows two to
four); the real line is written by hand from the published abstract."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

site, filled, paper, report = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
br = subprocess.run(["git", "-C", str(site), "branch", "--show-current"], capture_output=True, text=True).stdout.strip()
if br == "main" or not br.startswith("rehearsal-"):
    raise SystemExit(f"REFUSED: rehearsal branches only (this is {br!r})")
F = json.loads(filled.read_text(encoding="utf-8"))
se = dict(F["studies_entry"])
if se["id"] != "AIAS 4.0":
    raise SystemExit("unexpected id")
sent = [s for s in re.split(r"(?:(?<=[.!?])|(?<=[.!?][\"”]))\s+(?=[A-Z])", se["short"]) if s.strip()]
se["short"] = " ".join(sent[:3])
shutil.copyfile(paper, site / se["paper"].replace("files/", "public/files/", 1))
shutil.copyfile(report, site / se["report"].replace("files/", "public/files/", 1))


def edit(path, pairs):
    t = path.read_text(encoding="utf-8")
    for a, b in pairs:
        if t.count(a) != 1:
            raise SystemExit(f"{path.name}: {a[:60]!r} found {t.count(a)} times")
        t = t.replace(a, b, 1)
    path.write_text(t, encoding="utf-8")


b = site / "boards" / "Studies.dc.html"
if '"id":"AIAS 4.0"' in b.read_text(encoding="utf-8"):
    raise SystemExit("AIAS 4.0 already in DATA")
entry = {k: se[k] for k in ("id", "date", "type", "title", "topic", "report", "reportPages", "paper", "paperPages",
                           "found", "short", "ind")}
edit(b, [("const DATA = [", "const DATA = [" + json.dumps(entry, ensure_ascii=False, separators=(",", ":")) + ","),
         ("'AIAS 2.0': 'aias-2-0',", "'AIAS 2.0': 'aias-2-0', 'AIAS 4.0': 'aias-4-0',")])
edit(site / "scripts" / "convert-boards.mjs", [("'AIAS 2.0': 'aias-2-0',", "'AIAS 2.0': 'aias-2-0', 'AIAS 4.0': 'aias-4-0',")])
p = site / "content" / "plain.json"
P = json.loads(p.read_text(encoding="utf-8"))
P["studies"] = {"AIAS 4.0": {"found": se["found"], "short": se["short"], "ind": se["ind"]}, **P["studies"]}
p.write_text(json.dumps(P, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
edit(site / "scripts" / "methodology_data.py", [
    ("'v1.13': 'grounding'}", "'v1.13': 'grounding', 'AIAS 4.0': 'grounding'}"),
    ("    ('grounding', 'Grounding', '', 'Planned', 'Is what AI says backed by solid sources?'),",
     "    ('grounding', 'Grounding', 'AIAS 4.0', 'Published', 'Is what AI says backed by solid sources?'),")])
print("wired:", se["paper"], se["report"], "DATA + SLUGS (board, convert-boards) + plain.json + methodology_data;",
      f"short cut to {min(3, len(sent))} of {len(sent)} sentences")
