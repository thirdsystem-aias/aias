#!/usr/bin/env python3
"""
AIAS 4.0 (Grounding) release -- paper figures and report charts, from the release outputs and locked files only.

Every plotted number is a leaf of a file: the release scorer's outputs (osf/aias_4_0/outputs/ of --root), v1.22's
Stage 1 output (ref v1.22-stage1-scored of --root), its G*_t5 file, v1.13's published verdict file (07d0e6c, read in
this repository: Paper A is published) and v1.13's units in --root (G*_t4). Nothing is re-scored or typed; the one
insight line per report chart is built from the values file. Chart titles and subtitles come from
reports/aias4_release_report_content.py (a chart title never repeats its finding's title).

  paper   reports/figs/aias4/fig_01_calibration.pdf     rho_w(A, P) of the eight candidates with intervals, K2 line
          reports/figs/aias4/fig_02_dissociation.pdf    R_adj on U4 and the three pairwise rho_w, with intervals
  report  reports/figs/aias4/report/report_fig_01_gate.pdf, _02_retest, _03_four_scores, _04_calibration

  python3 scripts/build_charts_aias4.py --values V.json [--root R] [--out DIR]
"""
import argparse
import csv
import importlib.util
import io
import json
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy.stats import rankdata  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "papers/aias_4_0"))
import chart_style as cs  # noqa: E402
import sources_aias4 as SRC  # noqa: E402
import tokens_aias4 as T  # noqa: E402
cs.setup()

_spec = importlib.util.spec_from_file_location("aias4_rc", ROOT / "reports" / "aias4_release_report_content.py")
RC = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(RC)

INDIGO, IRIS, LAVENDER, GREY, LIGHT, INK, WARMBG = ("#37237B", "#908EC5", "#BBB9DD", "#6E6E6E", "#CCCCCC",
                                                    "#1A1A1A", "#EFEFEF")
W = 7.5
SRC_LINE = "Source: Third System™, AIAS™ 4.0 release, pre-registration {tag}; {what}."
V113 = ("07d0e6c", "osf/methodology/v1_13/v1_13_verdicts.json")
V122 = ("v1.22-stage1-scored", "osf/methodology/v1_22/outputs/stage1/v122_stage1.json",
        "osf/methodology/v1_22/outputs/stage1/g_star_t5_v1_22.csv")
OUT_REL = "osf/aias_4_0/outputs"


def git_text(root, ref, path):
    return subprocess.run(["git", "-C", str(root), "show", f"{ref}:{path}"], capture_output=True, text=True,
                          check=True).stdout


class Ctx:
    def __init__(self, values_path, root):
        self.values = T.load_values(values_path)
        self.root = Path(root)
        od = self.root / OUT_REL
        self.cal = json.loads((od / "aias_4_0_calibration.json").read_text())
        self.dis = json.loads((od / "aias_4_0_dissociation.json").read_text())
        self.v113_pub = json.loads(git_text(ROOT, *V113))
        self.v113_here = json.loads(git_text(self.root, "HEAD", V113[1]))
        self.stage1 = json.loads(git_text(self.root, V122[0], V122[1]))
        self.g5 = list(csv.DictReader(io.StringIO(git_text(self.root, V122[0], V122[2]))))
        self.charts = T.fill_content(RC.CHARTS, "final", self.values, None, "grounding")
        self.tag = self.v("PREREG_TAG")
        self.synthetic = bool(self.values["synthetic"])

    def v(self, key):
        return T.resolve("P", key, "final", self.values, "grounding").replace("\\*", "*")


def r3(x):
    s = f"{float(x):.3f}"
    return "0.000" if s == "-0.000" else s.replace("-", "−")


def bands_vals():
    return float(SRC.resolve("a.band.conf")), float(SRC.resolve("a.band.fals"))


