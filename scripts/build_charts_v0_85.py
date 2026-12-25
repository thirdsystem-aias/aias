#!/usr/bin/env python3
"""The figure of the v0.85 paper and the chart of its report: the lift of the 77 lines by category, from the scorer's file. Written on December 25, 2026, before any
answer of the study existed. A study with too few answers has no chart.
Usage: build_charts_v0_85.py --style DIR --data DIR --out DIR [--released]      STYLE is the folder that holds chart_style.py"""
import argparse
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
a = argparse.ArgumentParser()
a.add_argument("--style", required=True), a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
a = a.parse_args()
sys.dont_write_bytecode = True
sys.path[:0] = [a.style, str(ROOT / "papers/v0_85")]
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import values_v0_85 as V  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

res = V.Result(a.data, a.released)
if res.h == "X":
    sys.exit("no chart: the study has too few usable answers")
cs.setup()
INK, GREY, IND, PALE, OUT = cs.BLACK, "#6E6E6E", cs.INDIGO, "#B9B2DC", a.out / "figs"
ROWS = sorted(res.v["lift_by_kind"].items(), key=lambda x: (-x[1], x[0]))
LIFT = [100 * t["lift"] for t in res.table]
LO, HI = min(-12, min(LIFT) - 4, 100 * res.v["lift"][1] - 4), max(40, max(LIFT) + 4, 100 * res.v["lift"][2] + 4)


def draw(ax, fs, bar):
    n, m, right = len(ROWS), res.v["lift"], HI + (HI - LO) * .2
    ax.axvline(0, color="#CFCFCF", lw=.8, zorder=1)
    ax.axvline(10, color=cs.PALETTE["warm_t1"], lw=1, ls=(0, (3, 2)), zorder=1)
    ax.text(10 + (HI - LO) * .012, -.62, bar, fontsize=fs - .6, color=cs.PALETTE["warm_t1"], ha="left", va="center")
    ax.text(right, -.62, "mean, points", fontsize=fs - .6, color=GREY, ha="right", va="center")
    for i, (k, x) in enumerate(ROWS):
        seen, step = Counter(), (HI - LO) / 110
        for v in sorted(100 * t["lift"] for t in res.table if t["kind"] == k):
            b = round(v / step)                                   # dots that would cover each other are set side by side, up and down
            j = seen[b] = seen[b] + 1
            ax.scatter([v], [i + (0 if j == 1 else (j // 2) * .13 * (-1 if j % 2 else 1))], s=13, color=PALE, edgecolor=IND, linewidth=.35, zorder=3)
        ax.scatter([100 * x], [i], s=34, marker="D", color=IND, zorder=5, lw=0)
        ax.text(right, i, V.pts(x), fontsize=fs, ha="right", va="center", color=INK)
    y = n + .25
    ax.plot([100 * m[1], 100 * m[2]], [y, y], color=IND, lw=2, zorder=3)
    ax.scatter([100 * m[0]], [y], s=52, marker="D", color=IND, zorder=4, lw=0)
    ax.text(right, y, f"{res.val['lift']} ({res.val['lift_ci']})", fontsize=fs, ha="right", va="center", color=INK, fontweight="bold")
    ax.set_yticks([*range(n), y]), ax.set_yticklabels([k[0].upper() + k[1:] for k, _ in ROWS] + ["All 77, with the 95% interval"], fontsize=fs)
    ax.get_yticklabels()[-1].set_fontweight("bold")
    ax.set_ylim(y + .6, -1), ax.set_xlim(LO, right)
    tk = [x for x in range(-100, 101, 20) if LO <= x <= HI]
    ax.set_xticks(tk), ax.set_xticklabels([str(x).replace("-", "\u2212") + (" points" if x == tk[-1] else "") for x in tk], fontsize=fs - .4)
    ax.tick_params(length=0, colors=INK), ax.grid(axis="x", color="#EAEAEA", lw=.5), ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_visible(False)


OUT.mkdir(parents=True, exist_ok=True)
fig = plt.figure(figsize=(7.5, 4.7))
cs.add_header(fig, "How much more often a brand is recommended on its own idea", "Points above its share on the ideas of the other lines in its category", "Dots: lines. Diamonds: means.")
y = 1 - .74 / fig.get_figheight()
fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=IND, lw=.6))
draw(fig.add_axes([.27, .115, .71, .69]), 8, "the bar: 10")
fig.text(cs.LEFT_X, cs._compute_positions(fig)[4], "Source: AIAS™ v0.85 | pre-registration v0.85-prereg-r1 | v85_verdicts.json | Third System™", fontsize=7, color=GREY, fontstyle="italic", ha="left", va="bottom")
fig.savefig(OUT / "chart_01_lift.pdf", **cs.SAVEFIG_PARAMS)
fig = plt.figure(figsize=(7.3, 2.95))
fig.text(0, .995, "How many points more often is a brand recommended on its own idea than on the ideas of others?", fontsize=9, fontweight="bold", color=INK, va="top")
draw(fig.add_axes([.25, .1, .74, .82]), 7.6, "our bar: 10")
fig.text(0, .005, "Source: Third System™, AIAS™ v0.85. A dot is one line, a diamond a mean. Only the bottom row was tested; the categories describe these answers.", fontsize=6.6, color=GREY)
fig.savefig(OUT / "brief_fig_01_lift.pdf", transparent=True)
print("two charts")
