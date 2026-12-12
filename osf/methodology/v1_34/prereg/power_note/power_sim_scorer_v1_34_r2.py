"""v1.34 section 8, restated at r2 (amended 2026-12-12): the power of GR re-simulated with the study's own scoring functions.
No program data are read; the worlds are synthetic. It replaces joint_pass_sim_v1_34.py (kept beside it for lineage), whose
Pearson approximation overstated the power of the rank statistic the scorer applies.

Each world is built at the level of the unit map, as in the calibration batch (dryrun_v1_34.run_cal_world): 44 rated units with the
category composition of t5's rated units (L3), 38 in the retest overlap, G*_cite with true correlation rho_P to both Presence legs
(P_S1, P_S0, which correlate 0.85), no true correlation with Consistency (C_S1, C_S0 correlate 0.5) and a retest correlation
rho_R. Each world goes through score_v1_34.evaluate, which calls v1.22's sep_test and retest_leg (v0.42's within-category centred
rank correlation, permutation p-values) at 1,000 draws. PASS = HG1 to HG3 all CONFIRMED; FAIL = any of them FALSIFIED; HG3b and HG4
are downgrade-only and are not simulated, as in r1. Streams: numpy SeedSequence(134080, spawn_key=(cell, world)), cells 100 and up;
no integer beyond the registered seed 134080 enters. 400 worlds per cell.

Two grids: the section 8 grid (rho_P 0, 0.10, 0.20, 0.30 at retest 0.76 and 0.60) and the cells of the calibration batch of
section 9.6 (rho_P 0, 0.15, 0.30, 0.40 at retest 0.4 and 0.7), which the batch is compared with.
Run: python3 power_sim_scorer_v1_34_r2.py [--jobs N]. Output: power_sim_scorer_v1_34_r2_out.json."""
import argparse
import json
import math
import sys
import time
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
sys.dont_write_bytecode = True
import config_v1_34 as CFG  # noqa: E402
import dryrun_v1_34 as DR  # noqa: E402
import score_v1_34 as SC  # noqa: E402

WORLDS_PER_CELL = 400
DRAWS = CFG.N_PERM_CALIBRATION
GRID_S8 = [(rp, rr) for rr in (0.76, 0.60) for rp in (0.0, 0.10, 0.20, 0.30)]
GRID_CAL = [(rp, rr) for _, rp, rr in CFG.cal_cells()]
OUT = HERE / "power_sim_scorer_v1_34_r2_out.json"


def one(args):
    k, rp, rr, w = args
    r = DR.run_cal_world((100 + k, rp, rr, w, DRAWS, True))
    return {"k": k, "core": r["core"]}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--worlds", type=int, default=WORLDS_PER_CELL)
    a = ap.parse_args(argv)
    cells = [("section8", rp, rr) for rp, rr in GRID_S8] + [("calibration", rp, rr) for rp, rr in GRID_CAL]
    t0 = time.time()
    jobs = [(k, rp, rr, w) for k, (_, rp, rr) in enumerate(cells) for w in range(a.worlds)]
    with Pool(a.jobs) as p:
        rows = p.map(one, jobs, chunksize=20)
    out = []
    for k, (grid, rp, rr) in enumerate(cells):
        rs = [r["core"] for r in rows if r["k"] == k]
        sh = {x: rs.count(x) / len(rs) for x in (CFG.PASS, CFG.FAIL, CFG.M)}
        out.append({"grid": grid, "rho_G_P": rp, "rho_retest": rr, "worlds": len(rs), "PASS": round(sh[CFG.PASS], 4),
                    "FAIL": round(sh[CFG.FAIL], 4), "MARGINAL": round(sh[CFG.M], 4),
                    "mc_se_pass": round(math.sqrt(max(sh[CFG.PASS] * (1 - sh[CFG.PASS]), 1e-9) / len(rs)), 4)})
    doc = {"phase": CFG.PHASE_ID, "kind": "section 8 restated (r2 amended)", "n_rated": CFG.CAL_N_RATED,
           "n_overlap": CFG.CAL_N_OVERLAP, "worlds_per_cell": a.worlds, "draws": DRAWS, "seed": CFG.SEED_POWER_NOTE,
           "score_v1_34_sha256": SC.sha256_file(SC.__file__), "cells": out}
    OUT.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
    for c in out:
        print(f"{c['grid']:<12} rho_P {c['rho_G_P']:.2f} retest {c['rho_retest']:.2f}: PASS {c['PASS']:.3f} FAIL {c['FAIL']:.3f} "
              f"MARGINAL {c['MARGINAL']:.3f} (se {c['mc_se_pass']:.3f}, {c['worlds']} worlds)")
    print(f"{time.time() - t0:.0f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
