#!/usr/bin/env python3
"""
simulate_v1_29.py -- AIAS(TM) v1.29 (#32b) precision and false-alarm check by simulation, DRAFT r1. No network, no model.
Replaces r0's bivariate-normal table (prereg/precision_v1_29.py, kept as a cross-check). Pre-registration section 5.

Worlds are a parametric bootstrap of Coverage Paper A's own answers (as v1.26 section 5), extended to a universe of
situations:
 * Latent logit per (category, model, Paper A CEP, brand): L = c * log((k + 0.5) / (3.5 - k)), clipped to [-8, 8], k =
   runs of the 3 in Paper A that name the brand (v1.26's latent; c = SHARPNESS).
 * Situation universe. Per (category, model): mu = brand means of L over the 14 CEPs, b = CEP means of L - mu, and the
   interaction U = L - mu - b (14 x brands). A situation of the universe is a weight vector w ~ N(0, 1/13) over the 14
   observed situations, shared by every model of the category (one sentence, three models): its latent row is
   mu + w.b + w.U. So a drawn situation has, in expectation, the brand variances and cross-brand covariances of Paper
   A's 14 observed situations. Each set (S_A*, S_B*) is 14 fresh draws, labelled by Paper A's W and A/B slots.
 * No authoring effect (U0): S_A* and S_B* come from the same universe, so the two sets are exchangeable.
 * Authoring effect (AUTH tau_a): S_B*'s universe has every brand's interaction column scaled by exp(e) and its mean
   shifted by s, with e, s ~ N(0, tau_a) per (category, brand), shared by the models and by every S_B* situation (an
   author who writes situations that suit some brands more broadly or more narrowly).
 * Collection noise as v1.26: d ~ N(0, tau_d = 0.5) per (model, CEP, brand) and arm; three runs, Bernoulli(expit).
 * Every simulated collection is scored by score_v1_29.analyse (Paper A's Cov*, v1.19's splits, the tie rule),
   permutation draws reduced to N_PERM_SIM, no bootstrap, rel~ from a fixed seeded subset of N_SPLITS_SIM of the 64
   splits (time; the real analysis uses all 64, so the simulated rel~ is noisier than the real one: conservative for
   the false-alarm rates). Workers run in parallel (WORKERS processes, nice'd by the caller).
Output: dryrun/sim_v1_29.json, with the acceptance test of section 5 evaluated (ACCEPT below).
"""
import argparse
import json
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_v1_29 as S  # noqa: E402

A = S.A
OUT = S.V129 / "dryrun/sim_v1_29.json"
SEED = 129300
N_PERM_SIM = 199
N_SPLITS_SIM = 16
TAU_D = 0.5
WORKERS = 4
CALIBRATIONS = [(2.5, 1.0), (2.5, 2.0)]       # (sharpness c, situation distinctiveness kappa); see section 5
AUTH_ALL_CALIBRATIONS = False
SCENARIOS = {"U0_no_authoring_effect": 0.0, "AUTH_0.5": 0.5, "AUTH_1.0": 1.0}
EDGES = [0.25, 0.30, 0.35, 0.40]
ACCEPT = {"mean_delta_abs_max": 0.05, "false_falsified_max": 0.10, "undetermined_max": 0.20,
          "false_confirmed_max": 0.20, "stated_authoring_effect": "AUTH_1.0"}

_CTX = {}


def _init():
    ans, brands, design = S.paper_a_inputs()
    _CTX.update(ans=ans, brands=brands, design=design)
    sb_rows = [{"cep_id": "SB-" + c, "substrate": design["sub"][c], "w": design["w"][c],
                "half": "A" if c in design["half"]["A"][design["sub"][c]] else "B"}
               for sub in design["ceps"] for c in design["ceps"][sub]]
    _CTX["design_b"] = S.design_from_ceps(sb_rows)
    codes = S.B.split_codes()
    rng = np.random.default_rng(SEED)
    _CTX["codes"] = sorted(int(c) for c in rng.choice(codes, size=N_SPLITS_SIM, replace=False))


def universe(c):
    """{sub: {model: (brands, mu, bvec, U)}} from Paper A's answers at sharpness c."""
    ans, brands, design = _CTX["ans"], _CTX["brands"], _CTX["design"]
    out = {}
    for sub in sorted(design["ceps"]):
        bl, cl = brands[sub], list(design["ceps"][sub])
        out[sub] = {}
        for m in S.PANEL_N3:
            K = np.zeros((len(cl), len(bl)))
            for j, cep in enumerate(cl):
                for r in A.RUNS:
                    names = ans.get((sub, m, cep, r), frozenset())
                    for i, b in enumerate(bl):
                        K[j, i] += b in names
            L = np.clip(c * np.log((K + 0.5) / (3.5 - K)), -8, 8)
            mu = L.mean(axis=0)
            bvec = (L - mu).mean(axis=1)
            U = L - mu - bvec[:, None]
            out[sub][m] = (bl, mu, bvec, U)
    return out


