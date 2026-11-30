"""Phase 3 construct-validity final synthesis (roadmap PHASE S; panel milestone row 20, ~Fri 2027-04-02): rehearsal
SCAFFOLDING on SYNTHETIC inputs. No pre-registration, scorer, template or report exists for it (checked Mon 2026-11-30:
no branch, tag, file or commit names it; the roadmap SSOT lists it as a paper title only).

What it does:
  1. Runs v0.29's locked Campbell-Fiske synthesis scorer (osf/v29/scripts/score_v29.py, read with git show from ref
     v0.43, unchanged) on SYNTHETIC verdict files in v0.25's and v0.26's schemas: the 2 x 2 base works as-is.
  2. A STAND-IN generalisation, k released parts x 3 outside measures: convergent = later search interest (v0.43
     Stage 2 / the monthly snapshots #62), discriminant = one Mental Availability and one Physical Availability
     measure (#63; which measures is still [OPEN], STILL_NEEDS_aias_5_0.md D3). Each part x discriminant pair is scored
     by v0.29's own score() (thresholds unchanged: C2 |rho| < 0.20, alpha 0.05, C3 > 0). The overall rule below is a
     STAND-IN; a pre-registration has to fix it.
  3. Lists every input the real synthesis needs and whether it exists (path or tag only; no value is read).

  ~/aias/venv/bin/python rehearse_phase3_synthesis.py OUT_DIR [--parts P,C,Cov,G,S] [--seed 7]
"""
import argparse
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

AIAS = Path(__file__).resolve().parents[4]
NAMES = {"P": "Presence", "C": "Consistency", "Cov": "Coverage", "G": "Grounding", "S": "Sentiment"}
INPUTS = [  # (what, ref, path or None, note)
    ("v0.25 convergent (Google Trends)", "v0.36", "osf/v25/v25_verdicts.json", "published; only on branch v0.36"),
    ("v0.26 discriminant (Amazon BSR)", "v0.43", "osf/v26/v26_verdicts.json", "published"),
    ("v0.27 convergent (HubSpot)", "v0.43", "osf/v27/v0.27_verdicts.json", "published"),
    ("v0.28 discriminant (BRAND database)", "v0.43", "osf/v28/v28_verdicts.json", "published"),
    ("v0.29 Campbell-Fiske baseline", "v0.43", "osf/v29/data/v29_verdicts.json", "published"),
    ("#67 combined v0.27 + v0.28 paper", "origin/v0.27-28-combined", "papers/v0_27_28/v0_27_28_combined_validity_paper.md", "drafted"),
    ("v0.43 Stage 1 (predictive, past data)", "v0.43", "osf/v43/v43_stage1_verdicts.json", "scored"),
    ("v0.43 Stage 2 (prospective)", None, None, "pulls from Wed 2027-03-10, result not before Fri 3/12"),
    ("#62 monthly snapshots reading", None, None, "not pre-registered (STILL_NEEDS I8)"),
    ("#63 discriminant vs Mental and Physical Availability", None, None, "not pre-registered; measures [OPEN] (D3)"),
    ("AIAS 5.0 release outputs", None, None, "after the 5.0 data lock (~Sat 2027-03-13, proposed)"),
    ("Phase 3 synthesis pre-registration", None, None, "NOT DRAFTED"),
    ("Phase 3 synthesis scorer, paper template, report content", None, None, "NOT WRITTEN"),
]


def git(*a):
    return subprocess.run(["git", "-C", str(AIAS), *a], capture_output=True, text=True)


def load_v29(tmp):
    src = git("show", "v0.43:osf/v29/scripts/score_v29.py")
    p = tmp / "score_v29_locked_copy.py"
    p.write_text(src.stdout)
    spec = importlib.util.spec_from_file_location("score_v29", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m, p


def leg(rng, rho_mu, n):
    rho = float(np.clip(rng.normal(rho_mu, 0.08), -0.99, 0.99))
    t = rho * np.sqrt((n - 2) / max(1 - rho ** 2, 1e-9))
    from scipy.stats import t as tdist
    p = float(2 * tdist.sf(abs(t), n - 2))
    return {"rho": round(rho, 4), "p": p, "n": n}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out", type=Path)
    ap.add_argument("--parts", default="P,C,Cov,G,S")
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    out = a.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(a.seed)
    V29, v29_path = load_v29(out)
    # 1. the locked 2 x 2 scorer, unchanged, on SYNTHETIC files in v0.25's and v0.26's schemas
    conv, disc = leg(rng, 0.55, 112), leg(rng, 0.03, 112)
    f25, f26 = out / "SYNTHETIC_v25_schema.json", out / "SYNTHETIC_v26_schema.json"
    f25.write_text(json.dumps({"SYNTHETIC": True, "hypotheses": [{"hypothesis": "H_CV_Primary", "statistics": conv}]}))
    f26.write_text(json.dumps({"SYNTHETIC": True, "hypotheses": {"H_PV_Pooled": disc}}))
    r = subprocess.run([sys.executable, str(v29_path), "--v25", str(f25), "--v26", str(f26),
                        "--out", str(out / "SYNTHETIC_v29_out.json")], capture_output=True, text=True)
    base = {"exit": r.returncode, "stdout": r.stdout.strip().splitlines()}
    # 2. STAND-IN k x 3 generalisation, each cell scored by v0.29's own score()
    parts = a.parts.split(",")
    cells = {}
    for p in parts:
        c = leg(rng, {"P": 0.45, "C": 0.30, "Cov": 0.25, "G": 0.20, "S": 0.15}[p], 112)
        for m, mu in (("MA", 0.10), ("PA", 0.05)):
            d = leg(rng, mu, 112)
            res = V29.score({**c, "source": "SYNTHETIC"}, {**d, "source": "SYNTHETIC"})
            cells[f"{NAMES[p]} x {m}"] = {"convergent": c, "discriminant": d, "verdict": res["verdict"],
                                          "C3": res["C3_campbell_fiske_gap"]["value"]}
    words = {v["verdict"] for v in cells.values()}
    overall = "FALSIFIED" if "FALSIFIED" in words else "CONFIRMED" if words == {"CONFIRMED"} else "PARTIAL"
    have = []
    for what, ref, path, note in INPUTS:
        ok = None
        if ref and path:
            ok = git("cat-file", "-e", f"{ref}:{path}").returncode == 0
        have.append({"input": what, "ref": ref, "path": path, "exists": ok, "note": note})
    rec = {"SYNTHETIC": True, "note": "SYNTHETIC rehearsal scaffolding for the Phase 3 final synthesis; NOT results; "
           "the k x 3 rule is a STAND-IN", "v29_locked_scorer_on_synthetic": base, "parts": [NAMES[p] for p in parts],
           "mtmm_cells": cells, "overall_STANDIN": overall, "inputs": have}
    (out / "phase3_rehearsal.json").write_text(json.dumps(rec, indent=1))
    print(json.dumps({"base": base, "overall_STANDIN": overall,
                      "cells": {k: v["verdict"] for k, v in cells.items()},
                      "inputs": [(h["input"], h["exists"], h["note"]) for h in have]}, indent=1))


if __name__ == "__main__":
    main()
