#!/usr/bin/env python3
"""dryrun_v1_34.py -- AIAS(TM) v1.34 keyless dry run (pre-registration sections 9.5 and 9.6). No model, no network, no key.

  --worlds       the thirteen synthetic worlds of section 9.5, one seed each (134101 to 134113), each with the single expected GR
                 written in config_v1_34.WORLDS before this file existed. Record-level worlds: raw records for t5 (Stage 0) and
                 t6 (Stage 1) run through the whole scorer. A world that returns another GR stops the lock (exit 1).
  --calibration  the calibration batch of section 9.6: eight cells (true rho of G*_cite with Presence at 0, 0.15, 0.30, 0.40, each
                 crossed with a retest rho of 0.4 and 0.7), 400 worlds per cell, world streams SeedSequence(134600, spawn_key=(c, w)),
                 at the headline sample of section 8 (44 rated units, 38 in the retest). The worlds are written at the level of the
                 per-unit maps, the form in which section 8's figures are simulated, and go through the scorer's evaluate() from the
                 maps on. The observed PASS share on HG1 to HG3 (section 8 ignores HG3b and HG4) is set against the same cell as
                 restated at r2 from the scorer's own statistic (power_sim_scorer_v1_34_r2_out.json, 400 worlds per cell, seed
                 134080). A cell more than 0.10 away stops the lock (exit 1).
  --independent  the independent implementation check of section 9.6 over the calibration worlds.
"""
import argparse
import json
import math
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import config_v1_34 as CFG  # noqa: E402
import score_v1_34 as SC  # noqa: E402
import world_v1_34 as W  # noqa: E402

A = SC.A
REPO = SC.REPO


# =========================================================================== the thirteen worlds
def _extra_checks(name, meta, res, sens):
    """The world-specific expectations of section 9.5 beyond the GR value."""
    ok, notes = True, []
    if meta["google_reads"] != 0:
        ok = False
        notes.append(f"Google source fields were read {meta['google_reads']} times")
    else:
        notes.append("zero reads of Google source fields (a read raises)")
    if name == "gemini_4_carbon_slot":
        has = W.CARBON in res["_panel_all"]
        ok &= has
        notes.append(f"comparator panel holds {W.CARBON}: {has}")
    if name == "openai_slot_replaced":
        c = CFG.LABEL_MODEL_CHANGED in res["labels"]
        ok &= c
        notes.append(f"label 'model changed': {c}; HG3 mode: {res['panel']['mode']}")
    c = CFG.LABEL_REDUCED_PANEL in res["labels"]
    ok &= c
    notes.append(f"label 'reduced panel' on the S1 comparators: {c}")
    if name == "one_provider":
        c = CFG.LABEL_ONE_PROVIDER in res["labels"] and res["GR_before_labels"] == CFG.PASS
        ok &= c
        notes.append(f"label 'one provider' and PASS lowered to MARGINAL: {c}")
    if name == "p6_arm":
        s = sens.get("S-P6arm")
        d = bool(s) and (s.get("n_rated") != res["rated_t6"] or s.get("rho") != {h: [x["rho_w"] for x in res[h]["legs"]]
                                                                              for h in ("HG1", "HG2")})
        c = "P6 arm" in res["labels"]
        ok &= d and c
        notes.append(f"S-P6arm (without the arm) differs from the primary: {d}; label 'P6 arm' on the primary: {c}")
    if name == "hg4_falsified":
        c = res["verdicts"]["HG4"] == CFG.F and all(res["verdicts"][h] == CFG.C for h in ("HG1", "HG2", "HG3"))
        ok &= c
        notes.append(f"HG4 FALSIFIED with HG1 to HG3 CONFIRMED: {c}")
    if name == "hg3b_falsified":
        c = res["verdicts"]["HG3b"] == CFG.F and all(res["verdicts"][h] == CFG.C for h in ("HG1", "HG2", "HG3"))
        ok &= c
        notes.append(f"HG3b FALSIFIED with HG1 to HG3 CONFIRMED: {c}")
    return ok, notes


