#!/usr/bin/env python3
"""
AIAS 3.0 (Coverage) release -- paper figures and report charts, from locked files only.

Every plotted number is a leaf of a locked file read with `git show COMMIT:PATH` (release outputs at 776099b, the
S-Q record at 779da4c, v1.12 at 949be61, v1.19 at 6e8f157); nothing is re-scored or typed. Report chart titles and
subtitles come from reports/aias3_release_report_content.py (tested: a chart title never repeats or paraphrases its
finding's title); the one insight line in Indigo is built from values only.

  paper   reports/figs/aias3/fig_01_calibration.pdf     rho_w(A, P) of the eight candidates, K2 limit, AIAS 2.0 value
          reports/figs/aias3/fig_02_dissociation.pdf    R_adj and the pairwise rho_w on U3, primary and S-Q
  report  reports/figs/aias3/report/report_fig_01_gate.pdf, _02_reliability, _03_baseline, _04_calibration,
          _05_three_scores

  python3 scripts/build_charts_aias3.py [--out DIR]
"""
import argparse
import csv
import importlib.util
import io
import json
import statistics
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "papers/aias_3_0"))
import chart_style as cs  # noqa: E402
import tokens_aias3 as T  # noqa: E402
import values_aias3 as VA  # noqa: E402
cs.setup()

_spec = importlib.util.spec_from_file_location("aias3_rc", ROOT / "reports" / "aias3_release_report_content.py")
RC = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(RC)

INDIGO, IRIS, LAVENDER, GREY, LIGHT, INK, WARMBG = ("#37237B", "#908EC5", "#BBB9DD", "#6E6E6E", "#CCCCCC",
                                                    "#1A1A1A", "#EFEFEF")
W = 7.5
CAT = {"v0.19": "Headphones", "v0.20": "Skincare", "v0.21": "Cosmetics", "v0.22": "Cars", "v0.23": "Spirits"}
SRC_REL = ("Source: Third System™, AIAS™ 3.0 release, pre-registration {tag}; {what}.")
REF = {"v112": "949be61e01dfad9773e43b0855dc33e9de3cc852", "v119": "6e8f1570de0967749a7ab2e8e0a4e968c9a18c06"}


def git_json(commit, path):
    return json.loads(subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:{path}"], capture_output=True,
                                     text=True, check=True).stdout)


def git_csv(commit, path):
    t = subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:{path}"], capture_output=True, text=True,
                       check=True).stdout
    return list(csv.DictReader(io.StringIO(t)))


class Ctx:
    def __init__(self):
        self.values = T.load_values(T.PRELOCK_DEFAULT)
        self.cal = VA.js("runs", VA.CAL)
        self.dis = VA.js("runs", VA.DIS)
        self.prof = git_csv(VA.REF["runs"], VA.PROF)
        self.v112 = git_json(REF["v112"], "osf/methodology/v1_12/v112_verdicts.json")
        self.v119 = git_json(REF["v119"], "osf/methodology/v1_19/outputs/v119_verdicts.json")
        self.charts = T.fill_content(RC.CHARTS, "prelock", self.values)
        self.tag = self.v("PREREG_TAG")

    def v(self, key):
        return T.resolve("P", key, "prelock", self.values)


def r3(x):
    return VA.r3(x)


def frame(X, key, insight, h, what):
    spec = X.charts[key + ".pdf"]
    fig = plt.figure(figsize=(W, h))
    fig.text(0.0, 1 - 0.07 / h, spec["title"], fontsize=10.5, fontweight="bold", color=INK, ha="left", va="top")
    fig.text(0.0, 1 - 0.30 / h, spec["subtitle"].replace("\\*", "*"), fontsize=7.8, color=GREY, ha="left", va="top")
    fig.text(0.0, 1 - 0.52 / h, insight.replace("\\*", "*"), fontsize=9, color=INDIGO, ha="left", va="top")
    fig.text(0.0, 0.0, SRC_REL.format(tag=X.tag, what=what), fontsize=6.5, color=GREY, ha="left", va="bottom")
    return fig


def paper_frame(h, what, tag):
    fig = plt.figure(figsize=(W, h))
    fig.text(0.0, 0.0, SRC_REL.format(tag=tag, what=what), fontsize=6.5, color=GREY, ha="left", va="bottom")
    return fig


def clean(ax, left=False):
    for s in ("top", "right") + (() if left else ("left",)):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="both", labelsize=7.5, length=0)


