#!/usr/bin/env python3
"""
v0.48 paper (Option B panel overlap) -- figure builder (paper register; house style of build_charts_v128.py:
scripts/chart_style.py, bold title top-left, gray subtitle, thin Indigo rule, italic source line citing the tag).

Reads only the locked, already-scored outputs (SHA-256 checked; nothing is re-scored):
  osf/v48/v48_verdicts.json     every statistic printed on a chart is one of its leaves
  osf/v48/v48_brand_table.csv   the points of charts 1, 2 and 4 (ranked within category for display only)
Titles say what is plotted and never repeat a finding (CLAUDE.md, chart conventions).

  chart_01_overlap_ranks      finding 3.1, H_Overlap_Presence (primary)
  chart_02_continuity_ranks   finding 3.2, C_Legacy_Continuity and the splice
  chart_03_category_rho       finding 3.3, H_Overlap_Index_Presence and the per-category descriptives
  chart_04_phi_ranks          finding 3.4, H_Overlap_Consistency
  chart_05_sensitivities      finding 3.5, sensitivity analyses
  chart_06_truncation         finding 3.6, collection checks (MC_Truncation, MC_Served)
Usage: python3 scripts/build_charts_v48.py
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

D = ROOT / "osf/v48"
VERDICTS, TABLE = D / "v48_verdicts.json", D / "v48_brand_table.csv"
SHA = {VERDICTS: "95e5ecff9058eacff066ea8a622bccb6152e2c1cb6fd602cd3bb593e33ab8fff",
       TABLE: "4ea4ccdb9b727021b800327170974e0b50a34564f34f301737505eeca0812b85"}
OUT = ROOT / "reports/figs/v48"
TAG = "v0.48-prereg-r1"
SUBS = ["v0.19", "v0.20", "v0.21", "v0.22", "v0.23"]
SUB_NAME = {"v0.19": "headphones", "v0.20": "skincare", "v0.21": "cosmetics", "v0.22": "automotive",
            "v0.23": "premium spirits"}
SUB_COL = dict(zip(SUBS, ["indigo", "warm_t1", "teal_t2", "blue", "magenta"]))
SOURCE = "Source: AIAS™ v0.48 | pre-registration " + TAG + " | v48_verdicts.json, v48_brand_table.csv | Third System™"
r3 = lambda x: f"{x:.3f}".replace("-", "−")

TITLES = {
    1: "Recall ranks within category: reduced legacy panel against current panel",
    2: "Recall ranks within category on the four retained legacy models, t₃ against the overlap round",
    3: "Spearman correlation between the two panels, by category",
    4: "Consistency (φ) ranks within category, legacy against current panel",
    5: "Pooled rank correlation under each sensitivity analysis",
    6: "Answers that ended at the token cap, overlap round against t₃",
}
NAMES = {1: "chart_01_overlap_ranks", 2: "chart_02_continuity_ranks", 3: "chart_03_category_rho",
         4: "chart_04_phi_ranks", 5: "chart_05_sensitivities", 6: "chart_06_truncation"}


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


def _header(fig, key, subtitle, desc=""):
    cs.add_header(fig, TITLES[key], subtitle, desc)
    y = 1.0 - (0.74 / fig.get_figheight())
    fig.add_artist(Line2D([cs.LEFT_X, 0.985], [y, y], transform=fig.transFigure, color=cs.INDIGO, lw=0.6))


def _save(fig, key, verdict):
    _, _, _, vy, sy = cs._compute_positions(fig)
    fig.text(cs.LEFT_X, vy, verdict, fontsize=cs.FONT_SIZES["verdict"], color=cs.INDIGO, fontstyle="italic",
             ha="left", va="bottom")
    fig.text(cs.LEFT_X, sy, SOURCE, fontsize=cs.FONT_SIZES["source"], color=cs.GRAY, fontstyle="italic",
             ha="left", va="bottom")
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{NAMES[key]}.pdf", **cs.SAVEFIG_PARAMS)
    plt.close(fig)
    print(f"  wrote {OUT / (NAMES[key] + '.pdf')}")


def _box(ax, text, x=0.97, y=0.03, ha="right", va="bottom", fs=7.6):
    ax.text(x, y, text, transform=ax.transAxes, ha=ha, va=va, fontsize=fs, color=cs.INDIGO,
            bbox=dict(boxstyle="round,pad=0.4", fc="white", ec=cs.INDIGO, lw=0.6), zorder=5)


def fnum(s):
    return None if s is None or s.strip() == "" else float(s)


def ranked(rows, cx, cy):
    pts = []
    for s in SUBS:
        g = [r for r in rows if r["substrate"] == s and fnum(r[cx]) is not None and fnum(r[cy]) is not None]
        if not g:
            continue
        xs = centred_ranks([fnum(r[cx]) for r in g])
        ys = centred_ranks([fnum(r[cy]) for r in g])
        pts += [(s, x, y) for x, y in zip(xs, ys)]
    return pts


def scatter(ax, pts):
    for s in SUBS:
        p = [(x, y) for g, x, y in pts if g == s]
        ax.scatter([a for a, _ in p], [b for _, b in p], s=20, color=cs.PALETTE[SUB_COL[s]], alpha=0.85,
                   label=f"{SUB_NAME[s]} ({len(p)})", zorder=3, edgecolors="white", linewidths=0.4)
    ax.axhline(0, color=cs.PALETTE["gray_light"], lw=0.7, zorder=1)
    ax.axvline(0, color=cs.PALETTE["gray_light"], lw=0.7, zorder=1)
    ax.tick_params(labelsize=8.5)
    ax.legend(fontsize=7.2, loc="upper left", bbox_to_anchor=(1.01, 1.0), frameon=False, title="category (n)",
              title_fontsize=7.4)


def chart_01(V, rows):
    h = V["verdicts"]["H_Overlap_Presence"]
    pts = ranked(rows, "pi_L5_overlap", "pi_N3_S0")
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero"])
    scatter(ax, pts)
    ax.set_xlabel("recall, reduced legacy panel (L4): rank within category (centred)", fontsize=9)
    ax.set_ylabel("recall, current panel N3 (t₅ S0): rank within category (centred)", fontsize=9)
    _box(ax, f"ρ_pw = {r3(h['rho'])}, n = {h['n']}\npermutation p = {h['p_perm']:.4f}\n"
             f"bootstrap 95%: {r3(h['ci95_rho'][0])} to {r3(h['ci95_rho'][1])}")
    fig.subplots_adjust(top=0.80, bottom=0.14, left=0.10, right=0.78)
    _header(fig, 1, f"{len(pts)} brands in five categories; legacy: {', '.join(V['panel']['L5_retained'])}.",
            "Recall: share of the panel's category answers that name the brand. Tied brands share a rank.")
    _save(fig, 1, f"H_Overlap_Presence (primary): {h['verdict']}; panel {V['panel']['label']}")


def chart_02(V, rows):
    h = V["verdicts"]["C_Legacy_Continuity"]
    pts = ranked(rows, "pi_L5_t3", "pi_L5_overlap")
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero"])
    scatter(ax, pts)
    ax.set_xlabel("recall at t₃ (v0.41), same four models: rank within category (centred)", fontsize=9)
    ax.set_ylabel("recall at the overlap round: rank within category (centred)", fontsize=9)
    _box(ax, f"ρ_pw = {r3(h['rho'])}, n = {h['n']}\npermutation p = {h['p_perm']:.4f}\n"
             f"bootstrap 95%: {r3(h['ci95_rho'][0])} to {r3(h['ci95_rho'][1])}")
    fig.subplots_adjust(top=0.80, bottom=0.14, left=0.10, right=0.78)
    _header(fig, 2, "t₃: the locked third-wave answers with Claude Sonnet 4.5 and Gemini 2.5 Flash removed.",
            "Many brands tie at zero or full recall within a category; tied brands share a rank.")
    _save(fig, 2, f"C_Legacy_Continuity (gate): {h['verdict']}; section 4.6 outcome: {V['splice']['outcome']}")


def chart_03(V):
    C = V["descriptives"]["per_category"]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero_short"])
    xs = list(range(len(SUBS)))
    a = [C[s]["spearman_pi"] for s in SUBS]
    b = [C[s]["spearman_P"] for s in SUBS]
    ax.bar([x - 0.19 for x in xs], a, 0.36, color=cs.INDIGO, label="recall (π̂)")
    ax.bar([x + 0.19 for x in xs], b, 0.36, color=cs.PALETTE["indigo_t3"], label="Index Presence (P)")
    for x, va, vb in zip(xs, a, b):
        ax.text(x - 0.19, va + 0.015, r3(va), ha="center", fontsize=6.8, color=cs.INDIGO)
        ax.text(x + 0.19, vb + 0.015, r3(vb), ha="center", fontsize=6.8, color=cs.BLACK)
    ax.axhline(0.30, color=cs.WARM, lw=0.9, ls="--", label="series-break bar (0.30)")
    ax.set_xticks(xs)
    ax.set_xticklabels([f"{SUB_NAME[s]}\n({s}, n = {C[s]['n']})" for s in SUBS], fontsize=7.8)
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("Spearman ρ, L4 against N3", fontsize=8.6)
    ax.tick_params(labelsize=8)
    ax.legend(fontsize=7.4, loc="upper left", bbox_to_anchor=(1.0, 1.0), frameon=False)
    fig.subplots_adjust(top=0.72, bottom=0.22, left=0.09, right=0.80)
    hi = V["verdicts"]["H_Overlap_Index_Presence"]
    _header(fig, 3, f"Pooled ρ_pw: recall {r3(C['pooled']['rho_pw_pi'])}, Index Presence {r3(C['pooled']['rho_pw_P'])}.",
            "P = 100 (C_P/|P| + 2π̂)/3; C_P: retained models coding the brand recognized.")
    _save(fig, 3, f"H_Overlap_Index_Presence: {hi['verdict']} (ρ_pw {r3(hi['rho'])}); categories with the series-break "
                  f"label: {len(V['splice']['categories_with_series_break_label'])}")


def chart_04(V, rows):
    h = V["verdicts"]["H_Overlap_Consistency"]
    pts = ranked(rows, "phi_L5_overlap", "phi_N3_S0")
    if len(pts) != h["n"]:
        sys.exit(f"ERROR: {len(pts)} brands with phi on both panels in the table, {h['n']} in the verdict file")
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero"])
    scatter(ax, pts)
    ax.set_xlabel("φ, reduced legacy panel (one run): rank within category (centred)", fontsize=9)
    ax.set_ylabel("φ, N3 (mean over defined runs): rank within category (centred)", fontsize=9)
    _box(ax, f"ρ_pw = {r3(h['rho'])}, n = {h['n']}\npermutation p = {r3(h['p_perm'])}\n"
             f"bootstrap 95%: {r3(h['ci95_rho'][0])} to {r3(h['ci95_rho'][1])}")
    fig.subplots_adjust(top=0.80, bottom=0.14, left=0.10, right=0.78)
    _header(fig, 4, "Brands with φ defined on both panels (0 < recall < 1).",
            "φ: v1.8 quasi-binomial dispersion of the per-model counts (higher = models disagree more).")
    _save(fig, 4, f"H_Overlap_Consistency (secondary): {h['verdict']} (bands: CONFIRMED ≥ 0.50 with p < 0.05; "
                  f"FALSIFIED < 0.30)")


def chart_05(V):
    h = V["verdicts"]["H_Overlap_Presence"]
    S = V["descriptives"]["sensitivities"]
    items = [("as registered (L4 vs N3 S0)", h),
             ("N3 on run 1 only", S["N3_run1_only"]),
             ("S-COI: six brands with a disclosed tie out", S["S_COI"]),
             ("S-Q: typographic quotes recoded", S["S_Q"]),
             ("L4 at overlap vs published six-model t₃", S["L5_overlap_vs_published_L6_t3"])]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero_short"])
    ax.axvspan(0.70, 1.0, color=cs.PALETTE["indigo_t3"], alpha=0.35, zorder=0)
    ax.axvspan(0.40, 0.50, color=cs.PALETTE["gray_light"], alpha=0.5, zorder=0)
    for i, (lab, r) in enumerate(items):
        y = len(items) - i
        c = r["ci95_rho"]
        col = cs.INDIGO if i < 4 else cs.GRAY
        ax.plot(c, [y, y], color=col, lw=1.6, zorder=2)
        ax.scatter([r["rho"]], [y], s=40, color=col, zorder=3)
        ax.text(0.415, y, f"{r3(r['rho'])} [{r3(c[0])}, {r3(c[1])}], n {r['n']}", fontsize=7.2, color=col,
                va="center", ha="left")
    ax.set_yticks([len(items) - i for i in range(len(items))])
    ax.set_yticklabels([i[0] for i in items], fontsize=7.8)
    ax.set_xlim(0.40, 1.0)
    ax.set_xticks([0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
    ax.set_ylim(0.4, len(items) + 0.6)
    ax.set_xlabel("ρ_pw with bootstrap 95% interval", fontsize=9)
    ax.tick_params(labelsize=8.2)
    fig.subplots_adjust(top=0.72, bottom=0.27, left=0.36, right=0.97)
    _header(fig, 5, f"Seed {S['seed']} for the sensitivities; the last row has no label by design (grey).",
            "Indigo band: ρ of 0.70 or more (with p < 0.05, CONFIRMED). Grey band: below 0.50 (FALSIFIED).")
    labs = [S[k]["label_by_primary_rule"] for k in ("N3_run1_only", "S_COI", "S_Q")]
    _save(fig, 5, f"Labels under the primary rule: {', '.join(labs)} (primary: {h['verdict']})")


def chart_06(V):
    T = V["manipulation_checks"]["MC_Truncation"]["cells"]
    models = ["claude-opus-4-5", "gpt-4o", "gpt-4o-mini", "gemini-2.5-flash-lite", "gemini-2.5-flash"]
    short = {"claude-opus-4-5": "Opus 4.5", "gpt-4o": "GPT-4o", "gpt-4o-mini": "4o mini",
             "gemini-2.5-flash-lite": "Flash-Lite", "gemini-2.5-flash": "Flash*"}
    qtypes = [("open (v0.23)", "open recognition (v0.23)"), ("category", "category (v0.19 to v0.22)"),
              ("category (v0.23)", "category (v0.23)")]
    fig, axes = plt.subplots(1, 3, figsize=(7.5, 4.8), sharey=True)   # r1: taller, so labels print at 6.4 pt or more
    for ax, (q, title) in zip(axes, qtypes):
        xs = list(range(len(models)))
        t3 = [T[f"t3|{m}|{q}"] for m in models]
        l5 = [T[f"L5|{m}|{q}"] for m in models]
        ax.bar([x - 0.2 for x in xs], [c["share"] for c in t3], 0.38, color=cs.PALETTE["indigo_t3"],
               edgecolor=cs.PALETTE["indigo_t2"], lw=0.5, label="t₃ (9 Nov)")
        ax.bar([x + 0.2 for x in xs], [c["share"] for c in l5], 0.38, color=cs.INDIGO, label="overlap round")
        for x, a, b in zip(xs, t3, l5):
            ax.text(x - 0.2, a["share"] + 0.02, f"{a['truncated']}/{a['calls']}", ha="center", fontsize=7.4,
                    color=cs.BLACK, rotation=90, va="bottom")
            ax.text(x + 0.2, b["share"] + 0.02, f"{b['truncated']}/{b['calls']}", ha="center", fontsize=7.4,
                    color=cs.INDIGO, rotation=90, va="bottom")
        ax.set_xticks(xs)
        ax.set_xticklabels([short[m] for m in models], rotation=35, ha="right", fontsize=8.4)
        ax.set_title(title, fontsize=9.0, loc="left")
        ax.set_ylim(0, 1.32)
        ax.tick_params(labelsize=8.4)
    axes[0].set_ylabel("share of answers ending at the cap", fontsize=9)
    h_, l_ = axes[0].get_legend_handles_labels()
    fig.legend(h_, l_, loc="center", bbox_to_anchor=(0.5, 0.125), ncol=2, fontsize=8.2, frameon=False)   # r1: outside the data
    fig.subplots_adjust(top=0.70, bottom=0.30, left=0.09, right=0.98, wspace=0.12)
    served = V["manipulation_checks"]["MC_Served"]["models"]["gemini-2.5-flash"]["returned_ids"]
    _header(fig, 6, "Labels: answers at the cap / answers. t₃ has 46 open v0.23 calls per model (an interrupted pass "
                    "included), the overlap round 24.",
            f"*Flash: requested gemini-2.5-flash; at the overlap round served as {', '.join(served)}, so dropped "
            f"(MC_Served).")
    _save(fig, 6, f"MC_Truncation (descriptive); MC_Served: {len(V['panel']['L5_retained'])} of 5 models served as at t₃")


def main():
    for p in SHA:
        check(p)
    V = json.loads(VERDICTS.read_text(encoding="utf-8"))
    rows = list(csv.DictReader(TABLE.open(newline="", encoding="utf-8")))
    if len(rows) != V["verdicts"]["H_Overlap_Presence"]["n"]:
        sys.exit("ERROR: brand table rows differ from the primary n")
    chart_01(V, rows)
    chart_02(V, rows)
    chart_03(V)
    chart_04(V, rows)
    chart_05(V)
    chart_06(V)


if __name__ == "__main__":
    main()