def run_world(args):
    seed, name, expected, n_perm = args
    t0 = time.time()
    units = A.load_brand_domains()
    W.GoogleRecord.reads = 0
    inp, meta = W.make_world(units, seed, **W.WORLD_PARAMS[name])
    res = SC.evaluate(inp, n_perm=n_perm)
    sens = SC.run_sensitivities(inp, res, n_perm=n_perm)
    res["_panel_all"] = list(inp["t6"]["panel_all"])
    meta["google_reads"] = W.GoogleRecord.reads
    ok_extra, notes = _extra_checks(name, meta, res, sens)
    res.pop("_panel_all")
    got = res["GR"]
    return {"seed": seed, "world": name, "expected_GR": expected, "got_GR": got, "match": got == expected and ok_extra,
            "extra_checks": notes, "verdicts": res["verdicts"], "labels": res["labels"],
            "GR_before_labels": res.get("GR_before_labels"), "rated_t6": res.get("rated_t6"), "MQ5": res.get("MQ5"),
            "HG1": res.get("HG1"), "HG2": res.get("HG2"), "HG3": res.get("HG3"), "HG3b": res.get("HG3b"),
            "HG4": res.get("HG4"), "panel": res.get("panel"), "sensitivities": sens,
            "world_parameters": meta["cfg"], "google_source_reads": meta["google_reads"],
            "consequence_row": SC.consequence(got)["row"]}


def run_worlds(out_dir, n_perm=CFG.N_PERM, jobs=4):
    jobs_args = [(s, n, e, n_perm) for s, n, e in CFG.WORLDS]
    with Pool(jobs) as p:
        docs = p.map(run_world, jobs_args)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for d in docs:
        SC.write_json(out / f"world_{d['world']}_v1_34.json", d)
    summary = {"phase": CFG.PHASE_ID, "kind": "dry run, thirteen worlds (section 9.5)", "draws": n_perm,
               "scorer_sha256": SC.sha256_file(SC.S.__file__), "score_v1_34_sha256": SC.sha256_file(SC.__file__),
               "world_generator_sha256": SC.sha256_file(W.__file__),
               "worlds": [{k: d[k] for k in ("seed", "world", "expected_GR", "got_GR", "match", "extra_checks", "verdicts",
                                             "labels", "rated_t6")} for d in docs],
               "all_match": all(d["match"] for d in docs)}
    SC.write_json(out / CFG.DRY_RUN_RECORD, summary)
    return summary


# =========================================================================== calibration batch (section 9.6)
def reference_shares(n, n_o, rho_p, rho_r, reps=20000, seed=CFG.SEED_POWER_NOTE, rho_pp=0.85, rho_cc=0.5):
    """Section 8's simulation (joint_pass_sim_v1_34.py, same covariance and rules), one cell, a fresh generator at seed 134080.
    PASS: HG1 to HG3 CONFIRMED (|r| at most 0.30 on both legs of HG1 and HG2; retest r at least 0.50); FAIL: any |r| of 0.50 or more
    in HG1 or HG2, or retest r below 0.30; HG4 and HG3b ignored."""
    rng = np.random.default_rng(seed)
    Sg = np.eye(5)
    Sg[0, 1] = Sg[1, 0] = Sg[0, 2] = Sg[2, 0] = rho_p
    Sg[1, 2] = Sg[2, 1] = rho_pp
    Sg[3, 4] = Sg[4, 3] = rho_cc
    Lc = np.linalg.cholesky(Sg)
    Z = rng.standard_normal((reps, n, 5)) @ Lc.T

    def rows(X):
        X = X - X.mean(axis=1, keepdims=True)
        return X / np.sqrt((X ** 2).sum(axis=1, keepdims=True))

    def r_of(a, b):
        return (rows(a) * rows(b)).sum(axis=1)
    G, P1, P0, C1, C0 = (Z[:, :, i] for i in range(5))
    rp1, rp0, rc1, rc0 = r_of(G, P1), r_of(G, P0), r_of(G, C1), r_of(G, C0)
    fal = (np.abs(rp1) >= .5) | (np.abs(rp0) >= .5) | (np.abs(rc1) >= .5) | (np.abs(rc0) >= .5)
    con = (np.abs(rp1) <= .3) & (np.abs(rp0) <= .3) & (np.abs(rc1) <= .3) & (np.abs(rc0) <= .3)
    L2 = np.linalg.cholesky(np.array([[1, rho_r], [rho_r, 1]]))
    Wz = rng.standard_normal((reps, n_o, 2)) @ L2.T
    rr = r_of(Wz[:, :, 0], Wz[:, :, 1])
    fail = fal | (rr < 0.30)
    pas = (~fail) & con & (rr >= 0.50)
    return {"PASS": float(pas.mean()), "FAIL": float(fail.mean()), "MARGINAL": float(1 - pas.mean() - fail.mean())}


