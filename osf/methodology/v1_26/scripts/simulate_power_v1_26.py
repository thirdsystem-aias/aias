#!/usr/bin/env python3
"""
simulate_power_v1_26.py -- AIAS(TM) v1.26 (#33) power and precision check by simulation, DRAFT r0. No network.

Worlds are a parametric bootstrap of Coverage Paper A's own answers (pre-registration section 5):
 * Latent logit per (category, model, CEP, brand): L = c * log((k + 0.5) / (3.5 - k)), clipped to [-8, 8], where
   k = runs of the 3 in Paper A that name the brand and c (SHARPNESS) sets how repeatable answers are. Shrinking k
   toward the brand's own mean rate (tried first) erased the situation structure (simulated split-half r about 0.1
   against Paper A's real 0.477), so c is calibrated instead: two values bracket Paper A's split-half reliability,
   c = 2.5 (simulated retest rho about 0.56) and c = 4 (about 0.76); see the pre-registration section 5.
   GPT-6.2 Astra, which has no Paper A answers, takes GPT-6 Astra's L with its own independent draws.
 * Each simulated collection adds collection noise: Paper A' = L + d_A, W0 = L + d_0, Wk = L + d_0 + w_k + s_k,
   with d ~ N(0, tau_d) per (model, CEP, brand) (drift between collections), w_k ~ N(0, tau_w) per (model, CEP,
   brand) (a wording effect that changes which situations a brand is named for) and s_k ~ N(0, tau_b) per (model,
   brand) (a wording effect that only moves how often a brand is named; Cov* should not move with it).
 * Three runs per cell, Bernoulli(expit(L')). Truncation scenarios keep, in each W1 answer naming more than five
   registry brands, the five with the highest L' + Gumbel noise ("Name five brands").
 * Every simulated collection is scored by score_v1_26.analyse (Paper A's Cov* imported), permutation draws reduced
   to N_PERM_SIM and no bootstrap (verdicts use point estimates and p).
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_v1_26 as S  # noqa: E402

A = S.A
OUT = S.V125 / "dryrun/power_v1_26.json"
SEED = 125300
N_PERM_SIM = 499
SHARPNESS = 2.5
CALIBRATIONS = [2.5, 4.0]
SCENARIOS = {  # name: (tau_d, tau_w, tau_b, truncate W1)
    "S1_no_wording_effect": (0.5, 0.0, 0.5, False),
    "S2_five_brand_truncation_only": (0.5, 0.0, 0.5, True),
    "S3_moderate_wording_effect": (0.5, 0.75, 0.5, False),
    "S4_strong_wording_effect": (0.5, 1.5, 0.5, False),
    "S5_large_drift_no_wording_effect": (1.0, 0.0, 0.5, False),
}
SIM_MODEL_SOURCE = {S.FABLE: S.FABLE, S.GPT6: S.GPT6, S.GEM4: S.GEM4, S.GPT62: S.GPT6}


def latent(ans, brands, ceps):
    """{(sub, model): (brand list, cep list, L array [cep, brand])} from Paper A's answers (sources only)."""
    out = {}
    for sub in sorted(ceps):
        bl, cl = brands[sub], list(ceps[sub])
        for m in sorted({k[1] for k in ans if k[0] == sub}):
            K = np.zeros((len(cl), len(bl)))
            for j, c in enumerate(cl):
                for r in A.RUNS:
                    names = ans.get((sub, m, c, r), frozenset())
                    for i, b in enumerate(bl):
                        K[j, i] += b in names
            out[(sub, m)] = (bl, cl, np.clip(SHARPNESS * np.log((K + 0.5) / (3.5 - K)), -8, 8))
    return out


def draw(Lmap, models, rng, shift, truncate=False):
    """One collection: {(sub, m, cep, run): frozenset(brands)}. shift(sub, m, shape) -> added logit array."""
    ans = {}
    for (sub, src), (bl, cl, L) in sorted(Lmap.items()):
        for m in models:
            if SIM_MODEL_SOURCE[m] != src:
                continue
            Lp = L + shift(sub, m, L.shape)
            P = 1 / (1 + np.exp(-Lp))
            for r in A.RUNS:
                Y = rng.random(P.shape) < P
                for j, c in enumerate(cl):
                    idx = np.flatnonzero(Y[j])
                    if truncate and len(idx) > 5:
                        g = Lp[j, idx] + rng.gumbel(size=len(idx))
                        idx = idx[np.argsort(-g)[:5]]
                    ans[(sub, m, c, r)] = frozenset(bl[i] for i in idx)
    return ans


