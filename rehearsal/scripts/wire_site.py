#!/usr/bin/env python3
"""Website hand-off for AIAS 3.0 (CLAUDE.md step 7, mechanical part), from site_aias3.py's filled content.
  python3 wire_site.py SITE_WORKTREE FILLED_JSON PAPER_PDF REPORT_PDF
Copies the two PDFs, adds the DATA entry and SLUGS line (Studies board), the plain summary (content/plain.json);
studies_plain.py then copies found/short/ind into DATA and abstracts.py reads the abstract from the served PDF.
Refuses to run on a branch named main."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

site, filled, paper, report = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
br = subprocess.run(["git", "-C", str(site), "branch", "--show-current"], capture_output=True, text=True).stdout.strip()
if br == "main":
    raise SystemExit("REFUSED: never on main")
F = json.loads(filled.read_text(encoding="utf-8"))
se = F["studies_entry"]
if se["id"] != "AIAS 3.0":
    raise SystemExit("unexpected id")
shutil.copyfile(paper, site / se["paper"].replace("files/", "public/files/", 1))
shutil.copyfile(report, site / se["report"].replace("files/", "public/files/", 1))

b = site / "boards" / "Studies.dc.html"
t = b.read_text(encoding="utf-8")
if '"id":"AIAS 3.0"' in t:
    raise SystemExit("AIAS 3.0 already in DATA")
entry = {k: se[k] for k in ("id", "date", "type", "title", "topic", "report", "reportPages", "paper", "paperPages",
                           "found", "short", "ind")}   # DATA carries found/short/ind (studies_plain.py is a stale one-off)
head = "const DATA = ["
assert t.count(head) == 1
t = t.replace(head, head + json.dumps(entry, ensure_ascii=False, separators=(",", ":")) + ",", 1)
slug_old = "'AIAS 2.0': 'aias-2-0',"
assert t.count(slug_old) == 1
t = t.replace(slug_old, slug_old + " " + F["slugs_line"] + ",", 1)
b.write_text(t, encoding="utf-8")

p = site / "content" / "plain.json"
P = json.loads(p.read_text(encoding="utf-8"))
P["studies"] = {"AIAS 3.0": {"found": se["found"], "short": se["short"], "ind": se["ind"]}, **P["studies"]}
p.write_text(json.dumps(P, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wired:", se["paper"], se["report"], "DATA + SLUGS + plain.json")
