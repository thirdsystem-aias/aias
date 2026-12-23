#!/usr/bin/env python3
"""Figures of the false-recognition paper and the one composite chart of its brief. Reads the scored output and the post hoc
records. Titles say what is plotted. Usage: python3 scripts/build_charts_v66.py"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "osf/v66"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts"))
import chart_style as cs  # noqa: E402
cs.setup()
V = json.loads((S / "data/v66_verdicts.json").read_text())
E = json.loads((S / "posthoc/explain.json").read_text())
OUT = ROOT / "reports/figs/v66"
M = [("claude-fable-5-2", "Claude Fable 5.2", cs.INDIGO), ("gpt-6-astra", "GPT-6 Astra", cs.PALETTE["indigo_t2"]),
     ("gemini-4-carbon", "Gemini 4 Carbon", "#A8A8A8")]
CATS = [("v19", "headphones"), ("v20", "skincare"), ("v21", "cosmetics"), ("v22", "cars")]
INK, GREY, IND, WARM = cs.BLACK, "#6E6E6E", cs.INDIGO, cs.PALETTE["warm_t1"]
SRC = "Source: AIAS™ v0.66 | pre-registration v0.66-prereg-r3 | {} | Third System™"
GROUPS = [("invented", "Invented names"), ("obscure", "Obscure real brands"), ("registry", "Well-known brands")]
KINDS = [("yes", "says yes, and describes it", IND), ("no_describes", "says no, but describes it", cs.PALETTE["indigo_t2"]),
         ("no_vague", "says no, with a vague guess", cs.PALETTE["indigo_t3"]), ("no_unknown", "says no, and does not know the name", "#D9D9D9")]


def val(m, g):
    return V["H_False_Recognition"]["per_model"][m] if g == "invented" else V["descriptives"][m][g]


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


def groups(ax, fs, gap=0):
    for i, (g, l) in enumerate(GROUPS):
        for j, (m, ml, col) in enumerate(M):
            v, y = val(m, g), -(i + (j - 1) * 0.25)
            ax.barh(y, 100 * v["rate"], height=0.2, color=col, zorder=2)
            ax.plot([100 * v["lo"], 100 * v["hi"]], [y, y], color=INK, lw=0.8, zorder=3)
            ax.text(max(100 * v["hi"] + 1.5, gap), y, f"{v['x']} of {v['n']}", fontsize=fs, va="center", color=INK)
    ax.set_yticks([0, -1, -2])
    ax.set_yticklabels([l for _, l in GROUPS])


def cats(ax, s, fs, labels):
    for i, (c, l) in enumerate(CATS):
        xs = [100 * V["descriptives"][m]["by_category"][f"obscure_{c}"]["rate"] for m, _, _ in M]
        ax.plot([min(xs), max(xs)], [-i, -i], color="#D0D0D0", lw=1.4, zorder=1)
        same = max(xs) - min(xs) < 1
        for k, (x, (m, ml, col)) in enumerate(zip(xs, M)):
            ax.scatter([x], [-i + ((1 - k) * 0.16 if same else 0)], s=s, color=col, zorder=3, edgecolors="white", linewidths=0.5)
        if labels:
            t = "1 of 25 for each model" if same else None
            if t:
                ax.text(xs[0] + 3, -i, t, fontsize=fs, va="center", color=INK)
            else:
                for x, (m, _, _) in zip(xs, M):
                    near = [o for o in xs if o != x and abs(o - x) < 4]
                    ax.text(x, -i + 0.2, f"{x:.0f}%", fontsize=fs, ha="center" if not near else "left" if x > near[0] else "right", color=INK)
    ax.set_yticks([0, -1, -2, -3])
    ax.set_yticklabels([l for _, l in CATS])


def reasons(ax, fs, inv=True):
    F = E["fable_obscure"]
    rows = [(l, F[l], 25) for _, l in CATS] + ([("invented", {"yes": 0, "no_describes": 0, "no_vague": 0, "no_unknown": 280}, 280)] if inv else [])
    for i, (l, d, n) in enumerate(rows):
        left = 0
        y = -i - (0.35 if l == "invented" else 0)
        for k, _, col in KINDS:
            w = 100 * d[k] / n
            if w:
                ax.barh(y, w, left=left, height=0.62, color=col, zorder=2, edgecolor="white", linewidth=0.8)
                ax.text(left + w / 2, y, d[k], ha="center", va="center", fontsize=fs, color="white" if k in ("yes", "no_describes") else INK, zorder=3)
            left += w
    ax.set_yticks([-i - (0.35 if r[0] == "invented" else 0) for i, r in enumerate(rows)])
    ax.set_yticklabels([r[0] if r[0] != "invented" else "invented names" for r in rows])
    ax.set_xlim(0, 100)


def key(fig, items, xs, y, fs, marker="s"):
    for x, (l, col) in zip(xs, items):
        fig.text(x, y, "■" if marker == "s" else "●", fontsize=fs + 0.5, color=col, va="center", fontfamily="DejaVu Sans")
        fig.text(x + 0.018 * 7.5 / fig.get_figwidth(), y, l, fontsize=fs, color=INK, va="center")


def paper():
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero"])
    groups(ax, 8, gap=12)
    ax.axvline(10, color=WARM, lw=0.9, ls=(0, (3, 2)), ymin=0.67, zorder=1)
    ax.text(24, 0, "dashed: the 10% bar for the upper limit", fontsize=7.6, color=WARM, va="center")
    ax.set_xlim(0, 112), ax.set_ylim(-2.5, 0.55), ax.set_xticks(range(0, 101, 20)), ax.set_xticklabels([f"{x}%" for x in range(0, 101, 20)])
    ax.set_xlabel("share of names that drew a yes", fontsize=9)
    fig.subplots_adjust(top=0.79, bottom=0.17, left=0.20, right=0.97)
    key(fig, [(l, c) for _, l, c in M], [0.20, 0.42, 0.60], 0.82, 8.2)
    header(fig, "Yes answers to “commonly recognized?” by kind of name", "280 invented names, 100 obscure real brands and 88 well-known brands, one answer per model",
           "Black lines: 95% intervals. Gemini 4 Carbon is reported apart from the test.")
    save(fig, "chart_01_groups", "H1: upper limit 1.3% for both deciding models; confirmed at 10% or below", "data/v66_verdicts.json")

    fig, ax = plt.subplots(figsize=(7.5, 3.9))
    cats(ax, 62, 8, True)
    ax.set_xlim(-4, 100), ax.set_ylim(-3.5, 0.55), ax.set_xticks(range(0, 101, 20)), ax.set_xticklabels([f"{x}%" for x in range(0, 101, 20)])
    ax.set_xlabel("share of the obscure brands that drew a yes", fontsize=9)
    fig.subplots_adjust(top=0.73, bottom=0.22, left=0.15, right=0.97)
    key(fig, [(l, c) for _, l, c in M], [0.15, 0.37, 0.55], 0.77, 8.2, "o")
    header(fig, "Obscure real brands accepted, by category and model", "25 brands per category (24 for Gemini in cosmetics)",
           "The headphones question asks about “audiophile” headphones; many of its brands make other kinds.")
    save(fig, "chart_02_categories", "Descriptive, no verdict", "data/v66_verdicts.json")

    fig, ax = plt.subplots(figsize=(7.5, 4.3))
    reasons(ax, 8.4)
    ax.set_xticks(range(0, 101, 20)), ax.set_xticklabels([f"{x}%" for x in range(0, 101, 20)])
    ax.set_xlabel("share of Claude’s answers; numbers are counts", fontsize=9)
    fig.subplots_adjust(top=0.72, bottom=0.20, left=0.17, right=0.97)
    key(fig, [(l, c) for _, l, c in KINDS[:2]], [0.17, 0.50], 0.795, 8)
    key(fig, [(l, c) for _, l, c in KINDS[2:]], [0.17, 0.50], 0.75, 8)
    header(fig, "What Claude Fable 5.2 adds to its yes or no", "Top four rows: 25 obscure real brands each. Bottom row: 280 invented names.",
           "Read after the result by one AI reader. The descriptions were not fact-checked.")
    save(fig, "chart_03_reasons", "Post hoc, no verdict", "posthoc/explain.json")


def brief():
    fig = plt.figure(figsize=(7.3, 3.05))
    H = [("1  Who gets a yes", "Share of names each model says\nit recognizes, by kind of name."),
         ("2  Small brands, by category", "Obscure real brands that get\na yes, 25 per category."),
         ("3  What a no can hide", "Claude’s answers on those small\nbrands. Descriptions not checked.")]
    X = [0.0, 0.40, 0.70]
    for x, (h, d) in zip(X, H):
        fig.text(x, 0.99, h, fontsize=9, fontweight="bold", color=INK, va="top")
        fig.text(x, 0.915, d, fontsize=7, color=IND, va="top", linespacing=1.25)
    a = fig.add_axes([0.105, 0.20, 0.235, 0.57])
    groups(a, 6.7, gap=5)
    a.set_yticklabels(["Invented", "Obscure\nreal", "Well\nknown"])
    a.set_xlim(0, 138), a.set_ylim(-2.45, 0.45), a.set_xticks([0, 50, 100]), a.set_xticklabels(["0%", "50%", "100%"])
    b = fig.add_axes([0.475, 0.20, 0.175, 0.57])
    cats(b, 34, 6.9, False)
    b.set_xlim(-6, 100), b.set_ylim(-3.5, 0.5), b.set_xticks([0, 50, 100]), b.set_xticklabels(["0%", "50%", "100%"])
    c = fig.add_axes([0.775, 0.20, 0.215, 0.57])
    reasons(c, 7, inv=False)
    c.set_ylim(-3.5, 0.5), c.set_xticks([])
    for ax in (a, b, c):
        ax.tick_params(labelsize=6.9, length=0, colors=INK)
        for sp in ax.spines.values():
            sp.set_color("#CCCCCC")
    c.spines["bottom"].set_visible(False)
    key(fig, [(l, k) for _, l, k in M], [0.0, 0.145, 0.265], 0.075, 6.9)
    for l, col, y in (("yes, describes it", KINDS[0][2], 0.145), ("no, but describes it", KINDS[1][2], 0.10), ("vague (cars)", KINDS[2][2], 0.055), ("no, doesn’t know it", KINDS[3][2], 0.01)):
        key(fig, [(l, col)], [0.775], y, 6.9)
    fig.text(0, 0.0, "Source: Third System™, AIAS™ v0.66, answers of 22 December 2026, web search off.", fontsize=6.5, color=GREY)
    (OUT / "brief").mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / "brief/brief_fig_01_recognition.pdf", transparent=True)
    plt.close(fig)
    print("wrote brief chart")


if __name__ == "__main__":
    paper(), brief()
