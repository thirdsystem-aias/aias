#!/usr/bin/env python3
"""Figures of the clubs paper and the one composite chart of its brief. Reads the scored outputs, the post hoc records and,
for the pair scatter, the archived answers through posthoc/recompute.py. Titles say what is plotted.
Usage: python3 scripts/build_charts_v137.py"""
import json
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "osf/methodology/v1_37"
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "scripts"), str(S / "posthoc")]
import chart_style as cs  # noqa: E402
import recompute as R  # noqa: E402
cs.setup()
RES = json.loads((S / "outputs/v137_results.json").read_text())
EXP = json.loads((S / "posthoc/explain_clubs.json").read_text())
EXA = json.loads((S / "posthoc/examples.json").read_text())
OUT = ROOT / "reports/figs/v137"
LAB = {"v0.19": "headphones", "v0.20": "skincare", "v0.21": "cosmetics", "v0.22": "cars", "v0.23": "premium spirits",
       "INS": "car insurance", "HOT": "hotels", "GRO": "grocery", "QSR": "fast food", "APR": "clothing stores",
       "PHA": "pharmacies", "CVF": "convenience and fuel", "FAS": "luxury fashion"}
INK, GREY, IND, WARM = cs.BLACK, "#6E6E6E", cs.INDIGO, cs.PALETTE["warm_t1"]
SRC = "Source: AIAS™ Methodology v1.37 | pre-registration v1.37-prereg-r1 | {} | Third System™"
SHOW = [("HOT", "Wyndham", "Best Western"), ("CVF", "Love's", "Pilot Flying J"), ("v0.23", "Grey Goose", "Hendrick's"),
        ("HOT", "Wyndham", "Four Seasons")]


def pairs():
    A, names, _, _ = R.load()
    out = []
    for c in LAB:
        d = R.Cat([a for a in A if a["cat"] == c])
        O, E = R.oe(d.Y[:, d.h1], d.model)
        n = [names[c, d.br_all[i]] for i in d.h1]
        for i in range(len(n)):
            for j in range(i + 1, len(n)):
                out.append((c, n[i], n[j], O[i, j] / len(d.Y), E[i, j] / len(d.Y)))
    assert len(out) == EXA["spread"]["pairs"]
    return out


def header(fig, title, sub, desc=""):
    cs.add_header(fig, title, sub, desc)
    y = 1.0 - (0.74 / fig.get_figheight())
    fig.add_artist(Line2D([cs.LEFT_X, 0.985], [y, y], transform=fig.transFigure, color=IND, lw=0.6))


def save(fig, name, verdict, src):
    _, _, _, vy, sy = cs._compute_positions(fig)
    fig.text(cs.LEFT_X, vy, verdict, fontsize=7, color=IND, fontstyle="italic", ha="left", va="bottom")
    fig.text(cs.LEFT_X, sy, SRC.format(src), fontsize=7, color=GREY, fontstyle="italic", ha="left", va="bottom")
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.pdf", **cs.SAVEFIG_PARAMS)
    plt.close(fig)
    print("wrote", name)


def scatter(ax, P, fs=7.2, s=9, offs=None):
    ax.plot([0, 1], [0, 1], color=GREY, lw=0.7, zorder=1)
    ax.scatter([p[4] for p in P], [p[3] for p in P], s=s, color=cs.PALETTE["indigo_t2"], alpha=0.55, linewidths=0, zorder=2)
    offs = offs or [(-0.03, 0.12, "right"), (-0.05, 0.10, "right"), (0.17, -0.07, "left"), (0.05, 0.045, "left")]
    for (c, a, b), (dx, dy, ha) in zip(SHOW, offs):
        p = next(q for q in P if q[0] == c and {q[1], q[2]} == {a, b})
        ax.scatter([p[4]], [p[3]], s=s * 2.6, color=WARM, zorder=4, edgecolors="white", linewidths=0.5)
        ax.annotate(f"{a} and\n{b}", (p[4], p[3]), (p[4] + dx, p[3] + dy), fontsize=fs, color=INK, ha=ha, va="center",
                    arrowprops=dict(arrowstyle="-", lw=0.5, color=GREY, shrinkA=0, shrinkB=2), zorder=5)
    ax.set_xlim(-0.02, 1.0)
    ax.set_ylim(-0.03, 1.0)


