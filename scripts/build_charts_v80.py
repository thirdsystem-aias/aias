#!/usr/bin/env python3
"""The two figures of the v0.80 paper, designed on December 24, 2026, before any answer of the study existed. Titles say what is plotted and never the
verdict, so they fit every outcome.   build_charts_v80.py --study osf/v80 --second second.json --release release.json --out DIR"""
import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "papers/v0_80")]
import chart_style as cs  # noqa: E402
import fill_paper_v0_80 as F  # noqa: E402
cs.setup()
INK, GREY, IND, PALE = cs.BLACK, "#6E6E6E", cs.INDIGO, "#B9B2DC"
SRC = "Source: AIAS™ v0.80 | pre-registration v0.80-prereg-r1 | {} | Third System™"


def finish(fig, out, name, title, sub, desc, files):
    cs.add_header(fig, title, sub, desc)
    y = 1 - .74 / fig.get_figheight()
    fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=IND, lw=.6))
    fig.text(cs.LEFT_X, cs._compute_positions(fig)[4], SRC.format(files), fontsize=7, color=GREY, fontstyle="italic", ha="left", va="bottom")
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.pdf", **cs.SAVEFIG_PARAMS)
    plt.close(fig)
    print("wrote", out / f"{name}.pdf")


def first_name(s, out):
    T, m = s.T, s.T["mixed_writers"]
    rows = [("Another writer's 12 questions", T["H_NumberOne"]["same_first"], T["H_NumberOne"]["low"], T["H_NumberOne"]["high"], .8), ("12 questions mixed from all writers", m["same_first"], None, None, None),
            ("Another AI model", T["H_One"]["share"], T["H_One"]["low"], T["H_One"]["high"], .5)]
    fig, ax = plt.subplots(figsize=(7.5, 2.9))
    for i, (name, v, lo, hi, bar) in enumerate(rows):
        if bar:
            ax.plot([bar, bar], [-i - .33, -i + .33], color=GREY, lw=1, ls=(0, (3, 2)), zorder=2)
            ax.text(bar + .008, -i + .24, "bar", fontsize=7, color=GREY)
        if lo is not None:
            ax.plot([max(lo, 0), min(hi, 1)], [-i, -i], color=IND, lw=1.6, zorder=3)
        ax.scatter([v], [-i], s=42, color=IND, zorder=4, clip_on=False)
        ax.text(v, -i - .34, F.f2(v, *([bar] if bar else [])), fontsize=8.2, ha="center", va="center", fontweight="bold", color=INK)
    ax.set_yticks([0, -1, -2]), ax.set_yticklabels([r[0] for r in rows], fontsize=8.2), ax.set_xlim(0, 1), ax.set_ylim(-2.6, .5)
    ax.set_xticks([0, .2, .4, .6, .8, 1]), ax.set_xticklabels(["0", "0.2", "0.4", "0.6", "0.8", "1"], fontsize=7.6), ax.grid(True, axis="x", color="#EAEAEA", lw=.6), ax.set_axisbelow(True), ax.tick_params(length=0, colors=INK)
    fig.subplots_adjust(top=.70, bottom=.17, left=.285, right=.97)
    finish(fig, out, "chart_01_first_name", "How often the number one stayed the same", "Share of comparisons, averaged over categories", "Lines: 95% intervals. The mixed lists have no registered test.", "v80_verdicts.json")


def shares(s, out):
    fig, ax = plt.subplots(figsize=(7.5, 5.6))
    for i, c in enumerate(s.use):
        for r in (r for r in s.rows if r["category"] == c and float(r["share_pct"]) >= F.FLOOR):
            top, x = r["brand"] in s.top[c], float(r["share_pct"])
            ax.scatter([x], [-i], s=34 if top else 26, facecolor=IND if top else "white", edgecolor=IND if top else PALE, lw=1.1, alpha=.85, zorder=4 if top else 3, clip_on=False)
    ax.set_yticks([-i for i in range(len(s.use))]), ax.set_yticklabels([F.CATS[c] for c in s.use], fontsize=8.2), ax.set_xlim(0, 100), ax.set_ylim(-len(s.use) + .4, .6)
    ax.set_xticks([0, 20, 40, 60, 80, 100]), ax.set_xticklabels([f"{x}%" for x in (0, 20, 40, 60, 80, 100)], fontsize=7.6), ax.grid(True, color="#EAEAEA", lw=.6), ax.set_axisbelow(True), ax.tick_params(length=0, colors=INK)
    fig.subplots_adjust(top=.845, bottom=.095, left=.19, right=.97)
    finish(fig, out, "chart_02_shares", "How close the most named brands are", "One circle a brand, named in 10% of a category's answers or more", "Filled: at the top. Open: the others." if any(s.top.values()) else "No tops are shown, because the check before printing did not pass.", "table_v0_80.csv")


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    for x in ("study", "second", "release", "out"):
        a.add_argument("--" + x, required=True, type=Path)
    a = a.parse_args()
    s = F.Study(a.study, a.second, a.release)
    if s.T:
        first_name(s, a.out), shares(s, a.out)
    else:
        print("no result: no figures")