def save(fig, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, transparent=True)
    plt.close(fig)
    print("  wrote", path)


def bands(ax, conf, fals, symmetric=True):
    lo = -conf if symmetric else 0
    ax.axvspan(lo, conf, color=WARMBG, zorder=0, lw=0)
    for x0 in ((-fals, fals) if symmetric else (fals,)):
        ax.axvline(x0, color=GREY, lw=0.7, ls=(0, (3, 2)), zorder=1)


# ---------------------------------------------------------------- calibration (paper fig 1, report chart 4)
GLOSS = {"ADD3": "average", "MOD3": "Presence-scaled", "Cov*_mid": "mid-p", "Cov*": "",
         "FLOOR": "rated only", "SHRINK": "all, pulled to 50"}


def gloss(cand):
    """Plain words for a candidate name (report register): form, Coverage statistic, low-count rule."""
    return ", ".join(g for g in (GLOSS[p.strip()] for p in cand.split("|")) if g)


def draw_calibration(ax, X, plain=False):
    rows = X.cal["primary"]["table"]
    sel = X.cal["primary"]["composite"]["selected"]
    k2 = rows[0]["K2_3"]["line"]
    aias2 = X.cal["primary"]["W1_comparison"]["AIAS_2_0_rho_A_P"]
    n = len(rows)
    for i, r in enumerate(rows):
        y = n - 1 - i
        lo, hi = r["bootstrap"]["rho_A_P"]["rho_w"]["ci95"]
        rho = r["K2_3"]["rho_w"]
        ok = r["passes_all"]
        col = INDIGO if r["candidate"] == sel else (IRIS if ok else GREY)
        ax.plot([lo, hi], [y, y], color=col if ok else LIGHT, lw=2.2, solid_capstyle="butt", zorder=2)
        ax.plot(rho, y, "o", ms=6.5, mfc=col if ok else "white", mec=col, mew=1.2, zorder=3)
        ax.text(hi + 0.006, y, r3(rho), va="center", ha="left", fontsize=7, color=INK)
    ax.axvline(k2, color=INK, lw=0.9, zorder=1)
    ax.text(k2 - 0.004, n - 0.3, f"K2 limit {k2:.2f}", ha="right", va="bottom", fontsize=7, color=INK)
    ax.axvline(aias2, color=GREY, lw=0.7, ls=(0, (2, 2)), zorder=1)
    ax.text(aias2 + 0.004, -0.75, f"AIAS 2.0\n{r3(aias2)}", ha="left", va="center", fontsize=6.5, color=GREY)
    ax.set_yticks(range(n))
    ax.set_yticklabels([(gloss(r["candidate"]) if plain else r["candidate"])
                        + ("  (selected)" if r["candidate"] == sel else "")
                        + ("" if r["passes_all"] else ("  (fails)" if plain else "  (fails a constraint)"))
                        for r in rows][::-1], fontsize=7.3)
    ax.set_ylim(-1.3, n - 0.2)
    lo_all = min(r["bootstrap"]["rho_A_P"]["rho_w"]["ci95"][0] for r in rows)
    ax.set_xlim(round(lo_all - 0.05, 1), 1.04)
    ax.set_xlabel(("Rank correlation of the combined score with Presence" if plain else
                   "ρ_w(A, P), combined score against Presence") + ", all brands (dot) with bootstrap interval",
                  fontsize=7.5)
    clean(ax)


def paper_fig_calibration(X, out):
    h = 3.6
    fig = paper_frame(h, "release calibration output (aias_3_0_calibration.json), primary coding", X.tag)
    ax = fig.add_axes([0.36, 0.22, 0.58, 0.74])
    draw_calibration(ax, X)
    save(fig, out / "fig_01_calibration.pdf")


def report_fig_04(X, out):
    h = 3.5
    fig = frame(X, "report_fig_04_calibration",
                f"Selected: {gloss(X.cal['primary']['composite']['selected'])}; {r3(X.cal['primary']['table'][[r['candidate'] for r in X.cal['primary']['table']].index(X.cal['primary']['composite']['selected'])]['K2_3']['rho_w'])} "
                f"against the limit of {X.v('CAL_K2_LINE')}; not adopted", h, "calibration output, primary coding")
    ax = fig.add_axes([0.44, 0.20, 0.50, 0.60])
    draw_calibration(ax, X, plain=True)
    save(fig, out / "report_fig_04_calibration.pdf")


