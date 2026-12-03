#!/usr/bin/env python3
"""
build_charts_v45.py -- figures of the v0.45 (t5) stability paper and its brief, read only from the scorer's outputs.

  fig_01_presence_t4_t5.pdf   pi-hat at t4 vs t5, search off, one dot per brand, coloured by category
  fig_02_drift_runs.pdf       per model: mean within-wave vs mean cross-wave run-pair rho_pw (H_Stab_Drift)
  brief_fig_01.pdf            the brief's one chart (fig 1 in the report register, wider)

  python3 scripts/build_charts_v45.py [--verdicts F] [--table F] [--out DIR] [--synthetic]
--synthetic stamps "SYNTHETIC REHEARSAL, NOT RESULTS" on every figure (required when the verdicts are synthetic).
"""
import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import chart_style as CS  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]
MNAME = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-argon": "Gemini 4 Argon"}
SUBS = [("v0.19", "Headphones"), ("v0.20", "Skincare"), ("v0.21", "Cosmetics"), ("v0.22", "Automotive"),
        ("v0.23", "Spirits")]
COLS = ["#37237B", "#BD4718", "#6A6AB1", "#C9A227", "#4F8A6E"]
STAMP = "SYNTHETIC REHEARSAL, NOT RESULTS"


def stamp(fig, on):
    if on:
        fig.text(0.5, 0.5, STAMP, ha="center", va="center", rotation=30, fontsize=22, color="#E0602A", alpha=0.35,
                 fontweight="bold")


def fig_presence(rows, out, syn, size=(6.4, 4.6)):
    fig, ax = plt.subplots(figsize=size)
    for (s, name), col in zip(SUBS, COLS):
        xs = [float(r["pi_t4_S0"]) for r in rows if r["substrate"] == s and r["pi_t4_S0"] not in ("", "nan")]
        ys = [float(r["pi_t5_S0"]) for r in rows if r["substrate"] == s and r["pi_t5_S0"] not in ("", "nan")]
        ax.scatter(xs, ys, s=18, color=col, label=name, alpha=0.85, edgecolor="none")
    ax.plot([0, 1], [0, 1], color="#999999", lw=0.8, ls="--")
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(-0.02, 1.02)
    ax.set_xlabel("Recall Presence at t4 (share of answers naming the brand)")
    ax.set_ylabel("Recall Presence at t5")
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    stamp(fig, syn)
    fig.tight_layout()
    fig.savefig(out)
    fig.savefig(str(out).replace(".pdf", "_preview.png"), dpi=110)
    plt.close(fig)


def fig_drift(v, out, syn):
    h = v["verdicts"]["H_Stab_Drift"]
    pm = h.get("per_model") or {}
    ms = [m for m in MODELS if m in pm]
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    x = range(len(ms))
    ax.bar([i - 0.18 for i in x], [pm[m]["within"] for m in ms], width=0.34, color="#37237B", label="Same wave (6 pairs)")
    ax.bar([i + 0.18 for i in x], [pm[m]["cross"] for m in ms], width=0.34, color="#BD4718", label="t4 run vs t5 run (9 pairs)")
    ax.set_xticks(list(x))
    ax.set_xticklabels([MNAME[m] for m in ms])
    lo = min([0.0] + [pm[m][k] for m in ms for k in ("within", "cross") if pm[m][k] == pm[m][k]])
    ax.set_ylim(min(0.0, lo - 0.05), 1)   # negative run-pair agreement must stay visible (case F)
    if lo < 0:
        ax.axhline(0, color="#1A1A1A", lw=0.6)
    ax.set_ylabel(r"Mean agreement of two single runs ($\rho_{pw}$)")
    ax.legend(frameon=False, fontsize=8, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2)  # above the bars (real data: bars near 0.9)
    ax.spines[["top", "right"]].set_visible(False)
    if not ms:
        ax.text(0.5, 0.5, "No model kept at both waves", transform=ax.transAxes, ha="center")
    stamp(fig, syn)
    fig.tight_layout()
    fig.savefig(out)
    fig.savefig(str(out).replace(".pdf", "_preview.png"), dpi=110)
    plt.close(fig)


