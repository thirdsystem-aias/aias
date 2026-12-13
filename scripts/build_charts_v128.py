#!/usr/bin/env python3
"""
v1.28 paper (identity-load follow-up, H35) -- figure builder (paper register; house style of build_charts_v119.py:
scripts/chart_style.py, bold title top-left, gray subtitle, thin Indigo rule, italic source line citing the tag).

Reads only the locked, already-scored outputs (SHA-256 checked; nothing is re-scored):
  osf/methodology/v1_28/outputs/v128_verdicts.json   every statistic printed on a chart is one of its leaves
  osf/methodology/v1_28/outputs/v128_unit_table.csv  the points of charts 1 and 3 (ranked within industry for display)
Titles say what is plotted and never repeat a finding (CLAUDE.md, chart conventions).

  chart_01_il_cov_ranks      finding 1, H35_IL_Coverage (primary)
  chart_02_estimates_bands   finding 2, H35_IL_Robust (with the primary beside it)
  chart_03_il_cue_ranks      finding 3, H35_IL_CueType
  chart_04_verdict_grid      finding 4, sensitivities and the pooled secondary
  chart_05_checks            finding 5, manipulation and data-quality checks
Usage: python3 scripts/build_charts_v128.py
"""
import csv
import hashlib
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import chart_style as cs  # noqa: E402
cs.setup()

D = ROOT / "osf/methodology/v1_28/outputs"
VERDICTS, TABLE = D / "v128_verdicts.json", D / "v128_unit_table.csv"
ENTRY3 = ROOT / "osf/methodology/v1_28/postlock/correction_entry3_v1_28.json"
SHA = {VERDICTS: "893536bd1437858dfc6c98b49cae1eaad8d2107021cd9f0298c08f9d35b5a864",
       TABLE: "3e7bfb4b9b1935f3b5888d4b010cbd49479014106eb0e4da6732c7c494baa0c8",
       ENTRY3: "8198d8761c05d629979965d80b4f3d48f9908031cd3d9bfd98de9513978064f6"}
OUT = ROOT / "reports/figs/v128"
TAG = "v1.28-prereg-r1"
IND = ["INS", "HOT", "GRO", "QSR", "APR", "PHA", "CVF", "FAS"]
IND_NAME = {"INS": "car insurance", "HOT": "hotels", "GRO": "grocery", "QSR": "fast food", "APR": "clothing",
            "PHA": "pharmacies", "CVF": "convenience/fuel", "FAS": "luxury fashion"}
IND_COL = dict(zip(IND, ["indigo", "warm", "teal", "blue", "green_t1", "magenta", "yellow", "indigo_t2"]))
SOURCE = "Source: AIAS™ Methodology v1.28 | pre-registration " + TAG + " | outputs/v128_verdicts.json | Third System™"
SOURCE_E3 = ("Source: AIAS™ Methodology v1.28 | pre-registration " + TAG
             + " | outputs/v128_verdicts.json, postlock/correction_entry3_v1_28.json | Third System™")
SOURCE_TABLE = ("Source: AIAS™ Methodology v1.28 | pre-registration " + TAG
                + " | outputs/v128_verdicts.json, outputs/v128_unit_table.csv | Third System™")
r3 = lambda x: f"{x:.3f}"


def check(p):
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    if h != SHA[p]:
        sys.exit(f"ERROR: {p} SHA-256 {h} is not the locked output's")


def centred_ranks(vals):
    """Average ranks (ties share the mean rank), centred on the group's mean rank: display only."""
    order = sorted(range(len(vals)), key=lambda i: vals[i])
    ranks = [0.0] * len(vals)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        for k in range(i, j + 1):
            ranks[order[k]] = (i + j) / 2 + 1
        i = j + 1
    m = (len(vals) + 1) / 2
    return [r - m for r in ranks]


