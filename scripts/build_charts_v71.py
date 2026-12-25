#!/usr/bin/env python3
"""Figures of the v0.71 paper and the one chart of its report. Titles say what is plotted and never the verdict.
Usage: build_charts_v71.py --data DIR --out DIR [--released]"""
import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "papers/v0_71")]
import chart_style as cs  # noqa: E402
import values_v0_71 as V  # noqa: E402
cs.setup()
INK, GREY, IND, WARM = cs.BLACK, "#6E6E6E", cs.INDIGO, cs.PALETTE["warm_t1"]
SRC = "Source: AIAS™ v0.71 | pre-registration v0.71-prereg-r1 | data/v71_verdicts.json, right_town_v0_71.csv | Third System™"


def finish(fig, out, name, title, sub, desc):
    cs.add_header(fig, title, sub, desc)
    y = 1 - .74 / fig.get_figheight()
    fig.add_artist(Line2D([cs.LEFT_X, .985], [y, y], transform=fig.transFigure, color=IND, lw=.6))
    fig.text(cs.LEFT_X, cs._compute_positions(fig)[4], SRC, fontsize=7, color=GREY, fontstyle="italic", ha="left", va="bottom")
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.pdf", **cs.SAVEFIG_PARAMS)
    plt.close(fig)
    print("wrote", out / f"{name}.pdf")


def bars(ax, rows, fs, title=None, half=None):
    """One row each: (label, result with value, low and high, bar or None)."""
    for i, (lab, r, b) in enumerate(rows):
        if b is not None:
            ax.plot([100 * b] * 2, [-i - .32, -i + .32], color=WARM, lw=1.6, zorder=2)
        if r and r["value"] is not None:
            ax.plot([100 * r["low"], 100 * r["high"]], [-i, -i], color=IND, lw=1.6, zorder=3)
            ax.scatter([100 * r["value"]], [-i], s=30, color=IND, zorder=4)
            ax.text(100 * r["value"], -i + .2, V.percent(r["value"]), fontsize=fs, ha="center", va="bottom", color=INK)
        else:
            ax.text(50, -i, "too few banks", fontsize=fs, ha="center", va="center", color=GREY)
    if half is not None:                                                        # the first figure with ties counted as half (made after the result)
        ax.scatter([100 * half], [0], s=30, facecolor="white", edgecolor=IND, lw=1.3, zorder=4)
        ax.text(100 * half - 2, .2, V.percent(half), fontsize=fs, ha="center", va="bottom", color=INK)
    ax.set_yticks([-i for i in range(len(rows))]), ax.set_yticklabels([r[0] for r in rows], fontsize=fs)
    ax.set_ylim(-len(rows) + .4, .7), ax.set_xlim(0, 104), ax.set_xticks(range(0, 101, 25)), ax.set_xticklabels([f"{t}%" for t in range(0, 101, 25)], fontsize=fs)
    ax.axvline(50, color="#D8D8D8", lw=.8, zorder=1), ax.tick_params(length=0, colors=INK)
    if title:
        ax.set_title(title, fontsize=fs + .4, loc="left", fontweight="bold")


def hometown(ax, res, fs, s):
    """Two dots a city: the leading bank and the largest giant there."""
    rows = []
    for r in res.leaders:
        c = res.cities[int(r["city"])]["place"]
        if not r["giant"]:
            continue
        n = max(int(q["answers"]) for q in res.table if q["city"] == c)
        g = next((int(q["answers_naming"]) for q in res.table if q["city"] == c and q["bank"] == r["giant"]), 0)
        rows.append((100 * res.led[c][1] / n, 100 * g / n, f"{c}: {r['leader'].replace('Cedar Rapids Bank and Trust', 'Cedar Rapids B&T').replace('First National Bank of Omaha', 'FNB of Omaha')} / {r['giant']}"))
    rows.sort(key=lambda x: (x[0] - x[1], x[2]))
    for i, (a, b, _) in enumerate(rows):
        ax.plot([a, b], [i, i], color="#CFCFCF", lw=1.1, zorder=1)
        ax.scatter([b], [i], s=s * 1.5, facecolor="white", edgecolor=WARM, lw=1.3, zorder=2), ax.scatter([a], [i], s=s * .8, color=IND, zorder=3)
    ax.set_yticks(range(len(rows))), ax.set_yticklabels([r[2] for r in rows], fontsize=fs), ax.set_ylim(-.7, len(rows) - .3)
    ax.set_xlim(-2, 102), ax.set_xticks(range(0, 101, 25)), ax.set_xticklabels([f"{t}%" for t in range(0, 101, 25)], fontsize=fs), ax.tick_params(length=0, colors=INK)


def key(fig, x, y, fs, gap):
    for i, (f, e, lab) in enumerate(((IND, IND, "leading bank"), ("white", WARM, "largest national giant there"))):
        fig.add_artist(Line2D([x + i * gap], [y], marker="o", color="none", markerfacecolor=f, markeredgecolor=e, markersize=5.2, transform=fig.transFigure))
        fig.text(x + i * gap + .014, y, lab, fontsize=fs, color=INK, va="center")


