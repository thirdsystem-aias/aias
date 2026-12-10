#!/usr/bin/env python3
"""
v1.22 Grounding Paper B -- figure builder (paper register; house style of build_charts_v119.py / scripts/chart_style.py).
Every statistic drawn is a leaf of osf/methodology/v1_22/outputs/stage1/v122_stage1.json; chart 2's points are the
committed per-unit G* tables of the same run (g_star_t4_v1_22.csv, g_star_t5_v1_22.csv). Nothing is re-scored.
Titles describe what is plotted and never repeat a finding (CLAUDE.md, chart conventions). One chart per finding:
  chart_01_presence_legs      HB1          chart_06_phantom      HB46, HB46b
  chart_02_retest             HB2          chart_07_channel      HB47, HB47b
  chart_03_run_pairs          HB3          chart_08_profile      HB48
  chart_04_consistency_legs   HB4          chart_09_sensitivity  section 7 sensitivities (all tests)
  chart_05_sdri               HB44, HB44b
Usage: python3 scripts/build_charts_v122.py
"""
import csv
import json
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import chart_style as cs  # noqa: E402
cs.setup()

D = ROOT / "osf/methodology/v1_22/outputs/stage1"
OUT = ROOT / "reports/figs/v122"
TAG = "v1.22-prereg-r1"
SOURCE = "Source: AIAS Methodology v1.22, Grounding Paper B | pre-registration {tag} | answers: t₄ (v0.42), t₅ (v0.45) | Third System"
CATN = {"v19": "Headphones", "v20": "Skincare", "v21": "Cosmetics", "v22": "Automotive", "v23": "Spirits"}
CATC = {"v0.19": cs.PALETTE["indigo"], "v0.20": cs.PALETTE["warm"], "v0.21": cs.PALETTE["teal_t1"],
        "v0.22": cs.PALETTE["blue"], "v0.23": cs.PALETTE["magenta"]}
CATL = {"v0.19": "Headphones", "v0.20": "Skincare", "v0.21": "Cosmetics", "v0.22": "Automotive", "v0.23": "Spirits"}
r3 = lambda x: f"{x:.3f}"


def header(fig, title, subtitle):
    cs.add_header(fig, title, subtitle)
    y = 1.0 - (0.74 / fig.get_figheight())
    fig.add_artist(Line2D([cs.LEFT_X, 0.985], [y, y], transform=fig.transFigure, color=cs.INDIGO, lw=0.6))


def save(fig, name, verdict):
    _, _, _, vy, sy = cs._compute_positions(fig)
    fig.text(cs.LEFT_X, vy, verdict, fontsize=cs.FONT_SIZES["verdict"], color=cs.INDIGO, fontstyle="italic",
             ha="left", va="bottom")
    fig.text(cs.LEFT_X, sy, SOURCE.format(tag=TAG), fontsize=cs.FONT_SIZES["source"], color=cs.GRAY,
             fontstyle="italic", ha="left", va="bottom")
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.pdf", **cs.SAVEFIG_PARAMS)
    fig.savefig(OUT / f"{name}_preview.png", dpi=110, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)
    print(f"  wrote {OUT / (name + '.pdf')}")


def sep_bands(ax, lo=-0.8, hi=0.9):
    ax.axhspan(-0.30, 0.30, color=cs.PALETTE["indigo_t3"], alpha=0.30, zorder=0)
    for y in (0.50, -0.50):
        ax.axhline(y, color=cs.PALETTE["warm_t1"], lw=0.8, ls=":", zorder=1)
    ax.axhline(0, color=cs.GRAY, lw=0.5, zorder=1)
    ax.set_ylim(lo, hi)