TITLES = {
    1: "Identity load and Cov*, ranked within industry",
    2: "Two rank correlations with bootstrap 95% intervals, against the pre-registered bands",
    3: "Identity load and the with-whom plus how-feeling excess, ranked within industry",
    4: "Verdict words under each sensitivity, new units and pooled set",
    5: "Situation contrast per industry, and identity load across runs",
}
NAMES = {1: "chart_01_il_cov_ranks", 2: "chart_02_estimates_bands", 3: "chart_03_il_cue_ranks",
         4: "chart_04_verdict_grid", 5: "chart_05_checks"}


def _header(fig, key, subtitle, desc=""):
    cs.add_header(fig, TITLES[key], subtitle, desc)
    y = 1.0 - (0.74 / fig.get_figheight())
    fig.add_artist(Line2D([cs.LEFT_X, 0.985], [y, y], transform=fig.transFigure, color=cs.INDIGO, lw=0.6))


def _save(fig, key, verdict):
    _, _, _, vy, sy = cs._compute_positions(fig)
    fig.text(cs.LEFT_X, vy, verdict, fontsize=cs.FONT_SIZES["verdict"], color=cs.INDIGO, fontstyle="italic",
             ha="left", va="bottom")
    fig.text(cs.LEFT_X, sy, SOURCE_TABLE if key in (1, 3) else SOURCE_E3 if key == 4 else SOURCE, fontsize=cs.FONT_SIZES["source"], color=cs.GRAY, fontstyle="italic",
             ha="left", va="bottom")
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{NAMES[key]}.pdf", **cs.SAVEFIG_PARAMS)
    plt.close(fig)
    print(f"  wrote {OUT / (NAMES[key] + '.pdf')}")


def _box(ax, text, x=0.03, y=0.97, ha="left", va="top", fs=7.6):
    ax.text(x, y, text, transform=ax.transAxes, ha=ha, va=va, fontsize=fs, color=cs.INDIGO,
            bbox=dict(boxstyle="round,pad=0.4", fc="white", ec=cs.INDIGO, lw=0.6), zorder=5)


def test_units():
    rows = [r for r in csv.DictReader(TABLE.open()) if r["set"] == "new" and r["il_eligible"] == "True"
            and r["rated"] == "True"]
    return rows


def ranked(rows, col_x, col_y):
    pts = []
    for ind in IND:
        g = [r for r in rows if r["substrate"] == ind]
        if not g:
            continue
        xs = centred_ranks([float(r[col_x]) for r in g])
        ys = centred_ranks([float(r[col_y]) for r in g])
        pts += [(ind, x, y) for x, y in zip(xs, ys)]
    return pts


def scatter(ax, pts):
    for ind in IND:
        p = [(x, y) for i, x, y in pts if i == ind]
        ax.scatter([a for a, _ in p], [b for _, b in p], s=20, color=cs.PALETTE[IND_COL[ind]], alpha=0.85,
                   label=f"{IND_NAME[ind]} ({len(p)})", zorder=3, edgecolors="white", linewidths=0.4)
    ax.axhline(0, color=cs.PALETTE["gray_light"], lw=0.7, zorder=1)
    ax.axvline(0, color=cs.PALETTE["gray_light"], lw=0.7, zorder=1)
    ax.tick_params(labelsize=8.5)
    ax.legend(fontsize=7.2, loc="upper left", bbox_to_anchor=(1.01, 1.0), frameon=False, title="industry (n)",
              title_fontsize=7.4)