def bars(ax, fs=7.6, val=True):
    v = sorted(EXP["per_category_rho"].items(), key=lambda x: x[1])
    ax.axvline(0, color=GREY, lw=0.6)
    ax.barh(range(len(v)), [x[1] for x in v], height=0.62, color=cs.PALETTE["indigo_t2"], zorder=2)
    ax.axvline(RES["H2_clubs"]["rho"], color=IND, lw=1.0, ls=(0, (3, 2)), zorder=3)
    ax.set_yticks(range(len(v)))
    ax.set_yticklabels([LAB[k] for k, _ in v], fontsize=fs)
    if val:
        for i, (_, x) in enumerate(v):
            ax.text(x + 0.012, i, f"{x:.2f}", va="center", fontsize=fs - 0.6, color=INK, zorder=4)


def chart_01(P):
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero"])
    scatter(ax, P, fs=7.6, s=13)
    ax.set_xlabel("share of answers expected to name both brands, from their naming rates", fontsize=9)
    ax.set_ylabel("share of answers that name both brands", fontsize=9)
    fig.subplots_adjust(top=0.80, bottom=0.16, left=0.10, right=0.97)
    header(fig, "Pairs of brands named in one answer, against what their size predicts",
           f"{len(P)} pairs, 152 brands, 13 categories. On the line, a pair appears together as often as size predicts.",
           "Orange: pairs used as examples in the text.")
    save(fig, "chart_01_size", f"H1: median R² over categories {RES['H1_size']['median_r2']:.3f}; confirmed at 0.70 or more",
         "archived answers, posthoc/recompute.py")


def chart_02():
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero"])
    bars(ax, 8.4)
    ax.set_xlabel("rank correlation of the departures from size, first set of situations against second", fontsize=9)
    ax.set_xlim(0, 0.95)
    ax.text(RES["H2_clubs"]["rho"] + 0.012, 0.0 - 0.62, f"all categories {RES['H2_clubs']['rho']:.2f}", fontsize=7.6, color=IND, va="center")
    ax.set_ylim(-1, 12.6)
    fig.subplots_adjust(top=0.80, bottom=0.16, left=0.20, right=0.97)
    header(fig, "Agreement between two sets of situations on who is named with whom", "Rank correlations, 576 pairs of 126 brands. Single categories hold 15 to 78 pairs, so they are rough.",
           "Only the pooled value is a registered test. It is stepped up to the reliability below.")
    save(fig, "chart_02_clubs", f"H2: reliability {RES['H2_clubs']['rel']:.3f} after the Spearman-Brown step; confirmed at 0.50 or more with p below 0.05",
         "outputs/v137_results.json, posthoc/explain_clubs.json")


def chart_03():
    s = RES["sensitivities"]
    rel = lambda k: EXP[k]["rel"]
    rows = [("Registered result", RES["H2_clubs"]["rel"], 1), ("Published coding of names", RES["coding_published"]["H2_clubs"]["rel"], 1),
            ("Lower naming floor, 5%", s["floor_5pct"]["H2_clubs"]["rel"], 1), ("Claude only", s["only_claude"]["H2_clubs"]["rel"], 1),
            ("GPT only", s["only_gpt"]["H2_clubs"]["rel"], 1), ("Gemini only", s["only_gemini"]["H2_clubs"]["rel"], 1),
            ("Each answer's list length held", rel("2a expectation holds each answer's list length"), 0),
            ("Same-owner pairs out", rel("3a without same-owner pairs"), 0), ("Price tier removed", rel("3g price tier removed (4 categories have one)"), 0),
            ("Product type removed", rel("3d same-type effect removed"), 0),
            ("Brands with missed short names out", rel("4b brands with missed short names dropped"), 0),
            ("Repeated identical lists counted once", next(v["rel"] for k, v in EXP.items() if k.startswith("6a")), 0),
            ("Question and model held fixed", rel("1a company left once question and model are fixed"), 0)]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero"])
    n = len(rows)
    ax.axvspan(-0.05, 0.30, color="#E4E4E4", zorder=0, lw=0)
    ax.axvline(0.50, color=GREY, lw=0.9, ls=(0, (3, 2)), zorder=1)
    for i, (l, v, reg) in enumerate(rows):
        ax.scatter([v], [n - i], s=36, color=IND if reg else "white", edgecolor=IND, linewidths=1.2, zorder=3)
        ax.text(v + 0.018, n - i, f"{v:.3f}", fontsize=7.8, va="center", color=INK, zorder=4, bbox=dict(fc="white", ec="none", pad=0.6) if v > 0.3 else None)
    ax.set_yticks(range(n, 0, -1))
    ax.set_yticklabels([r[0] for r in rows], fontsize=8.2)
    ax.set_xlim(-0.05, 0.9)
    ax.set_ylim(0.3, n + 0.7)
    ax.set_xlabel("reliability of the departures from size across the two sets of situations", fontsize=9)
    fig.subplots_adjust(top=0.80, bottom=0.16, left=0.33, right=0.97)
    header(fig, "Reliability of the clubs under other analyses", "Filled: fixed before the run. Open: computed afterwards, with no verdict.",
           "Dashed line: the 0.50 bar. Shaded: below 0.30, the registered zone for no strong clubs.")
    save(fig, "chart_03_checks", "Only the first row is a registered verdict", "outputs/v137_results.json, posthoc/explain_clubs.json")


