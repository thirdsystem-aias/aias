#!/usr/bin/env python3
"""Check, on synthetic data only, that v0.50's lag rule equals v0.43's locked rule applied to -X.

Draft section 2 computes `H62_Lag` as v0.43's `run_stat` and `verdict` on X' = -X with the same
seed. This script verifies, with v0.43's own functions imported unchanged from
osf/v43/scripts/score_v0_43.py, that for the same seed:
  (1) rho(-X) = -rho(X);
  (2) the one-sided p of -X equals the lower-tail permutation p of X on the same draws,
      (1 + #{rho_perm <= rho_obs + 1e-12}) / (B + 1);
  (3) the 90% and 95% bootstrap intervals of -X are those of X mirrored;
  (4) v0.43's verdict on -X equals the lag rule of draft section 2 evaluated on X's statistics.
Synthetic worlds only (planted positive, null and negative associations, with ties); no study data
are read. Seed 500090 generates the worlds; 500041 is the test seed, as for the primary pair.

Usage (from the repository root): python3 osf/v50/prereg/check_lag_identity_v0_50.py [--json OUT]
"""
import argparse
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "v43", "scripts"))
import score_v0_43 as s43  # noqa: E402

SIZES = {"v0.19": 16, "v0.20": 24, "v0.21": 24, "v0.22": 24, "v0.23": 24}
EPS = 1e-12


def world(rng, beta):
    rows = []
    for sub, n in SIZES.items():
        level = rng.normal(size=n)
        x = 0.5 * level + rng.normal(size=n)
        y = beta * x - 0.3 * level + rng.normal(size=n)
        x = np.round(x, 1)  # creates ties, as Presence scores have
        for i in range(n):
            rows.append({"sub": sub, "X": float(x[i]), "negX": float(-x[i]), "Y": float(y[i]),
                         "L": float(level[i])})
    return rows


def lag_rule(rho, p_neg, p_two, ci90_lo, n, min_n=60):
    if n < min_n:
        return "UNDETERMINED", []
    if rho <= -0.15 and p_neg < 0.05:
        v = "CONFIRMED"
    elif ci90_lo > -0.10:
        v = "FALSIFIED"
    elif rho < 0 and p_neg < 0.10:
        v = "MARGINAL"
    else:
        v = "UNDETERMINED"
    return v, (["REVERSED"] if (rho > 0 and p_two < 0.05) else [])


def lead_side(rows, seed, B):
    """Replicates run_stat for X and also returns the permutation draws."""
    spec = ("X", "Y", ["L"])
    strata = []
    for s in SIZES:
        rs = [r for r in rows if r["sub"] == s]
        strata.append({k: np.array([r[k] for r in rs], float) for k in ("X", "Y", "L")})
    rng = np.random.default_rng(seed)
    rho, ry, rx = s43.rho_pw(strata, spec)
    p1, p2, rp = s43.perm_p(ry, rx, rho, B, rng)
    br = s43.boot_rhos(strata, [spec], B, rng)[0]
    ok = br[~np.isnan(br)]
    ci90 = [float(np.percentile(ok, 5)), float(np.percentile(ok, 95))]
    ci95 = [float(np.percentile(ok, 2.5)), float(np.percentile(ok, 97.5))]
    p_neg = float((1 + np.sum(rp <= rho + EPS)) / (B + 1))
    return {"rho": rho, "p_one": p1, "p_two": p2, "p_neg": p_neg, "ci90": ci90, "ci95": ci95}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=None)
    ap.add_argument("--B", type=int, default=10000)
    a = ap.parse_args()
    gen = np.random.default_rng(500090)
    out, ok_all = [], True
    for beta in (0.45, 0.25, 0.0, -0.25, -0.45):
        rows = world(gen, beta)
        lead = lead_side(rows, 500041, a.B)
        neg = s43.run_stat(rows, ("negX", "Y", ["L"]), 500041, a.B, a.B)
        v_neg = s43.verdict(neg["rho"], neg["p_one"], neg["p_two"], neg["ci90"][1], neg["n"], 60)
        v_lag = lag_rule(lead["rho"], lead["p_neg"], lead["p_two"], lead["ci90"][0], len(rows))
        checks = {
            "rho_mirror": abs(neg["rho"] + lead["rho"]) < 1e-12,
            "p_neg_equal": abs(neg["p_one"] - lead["p_neg"]) < 1e-15,
            "p_two_equal": abs(neg["p_two"] - lead["p_two"]) < 1e-15,
            "ci90_mirror": max(abs(neg["ci90"][0] + lead["ci90"][1]),
                               abs(neg["ci90"][1] + lead["ci90"][0])) < 1e-12,
            "ci95_mirror": max(abs(neg["ci95"][0] + lead["ci95"][1]),
                               abs(neg["ci95"][1] + lead["ci95"][0])) < 1e-12,
            "verdict_equal": (v_neg["verdict"], v_neg["labels"]) == (v_lag[0], v_lag[1]),
        }
        ok_all &= all(checks.values())
        out.append({"beta_planted": beta, "n": len(rows), "rho_X": lead["rho"],
                    "lag_verdict_by_rule": v_lag[0], "lag_labels_by_rule": v_lag[1],
                    "v043_verdict_on_negX": v_neg["verdict"], "v043_labels_on_negX": v_neg["labels"],
                    "checks": checks})
        print(f"beta {beta:+.2f}  rho(X) {lead['rho']:+.4f}  lag rule {v_lag[0]} {v_lag[1]}  "
              f"v0.43 on -X {v_neg['verdict']} {v_neg['labels']}  all checks {all(checks.values())}")
    print("ALL PASS" if ok_all else "FAIL")
    if a.json:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump({"B": a.B, "worlds": out, "all_pass": ok_all}, fh, indent=1)
            fh.write("\n")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
