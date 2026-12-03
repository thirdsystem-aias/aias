#!/usr/bin/env python3
"""fill_sim_table_v1_26.py -- writes the section 5 table of the v1.26 draft from dryrun/power_v1_26.json (every number
in the table is read from that file). Replaces the block between the SIM markers (or the {{SIM_TABLE}} placeholder)."""
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
V125 = HERE.parent
DOC = HERE / "PRE_REGISTRATION_v1_26_DRAFT_r1.md"
POWER = V125 / "dryrun/power_v1_26.json"
LABEL = {"S1_no_wording_effect": "no wording effect", "S2_five_brand_truncation_only": "W1 cut to five, no other effect",
         "S3_moderate_wording_effect": "moderate wording effect (τ_w 0.75)",
         "S4_strong_wording_effect": "strong wording effect (τ_w 1.5)",
         "S5_large_drift_no_wording_effect": "large drift (τ_d 1.0), no wording effect"}


def pct(d, k):
    return f"{100 * d.get(k, 0):.0f}%"


def q(s, key):
    v = s.get(key)
    return f"{v['median']:.2f} ({v['p10']:.2f}–{v['p90']:.2f})" if v else "–"


def table(p):
    lines = ["<!-- SIM_TABLE_START -->",
             f"Results ({p['reps']} simulated collections per row; `power_v1_26.json` SHA-256 "
             f"`{hashlib.sha256(POWER.read_bytes()).hexdigest()[:16]}…`). ρ values: median (10th–90th percentile). "
             "Verdict shares (Table 5b, in percent): C/M/F/U = CONFIRMED / MARGINAL / FALSIFIED / UNDETERMINED; Overall C and F = the study verdict CONFIRMED and FALSIFIED.", "",
             "**Table 5a. Correlations.**", "",
             "| c | Scenario | ρ_T | ρ_W1 | ρ_W2 |", "|---|---|---|---|---|"]
    # r1: Table 5b cells without % signs and spaces, so the table fits the page width (it ran 38 pt wide in r0)
    f = lambda d: "/".join(f"{100 * d.get(k, 0):.0f}" for k in ("CONFIRMED", "MARGINAL", "FALSIFIED", "UNDETERMINED"))
    n = lambda d, k: f"{100 * d.get(k, 0):.0f}"
    for name, s in p["scenarios"].items():
        base = name.split("_", 1)[1]
        lines.append(f"| {s['sharpness_c']} | {LABEL[base]} | {q(s, 'rho_T')} | {q(s, 'rho_W1')} | {q(s, 'rho_W2')} |")
    lines += ["", "**Table 5b. Verdict shares.**", "",
              "| c | Scenario | H33_W1 | H33_W2 | Overall C | Overall F |", "|---|---|---|---|---|---|"]
    for name, s in p["scenarios"].items():
        base = name.split("_", 1)[1]
        v1, v2, vo = s["verdicts_H33_W1"], s["verdicts_H33_W2"], s["verdicts_overall"]
        lines.append(f"| {s['sharpness_c']} | {LABEL[base]} | {f(v1)} | {f(v2)} | {n(vo, 'CONFIRMED')} | "
                     f"{n(vo, 'FALSIFIED')} |")
    lines += ["", "Calibration check (first 20 collections of each row, W0 on N3, Paper A's H4 split): median split-half "
              "r " + ", ".join(f"{s['sharpness_c']}/{name.split('_', 2)[1]}: {s['half_r_W0']['median']:.2f}"
                               for name, s in p["scenarios"].items() if "half_r_W0" in s)
              + f" (Paper A's real r = {p['paper_a_real']['H4_r']:.3f}).", "",
              "Rated units per test (median over all rows): n_T "
              + f"{_med(p, 'n_T'):.0f}, n_W1 {_med(p, 'n_W1'):.0f}, n_W2 {_med(p, 'n_W2'):.0f} (n floor 30).",
              "<!-- SIM_TABLE_END -->"]
    return "\n".join(lines)


def _med(p, key):
    vals = sorted(s[key]["median"] for s in p["scenarios"].values() if key in s)
    return vals[len(vals) // 2]


def main():
    p = json.loads(POWER.read_text())
    text = DOC.read_text()
    block = table(p)
    if "{{SIM_TABLE}}" in text:
        text = text.replace("{{SIM_TABLE}}", block)
    else:
        text = re.sub(r"<!-- SIM_TABLE_START -->.*?<!-- SIM_TABLE_END -->", lambda m: block, text, flags=re.S)
    DOC.write_text(text)
    print(block)


if __name__ == "__main__":
    main()
