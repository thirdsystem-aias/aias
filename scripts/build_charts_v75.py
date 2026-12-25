#!/usr/bin/env python3
"""The figures of the v0.75 paper and the chart of its report, designed on December 24, 2026, before any answer of the study was read. Titles say what is plotted and never the
verdict, so they fit every outcome. Usage: build_charts_v75.py --data DIR --out DIR [--released]"""
import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "papers/v0_75"), str(ROOT / "osf/v75/scripts")]
import chart_style as cs  # noqa: E402
import score_v0_75 as S  # noqa: E402
import values_v0_75 as V  # noqa: E402
cs.setup()
INK, GREY, IND, PALE = cs.BLACK, "#6E6E6E", cs.INDIGO, "#B9B2DC"
SRC = "Source: AIAS™ v0.75 | pre-registration v0.75-prereg-r1 | {} | Third System™"
SIZES = (6, 12, 24, 36)


def finish(fig, out, name, title, sub, desc, files):
    cs.add_header(fig, title, sub, desc)
    y = 1 - .74 / fig.get_figheight()
    fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=IND, lw=.6))
    fig.text(cs.LEFT_X, cs._compute_positions(fig)[4], SRC.format(files), fontsize=7, color=GREY, fontstyle="italic", ha="left", va="bottom")
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.pdf", **cs.SAVEFIG_PARAMS)
    plt.close(fig)
    print("wrote", out / f"{name}.pdf")


def two_sets(res, out):
    """Each brand under the bank and under the 28 questions of the two other authors, by category; the count inside has to be the registered one."""
    C, _ = S.cubes(S.read(res.dir / "v75_coded.csv"), S.read(V.STUDY / "prereg/brands_v0_75.csv"))
    oth, inside, n = S.other_questions(), 0, 0
    use = [c for c in S.K.CONSUMER if S.K.CATEGORIES[c][0] not in res.left_out]
    fig, axs = plt.subplots(1, len(use), figsize=(7.5, 3.75), sharex=True, sharey=True, squeeze=False)
    for ax, c in zip(axs[0], use):
        x, q = C[c]["bank"].mean((1, 2, 3)), C[c]["bank"].shape[1]
        y = np.array([oth[c][u].mean() for u in C[c]["units"]])
        p = (q * x + 28 * y) / (q + 28)
        w = (p > 0) & (p < 1)
        ok = np.abs(x - y) <= S.K.Z * np.sqrt(res.k * p * (1 - p) * (1 / q + 1 / 28)) + 1e-12
        inside, n = inside + int((ok & w).sum()), n + int(w.sum())
        ax.plot([0, 100], [0, 100], color="#CFCFCF", lw=.8, zorder=1)
        ax.scatter(100 * x[w & ok], 100 * y[w & ok], s=24, color=IND, alpha=.75, lw=0, zorder=3, clip_on=False)
        ax.scatter(100 * x[w & ~ok], 100 * y[w & ~ok], s=24, facecolor="white", edgecolor=cs.PALETTE["warm_t1"], lw=1.2, zorder=4, clip_on=False)
        ax.set_xlim(-3, 103), ax.set_ylim(-3, 103), ax.set_aspect("equal"), ax.set_xticks([0, 50, 100]), ax.set_yticks([0, 50, 100])
        ax.set_xticklabels(["0%", "50%", "100%"], fontsize=7.4), ax.set_yticklabels(["0%", "50%", "100%"], fontsize=7.4)
        ax.grid(True, color="#EAEAEA", lw=.6), ax.set_axisbelow(True), ax.tick_params(length=0, colors=INK)
        t = S.K.CATEGORIES[c][0]
        ax.set_title(f"{t[0].upper() + t[1:]}: {int((ok & w).sum())} of {int(w.sum())} inside", fontsize=8.2, loc="left", fontweight="bold", pad=5)
    assert (inside, n) == (int(res.val["inside"]), int(res.val["n_t"])), "the chart doesn't give the registered count"
    fig.subplots_adjust(top=.74, bottom=.17, left=.105, right=.985, wspace=.1)
    fig.text(.545, .085, "share of answers under this study's 36 questions", fontsize=7.8, ha="center", color=INK)
    fig.text(.012, .455, "share under the other authors' 28", fontsize=7.8, rotation=90, va="center", color=INK)
    finish(fig, out, "chart_01_two_sets", "The same brands under two sets of questions", "One circle a brand; on the line, both sets give the same share", "Filled: inside the margin. Open: outside it.", "v75_coded.csv, other_questions_v0_75.csv")


def ranges(ax, res, fs):
    wide = res.st > 0
    for i, q in enumerate(SIZES):
        lo, hi = (100 * x for x in V.margin(.5, res.k, q, res.st))
        ax.barh([-i], [hi - lo], left=[lo], height=.5, color=IND, zorder=2)
        if wide:
            a, b = (100 * x for x in V.margin(.5, res.k, q))
            ax.barh([-i], [b - a], left=[a], height=.5, color=PALE, zorder=3)
        ax.text(lo - 1.2, -i, f"{V.rnd(lo, 0)}%", ha="right", va="center", fontsize=fs, color=INK), ax.text(hi + 1.2, -i, f"{V.rnd(hi, 0)}%", ha="left", va="center", fontsize=fs, color=INK)
    ax.axvline(50, color="white", lw=1, zorder=4)
    ax.set_yticks([-i for i in range(4)]), ax.set_yticklabels([f"{q} questions" for q in SIZES], fontsize=fs), ax.set_xlim(0, 100), ax.set_xticks([])
    ax.tick_params(length=0, colors=INK)
    for s in ax.spines.values():
        s.set_visible(False)
    return wide


NOTE = {True: "Dark: the margin to print. Pale: the first margin, which leaves out who wrote the questions.", False: "The margin covers other questions of the same kind."}


def margins(res, out):
    fig = plt.figure(figsize=(7.5, 3.1))
    w = ranges(fig.add_axes([.15, .13, .82, .56]), res, 8)
    finish(fig, out, "chart_02_margins", "The margin of a brand named in half of the answers", "By the number of questions behind the share", NOTE[w], "v75_verdicts.json")


def report(res, out):
    out.mkdir(parents=True, exist_ok=True)
    fig = plt.figure(figsize=(7.3, 2.3))
    fig.text(0, .995, "AI names your brand in half of the answers. How far could that move with other questions?", fontsize=9, fontweight="bold", color=INK, va="top")
    ax = fig.add_axes([.11, .1, .87, .68])
    fig.text(0, .895, NOTE[ranges(ax, res, 7.8)], fontsize=7, color=IND, va="top")
    fig.text(0, .012, "95% margin, average over many sets of questions. Source: Third System™, AIAS™ v0.75, three AI models, web search off.", fontsize=6.6, color=GREY)
    fig.savefig(out / "brief_fig_01_margin.pdf", transparent=True)
    plt.close(fig)
    print("wrote", out / "brief_fig_01_margin.pdf")


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--data", required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
    a = a.parse_args()
    r = V.Result(a.data, a.released)
    if r.short:
        sys.exit("The study gives no result by its own rule: no figure is made")
    if (r.dir / "v75_coded.csv").exists() or not r.madeup:
        two_sets(r, a.out)
    margins(r, a.out), report(r, a.out / "brief")