def legs_chart(S, hb, pa_keys, comp, name, title, subtitle):
    legs = {l["condition"]: l for l in S["results"][hb]["legs"]}
    pa = S["parity"]["B-P1"]["legs"]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero_short"])
    sep_bands(ax)
    xs = {"S1": 0, "S0": 1}
    for c in ("S1", "S0"):
        x = xs[c]
        a = pa[pa_keys[c]]["recomputed"]
        ax.scatter([x - 0.12], [a], s=40, color=cs.GRAY, zorder=3)
        ya = a + 0.07 if abs(a) < 0.06 else a
        ax.text(x - 0.17, ya, f"{r3(a)}", ha="right", va="center", fontsize=7.8, color=cs.GRAY)
        l = legs[c]
        ax.plot([x + 0.12] * 2, [l["ci90"]["lo"], l["ci90"]["hi"]], color=cs.INDIGO, lw=1.4, zorder=2)
        ax.scatter([x + 0.12], [l["rho_w"]], s=55, color=cs.INDIGO, zorder=3)
        yl = l["rho_w"] + 0.07 if abs(l["rho_w"]) < 0.06 else l["rho_w"]
        ax.text(x + 0.17, yl, f"{r3(l['rho_w'])}  (p = {l['p']:.3f}, n = {l['n']})", ha="left",
                va="center", fontsize=7.8, color=cs.INDIGO)
    ax.set_xticks([0, 1])
    ax.set_xticklabels([f"{comp} with search on (S1)", f"{comp} with search off (S0)"], fontsize=8.5)
    ax.set_xlim(-0.6, 1.9)
    ax.set_ylabel("within-category $\\rho_w$ with G*", fontsize=9)
    ax.legend(handles=[Line2D([], [], marker="o", ls="", color=cs.GRAY, label="t₄, Paper A (reproduced by B-P1)"),
                       Line2D([], [], marker="o", color=cs.INDIGO, label="t₅, this study, with 90% bootstrap interval"),
                       Patch(color=cs.PALETTE["indigo_t3"], alpha=0.5, label="|$\\rho_w$| $\\leq$ 0.30"),
                       Line2D([], [], color=cs.PALETTE["warm_t1"], ls=":", label="|$\\rho_w$| = 0.50")],
              loc="lower right", fontsize=7.2, ncol=2)
    header(fig, title, subtitle)
    fig.subplots_adjust(top=0.74, bottom=0.17, left=0.10, right=0.97)
    save(fig, name, f"{hb}: {S['results'][hb]['verdict']}")


def chart_02(S):
    def read(p):
        return {(r["substrate"], r["brand"]): float(r["value"]) for r in csv.DictReader(open(p)) if r["value"]}
    a, b = read(D / "g_star_t4_v1_22.csv"), read(D / "g_star_t5_v1_22.csv")
    both = sorted(set(a) & set(b))
    h = S["results"]["HB2"]
    if len(both) != h["n"]:
        sys.exit(f"chart 2: {len(both)} units rated at both waves, HB2 n = {h['n']}")
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero"])
    top = 10 * math.ceil((max(max(a[k], b[k]) for k in both) + 5) / 10)
    ax.plot([0, top], [0, top], color=cs.GRAY_LIGHT if hasattr(cs, "GRAY_LIGHT") else "#CCCCCC", lw=0.8, zorder=1)
    for s in CATC:
        pts = [(a[k], b[k]) for k in both if k[0] == s]
        if pts:
            ax.scatter([p[0] for p in pts], [p[1] for p in pts], s=34, color=CATC[s], alpha=0.85, zorder=3,
                       label=f"{CATL[s]} ({len(pts)})", edgecolor="white", lw=0.5)
    ax.set_xlim(-0.04 * top, 1.04 * top)
    ax.set_ylim(-0.04 * top, 1.04 * top)
    ax.set_xlabel("G* at t₄ (per cent of grounded answers retrieving the brand's own site)", fontsize=9)
    ax.set_ylabel("G* at t₅", fontsize=9)
    ax.legend(loc="upper left", fontsize=7.6, title="units rated at both waves", title_fontsize=7.6)
    ax.text(0.97, 0.04, f"$\\rho_{{pw}}$ = {r3(h['rho_pw'])}, 95% interval {r3(h['ci95'][0])} to {r3(h['ci95'][1])}\n"
                        f"one-sided p = {h['p_perm_one_sided']:.4f}, n = {h['n']}",
            transform=ax.transAxes, ha="right", va="bottom", fontsize=7.8, color=cs.INDIGO,
            bbox=dict(boxstyle="round,pad=0.4", fc="white", ec=cs.INDIGO, lw=0.6))
    header(fig, "G* per brand unit at t₄ and at t₅",
           "Units rated at both waves ($g_b \\geq 6$), same three models and questions; gray line: equal values; points at 0 overlap")
    fig.subplots_adjust(top=0.82, bottom=0.16, left=0.10, right=0.97)
    save(fig, "chart_02_retest", f"HB2: {h['verdict']} (statistic on within-category centred ranks)")


