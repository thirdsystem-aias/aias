"""v1.29 (proposed) precision check for the primary H32b_Parallel. DRAFT r0.

A simple bivariate model, not the parametric bootstrap of Paper A's answers that
v1.26 section 5 ran (that simulation is an open item before r1). It asks: with
Paper A's rated-unit counts per category, how often does the locked verdict rule
of H32b_Parallel return each verdict when the true within-category Spearman
correlation between Cov* on Paper A's set (P0) and Cov* on a parallel set (P1)
is a given value?

Scenarios (true Spearman correlation, within category):
  0.300  the FALSIFIED band's edge
  0.459  v1.19 H32_SetSampling's median Spearman-Brown reliability of a 14-situation
         set (rel_median 0.4591821, v119_verdicts.json SHA-256 bf363060...), the
         expected parallel-forms correlation if the parallel set samples the same
         situation universe as Paper A's set (classical test theory: the correlation of
         two parallel forms equals their reliability)
  0.550
  0.646  Spearman-Brown value of Paper A's own H4 split (r 0.4767; 2r/(1+r) = 0.6457)
  0.750
Category sizes: Paper A's rated units per category (v0.19 11, v0.20 7, v0.21 12,
v0.22 8, v0.23 13; n 51; v112_unit_table.csv) and a smaller case (10, 6, 11, 7, 11;
n 45) for units rated in both arms.
Latent normal correlation r = 2 sin(pi * rho_s / 6) gives population Spearman rho_s.
Statistic: rho_w, within-category average ranks centred on the category mean rank,
Pearson over the pooled units (Paper A section 2.5). One-sided permutation p with
the second variable permuted within category (499 draws here; 10,000 in the study).
Verdict (draft section 4.2): CONFIRMED iff rho_w >= 0.50 and p < 0.05; FALSIFIED iff
rho_w < 0.30 or p >= 0.05; MARGINAL otherwise.

Usage: python3 precision_v1_29.py <out.json>   (needs numpy; seed 129300)
"""
import json
import math
import sys

import numpy as np

SEED = 129300
N_SIM = 1000
N_PERM = 499
SIZES = {"n51": [11, 7, 12, 8, 13], "n45": [10, 6, 11, 7, 11]}
TARGETS = [0.300, 0.459, 0.550, 0.646, 0.750]
EXTRA_SEED = 129301
EXTRA_TARGETS = [0.000, 0.400, 0.429, 0.500]


def centred_ranks(v):
    order = np.argsort(np.argsort(v, kind="stable"), kind="stable").astype(float) + 1.0
    return order - order.mean()


def one_world(rng, sizes, r_latent):
    """One simulated collection: returns (rho_w, one-sided permutation p)."""
    cov = np.array([[1.0, r_latent], [r_latent, 1.0]])
    rx_all, ry_all, blocks, start = [], [], [], 0
    for m in sizes:
        xy = rng.multivariate_normal([0.0, 0.0], cov, size=m)
        rx_all.append(centred_ranks(xy[:, 0]))
        ry_all.append(centred_ranks(xy[:, 1]))
        blocks.append((start, m))
        start += m
    rx = np.concatenate(rx_all)
    ry = np.concatenate(ry_all)
    denom = math.sqrt(float(rx @ rx) * float(ry @ ry))
    rho = float(rx @ ry) / denom
    idx = np.empty((N_PERM, start), dtype=int)
    for s, m in blocks:
        idx[:, s:s + m] = s + np.argsort(rng.random((N_PERM, m)), axis=1)
    perm = (ry[idx] @ rx) / denom
    p = (1 + int(np.sum(perm >= rho - 1e-12))) / (N_PERM + 1)
    return rho, p


def verdict(rho, p):
    if rho >= 0.50 and p < 0.05:
        return "CONFIRMED"
    if rho < 0.30 or p >= 0.05:
        return "FALSIFIED"
    return "MARGINAL"


def main(out_path):
    rng = np.random.default_rng(SEED)
    rows = []
    for size_name, sizes in SIZES.items():
        for rho_s in TARGETS:
            r_lat = 2.0 * math.sin(math.pi * rho_s / 6.0)
            rhos, counts = [], {"CONFIRMED": 0, "MARGINAL": 0, "FALSIFIED": 0}
            for _ in range(N_SIM):
                rho, p = one_world(rng, sizes, r_lat)
                rhos.append(rho)
                counts[verdict(rho, p)] += 1
            q = np.percentile(rhos, [10, 50, 90])
            rows.append({"sizes": size_name, "n": sum(sizes), "true_spearman": rho_s,
                         "latent_r": round(r_lat, 4),
                         "rho_w_p10_median_p90": [round(float(x), 3) for x in q],
                         "share_pct": {k: round(100.0 * v / N_SIM, 1) for k, v in counts.items()}})
            print(size_name, rho_s, rows[-1]["rho_w_p10_median_p90"], rows[-1]["share_pct"])
    # r1 (review R25, S4 and S5): extra rows on their own seed, so the r0 rows above stay byte-identical. 0.429 is
    # v1.19's rel_median under the S-Q coding sensitivity (v119_verdicts_SQ.json); 0.000, 0.400 and 0.500 bracket it.
    rng2 = np.random.default_rng(EXTRA_SEED)
    extra = []
    for rho_s in EXTRA_TARGETS:
        sizes = SIZES["n51"]
        r_lat = 2.0 * math.sin(math.pi * rho_s / 6.0)
        rhos, counts = [], {"CONFIRMED": 0, "MARGINAL": 0, "FALSIFIED": 0}
        for _ in range(N_SIM):
            rho, p = one_world(rng2, sizes, r_lat)
            rhos.append(rho)
            counts[verdict(rho, p)] += 1
        q = np.percentile(rhos, [10, 50, 90])
        extra.append({"sizes": "n51", "n": sum(sizes), "true_spearman": rho_s, "latent_r": round(r_lat, 4),
                      "rho_w_p10_median_p90": [round(float(x), 3) for x in q],
                      "share_pct": {k: round(100.0 * v / N_SIM, 1) for k, v in counts.items()}})
        print("n51 extra", rho_s, extra[-1]["rho_w_p10_median_p90"], extra[-1]["share_pct"])
    out = {"phase": "v1.29 (proposed)", "draft": "r1", "label": "ESTIMATE (bivariate-normal model, not Paper A's answers)",
           "seed": SEED, "n_sim": N_SIM, "n_perm": N_PERM, "sizes": SIZES, "rows": rows,
           "extra_seed": EXTRA_SEED, "rows_r1_extra": extra}
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1)
        fh.write("\n")


if __name__ == "__main__":
    main(sys.argv[1])
