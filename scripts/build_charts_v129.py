#!/usr/bin/env python3
"""
v1.29 paper (Coverage Paper B, AI-written parallel set) -- figure builder (paper register; house style of
build_charts_v128.py: scripts/chart_style.py, bold title top-left, gray subtitle, thin Indigo rule, italic source line
citing the tag). Neutral styling: no green for any label.

Reads only the locked, already-scored outputs (SHA-256 checked against the OSF read-back record; nothing is re-scored):
  osf/methodology/v1_29/outputs/v129_verdicts.json   every statistic printed on a chart is one of its leaves
  osf/methodology/v1_29/outputs/v129_unit_table.csv  the points of chart 1 (ranked within category for display)
Titles say what is plotted and never repeat a finding (CLAUDE.md, chart conventions).

  chart_01_cov_ranks   H32b_Parallel (primary)
  chart_02_estimates   rho_S and rho_exp with their intervals, against Paper A's bands
  chart_03_splits      the 64 balanced split correlations of each set (H32b_SameUniverse, descriptive)
Usage: python3 scripts/build_charts_v129.py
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

S = ROOT / "osf/methodology/v1_29"
VERDICTS, TABLE = S / "outputs/v129_verdicts.json", S / "outputs/v129_unit_table.csv"
DEP = S / "postlock/osf_deposit_results_v1_29.json"
OUT = ROOT / "reports/figs/v129"
TAG = "v1.29-prereg-r1"
CAT = ["v0.19", "v0.20", "v0.21", "v0.22", "v0.23"]
CAT_NAME = {"v0.19": "headphones", "v0.20": "skincare", "v0.21": "cosmetics", "v0.22": "automotive", "v0.23": "spirits"}
CAT_COL = dict(zip(CAT, ["indigo", "warm", "teal", "blue", "magenta"]))
SOURCE = "Source: AIAS™ Methodology v1.29 | pre-registration " + TAG + " | outputs/v129_verdicts.json | Third System™"
SOURCE_TABLE = ("Source: AIAS™ Methodology v1.29 | pre-registration " + TAG
                + " | outputs/v129_verdicts.json, outputs/v129_unit_table.csv | Third System™")
r3 = lambda x: f"{x:.3f}"
TITLES = {1: "Cov* on Paper A's set and on the AI-written set, ranked within category",
          2: "Observed agreement between the sets, and the agreement their own reliabilities predict",
          3: "Half-against-half correlations of Cov* over the 64 balanced splits, for each set"}
NAMES = {1: "chart_01_cov_ranks", 2: "chart_02_estimates", 3: "chart_03_splits"}


def check():
    want = {Path(f["osf_path"]).name: f["sha256"] for f in json.loads(DEP.read_text())["files"]}
    for p in (VERDICTS, TABLE):
        if hashlib.sha256(p.read_bytes()).hexdigest() != want[p.name]:
            sys.exit(f"ERROR: {p.name} is not the locked output (SHA-256 of the OSF read-back)")


def centred_ranks(vals):
    order = sorted(range(len(vals)), key=lambda i: vals[i])
    ranks = [0.0] * len(vals)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and abs(vals[order[j + 1]] - vals[order[i]]) <= 1e-9:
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


def _save(fig, key, verdict, source=SOURCE):
    _, _, _, vy, sy = cs._compute_positions(fig)
    fig.text(cs.LEFT_X, vy, verdict, fontsize=cs.FONT_SIZES["verdict"], color=cs.INDIGO, fontstyle="italic", ha="left", va="bottom")
    fig.text(cs.LEFT_X, sy, source, fontsize=cs.FONT_SIZES["source"], color=cs.GRAY, fontstyle="italic", ha="left", va="bottom")
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{NAMES[key]}.pdf", **cs.SAVEFIG_PARAMS)
    plt.close(fig)
    print(f"  wrote {OUT / (NAMES[key] + '.pdf')}")


def _box(ax, text, x=1.03, y=0.0, ha="left", va="bottom", fs=7.6):
    ax.text(x, y, text, transform=ax.transAxes, ha=ha, va=va, fontsize=fs, color=cs.INDIGO,
            bbox=dict(boxstyle="round,pad=0.4", fc="white", ec=cs.INDIGO, lw=0.6), zorder=5)


def chart_01(V, rows):
    h = V["tests"]["H32b_Parallel"]
    pts = []
    for c in CAT:
        g = [r for r in rows if r["substrate"] == c and r["cov_star_P0"] != "" and r["cov_star_P1"] != ""]
        xs = centred_ranks([float(r["cov_star_P0"]) for r in g])
        ys = centred_ranks([float(r["cov_star_P1"]) for r in g])
        pts += [(c, x, y) for x, y in zip(xs, ys)]
    if len(pts) != h["n"]:
        sys.exit(f"ERROR: {len(pts)} units plotted, {h['n']} in the verdict file")
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero"])
    for c in CAT:
        p = [(x, y) for k, x, y in pts if k == c]
        ax.scatter([a for a, _ in p], [b for _, b in p], s=22, color=cs.PALETTE[CAT_COL[c]], alpha=0.85,
                   label=f"{CAT_NAME[c]} ({len(p)})", zorder=3, edgecolors="white", linewidths=0.4)
    ax.axhline(0, color=cs.PALETTE["gray_light"], lw=0.7, zorder=1)
    ax.axvline(0, color=cs.PALETTE["gray_light"], lw=0.7, zorder=1)
    ax.tick_params(labelsize=8.5)
    ax.legend(fontsize=7.2, loc="upper left", bbox_to_anchor=(1.01, 1.0), frameon=False, title="category (n)", title_fontsize=7.4)
    ax.set_xlabel("Cov* on Paper A's set (P0), rank within category (centred)", fontsize=9)
    ax.set_ylabel("Cov* on the AI-written set (P1),\nrank within category (centred)", fontsize=9)
    lo, hi = h["ci95_rho_w"]
    _box(ax, f"$\\rho_{{S}}$ = {r3(h['rho_w'])}, n = {h['n']}\none-sided p = {r3(h['p_perm'])}\nbootstrap 95%:\n{r3(lo)} to {r3(hi)}")
    fig.subplots_adjust(top=0.80, bottom=0.14, left=0.10, right=0.78)
    _header(fig, 1, f"{h['n']} brands rated on both sets, {h['n_categories']} categories; panel N3 (Google slot: Gemini 4 Carbon), one session.",
            "Ranks are for display; the tests use the tie rule of the pre-registration (§2).")
    _save(fig, 1, f"H32b_Parallel (primary): {V['verdicts']['H32b_Parallel']}", SOURCE_TABLE)


def chart_02(V):
    h, u = V["tests"]["H32b_Parallel"], V["tests"]["H32b_SameUniverse"]
    items = [("$\\rho_{S}$ observed\n(95% bootstrap interval)", h["rho_w"], h["ci95_rho_w"]),
             ("$\\rho_{\\mathrm{exp}}$ from within-set reliability\n(90% bootstrap interval)", u["rho_exp"], u["bootstrap"]["ci90_rho_exp"])]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero_short"])
    # Paper A's bands apply to rho_S only (the top row); rho_exp has no p-value and no band
    ax.axvspan(-0.6, 0.30, ymin=0.4583, ymax=1.0, color=cs.PALETTE["gray_light"], alpha=0.40, zorder=0)
    ax.axvspan(0.50, 1.0, ymin=0.4583, ymax=1.0, color=cs.PALETTE["indigo_t3"], alpha=0.35, zorder=0)
    ax.axhline(1.5, color=cs.PALETTE["gray_light"], lw=0.6, zorder=1)
    for i, (lab, v, c) in enumerate(items):
        y = len(items) - i
        ax.plot(c, [y, y], color=cs.INDIGO, lw=1.6, zorder=2)
        ax.scatter([v], [y], s=46, color=cs.INDIGO, zorder=3)
        ax.text(v, y + 0.22, f"{r3(v)}  [{r3(c[0])}, {r3(c[1])}]", fontsize=7.6, color=cs.INDIGO, ha="center",
                bbox=dict(fc="white", ec="none", pad=1.2), zorder=4)
    ax.set_yticks([2, 1])
    ax.set_yticklabels([i[0] for i in items], fontsize=8.2)
    ax.set_ylim(0.4, 2.8)
    ax.set_xlim(-0.6, 1.0)
    ax.axvline(0, color=cs.GRAY, lw=0.6)
    ax.set_xlabel("rank correlation (centred within-category ranks)", fontsize=9)
    ax.tick_params(labelsize=8.5)
    fig.subplots_adjust(top=0.70, bottom=0.22, left=0.33, right=0.97)
    _header(fig, 2, f"n = {h['n']}; bootstrap draws within category (descriptive intervals).",
            "Shading behind the top row only: Paper A's bands for $\\rho_S$ (gray below 0.30; indigo tint from 0.50). The second row has no band.")
    _save(fig, 2, f"H32b_Parallel: {V['verdicts']['H32b_Parallel']}; $\\rho_{{\\mathrm{{exp}}}}$ is descriptive, with no verdict")


def chart_03(V):
    u = V["tests"]["H32b_SameUniverse"]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero_short"])
    import random
    rnd = random.Random(129)
    for k, (arm, col) in enumerate((("P0", cs.PALETTE["indigo_t1"]), ("P1", cs.PALETTE["warm_t2"]))):
        rs = [s["r"] for s in u[arm]["per_split"].values()]
        if len(rs) != u[arm]["splits"]:
            sys.exit("ERROR: split count differs")
        y = 2 - k
        ax.scatter(rs, [y + rnd.uniform(-0.18, 0.18) for _ in rs], s=14, color=col, alpha=0.8, edgecolors="white", linewidths=0.3, zorder=3)
        ax.plot([u[arm]["median_r"]] * 2, [y - 0.3, y + 0.3], color=cs.INDIGO, lw=1.6, zorder=4)
        ax.text(1.02, y, f"median r {r3(u[arm]['median_r'])}\nreliability {r3(u[arm]['rel'])}", transform=ax.get_yaxis_transform(),
                fontsize=7.4, color=cs.INDIGO, va="center")
    ax.set_yticks([2, 1])
    ax.set_yticklabels(["Paper A's set (P0)", "AI-written set (P1)"], fontsize=8.4)
    ax.set_ylim(0.45, 2.55)
    ax.axvline(0, color=cs.GRAY, lw=0.6)
    ax.set_xlabel("$r$ between the Cov* of the two halves of a set (one split of 64)", fontsize=9)
    ax.tick_params(labelsize=8.5)
    fig.subplots_adjust(top=0.70, bottom=0.22, left=0.20, right=0.80)
    _header(fig, 3, "Each dot is one balanced split of a set's 14 situations per category; the bar is the median.",
            "Reliability: median $r$ stepped up by Spearman-Brown, $2r/(1+r)$. Descriptive.")
    _save(fig, 3, "H32b_SameUniverse: descriptive only, no verdict")


def main():
    check()
    V = json.loads(VERDICTS.read_text())
    with TABLE.open() as f:
        rows = list(csv.DictReader(f))
    chart_01(V, rows)
    chart_02(V)
    chart_03(V)


if __name__ == "__main__":
    main()
