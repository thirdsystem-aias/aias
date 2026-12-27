#!/usr/bin/env python3
"""The figure of the v1.04 paper and the chart of its report: the points for a brand's own list against the leaders, by category, from the scorer's file.
Written on December 25, 2026, before any answer of the test existed. An ending without figures has no chart.
Usage: build_charts_v1_04.py --style DIR --data DIR --out DIR [--released]      STYLE is the folder that holds chart_style.py"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
a = argparse.ArgumentParser()
a.add_argument("--style", required=True), a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
a = a.parse_args()
sys.dont_write_bytecode = True
sys.path[:0] = [a.style, str(ROOT / "papers/v1_04")]
import chart_style as cs  # noqa: E402
import kit_v1_04 as K  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import values_v1_04 as V  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

res = V.Result(a.data, a.released)
if res.h == "N":
    sys.exit("no chart: this ending has no figures")
cs.setup()
INK, GREY, IND, PALE, OUT = cs.BLACK, "#6E6E6E", cs.INDIGO, "#B9B2DC", a.out / "figs"
ALL = [100 * x for x in [*res.v["by_category"].values(), *(z for z in (res.v["low"], res.v["high"]) if z is not None and res.h != "T")]] or [0]
LO, HI = min(-10, min(ALL) - 2), max(10, max(ALL) + 2)
CATS = sorted(K.CATEGORIES.items(), key=lambda x: x[1])


def draw(fig, boxes, fs):
    by, m, lo, hi, end = (*(res.v[x] for x in ("by_category", "points", "low", "high")), res.h)
    for k, box in enumerate(boxes):
        ax, n, right = fig.add_axes(box), len(CATS), HI + (HI - LO) * .12
        ax.plot([0, 0], [-.5, n + .8], color=cs.PALETTE["warm_t1"], lw=1, zorder=1)
        ax.text(0, -.9, "the bar: 0", fontsize=fs - .6, color=cs.PALETTE["warm_t1"], ha="center", va="center"), ax.text(LO, -1.75, "\u2190 the leaders come up more", fontsize=fs - .4, color=INK, ha="left", va="center"), ax.text(HI, -1.75, "the own list comes up more \u2192", fontsize=fs - .4, color=INK, ha="right", va="center")
        for i, (c, _) in enumerate(CATS):
            if c in by:
                x = 100 * by[c]
                ax.plot([0, x], [i, i], color=PALE, lw=1.6, zorder=2), ax.scatter([x], [i], s=22, color=IND, lw=0, zorder=4)
            ax.text(right, i, K.pts(by[c], (0,)) if c in by else "too few", fontsize=fs - (0 if c in by else .6), ha="right", va="center", color=INK if c in by else GREY)
        y = n + .3
        if end != "T":
            ax.plot([100 * lo, 100 * hi], [y, y], color=IND, lw=2, zorder=3), ax.scatter([100 * m], [y], s=44, marker="D", color=IND, lw=0, zorder=4)
        ax.text(right, y, "not tested" if end == "T" else K.pts(m, (0, 5)), fontsize=fs, ha="right", va="center", color=INK, fontweight="bold")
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
cs.add_header(fig, "Does a brand's own list tell more than the leaders?", "Points between the two names, average over a category", "The bottom row is the test.")
y = 1 - .74 / fig.get_figheight()
fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=IND, lw=.6))
draw(fig, ([.27, .1, .7, .73],), 7.8)
fig.text(cs.LEFT_X, cs._compute_positions(fig)[4], "Source: AIAS™ v1.04 | pre-registration v1.04-prereg-r1 | v104_verdicts.json | Third System™", fontsize=7, color=GREY, fontstyle="italic", ha="left", va="bottom")
fig.savefig(OUT / "chart_01_points.pdf", **cs.SAVEFIG_PARAMS)
fig = plt.figure(figsize=(7.3, 3.2))
draw(fig, ([.25, .095, .72, .9],), 7.2)
fig.text(0, .005, "Source: Third System™, AIAS™ v1.04. Points on the questions that weren't used to make the lists. Only the bottom row was tested.", fontsize=6.6, color=GREY)
fig.savefig(OUT / "brief_fig_01_points.pdf", transparent=True)
print("two charts")
