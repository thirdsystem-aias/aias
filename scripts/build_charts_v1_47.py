#!/usr/bin/env python3
"""The figure of the v1.47 paper and the chart of its report: how far the figure for the same price and the brand's average miss, by category, from the scorer's file.
Written on December 25, 2026, before any answer of the test existed. An ending without figures has no chart.
Usage: build_charts_v1_47.py --style DIR --data DIR --out DIR [--released]      STYLE is the folder that holds chart_style.py"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
a = argparse.ArgumentParser()
a.add_argument("--style", required=True), a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
a = a.parse_args()
sys.dont_write_bytecode = True
sys.path[:0] = [a.style, str(ROOT / "papers/v1_47")]
import chart_style as cs  # noqa: E402
import kit_v1_47 as K  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import values_v1_47 as V  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

res = V.Result(a.data, a.released)
if res.h in "TN":
    sys.exit("no chart: this ending has no figures")
cs.setup()
INK, GREY, IND, PALE, OUT = cs.BLACK, "#6E6E6E", cs.INDIGO, "#B9B2DC", a.out / "figs"
ROWS = sorted(((K.CATEGORIES[c], r["same_kind"], r["average"]) for c, r in res.v["by_category"].items()), key=lambda r: (r[1] - r[2], r[0]))
M = res.v["miss_points"]
HI = max(max(r[1:]) for r in ROWS) * 1.05


def draw(ax, fs, label):
    n, right = len(ROWS), HI * 1.2
    for i, (name, s, b) in enumerate([*ROWS, ("All categories", M["same_kind"], M["average"])]):
        y, big = i + (.35 if i == n else 0), i == n
        ax.plot([s, b], [y, y], color=IND if big else "#CFCBE3", lw=2 if big else 1.6, zorder=2, solid_capstyle="round")
        ax.scatter([b], [y], s=40 if big else 22, facecolor="white", edgecolor=IND, linewidth=1.1, zorder=3)
        ax.scatter([s], [y], s=40 if big else 22, color=IND, lw=0, zorder=4)
        ax.text(right, y, f"{K.safe(s, 1)} / {K.safe(b, 1)}", fontsize=fs, ha="right", va="center", color=INK, fontweight="bold" if big else "normal")
    ax.text(right, -.95, label, fontsize=fs - .5, color=GREY, ha="right", va="center")
    ax.scatter([HI * .012], [-.95], s=20, color=IND, lw=0, clip_on=False), ax.text(HI * .03, -.95, "same price", fontsize=fs - .3, va="center", color=INK)
    x = .24 * HI
    ax.scatter([x], [-.95], s=20, facecolor="white", edgecolor=IND, linewidth=1.1, clip_on=False), ax.text(x + HI * .018, -.95, "average over all our questions", fontsize=fs - .3, va="center", color=INK)
    ax.set_yticks([*range(n), n + .35]), ax.set_yticklabels([r[0] for r in ROWS] + ["All categories"], fontsize=fs)
    ax.get_yticklabels()[-1].set_fontweight("bold")
    ax.set_ylim(n + .95, -1.5), ax.set_xlim(0, right)
    step = 5 if HI < 45 else 10
    tk = list(range(0, int(HI) + 1, step))
    ax.set_xticks(tk), ax.set_xticklabels([str(x) + (" points" if x == tk[-1] else "") for x in tk], fontsize=fs - .4)
    ax.tick_params(length=0, colors=INK), ax.grid(axis="x", color="#EAEAEA", lw=.5), ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_visible(False)


OUT.mkdir(parents=True, exist_ok=True)
fig = plt.figure(figsize=(7.5, 5.2))
cs.add_header(fig, "How far each figure misses a brand's share on other writers' price questions", "Average distance in points, by category. Left is better", "The bottom row is the main test.")
y = 1 - .74 / fig.get_figheight()
fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=IND, lw=.6))
draw(fig.add_axes([.19, .1, .79, .72]), 8, "same price / average")
fig.text(cs.LEFT_X, cs._compute_positions(fig)[4], "Source: AIAS™ v1.47 | pre-registration v1.47-prereg-r1 | v147_verdicts.json | Third System™", fontsize=7, color=GREY, fontstyle="italic", ha="left", va="bottom")
fig.savefig(OUT / "chart_01_miss.pdf", **cs.SAVEFIG_PARAMS)
fig = plt.figure(figsize=(7.3, 3.2))
fig.text(0, .995, "How many points off is a share by price, and how many the average? Left is better", fontsize=9, fontweight="bold", color=INK, va="top")
draw(fig.add_axes([.17, .095, .82, .84]), 7.2, "same price / average")
fig.text(0, .005, "Source: Third System™, AIAS™ v1.47. Distance from the share on other writers' price questions. Only the bottom row was tested.", fontsize=6.6, color=GREY)
fig.savefig(OUT / "brief_fig_01_miss.pdf", transparent=True)
print("two charts")
