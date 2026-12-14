#!/usr/bin/env python3
"""Builds osf/aias_2_0/ADDENDUM_2026-12-15.pdf from the addendum markdown.

Same pipeline as the program's paper builds: Unicode to LaTeX substitutions for Carlito glyph gaps,
the standard YAML preamble, pandoc with xelatex, Carlito. The title comes from the markdown's
first heading; the trademark mark goes on the first AIAS in the title and is dropped after it.

usage: python build_addendum_pdf.py [--keep-temp]
"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SOURCE = REPO / "osf" / "aias_2_0" / "ADDENDUM_2026-12-15.md"
OUTPUT = REPO / "osf" / "aias_2_0" / "ADDENDUM_2026-12-15.pdf"

UNICODE_SUBS = {
    "ₜ": r"$_{t}$", "∈": r"$\in$", "∉": r"$\notin$", "∧": r"$\wedge$",
    "∨": r"$\vee$", "∶": r"$:$", "⊆": r"$\subseteq$", "⊇": r"$\supseteq$",
    "∩": r"$\cap$", "∪": r"$\cup$", "✓": r"\checkmark", "✗": r"$\times$",
    "▶": r"$\blacktriangleright$", "◀": r"$\blacktriangleleft$",
    "⁰": r"$^{0}$", "⁴": r"$^{4}$", "⁵": r"$^{5}$", "⁶": r"$^{6}$",
    "⁷": r"$^{7}$", "⁸": r"$^{8}$", "⁹": r"$^{9}$", "⁻": r"-",
}

PREAMBLE = r"""---
mainfont: Carlito
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes:
  - \usepackage{setspace}
  - \setstretch{1.36}
  - \setlength{\parskip}{8pt}
  - \setlength{\parindent}{0pt}
  - \usepackage{float}
  - \usepackage{caption}
  - \usepackage{titlesec}
  - \renewcommand{\maketitle}{}
  - \AtBeginDocument{\raggedright}
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhf{}
  - \fancyfoot[C]{\small\thepage}
  - \renewcommand{\headrulewidth}{0pt}
---
"""

TITLE_BLOCK = r"""
\begin{center}
\setstretch{1.0}
\setlength{\parskip}{0pt}
{\Large\bfseries %(title)s\par}
\vspace{10pt}
{\normalsize Pablo Ulpiano Gonz\'alez Castro\par}
{\small School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)\par}
{\small Third System\textsuperscript{\texttrademark} (research entity; data archive and methodology venue)\par}
{\small Correspondence: pablou@pablou.com \textperiodcentered{} pablou.com\par}
{\small ORCID: 0009-0003-8968-9990\par}
\end{center}
\vspace{4pt}
\hrule
\vspace{6pt}
"""

# relative column widths for the four-column table (value, printed, one change, both)
TABLE_SEP = "|" + "|".join(["-" * n for n in (40, 17, 26, 17)]) + "|"


def main() -> int:
    text = SOURCE.read_text(encoding="utf-8")
    lines = text.split("\n")
    assert lines[0].startswith("# "), "first line must be the title heading"
    title = lines[0][2:].strip()
    body = "\n".join(lines[1:]).lstrip("\n")
    body = body.replace("AIAS™", "AIAS")
    title_tex = title.replace("AIAS", "AIAS\\textsuperscript{\\texttrademark}", 1).replace("&", r"\&")
    m = re.match(r"^(.*), ((?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{4})$", title_tex)
    if m:
        title_tex = m.group(1) + r"\\[4pt]{\normalsize\mdseries " + m.group(2) + "}"
    body = body.replace("|---|---|---|---|", TABLE_SEP)
    body = re.sub(r"(\u2212?\d\.\d+) to (\u2212?\d\.\d+)", "\\1\u00a0to\u00a0\\2", body)  # keep intervals on one line
    for ch, rep in UNICODE_SUBS.items():
        body = body.replace(ch, rep)
    doc = PREAMBLE + TITLE_BLOCK % {"title": title_tex} + "\n" + body
    with tempfile.TemporaryDirectory() as td:
        pre = Path(td) / "addendum_pre.md"
        pre.write_text(doc, encoding="utf-8")
        # --verbose makes pandoc print the xelatex log, where "Missing character" warnings appear
        cmd = ["pandoc", "--verbose", "--pdf-engine=xelatex", str(pre), "-o", str(OUTPUT)]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if "--keep-temp" in sys.argv:
            Path(tempfile.gettempdir(), "addendum_pre.md").write_text(doc, encoding="utf-8")
        missing = [l for l in (r.stdout + r.stderr).splitlines() if "Missing character" in l]
        print(f"pandoc exit {r.returncode}; Missing character warnings: {len(missing)}")
        return r.returncode or (1 if missing else 0)


if __name__ == "__main__":
    sys.exit(main())