# ---------------------------------------------------------------- dissociation (paper fig 2, report chart 5)
def draw_dissociation(ax, X, plain=False):
    labels = [("joint", "R_adj", "R_adj", "Coverage on the other two together (R_adj)"),
              ("P_Cov", "rho_w", "rho_Cov_P", "Coverage with Presence"),
              ("C_Cov", "rho_w", "rho_Cov_C", "Coverage with Consistency"),
              ("P_C", "rho_w", "rho_P_C", "Presence with Consistency (descriptive)")]
    if plain:
        labels[0] = labels[0][:3] + ("Coverage against the other two together (adjusted correlation)",)
    n = len(labels)
    for i, (k, stat, cik, lab) in enumerate(labels):
        y = n - 1 - i
        for side, col, dy in (("primary", INDIGO, 0.13), ("SQ", IRIS, -0.13)):
            d = X.dis[side]
            v = d["joint"][stat] if k == "joint" else d["pairs"][k][stat]
            lo, hi = d["bootstrap"]["intervals"][cik]["ci95"]
            ax.plot([lo, hi], [y + dy, y + dy], color=col, lw=2, alpha=0.6 if side == "SQ" else 1,
                    solid_capstyle="butt", zorder=2)
            ax.plot(v, y + dy, "o" if side == "primary" else "s", ms=5.5, color=col, zorder=3)
            if side == "primary":
                ax.text(v, y + dy + 0.12, r3(v), va="bottom", ha="center", fontsize=7, color=INK)
    ax.set_yticks(range(n))
    ax.set_yticklabels([x[3] for x in labels][::-1], fontsize=7.3)
    ax.set_ylim(-0.6, n - 0.25)
    ax.set_xlim(-0.6, 0.75)
    ax.set_xlabel(("Rank statistic with bootstrap interval (circle: primary; square: apostrophe read)" if plain
                   else "Rank statistic within category, with bootstrap interval (circle: primary; square: S-Q)"),
                  fontsize=7.5)
    clean(ax)


def dis_bands(ax, X):
    # the programme's separability bands as printed by the published v1.12 paper (L tokens a.band.conf/fals)
    import sources_aias3 as S
    conf, fals = float(S.resolve("a.band.conf")), float(S.resolve("a.band.fals"))
    bands(ax, conf, fals)


def paper_fig_dissociation(X, out):
    h = 2.9
    fig = paper_frame(h, "release dissociation output (aias_3_0_dissociation.json), primary and S-Q", X.tag)
    ax = fig.add_axes([0.40, 0.22, 0.56, 0.74])
    dis_bands(ax, X)
    draw_dissociation(ax, X)
    save(fig, out / "fig_02_dissociation.pdf")


def report_fig_05(X, out):
    h = 3.6
    fig = frame(X, "report_fig_05_three_scores",
                f"Coverage against the other two together: {X.v('DIS_JOINT')} on {X.v('DIS_N')} brands; "
                f"shaded: separate", h, "dissociation output")
    ax = fig.add_axes([0.44, 0.20, 0.52, 0.56])
    dis_bands(ax, X)
    draw_dissociation(ax, X, plain=True)
    save(fig, out / "report_fig_05_three_scores.pdf")


# ---------------------------------------------------------------- report charts 1-3 (Papers A and B)
def report_fig_01(X, out):
    import sources_aias3 as S
    conf, fals = float(S.resolve("a.band.conf")), float(S.resolve("a.band.fals"))
    legs = [("H1_Sep_Presence", "with Presence"), ("H2_Sep_Consistency", "with Consistency"),
            ("H3_Sep_NamingRate", "with the brand's naming rate")]
    h = 2.7
    fig = frame(X, "report_fig_01_gate", "Rank correlations " + ", ".join(S.resolve(k) for k in
                ("a.h1.rho", "a.h2.rho", "a.h3.rho")) + f"; separate at {S.resolve('a.band.conf')} or below", h,
                "Coverage Paper A (v1.12) verdict file")
    ax = fig.add_axes([0.30, 0.24, 0.64, 0.50])
    bands(ax, conf, fals)
    for i, (k, lab) in enumerate(legs):
        y = len(legs) - 1 - i
        leg = X.v112["legs"][k]
        lo, hi = leg["ci95_rho_w"]
        ax.plot([lo, hi], [y, y], color=INDIGO, lw=2.2, solid_capstyle="butt")
        ax.plot(leg["rho_w"], y, "o", ms=6.5, color=INDIGO)
        ax.text(hi + 0.02, y, r3(leg["rho_w"]), va="center", fontsize=7, color=INK)
    ax.set_yticks(range(len(legs)))
    ax.set_yticklabels([lab for _, lab in legs][::-1], fontsize=7.5)
    ax.set_xlim(-0.75, 0.75)
    ax.set_ylim(-0.6, len(legs) - 0.4)
    ax.set_xlabel("Rank correlation of Coverage, within category (dot) with bootstrap interval", fontsize=7.5)
    clean(ax)
    save(fig, out / "report_fig_01_gate.pdf")