LBL3 = {(1, 2): (18.6, 0.10), (2, 3): (18.6, 0.86), (1, 3): (32.8, 0.50)}


def chart_03(S):
    sp = S["six_run_pairs"]
    hb3 = S["results"]["HB3"]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero"])
    ax.axvspan(0, 30, color=cs.PALETTE["warm_t3"], alpha=0.25, zorder=0)
    ax.axvline(30, color=cs.PALETTE["warm_t1"], lw=0.8, ls=":")
    ax.text(30.3, 0.97, "floor: 30 units", ha="left", va="top", fontsize=7.4, color=cs.PALETTE["warm_t1"])
    for x in sp:
        a, b = x["pair"]
        if x["within_wave"] and a.startswith("t5"):
            col, mk, lab = cs.INDIGO, "o", "within t₅ (HB3 pairs)"
        elif x["within_wave"]:
            col, mk, lab = cs.GRAY, "o", "within t₄ (Paper A's H3 pairs)"
        else:
            col, mk, lab = cs.PALETTE["teal_t1"], "s", "across waves (t₄ run, t₅ run)"
        ax.scatter([x["n"]], [x["rho_w"]], s=40, color=col, marker=mk, zorder=3, label=lab)
        if x["within_wave"] and a.startswith("t5"):
            ra, rb = int(a[-1]), int(b[-1])
            pr = next(q for q in hb3["pairs"] if tuple(q["pair"]) == (ra, rb))
            n_lit = pr["n"] + sum(pr["dropped_substrates"].values())
            if pr["n"] != x["n"]:
                sys.exit("chart 3: HB3 pair and six-run pair disagree")
            txt = (f"t$_5$ r{ra}/t$_5$ r{rb}: {pr['n']} units\n({n_lit} rated in both before the\n"
                   f"five-per-category rule); $\\rho_w$ {r3(x['rho_w'])}")
            ax.annotate(txt, (x["n"], x["rho_w"]), xytext=LBL3[(ra, rb)], textcoords="data", fontsize=6.8,
                        color=col, ha="left", va="center",
                        arrowprops=dict(arrowstyle="-", color=col, lw=0.5, shrinkA=0, shrinkB=4))
    hnd, labs = ax.get_legend_handles_labels()
    uniq = dict(zip(labs, hnd))
    ax.legend(uniq.values(), uniq.keys(), loc="lower right", fontsize=7.4)
    ax.set_xlim(18, 40)
    ax.set_xticks(range(18, 41, 2))
    ax.set_ylim(0, 1.0)
    ax.set_xlabel("units rated in both runs, in categories with at least 5 such units (per-run floor $g_{b,r} \\geq 3$)",
                  fontsize=8.6)
    ax.set_ylabel("$\\rho_w$ of per-run G*", fontsize=9)
    h = S["results"]["HB3"]
    header(fig, "$\\rho_w$ of per-run G* for each of the 15 pairs of the six runs",
           "Against the number of brand units rated in both runs; runs r1 to r3 of each wave")
    fig.subplots_adjust(top=0.82, bottom=0.14, left=0.10, right=0.97)
    save(fig, "chart_03_run_pairs", f"HB3: {h['verdict']} ({h['n_qualifying_pairs']} of 3 t₅ pairs at 30 units or more, counted as the scorer counts)")