def world(Lmap, rng, tau_d, tau_w, tau_b, truncate):
    models = S.MODELS
    dA, d0, wk, sk = {}, {}, {}, {}

    def noise(store, key, shape, sd, per_brand=False):
        if key not in store:
            store[key] = (rng.normal(0, sd, size=(1, shape[1])) if per_brand else rng.normal(0, sd, size=shape)) \
                if sd > 0 else np.zeros((1, shape[1]) if per_brand else shape)
        return store[key]

    paper_a = draw(Lmap, [S.FABLE, S.GPT6, S.GEM4], rng, lambda s, m, sh: noise(dA, (s, m), sh, tau_d))
    arms = {"W0": draw(Lmap, models, rng, lambda s, m, sh: noise(d0, (s, m), sh, tau_d))}
    for k in S.VARIANTS:
        arms[k] = draw(Lmap, models, rng,
                       lambda s, m, sh, k=k: noise(d0, (s, m), sh, tau_d) + noise(wk, (k, s, m), sh, tau_w)
                       + noise(sk, (k, s, m), sh, tau_b, per_brand=True),
                       truncate=(truncate and k == "W1"))
    return paper_a, arms


def summarise(rows):
    out = {}
    for key in ("rho_T", "rho_W1", "rho_W2", "rho_NF_W1", "rho_NF_W2", "sep_W1", "sep_W2", "n_T", "n_W1", "n_W2",
                "rated_W1", "rated_W2", "half_r_W0"):
        v = np.array([r[key] for r in rows if key in r and r[key] is not None and np.isfinite(r[key])], float)
        if len(v):
            out[key] = {"median": float(np.median(v)), "p10": float(np.percentile(v, 10)),
                        "p90": float(np.percentile(v, 90)), "n": int(len(v))}
    for key in ("H33_Retest", "H33_W1", "H33_W2", "H33_Sep_W1", "H33_Sep_W2", "H33_NF_W1", "H33_NF_W2", "overall"):
        c = {}
        for r in rows:
            c[r["v"][key]] = c.get(r["v"][key], 0) + 1
        out["verdicts_" + key] = {k: c[k] / len(rows) for k in sorted(c)}
    return out


def half_r(ans, brands, design):
    """Paper A's H4 statistic on one arm (W0), N3: calibration check against Paper A's real r = 0.477."""
    h = {}
    for half in ("A", "B"):
        tab = A.coverage_table(ans, brands, design["half"][half], S.PANELS["N3"])
        h[half] = {u: A.cov_star(tab, u[0], u[1], S.PANELS["N3"], A.FLOOR_HALF)["cov_star"]
                   for u in sorted({(s, b) for (s, b, _m) in tab})}
    keys, x, y, g, info = A.paired(h["A"], h["B"])
    return A.rho_w(x, y, g) if info["n"] >= 3 else None


def run(reps, out_path=OUT, scenarios=None, log=print):
    global SHARPNESS
    ans, brands, design = S.paper_a_inputs()
    res = {"phase": S.PHASE_ID, "kind": "power and precision simulation (synthetic; no model call)", "seed": SEED,
           "reps": reps, "n_perm": N_PERM_SIM, "calibrations": CALIBRATIONS, "scenarios": {},
           "paper_a_real": {"H4_r": 0.47672413793103446, "source": "osf/methodology/v1_12/v112_verdicts.json legs"},
           "scorer_sha256": S.sha256_file(Path(__file__).with_name("score_v1_26.py")),
           "simulator_sha256": S.sha256_file(Path(__file__))}
    t0 = time.time()
    jobs = [(ci, c, si, name, sc) for ci, c in enumerate(CALIBRATIONS)
            for si, (name, sc) in enumerate(sorted(SCENARIOS.items()))]
    for ci, c, si, name0, (td, tw, tb, tr) in jobs:
        if scenarios and name0 not in scenarios:
            continue
        SHARPNESS = c
        Lmap = latent(ans, brands, design["ceps"])
        name = f"c{c}_{name0}"
        rng = np.random.default_rng(SEED + 10 * ci + si)
        rows = []
        for i in range(reps):
            pa, arms = world(Lmap, rng, td, tw, tb, tr)
            d = S.analyse(arms, pa, brands, design["ceps"], n_perm=N_PERM_SIM, n_boot=0, with_mc=False)
            T = d["tests"]
            row = {"v": d["verdicts"], "rho_T": T["H33_Retest"]["rho_w"], "n_T": T["H33_Retest"]["n"]}
            for k in S.VARIANTS:
                row[f"rho_{k}"] = T[f"H33_{k}"]["rho_w"]
                row[f"n_{k}"] = T[f"H33_{k}"]["n"]
                row[f"rho_NF_{k}"] = T[f"H33_NF_{k}"]["rho_w"]
                row[f"sep_{k}"] = T[f"H33_Sep_{k}"]["rho_w"]
                row[f"rated_{k}"] = d["rated"][f"N3/{k}"]
            if i < 20:
                row["half_r_W0"] = half_r(arms["W0"], brands, design)
            rows.append(row)
        res["scenarios"][name] = {"sharpness_c": c, "tau_d": td, "tau_w": tw, "tau_b": tb, "truncate_W1": tr,
                                  **summarise(rows)}
        log(f"{name}: done {reps} reps at {time.time() - t0:.0f}s")
        Path(out_path).write_text(json.dumps(res, indent=1) + "\n")
    res["seconds"] = round(time.time() - t0, 1)
    Path(out_path).write_text(json.dumps(res, indent=1) + "\n")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=100)
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args()
    run(a.reps, a.out)


if __name__ == "__main__":
    main()
