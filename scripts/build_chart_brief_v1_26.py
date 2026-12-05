#!/usr/bin/env python3
"""Chart of the Coverage wording brief (TS-BR-v1.26-r1): one chart, one insight (data-viz rules v2).

Insight (Indigo): with "Name five brands" the Coverage brand order falls below the plan's failure line; the "best"
wording and the repeat of the original question sit together in warm grey. The zone at or below the failure line is
the fail zone (#E4E4E4). Every plotted value is read from v126_verdicts.json through reports/brief_v1_26_values.py; the
lines are the repeat's correlation minus the locked scorer's GAP_CONF and GAP_FALS. The title says what is plotted
and repeats no finding heading.

Run from the worktree root:  AIAS_ROOT=$PWD ~/aias/venv/bin/python scripts/build_chart_brief_v1_26.py
Output: reports/figs/v126/brief/brief_fig_01_wording.pdf (at most 7.5 in wide = content width)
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
import brief_v1_26_values as BV  # noqa: E402

OUT = ROOT / "reports/figs/v126/brief/brief_fig_01_wording.pdf"
INDIGO = "#37237B"
GREY = "#6E6E6E"
WARM = "#8C8279"
FAIL_ZONE = "#E4E4E4"
INK = "#1A1A1A"
W, H = 7.3, 2.4
TICKS = [-0.25, 0, 0.25, 0.5, 0.75, 1.0]
TICK_LABELS = ["−0.25", "0", "0.25", "0.50", "0.75", "1.00"]
LABELS = {"retest": "Original question,\nasked again", "best": "“Which brands are\nbest for this?”",
          "five": "“Name five\nbrands.”"}


def build():
    v, src = BV.load()
    rows = BV.chart_data(src)
    lc, lf = float(v.raw["LINE_CONF"]), float(v.raw["LINE_FALS"])
    fig = plt.figure(figsize=(W, H))
    fig.text(0.0, 0.985, "Coverage brand order under three question wordings: rank correlation with the original "
             "wording", fontsize=10, fontweight="bold", color=INK, ha="left", va="top")
    fig.text(0.0, 0.905, f"Asked for five brands, the order falls to {v.vals['W1_RHO']}, below the {v.vals['LINE_FALS']} "
             f"failure line; asked for the best, it holds at {v.vals['W2_RHO']}.", fontsize=9, color=INDIGO,
             ha="left", va="top")
    fig.text(0.0, 0.0, "Source: Third System™, AIAS™ Methodology v1.26 (Coverage Paper B, new collection), "
             "v126_verdicts.json. Three models, search off; bars show 95% intervals.", fontsize=6.5, color=GREY,
             ha="left", va="bottom")
    ax = fig.add_axes([0.075, 0.2, 0.66, 0.56])
    ymin, ymax = -0.35, 1.0
    ax.axhspan(ymin, lf, color=FAIL_ZONE, zorder=0, linewidth=0)
    ax.axhline(lf, color=GREY, linewidth=0.8, zorder=1)
    ax.axhline(lc, color=GREY, linewidth=0.8, linestyle=(0, (3, 2)), zorder=1)
    ax.axhline(0, color="#CCCCCC", linewidth=0.6, zorder=1)
    for i, r in enumerate(rows):
        hi = r["key"] == "five"
        col = INDIGO if hi else WARM
        ax.plot([i, i], [r["lo"], r["hi"]], color=col, linewidth=1.4, zorder=2)
        ax.scatter([i], [r["rho"]], s=46 if hi else 30, color=col, zorder=3, edgecolor="white", linewidth=0.6)
        ax.text(i + 0.08, r["rho"], BV.r3(r["rho"]), fontsize=7.6, color=INDIGO if hi else INK, ha="left",
                va="center", fontweight="bold" if hi else "normal")
    ax.set_xticks(range(len(rows)))
    ax.set_xticklabels([LABELS[r["key"]] for r in rows], fontsize=7.2, color=INK)
    ax.set_xlim(-0.5, len(rows) - 0.4)
    ax.set_ylim(ymin, ymax)
    ax.set_yticks(TICKS)
    ax.set_yticklabels(TICK_LABELS, fontsize=7.2, color=GREY)
    ax.set_ylabel("Rank correlation", fontsize=7.4, color=GREY)
    for s in ("top", "right", "bottom"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#CCCCCC")
    ax.tick_params(axis="both", length=0)
    tx = len(rows) - 0.25
    ax.text(tx, lc, f"{v.vals['LINE_CONF']}: needed\nto pass", fontsize=6.8, color=INK, ha="left", va="center",
            clip_on=False)
    ax.text(tx, lf - 0.04, f"{v.vals['LINE_FALS']} or below:\nfails", fontsize=6.8, color=INK, ha="left", va="top",
            clip_on=False)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, transparent=True)
    plt.close(fig)
    return OUT


if __name__ == "__main__":
    print("wrote", build().relative_to(ROOT))