def chart_05(S):
    R = S["results"]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero_short"])
    ax.axhspan(0.30, 0.8, color=cs.PALETTE["indigo_t3"], alpha=0.30, zorder=0)
    ax.axhspan(-0.8, 0.10, color=cs.PALETTE["warm_t3"], alpha=0.25, zorder=0)
    ax.axhline(0, color=cs.GRAY, lw=0.5)
    for i, (k, lab) in enumerate((("HB44", "G* pooled over t₄ and t₅\n(HB44, primary)"),
                                  ("HB44b", "G* at t₅ alone\n(HB44b, secondary)"))):
        l = R[k]
        ax.plot([i, i], [l["ci90"]["lo"], l["ci90"]["hi"]], color=cs.INDIGO, lw=1.4)
        ax.scatter([i], [l["rho_w"]], s=55, color=cs.INDIGO, zorder=3)
        ax.text(i + 0.06, l["rho_w"], f"{r3(l['rho_w'])} (one-sided p = {l['p']:.3f}, n = {l['n']}): {l['verdict']}",
                va="center", fontsize=7.8, color=cs.INDIGO)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["G* pooled over t₄ and t₅ (HB44)", "G* at t₅ alone (HB44b)"], fontsize=8.5)
    ax.set_xlim(-0.4, 2.0)
    ax.set_ylim(-0.6, 0.7)
    ax.set_ylabel("$\\rho_w$(SDRI, G*)", fontsize=9)
    ax.legend(handles=[Patch(color=cs.PALETTE["indigo_t3"], alpha=0.5, label="$\\rho_w$ $\\geq$ 0.30 (with p < 0.05)"),
                       Patch(color=cs.PALETTE["warm_t3"], alpha=0.5, label="$\\rho_w$ $\\leq$ 0.10")],
              loc="lower right", fontsize=7.4)
    header(fig, "$\\rho_w$ of the structured-data index SDRI with G*",
           "Paper A's pass-1 SDRI; 90% bootstrap intervals; categories with at least 5 units")
    fig.subplots_adjust(top=0.74, bottom=0.21, left=0.10, right=0.97)
    save(fig, "chart_05_sdri", f"HB44: {R['HB44']['verdict']}; HB44b: {R['HB44b']['verdict']}")


def chart_06(S):
    R = S["results"]
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero_short"])
    for lo, hi in ((0.30, 1), (-1, -0.30)):
        ax.axvspan(lo, hi, color=cs.PALETTE["indigo_t3"], alpha=0.30, zorder=0)
    ax.axvspan(-0.15, 0.15, color=cs.PALETTE["warm_t3"], alpha=0.25, zorder=0)
    ax.axvline(0, color=cs.GRAY, lw=0.5)
    for i, (k, lab) in enumerate((("HB46", "G* pooled (HB46)"), ("HB46b", "G* rank residual on $P_{S1}$ (HB46b)"))):
        l = R[k]
        y = 1 - i
        ax.scatter([l["delta"]], [y], s=60, color=cs.INDIGO, zorder=3)
        ax.text(l["delta"], y + 0.22, f"δ = {r3(l['delta'])}, p = {l['p']:.3f}: {l['verdict']}", ha="center",
                fontsize=7.8, color=cs.INDIGO)
    ax.set_yticks([1, 0])
    ax.set_yticklabels(["G* pooled (HB46)", "G* rank residual\non $P_{S1}$ (HB46b)"], fontsize=8.5)
    ax.set_ylim(-0.6, 1.6)
    ax.set_xlim(-0.7, 0.7)
    ax.set_xlabel("Cliff's δ, flagged minus other brands (positive values: flagged brands lean more on their own site)",
                  fontsize=8.6)
    ax.legend(handles=[Patch(color=cs.PALETTE["indigo_t3"], alpha=0.5, label="|$\\delta$| $\\geq$ 0.30 (with p < 0.05)"),
                       Patch(color=cs.PALETTE["warm_t3"], alpha=0.5, label="|δ| < 0.15")],
              loc="lower right", fontsize=7.4)
    header(fig, "Cliff's δ of G* between recall-floor-flagged and other brand units",
           f"Within category, pair-count weighted; {R['HB46']['n_F']} flagged, {R['HB46']['n_nonF']} other rated units; "
           f"pairs in the {len(R['HB46']['categories_with_both'])} categories holding both")
    fig.subplots_adjust(top=0.74, bottom=0.25, left=0.17, right=0.97)
    save(fig, "chart_06_phantom", f"HB46: {R['HB46']['verdict']}; HB46b: {R['HB46b']['verdict']}")


