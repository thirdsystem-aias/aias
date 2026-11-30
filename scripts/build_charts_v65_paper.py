#!/usr/bin/env python3
"""v0.65 paper figures (academic register): one figure per finding.

Every plotted value and every label number is read from papers/v0_65/v65_values.json (values_v0_65.py), by key;
nothing is typed except the pre-registered bars (0.50 / 0.30, -0.30 / -0.15, 2/27 from the values file) and the
floor of 45. Figure titles say what is plotted and never repeat the finding's heading (CLAUDE.md chart rule of
Nov 9, 2026); one insight per chart in Indigo, everything else in neutrals.
Forked from scripts/build_charts_v62_paper.py (branch v0.62-paper).

Run from the worktree root:  python3 scripts/build_charts_v65_paper.py
Outputs: reports/figs/v65/paper/fig_0N_<name>.pdf
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import chart_style as CS  # noqa: E402

VALUES = json.loads((ROOT / "papers/v0_65/v65_values.json").read_text(encoding="utf-8"))["values"]
OUT = ROOT / "reports/figs/v65/paper"

INDIGO = "#37237B"
IRIS = "#908EC5"
LAVENDER = "#BBB9DD"
GREY = "#6E6E6E"
LIGHT = "#CCCCCC"
FAIL = "#E4E4E4"
INK = "#1A1A1A"
SOURCE = ("Source: AIAS™ v0.65, osf/v65/outputs/v65_verdicts.json (score_v0_65.py --run, one run, 30 Nov 2026; "
          "tag v0.65-scored);\npre-registration v0.65-prereg-r1 (OSF ec6wh/v65). Data: v0.62 coded tables; "
          "English t₄ (v0.42). Third System™")
LANGS = ["es", "ko", "zh"]
LNAME = {"es": "Spanish", "ko": "Korean", "zh": "Chinese"}
FLOOR = 45


def v(key):
    return VALUES[key]["value"]


def d(key):
    return VALUES[key]["display"]


def header(fig, title, subtitle):
    fig.text(0.02, 0.985, title, fontsize=12, fontweight="bold", color=INK, ha="left", va="top")
    fig.text(0.02, 0.937, subtitle, fontsize=8.5, color=GREY, ha="left", va="top")
    fig.add_artist(plt.Line2D([0.02, 0.98], [0.845, 0.845], color=INDIGO, linewidth=0.8))
    fig.text(0.02, 0.012, SOURCE, fontsize=6.3, color=GREY, fontstyle="italic", ha="left", va="bottom")


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / f"{name}.pdf"
    fig.savefig(p)
    plt.close(fig)
    print("wrote", p.relative_to(ROOT))


def clean(ax):
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="both", labelsize=8)


def vline(ax, x, y1, label=None):
    ax.axvline(x, color=GREY, linewidth=0.8, linestyle=(0, (3, 2)), zorder=1)
    ax.text(x, y1, label or f"{x:.2f}".replace("-", "−"), fontsize=7.5, color=GREY, ha="center", va="bottom")


def fig1_order():
    fig, ax = plt.subplots(figsize=(7.5, 3.9))
    fig.subplots_adjust(left=0.17, right=0.95, top=0.74, bottom=0.2)
    header(fig, "Rank correlation of identity load with English identity load, by language",
           "Centred within-category Spearman ρc over the eligible trio units, with its bootstrap 95% interval "
           "(10,000 resamples); small grey\nmarks: the three categories. Dashed lines: 0.30 and 0.50; grey zone: "
           "below 0.30. Hollow marker: fewer than 45 eligible units.")
    order = LANGS[::-1]
    top = len(order) - 0.45
    ax.axvspan(0.0, 0.30, color=FAIL, zorder=0, linewidth=0)
    vline(ax, 0.30, top)
    vline(ax, 0.50, top)
    for y, L in enumerate(order):
        lo, hi = v(f"H1.{L}.ci")
        for c in ("v0.20", "v0.21", "v0.22"):
            ax.scatter([v(f"H1.{L}.cat.{c}")], [y - 0.24], s=14, color=LIGHT, edgecolor=GREY, linewidth=0.5, zorder=2)
        under = v(f"H1.{L}.n") < FLOOR
        ax.plot([lo, hi], [y, y], color=LAVENDER if under else IRIS, linewidth=2.4, solid_capstyle="round", zorder=3)
        ax.scatter([v(f"H1.{L}.rho")], [y], s=52, zorder=4, linewidth=1.4,
                   color="white" if under else INDIGO, edgecolor=INDIGO)
        ax.text(hi + 0.012, y, f"{d(f'H1.{L}.rho')}  {d(f'H1.{L}.verdict')}", fontsize=8, color=INK,
                va="center", ha="left")
    ax.set_yticks(range(len(order)))
    ax.set_yticklabels([f"{LNAME[L]} (n = {d(f'H1.{L}.n')})" for L in order], fontsize=8.5)
    ax.set_xlim(0.0, 1.25)
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_ylim(-0.6, len(order) - 0.4)
    ax.set_xlabel("ρc with English identity load (t₄, v0.42)", fontsize=8.5, color=INK)
    clean(ax)
    save(fig, "fig_01_order")


def fig2_moderation():
    fig, ax = plt.subplots(figsize=(7.5, 3.7))
    fig.subplots_adjust(left=0.17, right=0.95, top=0.72, bottom=0.27)
    header(fig, "Partial rank correlation of English identity load with Presence in each language",
           "Partial ρc(English IL, π̂ in the language | English π̂) over the units with 0 < English π̂ < 1, one-sided "
           "lower-tail permutation p.\nDashed lines: −0.30 and −0.15; grey zone: above −0.15. Diamonds: without "
           "the four units with a disclosed tie (S-COI).")
    order = LANGS[::-1]
    top = len(order) - 0.45
    ax.axvspan(-0.15, 0.1, color=FAIL, zorder=0, linewidth=0)
    vline(ax, -0.30, top)
    vline(ax, -0.15, top)
    for y, L in enumerate(order):
        ax.scatter([v(f"H2.{L}.rho")], [y + 0.12], s=52, color=INDIGO, zorder=4)
        ax.text(v(f"H2.{L}.rho") - 0.012, y + 0.12,
                f"{d(f'H2.{L}.rho')}  p {d(f'H2.{L}.p_lo')}  {d(f'H2.{L}.verdict')}",
                fontsize=7.8, color=INK, va="center", ha="right", bbox=LBOX, zorder=5)
        ax.scatter([v(f"COI.{L}.H2.rho")], [y - 0.18], s=30, color=LAVENDER, edgecolor=IRIS, marker="D", zorder=4)
        ax.text(v(f"COI.{L}.H2.rho") - 0.012, y - 0.18, f"{d(f'COI.{L}.H2.rho')}  {d(f'COI.{L}.H2.verdict')}",
                fontsize=7.3, color=GREY, va="center", ha="right", bbox=LBOX, zorder=5)
    ax.set_yticks(range(len(order)))
    ax.set_yticklabels([f"{LNAME[L]} (n = {d(f'H2.{L}.n')})" for L in order], fontsize=8.5)
    ax.set_xlim(-0.75, 0.1)
    ax.set_ylim(-0.6, len(order) - 0.4)
    ax.set_xlabel("Partial ρc (negative: higher English identity load, lower Presence in the language)",
                  fontsize=8.5, color=INK)
    h = [plt.Line2D([], [], marker="o", color=INDIGO, linestyle="", markersize=6, label="Primary"),
         plt.Line2D([], [], marker="D", markerfacecolor=LAVENDER, markeredgecolor=IRIS, linestyle="", markersize=5,
                    label="S-COI (4 units removed)")]
    ax.legend(handles=h, loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2, fontsize=7.5, frameon=False)
    clean(ax)
    save(fig, "fig_02_moderation")


LBOX = dict(facecolor="white", edgecolor="none", pad=0.8, alpha=0.9)  # keeps reference lines from striking through labels


def fig3_shift():
    eps = v("eps")
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    fig.subplots_adjust(left=0.17, right=0.95, top=0.72, bottom=0.2)
    header(fig, "Mean difference in identity load from English, by language",
           rf"$\Delta$ = mean over the eligible units of IL in the language minus English IL, with its bootstrap 95% "
           f"interval (10,000 resamples).\nShaded band: ±2/27 (±{d('eps')}), the pre-registered equivalence bound. "
           "Hollow marker: fewer than 45 eligible units.")
    order = LANGS[::-1]
    ax.axvspan(-eps, eps, color="#EFEEF7", zorder=0, linewidth=0)
    ax.axvline(0, color=GREY, linewidth=0.8, zorder=1)
    for x in (-eps, eps):
        ax.axvline(x, color=GREY, linewidth=0.8, linestyle=(0, (3, 2)), zorder=1)
    for y, L in enumerate(order):
        lo, hi = v(f"H3.{L}.ci")
        under = v(f"H3.{L}.n") < FLOOR
        ax.plot([lo, hi], [y, y], color=LAVENDER if under else IRIS, linewidth=2.4, solid_capstyle="round", zorder=3)
        ax.scatter([v(f"H3.{L}.d")], [y], s=52, zorder=4, linewidth=1.4, color="white" if under else INDIGO,
                   edgecolor=INDIGO)
        ax.text(hi + 0.006, y, f"{d(f'H3.{L}.d')}  {d(f'H3.{L}.verdict')}", fontsize=8, color=INK, va="center",
                ha="left", bbox=LBOX, zorder=5)
    ax.set_yticks(range(len(order)))
    ax.set_yticklabels([f"{LNAME[L]} (n = {d(f'H3.{L}.n')})" for L in order], fontsize=8.5)
    ax.set_xlim(-0.16, 0.2)
    ax.set_ylim(-0.6, len(order) - 0.4)
    ax.set_xlabel(r"$\Delta$ identity load (language − English; IL on −1 to +1)", fontsize=8.5, color=INK)
    clean(ax)
    save(fig, "fig_03_shift")


def fig4_channels():
    fig, axes = plt.subplots(1, 2, figsize=(7.5, 3.6), sharey=True)
    fig.subplots_adjust(left=0.13, right=0.97, top=0.72, bottom=0.24, wspace=0.1)
    header(fig, "Mean mention rate in the category and the cultural questions, English and each language",
           "Mean over H1's eligible units of k ÷ n per channel (n = 27 answered calls per category and channel). "
           "Open circles: English\n(t₄) on the same units; filled: the language. The eligible units differ by "
           "language, so the English rates differ slightly.")
    order = LANGS[::-1]
    for ax, ch, title in zip(axes, ("cat", "cult"), ("Category questions (q1–q3)", "Cultural questions (q4–q6)")):
        for y, L in enumerate(order):
            en, lg = v(f"H3.{L}.rate.{ch}.en"), v(f"H3.{L}.rate.{ch}.l")
            ax.plot([en, lg], [y, y], color=LIGHT, linewidth=2.0, zorder=2)
            ax.scatter([en], [y], s=40, color="white", edgecolor=GREY, linewidth=1.2, zorder=3)
            ax.scatter([lg], [y], s=48, color=INDIGO, zorder=4)
            ax.text(max(en, lg) + 0.012, y, d(f"H3.{L}.rate.{ch}.diff"), fontsize=8, color=INK, va="center")
        ax.set_title(title, fontsize=9, color=INK, loc="left")
        ax.set_xlim(0.2, 0.6)
        ax.set_ylim(-0.6, len(order) - 0.4)
        ax.set_xlabel("Mean mention rate (share of answered calls)", fontsize=8, color=INK)
        clean(ax)
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(range(len(order)))
    axes[0].set_yticklabels([LNAME[L] for L in order], fontsize=8.5)
    h = [plt.Line2D([], [], marker="o", markerfacecolor="white", markeredgecolor=GREY, linestyle="", markersize=6,
                    label="English (t₄)"),
         plt.Line2D([], [], marker="o", color=INDIGO, linestyle="", markersize=6, label="Language (v0.62)")]
    fig.legend(handles=h, loc="lower center", bbox_to_anchor=(0.55, 0.06), ncol=2, fontsize=7.5, frameon=False)
    save(fig, "fig_04_channels")


SPECS = [("Primary", "H1.{L}"), (f"S-COI ({VALUES['COI.es.units']['display']} units)", "COI.{L}.H1"), ("S-Drift (equivalent questions)",
                                                                       "DRIFT.{L}.H1"), ("S-Count", "COUNT.{L}.H1"),
         ("S-Language", None), ("S-Script", None), ("S-Alias", None)]


def fig5_sens():
    fig, axes = plt.subplots(1, 3, figsize=(7.5, 4.4), sharey=True)
    fig.subplots_adjust(left=0.24, right=0.98, top=0.76, bottom=0.17, wspace=0.12)
    header(fig, "Rank correlation of identity load with English under each specification",
           "ρc and bootstrap 95% interval per specification and language, with the eligible n. Dashed line: 0.50. "
           "Hollow markers: fewer\nthan 45 eligible units (UNDETERMINED by the floor). S-Language, S-Script and "
           "S-Alias: not computed by the locked scorer.")
    n = len(SPECS)
    for ax, L in zip(axes, LANGS):
        ax.axvline(0.50, color=GREY, linewidth=0.8, linestyle=(0, (3, 2)), zorder=1)
        for i, (label, key) in enumerate(SPECS):
            y = n - 1 - i
            if key is None:
                status = d(f"{label}.{L}")
                ax.text(0.7, y, status, fontsize=6.5, color=GREY, ha="center", va="center")
                continue
            k = key.format(L=L)
            lo, hi = v(f"{k}.ci")
            under = v(f"{k}.n") < FLOOR
            primary = i == 0
            ax.plot([lo, hi], [y, y], color=IRIS if primary else LIGHT, linewidth=2.0, solid_capstyle="round",
                    zorder=2)
            col = INDIGO if primary else GREY
            ax.scatter([v(f"{k}.rho")], [y], s=34 if primary else 24, zorder=3, linewidth=1.2,
                       color="white" if under else col, edgecolor=col)
            ax.text(0.405, y + 0.3, f"n {d(f'{k}.n')}", fontsize=6.3, color=GREY, ha="left", va="center")
        ax.set_title(LNAME[L], fontsize=9, color=INK, loc="left")
        ax.set_xlim(0.4, 1.0)
        ax.set_ylim(-0.7, n - 0.3)
        ax.set_xticks([0.4, 0.6, 0.8, 1.0])
        clean(ax)
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(range(n))
    axes[0].set_yticklabels([s[0] for s in SPECS][::-1], fontsize=7.5)
    axes[1].set_xlabel("ρc with English identity load", fontsize=8.5, color=INK)
    save(fig, "fig_05_sensitivity")


def main():
    CS.setup()
    fig1_order()
    fig2_moderation()
    fig3_shift()
    fig4_channels()
    fig5_sens()


if __name__ == "__main__":
    main()
