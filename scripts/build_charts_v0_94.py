#!/usr/bin/env python3
"""The figure of the v0.94 paper and the chart of its report: the points of lead and of gap that are left on other questions, by category, from the scorer's file.
Written on December 25, 2026, before any answer of the test existed. An ending without figures has no chart.
Usage: build_charts_v0_94.py --style DIR --data DIR --out DIR [--released]      STYLE is the folder that holds chart_style.py"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
a = argparse.ArgumentParser()
a.add_argument("--style", required=True), a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
a = a.parse_args()
sys.dont_write_bytecode = True
sys.path[:0] = [a.style, str(ROOT / "papers/v0_94")]
import chart_style as cs  # noqa: E402
import kit_v0_94 as K  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import values_v0_94 as V  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

res = V.Result(a.data, a.released)
if res.h == "N":
    sys.exit("no chart: this ending has no figures")
cs.setup()
INK, GREY, IND, PALE, OUT = cs.BLACK, "#6E6E6E", cs.INDIGO, "#B9B2DC", a.out / "figs"
SIDES = [("Lead left, when one AI names a brand far more", res.v["by_category"], res.v["lead_left"], res.v["low"], res.v["high"], res.h), ("Gap left, when one AI names a brand far less", res.back["by_category"], res.back["gap_left"], res.back["low"], res.back["high"], res.b)]
ALL = [100 * x for s in SIDES for x in [*s[1].values(), *(z for z in s[2:5] if z is not None)]] or [0]
LO, HI = min(-5, min(ALL) - 2), max(25, max(ALL) + 2)
CATS = sorted(K.CATEGORIES.items(), key=lambda x: x[1])


def draw(fig, boxes, fs):
    for k, (box, (title, by, m, lo, hi, end)) in enumerate(zip(boxes, SIDES)):
        ax, n, right = fig.add_axes(box), len(CATS), HI + (HI - LO) * .27
        ax.plot([0, 0], [-.5, n + .8], color="#CFCFCF", lw=.8, zorder=1), ax.plot([10, 10], [-.5, n + .8], color=cs.PALETTE["warm_t1"], lw=1, ls=(0, (3, 2)), zorder=1)
        ax.text(LO, -1.75, title, fontsize=fs, fontweight="bold", color=INK, ha="left", va="center"), ax.text(10, -.85, "the bar: 10", fontsize=fs - .6, color=cs.PALETTE["warm_t1"], ha="center", va="center")
        for i, (c, _) in enumerate(CATS):
            if c in by:
                x = 100 * by[c]
                ax.plot([0, x], [i, i], color=PALE, lw=1.6, zorder=2), ax.scatter([x], [i], s=22, color=IND, lw=0, zorder=4)
            ax.text(right, i, K.pts(by[c]) if c in by else "too few", fontsize=fs - (0 if c in by else .6), ha="right", va="center", color=INK if c in by else GREY)
        y = n + .3
        if end != "T":
            ax.plot([100 * lo, 100 * hi], [y, y], color=IND, lw=2, zorder=3), ax.scatter([100 * m], [y], s=44, marker="D", color=IND, lw=0, zorder=4)
        ax.text(right, y, "not tested" if end == "T" else K.pts(m, (0, 10)), fontsize=fs, ha="right", va="center", color=INK, fontweight="bold")
        ax.set_yticks([*range(n), y]), ax.set_yticklabels([x for _, x in CATS] + ["All, with the 95% interval"] if not k else [""] * (n + 1), fontsize=fs)
        ax.get_yticklabels()[-1].set_fontweight("bold")
        ax.set_ylim(y + .6, -2.2), ax.set_xlim(LO, right)
        tk = [x for x in range(-100, 101, 10) if LO <= x <= HI]
        ax.set_xticks(tk), ax.set_xticklabels([str(x).replace("-", "\u2212") for x in tk], fontsize=fs - .4)
        ax.vlines(tk, -.5, n + .8, color="#EAEAEA", lw=.5, zorder=0), ax.tick_params(length=0, colors=INK)
        for s in ax.spines.values():
            s.set_visible(False)


OUT.mkdir(parents=True, exist_ok=True)
fig = plt.figure(figsize=(7.5, 5.2))
cs.add_header(fig, "How much of a large lead or gap is left on other questions", "Points, average over the finds of a category", "The bottom row is the test.")
y = 1 - .74 / fig.get_figheight()
fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=IND, lw=.6))
draw(fig, ([.23, .1, .37, .73], [.62, .1, .37, .73]), 7.8)
fig.text(cs.LEFT_X, cs._compute_positions(fig)[4], "Source: AIAS™ v0.94 | pre-registration v0.94-prereg-r1 | v94_verdicts.json | Third System™", fontsize=7, color=GREY, fontstyle="italic", ha="left", va="bottom")
fig.savefig(OUT / "chart_01_left.pdf", **cs.SAVEFIG_PARAMS)
fig = plt.figure(figsize=(7.3, 3.2))
draw(fig, ([.22, .095, .38, .9], [.62, .095, .38, .9]), 7.2)
fig.text(0, .005, "Source: Third System™, AIAS™ v0.94. Points left on the questions that weren't used to find the lead. Only the bottom row was tested.", fontsize=6.6, color=GREY)
fig.savefig(OUT / "brief_fig_01_left.pdf", transparent=True)
print("two charts")