def chart_07(S):
    R = S["results"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=cs.FIGSIZE["hero_short"])
    h = R["HB47"]
    a1.axhspan(5, 15, color=cs.PALETTE["indigo_t3"], alpha=0.30, zorder=0)
    a1.axhspan(-15, 2, color=cs.PALETTE["warm_t3"], alpha=0.25, zorder=0)
    hollow = lambda v: dict(facecolor="white", edgecolor=cs.INDIGO, linewidth=1.2) if v == "UNDETERMINED" else dict(color=cs.INDIGO)
    a1.scatter([0], [h["dbar"]], s=60, zorder=3, **hollow(h["verdict"]))
    a1.text(0.06, h["dbar"], f"mean d = {h['dbar']:.2f} points\np = {h['p']:.3f}, n = {h['n']}\n(floor 20): {h['verdict']}",
            va="center", fontsize=7.6, color=cs.INDIGO)
    a1.set_xlim(-0.3, 1.0)
    a1.set_ylim(-5, 12)
    a1.set_xticks([])
    a1.set_ylabel("mean difference, points", fontsize=8.6)
    a1.set_title("own-site share: category-anchored\nminus cultural questions (HB47)", fontsize=8.6, loc="left")
    l = R["HB47b"]
    a2.axhspan(-0.30, -1, color=cs.PALETTE["indigo_t3"], alpha=0.30, zorder=0)
    a2.axhspan(0.30, 1, color=cs.PALETTE["indigo_t3"], alpha=0.30, zorder=0)
    a2.axhspan(-0.15, 0.15, color=cs.PALETTE["warm_t3"], alpha=0.25, zorder=0)
    a2.plot([0, 0], [l["ci90"]["lo"], l["ci90"]["hi"]], color=cs.INDIGO, lw=1.4)
    a2.scatter([0], [l["rho_w"]], s=60, zorder=3, **hollow(l["verdict"]))
    a2.text(0.06, l["rho_w"], f"$\\rho_w$ = {r3(l['rho_w'])}\np = {l['p']:.3f}, n = {l['n']}\n(floor 45): {l['verdict']}",
            va="center", fontsize=7.6, color=cs.INDIGO)
    a2.set_xlim(-0.3, 1.0)
    a2.set_ylim(-0.6, 0.6)
    a2.set_xticks([])
    a2.set_ylabel("$\\rho_w$(IL, G* pooled)", fontsize=8.6)
    a2.set_title("identity load and G*,\nwith 90% interval (HB47b)", fontsize=8.6, loc="left")
    header(fig, "Own-site share by question channel, and identity load against G*",
           "Skincare, cosmetics, automotive; shaded: CONFIRMED and FALSIFIED bands; open marker: below the unit floor")
    fig.subplots_adjust(top=0.62, bottom=0.17, left=0.10, right=0.97, wspace=0.45)
    save(fig, "chart_07_channel", f"HB47: {h['verdict']}; HB47b: {l['verdict']} (both below their unit floors)")


def chart_08(S):
    h = S["results"]["HB48"]
    lab = {"brand_owned": "brand-owned", "reference": "reference", "forum_ugc": "forum/UGC", "news": "news",
           "review_editorial": "review/editorial", "retailer": "retailer"}
    ks = list(h["per_class"])
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero_short"])
    ax.axhline(0.20, color=cs.INDIGO, lw=0.8, ls="--")
    ax.axhline(0.10, color=cs.PALETTE["warm_t1"], lw=0.8, ls=":")
    ax.bar(range(len(ks)), [h["per_class"][k] for k in ks], color=cs.PALETTE["indigo_t2"], width=0.6)
    for i, k in enumerate(ks):
        yb = h["per_class"][k] + 0.015
        if abs(yb - h["R"]) < 0.035:
            yb = h["R"] + 0.018
        ax.text(i, yb, r3(h["per_class"][k]), ha="center", fontsize=7.8, color=cs.INDIGO)
    ax.axhline(h["R"], color=cs.INDIGO, lw=1.4)
    ax.text(3, h["R"] + 0.015, f"R (mean) = {r3(h['R'])}", ha="center", fontsize=7.8, color=cs.INDIGO)
    ax.text(-0.45, 0.205, "0.20", fontsize=7, color=cs.INDIGO, va="bottom")
    ax.text(-0.45, 0.105, "0.10", fontsize=7, color=cs.PALETTE["warm_t1"], va="bottom")
    ax.set_xticks(range(len(ks)))
    ax.set_xticklabels([lab[k] for k in ks], fontsize=8.4)
    ax.set_ylim(0, 0.75)
    ax.set_ylabel("$\\rho_w$ of the class share, $t_4$ with $t_5$", fontsize=9)
    header(fig, "Correlation of brand units' source-class shares between t₄ and t₅",
           f"Units rated at both waves (n = {h['n']}), shares centred on the category mean; bars: per class")
    fig.subplots_adjust(top=0.74, bottom=0.19, left=0.10, right=0.97)
    save(fig, "chart_08_profile", f"HB48: {h['verdict']} (one-sided p = {h['p']:.4f}); class-based: low coverage (MQ3)")