def frame(X, key, insight, h, what):
    spec = X.charts[key + ".pdf"]
    fig = plt.figure(figsize=(W, h))
    fig.text(0.0, 1 - 0.07 / h, spec["title"], fontsize=10.5, fontweight="bold", color=INK, ha="left", va="top")
    fig.text(0.0, 1 - 0.30 / h, spec["subtitle"].replace("\\*", "*"), fontsize=7.8, color=GREY, ha="left", va="top")
    fig.text(0.0, 1 - 0.52 / h, insight.replace("\\*", "*"), fontsize=9, color=INDIGO, ha="left", va="top")
    fig.text(0.0, 0.0, SRC_LINE.format(tag=X.tag, what=what), fontsize=6.5, color=GREY, ha="left", va="bottom")
    return fig


def paper_frame(h, what, tag):
    fig = plt.figure(figsize=(W, h))
    fig.text(0.0, 0.0, SRC_LINE.format(tag=tag, what=what), fontsize=6.5, color=GREY, ha="left", va="bottom")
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


def bands(ax):
    conf, fals = bands_vals()
    ax.axvspan(-conf, conf, color=WARMBG, zorder=0, lw=0)
    for x0 in (-fals, fals):
        ax.axvline(x0, color=GREY, lw=0.7, ls=(0, (3, 2)), zorder=1)


def ci(d):
    iv = (d or {}).get("interval") or {}
    c = iv.get("ci95")
    return c if c and all(x is not None for x in c) else None


# ---------------------------------------------------------------- calibration
GLOSS = {"ADD4": "average", "MOD4": "Presence-scaled", "Cov*": "Coverage as released", "Cov*_shr": "Coverage shrunk",
         "G* FLOOR": "Grounding rated only", "G* SHRINK": "Grounding shrunk"}


def gloss(c):
    return ", ".join(GLOSS[p.strip()] for p in c.split("|"))


def draw_calibration(ax, X, plain=False):
    rows = X.cal["candidates"]
    comp = X.cal["composite"]
    sel = (comp.get("selected") or {}).get("candidate")
    k2 = X.cal["CAL_RHO_AP"]["against"]["K2_line"]
    n = len(rows)
    lo_all = 1.0
    for i, r in enumerate(rows):
        y = n - 1 - i
        rho = r["K2_4"]["rho_w"]
        ok = r["passes_all"]
        col = INDIGO if r["candidate"] == sel else (IRIS if ok else GREY)
        c = ci(r["K2_4"])
        if c:
            ax.plot(c, [y, y], color=col if ok else LIGHT, lw=2.2, solid_capstyle="butt", zorder=2)
            lo_all = min(lo_all, c[0])
        lo_all = min(lo_all, rho)
        ax.plot(rho, y, "o", ms=6.5, mfc=col if ok else "white", mec=col, mew=1.2, zorder=3)
        ax.text((c[1] if c else rho) + 0.006, y, r3(rho), va="center", ha="left", fontsize=7, color=INK)
    ax.axvline(k2, color=INK, lw=0.9, zorder=1)
    ax.text(k2 - 0.004, -0.75, f"K2 limit {k2:.2f}", ha="right", va="center", fontsize=7, color=INK)
    ax.set_yticks(range(n))
    ax.set_yticklabels([(gloss(r["candidate"]) if plain else r["candidate"])
                        + ("  (selected)" if r["candidate"] == sel else "")
                        + ("" if r["passes_all"] else ("  (fails)" if plain else "  (fails a constraint)"))
                        for r in rows][::-1], fontsize=7.0)
    ax.set_ylim(-0.8, n - 0.2)
    ax.set_xlim(max(-1.0, round(lo_all - 0.05, 1)), 1.04)
    ax.set_xlabel("Rank correlation with Presence, all brands (dot), bootstrap interval" if plain else
                  "ρ_w(A, P), combined score against Presence, all brands (dot) with bootstrap interval",
                  fontsize=7.5)
    clean(ax)


def paper_fig_calibration(X, out):
    fig = paper_frame(3.6, "release calibration output (aias_4_0_calibration.json)", X.tag)
    draw_calibration(fig.add_axes([0.36, 0.22, 0.58, 0.74]), X)
    save(fig, out / "fig_01_calibration.pdf")


