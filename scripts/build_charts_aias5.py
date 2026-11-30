#!/usr/bin/env python3
"""
AIAS 5.0 release -- paper figures and report charts, from the release outputs and the values file only.

DRAFT, written Mon 2026-11-30 in the AIAS 5.0 ship-chain rehearsal (branch rehearsal-aias-5.0), styled as
scripts/build_charts_aias4.py. It reads the rehearsal scorer's output schema (rehearsal/scripts/rehearse_scorer_aias5.py);
when the 5.0 pre-registration and scorer exist, re-point the four readers below at the real files. Nothing is re-scored
or typed. Chart titles and subtitles come from reports/aias5_release_report_content.py (a chart title never repeats
its finding's title).

  paper   DIR/fig_01_calibration.pdf  DIR/fig_02_dissociation.pdf  DIR/fig_03_stability.pdf
  report  DIR/report/report_fig_01_calibration.pdf _02_five_scores _03_stability _04_search (_05_sales with KEEPA_RUN)

  python3 scripts/build_charts_aias5.py --values V.json --outputs OUTPUTS_DIR --out DIR
"""
import argparse
import csv
import importlib.util
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "papers/aias_5_0"))
import chart_style as cs  # noqa: E402
import sources_aias5 as SRC  # noqa: E402
import tokens_aias5 as T  # noqa: E402
cs.setup()

_spec = importlib.util.spec_from_file_location("aias5_rc", ROOT / "reports" / "aias5_release_report_content.py")
RC = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(RC)

INDIGO, IRIS, LAVENDER, GREY, LIGHT, INK, WARMBG = ("#37237B", "#908EC5", "#BBB9DD", "#6E6E6E", "#CCCCCC",
                                                    "#1A1A1A", "#EFEFEF")
W = 7.5
SRC_LINE = "Source: Third System™, AIAS™ 5.0 release, pre-registration {tag}; {what}."
SHORT = {"Presence": "Pres.", "Consistency": "Cons.", "Coverage": "Cov.", "Grounding": "Ground.", "Sentiment": "Sent."}


class Ctx:
    def __init__(self, values_path, outputs):
        self.values = T.load_values(values_path)
        od = Path(outputs)
        rd = lambda n: json.loads((od / n).read_text())  # noqa: E731
        self.meta, self.cal, self.dis = rd("aias_5_0_meta.json"), rd("aias_5_0_calibration.json"), \
            rd("aias_5_0_dissociation.json")
        self.stab, self.pred = rd("t6_stability_SYNTHETIC.json"), rd("v43_stage2_SYNTHETIC.json")
        self.charts = T.fill_content(RC.CHARTS, "final", self.values, None)
        self.tag = self.v("PREREG_TAG")
        self.names = dict(zip(self.meta["parts"], self.meta["part_names"]))

    def v(self, key):
        return T.resolve("P", key, "final", self.values).replace("\\*", "*")


def r3(x):
    s = f"{float(x):.3f}"
    return "0.000" if s == "-0.000" else s.replace("-", "−")


def frame(X, key, insight, h, what):
    spec = X.charts[key + ".pdf"]
    fig = plt.figure(figsize=(W, h))
    fig.text(0.0, 1 - 0.07 / h, spec["title"], fontsize=10.5, fontweight="bold", color=INK, ha="left", va="top")
    fig.text(0.0, 1 - 0.30 / h, spec["subtitle"].replace("\\*", "*"), fontsize=7.8, color=GREY, ha="left", va="top")
    fig.text(0.0, 1 - 0.52 / h, insight, fontsize=9, color=INDIGO, ha="left", va="top")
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


def draw_calibration(ax, X):
    rows = X.cal["candidates"]
    y = np.arange(len(rows))
    ax.barh(y + 0.18, [r["rho_A_P_t4"] for r in rows], 0.34, color=INDIGO, label="t4 (discovery)")
    ax.barh(y - 0.18, [r["rho_A_P_t6"] for r in rows], 0.34, color=LAVENDER, label="t6 (confirmation)")
    k2 = X.cal["line_K2"]
    ax.axvline(k2, color=INK, lw=0.9, ls=(0, (3, 2)))
    ax.text(k2, -0.75, f"line {k2:.2f} ", fontsize=7, color=INK, va="bottom", ha="right")
    ax.set_yticks(y, [r["candidate"] for r in rows], fontsize=7.5)
    ax.set_xlim(0, 1)
    ax.invert_yaxis()
    ax.legend(fontsize=7, frameon=False, loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=2)
    clean(ax, left=True)