def chart_09(S):
    tests = ["GB", "HB1", "HB2", "HB3", "HB4", "HB44", "HB44b", "HB46", "HB46b", "HB47", "HB47b", "HB48"]
    sens = [(k, v["verdicts"]) for k, v in S["sensitivities"].items() if k not in ("S-LOCO", "_not_available")]
    sens += [(f"S-LOCO, without {CATN[k].lower()}", v) for k, v in S["sensitivities"]["S-LOCO"].items()]
    prim = S["verdicts"]
    ab = {"CONFIRMED": "C", "MARGINAL": "M", "FALSIFIED": "F", "UNDETERMINED": "U", "PASS": "PASS",
          "CONFIRMED_REVERSED": "CR", "FAIL": "FAIL", "NOT MEASURED": "NM"}
    rows = [("primary", prim)] + sens
    fig, ax = plt.subplots(figsize=cs.FIGSIZE["hero_tall"])
    for i, (name, vv) in enumerate(rows):
        for j, t in enumerate(tests):
            v = vv.get(t, "")
            diff = i > 0 and v != prim.get(t)
            # One neutral fill for every cell that differs (a PASS reading under a sensitivity gets no more weight
            # than any other differing cell); the primary row keeps its own fill and its GB cell is outlined.
            fc = (cs.PALETTE["warm_t3"] if diff else "white") if i else cs.PALETTE["indigo_t3"]
            ax.add_patch(plt.Rectangle((j, -i - 1), 1, 1, fc=fc, ec="#DDDDDD", lw=0.5))
            if i == 0 and t == "GB":
                ax.add_patch(plt.Rectangle((j + 0.04, -0.96), 0.92, 0.92, fc="none", ec=cs.INDIGO, lw=1.4, zorder=3))
            ax.text(j + 0.5, -i - 0.5, ab.get(v, v), ha="center", va="center", fontsize=6.8,
                    color=cs.BLACK if diff or i == 0 else cs.GRAY, fontweight="bold" if diff else "normal")
    ax.set_xlim(0, len(tests))
    ax.set_ylim(-len(rows), 0)
    ax.set_xticks([j + 0.5 for j in range(len(tests))])
    ax.set_xticklabels(tests, fontsize=7.6)
    ax.xaxis.tick_top()
    ax.set_yticks([-i - 0.5 for i in range(len(rows))])
    ax.set_yticklabels([r[0] for r in rows], fontsize=7.6)
    for s in ax.spines.values():
        s.set_visible(False)
    header(fig, "Verdict of each test under each pre-registered sensitivity analysis",
           "C CONFIRMED, M MARGINAL, F FALSIFIED, U UNDETERMINED, CR CONFIRMED_REVERSED; shaded: reads differently; outlined: primary GB")
    fig.subplots_adjust(top=0.82, bottom=0.06, left=0.20, right=0.97)
    save(fig, "chart_09_sensitivity", "Sensitivities are reported beside the verdicts and never change one (§7)")


def main():
    S = json.loads((D / "v122_stage1.json").read_text())
    legs_chart(S, "HB1", {"S1": "H1_Sep_Presence_S1", "S0": "H1_Sep_Presence_S0"}, "Presence P",
               "chart_01_presence_legs", "Within-category rank correlation of G* with Presence, t₄ and t₅",
               "Each condition of Presence; t₅ rated units, categories with at least 5 units")
    chart_02(S)
    chart_03(S)
    legs_chart(S, "HB4", {"S1": "H2_Sep_Consistency_S1", "S0": "H2_Sep_Consistency_S0"}, "Consistency C*",
               "chart_04_consistency_legs", "Within-category rank correlation of G* with Consistency C*, t₄ and t₅",
               "Each condition of Consistency; t₅ units rated on both scores")
    chart_05(S)
    chart_06(S)
    chart_07(S)
    chart_08(S)
    chart_09(S)


if __name__ == "__main__":
    main()
