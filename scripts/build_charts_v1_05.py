#!/usr/bin/env python3
"""The figures of the v1.05 paper and the chart of its report, from the scorer's files: places kept by the usual five by kind of question, and the gap by category.
Written after the result, as the draft of December 25, 2026 had planned them. Usage: build_charts_v1_05.py --style DIR --data DIR --out DIR --released"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
a = argparse.ArgumentParser()
a.add_argument("--style", required=True), a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
a = a.parse_args()
sys.dont_write_bytecode = True
sys.path[:0] = [a.style, str(ROOT / "papers/v1_05")]
import chart_style as cs  # noqa: E402
import kit_v1_05 as K  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import values_v1_05 as V  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

res = V.Result(a.data, a.released)
cs.setup()
INK, GREY, IND, PALE, OUT = cs.BLACK, "#6E6E6E", cs.INDIGO, "#B9B2DC", a.out / "figs"
WHO = {"everyday": ("Everyday questions", "one writer, a Claude model"), "special": ("Special need", "the two other writers"), "money": ("Money, no special need", "the same two writers"), "other": ("Neither need nor money", "the same two writers"),
       "grid": ("Fixed grid with a price in each", "built by rule"), "grid, something different": ("Grid: “not what everybody picks”", "built by rule")}


def kinds(fig, box, fs):
    ax, by = fig.add_axes(box), res.b["places_kept_by_kind"]
    for i, (k, (name, who)) in enumerate(WHO.items()):
        x, strong = by[k], k in ("everyday", "special")
        ax.plot([max(x["low"], 0), x["high"]], [i, i], color=IND if strong else PALE, lw=2.4, zorder=2), ax.scatter([x["mean"]], [i], s=40, color=IND, lw=0, zorder=4)
        ax.text(-.12, i - .17, name, fontsize=fs, color=INK, ha="right", va="center", fontweight="bold" if strong else "normal"), ax.text(-.12, i + .21, who, fontsize=fs - .8, color=GREY, ha="right", va="center")
        ax.text(5.45, i, K.safe(x["mean"], 1), fontsize=fs, color=INK, ha="right", va="center", fontweight="bold" if strong else "normal")
    ax.set_yticks([]), ax.set_ylim(len(WHO) - .5, -.6), ax.set_xlim(0, 5.45), ax.set_xticks(range(6)), ax.set_xticklabels(range(6), fontsize=fs - .4)
    ax.vlines(range(6), -.5, len(WHO) - .5, color="#EAEAEA", lw=.5, zorder=0), ax.tick_params(length=0, colors=INK)
    for s in ax.spines.values():
        s.set_visible(False)


def gaps(fig, box, fs):
    ax, n = fig.add_axes(box), len(res.rows)
    for i, (name, _, _, d, _) in enumerate(res.rows):
        ax.plot([0, d], [i, i], color=PALE, lw=1.6, zorder=2), ax.scatter([d], [i], s=22, color=IND, lw=0, zorder=4), ax.text(3.7, i, K.safe(d, 1), fontsize=fs, ha="right", va="center", color=INK)
    y, v = n + .3, res.v
    ax.plot([v["low"], v["high"]], [y, y], color=IND, lw=2, zorder=3), ax.scatter([v["door"]], [y], s=44, marker="D", color=IND, lw=0, zorder=4), ax.text(3.7, y, K.safe(v["door"], 1), fontsize=fs, ha="right", va="center", fontweight="bold", color=INK)
    ax.plot([1, 1], [-.5, n + .8], color=cs.PALETTE["warm_t1"], lw=1, ls="--", zorder=1), ax.text(1, -.9, "the bar: 1 place", fontsize=fs - .6, color=cs.PALETTE["warm_t1"], ha="center", va="center")
    ax.set_yticks([*range(n), y]), ax.set_yticklabels([r[0] for r in res.rows] + ["All, with the 95% interval"], fontsize=fs), ax.get_yticklabels()[-1].set_fontweight("bold")
    ax.set_ylim(y + .6, -1.4), ax.set_xlim(0, 3.7), ax.set_xticks(range(4)), ax.set_xticklabels(range(4), fontsize=fs - .4)
    ax.vlines(range(4), -.5, n + .8, color="#EAEAEA", lw=.5, zorder=0), ax.tick_params(length=0, colors=INK)
    for s in ax.spines.values():
        s.set_visible(False)


def paper(name, title, sub, note, draw, height):
    fig = plt.figure(figsize=(7.5, height))
    cs.add_header(fig, title, sub, note)
    y = 1 - .74 / fig.get_figheight()
    fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=IND, lw=.6))
    draw(fig, [.32, .12, .65, .7], 7.8)
    fig.text(cs.LEFT_X, cs._compute_positions(fig)[4], "Source: AIAS™ v1.05 | pre-registration v1.05-prereg-r1 | v105_verdicts.json | Third System™", fontsize=7, color=GREY, fontstyle="italic", ha="left", va="bottom")
    fig.savefig(OUT / name, **cs.SAVEFIG_PARAMS)


OUT.mkdir(parents=True, exist_ok=True)
paper("chart_01_kinds.pdf", "How many of five places do the usual five hold?", "Average over the categories, with the 95% interval, by kind of question", "The test compares the first row with the second, and then the second with the third and fourth.", kinds, 4.4)
paper("chart_02_gap.pdf", "The gap by category", "Places held with everyday questions less places held with a special need", "The bottom row is the first part of the test. No category has a verdict of its own.", gaps, 5.2)
fig = plt.figure(figsize=(7.3, 2.9))
fig.text(0, .975, "How many of the five places do the usual five brands hold?", fontsize=8, color=INK, fontweight="bold", ha="left", va="top")
kinds(fig, [.3, .13, .69, .79], 7.4)
fig.text(0, .008, "Source: Third System™, AIAS™ v1.05. Averages over up to 16 categories, with 95% intervals. The usual five are the brands named most with everyday questions.", fontsize=6.6, color=GREY)
fig.savefig(OUT / "brief_fig_01_kinds.pdf", transparent=True)
print("three charts")
