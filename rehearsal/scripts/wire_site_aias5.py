#!/usr/bin/env python3
"""Website hand-off for AIAS 5.0 (CLAUDE.md step 7, mechanical part), from site_aias5.py's filled content.
REHEARSAL: SYNTHETIC PDFs; local branch only (never main, never pushed: a pushed site branch builds a public preview).
Forked from wire_site_aias4.py (rehearsal-aias-4.0 d2a51ae).

  python3 wire_site_aias5.py SITE_WORKTREE FILLED_JSON PAPER_PDF REPORT_PDF PART5     PART5 = sentiment | grounding | none

Copies the two PDFs; adds the DATA entry (with found/short/ind) to boards/Studies.dc.html; adds 'AIAS 5.0':
'aias-5-0' to SLUGS in boards/Studies.dc.html and scripts/convert-boards.mjs; adds the plain summary to
content/plain.json; in scripts/methodology_data.py, PART_BY_ID 'AIAS 5.0' -> PART5 and that part's row
(Published, AIAS 5.0). With PART5 = none (no third part passed) the release has no part row of its own: which board
section lists it is Pablo's call (STILL_NEEDS D1); the rehearsal maps it to 'presence' so the build runs, and says so.
The 'short' line is cut to its first three sentences for the test (the site allows two to four)."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

site, filled, paper, report, part = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), sys.argv[5]
br = subprocess.run(["git", "-C", str(site), "branch", "--show-current"], capture_output=True, text=True).stdout.strip()
if br == "main" or not br.startswith("rehearsal-"):
    raise SystemExit(f"REFUSED: rehearsal branches only (this is {br!r})")
F = json.loads(filled.read_text(encoding="utf-8"))
se = dict(F["studies_entry"])
if se["id"] != "AIAS 5.0":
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
if '"id":"AIAS 5.0"' in b.read_text(encoding="utf-8"):
    raise SystemExit("AIAS 5.0 already in DATA")
entry = {k: se[k] for k in ("id", "date", "type", "title", "topic", "report", "reportPages", "paper", "paperPages",
                           "found", "short", "ind")}
edit(b, [("const DATA = [", "const DATA = [" + json.dumps(entry, ensure_ascii=False, separators=(",", ":")) + ","),
         ("'AIAS 2.0': 'aias-2-0',", "'AIAS 2.0': 'aias-2-0', 'AIAS 5.0': 'aias-5-0',")])
edit(site / "scripts" / "convert-boards.mjs", [("'AIAS 2.0': 'aias-2-0',", "'AIAS 2.0': 'aias-2-0', 'AIAS 5.0': 'aias-5-0',")])
p = site / "content" / "plain.json"
P = json.loads(p.read_text(encoding="utf-8"))
P["studies"] = {"AIAS 5.0": {"found": se["found"], "short": se["short"], "ind": se["ind"]}, **P["studies"]}
p.write_text(json.dumps(P, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
ROWS = {"sentiment": "    ('sentiment', 'Sentiment', '', 'Planned', 'Does AI speak well of it?'),",
        "grounding": "    ('grounding', 'Grounding', '', 'Planned', 'Is what AI says backed by solid sources?'),"}
md = site / "scripts" / "methodology_data.py"
key = part if part in ROWS else "presence"
edit(md, [("'AIAS 2.0': 'consistency',", f"'AIAS 2.0': 'consistency', 'AIAS 5.0': '{key}',")])
if part in ROWS:
    edit(md, [(ROWS[part], ROWS[part].replace("'', 'Planned'", "'AIAS 5.0', 'Published'"))])
print("wired:", se["paper"], se["report"], f"DATA + SLUGS + plain.json + methodology_data (AIAS 5.0 -> {key}"
      + ("" if part in ROWS else ", a stand-in: no third part") + f"); short cut to {min(3, len(sent))} of {len(sent)} sentences")