def calibration_units(rng, units, l3):
    """44 rated units with the category composition of t5's rated units (L3), drawn among the units with a D_b."""
    comp = l3["t5"]["rated_cite_by_category"]
    out = []
    for cat in A.SUBSTRATES:
        pool = sorted(k for k, u in units.items() if k[0] == cat and u["status"] == "RESOLVED")
        out += [pool[i] for i in rng.permutation(len(pool))[:comp.get(cat, 0)]]
    return out


def cal_world_inputs(args):
    """The inputs of one calibration world (the map-level path of section 9.6)."""
    cell, rp, rr, w, n_perm, diag = args
    seed = CFG.cal_seed(cell, w) if diag != "cal400" else CFG.SEED_CAL400
    units = A.load_brand_domains()
    l3 = json.loads((REPO / CFG.L3_OUT).read_text(encoding="utf-8"))
    # diagnostic worlds (not part of the batch) draw from streams spawned off the power-note seed; the batch uses its own seeds
    if diag == "cal400":
        rng = np.random.default_rng(np.random.SeedSequence(CFG.SEED_CAL400, spawn_key=(cell, w)))
    else:
        rng = np.random.default_rng(np.random.SeedSequence(CFG.SEED_POWER_NOTE, spawn_key=(cell, w)) if diag else seed)
    ks = calibration_units(rng, units, l3)
    n = len(ks)
    Sg = np.eye(5)
    Sg[0, 1] = Sg[1, 0] = Sg[0, 2] = Sg[2, 0] = rp
    Sg[1, 2] = Sg[2, 1] = 0.85
    Sg[3, 4] = Sg[4, 3] = 0.5
    Z = rng.standard_normal((n, 5)) @ np.linalg.cholesky(Sg).T
    g6 = {k: float(Z[i, 0]) for i, k in enumerate(ks)}
    P = {"S1": {k: float(Z[i, 1]) for i, k in enumerate(ks)}, "S0": {k: float(Z[i, 2]) for i, k in enumerate(ks)}}
    Cm = {"S1": {k: float(Z[i, 3]) for i, k in enumerate(ks)}, "S0": {k: float(Z[i, 4]) for i, k in enumerate(ks)}}
    ov = rng.permutation(n)[:CFG.CAL_N_OVERLAP]
    g5 = {ks[i]: float(rr * Z[i, 0] + math.sqrt(1 - rr * rr) * rng.standard_normal()) for i in ov}
    mods = ["claude-fable-5-2", "gpt-6-astra"]
    prov = {"claude-fable-5-2": "anthropic", "gpt-6-astra": "openai"}
    inp = {"units": units, "t6": {"kept": mods, "providers": prov, "g_map": g6, "sets": {}, "P": P, "C": Cm,
                                  "panel_all": [*mods, "gemini-4-argon"]},
           "t5": {"models": mods, "providers": prov, "counts": {"cite": {}}, "g_map": g5}, "cov": None, "t6_noarm": None}
    return inp, seed


def run_cal_world(args):
    cell, rp, rr, w, n_perm, diag = args
    inp, seed = cal_world_inputs(args)
    res = SC.evaluate(inp, n_perm=n_perm, n_boot=0, n_boot_retest=0, with_hg3b=False, with_hg4=False)
    v = res["verdicts"]
    core = (CFG.FAIL if CFG.F in (v["HG1"], v["HG2"], v["HG3"]) else
            CFG.PASS if all(v[h] == CFG.C for h in ("HG1", "HG2", "HG3")) else CFG.M)
    return {"cell": cell, "world": w, "seed": seed, "n_rated": res["rated_t6"], "HG3_n": res["HG3"].get("n"),
            "verdicts": {h: v[h] for h in ("HG1", "HG2", "HG3")}, "core": core, "GR": res["GR"]}


def restated_reference(rp, rr):
    """Section 8 as restated at r2: the PASS share of the scorer's own statistic, 400 worlds per cell (power_note/
    power_sim_scorer_v1_34_r2.py), for the calibration cell with these parameters."""
    doc = json.loads((REPO / CFG.POWER_RESTATED).read_text(encoding="utf-8"))
    for c in doc["cells"]:
        if c["grid"] == "calibration" and abs(c["rho_G_P"] - rp) < 1e-9 and abs(c["rho_retest"] - rr) < 1e-9:
            return c, doc
    raise SystemExit(f"REFUSED: no restated section 8 cell for rho_P {rp} and retest {rr}")


