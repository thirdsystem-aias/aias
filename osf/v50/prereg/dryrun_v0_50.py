#!/usr/bin/env python3
"""Dry run of v0.50's primary pair on synthetic worlds (pre-registration DRAFT r1, s5). It replaces r0's normal
approximation as the planning table. SYNTHETIC DATA ONLY: no Google Trends value, snapshot, Stage 2 file or study
score is read; nothing here touches the network.

Worlds: review R10's shared-window model (R10 s7.2, `sim_shared_noise.py`): its k and q grid, its stratum sizes
(12, 22, 23, 24, 24; n = 105, Stage 1's primary count) and its tuned lam (so that rho(P, L) is about 0.416, Stage 1's
MC_Concurrent), extended with a planted effect on the lasting change and with an early-window level:
  b ~ N(0, 1)                       lasting log search level within the category
  P = lam*b + sqrt(1 - lam^2)*e     score tied to the lasting level, rounded to steps of 0.25 (ties)
  B = b + u0                        base window W(2026-11-07); u0 = passing movement, sampling and rounding
  Bq = b + um, corr(um, u0) = ar    early window W(2026-10-10) for S-EarlyLevel; ar = 0 and 0.3
  E = b + D + u1                    end window W(2027-01-30); D = tau*(g*e + sqrt(1 - g^2)*xi)
  Y = E - B, L = rank of B within the category
  sigma^2 = q*k^2/2, tau^2 = (1 - q)*k^2, g = rho_target / sqrt(1 - q): with a perfect level control (rank of b) the
  statistic is about rho_target, so the bias of each world is the mean of rho minus the mean of rho_perfect.
Each replicate scores the primary pair with the scorer's own run_pair (v0.43's run_stat and verdict on X and on -X
with one generator, [500041, replicate]) at 400 permutations and 400 resamples (R10's setting; the run uses
10,000), and reads it with the scorer's reading(), whose level-control clause uses rho under S-EarlyLevel (ar = 0).

  python3 dryrun_v0_50.py [--reps 300] [--grid-reps 1000] [--out dryrun_v0_50.json]
"""
import argparse
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "../../v43/scripts")))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "../scripts")))
import score_v0_43 as s43  # noqa: E402
import score_v0_50 as s50  # noqa: E402

SEED = 500091            # synthetic worlds of this dry run only
NS = [12, 22, 23, 24, 24]
SUBS = s50.SUBSTRATES
STEP = 0.25
LAM = {  # R10 sim_grid_out.txt, "lam" per (k, q)
    (0.2, 0.0): 0.452, (0.2, 0.1): 0.45, (0.2, 0.3): 0.451, (0.2, 0.5): 0.453, (0.2, 0.8): 0.455,
    (0.35, 0.0): 0.454, (0.35, 0.1): 0.451, (0.35, 0.3): 0.453, (0.35, 0.5): 0.457, (0.35, 0.8): 0.459,
    (0.5, 0.0): 0.447, (0.5, 0.1): 0.451, (0.5, 0.3): 0.456, (0.5, 0.5): 0.462, (0.5, 0.8): 0.473,
    (0.8, 0.0): 0.448, (0.8, 0.1): 0.458, (0.8, 0.3): 0.472, (0.8, 0.5): 0.479, (0.8, 0.8): 0.503}
RATE_WORLDS = [(0.35, 0.0), (0.35, 0.5), (0.35, 0.8), (0.5, 0.8), (0.8, 0.5), (0.8, 0.8)]  # R10's verdict rows
EFFECTS = [0.0, -0.1859935412130373, 0.25]


def draw(rng, k, q, lam, rho_t):
    sig, tau = np.sqrt(q * k * k / 2), np.sqrt((1 - q) * k * k)
    g = rho_t / np.sqrt(1 - q)
    rows = []
    for s, n in zip(SUBS, NS):
        b, e, xi = rng.standard_normal(n), rng.standard_normal(n), rng.standard_normal(n)
        u0, u1, w0, w3 = (sig * rng.standard_normal(n) for _ in range(4))
        P = np.round((lam * b + np.sqrt(1 - lam * lam) * e) / STEP) * STEP
        D = tau * (g * e + np.sqrt(1 - g * g) * xi)
        B, E = b + u0, b + D + u1
        Le0, Le3 = b + w0, b + 0.3 * u0 + np.sqrt(1 - 0.09) * w3
        for i in range(n):
            rows.append({"sub": s, "P": float(P[i]), "Y": float(E[i] - B[i]), "L": float(B[i]), "Le0": float(Le0[i]),
                         "Le3": float(Le3[i]), "Lb": float(b[i])})
    return rows


def rho_only(rows, z):
    strata = [{k: np.array([r[k] for r in rows if r["sub"] == s], float) for k in ("P", "Y", z)} for s in SUBS]
    return s43.rho_pw(strata, ("P", "Y", [z]))[0]


