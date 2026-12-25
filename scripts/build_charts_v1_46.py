#!/usr/bin/env python3
"""The figure of the v1.46 paper and the chart of its brief: the move of the share of mentions against that of the plain share, by category, from the scorer's file. Written on December 25, 2026, before the study was
scored. A study without a readable result has no chart.
Usage: build_charts_v1_46.py --style DIR --data DIR --out DIR [--released]      STYLE is the folder that holds chart_style.py"""
import argparse
import sys
from math import log
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
a = argparse.ArgumentParser()
a.add_argument("--style", required=True), a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
a = a.parse_args()
sys.dont_write_bytecode = True
sys.path[:0] = [a.style, str(ROOT / "papers/v1_46")]
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import values_v1_46 as V  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

res = V.Result(a.data, a.released)
if res.h not in "CFU":
    print("no chart: no figure is read")
    sys.exit()
cs.setup()
INK, GREY, IND, PALE, WARM, OUT = cs.BLACK, "#6E6E6E", cs.INDIGO, "#908EC5", cs.PALETTE["warm_t1"], a.out / "figs"
ALL = [r["ratio"] for r in res.rows] + [res.m["low"], res.m["high"]]
LO, HI = min(log(.6), log(min(ALL)) - .06), max(log(1.15), log(max(ALL)) + .05)


def draw(ax, fs):
    n, right = len(res.rows), HI + (HI - LO) * .22
    ax.axvline(0, color="#BDBDBD", lw=.9, zorder=1), ax.axvline(log(V.BAR), color=WARM, lw=1, ls=(0, (3, 2)), zorder=1)
    ax.text(log(V.BAR) - (HI - LO) * .012, -.85, "our bar: 0.90", fontsize=fs - .6, color=WARM, ha="right", va="center")
    ax.text((HI - LO) * .012, -.85, "1: both move alike", fontsize=fs - .6, color=GREY, ha="left", va="center")
    for i, r in enumerate(res.rows):
        x = log(r["ratio"])
        ax.plot([0, x], [i, i], color=PALE, lw=1.4, zorder=2, solid_capstyle="butt")
        ax.scatter([x], [i], s=24, color=IND, zorder=3, lw=0)
        ax.text(right, i, V.fig(r["ratio"]), fontsize=fs, ha="right", va="center", color=INK)
    y = n + .35
    ax.plot([log(res.m["low"]), log(res.m["high"])], [y, y], color=IND, lw=2, zorder=3)
    ax.scatter([log(res.m["ratio"])], [y], s=46, marker="D", color=IND, zorder=4, lw=0)
    ax.text(right, y, f"{res.val['ratio']} ({res.val['ci']})", fontsize=fs, ha="right", va="center", color=INK, fontweight="bold", bbox=dict(facecolor="white", edgecolor="none", pad=.8), zorder=6)
    ax.set_yticks([*range(n), y]), ax.set_yticklabels([r["name"] for r in res.rows] + ["Average, 95% interval"], fontsize=fs)
    ax.get_yticklabels()[-1].set_fontweight("bold")
    ax.set_ylim(y + .7, -1.4), ax.set_xlim(LO, right)
    tk = [x for x in (.05, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1, 1.1, 1.2, 1.4, 1.7, 2, 3, 5) if LO <= log(x) <= HI]
    keep = []
    for x in sorted(tk, key=lambda x: (x != 1, x != .5, x != 2, abs(log(x)))):          # ticks that would touch each other are left out
        if all(abs(log(x) - log(k)) > (HI - LO) * .055 for k in keep):
            keep.append(x)
    tk = sorted(keep)
    ax.set_xticks([log(x) for x in tk]), ax.set_xticklabels([f"{x:g}" for x in tk], fontsize=fs - .4)
    ax.tick_params(length=0, colors=INK), ax.grid(axis="x", color="#EAEAEA", lw=.5), ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_visible(False)


OUT.mkdir(parents=True, exist_ok=True)
fig = plt.figure(figsize=(7.5, 4.2))
cs.add_header(fig, "Share of mentions against share of answers when the questions change", "The move of the share of mentions divided by the move of the share of answers", "Below 1 the share of mentions moves less. Only the average was tested.")
y = 1 - .74 / fig.get_figheight()
fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=IND, lw=.6))
draw(fig.add_axes([.27, .115, .71, .68]), 8)
fig.text(cs.LEFT_X, cs._compute_positions(fig)[4], "Source: AIAS™ v1.46 | pre-registration v1.46-prereg-r1 | Third System™", fontsize=7, color=GREY, fontstyle="italic", ha="left", va="bottom")
fig.savefig(OUT / "chart_01_mentions.pdf", **cs.SAVEFIG_PARAMS)
fig = plt.figure(figsize=(7.3, 2.65))
fig.text(0, .995, "How much does share of mentions move, against share of answers, when the questions change?", fontsize=9, fontweight="bold", color=INK, va="top")
draw(fig.add_axes([.25, .1, .74, .83]), 7.4)
fig.text(0, .003, "Source: Third System™, AIAS™ v1.46. Under 1, share of mentions moves less. Only the bottom row was tested.", fontsize=6.6, color=GREY)
fig.savefig(OUT / "brief_fig_01.pdf", transparent=True)
print("two charts")