def report_fig_02(X, out):
    import sources_aias3 as S
    s = X.v119["H32_SetSampling"]
    per = s["per_split"]
    a_code = str(s["paper_A_H4_split_code"])
    items = sorted(((v["rel"], k == a_code) for k, v in per.items()), key=lambda t: t[0])
    h = 2.9
    fig = frame(X, "report_fig_02_reliability", f"Median {S.resolve('b.h32.rel')}; Paper A's own split at the "
                f"{S.resolve('b.h32.pct')}th percentile", h, "Coverage Paper B (v1.19) verdict file")
    ax = fig.add_axes([0.07, 0.20, 0.90, 0.54])
    xs = range(len(items))
    ax.bar(xs, [r for r, _ in items], color=[INDIGO if a else LAVENDER for _, a in items], width=0.8, lw=0)
    med = s["rel_median"]
    ax.axhline(med, color=INK, lw=0.8)
    ax.text(0, med + 0.02, f"median {r3(med)}", ha="left", va="bottom", fontsize=7, color=INK)
    ia = [i for i, (_, a) in enumerate(items) if a][0]
    ax.text(ia, items[ia][0] + 0.03, "Paper A's split", ha="center", va="bottom", fontsize=7, color=INDIGO)
    ax.set_xticks([])
    ax.set_ylabel("Split-half reliability", fontsize=7.5)
    ax.set_ylim(min(0, min(r for r, _ in items)) - 0.02, 1.0)
    clean(ax, left=True)
    save(fig, out / "report_fig_02_reliability.pdf")


def report_fig_03(X, out):
    import sources_aias3 as S
    rated = [r for r in X.prof if r["Cov_rated"] == "1"]
    cats = sorted(CAT)
    h = 3.0
    top = max(float(r["Cov_star"]) for r in rated)
    fig = frame(X, "report_fig_03_baseline", f"{len(rated)} rated brands; the highest score is {top:.1f}", h,
                "release profile (aias_3_0_profile.csv), Cov* as Paper A rates it")
    ax = fig.add_axes([0.13, 0.17, 0.83, 0.58])
    ax.axhline(50, color=INK, lw=0.8)
    ax.text(len(cats) - 0.5, 50.8, "50: naming that ignores the situation", ha="right", va="bottom", fontsize=7,
            color=INK)
    for i, c in enumerate(cats):
        ys = sorted(float(r["Cov_star"]) for r in rated if r["substrate"] == c)
        k = len(ys)
        xs = [i + (j - (k - 1) / 2) * min(0.06, 0.6 / max(k, 1)) for j in range(k)]
        ax.scatter(xs, ys, s=16, color=INDIGO, alpha=0.85, lw=0, zorder=3)
        m = statistics.median(ys)
        ax.plot([i - 0.32, i + 0.32], [m, m], color=GREY, lw=1.2, zorder=2)
    ax.set_xticks(range(len(cats)))
    ax.set_xticklabels([f"{CAT[c]} ({sum(1 for r in rated if r['substrate'] == c)})" for c in cats], fontsize=7.5)
    ax.set_ylim(0, 60)
    ax.set_ylabel("Coverage score", fontsize=7.5)
    ax.text(-0.45, 57, "dot: a rated brand; bar: category median", fontsize=6.8, color=GREY, ha="left", va="top")
    clean(ax, left=True)
    save(fig, out / "report_fig_03_baseline.pdf")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=ROOT / "reports/figs/aias3")
    a = ap.parse_args(argv)
    X = Ctx()
    paper_fig_calibration(X, a.out)
    paper_fig_dissociation(X, a.out)
    rep = a.out / "report"
    for f in (report_fig_01, report_fig_02, report_fig_03, report_fig_04, report_fig_05):
        f(X, rep)
    return 0


if __name__ == "__main__":
    sys.exit(main())
