#!/usr/bin/env python3
"""
build_charts_v1_21.py - the four figures of the v1.21 paper, drawn from v1.21's output files only.

Inputs (all read, none typed): osf/methodology/v1_21/outputs/v1_21_verdicts.json (Stage C),
osf/methodology/v1_21/outputs/stage_j_v1_21.json (Stage J), osf/methodology/v1_21/outputs/exploratory_t1_t3_v1_21.json
(section 10, RQ3). Output: papers/v1_21/figs/chart_0N_*.pdf. Paper figures, academic register: one insight per chart in
Indigo, everything else in warm neutrals (CLAUDE.md data-visualization rules v2). Chart titles say what is plotted.
"""
import glob
import json
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "osf/methodology/v1_21/outputs"
FIGS = Path(__file__).resolve().parent / "figs"
INDIGO, JADE, GREY, LIGHT, BAND = "#37237B", "#06927C", "#8A8178", "#CFC8BF", "#F2EEE9"

for f in glob.glob(os.path.expanduser("~/Library/Fonts/Akkurat*")) + glob.glob(os.path.expanduser("~/.fonts/Akkurat/*")):
    try:
        font_manager.fontManager.addfont(f)
    except Exception:
        pass
plt.rcParams["font.family"] = ["Akkurat Pro", "Carlito", "sans-serif"]
plt.rcParams["font.size"] = 9

V = json.loads((OUT / "v1_21_verdicts.json").read_text())
SJ = json.loads((OUT / "stage_j_v1_21.json").read_text())
EX = json.loads((OUT / "exploratory_t1_t3_v1_21.json").read_text())
SOURCE = "Source: v1.21 output files (pre-registration tag v1.21-prereg-r1); Third System."


def frame(fig, ax, title, subtitle):
    fig.text(0.02, 0.97, title, fontsize=11, fontweight="bold", ha="left", va="top")
    fig.text(0.02, 0.915, subtitle, fontsize=8.5, color=GREY, ha="left", va="top")
    fig.add_artist(plt.Line2D([0.02, 0.98], [0.885, 0.885], color=INDIGO, lw=0.8, transform=fig.transFigure))
    fig.text(0.02, 0.015, SOURCE, fontsize=7, color=GREY, style="italic", ha="left", va="bottom")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def bands(ax):
    ax.axvspan(-1, 0.30, color=BAND, zorder=0)
    ax.axvline(0.30, color=GREY, lw=0.7, ls="--", zorder=1)
    ax.axvline(0.50, color=GREY, lw=0.7, ls="--", zorder=1)
    ax.text(0.30, 1.0, " 0.30", transform=ax.get_xaxis_transform(), fontsize=7, color=GREY, va="bottom")
    ax.text(0.50, 1.0, " 0.50", transform=ax.get_xaxis_transform(), fontsize=7, color=GREY, va="bottom")


def dotrows(ax, rows):
    """rows: (label, rho, ci95, highlight). Plots rho with its 95% bootstrap interval, top to bottom."""
    for i, (lab, r, c, hi) in enumerate(rows):
        y = len(rows) - 1 - i
        col = INDIGO if hi else GREY
        if c:
            ax.plot(c, [y, y], color=col if hi else LIGHT, lw=2.2 if hi else 1.6, solid_capstyle="round", zorder=2)
        ax.plot([r], [y], "o", color=col, ms=6 if hi else 5, zorder=3)
        ax.text(r, y + 0.22, f"{r:.3f}", fontsize=7, color=col, ha="center", va="bottom", zorder=4,
                bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none", alpha=0.85))
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in reversed(rows)], fontsize=8)
    ax.set_ylim(-0.7, len(rows) - 0.3)


