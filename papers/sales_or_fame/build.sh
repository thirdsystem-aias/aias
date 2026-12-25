#!/bin/zsh
# fill, charts, PDF (watermark DRAFT). Usage: papers/sales_or_fame/build.sh
set -e
D=${0:A:h}; R=${D:h:h}; PY=${PYTHON:-python3}
cd $R
$PY -B papers/sales_or_fame/fill.py
$PY -B papers/sales_or_fame/charts.py
$PY -B - <<'E'
import re, subprocess, sys
from pathlib import Path
sys.path.insert(0, 'scripts')
import build_paper_v0_73 as B
import watermark_v070 as W
from pypdf import PdfReader
d = Path('papers/sales_or_fame').resolve()
src, tmp, out = d / 'sales_or_fame_draft.md', d / '_tmp.md', d / 'sales_or_fame_paper.pdf'
tmp.write_text(B.apply_subs(src.read_text(encoding='utf-8')), encoding='utf-8')
r = subprocess.run(['pandoc', str(tmp), '-o', str(out), '--pdf-engine=xelatex', f'--resource-path={d}', '--standalone', f"--lua-filter={d.parent / 'v0_73/tables_as_tabular.lua'}"], capture_output=True, text=True, cwd=d)
tmp.unlink()
if r.returncode:
    sys.exit(r.stderr)
print('missing glyphs:', sorted(set(re.findall(r'There is no (.) ', r.stderr))))
W.stamp(out, out, 'DRAFT')
print(out, len(PdfReader(str(out)).pages), 'pages')
E