def tie_share(rows):
    t = p = 0
    for s in SUBS:
        x = [r["P"] for r in rows if r["sub"] == s]
        for i in range(len(x)):
            for j in range(i + 1, len(x)):
                p += 1
                t += x[i] == x[j]
    return t / p


def rates(reps, B):
    out = []
    for wi, (k, q) in enumerate(RATE_WORLDS):
        for ei, rho_t in enumerate(EFFECTS):
            rng = np.random.default_rng([SEED, wi, ei])
            cnt = {"lead": {}, "lag": {}, "reading": {}}
            m = {"rho": [], "rho_early_ar0": [], "rho_early_ar03": [], "rho_perfect": []}
            pair_conf = directional = lag_45 = nr = lead_cm = 0
            ties = []
            for rep in range(reps):
                rows = draw(rng, k, q, LAM[(k, q)], rho_t)
                if rep < 20:
                    ties.append(tie_share(rows))
                lead, lag = s50.run_pair(rows, "P", "Y", ["L"], 500041, rep, B, B, 60)
                e0, e3, pf = rho_only(rows, "Le0"), rho_only(rows, "Le3"), rho_only(rows, "Lb")
                rd = s50.reading(lead, lag, e0)
                cnt["lead"][lead["verdict"]] = cnt["lead"].get(lead["verdict"], 0) + 1
                cnt["lag"][lag["verdict"]] = cnt["lag"].get(lag["verdict"], 0) + 1
                cnt["reading"][rd["code"]] = cnt["reading"].get(rd["code"], 0) + 1
                pair_conf += lead["verdict"] == "CONFIRMED" or lag["verdict"] == "CONFIRMED"
                directional += rd["code"] in ("R1", "R2", "R3", "R4")
                lag_45 += lag["verdict"] == "CONFIRMED" and "REVERSED" in lead.get("labels", [])
                if lead["verdict"] in ("CONFIRMED", "MARGINAL"):
                    lead_cm += 1
                    nr += rd["not_robust_to_level_control"]
                for key, v in (("rho", lead["rho"]), ("rho_early_ar0", e0), ("rho_early_ar03", e3), ("rho_perfect", pf)):
                    m[key].append(v)
            pct = lambda c: {kk: round(100.0 * vv / reps, 1) for kk, vv in sorted(c.items())}
            out.append({"k": k, "q": q, "lam": LAM[(k, q)], "rho_target": rho_t, "reps": reps,
                        "lead_pct": pct(cnt["lead"]), "lag_pct": pct(cnt["lag"]), "reading_pct": pct(cnt["reading"]),
                        "pair_any_CONFIRMED_pct": round(100.0 * pair_conf / reps, 1),
                        "directional_sentence_pct": round(100.0 * directional / reps, 1),
                        "LAG_class_s4_5_pct": round(100.0 * lag_45 / reps, 1),
                        "lead_CONFIRMED_or_MARGINAL": lead_cm, "of_those_not_robust": nr,
                        "means": {kk: round(float(np.mean(vv)), 4) for kk, vv in m.items()},
                        "sd_rho": round(float(np.std(m["rho"])), 4),
                        "bias": round(float(np.mean(m["rho"]) - np.mean(m["rho_perfect"])), 4),
                        "tied_pair_share_P": round(float(np.mean(ties)), 4)})
            print(json.dumps(out[-1]), flush=True)
    return out


def grid(reps):
    out = []
    for wi, (k, q) in enumerate(sorted(LAM)):
        for ei, rho_t in enumerate(EFFECTS[:2]):
            rng = np.random.default_rng([SEED, 100 + wi, ei])
            m = {"rho": [], "rho_early_ar0": [], "rho_early_ar03": [], "rho_perfect": []}
            for _ in range(reps):
                rows = draw(rng, k, q, LAM[(k, q)], rho_t)
                for key, z in (("rho", "L"), ("rho_early_ar0", "Le0"), ("rho_early_ar03", "Le3"), ("rho_perfect", "Lb")):
                    m[key].append(rho_only(rows, z))
            out.append({"k": k, "q": q, "rho_target": rho_t, "reps": reps,
                        **{kk: round(float(np.mean(vv)), 4) for kk, vv in m.items()}})
            print(json.dumps(out[-1]), flush=True)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=300)
    ap.add_argument("--grid-reps", type=int, default=1000)
    ap.add_argument("--B", type=int, default=400)
    ap.add_argument("--out", default=os.path.join(HERE, "dryrun_v0_50.json"))
    a = ap.parse_args(argv)
    t0 = time.time()
    res = {"what": "v0.50 DRAFT r1 dry run on synthetic worlds (R10's model); no study data read",
           "seed": SEED, "strata": NS, "P_step": STEP, "B_perm": a.B, "B_boot": a.B, "reps": a.reps,
           "grid_reps": a.grid_reps, "numpy": np.__version__, "python": sys.version.split()[0]}
    res["rates"] = rates(a.reps, a.B)
    res["mean_grid"] = grid(a.grid_reps)
    res["seconds"] = round(time.time() - t0, 1)
    with open(a.out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", a.out, res["seconds"], "s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
