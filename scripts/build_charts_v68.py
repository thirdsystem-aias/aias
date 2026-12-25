#!/usr/bin/env python3
"""Figures of the v0.68 paper, the two charts of its report and a one-column version of each for a phone. Written before any
answer existed. Titles say what is plotted and never the verdict. Usage: build_charts_v68.py --data DIR --out DIR [--released]"""
import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "papers/v0_68")]
import chart_style as cs  # noqa: E402
import values_v0_68 as V  # noqa: E402
cs.setup()
INK, GREY, IND, SOFT, WARM, TEAL = cs.BLACK, "#6E6E6E", cs.INDIGO, cs.PALETTE["indigo_t3"], cs.PALETTE["warm_t1"], cs.PALETTE["teal_t1"]
SRC = "Source: AIAS™ v0.68 | pre-registration v0.68-prereg-r1 | data/v68_verdicts.json, v68_brands.csv | Third System™"
cap = lambda s: s[0].upper() + s[1:]      # noqa: E731


def note(res):
    """A reservation that travels with every chart: a stand-in, fewer rounds, or a model with many empty-handed or cut answers."""
    x = (["GPT-4o mini stands in for GPT-4o"] if res.standin else []) + ([f"{cap(V.NUM[res.n_rounds])} of four rounds count"] if res.n_rounds < 4 else []) + \
        ([("one model often names" if len(res.silent) == 1 else "some models often name") + " no listed brand"] if res.silent else []) + \
        ([("one model's" if len(res.cut) == 1 else "some models'") + " answers were often cut"] if res.cut else [])
    return cap("; ".join(x)) + "." if x else ""


def finish(fig, out, name, title, sub, desc, foot):
    cs.add_header(fig, title, sub, desc)
    y = 1 - .74 / fig.get_figheight()
    fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=IND, lw=.6))
    _, _, _, vy, sy = cs._compute_positions(fig)
    fig.text(cs.LEFT_X, vy, foot, fontsize=7, color=IND, fontstyle="italic", ha="left", va="bottom")
    fig.text(cs.LEFT_X, sy, SRC, fontsize=7, color=GREY, fontstyle="italic", ha="left", va="bottom")
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.pdf", **cs.SAVEFIG_PARAMS)
    plt.close(fig)
    print("wrote", out / f"{name}.pdf")


def agreement(res, out):
    """Four measures: repeat agreement of each generation, and agreement across, with intervals."""
    fig, ax = plt.subplots(figsize=(7.5, 4.3))
    lab = {"s": "Score (the test)", "k": "Kappa", "r": "Ratio", "i": "Inclusion rate"}
    for j, (p, t, _) in enumerate(V.MEASURE):
        x = res.v[t]
        for q, dy, c, m in (("old_again", .27, SOFT, "s"), ("new_again", 0, IND, "o"), ("across", -.27, WARM, "D")):
            z = x[q]
            ax.plot([z["lo"], z["hi"]], [-j + dy] * 2, color=c, lw=1.7, zorder=2)
            ax.scatter([z["est"]], [-j + dy], s=36, color=c, marker=m, zorder=3)
            ax.text(1.035, -j + dy, V.safe(z["est"]), fontsize=8.2, color=INK, va="center", ha="left")
        if j:
            ax.axhline(-j + .5, color="#ECECEC", lw=.7)
    ax.axvline(0, color=INK, lw=.7)
    lo = min(0, min(res.v[t]["across"]["lo"] for _, t, _ in V.MEASURE), min(res.v[t][q]["lo"] for _, t, _ in V.MEASURE for q in ("old_again", "new_again")))
    ax.set_xlim(lo - .03, 1.02), ax.set_ylim(-3.45, .5)
    ax.set_yticks([0, -1, -2, -3]), ax.set_yticklabels([f"{lab[p]}\n{res.val['n_' + p]} brands" for p, *_ in V.MEASURE], fontsize=8.6)
    ax.set_xticks([x / 4 for x in range(int(lo * 4) if lo < -.25 else 0, 5)]), ax.tick_params(length=0, labelsize=8.4, colors=INK)
    ax.set_xlabel("rank correlation of brand order (1 = the same order)", fontsize=8.4)
    h = [Line2D([], [], color=c, marker=m, lw=1.7, ms=5.5, label=t) for c, m, t in ((SOFT, "s", "Older models asked again"), (IND, "o", "Newest models asked again"), (WARM, "D", "Older against newest"))]
    fig.legend(handles=h, fontsize=8.2, frameon=False, loc="upper left", bbox_to_anchor=(.03, .825), ncol=3, columnspacing=1.6, handlelength=1.8)
    fig.subplots_adjust(top=.735, bottom=.19, left=.175, right=.925)
    finish(fig, out, "chart_01_agreement", "How well two rounds put the brands in the same order", "The same models asked again, and older models against the newest",
           "Points are means over pairs of rounds. Lines are 95% intervals that draw the brands again.", note(res))


