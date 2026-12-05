#!/usr/bin/env python3
"""
v1.26 Coverage Paper B (wording study) -- figure builder (paper register; house style of build_charts_v122.py and
scripts/chart_style.py). Every value drawn is read through papers/v1_26/v126_values.py from the registered verdict
file (osf/methodology/v1_26/outputs/v126_verdicts.json), the S-Q+ verdict file (sensitivity/v126_verdicts_SQplus.json,
DEVIATIONS Entry 3), Paper A's verdict file or the locked scorer's constants. Nothing is re-scored.
Titles say what is plotted and never repeat a finding heading (CLAUDE.md chart conventions). One chart per finding:
  chart_01_primary       H33_Retest, H33_W1, H33_W2 (section 3.2 to 3.4)
  chart_02_separability  H33_Sep_W1, H33_Sep_W2 (3.6)
  chart_03_panels        H33_NF_W1, H33_NF_W2 against N3 (3.7)
  chart_04_lists         list length and rated units per arm (3.8)
  chart_05_sensitivity   S1 to S7 and S-Q+ verdicts (3.9, 3.10)
Usage (worktree root): ~/aias/venv/bin/python scripts/build_charts_v126.py
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch, Rectangle  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "papers/v1_26"))
import chart_style as cs  # noqa: E402
import v126_values as VV  # noqa: E402
cs.setup()

OUT = ROOT / "reports/figs/v126"
SOURCE = ("Source: AIAS Methodology v1.26, Coverage Paper B (wording) | pre-registration v1.26-prereg-r1 | "
          "v126_verdicts.json | Third System")
WARM = "#8C8279"
INK = "#1A1A1A"
FAIL = "#E4E4E4"


def header(fig, title, subtitle):
    cs.add_header(fig, title, subtitle)
    y = 1.0 - (0.74 / fig.get_figheight())
    fig.add_artist(Line2D([cs.LEFT_X, 0.985], [y, y], transform=fig.transFigure, color=cs.INDIGO, lw=0.6))


def save(fig, name, note):
    _, _, _, vy, sy = cs._compute_positions(fig)
    fig.text(cs.LEFT_X, vy, note, fontsize=cs.FONT_SIZES["verdict"], color=cs.INDIGO, fontstyle="italic",
             ha="left", va="bottom")
    fig.text(cs.LEFT_X, sy, SOURCE, fontsize=cs.FONT_SIZES["source"], color=cs.GRAY, fontstyle="italic",
             ha="left", va="bottom")
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.pdf", **cs.SAVEFIG_PARAMS)
    plt.close(fig)
    print(f"  wrote {(OUT / (name + '.pdf')).relative_to(ROOT)}")


def test(V, t):
    x = V["tests"][t]
    return x["rho_w"], x["ci95_rho_w"][0], x["ci95_rho_w"][1], x["n"], x["p_perm"]


def chart_01(v, V, K):
    rt = V["tests"]["H33_Retest"]["rho_w"]
    rows = [("Retest\nPaper A against W0", "H33_Retest", WARM),
            ("Five brands (W1)\nW0 against W1", "H33_W1", cs.INDIGO),
            ("“Best” (W2)\nW0 against W2", "H33_W2", WARM)]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero_short"])
    lc, lf = rt - K["GAP_CONF"], rt - K["GAP_FALS"]
    ax.axhspan(-0.4, lf, color=FAIL, zorder=0, lw=0)
    ax.axhline(lc, color=cs.GRAY, lw=0.9, ls=(0, (4, 2)), zorder=1)
    ax.axhline(lf, color=cs.GRAY, lw=0.9, ls=":", zorder=1)
    ax.axhline(0, color="#CCCCCC", lw=0.6, zorder=1)
    for i, (lab, t, col) in enumerate(rows):
        r, lo, hi, n, p = test(V, t)
        ax.plot([i, i], [lo, hi], color=col, lw=1.6, zorder=2)
        ax.scatter([i], [r], s=60, color=col, zorder=3, edgecolor="white", lw=0.6)
        ax.text(i + 0.07, r, f"{VV.r3(r)}  (n = {n}, p = {VV.pv(p)})", fontsize=8, color=INK if col == WARM else col,
                ha="left", va="center", fontweight="bold" if col == cs.INDIGO else "normal")
    ax.text(-0.47, lc + 0.015, f"$\\rho_T$ − {VV.r2(K['GAP_CONF'])} = {VV.r3(lc)}", fontsize=7.4,
            color=INK, ha="left", va="bottom")
    ax.text(-0.47, lf - 0.015, f"$\\rho_T$ − {VV.r2(K['GAP_FALS'])} = {VV.r3(lf)}", fontsize=7.4,
            color=INK, ha="left", va="top")
    ax.set_xticks(range(3))
    ax.set_xticklabels([r[0] for r in rows], fontsize=8.2)
    ax.set_xlim(-0.5, 2.7)
    ax.set_ylim(-0.4, 1.0)
    ax.set_ylabel("within-category $\\rho_w$ of Cov*", fontsize=9)
    header(fig, "Rank agreement of Cov* for the retest and the two variant wordings",
           "Panel N3 (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon); units rated in both compared answer sets; "
           "95% bootstrap intervals")
    fig.subplots_adjust(top=0.76, bottom=0.2, left=0.1, right=0.97)
    save(fig, "chart_01_primary", f"H33_Retest {V['verdicts']['H33_Retest']} | H33_W1 {V['verdicts']['H33_W1']} | "
                                  f"H33_W2 {V['verdicts']['H33_W2']} | study verdict {V['verdicts']['overall']}")


def chart_02(v, V, PA):
    pa = PA["legs"]["H3_Sep_NamingRate"]
    rows = [("Paper A\n(Paper A’s wording)", pa["rho_w"], pa["ci95_rho_w"][0], pa["ci95_rho_w"][1], pa["n"],
             cs.GRAY),
            ("Five brands (W1)", *test(V, "H33_Sep_W1")[:4], cs.INDIGO),
            ("“Best” (W2)", *test(V, "H33_Sep_W2")[:4], WARM)]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero_short"])
    ax.axhspan(-0.30, 0.30, color=cs.PALETTE["indigo_t3"], alpha=0.30, zorder=0, lw=0)
    for y in (0.5, -0.5):
        ax.axhline(y, color=cs.GRAY, lw=0.8, ls=":", zorder=1)
    ax.axhline(0, color="#CCCCCC", lw=0.6, zorder=1)
    for i, (lab, r, lo, hi, n, col) in enumerate(rows):
        ax.plot([i, i], [lo, hi], color=col, lw=1.6, zorder=2)
        ax.scatter([i], [r], s=60, color=col, zorder=3, edgecolor="white", lw=0.6)
        ax.text(i + 0.07, r, f"{VV.r3(r)}  (n = {n})", fontsize=8, color=col if col == cs.INDIGO else INK,
                ha="left", va="center", fontweight="bold" if col == cs.INDIGO else "normal")
    ax.set_xticks(range(3))
    ax.set_xticklabels([r[0] for r in rows], fontsize=8.2)
    ax.set_xlim(-0.5, 2.7)
    ax.set_ylim(-0.75, 0.9)
    ax.set_ylabel("$\\rho_w$(Cov*, naming rate)", fontsize=9)
    ax.legend(handles=[Patch(color=cs.PALETTE["indigo_t3"], alpha=0.5, label="|$\\rho_w$| ≤ 0.30"),
                       Line2D([], [], color=cs.GRAY, ls=":", label="|$\\rho_w$| = 0.50")],
              loc="lower right", fontsize=7.4, ncol=2)
    header(fig, "Correlation of Cov* with the brand’s naming rate, by wording",
           "Panel N3, rated units of each arm; Paper A from its verdict file; 95% bootstrap intervals")
    fig.subplots_adjust(top=0.76, bottom=0.23, left=0.1, right=0.97)
    save(fig, "chart_02_separability", f"H33_Sep_W1 {V['verdicts']['H33_Sep_W1']} | "
                                       f"H33_Sep_W2 {V['verdicts']['H33_Sep_W2']}")


def chart_03(v, V, K):
    rt = V["tests"]["H33_Retest"]["rho_w"]
    lc, lf = rt - K["GAP_CONF"], rt - K["GAP_FALS"]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero_short"])
    ax.axhspan(-0.4, lf, color=FAIL, zorder=0, lw=0)
    ax.axhline(lc, color=cs.GRAY, lw=0.9, ls=(0, (4, 2)), zorder=1)
    ax.axhline(lf, color=cs.GRAY, lw=0.9, ls=":", zorder=1)
    ax.axhline(0, color="#CCCCCC", lw=0.6, zorder=1)
    groups = [("Five brands (W1)", "H33_W1", "H33_NF_W1"), ("“Best” (W2)", "H33_W2", "H33_NF_W2")]
    for g, (lab, tn3, tnf) in enumerate(groups):
        for j, (t, col, pan) in enumerate(((tn3, WARM, "N3"), (tnf, cs.INDIGO, "NF"))):
            x = g + (j - 0.5) * 0.36
            r, lo, hi, n, p = test(V, t)
            ax.plot([x, x], [lo, hi], color=col, lw=1.6, zorder=2)
            ax.scatter([x], [r], s=55, color=col, zorder=3, edgecolor="white", lw=0.6)
            ax.text(x + 0.05, r, f"{pan} {VV.r3(r)} ({V['verdicts'][t]})", fontsize=7.6,
                    color=col if col == cs.INDIGO else INK, ha="left", va="center")
    ax.text(-0.57, lc + 0.015, f"$\\rho_T$(N3) − {VV.r2(K['GAP_CONF'])}", fontsize=7.4, color=INK, ha="left",
            va="bottom")
    ax.text(-0.57, lf - 0.015, f"$\\rho_T$(N3) − {VV.r2(K['GAP_FALS'])}", fontsize=7.4, color=INK, ha="left",
            va="top")
    ax.set_xticks([0, 1])
    ax.set_xticklabels([g[0] for g in groups], fontsize=8.4)
    ax.set_xlim(-0.6, 1.7)
    ax.set_ylim(-0.4, 1.0)
    ax.set_ylabel("$\\rho_w$ of Cov*, W0 against the variant", fontsize=9)
    ax.legend(handles=[Line2D([], [], marker="o", color=WARM, label="N3: GPT-6 Astra (Paper A’s panel)"),
                       Line2D([], [], marker="o", color=cs.INDIGO, label="NF: GPT-6.2 Astra in its place")],
              loc="upper left", fontsize=7.4)
    header(fig, "Variant-wording rank agreement of Cov* on the two panels",
           "Both panels judged against N3’s retest (cross-panel benchmark for NF); 95% bootstrap intervals")
    fig.subplots_adjust(top=0.76, bottom=0.14, left=0.1, right=0.97)
    save(fig, "chart_03_panels", f"H33_NF_W1 {V['verdicts']['H33_NF_W1']} | H33_NF_W2 {V['verdicts']['H33_NF_W2']}")


def chart_04(v, V):
    arms = VV.ARMS
    labels = ["W0\nPaper A’s wording", "W1\nfive brands", "W2\n“best”"]
    cols = [WARM, cs.INDIGO, WARM]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=cs.FIGSIZE["hero_short"])
    mean = [V["MC"]["MC_ListLength"][a]["mean_registry_brands"] for a in arms]
    rated = [V["rated"][f"N3/{a}"] for a in arms]
    for ax, vals, fmt, yl in ((a1, mean, VV.r2, "registry brands per situation answer"),
                              (a2, rated, str, "rated brand units (panel N3)")):
        ax.bar(range(3), vals, color=cols, width=0.6, zorder=2)
        for i, x in enumerate(vals):
            ax.text(i, x, fmt(x), ha="center", va="bottom", fontsize=8.2,
                    color=cs.INDIGO if i == 1 else INK, fontweight="bold" if i == 1 else "normal")
        ax.set_xticks(range(3))
        ax.set_xticklabels(labels, fontsize=7.8)
        ax.set_ylabel(yl, fontsize=8.4)
        ax.set_ylim(0, max(vals) * 1.2)
    header(fig, "Registry brands per situation answer and rated units, by arm",
           "Left: situation answers of all four models; right: units meeting Cov*’s rating floor on N3")
    fig.subplots_adjust(top=0.76, bottom=0.2, left=0.08, right=0.98, wspace=0.3)
    save(fig, "chart_04_lists", "MC_ListLength (descriptive, no verdict)")


ABBR = {"CONFIRMED": "C", "MARGINAL": "M", "FALSIFIED": "F", "UNDETERMINED": "U"}


def chart_05(v, V, Q):
    cols = [("Retest", "H33_Retest"), ("Five brands", "H33_W1"), ("“Best”", "H33_W2"),
            ("Study verdict", "overall")]
    rows = [("Registered", V["verdicts"])]
    names = {"S1_floor_6": "S1, floor 6", "S1_floor_28": "S1, floor 28", "S2_equal_weight_null": "S2, equal-weight null",
             "S3_uncentred": "S3, uncentred $\\rho_w$", "S4_without_COI_brands": "S4, without COI brands",
             "S6_raw_cov_k2": "S6, raw Cov (k = 2)", "S7_units_rated_in_all_four": "S7, rated in all four"}
    for k, lab in names.items():
        rows.append((lab, V["sensitivities"][k]["verdicts"]))
    rows.append(("S-Q+ (Entry 3, after scoring)", Q["verdicts"]))
    base = V["verdicts"]
    fig, ax = plt.subplots(figsize=(7.5, 4.3))
    for i, (lab, d) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.text(-0.55, y, lab, ha="right", va="center", fontsize=8.2, color=INK)
        for j, (_, t) in enumerate(cols):
            w = d[t]
            diff = i > 0 and w != base[t]
            ax.add_patch(Rectangle((j - 0.42, y - 0.38), 0.84, 0.76, facecolor="#FFFFFF" if not diff else
                                   cs.PALETTE["indigo_t3"], edgecolor=cs.INDIGO if diff else "#CCCCCC",
                                   lw=1.2 if diff else 0.6, zorder=2))
            ax.text(j, y, ABBR[w], ha="center", va="center", fontsize=9, zorder=3,
                    color=cs.INDIGO if diff else INK, fontweight="bold" if diff else "normal")
    for j, (lab, _) in enumerate(cols):
        ax.text(j, len(rows) - 0.25, lab, ha="center", va="bottom", fontsize=8.4, color=INK, fontweight="bold")
    ax.set_xlim(-2.6, 3.6)
    ax.set_ylim(-0.7, len(rows) + 0.3)
    ax.axis("off")
    header(fig, "Verdicts of the primary tests under each sensitivity analysis",
           "C confirmed, M marginal, F falsified, U undetermined; shaded cells differ from the registered verdict; "
           "S5 reports ranges only")
    fig.subplots_adjust(top=0.84, bottom=0.08, left=0.02, right=0.98)
    save(fig, "chart_05_sensitivity", "Sensitivity analyses never change a registered verdict (pre-registration §7)")


def main():
    v, src = VV.load()
    V, Q, PA, K = src["V"], src["SQV"], src["PA"], src["SC"]
    chart_01(v, V, K)
    chart_02(v, V, PA)
    chart_03(v, V, K)
    chart_04(v, V)
    chart_05(v, V, Q)


if __name__ == "__main__":
    main()