def chart_confusion():
    conf = SJ["H1_t5_Judge_Agreement"]["confusion_J1_rows_J2_cols"]
    vals = [-2, -1, 0, 1, 2]
    m = [[conf.get(f"{a}|{b}", 0) for b in vals] for a in vals]
    fig, ax = plt.subplots(figsize=(6.0, 4.6))
    fig.subplots_adjust(left=0.16, right=0.96, top=0.80, bottom=0.17)
    ax.imshow([[1 if a == b else 0 for b in range(5)] for a in range(5)], cmap=matplotlib.colors.ListedColormap(["#FFFFFF", "#E7E3F1"]))
    for a in range(5):
        for b in range(5):
            ax.text(b, a, f"{m[a][b]:,}", ha="center", va="center", fontsize=8.5,
                    color=INDIGO if a == b else (GREY if m[a][b] else LIGHT), fontweight="bold" if a == b else "normal")
    ax.set_xticks(range(5)); ax.set_xticklabels([f"{v:+d}" if v else "0" for v in vals])
    ax.set_yticks(range(5)); ax.set_yticklabels([f"{v:+d}" if v else "0" for v in vals])
    ax.set_xlabel("J2 valence (GPT-6.1 Sol)"); ax.set_ylabel("J1 valence (Claude Opus 5.5)")
    n = sum(map(sum, m))
    frame(fig, ax, "Valence from the two judges on each t5 window",
          f"Window counts, J1 valence (rows) by J2 valence (columns); {n:,} windows valid under both judges")
    fig.savefig(FIGS / "chart_01_judge_confusion.pdf"); plt.close(fig)


def chart_separability():
    sec = V["secondaries"]
    rows = [("TONE with P, t5 (H2_t5)", V["H2_t5_Sep_Presence"]["rho"], V["H2_t5_Sep_Presence"]["ci95"], True),
            ("TONE with P, t4 (H5_t4)", V["H5_t4_Sep_Presence"]["rho"], V["H5_t4_Sep_Presence"]["ci95"], False),
            ("TONE with C*, t5 (H3_t5)", V["H3_t5_Sep_Consistency"]["rho"], V["H3_t5_Sep_Consistency"]["ci95"], False),
            ("CONTRAST with P, t5", sec["CONTRAST"]["H2_t5"]["rho"], sec["CONTRAST"]["H2_t5"]["ci95"], False),
            ("TONE_NV with P, t5", sec["TONE_NV"]["H2_t5"]["rho"], sec["TONE_NV"]["H2_t5"]["ci95"], False),
            ("S_res with P, t5", sec["S_res"]["H2_t5"]["rho"], sec["S_res"]["H2_t5"]["ci95"], False),
            ("S_ref with P, t5", sec["S_ref"]["H2_t5"]["rho"], sec["S_ref"]["H2_t5"]["ci95"], False)]
    fig, ax = plt.subplots(figsize=(6.5, 4.4))
    fig.subplots_adjust(left=0.31, right=0.96, top=0.79, bottom=0.17)
    bands(ax); dotrows(ax, rows)
    ax.set_xlim(-0.3, 1.0); ax.set_xlabel(r"$\rho_w$ (pooled within-category Spearman), 95% bootstrap interval")
    frame(fig, ax, "Rank correlations of TONE and the secondary measures with Presence and Consistency",
          "Shaded: CONFIRMED band (|rho| <= 0.30); FALSIFIED at |rho| >= 0.50. Only the top row is the gate row")
    fig.savefig(FIGS / "chart_02_separability.pdf"); plt.close(fig)


def chart_sensitivities():
    S = V["sensitivities"]
    rows = [("Primary", V["H2_t5_Sep_Presence"]["rho"], V["H2_t5_Sep_Presence"]["ci95"], True)]
    for k, s in S.items():
        h = s["H2_t5_Sep_Presence"]
        rows.append((k.replace("_", " "), h["rho"], h.get("ci95"), False))
    fig, ax = plt.subplots(figsize=(6.5, 5.0))
    fig.subplots_adjust(left=0.40, right=0.96, top=0.81, bottom=0.14)
    bands(ax); dotrows(ax, rows)
    ax.set_xlim(-0.1, 0.9); ax.set_xlabel(r"$\rho_w$(TONE, P) at t5, 95% bootstrap interval")
    frame(fig, ax, "The H2_t5 statistic under each pre-registered sensitivity",
          "Primary row in Indigo; a sensitivity is reported and never changes a verdict or the gate (v1.21 section 10)")
    fig.savefig(FIGS / "chart_03_sensitivities.pdf"); plt.close(fig)