def draw_dissociation(ax, X):
    parts = X.meta["parts"]
    k = len(parts)
    M = np.full((k, k), np.nan)
    for p in X.dis["pairs"]:
        i, j = parts.index(p["a"]), parts.index(p["b"])
        M[j, i] = p["rho_w"]
    conf = float(SRC.resolve("cov.band.conf"))
    band = np.where(np.isfinite(M), np.where(np.abs(M) <= conf, 0.15, np.where(np.abs(M) < 0.5, 0.45, 0.85)), np.nan)
    M, band = M[1:, :-1], band[1:, :-1]   # drop the empty first row and last column
    ax.imshow(band, cmap="Purples", vmin=0, vmax=1)
    for i in range(k - 1):
        for j in range(k - 1):
            if np.isfinite(M[i, j]):
                ax.text(j, i, r3(M[i, j]), ha="center", va="center", fontsize=8,
                        color="white" if band[i, j] > 0.6 else INK)
    lab = [SHORT[X.names[p]] for p in parts]
    ax.set_xticks(range(k - 1), lab[:-1], fontsize=7.5)
    ax.set_yticks(range(k - 1), lab[1:], fontsize=7.5)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)


def draw_stability(ax, X):
    legs = X.stab["legs"]
    parts = list(legs)
    y = np.arange(len(parts))
    ax.axvspan(float(SRC.resolve("t5.bar.conf")), 1, color=WARMBG, lw=0, zorder=0)
    ax.axvline(float(SRC.resolve("t5.bar.fals")), color=GREY, lw=0.7, ls=(0, (3, 2)))
    ax.scatter([legs[p]["rho_t4_t5"] for p in parts], y, color=LAVENDER, s=28, label="t4 to t5", zorder=3)
    ax.scatter([legs[p]["rho_t4_t6"] for p in parts], y, color=INDIGO, s=28, label="t4 to t6", zorder=3)
    ax.set_yticks(y, [X.names[p] for p in parts], fontsize=7.5)
    ax.set_xlim(0, 1)
    ax.invert_yaxis()
    ax.legend(fontsize=7, frameon=False, loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=2)
    clean(ax, left=True)


def draw_search(ax, X):
    pts = X.pred["points"]
    ax.scatter([p["P"] for p in pts], [p["search_change"] for p in pts], s=10, color=INDIGO, alpha=0.75, lw=0)
    ax.axhline(0, color=LIGHT, lw=0.7)
    ax.set_xlabel("November Presence (0 to 100)", fontsize=7.5)
    ax.set_ylabel("Change in search interest (index)", fontsize=7.5)
    clean(ax, left=True)


def build(X, out):
    out = Path(out)
    tag = X.tag
    if X.cal.get("candidates"):
        fig = paper_frame(3.2, "release calibration outputs", tag)
        draw_calibration(fig.add_axes([0.30, 0.12, 0.66, 0.76]), X)
        save(fig, out / "fig_01_calibration.pdf")
        fig = frame(X, "report_fig_01_calibration", f"Selected: {X.cal['composite']['selected'] or 'none'}", 3.6,
                    "release calibration outputs")
        draw_calibration(fig.add_axes([0.30, 0.10, 0.66, 0.70]), X)
        save(fig, out / "report" / "report_fig_01_calibration.pdf")
    fig = paper_frame(3.4, "release dissociation outputs", tag)
    draw_dissociation(fig.add_axes([0.25, 0.10, 0.50, 0.86]), X)
    save(fig, out / "fig_02_dissociation.pdf")
    fig = frame(X, "report_fig_02_five_scores", f"Brands rated on all: {X.dis['n_joint']}", 4.0,
                "release dissociation outputs")
    draw_dissociation(fig.add_axes([0.25, 0.08, 0.50, 0.72]), X)
    save(fig, out / "report" / "report_fig_02_five_scores.pdf")
    fig = paper_frame(2.8, "third-wave stability outputs", tag)
    draw_stability(fig.add_axes([0.20, 0.14, 0.76, 0.72]), X)
    save(fig, out / "fig_03_stability.pdf")
    fig = frame(X, "report_fig_03_stability", f"Presence, t4 to t6: {X.v('T6_PRES_RHO').replace('-', '−')}", 3.4,
                "third-wave stability outputs")
    draw_stability(fig.add_axes([0.20, 0.12, 0.76, 0.66]), X)
    save(fig, out / "report" / "report_fig_03_stability.pdf")
    pv = X.pred["presence"]
    fig = frame(X, "report_fig_04_search", f"Within-category rank correlation {r3(pv['rho_w'])} (n = {pv['n']})", 3.6,
                "v0.43 Stage 2 outputs")
    draw_search(fig.add_axes([0.10, 0.14, 0.86, 0.64]), X)
    save(fig, out / "report" / "report_fig_04_search.pdf")


def main(argv=None):
    ap = argparse.ArgumentParser(description="AIAS 5.0 charts (DRAFT)")
    ap.add_argument("--values", type=Path, required=True)
    ap.add_argument("--outputs", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=ROOT / "reports/figs/aias5")
    a = ap.parse_args(argv)
    build(Ctx(a.values, a.outputs), a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