def chart_01(V, rows):
    h = V["primary"]["h35"]
    pr, ci = h["primary"], V["bootstrap"]["rho_w"]["ci95"]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero"])
    scatter(ax, ranked(rows, "il", "cov_star"))
    ax.set_xlabel("identity load, rank within industry (centred)", fontsize=9)
    ax.set_ylabel("Cov*, rank within industry (centred)", fontsize=9)
    _box(ax, f"$\\rho_{{w}}$ = {r3(pr['rho_w'])}, n = {h['n']}\npermutation p = {r3(pr['p_perm_two_sided'])}\n"
             f"bootstrap 95%:\n{r3(ci[0])} to {r3(ci[1])}", x=1.03, y=0.0, ha="left", va="bottom")
    fig.subplots_adjust(top=0.80, bottom=0.14, left=0.10, right=0.78)
    _header(fig, 1, f"{h['n']} brands rated on Cov* and identity-load eligible, eight industries; panel N3.",
            "Positive identity load: named more often in cultural than in category questions (v0.44 answers).")
    _save(fig, 1, f"H35_IL_Coverage (primary): {V['primary']['verdicts']['primary']}; "
                  f"{V['primary']['labels'][0]}")


def chart_02(V):
    h, b = V["primary"]["h35"], V["bootstrap"]
    items = [("$\\rho_{w}$(IL, Cov*), primary", h["primary"]["rho_w"], b["rho_w"]["ci95"]),
             ("partial ρ(IL, Cov* | P), robust", h["robust"]["partial_rho_given_P"], b["partial"]["ci95"])]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero_short"])
    ax.axvspan(-0.15, 0.15, color=cs.PALETTE["gray_light"], alpha=0.45, zorder=0)
    for s in (-1, 1):
        ax.axvspan(0.30 * s, 0.6 * s, color=cs.PALETTE["indigo_t3"], alpha=0.35, zorder=0)
    for i, (lab, v, c) in enumerate(items):
        y = len(items) - i
        ax.plot(c, [y, y], color=cs.INDIGO, lw=1.6, zorder=2)
        ax.scatter([v], [y], s=46, color=cs.INDIGO, zorder=3)
        ax.text(v, y + 0.2, f"{r3(v)}  [{r3(c[0])}, {r3(c[1])}]", fontsize=7.6, color=cs.INDIGO, ha="center",
                bbox=dict(fc="white", ec="none", pad=1.2), zorder=4)
    ax.set_yticks([2, 1])
    ax.set_yticklabels([i[0] for i in items], fontsize=8.2)
    ax.set_ylim(0.4, 2.7)
    ax.set_xlim(-0.6, 0.6)
    ax.axvline(0, color=cs.GRAY, lw=0.6)
    ax.set_xlabel("rank correlation (centred within-industry ranks)", fontsize=9)
    ax.tick_params(labelsize=8.5)
    fig.subplots_adjust(top=0.70, bottom=0.22, left=0.30, right=0.97)
    _header(fig, 2, f"n = {b['n']}; {b['rho_w']['n_draws']:,} within-industry bootstrap draws (descriptive).",
            "Gray: |ρ| < 0.15 (null band). Indigo: |ρ| at least 0.30 (a confirmation if negative, with p < 0.05).")
    _save(fig, 2, f"H35_IL_Robust: partial band {h['robust']['partial_band']}, cell "
                  f"{V['primary']['verdicts']['robust_cell']}; p = {r3(h['robust']['p_perm_two_sided'])}")


def chart_03(V, rows):
    c = V["primary"]["h35"]["cue_type"]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero"])
    scatter(ax, ranked(rows, "il", "se_excess"))
    ax.set_xlabel("identity load, rank within industry (centred)", fontsize=9)
    ax.set_ylabel("excess share in with-whom and how-feeling situations,\nrank within industry (centred)", fontsize=9)
    _box(ax, f"$\\rho_{{w}}$ = {r3(c['rho_w'])}, n = {c['n']}\npermutation p = {r3(c['p_perm_two_sided'])}",
         x=1.03, y=0.0, ha="left", va="bottom")
    fig.subplots_adjust(top=0.80, bottom=0.14, left=0.12, right=0.78)
    _header(fig, 3, "Excess: observed share of a brand's mentions in the four situations minus the situation-blind share.",
            "Predicted sign: positive (culture-led brands lean towards social and emotional situations).")
    _save(fig, 3, f"H35_IL_CueType: {V['primary']['verdicts']['cue_type']} (|$\\rho_{{w}}$| between 0.15 and 0.30)")


