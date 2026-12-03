#!/usr/bin/env python3
"""Approximate operating characteristics of the v0.50 verdict rules (pre-registration DRAFT r0).

Planning arithmetic only. No data file is read and no statistic of any study is computed here.

Approximation (Fisher z, normal) for the pooled within-substrate partial Spearman correlation of
v0.43 s2.1:
    z_hat ~ Normal(atanh(rho_true), se^2),   se = sqrt(1.06 / (n - 3 - S - k)),
with S = 5 substrates and k = the number of controls. For k = 1 this is the v1.27 draft r0
formula sqrt(1.06 / (n - 9)) (its section 4), whose arithmetic review R17 (Dec 3) checked against
v0.43 s2.1's power sentence. The permutation p and the bootstrap percentile interval are both
approximated by the same normal:
    one-sided p+ < a              <=>  z_hat > Phi^-1(1 - a) * se
    upper end of the 90% interval  =   tanh(z_hat + Phi^-1(0.95) * se)
Verdict rule of v0.43 s2.1 (the lead direction, used unchanged):
    CONFIRMED     rho_hat >= 0.15 and p+ < 0.05
    FALSIFIED     upper end of the 90% interval < 0.10
    MARGINAL      rho_hat > 0 and p+ < 0.10, and neither of the above
    UNDETERMINED  otherwise
The lag direction is the same rule applied to -X (section 3.2 of the draft), so its probabilities
at rho are the lead probabilities at -rho. REVERSED: rho_hat < 0 with two-sided p < 0.05.

The scorer's dry run on synthetic worlds replaces this table before the lock (draft section 14).

Usage: python3 power_v0_50.py [--json OUT.json]
"""
import argparse
import json
import math

S = 5
Z95 = 1.6448536269514722  # Phi^-1(0.95)
Z90 = 1.2815515655446004  # Phi^-1(0.90)
Z975 = 1.959963984540054  # Phi^-1(0.975)

# True values examined. The two Stage 1 values are observed v0.43 Stage 1 statistics
# (v43_stage1_run_log.md at 3ed9e1d), used only as "if that value held here" scenarios.
RHOS = [0.25, 0.20, 0.15, 0.10, 0.05, 0.0, -0.05, -0.10, -0.15, -0.1859935412130373,
        -0.21859000139715726, -0.25]
RHO_LABELS = {-0.1859935412130373: "Stage 1 H_Pred_Presence observed",
              -0.21859000139715726: "Stage 1 H_Pred_Presence_Momentum observed"}