def draw_set(uni, design, rng, tau_a=0.0, kappa=1.0):
    """One set of 14 situations per category: {(sub, model): latent rows (14 x brands)} in design order. kappa scales
    the situation interaction (calibration: how distinct the universe's situations are)."""
    lat = {}
    for sub in sorted(design["ceps"]):
        n = len(design["ceps"][sub])
        Wt = rng.normal(0.0, 1.0 / math.sqrt(13.0), size=(n, 14))        # shared by the three models
        nb = len(uni[sub][S.PANEL_N3[0]][0])
        e = rng.normal(0.0, tau_a, size=nb) if tau_a > 0 else np.zeros(nb)
        s = rng.normal(0.0, tau_a, size=nb) if tau_a > 0 else np.zeros(nb)
        for m in S.PANEL_N3:
            bl, mu, bvec, U = uni[sub][m]
            lat[(sub, m)] = (mu + s)[None, :] + (Wt @ bvec)[:, None] + kappa * (Wt @ (U * np.exp(e)[None, :]))
    return lat


def answers(lat, design, rng):
    ans = {}
    brands = _CTX["brands"]
    for (sub, m), L in sorted(lat.items()):
        Lp = L + rng.normal(0.0, TAU_D, size=L.shape)
        P = 1.0 / (1.0 + np.exp(-Lp))
        cl, bl = design["ceps"][sub], brands[sub]
        for r in A.RUNS:
            Y = rng.random(P.shape) < P
            for j, cep in enumerate(cl):
                ans[(sub, m, cep, r)] = frozenset(bl[i] for i in np.flatnonzero(Y[j]))
    return ans


def one(job):
    c, kappa, tau_a, seed = job
    if not _CTX:
        _init()
    key = ("uni", c)
    if key not in _CTX:
        _CTX[key] = universe(c)
    uni = _CTX[key]
    rng = np.random.default_rng(seed)
    da, db = _CTX["design"], _CTX["design_b"]
    lat_a = draw_set(uni, da, rng, 0.0, kappa)
    lat_b = draw_set(uni, db, rng, tau_a, kappa)
    arm = {"P0": answers(lat_a, da, rng), "P1": answers(lat_b, db, rng)}
    d = S.analyse(arm, {"P0": da, "P1": db}, _CTX["brands"], n_perm=N_PERM_SIM, n_boot=0, codes=_CTX["codes"],
                  with_boot=False)
    T = d["tests"]
    su = T["H32b_SameUniverse"]
    return {"rho_S": T["H32b_Parallel"]["rho_w"], "p": T["H32b_Parallel"]["p_perm"], "n": T["H32b_Parallel"]["n"],
            "below_floor": T["H32b_Parallel"]["below_n_floor"], "rel0": su["P0"]["rel"], "rel1": su["P1"]["rel"],
            "ok0": su["P0"]["splits_meeting_n_floor"], "ok1": su["P1"]["splits_meeting_n_floor"],
            "rho_exp": su["rho_exp"], "delta": su["delta_a"], "v_par": d["verdicts"]["H32b_Parallel"],
            "rated0": d["rated"]["P0"], "rated1": d["rated"]["P1"], "sep_naming": T["H32b_Sep_Naming"]["rho_w"]}


def summarise(rows, tau_a):
    out = {}
    for k in ("rho_S", "rel0", "rel1", "rho_exp", "delta", "n", "rated0", "rated1", "sep_naming"):
        v = np.array([r[k] for r in rows if r[k] is not None and np.isfinite(r[k])], float)
        if len(v):
            out[k] = {"mean": float(v.mean()), "p10": float(np.percentile(v, 10)), "median": float(np.median(v)),
                      "p90": float(np.percentile(v, 90)), "n": int(len(v))}
    vp = {}
    for r in rows:
        vp[r["v_par"]] = vp.get(r["v_par"], 0) + 1
    out["H32b_Parallel"] = {k: vp[k] / len(rows) for k in sorted(vp)}
    # H32b_SameUniverse at each FALSIFIED edge, from the stored statistics (the verdict rule of score_v1_29)
    su = {}
    for edge in EDGES:
        c = {}
        for r in rows:
            fake = {"P0": {"splits_meeting_n_floor": r["ok0"], "rel": r["rel0"]},
                    "P1": {"splits_meeting_n_floor": r["ok1"], "rel": r["rel1"]}, "delta_a": r["delta"]}
            v = S.verdict_same_universe(r["v_par"], dict(fake), gap_fals=edge)
            c[v] = c.get(v, 0) + 1
        su[f"edge_{edge:.2f}"] = {k: c[k] / len(rows) for k in sorted(c)}
    out["H32b_SameUniverse"] = su
    out["tau_a"] = tau_a
    out["reps"] = len(rows)
    return out


def splits_floor_note():
    return (f"rel~ in the simulation = median over {N_SPLITS_SIM} of the 64 splits (fixed seeded subset {_CTX['codes']}); "
            "MIN_SPLITS is scaled to half of that subset (8 of 16) in the simulated verdicts")