def paper(res, out):
    v, d = res.v, res.v["descriptives"]
    half = None if res.madeup else __import__("json").loads((ROOT / "papers/v0_71/posthoc_v0_71.json").read_text())["ties_counted_as_half"]["mean_over_banks"]
    fig, axs = plt.subplots(1, 2, figsize=(7.5, 3.9))
    bars(axs[0], [("All cities", v["H_Local"], .6), ("Outside the heartland", v["H_Local_outside_heartland"], .6), ("Stronger city is farther", v["H_Local_farther_city"], .5), ("Equal home banks", v["H_Local_equal_rivals"], .5)], 7.8, "The four conditions", half=half)
    bars(axs[1], [(lab, d[f"local_by_model_{m}"], None) for m, lab in V.MODELS] + [("Checking account", d["local_by_question_account"], None), ("Branches nearby", d["local_by_question_branch"], None)], 7.8, "By model and by question")
    fig.subplots_adjust(top=.735, bottom=.15, left=.195, right=.98, wspace=.55)
    finish(fig, out, "chart_01_local", "How often a bank is named more where it holds more", "When the answers differ: share of comparisons, averaged over banks, with 95% intervals", "Vertical marks on the left are the registered bars. The open dot counts ties as half (post hoc). Half is what chance would give.")
    fig, ax = plt.subplots(figsize=(7.5, 7.6))
    hometown(ax, res, 7.4, 26)
    fig.subplots_adjust(top=.86, bottom=.075, left=.41, right=.975)
    key(fig, .05, .878, 7.6, .2)
    finish(fig, out, "chart_02_hometown", "The leading bank and the largest giant in the same city", "Share of the city's answers that name each; up to 18 answers a city", "Cities where a bank outside the four giants leads by at least a quarter, sorted by the difference.")


def report(res, out):
    v, d = res.v, res.v["descriptives"]
    fig = plt.figure(figsize=(7.3, 2.96))
    fig.text(0, .995, "The same bank in two cities: is it named more where it holds more of the deposits?", fontsize=9, fontweight="bold", color=INK, va="top")
    fig.text(0, .925, "When the answers differ: share of comparisons that go that way, averaged over banks, with 95% intervals", fontsize=7, color=IND, va="top")
    ax = fig.add_axes([.215, .115, .765, .70])
    bars(ax, [("All three models", v["H_Local"], .6)] + [(lab, d[f"local_by_model_{m}"], None) for m, lab in V.MODELS], 7)
    half = ""
    if not res.madeup:
        import after_v0_71 as A
        A.values(res)
        half = f"With ties as half, the first figure is {res.val['ph_half']}. "
    fig.text(0, .012, "50% is chance. The mark at 60% is the bar we set in advance. " + half + "Source: Third System™, AIAS™ v0.71, web search off.", fontsize=6.6, color=GREY)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "brief_fig_01_local.pdf", transparent=True)
    plt.close(fig)
    print("wrote", out / "brief_fig_01_local.pdf")
    if res.madeup:
        return
    import after_v0_71 as A                                                     # the second chart of the report, made after the result
    A.values(res)
    fig = plt.figure(figsize=(3.36, 2.5))
    fig.text(0, .995, "The more of a city’s deposits a bank holds,\nthe more AI names it there", fontsize=8.4, fontweight="bold", color=INK, va="top", linespacing=1.25)
    fig.text(0, .835, "Average share of answers that name the bank", fontsize=6.8, color=IND, va="top")
    ax = fig.add_axes([.01, .235, .98, .53])
    for i, b in enumerate(res.bands):
        v = 100 * b["mean_naming_rate"]
        ax.bar([i], [v], width=.66, color=IND), ax.text(i, v + 2.5, V.percent(b["mean_naming_rate"]), ha="center", fontsize=7.6, color=INK)
    ax.set_xticks(range(5)), ax.set_xticklabels(["2% or less", "2–5%", "5–10%", "10–20%", "over 20%"], fontsize=6.8), ax.set_yticks([]), ax.set_ylim(0, 96), ax.tick_params(length=0, colors=INK)
    ax.spines["left"].set_visible(False)
    fig.text(.5, .115, "bank’s share of the city’s deposits (adjusted)", fontsize=6.8, color=INK, ha="center")
    fig.text(0, .012, "Made after the result; no test. It mixes large and small banks.", fontsize=6.6, color=GREY)
    fig.savefig(out / "brief_fig_02_share.pdf", transparent=True)
    plt.close(fig)
    print("wrote", out / "brief_fig_02_share.pdf")


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--data", required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
    a = a.parse_args()
    r = V.Result(a.data, a.released)
    paper(r, a.out), report(r, a.out / "brief")
