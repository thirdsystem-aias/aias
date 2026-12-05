"""v1.32 DRAFT r1: precision simulation on SYNTHETIC worlds (section 5). No data, no network, no model call.

Each world is five synthetic waves from dryrun_v1_32.synth (36 answers per category at t1 to t3, 54 at t4
and t5) with: a latent cross-generation correlation (gen_corr); three-week drift at t2 and t5 only, none
across the one-day pair (retest_drift); a judge-run offset per brand and run, with t1 to t3 in one run, t4
in a second and t5 in a third (judge_sd); and a uniform warmth shift at the change (shift; TONE should
ignore it). Every world is scored by score_v1_32 (J1 only). Shares of H20_Gen's words are reported for all
worlds and for the worlds whose t4 to t5 leg meets v1.21 H4's rule (selection on PASS), and the acceptance
criteria A1 to A3 of section 5 are evaluated on the PASS-selected worlds. Seed 132300 + world index.
Full run (section 5): --worlds 200 --perm 499 --shuffle 499. Smoke run: --worlds 2 --perm 49 --shuffle 39.
TODO before the lock (section 14.1): worlds on the real answer structure of t1 to t4 (t4's standing in for
t5) with t4's cap, read from the unit tables' structural columns only.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_v1_32 as M  # noqa: E402
import dryrun_v1_32 as D  # noqa: E402

SCENARIOS = {   # name: (gen_corr, retest_drift, judge_sd, shift)
    "S1_no_effect": (1.0, 0.0, 0.0, 0.0),
    "S2_effect_085": (0.85, 0.0, 0.0, 0.0),
    "S3_effect_070": (0.70, 0.0, 0.0, 0.0),
    "S4_effect_050": (0.50, 0.0, 0.0, 0.0),
    "S5_retest_drift": (1.0, 0.4, 0.0, 0.0),
    "S6_judge_run_offset": (1.0, 0.0, 0.3, 0.0),
    "S7_judge_offset_effect_070": (0.70, 0.0, 0.3, 0.0),
    "S8_uniform_shift": (1.0, 0.0, 0.0, 0.5),
}
ACCEPT = {"A1": ("S1_no_effect", "CONFIRMED", ">=", 0.60), "A1f": ("S1_no_effect", "FALSIFIED", "<=", 0.10),
          "A2": ("S4_effect_050", "FALSIFIED", ">=", 0.50), "A2c": ("S4_effect_050", "CONFIRMED", "<=", 0.10),
          "A3": ("S3_effect_070", "CONFIRMED", "<=", 0.25)}


def world(seed, gen_corr, retest_drift, judge_sd, shift):
    waves = D.synth(seed=seed, gen_corr=gen_corr)
    rng = np.random.default_rng(seed + 7)
    runs = {"t1": 0, "t2": 0, "t3": 0, "t4": 1, "t5": 2}
    for w, wave in waves.items():
        brands = sorted({r["brand"] for r in wave.rows})
        jo = {b: rng.normal(scale=judge_sd) for b in brands} if judge_sd else {}
        dr = {b: rng.normal(scale=retest_drift) for b in brands} if (retest_drift and w in ("t2", "t5")) else {}
        sh = shift if w in ("t4", "t5") else 0.0
        if not (jo or dr or sh):
            continue
        offs = {b: jo.get(b, 0.0) * (1 + runs[w]) + dr.get(b, 0.0) + sh for b in brands}
        rows = []
        for r in wave.rows:
            v = int(np.clip(np.rint(r["J1"]["valence"] + offs[r["brand"]]), -2, 2))
            rows.append({**r, "J1": {**r["J1"], "valence": v, "evaluative": v != 0}})
        waves[w] = M.T.Wave(w, rows)
    return waves


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--worlds", type=int, default=200)
    ap.add_argument("--perm", type=int, default=499)
    ap.add_argument("--shuffle", type=int, default=499)
    ap.add_argument("--scenarios", nargs="*", default=list(SCENARIOS))
    ap.add_argument("--out", default=str(HERE.parent / "dryrun" / "precision_v1_32.json"))
    a = ap.parse_args(argv)
    draws = M.Draws(perm=a.perm, shuffle=a.shuffle, boot=0)
    out = {"status": "SYNTHETIC precision simulation", "worlds": a.worlds, "draws": draws.as_dict(), "scenarios": {}}
    for name in a.scenarios:
        t0 = time.time()
        words, words_pass = [], []
        for i in range(a.worlds):
            res = M.score_waves(world(M.SEEDS["precision_sim"] + i, *SCENARIOS[name]), draws, roles=("J1",))
            w = res["J1"]["H20_Gen"]["verdict"]
            words.append(w)
            if res["J1"]["H20_Retest_N3"] == "CONFIRMED":
                words_pass.append(w)
        share = lambda ws: {k: (ws.count(k) / len(ws) if ws else None) for k in M.WORDS}  # noqa: E731
        out["scenarios"][name] = {"params": dict(zip(("gen_corr", "retest_drift", "judge_sd", "shift"), SCENARIOS[name])),
                                  "all": share(words), "pass_selected": share(words_pass),
                                  "n_pass": len(words_pass), "seconds": round(time.time() - t0, 1)}
    acc = {}
    for k, (sc, word, op, thr) in ACCEPT.items():
        if sc in out["scenarios"]:
            v = out["scenarios"][sc]["pass_selected"][word]
            acc[k] = None if v is None else (v >= thr if op == ">=" else v <= thr)
    out["acceptance"] = acc
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
