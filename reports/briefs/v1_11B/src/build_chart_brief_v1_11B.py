#!/usr/bin/env python3
"""Chart of the Sentiment Paper B brief (TS-BR-v1.11B-r1): one chart, one insight (data-viz rules v2).

Insight (Indigo): two people rating the same answer agreed at alpha 0.27, far under the 0.667 reliability line.
Every other row is grey. The zone at or above 0.667 is the "reliable" zone (#E4E4E4). Every plotted value is read
from osf/methodology/v1_11/paperB/analysis/results_primary_final.json through reports/brief_v1_11B_values.py.
The title says what is plotted; it does not repeat the brief's title.

Run from the worktree root:  AIAS_ROOT=$PWD python3 scripts/build_chart_brief_v1_11B.py
Output: reports/figs/v111B/brief/brief_fig_01_agreement.pdf (7.5 in wide = content width); also used as the paper's
Figure 1.
"""
import os
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(os.environ.get("AIAS_ROOT") or Path(__file__).resolve().parents[1]).resolve()
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "reports"))
import chart_style as CS  # noqa: E402,F401  (registers Akkurat Pro, rcParams)
import brief_v1_11B_values as BV  # noqa: E402

OUT = ROOT / "reports/figs/v111B/brief/brief_fig_01_agreement.pdf"
INDIGO = "#37237B"
GREY = "#6E6E6E"
DOT = "#8C8279"
ZONE = "#E4E4E4"
INK = "#1A1A1A"
PAPER = "#FAF7F2"
W, H = 7.5, 2.8
CS.setup()


def build():
    v = BV.load()
    rows = BV.chart_rows(v)
    line = BV.GATE
    fig = plt.figure(figsize=(W, H))
    fig.text(0.0, 0.985, "Agreement on the tone of the same AI answer (Krippendorff's alpha, ordinal), by who is "
             "compared", fontsize=10, fontweight="bold", color=INK, ha="left", va="top")
    fig.text(0.0, 0.92, f"Two people agreed at {BV.r2(rows[5]['a'])}, under the {BV.r3(line)} reliability line; "
             f"the AI judge and one person agreed at {BV.r2(rows[1]['a'])}.", fontsize=9, color=INDIGO,
             ha="left", va="top")
    fig.text(0.0, 0.0, "Source: Third System™, AIAS™ v1.11 Sentiment Paper B, results_primary_final_with_type_ci.json. "
             "Bars: 95% bootstrap intervals over answers. Judge: Claude Opus 5.5.", fontsize=6.5, color=GREY,
             ha="left", va="bottom")
    ax = fig.add_axes([0.30, 0.10, 0.58, 0.72])
    n = len(rows)
    ys = [n - 1 - i + (1.0 if i < 3 else 0) for i in range(n)]
    ax.axvspan(line, 1.0, color=ZONE, zorder=0, linewidth=0)
    ax.axvline(line, color=GREY, linewidth=0.8, zorder=1)
    ax.axvline(0, color="#CCCCCC", linewidth=0.6, zorder=1)
    ax.text(line + 0.015, -0.5, f"{BV.r3(line)} and above:\nreliable", fontsize=6.8, color=INK,
            ha="left", va="bottom")
    for r, y in zip(rows, ys):
        col = INDIGO if r["insight"] else DOT
        ax.plot([r["lo"], r["hi"]], [y, y], color=col, linewidth=1.6, alpha=0.55, solid_capstyle="butt", zorder=2)
        ax.scatter([r["a"]], [y], s=44, color=col, edgecolor="white", linewidth=0.8, zorder=3)
        left = r["hi"] > 0.55
        ax.text(r["lo"] - 0.02 if left else r["hi"] + 0.02, y, BV.r2(r["a"]).replace("-", "−"), fontsize=7.4,
                color=INDIGO if r["insight"] else GREY, ha="right" if left else "left", va="center",
                fontweight="bold" if r["insight"] else "normal", zorder=4)
        ax.text(-0.31, y, r["label"], fontsize=7.6, color=INDIGO if r["insight"] else INK, ha="right",
                va="center", fontweight="bold" if r["insight"] else "normal", transform=ax.transData)
        ax.text(-0.31, y - 0.36, r["n"], fontsize=6.6, color=GREY, ha="right", va="center")
    ax.text(-0.31, ys[0] + 0.75, "THE AI JUDGE AND ONE PERSON", fontsize=6.6, color=GREY, ha="right", va="bottom")
    ax.text(-0.31, ys[3] + 0.75, "TWO PEOPLE", fontsize=6.6, color=GREY, ha="right", va="bottom")
    ax.set_xlim(-0.2, 1.0)
    ax.set_ylim(-0.7, ys[0] + 1.3)
    ax.set_yticks([])
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xticklabels(["0", "0.25", "0.50", "0.75", "1"], fontsize=7.2, color=GREY)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#CCCCCC")
    ax.tick_params(axis="both", length=0)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, transparent=True)
    fig.savefig(OUT.with_suffix(".png"), dpi=200, facecolor=PAPER)
    plt.close(fig)
    return OUT


if __name__ == "__main__":
    print("wrote", build())
