#!/usr/bin/env python3
"""Chart of the AI choice brief (TS-BR-v0.46-r1): one chart, one insight (data-viz rules v2).

Insight (Indigo): for all three models together and for each model alone, the chosen brand's Presence measure lies
above the 0.70 line the plan set (dashed); the zone under 0.60 (link not holding) is shaded #E4E4E4. The all-models
value carries its 90% bootstrap interval; the single-model values are points (the report gives no interval for them).
Every plotted value is read from the Stage 2 report's numbers ledger through reports/brief_v0_46_values.py; the lines
come from the locked scorer's constants. The title says what is plotted and repeats no finding heading.

Run from the worktree root:  AIAS_ROOT=$PWD ~/aias/venv/bin/python scripts/build_chart_brief_v0_46.py
Output: reports/figs/v46/brief/brief_fig_01_choice_by_model.pdf (at most 7.5 in wide = content width)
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
import brief_v0_46_values as BV  # noqa: E402

OUT = ROOT / "reports/figs/v46/brief/brief_fig_01_choice_by_model.pdf"
INDIGO = "#37237B"
GREY = "#6E6E6E"
ZONE = "#E4E4E4"
INK = "#1A1A1A"
PAPER = "#FAF7F2"
W, H = 7.3, 2.15
TICKS = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
TICK_LABELS = ["0.50", "0.60", "0.70", "0.80", "0.90", "1.00"]


def build():
    v, src = BV.load()
    k = src["constants"]
    conf, fals = k["U_CONF"], k["U_FALS"]
    if (BV.two(conf), BV.two(fals)) != (v.vals["BAR"], v.vals["FALS"]):
        raise SystemExit("chart lines differ from the printed decision lines")
    rows = BV.chart_data(v)
    if min(r["u"] for r in rows) <= conf or rows[0]["ci"][0] <= conf:
        raise SystemExit("a value or the interval reaches the 0.70 line; the subtitle does not apply")
    used = []

    fig = plt.figure(figsize=(W, H))
    fig.text(0.0, 0.985, "Chance that the chosen brand outranks a random listed brand on Presence",
             fontsize=10, fontweight="bold", color=INK, ha="left", va="top")
    fig.text(0.0, 0.89, f"All three models together and each model alone lie above the {v.vals['BAR']} line the "
             f"plan set.", fontsize=9, color=INDIGO, ha="left", va="top")
    fig.text(0.0, 0.0, "Source: Third System™, AIAS™ v0.46, Stage 2 report, numbers ledger. Choices from the full "
             "list; bar: 90% interval; choices in brackets.", fontsize=6.5, color=GREY, ha="left", va="bottom")

    ax = fig.add_axes([0.2, 0.2, 0.6, 0.56])
    xmin, xmax = 0.5, 1.0
    ax.axvspan(xmin, fals, color=ZONE, zorder=0, linewidth=0)
    ax.axvline(fals, color=GREY, linewidth=0.8, zorder=1)
    ax.axvline(conf, color=GREY, linewidth=0.8, linestyle=(0, (3, 2)), zorder=1)
    n = len(rows)
    for i, r in enumerate(rows):
        y = n - i
        if r["ci"]:
            ax.plot(r["ci"], [y, y], color=INDIGO, linewidth=3.0, alpha=0.45, zorder=2, solid_capstyle="butt")
            used.append((r["key"], "ci", r["ci"]))
        ax.scatter([r["u"]], [y], s=34 if i else 46, color=INDIGO, zorder=3, edgecolor="white", linewidth=0.6)
        ax.text(r["u"], y + 0.24, v.vals[r["key"]], fontsize=7.0, color=INDIGO, ha="center", va="bottom",
                fontweight="bold", zorder=4,
                bbox={"boxstyle": "square,pad=0.08", "facecolor": PAPER, "edgecolor": "none"})
        ax.text(xmin - 0.012, y, f"{r['label']} ({r['n']})", fontsize=7.2, color=INK, ha="right",
                va="center", clip_on=False, fontweight="bold" if i == 0 else "normal")
        used += [(r["key"], "u", r["u"]), (r["key"], "n", r["n"])]
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(0.4, n + 0.8)
    ax.set_yticks([])
    ax.set_xticks(TICKS)
    ax.set_xticklabels(TICK_LABELS, fontsize=7.2, color=GREY)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#CCCCCC")
    ax.tick_params(axis="both", length=0)
    ax.text(xmax + 0.012, n - 0.3, f"{v.vals['BAR']} or above\n(dashed): link holds", fontsize=6.8,
            color=INK, ha="left", va="center", clip_on=False)
    ax.text(xmax + 0.012, 1.2, f"Under {v.vals['FALS']}\n(shaded): does not hold", fontsize=6.8, color=INK,
            ha="left", va="center", clip_on=False)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, transparent=True)
    plt.close(fig)
    return OUT, used


if __name__ == "__main__":
    out, used = build()
    print("wrote", out.relative_to(ROOT), len(used), "plotted values")
