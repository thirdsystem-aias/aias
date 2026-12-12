#!/usr/bin/env python3
"""v0.64 paper figures (academic register): three figures.

The pre-registration (section 5.6) defines no figure set, so this is the author-side proposal: one figure for the Part 2
tests against their bars, one for the Part 1 primary test against its bars, one for the sensitivities. Every plotted value
and every label number is read from papers/v0_64/v64_values.json (values_v0_64.py), by key; nothing is typed except the
pre-registered bars. Comparisons with v0.46's three choosers are descriptive (the pre-registration sets no test between them)
and are drawn in neutral grey. Chart conventions of CLAUDE.md: bold top-left title, grey subtitle, thin Indigo rule, italic
grey source line, Akkurat Pro registered by chart_style.setup() with a sans-serif fallback.
Forked from scripts/build_charts_v65_paper.py (branch v0.65-paper-r2-dec03).

Run from the worktree root:  python3 scripts/build_charts_v64_paper.py
Outputs: reports/figs/v64/paper/fig_0N_<name>.pdf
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

VALUES = json.loads((ROOT / "papers/v0_64/v64_values.json").read_text(encoding="utf-8"))["values"]
OUT = ROOT / "reports/figs/v64/paper"
INDIGO, IRIS, LAVENDER, GREY, LIGHT, FAIL, INK = "#37237B", "#908EC5", "#BBB9DD", "#6E6E6E", "#CCCCCC", "#E4E4E4", "#1A1A1A"
SOURCE = ("Source: AIAS™ v0.64, osf/v64/v64_verdicts.json (score_v0_64.py --run, one run, 10 Dec 2026); pre-registration "
          "v0.64-prereg-r3 (OSF ec6wh/v64).\nModel: muse-spark-1.3 through Meta's API, not the Muse agent. Comparators: v0.45 (panel), "
          "v0.46 (Stage 2 report r2; OSF ec6wh/v46-stage2). Third System™")
SOURCE_NO46 = SOURCE.replace(" Comparators: v0.45 (panel), v0.46 (Stage 2 report r2; OSF ec6wh/v46-stage2).", " Comparator: v0.45 (panel).")
MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]
MNAME = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-argon": "Gemini 4 Argon"}
LBOX = dict(facecolor="white", edgecolor="none", pad=0.8, alpha=0.9)


def v(key):
    return VALUES[key]["value"]


def d(key):
    return VALUES[key]["display"]


def header(fig, title, subtitle, rule_y=0.845, source=None):
    fig.text(0.02, 0.985, title, fontsize=12, fontweight="bold", color=INK, ha="left", va="top")
    fig.text(0.02, 0.937, subtitle, fontsize=8.5, color=GREY, ha="left", va="top")
    fig.add_artist(plt.Line2D([0.02, 0.98], [rule_y, rule_y], color=INDIGO, linewidth=0.8))
    fig.text(0.02, 0.012, source or SOURCE, fontsize=6.3, color=GREY, fontstyle="italic", ha="left", va="bottom")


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


def vline(ax, x, y1, label):
    ax.axvline(x, color=GREY, linewidth=0.8, linestyle=(0, (3, 2)), zorder=1)
    ax.text(x, y1, label, fontsize=7.5, color=GREY, ha="center", va="bottom")


def fig1_part2():
    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    fig.subplots_adjust(left=0.30, right=0.95, top=0.72, bottom=0.22)
    header(fig, "Choice-weighted percentile of Muse Spark's choices, by test",
           "Ū (0.50 is chance) with its 90% bootstrap interval over calls, which is not the precision of Ū against the bar (§3.2).\n"
           "Dashed lines: 0.60 and 0.70; grey zone below 0.60. Muse Spark's points use its own P and R*, except the S-PanelP row\n"
           "(v0.46's three-model P). Grey diamonds: v0.46's values on that P (single models in the S-PanelP row). Descriptive only.", rule_y=0.80)
    rows = [("H1", "List choice, own P\n(primary; n = %s)" % d("P2.sq.H1.n")), ("PP", "List choice, v0.46's P\n(S-PanelP; n = %s)" % d("P2.sq.H1.n")),
            ("H2", "Open choice, own P\n(n = %s valid)" % d("P2.sq.H2.n")),
            ("H3", "List choice, own R*\n(n = %s on rated units)" % d("P2.sq.H3.n"))]
    comp = {"H1": None, "PP": float(d("v46_pooled")), "H2": float(d("v46_open")), "H3": float(d("v46_rank"))}
    ax.axvspan(0.40, 0.60, color=FAIL, zorder=0, linewidth=0)
    top = len(rows) - 0.45
    vline(ax, 0.60, top, "0.60")
    vline(ax, 0.70, top, "0.70")
    for i, (H, lab) in enumerate(rows[::-1]):
        y = i
        if H == "PP":
            ax.scatter([v("PanelP.H1")], [y], s=52, color=INDIGO, zorder=4)
            ax.text(v("PanelP.H1") + 0.012, y, f"{d('PanelP.H1')}  {d('PanelP.H1.verdict')}", fontsize=8, color=INK, va="center", ha="left", bbox=LBOX, zorder=5)
        else:
            lo, hi = v(f"P2.sq.{H}.ci")
            ax.plot([lo, hi], [y, y], color=IRIS, linewidth=2.4, solid_capstyle="round", zorder=3)
            ax.scatter([v(f"P2.sq.{H}.U")], [y], s=52, color=INDIGO, zorder=4)
            ax.text(hi + 0.012, y, f"{d(f'P2.sq.{H}.U')}  {d(f'P2.sq.{H}.verdict')}", fontsize=8, color=INK, va="center", ha="left", bbox=LBOX, zorder=5)
        if comp[H] is not None:
            ax.scatter([comp[H]], [y + 0.22], s=34, marker="D", color="white", edgecolor=GREY, linewidth=1.0, zorder=4)
        if H == "PP":
            for m in ("claude-fable-5-2", "gemini-4-carbon", "gpt-6.2-astra"):
                ax.scatter([v(f"v46.{m}")], [y + 0.22], s=16, marker="D", color=LIGHT, edgecolor=GREY, linewidth=0.5, zorder=3)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([lab for _, lab in rows[::-1]], fontsize=8)
    ax.set_xlim(0.40, 1.02)
    ax.set_ylim(-0.6, len(rows) - 0.3)
    ax.set_xlabel("Ū (choice-weighted AUC of the chosen brand's within-category percentile)", fontsize=8.5, color=INK)
    h = [plt.Line2D([], [], marker="o", color=INDIGO, linestyle="", markersize=6, label="Muse Spark (this study)"),
         plt.Line2D([], [], marker="D", markerfacecolor="white", markeredgecolor=GREY, linestyle="", markersize=5, label="v0.46, on its three-model P (descriptive)")]
    ax.legend(handles=h, loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, fontsize=7.5, frameon=False)
    clean(ax)
    save(fig, "fig_01_part2_tests")


def fig2_part1():
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    fig.subplots_adjust(left=0.36, right=0.93, top=0.72, bottom=0.17)
    header(fig, "Agreement of Muse Spark's brand order with the v0.45 panel",
           "Pooled within-substrate rank correlation ρpw of recall Presence over the 112 brands (S-Q), with the 95% bootstrap interval for the\n"
           "primary test. Dashed lines: 0.50, 0.70 and the third condition (smallest yardstick value minus 0.05); grey zone below 0.50.\n"
           "Yardstick rows: each panel model against the mean of the other two.", rule_y=0.82, source=SOURCE_NO46)
    ax.axvspan(0.30, 0.50, color=FAIL, zorder=0, linewidth=0)
    rowsl = []
    rowsl.append(("Muse Spark, panel mean of three\n(primary test)", v("OA.sq.rho"), v("OA.sq.ci"), True))
    for k, nm in (("gpt-6-astra+gemini-4-argon", "Muse Spark, GPT-6 Astra + Gemini 4 Argon"),
                  ("claude-fable-5-2+gemini-4-argon", "Muse Spark, Claude Fable 5.2 + Gemini 4 Argon"),
                  ("claude-fable-5-2+gpt-6-astra", "Muse Spark, Claude Fable 5.2 + GPT-6 Astra")):
        rowsl.append((nm, v(f"OA.sq.pair.{k}"), None, False))
    for m in MODELS:
        rowsl.append((f"{MNAME[m]}, other two (yardstick)", v(f"OA.sq.loo.{m}"), None, False))
    n = len(rowsl)
    top = n - 0.4
    vline(ax, 0.50, top, "0.50")
    vline(ax, 0.70, top, "0.70")
    vline(ax, v("OA.sq.floor"), top + 0.35, d("OA.sq.floor"))
    for i, (lab, x, c, prim) in enumerate(rowsl):
        y = n - 1 - i
        if c:
            ax.plot(c, [y, y], color=IRIS, linewidth=2.4, solid_capstyle="round", zorder=3)
        ax.scatter([x], [y], s=52 if prim else 34, color=INDIGO if prim else ("white" if i >= 4 else LAVENDER),
                   edgecolor=INDIGO if i < 4 else GREY, linewidth=1.2, zorder=4)
        ax.text((c[1] if c else x) + 0.012, y, f"{num3(x)}" + (f"  {d('OA.sq.verdict')}" if prim else ""), fontsize=8, color=INK, va="center", ha="left", bbox=LBOX, zorder=5)
    ax.set_yticks(range(n))
    ax.set_yticklabels([r[0] for r in rowsl[::-1]], fontsize=7.8)
    ax.set_xlim(0.30, 1.15)
    ax.set_xticks([0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
    ax.set_ylim(-0.6, n - 0.1)
    ax.set_xlabel("ρpw of recall Presence (π̂), S0, three runs", fontsize=8.5, color=INK)
    clean(ax)
    save(fig, "fig_02_part1_order")


def num3(x):
    return f"{x:.3f}"


def fig3_sensitivities():
    specs = [("Primary", "Primary"), ("S-COI", "S-COI"), ("S-Recall", "S-Recall"), ("S-PanelP", "S-PanelP"), ("S-Pos-a", "S-Pos-a"),
             ("LOCO-skincare", "without skincare"), ("LOCO-cosmetics", "without cosmetics"), ("LOCO-cars", "without cars"), ("LOCO-spirits", "without spirits")]
    fig, axes = plt.subplots(1, 3, figsize=(7.5, 4.7), sharey=True)
    fig.subplots_adjust(left=0.2, right=0.97, top=0.72, bottom=0.14, wspace=0.12)
    header(fig, "Part 2 tests under each pre-registered sensitivity",
           "Ū for the primary List test and the Ranking test, and the odds ratio of Ranking beyond Presence, by specification. Filled marker: the\n"
           "verdict is CONFIRMED; hollow: MARGINAL. Dashed line: the 0.70 bar (Ū) or 1.25 (odds ratio). S-Pos-a is defined for the two Ū tests only.\n"
           "Verdict changes against the primary: Ranking under the cosmetics and spirits exclusions, Ranking beyond Presence without cars.", rule_y=0.80)
    panels = [("H1", "List choice, Ū", 0.70, "U"), ("H3", "Ranking, List choice, Ū", 0.70, "U"), ("H4", "Ranking beyond Presence, OR", 1.25, "OR")]
    n = len(specs)
    for ax, (H, title, bar, kind) in zip(axes, panels):
        ax.axvline(bar, color=GREY, linewidth=0.8, linestyle=(0, (3, 2)), zorder=1)
        for i, (key, lab) in enumerate(specs):
            y = n - 1 - i
            cell = V_cell(key, H)
            if cell is None:
                continue
            est, verdict = cell
            ax.scatter([est], [y], s=44, zorder=4, linewidth=1.3, color=INDIGO if verdict == "CONFIRMED" else "white", edgecolor=INDIGO)
            ax.text(est, y + 0.32, f"{est:.3f}" if kind == "U" else f"{est:.2f}", fontsize=6.8, color=INK, ha="center", va="bottom", bbox=LBOX)
        ax.set_title(title, fontsize=8.5, color=INK, loc="left")
        ax.set_yticks(range(n))
        ax.set_yticklabels([lab for _, lab in specs][::-1], fontsize=7.8)
        ax.set_ylim(-0.6, n - 0.2)
        if kind == "U":
            ax.set_xlim(0.60, 0.88)
        else:
            ax.set_xlim(1.0, 3.5)
        ax.tick_params(axis="x", labelsize=7.5)
        clean(ax)
    save(fig, "fig_03_sensitivities")


def V_cell(key, H):
    k = f"SENS.{key}.{H}.verdict"
    if k not in VALUES or VALUES[f"SENS.{key}.{H}.cell"]["value"] is None:
        return None
    if H == "H4":
        est = float(VALUES[f"SENS.{key}.{H}.cell"]["value"][0])
    else:
        est = float(VALUES[f"SENS.{key}.{H}.U"]["value"])
    return est, VALUES[k]["value"]


if __name__ == "__main__":
    CS.setup()
    fig1_part2()
    fig2_part1()
    fig3_sensitivities()