def run_calibration(out_dir, jobs=4):
    n_perm = CFG.N_PERM_CALIBRATION
    args = [(c, rp, rr, w, n_perm, "cal400") for c, rp, rr in CFG.cal_cells() for w in range(CFG.CAL_WORLDS_FULL)]
    with Pool(jobs) as p:
        rows = p.map(run_cal_world, args)
    cells = []
    for c, rp, rr in CFG.cal_cells():
        rs = [r for r in rows if r["cell"] == c]
        obs = {k: sum(r["core"] == k for r in rs) / len(rs) for k in (CFG.PASS, CFG.FAIL, CFG.M)}
        ref_c, ref_doc = restated_reference(rp, rr)
        ref = {"PASS": ref_c["PASS"], "FAIL": ref_c["FAIL"], "MARGINAL": ref_c["MARGINAL"]}
        r1 = reference_shares(CFG.CAL_N_RATED, CFG.CAL_N_OVERLAP, rp, rr)
        diff = {"PASS": obs[CFG.PASS] - ref["PASS"], "FAIL": obs[CFG.FAIL] - ref["FAIL"],
                "MARGINAL": obs[CFG.M] - ref["MARGINAL"]}
        mc_se = math.sqrt(max(ref["PASS"] * (1 - ref["PASS"]), 1e-9) / len(rs))
        cells.append({"cell": c, "rho_G_P": rp, "rho_retest": rr, "worlds": len(rs),
                      "observed": {"PASS": obs[CFG.PASS], "FAIL": obs[CFG.FAIL], "MARGINAL": obs[CFG.M]},
                      "section_8_restated": ref, "section_8_r1_pearson_for_lineage": r1, "difference": diff,
                      "monte_carlo_se_of_pass_share": round(mc_se, 3),
                      "within_tolerance": abs(diff["PASS"]) <= CFG.CAL_TOLERANCE,
                      "seeds": f"SeedSequence({CFG.SEED_CAL400}, spawn_key=({c}, w)), w = 0 to {CFG.CAL_WORLDS_FULL - 1}"})
    doc = {"phase": CFG.PHASE_ID, "kind": "calibration batch (section 9.6)", "draws": n_perm,
           "tolerance_on_pass_share": CFG.CAL_TOLERANCE, "n_rated": CFG.CAL_N_RATED, "n_overlap": CFG.CAL_N_OVERLAP,
           "reference": f"section 8 as restated at r2: the scorer's own statistic, {ref_doc['worlds_per_cell']} worlds per cell "
                        f"({CFG.POWER_RESTATED}); HG4 and HG3b ignored",
           "restated_reference_scorer_sha256": ref_doc["score_v1_34_sha256"],
           "score_v1_34_sha256": SC.sha256_file(SC.__file__), "cells": cells,
           "all_within_tolerance": all(c["within_tolerance"] for c in cells)}
    out = Path(out_dir)
    SC.write_json(out / CFG.CALIBRATION_RECORD, doc)
    return doc


# =========================================================================== independent implementation check (section 9.6)
INDEPENDENT_RECORD = "independent_check_v1_34.json"


def _indep_rho(xd, yd, min_per=None):
    """Within-category average ranks (scipy), centred on each category's mean rank, then Pearson over the pooled units; categories
    with fewer than 5 paired units are dropped first. Written without any function of v1.13."""
    from scipy.stats import rankdata
    keys = sorted(k for k in xd if k in yd and xd[k] is not None and yd[k] is not None)
    cats = {}
    for k in keys:
        cats.setdefault(k[0], []).append(k)
    xs, ys = [], []
    for c, ks in cats.items():
        if len(ks) < (CFG.MIN_PER_CAT if min_per is None else min_per):
            continue
        rx = rankdata([xd[k] for k in ks])
        ry = rankdata([yd[k] for k in ks])
        xs += list(rx - rx.mean())
        ys += list(ry - ry.mean())
    n = len(xs)
    if n < 3:
        return n, None
    xs, ys = np.array(xs), np.array(ys)
    den = math.sqrt(float((xs ** 2).sum() * (ys ** 2).sum()))
    return n, (float((xs * ys).sum()) / den if den else None)


def _indep_sep_verdict(legs):
    if any(r is not None and n >= CFG.UNIT_FLOOR and abs(r) >= CFG.SEP_FALSIFY for n, r in legs):
        return CFG.F
    if any(r is None or n < CFG.UNIT_FLOOR for n, r in legs):
        return CFG.U
    return CFG.C if all(abs(r) <= CFG.SEP_CONFIRM for n, r in legs) else CFG.M