def scatter(ax, res, fs, s, names):
    ax.plot([0, 100], [0, 100], color=INK, lw=.8, ls=(0, (3, 2)), zorder=1)
    ax.scatter([q["old"] for q in res.both], [q["new"] for q in res.both], s=s, color=IND, alpha=.75, edgecolor="white", linewidth=.5, zorder=3)
    lo = min([min(q["old"], q["new"]) for q in res.both] + [90])
    lo = 10 * int(max(lo - 3, 0) // 10)
    put = []
    for q in sorted(res.both, key=lambda q: -abs(q["new"] - q["old"])):
        if len(put) == names:
            break
        if any(abs(q["new"] - y) < .035 * (100 - lo) and abs(q["old"] - x) < .4 * (100 - lo) for x, y in put):      # its name would cover another
            continue
        put.append((q["old"], q["new"]))
        right = q["old"] > lo + .62 * (100 - lo) or any(0 < z["old"] - q["old"] < .2 * (100 - lo) and abs(z["new"] - q["new"]) < .03 * (100 - lo) for z in res.both)      # or a dot stands in the way
        ax.annotate(q["brand"], (q["old"], q["new"]), xytext=(-5 if right else 5, 0), textcoords="offset points", ha="right" if right else "left", va="center", fontsize=fs - .6, color=INK, zorder=4)
    ax.set_xlim(lo, 102), ax.set_ylim(lo, 102)
    step = 10 if lo >= 50 else 20
    tk = [t for t in range(0, 101, step) if t >= lo]
    ax.set_xticks(tk), ax.set_yticks(tk), ax.tick_params(length=0, labelsize=fs, colors=INK), ax.grid(color="#ECECEC", lw=.6), ax.set_axisbelow(True)


def brands(res, out):
    fig, ax = plt.subplots(figsize=(6.0, 6.2))
    scatter(ax, res, 8.6, 30, 5)
    ax.set_xlabel("score with the older models", fontsize=8.8), ax.set_ylabel("score with the newest models", fontsize=8.8)
    fig.subplots_adjust(top=.835, bottom=.125, left=.11, right=.97)
    finish(fig, out, "chart_02_brands", "Each brand's score with older and newest models", f"{len(res.both)} brands with a score in every round",
           "Dashed line: the same score with both. Named: some of the largest moves.", note(res))


def parts(res, out):
    n = len(res.runs)
    fig, ax = plt.subplots(figsize=(7.5, 1.75 + .27 * n))
    for j, r in enumerate(res.runs):
        c = IND if j == 0 else cs.PALETTE["indigo_t2"]
        ax.plot([r["lo"], r["hi"]], [-j, -j], color=c, lw=2 if j == 0 else 1.3), ax.scatter([r["drop"]], [-j], s=42 if j == 0 else 26, color=c, zorder=3)
    ax.axvline(0, color=INK, lw=.8), ax.axvline(V.SMALL, color=WARM, lw=.9, ls=(0, (3, 2)))
    ax.set_yticks([-j for j in range(n)]), ax.set_yticklabels([f"{r['name']} ({r['n']})" for r in res.runs], fontsize=8.2)
    ax.set_ylim(-n + .4, .6), ax.tick_params(length=0, labelsize=8.2, colors=INK), ax.set_xlabel("drop in agreement of brand order", fontsize=8.4)
    h = fig.get_figheight()
    fig.subplots_adjust(top=1 - .98 / h, bottom=.80 / h, left=.475, right=.98)
    finish(fig, out, "chart_03_parts", "The drop on the score, on parts of the data", "Brands in brackets; lines are 95% intervals",
           "Dashed line: the bar of 0.10. Only the first row is a test.", note(res))


BARS = (("old_again", "Older models,\nasked again", SOFT), ("new_again", "Newest models,\nasked again", SOFT), ("across", "Older against\nnewest", IND))


def bars(ax, res, fs, big):
    """Agreement of brand order on the score: three bars with intervals, on a scale where 100 is the same order."""
    x = res.v["H_Model_Change"]
    top = max(100 * x[q]["hi"] for q, *_ in BARS)
    low = min(0, min(100 * x[q]["est"] for q, *_ in BARS))
    for i, (q, t, c) in enumerate(BARS):
        z = {k: 100 * v for k, v in x[q].items()}
        ax.bar(i, z["est"], color=c, width=.6, zorder=2)
        ax.plot([i + .2] * 2, [max(z["lo"], low - 4), z["hi"]], color=WARM, lw=1.7, zorder=4)
        ax.text(i - .06, max(z["est"], 0) + 2.5, V.safe(x[q]["est"]), ha="center", fontsize=big, color=INK, fontweight="bold")
    ax.axhline(0, color=INK, lw=.8)
    ax.set_xticks(range(3)), ax.set_xticklabels([t for _, t, _ in BARS], fontsize=fs, linespacing=1.25)
    ax.set_xlim(-.5, 2.5), ax.set_ylim(low - 4, max(top + 6, 60)), ax.set_yticks([])
    for k in ("left", "bottom"):
        ax.spines[k].set_visible(False)
    ax.tick_params(length=0, colors=INK)


def moves(ax, res, fs, big):
    """Points a score moves: asked again, and with other models."""
    P = res.points
    top = max(P["across"]["hi"], P["again"]["hi"])
    for i, (q, t, c) in enumerate((("again", "Same models,\nasked again", SOFT), ("across", "Older against\nnewest", IND))):
        ax.bar(i, P[q]["est"], color=c, width=.6, zorder=2)
        ax.plot([i + .2] * 2, [P[q]["lo"], P[q]["hi"]], color=WARM, lw=1.7, zorder=4)
        ax.text(i - .06, P[q]["est"] + .03 * top, V.safe(P[q]["est"], 1), ha="center", fontsize=big, color=INK, fontweight="bold")
    ax.axhline(0, color=INK, lw=.8)
    ax.set_xticks(range(2)), ax.set_xticklabels(["Same models,\nasked again", "Older against\nnewest"], fontsize=fs, linespacing=1.25)
    ax.set_xlim(-.5, 1.5), ax.set_ylim(0, 1.16 * top), ax.set_yticks([])
    for k in ("left", "bottom"):
        ax.spines[k].set_visible(False)
    ax.tick_params(length=0, colors=INK)


def report(res, out):
    """Two charts of the report, labels of 8 points or more at page size, and a one-column version of each for a phone."""
    out.mkdir(parents=True, exist_ok=True)
    extra = " " + note(res) if note(res) else ""
    fig = plt.figure(figsize=(7.3, 3.2))
    fig.text(0, .995, "How well two rounds put the brands in the same order", fontsize=11, fontweight="bold", color=INK, va="top")
    bars(fig.add_axes([0, .235, 1, .66]), res, 9.5, 12)
    fig.text(0, .012, f"1 is the same order and 0 no relation. {res.val['n_s']} brands with a Consistency score in every round. Orange: 95% interval.\nSource: Third System™, AIAS™ v0.68, web search off.{extra}", fontsize=8, color=GREY, linespacing=1.3)
    fig.savefig(out / "brief_fig_01_order.pdf", transparent=True), plt.close(fig)
    fig = plt.figure(figsize=(3.6, 4.1))
    fig.text(.03, .985, "Do brands keep their order\nwhen the AI models change?", fontsize=12.5, fontweight="bold", color=INK, va="top", linespacing=1.2)
    fig.text(.03, .855, "Match between two rounds (1 = same order)", fontsize=9.6, color=IND, va="top")
    bars(ax := fig.add_axes([.02, .215, .96, .58]), res, 9.4, 13)
    fig.text(.03, .012, f"{res.val['n_s']} brands. Orange: 95% interval.\nConsistency score.", fontsize=9, color=GREY, linespacing=1.25)
    fig.savefig(out / "phone_order.png", dpi=300, facecolor="white"), plt.close(fig)
    if not res.points:
        return
    fig = plt.figure(figsize=(3.5, 2.75))
    fig.text(0, .995, "Points a brand's score moves", fontsize=9.6, fontweight="bold", color=INK, va="top")
    moves(fig.add_axes([0, .255, 1, .63]), res, 8.4, 11)
    fig.text(0, .005, f"Average over {res.val['c_common']} brands. Orange: 95% interval.\nNo test. Source: Third System™, v0.68.", fontsize=7.6, color=GREY, linespacing=1.3)
    fig.savefig(out / "brief_fig_02_points.pdf", transparent=True), plt.close(fig)
    fig = plt.figure(figsize=(3.6, 3.9))
    fig.text(.03, .985, "How many points does\na brand's score move?", fontsize=12.5, fontweight="bold", color=INK, va="top", linespacing=1.2)
    fig.text(.03, .845, "On the 0 to 100 Consistency score", fontsize=9.6, color=IND, va="top")
    moves(fig.add_axes([.02, .215, .96, .57]), res, 10, 13)
    fig.text(.03, .012, f"Average over {res.val['c_common']} brands.\nOrange: 95% interval. No test.", fontsize=9, color=GREY, linespacing=1.25)
    fig.savefig(out / "phone_points.png", dpi=300, facecolor="white"), plt.close(fig)
    print("wrote", out)


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--data", required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
    a = a.parse_args()
    r = V.Result(a.data, a.released)
    if r.short:
        sys.exit("The study gives no result by its own rule: no figure is drawn")
    agreement(r, a.out), brands(r, a.out), parts(r, a.out), report(r, a.out / "brief")