def report_fig_04(X, out):
    ap = X.cal["CAL_RHO_AP"]
    what = ("selected" if ap["basis"] == "the selected candidate" else "smallest of the eight")
    fig = frame(X, "report_fig_04_calibration", f"{what.capitalize()}: {gloss(ap['candidate'])}, {r3(ap['value'])} "
                f"against the limit of {ap['against']['K2_line']:.2f}; not adopted", 3.6, "calibration output")
    draw_calibration(fig.add_axes([0.52, 0.17, 0.42, 0.62]), X, plain=True)
    save(fig, out / "report_fig_04_calibration.pdf")


# ---------------------------------------------------------------- dissociation
def draw_dissociation(ax, X, plain=False):
    j, p = X.dis["H4_G_Joint"], X.dis["pairs"]
    rows = [(j["R_adj"], ci(j), "Grounding on the other three together (adjusted correlation)" if plain else
             "G* on P, C*, Cov* together (R_adj)"),
            (p["H4_G_P_U4"]["rho_w"], ci(p["H4_G_P_U4"]), "Grounding with Presence"),
            (p["H4_G_C_U4"]["rho_w"], ci(p["H4_G_C_U4"]), "Grounding with Consistency"),
            (p["H4_G_Cov_U4"]["rho_w"], ci(p["H4_G_Cov_U4"]), "Grounding with Coverage")]
    n = len(rows)
    for i, (val, c, lab) in enumerate(rows):
        y = n - 1 - i
        if c:
            ax.plot(c, [y, y], color=INDIGO, lw=2, solid_capstyle="butt", zorder=2)
        ax.plot(val, y, "o", ms=6, color=INDIGO, zorder=3)
        ax.text(val, y + 0.14, r3(val), va="bottom", ha="center", fontsize=7, color=INK)
    ax.set_yticks(range(n))
    ax.set_yticklabels([r[2] for r in rows][::-1], fontsize=7.3)
    ax.set_ylim(-0.6, n - 0.25)
    ax.set_xlim(-0.8, 0.8)
    ax.set_xlabel("Rank statistic within category on the brands rated on all four, with bootstrap interval",
                  fontsize=7.5)
    clean(ax)


def paper_fig_dissociation(X, out):
    fig = paper_frame(2.9, "release dissociation output (aias_4_0_dissociation.json)", X.tag)
    ax = fig.add_axes([0.40, 0.22, 0.56, 0.74])
    bands(ax)
    draw_dissociation(ax, X)
    save(fig, out / "fig_02_dissociation.pdf")


def report_fig_03(X, out):
    fig = frame(X, "report_fig_03_four_scores", f"Grounding against the other three together: {X.v('DIS_JOINT')} on "
                f"{X.v('DIS_N')} brands; shaded: separate", 3.4, "dissociation output")
    ax = fig.add_axes([0.44, 0.20, 0.52, 0.54])
    bands(ax)
    draw_dissociation(ax, X, plain=True)
    save(fig, out / "report_fig_03_four_scores.pdf")


