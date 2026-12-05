#!/usr/bin/env python3
"""
brief_v1_26_values.py -- every number printed in the v1.26 brief (TS-BR-v1.26-r1) and its chart.

Numbers are read by code through papers/v1_26/v126_values.py (the paper's own loader: registered verdict file,
S-Q+ files, guard log and raw records, cost record, Paper A's verdict file and the locked scorer's constants), so the
brief and the paper print the same values. Words read from the paper: the AI-use statement (verbatim).
write_provenance() writes reports/briefs/v1_26/brief_v1_26_provenance.json (number -> source key).
ROOT is the worktree (AIAS_ROOT, or this file's parent's parent), never the main tree.
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT") or Path(__file__).resolve().parents[1]).resolve()
sys.path.insert(0, str(ROOT / "papers/v1_26"))
import v126_values as VV  # noqa: E402

PAPER_MD = ROOT / "papers/v1_26/v1_26_paper_draft.md"
PROV_OUT = ROOT / "reports/briefs/v1_26/brief_v1_26_provenance.json"
r3, r2, i0 = VV.r3, VV.r2, VV.i0


def ai_use_statement():
    m = re.search(r"## Use of AI tools \{-\}\n\n(.+?)\n", PAPER_MD.read_text(encoding="utf-8"))
    if not m:
        raise SystemExit("AI-use statement not found in the paper's Declarations")
    return m.group(1).strip()


def load():
    v, src = VV.load()
    v._set("AI_USE", ai_use_statement(), "(text)", {"kind": "word",
                                                    "note": "papers/v1_26/v1_26_paper_draft.md, Use of AI tools"})
    V = src["V"]
    # the brief's sentences assume these facts; stop if the files say otherwise
    if V["descriptives"]["rho_k_per_category"]["W2"] and min(
            x["rho_w"] for x in V["descriptives"]["rho_k_per_category"]["W2"].values()) <= 0:
        raise SystemExit("a W2 category correlation is not positive; 'in every category' does not apply")
    s4 = V["sensitivities"]["S4_without_COI_brands"]["verdicts"]
    if any(s4[t] != V["verdicts"][t] for t in ("H33_Retest", "H33_W1", "H33_W2", "overall")):
        raise SystemExit("a verdict changes without the COI brands; the disclosure sentence does not apply")
    return v, src


def chart_data(src):
    V = src["V"]
    out = []
    for t, lab in (("H33_Retest", "retest"), ("H33_W2", "best"), ("H33_W1", "five")):
        x = V["tests"][t]
        out.append({"key": lab, "rho": x["rho_w"], "lo": x["ci95_rho_w"][0], "hi": x["ci95_rho_w"][1], "n": x["n"],
                    "path": ["tests", t]})
    return out


def write_provenance(v, extra=None):
    PROV_OUT.parent.mkdir(parents=True, exist_ok=True)
    return VV.write_provenance(v, PROV_OUT, extra)


if __name__ == "__main__":
    vv, _ = load()
    print(len(vv.vals), "values")