def Phi(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def se(n, k):
    return math.sqrt(1.06 / (n - 3 - S - k))


def lead_probs(rho, n, k):
    """P(CONFIRMED), P(MARGINAL), P(FALSIFIED), P(UNDETERMINED), P(REVERSED) for the lead rule."""
    s = se(n, k)
    mu = math.atanh(rho)

    def above(a):  # P(z_hat > a)
        return 1.0 - Phi((a - mu) / s)

    zc = max(math.atanh(0.15), Z95 * s)   # CONFIRMED: z_hat >= zc
    zf = math.atanh(0.10) - Z95 * s       # FALSIFIED: z_hat < zf
    zm = max(0.0, Z90 * s)                # MARGINAL needs z_hat > zm
    p_c = above(zc)
    p_f = 1.0 - above(zf)
    lo = max(zm, zf)
    p_m = max(0.0, above(lo) - above(zc)) if lo < zc else 0.0
    p_u = max(0.0, 1.0 - p_c - p_f - p_m)
    p_rev = 1.0 - above(-Z975 * s)
    return {"CONFIRMED": p_c, "MARGINAL": p_m, "FALSIFIED": p_f, "UNDETERMINED": p_u,
            "REVERSED_label": p_rev, "se_z": s}


def verdict_at(z, s):
    """Lead-rule verdict for an observed z_hat under the normal approximation."""
    if z >= max(math.atanh(0.15), Z95 * s):
        return "C"
    if z + Z95 * s < math.atanh(0.10):
        return "F"
    if z > 0 and z > Z90 * s:
        return "M"
    return "U"


READING = {("C", "F"): "R1", ("C", "U"): "R1", ("M", "F"): "R2", ("M", "U"): "R2",
           ("F", "C"): "R3", ("U", "C"): "R3", ("F", "M"): "R4", ("U", "M"): "R4",
           ("F", "F"): "R5", ("F", "U"): "R6", ("U", "F"): "R7", ("U", "U"): "R8"}


def reading_probs(rho, n, k, grid=40001):
    """Probabilities of the readings R1 to R8 of draft section 4.2 (lead verdict at z_hat, lag
    verdict at -z_hat), integrating the normal density of z_hat on a fine grid."""
    s = se(n, k)
    mu = math.atanh(rho)
    lo, hi = mu - 8 * s, mu + 8 * s
    step = (hi - lo) / (grid - 1)
    acc, tot = {}, 0.0
    for i in range(grid):
        z = lo + i * step
        w = math.exp(-0.5 * ((z - mu) / s) ** 2)
        key = READING.get((verdict_at(z, s), verdict_at(-z, s)), "impossible")
        acc[key] = acc.get(key, 0.0) + w
        tot += w
    return {k2: v / tot for k2, v in sorted(acc.items())}


def mde80(n, k):
    """Smallest true rho with P(CONFIRMED) >= 0.80 under the lead rule (bisection)."""
    a, b = 0.0, 0.9
    for _ in range(80):
        m = (a + b) / 2.0
        if lead_probs(m, n, k)["CONFIRMED"] >= 0.80:
            b = m
        else:
            a = m
    return b


SCENARIOS = [
    # (name, n, k, note)
    ("Presence pair, all 112 units defined", 112, 1, "upper bound"),
    ("Presence pair, n = 105", 105, 1, "planning n: Stage 1's defined count (7 of 112 undefined)"),
    ("Presence pair, n = 95", 95, 1, "lower planning n"),
    ("Presence pair, n = 80", 80, 1, "after a partial pull loss"),
    ("Presence pair, n = 60", 60, 1, "the minimum n"),
    ("Momentum pair, n = 103", 103, 2, "Stage 1's momentum n"),
    ("Consistency C* (70 rated)", 70, 2, "rated count at t4 (v112_unit_table C_star_comparator)"),
    ("Consistency C* (66)", 66, 2, "70 x 105/112 rounded up: Stage 1's loss rate assumed"),
    ("Coverage Cov* (51 rated)", 51, 2, "rated count at t4 (v1.12, AIAS 3.0)"),
    ("Coverage Cov* (48)", 48, 2, "51 x 105/112 rounded up: Stage 1's loss rate assumed"),
    ("Grounding G* (42 rated)", 42, 2, "rated count at t4 (v1.13)"),
    ("Grounding G* (40)", 40, 2, "42 x 105/112 rounded up: Stage 1's loss rate assumed"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=None)
    args = ap.parse_args()
    out = {"method": "Fisher-z normal approximation; see module docstring",
           "S": S, "scenarios": []}
    for name, n, k, note in SCENARIOS:
        rows = []
        for r in RHOS:
            lp = lead_probs(r, n, k)
            lg = lead_probs(-r, n, k)
            rows.append({"rho_true": r, "label": RHO_LABELS.get(r),
                         "readings": {kk: round(v, 4) for kk, v in reading_probs(r, n, k).items()},
                         "lead": {kk: round(v, 4) for kk, v in lp.items()},
                         "lag": {"CONFIRMED": round(lg["CONFIRMED"], 4),
                                 "MARGINAL": round(lg["MARGINAL"], 4),
                                 "FALSIFIED": round(lg["FALSIFIED"], 4),
                                 "UNDETERMINED": round(lg["UNDETERMINED"], 4)}})
        out["scenarios"].append({"name": name, "n": n, "k": k, "note": note,
                                 "se_z": round(se(n, k), 4),
                                 "confirm_threshold_rho": round(max(0.15, math.tanh(Z95 * se(n, k))), 4),
                                 "falsify_threshold_rho": round(math.tanh(math.atanh(0.10) - Z95 * se(n, k)), 4),
                                 "mde80_lead": round(mde80(n, k), 3),
                                 "rows": rows})
    for sc in out["scenarios"]:
        print(f"\n{sc['name']}  (n {sc['n']}, k {sc['k']}; {sc['note']})  se_z {sc['se_z']}; "
              f"CONFIRMED needs rho_hat >= {sc['confirm_threshold_rho']}; lead FALSIFIED needs "
              f"rho_hat < {sc['falsify_threshold_rho']}; 80% power (lead CONFIRMED) at rho {sc['mde80_lead']}")
        print("  rho_true | lead C/M/F/U (%) | REVERSED (%) | lag C/M/F/U (%)")
        for row in sc["rows"]:
            ld, lg = row["lead"], row["lag"]
            lab = f"  [{row['label']}]" if row["label"] else ""
            rd = " ".join(f"{kk} {100*v:.0f}" for kk, v in row["readings"].items())
            print(f"  {row['rho_true']:+.3f} | {100*ld['CONFIRMED']:.0f}/{100*ld['MARGINAL']:.0f}/"
                  f"{100*ld['FALSIFIED']:.0f}/{100*ld['UNDETERMINED']:.0f} | {100*ld['REVERSED_label']:.0f} | "
                  f"{100*lg['CONFIRMED']:.0f}/{100*lg['MARGINAL']:.0f}/{100*lg['FALSIFIED']:.0f}/"
                  f"{100*lg['UNDETERMINED']:.0f} | readings: {rd}{lab}")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(out, fh, indent=1)
            fh.write("\n")


if __name__ == "__main__":
    main()
