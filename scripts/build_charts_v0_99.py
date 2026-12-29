#!/usr/bin/env python3
"""The chart of the v0.99 paper and the one of its report. After a full result: order and typical move, on average and by category. After too few answers: how many categories could be used.
Usage: build_charts_v0_99.py --data DIR --out DIR --style DIR   (the folder that holds chart_style.py)"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
a = argparse.ArgumentParser()
a.add_argument("--data", required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--style", required=True)
a = a.parse_args()
sys.dont_write_bytecode = True
sys.path[:0] = [a.style, str(ROOT / "papers/v0_99")]
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import values_v0_99 as V  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
cs.setup()
INK, GREY, IND, PALE, WARM = cs.BLACK, "#6E6E6E", cs.INDIGO, "#B9B2DC", cs.PALETTE["warm_t1"]
res = V.Result(a.data)
MARK = "MADE-UP TEST. " if res.madeup else ""
full = res.key != "few"


def bare(ax, fs):
    ax.tick_params(length=0, colors=INK, labelsize=fs - .4), ax.grid(axis="x", color="#EAEAEA", lw=.5), ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_visible(False)


def panel(ax, fs, head, mean, vals, bar, said, scale, chance, show, names, lo, hi):
    """The average with its interval on top, then every category."""
    ys = [0] + [1.35 + i for i in range(len(vals))]
    ax.plot([scale * bar] * 2, [-.55, len(vals) + .95], color=WARM, lw=1.1, zorder=1)      # it stops under its words
    ax.plot([scale * mean[1], scale * mean[2]], [0, 0], color=PALE, lw=5, solid_capstyle="butt", zorder=2)
    ax.scatter([scale * mean[0]], [0], s=44, color=IND, zorder=4, lw=0)
    ax.scatter([scale * chance], [0], s=62, facecolor="none", edgecolor=GREY, lw=1, zorder=5)
    ax.scatter([scale * x for x in vals], ys[1:], s=24, color=IND, zorder=4, lw=0)
    ax.axhline(.7, color="#DDDDDD", lw=.5)
    for y, x in zip(ys, [mean[0]] + vals):
        ax.text(1, y, show(x), transform=ax.get_yaxis_transform(), fontsize=fs, ha="right", va="center", color=INK, fontweight="bold" if y == 0 else "normal")
    ax.set_yticks(ys), ax.set_yticklabels((["All categories"] + names) if names else [""] * len(ys), fontsize=fs)
    ax.get_yticklabels()[0].set_fontweight("bold")
    lo, hi = min(lo, scale * min(vals + [mean[1], chance])), max(hi, scale * max(vals + [mean[2], chance]))
    ax.set_xlim(lo - .03 * (hi - lo), hi + .2 * (hi - lo)), ax.set_ylim(ys[-1] + .6, -1.5)
    ax.set_xticks([x for x in ax.get_xticks() if lo - 1e-9 <= x <= (1 if scale == 1 else hi) + 1e-9])
    ax.text(0, -1.75, head, transform=ax.get_yaxis_transform(), fontsize=fs, fontweight="bold", color=INK, ha="left", va="bottom")
    ax.text(scale * bar, -.62, said, fontsize=fs - .5, color=WARM, ha="center", va="bottom")
    bare(ax, fs)


def two(fig, fs, bottom, top):
    names = [V.K.NAMES[c] for c, _ in res.rows]
    b, v = res.v["beside"]["chance_alone"], res.v
    h = top - bottom
    panel(fig.add_axes([.17, bottom, .39, h]), fs, "Order of the brands (1 is the same)", v["order"], [x["order"] for _, x in res.rows], V.K.ORDER, "yes needs 0.70", 1, b["order"], V.rho, names, 0, 1)
    panel(fig.add_axes([.61, bottom, .38, h]), fs, "Points the typical brand moves", v["move"], [x["move"] for _, x in res.rows], V.K.MOVE, "yes needs 15 or less", 100, b["move"], V.pts, None, 0, 30)


def bars(ax, fs):
    n, need = len(res.cats), int(res.val["n_need"])
    ax.barh(0, n, height=.5, color=PALE, zorder=2)
    ax.text(1.14 * len(res.asked), 0, f"{n} of {len(res.asked)}", fontsize=fs + .5, ha="right", va="center", color=INK, fontweight="bold")
    ax.plot([need, need], [-.36, .36], color=WARM, lw=1.4, zorder=4), ax.text(need, -.4, f"bar: {need}", fontsize=fs - .6, color=WARM, ha="center", va="bottom")
    ax.set_yticks([0]), ax.set_yticklabels(["Categories with enough answers"], fontsize=fs)
    ax.set_ylim(.5, -.85), ax.set_xlim(0, 1.15 * len(res.asked)), ax.set_xticks(range(0, len(res.asked) + 1, 2))
    bare(ax, fs)


a.out.mkdir(parents=True, exist_ok=True)
HEAD = {True: "Words shoppers typed into Amazon against our questions", False: "What the rule asked for and what came out"}[full]
SUB = {True: "The thick line is the 95% interval, and the open circle is what chance alone would give", False: "Every AI had to answer 90% of a category’s main questions"}[full]
if full:
    fig = plt.figure(figsize=(7.5, 2.4 + .26 * len(res.rows)))
    cs.add_header(fig, HEAD.replace("our questions", "the program’s questions"), "Brands named by three AI models, by category", SUB)
    H = fig.get_figheight()
    fig.add_artist(Line2D([cs.LEFT_X, .985], [1 - .74 / H] * 2, transform=fig.transFigure, color=IND, lw=.6))
    two(fig, 8, .55 / H, 1 - 1.12 / H)
    fig.text(cs.LEFT_X, cs._compute_positions(fig)[4], MARK + "Source: AIAS™ v0.99 | pre-registration v0.99-prereg-r1 | v99_verdicts.json | searches: Amazon | Third System™", fontsize=7, color=GREY, fontstyle="italic", ha="left", va="bottom")
    fig.savefig(a.out / "chart_01.pdf", **cs.SAVEFIG_PARAMS)
fig = plt.figure(figsize=(7.3, 1.6 + .2 * len(res.rows) if full else 1.45))
h = fig.get_figheight()
fig.text(0, .995, HEAD, fontsize=9, fontweight="bold", color=INK, va="top")
fig.text(0, 1 - .2 / h, SUB, fontsize=7.4, color=GREY, va="top")
two(fig, 7.2, .36 / h, 1 - .66 / h) if full else bars(fig.add_axes([.28, .34 / h, .72, (h - .72) / h]), 8)
fig.text(0, .005, MARK + "Source: Third System™, AIAS™ v0.99. Searches: Amazon’s public file. " + ("Only the first row has a test. The orange lines were set before the first question." if full else "The orange line was set before the first question."), fontsize=6.6, color=GREY)
fig.savefig(a.out / "brief_fig_01.pdf", transparent=True)
print("charts:", "categories" if full else "stop")