VCOL = {"FALSIFIED": "gray_light", "CLEAN NULL": "gray_light", "MARGINAL": "warm_t3", "CONFIRMED": "indigo_t3",
        "CONFIRMED_REVERSED": "indigo_t3",
        "UNDETERMINED": "white"}
SHORT = {"FALSIFIED": "FALS.", "CLEAN NULL": "CLEAN NULL", "MARGINAL": "MARG.", "UNDETERMINED": "UNDET.",
         "CONFIRMED_REVERSED": "CONF. REV."}


def chart_04(V, E3):
    new = {"as registered": {"verdicts": V["primary"]["verdicts"], "n": V["primary"]["h35"]["n"]},
           **V["sensitivities"]}
    pooled = {"as registered": V["pooled"]["primary"], **{k: v for k, v in V["pooled"].items() if k != "primary"}}
    # DEVIATIONS Entry 3: the corrected cue-type cell of each row the correction re-ran (outlined); every other cell is
    # the verdict file's. A corrected row's n must equal the n printed for the row (asserted).
    corr = {}
    for row in E3["rows"]:
        src = new if row["set"] == "new" else pooled
        if row["variant"] not in src:
            continue  # the new-unit S-Alias row has no row in the verdict file (no unit removed)
        if src[row["variant"]]["n"] != row["corrected"]["n"]:
            sys.exit(f"ERROR: Entry 3 n differs from the printed n for {row['set']} {row['variant']}")
        corr[(row["set"], row["variant"])] = row["corrected"]["word"]
    rows = list(new) + [k for k in pooled if k not in new]
    cols = [("new", "primary"), ("new", "robust_cell"), ("new", "cue_type"),
            ("pooled", "primary"), ("pooled", "robust_cell"), ("pooled", "cue_type")]
    fig, ax = plt.subplots(figsize=(7.5, 6.9))
    for i, r in enumerate(rows):
        y = len(rows) - i
        for j, (s, t) in enumerate(cols):
            src = new if s == "new" else pooled
            x = j + (0.4 if s == "pooled" else 0)
            if r not in src:
                ax.text(x, y, "—", ha="center", va="center", fontsize=7, color=cs.GRAY)
                continue
            w = src[r]["verdicts"][t]
            fixed = t == "cue_type" and (s, r) in corr
            if fixed:
                w = corr[(s, r)]
            ax.add_patch(plt.Rectangle((x - 0.47, y - 0.42), 0.94, 0.84, color=cs.PALETTE[VCOL.get(w, "white")],
                                       ec="white", lw=0.5))
            if fixed:
                ax.add_patch(plt.Rectangle((x - 0.47, y - 0.42), 0.94, 0.84, fill=False, ec=cs.INDIGO, lw=1.3, zorder=4))
            ax.text(x, y, SHORT.get(w, w), ha="center", va="center", fontsize=6.6, color=cs.BLACK)
        for s, x0 in (("new", 3.0), ("pooled", 6.4)):
            src = new if s == "new" else pooled
            if r in src:
                ax.text(x0 - 0.42, y, f"n {src[r]['n']}", ha="left", va="center", fontsize=6.6, color=cs.GRAY)
    ax.set_yticks([len(rows) - i for i in range(len(rows))])
    ax.set_yticklabels(rows, fontsize=7.4)
    ax.set_xticks([0, 1, 2, 3.4, 4.4, 5.4])
    ax.set_xticklabels(["primary", "robust cell", "cue type"] * 2, fontsize=7.4)
    ax.text(1, len(rows) + 1.0, "new units (confirmatory)", ha="center", fontsize=8, color=cs.INDIGO)
    ax.text(4.4, len(rows) + 1.0, "pooled with trio (not blind)", ha="center", fontsize=8, color=cs.INDIGO)
    ax.set_xlim(-0.6, 6.7)
    ax.set_ylim(0.4, len(rows) + 1.5)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(length=0)
    fig.subplots_adjust(top=0.86, bottom=0.08, left=0.17, right=0.99)
    _header(fig, 4, "Each row re-runs the locked h35() on a subset or variant; sensitivities never change a verdict.",
            "Dash: variant not defined for that set. Outlined cue-type cells: corrected rows of DEVIATIONS Entry 3 (the variant's own units).")
    _save(fig, 4, f"v1.28 verdict file (keys sensitivities and pooled) and Entry 3 correction; label on every verdict: {V['primary']['labels'][0]}")


