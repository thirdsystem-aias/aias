#!/usr/bin/env python3
"""build_stage2_pdf_v0_46.py -- AIAS(TM) v0.46 (#76) Stage 2 report PDF (r1 on).

The r0 PDF was built with the Stage 1 builder (osf/v46/stage1/build_stage1_pdf_v0_46.py: pandoc + xelatex +
Carlito, line numbers). This wrapper runs the same builder, unchanged, and only adds relative column widths for
the Stage 2 tables (layout only; no text changes), found in r1's page-by-page check: identifiers overflowing the
first column of the tests table, labels and model names breaking mid-word, and a deviations table spread over
three pages. The builder's own rule applies: a width entry is used only when its header row is present, once.

No model is called; nothing is read but the manuscript.

Usage: python3 osf/v46/stage2/build_stage2_pdf_v0_46.py [--source stage2_manuscript_DRAFT_r1.md] [--output ...]
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "stage1"))
import build_stage1_pdf_v0_46 as B1  # noqa: E402

B1.TABLE_WIDTHS.update({   # header row prefix -> dash counts per column
    "| Test | Statistic | 90% bootstrap interval |": [37, 18, 14, 12, 5, 16],
    "| | d̄ | Randomisation null mean |": [22, 8, 14, 16, 9, 6, 22],
    "| H1 version | Statistic | p | n | Verdict |": [24, 40, 14, 8, 14],
    "| Category | Model | Most chosen brands": [16, 18, 66],
    "| Entry | Date | What | Effect on the tests |": [6, 18, 48, 28],
})
B1.DEFAULT_SOURCE = HERE / "stage2_manuscript_r2.md"   # r2 (2026-11-29); r1 final was stage2_manuscript_r1_final.md,
                                                       # r1 stage2_manuscript_DRAFT_r1.md
# Keep a heading with the table that follows it (r1's check found 11.1 and 11.2 alone at a page foot): a
# \needspace before these headings, added in the pre-processed copy only (the manuscript .md is not changed).
B1.HEADER_TEX += "\\usepackage{needspace}\n"
KEEP_WITH_NEXT = {"## 11. Results": 18, "### 11.2 Confirmatory tests": 14,
                  # r1 final's page check: this lead-in sat alone at a page foot, its table on the next page
                  "**4. Brief effects (Ū_P per brief).**": 8}
_layout = B1.layout


def layout(text):
    lines = _layout(text).split("\n")
    for head, n in KEEP_WITH_NEXT.items():
        i = lines.index(head)
        lines[i:i] = [f"\\needspace{{{n}\\baselineskip}}", ""]
    return "\n".join(lines)


B1.layout = layout

if __name__ == "__main__":
    sys.exit(B1.main())