def run_indep_world(args):
    inp, seed = cal_world_inputs(args)
    res = SC.evaluate(inp, n_perm=args[4], n_boot=0, n_boot_retest=0, with_hg3b=False, with_hg4=False)
    g6, P, Cm, g5 = inp["t6"]["g_map"], inp["t6"]["P"], inp["t6"]["C"], inp["t5"]["g_map"]
    out = {"cell": args[0], "world": args[3], "max_abs_diff": 0.0, "verdicts_equal": True}
    for h, comp in (("HG1", P), ("HG2", Cm)):
        legs = [_indep_rho(g6, comp[c]) for c in ("S1", "S0")]
        mine = [x["rho_w"] for x in res[h]["legs"]]
        for (n, r), m in zip(legs, mine):                  # the scorer reports the separability legs to four decimals
            out["max_abs_diff_sep"] = max(out.get("max_abs_diff_sep", 0.0), abs(r - m) if r is not None and m is not None else 0.0)
        out["verdicts_equal"] &= _indep_sep_verdict(legs) == res["verdicts"][h]
    n, r = _indep_rho(g5, g6, min_per=0)                # the retest drops no category (v0.45)
    p = res["HG3"].get("p_perm_one_sided")
    v = (CFG.U if r is None or n < CFG.UNIT_FLOOR or p is None else CFG.C if r >= CFG.RETEST_CONFIRM and p < CFG.ALPHA
         else CFG.F if r < CFG.RETEST_FALSIFY else CFG.M)
    out["max_abs_diff"] = max(out["max_abs_diff"], abs(r - res["HG3"]["rho_pw"]) if r is not None else 0.0)
    out.setdefault("max_abs_diff_sep", 0.0)
    out["verdicts_equal"] &= v == res["verdicts"]["HG3"]
    return out


def run_independent(out_dir, jobs=4):
    args = [(c, rp, rr, w, CFG.N_PERM_CALIBRATION, "cal400") for c, rp, rr in CFG.cal_cells() for w in range(CFG.CAL_WORLDS_FULL)]
    with Pool(jobs) as p:
        rows = p.map(run_indep_world, args)
    doc = {"phase": CFG.PHASE_ID, "kind": "independent implementation check (section 9.6)",
           "method": "within-category ranks with scipy.stats.rankdata, centred per category, pooled Pearson; separability and "
                     "retest bands re-coded; the retest band uses the scorer's p",
           "worlds": len(rows), "max_abs_rho_difference": max(r["max_abs_diff"] for r in rows),
           "max_abs_rho_difference_separability_legs_reported_to_4_decimals": max(r["max_abs_diff_sep"] for r in rows),
           "worlds_with_different_verdicts": sum(not r["verdicts_equal"] for r in rows),
           "tolerance_rho_retest": 1e-9, "tolerance_rho_separability": 5.0000001e-5, "score_v1_34_sha256": SC.sha256_file(SC.__file__),
           "passed": (max(r["max_abs_diff"] for r in rows) <= 1e-9 and max(r["max_abs_diff_sep"] for r in rows) <= 5.0000001e-5
                      and all(r["verdicts_equal"] for r in rows))}
    SC.write_json(Path(out_dir) / INDEPENDENT_RECORD, doc)
    return doc


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--independent", action="store_true")
    ap.add_argument("--worlds", action="store_true")
    ap.add_argument("--calibration", action="store_true")
    ap.add_argument("--out", required=True)
    ap.add_argument("--draws", type=int, default=CFG.N_PERM)
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args(argv)
    bad = False
    if a.worlds:
        s = run_worlds(a.out, a.draws, a.jobs)
        for w in s["worlds"]:
            print(f"{w['seed']} {w['world']:<24} expected {w['expected_GR']:<13} got {w['got_GR']:<13} "
                  f"{'OK' if w['match'] else 'MISMATCH'}")
        bad |= not s["all_match"]
    if a.independent:
        d = run_independent(a.out, a.jobs)
        print(f"independent check: {d['worlds']} worlds, max |rho difference| {d['max_abs_rho_difference']:.2e} (retest), "
              f"{d['worlds_with_different_verdicts']} verdict differences: {'PASS' if d['passed'] else 'FAIL'}")
        bad |= not d["passed"]
    if a.calibration:
        d = run_calibration(a.out, a.jobs)
        for c in d["cells"]:
            print(f"cell {c['cell']} rho_P {c['rho_G_P']:.2f} retest {c['rho_retest']:.1f}: observed PASS {c['observed']['PASS']:.3f} "
                  f"vs restated section 8 {c['section_8_restated']['PASS']:.3f} (diff {c['difference']['PASS']:+.3f}) "
                  f"{'ok' if c['within_tolerance'] else 'OUTSIDE 0.10'}")
        bad |= not d["all_within_tolerance"]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