def chart_05(V):
    M, R = V["mc_situation"], V["il_reliability"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=cs.FIGSIZE["spread"], gridspec_kw=dict(width_ratios=[2.2, 1]))
    xs = list(range(len(IND)))
    a1.bar([x - 0.2 for x in xs], [M[i]["pooled_mean_J_within_minus_J_between"] for i in IND], 0.38,
           color=cs.INDIGO, label="mean $J_{within} - J_{between}$ (pass: at least 0.10)")
    a1.bar([x + 0.2 for x in xs], [M[i]["pooled_mean_J_between"] for i in IND], 0.38,
           color=cs.PALETTE["indigo_t3"], label="mean $J_{between}$ (pass: at most 0.60)")
    a1.axhline(0.10, color=cs.INDIGO, lw=0.8, ls=":")
    a1.axhline(0.60, color=cs.WARM, lw=0.8, ls="--")
    a1.set_xticks(xs)
    a1.set_xticklabels([IND_NAME[i] for i in IND], rotation=35, ha="right", fontsize=7.6)
    a1.set_ylim(0, 0.75)
    a1.set_ylabel("Jaccard overlap of named brands", fontsize=8.6)
    a1.legend(fontsize=7, loc="upper left", frameon=False)
    a1.tick_params(labelsize=8)
    pw = R["pairwise_rho_w"]
    labs = ["runs 1–2", "runs 1–3", "runs 2–3", "mean", "3 runs (S-B)"]
    vals = pw + [R["mean"], R["spearman_brown_3"]]
    a2.bar(range(5), vals, 0.6, color=[cs.GRAY] * 3 + [cs.INDIGO_SEC if hasattr(cs, "INDIGO_SEC") else cs.INDIGO] * 2)
    for x, v in enumerate(vals):
        a2.text(x, v + 0.02, r3(v), ha="center", fontsize=6.8, color=cs.INDIGO)
    a2.axhline(R["floor"], color=cs.WARM, lw=0.8, ls="--")
    a2.set_xticks(range(5))
    a2.set_xticklabels(labs, rotation=35, ha="right", fontsize=7.4)
    a2.set_ylim(0, 1.12)
    a2.set_ylabel("$\\rho_{w}$ of identity load between runs", fontsize=8.6)
    a2.tick_params(labelsize=8)
    fig.subplots_adjust(top=0.78, bottom=0.25, left=0.08, right=0.98, wspace=0.32)
    _header(fig, 5, "Left: Paper A's situation rule per industry. Right: MC_IL_Reliability (floor 0.50, dashed).",
            "J: Jaccard overlap of the brands named in two answers, within or between situations.")
    _save(fig, 5, f"MC_Situation: {8 - len(V['industries_failing_mc_situation'])} of 8 industries pass; "
                  f"MC_IL_Reliability: {r3(R['spearman_brown_3'])} (floor {R['floor']})")


def main():
    for p in SHA:
        check(p)
    V = json.loads(VERDICTS.read_text())
    rows = test_units()
    if len(rows) != V["primary"]["h35"]["n"]:
        sys.exit(f"ERROR: {len(rows)} test units in the table, {V['primary']['h35']['n']} in the verdict file")
    chart_01(V, rows)
    chart_02(V)
    chart_03(V, rows)
    chart_04(V, json.loads(ENTRY3.read_text()))
    chart_05(V)


if __name__ == "__main__":
    main()
