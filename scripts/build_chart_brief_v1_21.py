#!/usr/bin/env python3
"""Chart of the Sentiment redesign brief (TS-BR-v1.21-r1): one chart, one insight (data-viz rules v2).

Insight (Indigo): at the test wave the new measure's correlation with Presence sits between the plan's two lines,
with an interval that reaches past both. Consistency and the first score (re-measured on the same answers) are the
comparison rows in warm grey. The zone at or above the upper line is the fail zone (#E4E4E4).
Every plotted value is read from v1_21_verdicts.json through reports/brief_v1_21_values.py; the lines come from the
verdict file's bands. The title says what is plotted and does not repeat the brief's title.

Run from the worktree root:  AIAS_ROOT=$PWD ~/aias/venv/bin/python scripts/build_chart_brief_v1_21.py
Output: reports/figs/v121/brief/brief_fig_01_presence_overlap.pdf (7.5 in wide = content width)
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
import brief_v1_21_values as BV  # noqa: E402

OUT = ROOT / "reports/figs/v121/brief/brief_fig_01_presence_overlap.pdf"
INDIGO = "#37237B"
GREY = "#6E6E6E"
WARM = "#8C8279"
FAIL_ZONE = "#E4E4E4"
INK = "#1A1A1A"
PAPER = "#FAF7F2"
W, H = 7.5, 2.7
LABEL = {"tone_p": "New measure\nwith Presence", "tone_c": "New measure\nwith Consistency",
         "sref_p": "First score, same answers,\nwith Presence"}


def build():
    v, src = BV.load()
    lo_line = float(src["verdicts"]["bands"]["CONFIRMED_max_abs_rho"])
    hi_line = float(src["verdicts"]["bands"]["FALSIFIED_min_abs_rho"])
    rows = BV.chart_data(src)
    used = []

    fig = plt.figure(figsize=(W, H))
    fig.text(0.0, 0.985, "Within-category rank correlation at the test wave, with 95% intervals and the plan's two "
             "lines", fontsize=10, fontweight="bold", color=INK, ha="left", va="top")
    fig.text(0.0, 0.915, f"Against Presence the new measure sits between {v.vals['BAND_LO']} and "
             f"{v.vals['BAND_HI']}; its interval reaches past both lines.", fontsize=9, color=INDIGO,
             ha="left", va="top")
    ns = sorted({r["n"] for r in rows})
    fig.text(0.0, 0.0, f"Source: Third System™, AIAS™ Methodology v1.21 (Sentiment redesign), v1_21_verdicts.json. "
             f"Bars: 95% bootstrap intervals; {BV.i0(ns[0])}–{BV.i0(ns[-1])} brands per row.",
             fontsize=6.8, color=GREY, ha="left", va="bottom")
    used += [("source_n_min", ns[0]), ("source_n_max", ns[-1])]

    ax = fig.add_axes([0.25, 0.16, 0.72, 0.68])
    xmin, xmax = -0.3, 0.8
    ax.axvspan(hi_line, xmax, color=FAIL_ZONE, zorder=0, linewidth=0)
    ax.axvline(hi_line, color=GREY, linewidth=0.8, zorder=1)
    ax.axvline(lo_line, color=GREY, linewidth=0.8, linestyle=(0, (3, 2)), zorder=1)
    ax.axvline(0, color="#CCCCCC", linewidth=0.6, zorder=1)
    top = 2.98
    ax.text(lo_line - 0.015, top, f"{v.vals['BAND_LO']} and below:\nseparate", fontsize=6.8, color=INK,
            ha="right", va="top")
    ax.text((lo_line + hi_line) / 2, top, "In between:\nread as a fail", fontsize=6.8, color=INK,
            ha="center", va="top")
    ax.text(hi_line + 0.015, top, f"{v.vals['BAND_HI']} and above:\nnot a separate score", fontsize=6.8, color=INK,
            ha="left", va="top")
    ys = {"tone_p": 2, "tone_c": 1, "sref_p": 0}
    for r in rows:
        y = ys[r["key"]]
        main = r["key"] == "tone_p"
        colour = INDIGO if main else WARM
        ax.plot([r["lo"], r["hi"]], [y, y], color=colour, linewidth=1.6, alpha=0.6, zorder=2, solid_capstyle="butt")
        ax.scatter([r["rho"]], [y], s=52, color=colour, zorder=3, edgecolor="white", linewidth=0.8)
        ax.text(r["rho"], y - 0.17, BV.r3(r["rho"]), fontsize=7.4, color=INDIGO if main else GREY, ha="center",
                va="top", zorder=4, fontweight="bold" if main else "normal",
                bbox=dict(facecolor=PAPER, edgecolor="none", pad=0.6))
        used += [(f"{r['key']}.rho", r["rho"]), (f"{r['key']}.ci95", [r["lo"], r["hi"]])]
    ax.set_yticks([2, 1, 0])
    ax.set_yticklabels([LABEL["tone_p"], LABEL["tone_c"], LABEL["sref_p"]], fontsize=7.6)
    for lab in ax.get_yticklabels()[:1]:
        lab.set_color(INDIGO)
        lab.set_fontweight("bold")
    ax.set_ylim(-0.55, 3.0)
    ax.set_xlim(xmin, xmax)
    ax.set_xticks([-0.25, 0, 0.25, 0.5, 0.75])
    ax.set_xticklabels(["−0.25", "0", "0.25", "0.50", "0.75"], fontsize=7.2, color=GREY)
    ax.set_xlabel("Rank correlation within category", fontsize=7.4, color=GREY)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#CCCCCC")
    ax.tick_params(axis="both", length=0)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, transparent=True)
    plt.close(fig)
    return OUT, used


if __name__ == "__main__":
    out, used = build()
    print("wrote", out.relative_to(ROOT), len(used), "plotted values")