def brief(P):
    fig = plt.figure(figsize=(7.3, 3.05))
    rho, rel = RES["H2_clubs"]["rho"], RES["H2_clubs"]["rel"]
    H = [("1  Where clubs repeat", f"Correlation between two sets of questions.\nAll together {rho:.2f}, stepped up by the plan to {rel:.2f}."),
         ("2  Three clubs", "Answers naming both brands (orange)\nand what size predicts (grey)."),
         ("3  The baseline", "Each dot is a pair of brands. On the\nline, size alone predicts the pair.")]
    X = [0.0, 0.375, 0.70]
    for x, (h, d) in zip(X, H):
        fig.text(x, 0.99, h, fontsize=9, fontweight="bold", color=INK, va="top")
        fig.text(x, 0.915, d, fontsize=7, color=IND, va="top", linespacing=1.25)
    b = fig.add_axes([0.15, 0.17, 0.18, 0.60])
    bars(b, 6.9, val=False)
    b.set_xlim(0, 1), b.set_xticks([0, 0.5, 1]), b.set_xticklabels(["0", "0.5", "1"])
    b.set_xlabel(f"dashed: all together, {rho:.2f}", fontsize=7)
    c = fig.add_axes([0.375, 0.17, 0.29, 0.60])
    for i, (cat, p, q) in enumerate(SHOW[:3]):
        e = next(x for x in EXA["examples"] if (x["cat"], x["a"], x["b"]) == (cat, p, q))["all"]
        y = 2 - i
        c.barh(y + 0.10, e["both"] / e["n"], height=0.2, color=WARM)
        c.barh(y - 0.12, e["expected"] / e["n"], height=0.2, color="#BDBDBD")
        c.text(0.012, y + 0.36, f"{p} and {q}", fontsize=7.2, color=INK, va="center")
        c.text(e["both"] / e["n"] + 0.012, y + 0.10, f"{e['both']} of {e['n']}", fontsize=7, va="center", color=INK)
        c.text(e["expected"] / e["n"] + 0.012, y - 0.12, f"{e['expected']:.0f}", fontsize=7, va="center", color=GREY)
    c.set_xlim(0, 0.82), c.set_ylim(-0.4, 2.6), c.set_yticks([]), c.set_xticks([])
    a = fig.add_axes([0.755, 0.17, 0.235, 0.60])
    a.plot([0, 1], [0, 1], color=GREY, lw=0.7)
    a.scatter([p[4] for p in P], [p[3] for p in P], s=6, color=IND, alpha=0.35, linewidths=0)
    a.set_xlim(-0.02, 1), a.set_ylim(-0.02, 1)
    a.set_xticks([0, 0.5, 1]), a.set_yticks([0, 0.5, 1])
    a.set_xticklabels(["0%", "50%", "100%"]), a.set_yticklabels(["0%", "50%", "100%"])
    a.set_xlabel("answers naming both, expected", fontsize=7), a.set_ylabel("answers naming both", fontsize=7, labelpad=1)
    for ax in (a, b, c):
        ax.tick_params(labelsize=6.9, length=0, colors=INK)
        for sp in ax.spines.values():
            sp.set_color("#CCCCCC")
    c.spines["bottom"].set_visible(False)
    fig.text(0, 0.0, "Source: Third System™, AIAS™ v1.37, 2,268 archived AI answers of December 2026, web search off.", fontsize=6.5, color=GREY)
    (OUT / "brief").mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / "brief/brief_fig_01_clubs.pdf", transparent=True)
    plt.close(fig)
    print("wrote brief chart")


if __name__ == "__main__":
    P = pairs()
    chart_01(P), chart_02(), chart_03(), brief(P)
