#!/usr/bin/env python3
"""The figure of the v1.45 paper and the chart of its brief: the number of the test by category, from the scorer's file. Written on December 25, 2026, before the study had a
result. A study without a readable result has no chart.
Usage: build_charts_v1_45.py --style DIR --data DIR --out DIR [--released]      STYLE is the folder that holds chart_style.py"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
a = argparse.ArgumentParser()
a.add_argument("--style", required=True), a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
a = a.parse_args()
sys.dont_write_bytecode = True
sys.path[:0] = [a.style, str(ROOT / "papers/v1_45")]
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import values_v1_45 as V  # noqa: E402
from kit_v1_45 import MINUS, pct  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

res = V.Result(a.data, a.released)
if res.h not in "CFU":
    print("no chart: no figure is read")
    sys.exit()
cs.setup()
INK, GREY, IND, PALE, WARM, OUT = cs.BLACK, "#6E6E6E", cs.INDIGO, "#908EC5", cs.PALETTE["warm_t1"], a.out / "figs"
M = res.v[V.TEST]
ALL = [100 * r["gain"] for r in res.rows] + [100 * M["low"], 100 * M["high"]]
LO, HI = min(-20, min(ALL) - 6), max(35, max(ALL) + 4)


def draw(ax, fs):
    n, right = len(res.rows), HI + (HI - LO) * .2
    ax.axvline(0, color=WARM, lw=1, ls=(0, (3, 2)), zorder=1)
    for x, s, ha in ((-(HI - LO) * .012, "24 by one writer miss less", "right"), ((HI - LO) * .012, "12 shared questions miss less", "left")):
        ax.text(x, -.85, s, fontsize=fs - .6, color=WARM, ha=ha, va="center")
    for i, r in enumerate(res.rows):
        x = 100 * r["gain"]
        ax.plot([0, x], [i, i], color=PALE, lw=1.4, zorder=2, solid_capstyle="butt")
        ax.scatter([x], [i], s=22, color=IND, zorder=3, lw=0)
        ax.text(right, i, pct(r["gain"], (0,)), fontsize=fs, ha="right", va="center", color=INK)
    y = n + .5
    ax.plot([100 * M["low"], 100 * M["high"]], [y, y], color=IND, lw=2, zorder=3)
    ax.scatter([100 * M["value"]], [y], s=46, marker="D", color=IND, zorder=4, lw=0)
    ax.text(right, y, f"{res.val['gain']} ({res.val['gain_ci']})", fontsize=fs, ha="right", va="center", color=INK, fontweight="bold", bbox=dict(facecolor="white", edgecolor="none", pad=.8), zorder=6)
    ax.set_yticks([*range(n), y]), ax.set_yticklabels([r["name"] for r in res.rows] + ["Mean, 95% interval"], fontsize=fs)
    ax.get_yticklabels()[-1].set_fontweight("bold")
    ax.set_ylim(y + .8, -1.5), ax.set_xlim(LO, right)
    step = next(s for s in (10, 20, 50, 100, 200, 500) if (HI - LO) / s < 9)
    tk = [x for x in range(-50 * step, 50 * step, step) if LO <= x <= HI]
    ax.set_xticks(tk), ax.set_xticklabels([str(x).replace("-", MINUS) + "%" for x in tk], fontsize=fs - .4)
    ax.tick_params(length=0, colors=INK), ax.grid(axis="x", color="#EAEAEA", lw=.5), ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_visible(False)


OUT.mkdir(parents=True, exist_ok=True)
fig = plt.figure(figsize=(7.5, 5.3))
cs.add_header(fig, "Twelve questions by three writers against 24 by one", "Squared miss of the 24 less that of the 12, in % of one writer's squared miss with 12 questions", "The 24 are calculated. Only the mean was tested.")
y = 1 - .74 / fig.get_figheight()
fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=IND, lw=.6))
draw(fig.add_axes([.2, .1, .78, .74]), 8)
fig.text(cs.LEFT_X, cs._compute_positions(fig)[4], "Source: AIAS™ v1.45 | pre-registration v1.45-prereg-r1 | answers of AIAS™ v0.80 | Third System™", fontsize=7, color=GREY, fontstyle="italic", ha="left", va="bottom")
fig.savefig(OUT / "chart_01_writers.pdf", **cs.SAVEFIG_PARAMS)
fig = plt.figure(figsize=(7.3, 3.2))
fig.text(0, .995, "Are 12 questions shared among three writers worth more than 24 by one?", fontsize=9, fontweight="bold", color=INK, va="top")
draw(fig.add_axes([.17, .085, .82, .855]), 7.4)
fig.text(0, .003, "Source: Third System™, AIAS™ v1.45. In % of one writer’s squared miss with 12 questions. The 24 are calculated. Only the bottom row was tested.", fontsize=6.6, color=GREY)
fig.savefig(OUT / "brief_fig_01.pdf", transparent=True)
print("two charts")
