"""v0.49 DRAFT r1: false-positive rate and power of the discriminant verdict rules at the planned n.

SYNTHETIC DATA ONLY. No v0.40 answer file, no registry file and no survey file is read. The one real-data
anchor is a number the R13 review published: inter-provider alpha_P about 0.92 to 0.94 on 35 units, which
corresponds to a mean inter-provider rank correlation of about 0.80 (loading^2 = 0.80 below).

Model: per category, a latent Presence score z_P and a latent outside-measure score z_X with true correlation tau.
Provider m sees sqrt(0.8) z_P + sqrt(0.2) e_m. The outside measure is sqrt(r_x) z_X + sqrt(1 - r_x) e_x.
r_x = 1.00 stands for PA (a count), 0.95 and 0.85 for MA1 (respondent-split reliability, and the lower
CEP-split reliability that r1 adds). tau is the quantity the rule is trying to estimate (the corrected correlation).
The respondent sampling of MA1 is not simulated beyond r_x (the bootstrap holds r_x at its point value), so
the intervals here are, if anything, a little narrow.

Usage: nice -n 10 python3 simulate_v49_rules.py [reps] [B] [r2] > simulate_v49_rules_out.txt (r1 designs) or simulate_v49_rules_r2_out.txt (r2 design)
"""
import sys
import time
import numpy as np

import v49_rules as R

REPS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
B = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
SEED = 490400
LAM = 0.8
TAUS = [0.3, 0.5, 0.7, 0.8, 0.9, 1.0]
DESIGNS = {  # strata sizes
    "n=35 (10 airlines + 25 banks; primary MA reading)": [10, 25],
    "n=28 (10 airlines + 18 branch banks; primary PA reading)": [10, 18],
    "n=70 (two added categories of 17 and 18 units)": [10, 25, 17, 18],
}
RX = {"n=35 (10 airlines + 25 banks; primary MA reading)": [0.95, 0.85, 1.00],
      "n=28 (10 airlines + 18 branch banks; primary PA reading)": [1.00, 0.95],
      "n=70 (two added categories of 17 and 18 units)": [0.95]}


if len(sys.argv) > 3 and sys.argv[3] == "r2":   # r2: MA2 (BRAND norms) is the only human measure, 23 covered units
    DESIGNS = {"n=23 (6 airlines + 17 banks; BRAND familiarity or d-prime)": [6, 17]}
    RX = {"n=23 (6 airlines + 17 banks; BRAND familiarity or d-prime)": [0.95, 0.85, 0.75]}


def make(rng, sizes, tau, r_x):
    cat = np.concatenate([[i] * s for i, s in enumerate(sizes)])
    n = len(cat)
    zp = rng.standard_normal(n)
    zx = tau * zp + np.sqrt(1 - tau ** 2) * rng.standard_normal(n)
    pm = np.sqrt(LAM) * zp[:, None] + np.sqrt(1 - LAM) * rng.standard_normal((n, 3))
    x = np.sqrt(r_x) * zx + np.sqrt(1 - r_x) * rng.standard_normal(n) if r_x < 1 else zx
    return pm, x, cat


def one(rng, sizes, tau, r_x):
    pm, x, cat = make(rng, sizes, tau, r_x)
    boot = R.bootstrap(pm, x, cat, r_x, B, rng)
    v1, _ = R.verdict_disc(pm, x, cat, r_x, boot)
    v0, _ = R.verdict_disc_r0(pm, x, cat, r_x, boot)
    return v1, v0


def main():
    rng = np.random.default_rng(SEED)
    t0 = time.time()
    print(f"v0.49 r1 rule simulation. SYNTHETIC. reps={REPS} per cell, B={B} resamples, seed={SEED}, loading^2={LAM}")
    print("Share of replicates ending in each verdict. tau = true corrected correlation of Presence with the outside measure.")
    print("Monte Carlo SE of a share is at most %.3f.\n" % (0.5 / np.sqrt(REPS)))
    for name, sizes in DESIGNS.items():
        for r_x in RX[name]:
            print(f"== {name}; r_x = {r_x:.2f}")
            print("  tau | r1: CONF  MARG  FALS  UNDET | r0: CONF  MARG  FALS  UNDET")
            for tau in TAUS:
                c1, c0 = {}, {}
                for _ in range(REPS):
                    v1, v0 = one(rng, sizes, tau, r_x)
                    c1[v1] = c1.get(v1, 0) + 1
                    c0[v0] = c0.get(v0, 0) + 1
                f = lambda c: "  ".join(f"{c.get(k, 0) / REPS:4.2f}" for k in ("CONFIRMED", "MARGINAL", "FALSIFIED", "UNDETERMINED"))
                print(f" {tau:4.2f} |     {f(c1)}  |     {f(c0)}", flush=True)
            print()
    print(f"elapsed {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