def acceptance(res):
    """Section 5 acceptance test for H32b_SameUniverse, evaluated at each FALSIFIED edge."""
    out = {}
    u0 = [k for k in res["scenarios"] if "U0_" in k]
    auth = [k for k in res["scenarios"] if ACCEPT["stated_authoring_effect"] in k]
    for edge in EDGES:
        e = f"edge_{edge:.2f}"
        crit = {}
        for k in u0:
            s = res["scenarios"][k]
            crit[k] = {"mean_delta": s["delta"]["mean"] if "delta" in s else None,
                       "false_falsified": s["H32b_SameUniverse"][e].get("FALSIFIED", 0.0),
                       "undetermined": s["H32b_SameUniverse"][e].get("UNDETERMINED", 0.0)}
        for k in auth:
            s = res["scenarios"][k]
            crit[k] = {"false_confirmed": s["H32b_SameUniverse"][e].get("CONFIRMED", 0.0)}
        ok = all(abs(crit[k]["mean_delta"]) <= ACCEPT["mean_delta_abs_max"]
                 and crit[k]["false_falsified"] <= ACCEPT["false_falsified_max"]
                 and crit[k]["undetermined"] <= ACCEPT["undetermined_max"] for k in u0 if crit[k]["mean_delta"] is not None)
        ok = ok and all(crit[k]["false_confirmed"] <= ACCEPT["false_confirmed_max"] for k in auth)
        out[e] = {"criteria": crit, "passes": bool(ok and u0 and auth)}
    passing = [edge for edge in EDGES if out[f"edge_{edge:.2f}"]["passes"]]
    out["chosen_falsified_edge"] = passing[0] if passing else None
    out["mode"] = "verdict" if passing else "descriptive"
    out["rule"] = ("the FALSIFIED edge is the smallest of 0.25, 0.30, 0.35, 0.40 at which every criterion holds; if none "
                   "does, H32b_SameUniverse is descriptive (Delta_A with its interval) and the reading uses the primary's "
                   "row only")
    return out


def run(reps, out_path=OUT, workers=WORKERS, scenarios=None, calibrations=None, log=print):
    global MIN_SPLITS_SAVED
    _init()
    S.MIN_SPLITS = N_SPLITS_SIM // 2          # scaled floor for the subset (documented in the output)
    res = {"phase": S.PHASE_ID, "kind": "precision and false-alarm simulation (synthetic; no model call)", "seed": SEED,
           "reps": reps, "n_perm": N_PERM_SIM, "tau_d": TAU_D, "calibrations": calibrations or CALIBRATIONS,
           "split_subset": _CTX["codes"], "note": splits_floor_note(), "accept": ACCEPT, "edges": EDGES,
           "paper_a_real": {"v119_median_r": 0.29801192259322673, "v119_rel_median": 0.4591821036556353,
                            "source": "osf/methodology/v1_19/outputs/v119_verdicts.json"},
           "scorer_sha256": S.sha256_file(HERE / "score_v1_29.py"), "simulator_sha256": S.sha256_file(Path(__file__)),
           "environment": S.environment(), "scenarios": {}}
    t0 = time.time()
    jobs_all = []
    cals = calibrations or CALIBRATIONS
    for ci, (c, kappa) in enumerate(cals):
        for si, (name, tau) in enumerate(SCENARIOS.items()):
            if scenarios and name not in scenarios:
                continue
            if ci > 0 and tau > 0 and not AUTH_ALL_CALIBRATIONS:
                continue                      # authoring scenarios at the first calibration only (time)
            jobs_all.append((f"c{c}_k{kappa}_{name}", c, kappa, tau,
                             [SEED * 1000 + 100000 * ci + 1000 * si + i for i in range(reps)]))
    with ProcessPoolExecutor(max_workers=workers, initializer=_init) as ex:
        for name, c, kappa, tau, seeds in jobs_all:
            rows = list(ex.map(one, [(c, kappa, tau, s) for s in seeds]))
            res["scenarios"][name] = {"sharpness_c": c, "kappa": kappa, **summarise(rows, tau)}
            log(f"{name}: {reps} reps at {time.time() - t0:.0f}s")
            Path(out_path).write_text(json.dumps(res, indent=1) + "\n")
    res["acceptance"] = acceptance(res)
    res["seconds"] = round(time.time() - t0, 1)
    Path(out_path).write_text(json.dumps(res, indent=1) + "\n")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=100)
    ap.add_argument("--workers", type=int, default=WORKERS)
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--scenarios", nargs="*")
    ap.add_argument("--calibrations", nargs="*", help="c:kappa pairs, e.g. 2.5:1.0 2.5:0.5")
    a = ap.parse_args()
    cals = [tuple(float(x) for x in s.split(":")) for s in a.calibrations] if a.calibrations else None
    r = run(a.reps, a.out, a.workers, a.scenarios, cals)
    print(json.dumps(r["acceptance"], indent=1))


if __name__ == "__main__":
    main()
