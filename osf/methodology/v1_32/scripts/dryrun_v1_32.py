"""v1.32 DRAFT r1: end-to-end dry run on SYNTHETIC waves (no data, no network, no model call).

Builds five synthetic waves in v1.21's unit-row format (t1 to t3: 36 answers per category, as six models x
six questions x one run; t4 and t5: 54 answers, as three models x six questions x three runs), with a latent
brand order per generation, an answer register that every brand in an answer shares, judge noise, and a
J2 copy that disagrees with J1 on some windows. Scores them with score_v1_32 and writes
osf/methodology/v1_32/dryrun/dry_run_v1_32.json: the words reached in each scenario, the run times, and
the draws used (lowered for the dry run and recorded). Run from the repository root:
    python3 osf/methodology/v1_32/scripts/dryrun_v1_32.py
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_v1_32 as M  # noqa: E402

OUT = HERE.parent / "dryrun" / "dry_run_v1_32.json"
DRAWS = M.Draws(perm=199, shuffle=49, boot=99)
WAVES = {"t1": (6, 1), "t2": (6, 1), "t3": (6, 1), "t4": (3, 3), "t5": (3, 3)}   # (models, runs) x 6 questions


def synth(seed: int, gen_corr: float, n_cats: int = 5, n_brands: int = 16, scale: float = 1.2,
          noise: float = 0.6, drift: float = 0.15, j2_flip: float = 0.15) -> dict:
    rng = np.random.default_rng(seed)
    rows = {w: [] for w in WAVES}
    for c in range(n_cats):
        cat = f"c{c + 1}"
        a = rng.normal(size=n_brands)                                  # legacy latent order
        b = gen_corr * a + np.sqrt(max(0.0, 1 - gen_corr ** 2)) * rng.normal(size=n_brands)   # N3 latent order
        pop = np.exp(0.8 * rng.normal(size=n_brands))
        pop /= pop.sum()
        for w, (n_models, n_runs) in WAVES.items():
            lat = (a if w in ("t1", "t2", "t3") else b) + drift * rng.normal(size=n_brands)
            for mi in range(n_models):
                for q in range(6):
                    for run in range(n_runs):
                        aid = f"{w}-{cat}-m{mi}-q{q}-r{run}"
                        k = int(min(10, 3 + rng.poisson(2)))
                        named = rng.choice(n_brands, size=k, replace=False, p=pop)
                        reg = rng.normal(scale=0.5)
                        for bi in sorted(named):
                            v1 = int(np.clip(np.rint(scale * lat[bi] + reg + noise * rng.normal()), -2, 2))
                            v2 = int(np.clip(v1 + (rng.choice([-1, 1]) if rng.random() < j2_flip else 0), -2, 2))
                            j = lambda v: {"status": M.T.VALID, "refers": True, "evaluative": v != 0, "valence": v}  # noqa: E731
                            rows[w].append({"unit_id": f"{aid}-B{bi:02d}", "wave": w, "category": cat,
                                            "brand": f"B{bi:02d}", "answer_id": aid, "model": f"m{mi}",
                                            "J1": j(v1), "J2": j(v2)})
    return {w: M.T.Wave(w, r) for w, r in rows.items()}


def main() -> dict:
    out = {"status": "SYNTHETIC dry run; not data; draws lowered and recorded", "draws": DRAWS.as_dict(),
           "scenarios": {}}
    plan = [
        ("no_generation_effect", dict(seed=132901, gen_corr=1.0), dict(roles=("J1", "J2"))),
        ("independent_orders", dict(seed=132902, gen_corr=0.0), dict(roles=("J1",))),
        ("moderate_effect", dict(seed=132903, gen_corr=0.8), dict(roles=("J1",))),
        ("two_categories", dict(seed=132904, gen_corr=1.0, n_cats=2), dict(roles=("J1",))),
    ]
    kept = {}
    for name, gen, kw in plan:
        t0 = time.time()
        waves = synth(**gen)
        res = M.score_waves(waves, DRAWS, **kw)
        out["scenarios"][name] = {"generator": gen, "seconds": round(time.time() - t0, 1),
                                  "H20_Gen": {k: res["J1"]["H20_Gen"][k] for k in ("verdict", "reason", "rho_G", "rho_L", "rho_N", "rho_B", "delta_G", "flags")},
                                  "H20_Retest_Legacy": res["J1"]["H20_Retest_Legacy"],
                                  "H20_Retest_N3": res["J1"]["H20_Retest_N3"],
                                  "H20_Gen_Abs": res["J1"]["H20_Gen_Abs"],
                                  "H20_Gen_J2": (res.get("H20_Gen_J2") or {}).get("verdict"),
                                  "H20_Change_Naming": res["H20_Change_Naming"]["verdict"],
                                  "MQ7_means": {k: res["J1"]["legs"][k]["mq7_mean"] for k in ("L", "G", "N")},
                                  "study": res["study"]}
        kept[name] = (waves, res)
    waves, res = kept["no_generation_effect"]
    g = res["J1"]["H20_Gen"]
    by_design = M.h20_gen_verdict(g["rho_G"], g["rho_L"], g["rho_N"], res["J1"]["legs"]["G"]["p_perm"],
                                  res["J1"]["legs"]["G"]["p_shuffle"], True, True, True, precision_ok=False)
    out["scenarios"]["by_design"] = {"H20_Gen": by_design["verdict"], "reason": by_design["reason"]}
    out["scenarios"]["not_run"] = M.score_waves(waves, DRAWS, gate="FAIL")["study"]
    out["scenarios"]["void_parity"] = M.study_verdict("PASS", False, [], ["PG1"], "CONFIRMED")
    out["scenarios"]["judge_drift_flag"] = M.study_verdict("PASS", False, [], [], g["verdict"],
                                                           flags=["judge_run_drift"] if M.judge_run_flag({"t3": 0.85, "t4": 0.97}) else [])
    t0 = time.time()
    sp = {w: M.split_reliability(waves[w], M.SEEDS["split"], DRAWS) for w in ("t3", "t4")}
    out["S_SPLIT"] = {w: {"rho_half": v["rho"], "spearman_brown": v["spearman_brown"], "n": v["n"]} for w, v in sp.items()}
    out["S_SPLIT_seconds"] = round(time.time() - t0, 1)
    out["words_reached"] = sorted({v["H20_Gen"]["verdict"] if isinstance(v.get("H20_Gen"), dict) else v.get("H20_Gen") or v.get("verdict")
                                   for v in out["scenarios"].values()})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=2, default=float) + "\n", encoding="utf-8")
    return out


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, default=float))