def plan_lines():
    import ast
    src = (ROOT / "osf/v45/scripts/score_v0_45.py").read_text(encoding="utf-8")
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Tuple):
            names = [e.id for e in node.targets[0].elts]
            if "STAB_CONF" in names:
                return dict(zip(names, ast.literal_eval(node.value)))
    raise SystemExit("STAB_CONF not found in the locked scorer")


def fig_brief(v, out, syn):
    """Brief chart (7.3 x 2.15 in, the brief slot): order agreement, all models and each model, with the plan's
    two lines (confirmation bar and falsification bar, read from the scorer's constants via the verdict rule)."""
    h = v["verdicts"]["H_Stab_Presence"]
    rows = [("All models together", h.get("rho"))] + [(MNAME[m], (h.get("per_model") or {}).get(m, {}).get("rho"))
                                                      for m in MODELS]
    fig = plt.figure(figsize=(7.3, 2.15))
    fig.text(0.0, 0.985, "How closely the brand order agreed between the two measurements", fontsize=10,
             fontweight="bold", color="#1A1A1A", ha="left", va="top")
    fig.text(0.0, 0.0, "Source: Third System™, AIAS™ v0.45, scoring run. Web search off; dashed line: the plan's bar; "
             "grey zone: below the point where the plan counts the order as not held.", fontsize=6.5, color="#6E6E6E",
             ha="left", va="bottom")
    ax = fig.add_axes([0.22, 0.2, 0.7, 0.62])
    k = plan_lines()
    ax.axvspan(0, k["STAB_FALS"], color="#E4E4E4", zorder=0, linewidth=0)
    ax.axvline(k["STAB_CONF"], color="#37237B", lw=0.9, ls="--", zorder=1)
    ys = list(range(len(rows)))[::-1]
    for y, (lab, r) in zip(ys, rows):
        if r is not None and r == r:
            ax.barh(y, r, height=0.55, color="#37237B" if y == ys[0] else "#908EC5", zorder=2)
        else:   # a model lost at t5 (reduced panel): say so instead of an empty row
            ax.text(0.01, y, "not answered at the second measurement", va="center", ha="left", fontsize=7,
                    color="#6E6E6E", zorder=3)
    ax.set_yticks(ys)
    ax.set_yticklabels([r[0] for r in rows], fontsize=8)
    ax.set_xlim(0, 1)
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_xticklabels(["0.0", "0.2", "0.4", "0.6", "0.8", "1.0"], fontsize=7)
    ax.spines[["top", "right"]].set_visible(False)
    stamp(fig, syn)
    fig.savefig(out)
    fig.savefig(str(out).replace(".pdf", "_preview.png"), dpi=110)
    plt.close(fig)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--verdicts", type=Path, default=ROOT / "osf/v45/v45_verdicts.json")
    ap.add_argument("--table", type=Path, default=ROOT / "osf/v45/v45_unit_table.csv")
    ap.add_argument("--out", type=Path, default=ROOT / "papers/v0_45/figs")
    ap.add_argument("--synthetic", action="store_true")
    a = ap.parse_args(argv)
    v = json.loads(a.verdicts.read_text(encoding="utf-8"))
    if bool(v.get("synthetic")) != a.synthetic:
        sys.exit("synthetic verdicts need --synthetic, and real verdicts must not get it")
    rows = list(csv.DictReader(open(a.table, newline="", encoding="utf-8")))
    try:
        CS.setup()
    except Exception as e:  # font registration is cosmetic here
        print("chart_style.setup skipped:", e)
    a.out.mkdir(parents=True, exist_ok=True)
    fig_presence(rows, a.out / "fig_01_presence_t4_t5.pdf", a.synthetic)
    fig_drift(v, a.out / "fig_02_drift_runs.pdf", a.synthetic)
    fig_brief(v, a.out / "brief_fig_01.pdf", a.synthetic)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