def chart_waves():
    pw, s120 = EX["per_wave"], EX["v1_20_S_values"]["H2"]
    waves = ["t1", "t2", "t3"]
    x = [0, 1, 2]
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    fig.subplots_adjust(left=0.10, right=0.80, top=0.79, bottom=0.17)
    ax.axhspan(-1, 0.30, color=BAND, zorder=0)
    for yv in (0.30, 0.50):
        ax.axhline(yv, color=GREY, lw=0.7, ls="--", zorder=1)
    t = [pw[w]["TONE"]["rho_w_with_P"]["rho"] for w in waves]
    s = [s120[w]["rho"] for w in waves]
    ax.plot(x, s, "-o", color=GREY, ms=5, lw=1.4, zorder=2)
    ax.plot(x, t, "-o", color=INDIGO, ms=6, lw=2.0, zorder=3)
    ax.plot([3.4], [V["secondaries"]["S_ref"]["H2_t5"]["rho"]], "o", color=GREY, ms=5, zorder=2)
    ax.plot([3.4], [V["H2_t5_Sep_Presence"]["rho"]], "o", color=INDIGO, ms=6, zorder=3)
    for xi, a, b in zip(x + [3.4], t + [V["H2_t5_Sep_Presence"]["rho"]], s + [V["secondaries"]["S_ref"]["H2_t5"]["rho"]]):
        # r1: the higher value is labelled above its point and the lower below, a fixed 9 pt away, so close pairs
        # (t1: 0.471 and 0.477) no longer overlap each other or the lines
        for v, col in ((a, INDIGO), (b, GREY)):
            up = v >= (b if v is a else a)
            ax.annotate(f"{v:.3f}", (xi, v), xytext=(0, 9 if up else -9), textcoords="offset points", color=col,
                        fontsize=7, ha="center", va="bottom" if up else "top", zorder=5,
                        bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none", alpha=0.85))
    ax.axvline(2.7, color=LIGHT, lw=0.8)
    ax.text(2.75, 0.04, "confirmatory\nwave", fontsize=7, color=GREY, va="bottom")
    ax.text(1.0, 0.04, "legacy waves, exploratory (described, not tested)", fontsize=7, color=GREY, ha="center", va="bottom")
    ax.set_xticks(x + [3.4]); ax.set_xticklabels(["t1", "t2", "t3", "t5"])
    ax.set_xlim(-0.3, 4.0); ax.set_ylim(0.0, 0.65)
    ax.set_ylabel(r"$\rho_w$ with Presence")
    ax.text(4.05, V["H2_t5_Sep_Presence"]["rho"], "TONE", color=INDIGO, fontsize=8, va="center", clip_on=False)
    ax.text(4.05, V["secondaries"]["S_ref"]["H2_t5"]["rho"], "S (S_ref at t5)", color=GREY, fontsize=8, va="center", clip_on=False)
    frame(fig, ax, "Rank correlation with Presence by wave, TONE beside the first Sentiment score",
          "t1 to t3: v1.11 judgements (S as v1.20 scored it); t5: this study. Shaded: |rho| <= 0.30")
    fig.savefig(FIGS / "chart_04_waves.pdf"); plt.close(fig)


if __name__ == "__main__":
    FIGS.mkdir(parents=True, exist_ok=True)
    chart_confusion(); chart_separability(); chart_sensitivities(); chart_waves()
    print("charts:", sorted(p.name for p in FIGS.glob("chart_*.pdf")))
