#!/usr/bin/env python3
"""Dry run of v0.50's primary pair under both answers to choice 14 (pre-registration DRAFT r2, s5), at 1,000
synthetic studies a world. SYNTHETIC DATA ONLY: no Google Trends value, snapshot, Stage 2 file or study score is
read; nothing here touches the network. The worlds are r1's (`dryrun_v0_50.py`: R10's model, its k and q rows,
its lam, stratum sizes 12, 22, 23, 24, 24, P rounded to steps of 0.25), drawn from the same streams.

Every study is scored in three forms, each with one generator [500041, study] for both directions:
  base        rho_pw(P, Y | level over B)               r1's primary; under choice 14 (i) the bridge pair
  early       rho_pw(P, Y | level over W(2026-10-10))   choice 14 (i): the primary (passing movements of the
                                                        two windows unrelated, ar = 0)
  early_ar03  the same with the passing movements correlated at 0.3
Both directions come from one set of draws: v0.43's rho_pw, perm_p and boot_rhos in run_stat's order and its
verdict rule, the lag verdict from the same draws by the identity of s2 (lower-tail p, mirrored interval).
Studies 0 to 299 of each world reproduce the base-form counts of dryrun_v0_50.json, which were scored with the
scorer's run_pair; the check runs after study 299 of every world and a mismatch stops the run.

  python3 dryrun_v0_50_r2.py [--reps 1000] [--B 400] [--out dryrun_v0_50_r2.json]
"""
import argparse
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dryrun_v0_50 as d1  # noqa: E402  (worlds, streams, R10's lam; imports v0.43's and v0.50's scorers)

s43, s50 = d1.s43, d1.s50
FORMS = (("base", "L"), ("early", "Le0"), ("early_ar03", "Le3"))


def fast_pair(rows, z, seed, i, B, min_n=60):
    need = ["P", "Y", z]
    strata = [{k: np.array([r[k] for r in rows if r["sub"] == s], float) for k in need} for s in d1.SUBS]
    n = len(rows)
    rng = np.random.default_rng([seed, i])
    spec = ("P", "Y", [z])
    rho, ry, rx = s43.rho_pw(strata, spec)
    p1, p2, rp = s43.perm_p(ry, rx, rho, B, rng)
    br = s43.boot_rhos(strata, [spec], B, rng)[0]
    ok = br[~np.isnan(br)]
    lo, hi = float(np.percentile(ok, 5)), float(np.percentile(ok, 95))
    lead = s43.verdict(rho, p1, p2, hi, n, min_n)
    p_low = float((1 + np.sum(rp <= rho + s43.EPS)) / (B + 1))
    lag = s43.verdict(-rho, p_low, p2, -lo, n, min_n)
    return rho, lead, lag


def bump(c, k):
    c[k] = c.get(k, 0) + 1


def pct(c, n):
    return {k: round(100.0 * v / n, 1) for k, v in sorted(c.items())}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=1000)
    ap.add_argument("--B", type=int, default=400)
    ap.add_argument("--out", default=os.path.join(HERE, "dryrun_v0_50_r2.json"))
    a = ap.parse_args(argv)
    r1 = json.load(open(os.path.join(HERE, "dryrun_v0_50.json"), encoding="utf-8"))["rates"]
    t0 = time.time()
    out = []
    for wi, (k, q) in enumerate(d1.RATE_WORLDS):
        for ei, rho_t in enumerate(d1.EFFECTS):
            rng = np.random.default_rng([d1.SEED, wi, ei])
            F = {f: {"lead": {}, "lag": {}, "reading": {}, "pair_conf": 0, "directional": 0, "lag_class": 0,
                     "rho": []} for f, _ in FORMS}
            clause_nr = clause_two = lead_cm = 0
            perfect = []
            check300 = None
            for rep in range(a.reps):
                rows = d1.draw(rng, k, q, d1.LAM[(k, q)], rho_t)
                res = {f: fast_pair(rows, z, 500041, rep, a.B) for f, z in FORMS}
                perfect.append(d1.rho_only(rows, "Lb"))
                for f, (rho, lead, lag) in res.items():
                    code = s50.READ[(lead["verdict"], lag["verdict"])]
                    G = F[f]
                    bump(G["lead"], lead["verdict"]), bump(G["lag"], lag["verdict"]), bump(G["reading"], code)
                    G["pair_conf"] += "CONFIRMED" in (lead["verdict"], lag["verdict"])
                    G["directional"] += code in ("R1", "R2", "R3", "R4")
                    G["lag_class"] += lag["verdict"] == "CONFIRMED" and "REVERSED" in lead["labels"]
                    G["rho"].append(rho)
                b_rho, b_lead, b_lag = res["base"]
                e_rho, e_lead, e_lag = res["early"]
                b_code = s50.READ[(b_lead["verdict"], b_lag["verdict"])]
                if b_lead["verdict"] in ("CONFIRMED", "MARGINAL"):
                    lead_cm += 1
                    clause_nr += e_rho < 0.10
                clause_two += b_code in ("R6", "R7", "R8") and e_lag["verdict"] == "CONFIRMED"
                if rep == 299:
                    want = r1[wi * len(d1.EFFECTS) + ei]
                    got = {"lead_pct": pct(F["base"]["lead"], 300), "lag_pct": pct(F["base"]["lag"], 300),
                           "reading_pct": pct(F["base"]["reading"], 300)}
                    check300 = all(got[x] == want[x] for x in got) and abs(want["rho_target"] - rho_t) < 1e-12
                    if not check300:
                        raise SystemExit(f"world {k},{q},{rho_t}: studies 0-299 don't reproduce r1: {got} vs "
                                         f"{ {x: want[x] for x in got} }")
            n = a.reps
            row = {"k": k, "q": q, "lam": d1.LAM[(k, q)], "rho_target": rho_t, "reps": n,
                   "reproduces_r1_first_300": check300, "mean_rho_perfect": round(float(np.mean(perfect)), 4),
                   "base_lead_CM": lead_cm, "base_lead_CM_not_robust": clause_nr,
                   "base_R6_R7_R8_with_early_lag_CONFIRMED": clause_two, "forms": {}}
            for f, _ in FORMS:
                G = F[f]
                row["forms"][f] = {"lead_pct": pct(G["lead"], n), "lag_pct": pct(G["lag"], n),
                                   "reading_pct": pct(G["reading"], n),
                                   "pair_any_CONFIRMED_pct": round(100.0 * G["pair_conf"] / n, 1),
                                   "directional_sentence_pct": round(100.0 * G["directional"] / n, 1),
                                   "LAG_class_pct": round(100.0 * G["lag_class"] / n, 1),
                                   "mean_rho": round(float(np.mean(G["rho"])), 4),
                                   "sd_rho": round(float(np.std(G["rho"])), 4)}
            out.append(row)
            print(json.dumps(row), flush=True)
    res = {"what": "v0.50 DRAFT r2 dry run, both answers to choice 14, on synthetic worlds (R10's model); no study "
                   "data read", "seed_worlds": d1.SEED, "generator_tests": "[500041, study]", "strata": d1.NS,
           "P_step": d1.STEP, "B_perm": a.B, "B_boot": a.B, "reps": a.reps, "numpy": np.__version__,
           "python": sys.version.split()[0], "rates": out, "seconds": round(time.time() - t0, 1)}
    with open(a.out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", a.out, res["seconds"], "s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
