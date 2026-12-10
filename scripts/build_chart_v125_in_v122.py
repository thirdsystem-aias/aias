#!/usr/bin/env python3
"""
v1.22 Grounding Paper B -- figure for section 3.12 (study v1.25, structured-data stability, pass 1 to pass 3).
Builds chart_10_sdri_passes only, with the helpers of scripts/build_charts_v122.py imported unchanged, so the nine
figures of that script are not rebuilt or touched. Every value drawn is a leaf of
osf/methodology/v1_25/outputs/stage1/v125_verdicts.json (branch gb-remaining-prereg, commit 1994664; copied here
byte-identical, SHA-256 f2080888...). Nothing is re-scored. The title describes what is plotted and does not repeat
the section's finding (CLAUDE.md, chart conventions).
Usage: python3 scripts/build_chart_v125_in_v122.py
"""
import hashlib
import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_charts_v122 as bc  # noqa: E402

cs = bc.cs
F = ROOT / "osf/methodology/v1_25/outputs/stage1/v125_verdicts.json"
SHA_PREFIX = "f2080888"
bc.TAG = "v1.25-prereg-r1"
bc.SOURCE = ("Source: AIAS Methodology v1.25, reported in Grounding Paper B (v1.22) | pre-registration {tag} | "
             "audits: pass 1 (13 Nov), pass 3 (3 Dec) | Third System")
r3 = bc.r3


def main():
    raw = F.read_bytes()
    if not hashlib.sha256(raw).hexdigest().startswith(SHA_PREFIX):
        sys.exit(f"ERROR: {F} is not the pinned v1.25 verdict file")
    V = json.loads(raw)
    T, S, DC = V["tests"], V["sensitivities"], V["D_Change"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=cs.FIGSIZE["hero_short"], gridspec_kw={"width_ratios": [1.15, 1]})
    a1.axhspan(0.70, 1.05, color=cs.PALETTE["indigo_t3"], alpha=0.30, zorder=0)
    a1.axhspan(0.0, 0.50, color=cs.PALETTE["warm_t3"], alpha=0.25, zorder=0)
    keys = (("H_SDRI_Retest", "SDRI"), ("H_SDRI_Retest_site", "site part\n(i1 to i5)"),
            ("H_SDRI_Retest_kg", "knowledge-graph\npart (i6 to i8)"))
    for i, (k, lab) in enumerate(keys):
        t, s = T[k], S[f"S-COI/{k}"]
        a1.plot([i, i], [t["ci90"]["lo"], t["ci90"]["hi"]], color=cs.INDIGO, lw=1.4, zorder=2)
        a1.scatter([i], [t["rho_w"]], s=55, color=cs.INDIGO, zorder=3)
        a1.scatter([i + 0.16], [s["rho_w"]], s=34, facecolor="white", edgecolor=cs.GRAY, lw=1.0, zorder=3)
        a1.text(i, 0.60, f"{r3(t['rho_w'])}\nn = {t['n']}", ha="center", va="center", fontsize=7.4, color=cs.INDIGO)
    a1.set_xticks(range(3))
    a1.set_xticklabels([lab for _, lab in keys], fontsize=7.8)
    a1.set_xlim(-0.5, 2.5)
    a1.set_ylim(0.40, 1.03)
    a1.set_ylabel("$\\rho_w$, pass 1 with pass 3", fontsize=8.6)
    a1.set_title("rank agreement, with 90% interval", fontsize=8.6, loc="left")
    a1.legend(handles=[Line2D([], [], marker="o", color=cs.INDIGO, label="all units"),
                       Line2D([], [], marker="o", ls="", markerfacecolor="white", markeredgecolor=cs.GRAY,
                              color=cs.GRAY, label="S-COI"),
                       Patch(color=cs.PALETTE["indigo_t3"], alpha=0.5, label="$\\geq$ 0.70"),
                       Patch(color=cs.PALETTE["warm_t3"], alpha=0.5, label="< 0.50")],
              loc="lower right", fontsize=6.6, ncol=2)
    fl = DC["indicator_flips"]
    ks = list(fl)
    a2.bar(range(len(ks)), [fl[k]["flipped"] for k in ks],
           color=[cs.PALETTE["indigo_t2"] if j < 5 else cs.PALETTE["teal_t1"] for j in range(len(ks))], width=0.6)
    for j, k in enumerate(ks):
        a2.text(j, fl[k]["flipped"] + 0.12, str(fl[k]["flipped"]), ha="center", fontsize=7.4, color=cs.BLACK)
    a2.set_xticks(range(len(ks)))
    a2.set_xticklabels([f"{k}\n{fl[k]['n']}" for k in ks], fontsize=7.2)
    a2.set_xlabel("indicator, and units with a value at both passes", fontsize=7.6)
    a2.set_ylim(0, 4.2)
    a2.set_yticks(range(5))
    a2.set_ylabel("units whose indicator changed", fontsize=8.6)
    a2.set_title("units changed, per indicator", fontsize=8.6, loc="left")
    bc.header(fig, "SDRI and its eight indicators at the first and third audit passes, 20 days apart",
              "Units with an own domain, categories with at least 5 units; i1 to i5 own site, i6 to i8 Wikidata and Wikipedia")
    fig.subplots_adjust(top=0.71, bottom=0.25, left=0.09, right=0.98, wspace=0.32)
    t = T["H_SDRI_Retest"]
    bc.save(fig, "chart_10_sdri_passes",
            f"H_SDRI_Retest: {t['verdict']}; site: {T['H_SDRI_Retest_site']['verdict']}; "
            f"knowledge graph: {T['H_SDRI_Retest_kg']['verdict']} "
            f"({'S-COI: the same reading for every test' if not V['verdict_changes_under_sensitivities'] else 'S-COI: a test reads differently'})")


if __name__ == "__main__":
    main()
