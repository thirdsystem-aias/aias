#!/usr/bin/env python3
"""public_lines_t5.py -- writes every new public sentence of the t5 paper template, brief text and site copy, one
per line, for ~/aias/_worktrees/_runner_tmp/voice/voice_check.py --strings.
  python3 rehearsal/scripts/public_lines_t5.py OUT.txt [SITE_JSON ...]"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "reports"))
import brief_v0_45_content as BC  # noqa: E402

lines = []
tpl = (ROOT / "papers/v0_45/v0_45_paper_template.md").read_text(encoding="utf-8")
tpl = tpl.split("\\end{titlepage}", 1)[1]
tpl = tpl.split("## Conflict of interest", 1)[0] + "\n" + tpl.split("# References", 1)[0].split("## Funding", 1)[1]
for ln in tpl.splitlines():
    ln = re.sub(r"\{%[^%]*%\}|\{\{[A-Z0-9_]+\}\}", "X", ln)
    ln = re.sub(r"\$[^$]*\$", "x", ln)
    ln = re.sub(r"\\[a-zA-Z]+(\{[^}]*\})?", " ", ln)
    if ln.strip().startswith(("|", "---", "!")) or len(ln.split()) < 4:
        continue
    lines.append(ln.strip())


def walk(o):
    if isinstance(o, str):
        lines.append(re.sub(r"\{[A-Z0-9_]+\}|<[^>]+>", "X", o))
    elif isinstance(o, dict):
        for v in o.values():
            walk(v)
    elif isinstance(o, (list, tuple)):
        for v in o:
            walk(v)


walk([BC.TITLES, BC.STANDFIRST, BC.NUMBERS, BC.NOTES_P1, BC.FOUND, BC.FOUND_SEARCH, BC.FOUND_SEARCH_UNDET,
      BC.FOUND_SEARCH_NOT_SENT, BC.DRIFT_TILE_SOURCE,
      BC.FOUND_PHI, BC.MEANS, BC.HOW, BC.NOTES_P2, BC.SOURCE_LINE, BC.DISCLOSURES])
for f in sys.argv[2:]:
    walk(json.loads(Path(f).read_text(encoding="utf-8")))
Path(sys.argv[1]).write_text("\n".join(l.replace("\n", " ") for l in lines) + "\n", encoding="utf-8")
print(len(lines), "lines ->", sys.argv[1])