# ---------------------------------------------------------------- gate and retest (Papers A and B)
def report_fig_01(X, out):
    conf, _ = bands_vals()
    a = X.v113_pub["legs"]
    b = X.stage1["results"]
    rows = []
    for name, legs, lab in (("A", a["H1_Sep_Presence"], "Presence"), ("A", a["H2_Sep_Consistency"], "Consistency"),
                            ("B", b["HB1"]["legs"], "Presence"), ("B", b["HB4"]["legs"], "Consistency")):
        for i, lg in enumerate(legs):
            # v1.13 legs carry no condition field; their order is search on, search off (Paper A, H1 0.307 / 0.395)
            c0 = lg.get("condition") or (("S1", "S0")[i] if len(legs) == 2 else "")
            cond = {"S1": "search on", "S0": "search off"}.get(c0, c0)
            rows.append((("First test" if name == "A" else "Second test") + f", with {lab}" +
                         (f" ({cond})" if cond else ""), lg["rho_w"], (lg.get("ci90") or {}).get("lo"),
                         (lg.get("ci90") or {}).get("hi"), name))
    h = 3.2
    fig = frame(X, "report_fig_01_gate", f"Second test: {X.v('PART_GATE').split(' (')[0]}; separate at "
                f"{SRC.resolve('a.band.conf')} or below", h, "Grounding Paper A (v1.13) and Paper B (v1.22) outputs")
    ax = fig.add_axes([0.38, 0.17, 0.56, 0.58])
    bands(ax)
    n = len(rows)
    for i, (lab, rho, lo, hi, name) in enumerate(rows):
        y = n - 1 - i
        col = LAVENDER if name == "A" else INDIGO
        if lo is not None and hi is not None:
            ax.plot([lo, hi], [y, y], color=col, lw=2.2, solid_capstyle="butt")
        ax.plot(rho, y, "o", ms=6, color=col)
        ax.text((hi if hi is not None else rho) + 0.02, y, r3(rho), va="center", fontsize=7, color=INK)
    ax.set_yticks(range(n))
    ax.set_yticklabels([r[0] for r in rows][::-1], fontsize=7.2)
    ax.set_xlim(-0.8, 0.8)
    ax.set_ylim(-0.6, n - 0.4)
    ax.set_xlabel("Rank correlation of Grounding within category (dot) with 90% bootstrap interval", fontsize=7.5)
    clean(ax)
    save(fig, out / "report_fig_01_gate.pdf")


def report_fig_02(X, out):
    inv = {"v19": "v0.19", "v20": "v0.20", "v21": "v0.21", "v22": "v0.22", "v23": "v0.23"}
    g4 = {}
    for k, u in X.v113_here["units"].items():
        sub, brand = k.split("|", 1)
        if u.get("rated") and u.get("G_star") is not None:
            g4[(inv.get(sub, sub), brand)] = float(u["G_star"])
    g5 = {(r["substrate"], r["brand"]): float(r["value"]) for r in X.g5 if r.get("value") not in ("", None)}
    keys = sorted(set(g4) & set(g5))
    xs, ys = [], []
    for c in sorted({k[0] for k in keys}):
        ks = [k for k in keys if k[0] == c]
        if len(ks) < 2:
            continue
        a = rankdata([g4[k] for k in ks]) / len(ks)
        b = rankdata([g5[k] for k in ks]) / len(ks)
        xs += list(a)
        ys += list(b)
    w6 = X.dis["W6_part_retest"]
    fig = frame(X, "report_fig_02_retest", f"{len(keys)} brands rated in both weeks; rank correlation "
                f"{r3(w6['rho'])}", 3.3, "Grounding Paper B (v1.22) Stage 1 and Paper A (v1.13) scores")
    ax = fig.add_axes([0.10, 0.15, 0.40, 0.60])
    ax.plot([0, 1.02], [0, 1.02], color=LIGHT, lw=0.8, zorder=1)
    ax.scatter(xs, ys, s=14, color=INDIGO, alpha=0.8, lw=0, zorder=3)
    ax.set_xlim(0, 1.04)
    ax.set_ylim(0, 1.04)
    ax.set_xlabel("Rank within category, first week (share of brands)", fontsize=7.5)
    ax.set_ylabel("Rank within category, three weeks later", fontsize=7.5)
    clean(ax, left=True)
    save(fig, out / "report_fig_02_retest.pdf")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--values", type=Path, default=T.VALUES_DEFAULT)
    ap.add_argument("--root", type=Path, default=ROOT)
    ap.add_argument("--out", type=Path, default=ROOT / "reports/figs/aias4")
    a = ap.parse_args(argv)
    X = Ctx(a.values, a.root)
    if X.synthetic and str(a.out.resolve()).startswith(str(ROOT.resolve())):
        raise SystemExit("REFUSED: synthetic charts are written outside the repository")
    paper_fig_calibration(X, a.out)
    paper_fig_dissociation(X, a.out)
    rep = a.out / "report"
    for f in (report_fig_01, report_fig_02, report_fig_03, report_fig_04):
        f(X, rep)
    return 0


if __name__ == "__main__":
    sys.exit(main())
