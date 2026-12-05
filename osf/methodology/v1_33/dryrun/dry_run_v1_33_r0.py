"""v1.33 DRAFT r0: dry run of the scorer stub on synthetic worlds (no real data, no network).

Run from the repository root:
    python3 osf/methodology/v1_33/scripts/dry_run_v1_33.py osf/methodology/v1_33/dryrun/dry_run_v1_33_r0.json
Draw counts are lowered (recorded in the output); the pre-registered counts are 10,000 each and 500 gap
references. World seeds 133400, 133410, 133420 and 133430 are dry-run seeds only.
"""
import hashlib
import json
import math
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_v1_33 as M  # noqa: E402
from synthetic_v1_33 import world  # noqa: E402

N_PERM, N_SHUFFLE, N_NULL, REFS = 999, 199, 199, 50


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.floating, float)):
        return None if not math.isfinite(float(o)) else round(float(o), 6)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    return o


def score_world(kind, seed, structure=False):
    r4, a4, r5, a5, level = world(kind, seed)
    c4, c5 = M.channel_comps(r4, a4), M.channel_comps(r5, a5)
    v4, v5 = M.channel_values(c4), M.channel_values(c5)
    U = M.analysis_set({"t4": v4, "t5": v5}, ["t4", "t5"])
    st = M.r_t(v4, v5, U)
    g = [c for c, _ in U]
    L4, L5 = M.lean_table(v4, U), M.lean_table(v5, U)
    p_perm = M.perm_p_lean(L4, L5, g, st["R_T"], M.SEEDS["R_T_perm"], N_PERM)
    p_sh, mean_sh = M.shuffle_p_lean(c4, c5, U, st["R_T"], M.SEEDS["R_T_shuffle"], N_SHUFFLE)
    verdict = M.lean_replication_verdict(st["R_T"], p_perm, p_sh, st["rho_Q"], st["rho_C"], st["determinable"])
    out = {"world": kind, "seed": seed, **st, "p_perm": p_perm, "p_shuffle": p_sh,
           "MQ7_lean_mean_shuffled_R_T": mean_sh, "MQ7_lean_flag": bool(mean_sh >= M.MQ7_LEAN_FLAG),
           "H24_Lean_Replication": verdict,
           "study_verdict": M.study_verdict("PASS", False, True, True, True, verdict)[0]}
    if structure:
        rng = np.random.default_rng(seed + 99)
        P = {k: level[k] + 0.5 * float(rng.standard_normal()) for k in level}   # synthetic Presence
        for key, v119 in (("H24_Structure", False), ("S-V119NULL", True)):
            sa = M.structure_arm(v5, P, n_null=N_NULL, refs=REFS, v119_null=v119)
            f = sa.get("flags", {"I": False, "A": False, "R": False})
            sa["cell"] = M.typology_cell(verdict, f["I"], f["A"], f["R"], sa["determinable"])
            out[key] = sa
    return out


def main(out_path):
    t0 = time.time()
    scorer = HERE / "score_v1_33.py"
    rec = {"phase": M.PHASE_ID, "status": M.STATUS, "written": datetime.now(timezone.utc).isoformat(),
           "scorer_sha256": hashlib.sha256(scorer.read_bytes()).hexdigest(),
           "draws": {"perm": N_PERM, "shuffle": N_SHUFFLE, "structure_nulls": N_NULL, "gap_refs": REFS,
                     "preregistered": False},
           "pins": M.check_pins(), "worlds": []}
    rec["worlds"].append(score_world("lean", 133400, structure=True))
    rec["worlds"].append(score_world("null", 133410, structure=True))
    rec["worlds"].append(score_world("types", 133430, structure=True))
    rec["worlds"].append(score_world("noisy", 133420))
    rec["not_run_paths"] = {
        "gate_FAIL_no_decision": M.study_verdict("FAIL", False, True, True, True, "CONFIRMED"),
        "gate_MARGINAL_with_decision": M.study_verdict("MARGINAL", True, True, True, True, "MARGINAL"),
    }
    cmap = M.load_channel_map()
    try:
        M.channel_of(cmap, "v0.20", "q7")
        void = "no halt (unexpected)"
    except M.Halt as e:
        void = M.study_verdict("PASS", False, True, False, True, "CONFIRMED") + (str(e),)
    rec["not_run_paths"]["VOID_unmapped_frame"] = void
    rec["seconds"] = time.time() - t0
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(json.dumps(clean(rec), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for w in rec["worlds"]:
        s = w.get("H24_Structure", {})
        print(w["world"], "R_T", round(w["R_T"], 4), "rho_Q", round(w["rho_Q"], 4), "rho_C", round(w["rho_C"], 4),
              "p_perm", round(w["p_perm"], 4), "p_shuffle", round(w["p_shuffle"], 4), "->", w["H24_Lean_Replication"],
              "| cell", s.get("cell"), "k", s.get("k"), "flags", s.get("flags"),
              "| S-V119NULL", w.get("S-V119NULL", {}).get("cell"))
    print("not run paths", rec["not_run_paths"])
    print("seconds", round(rec["seconds"], 1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else str(HERE.parent / "dryrun" / "dry_run_v1_33_r0.json"))
