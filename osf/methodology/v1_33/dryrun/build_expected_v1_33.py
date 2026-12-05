"""AIAS v1.33 (proposed), DRAFT r2: writes `dryrun/expected_v1_33.json`, the outputs that the code written after the
lock has to reproduce to 1e-9 through its real loading path (pre-registration section 7, "Code written after the
lock"; review R46's recheck of r1, section 2 C). Built before the lock from v1.21's own synthetic test fixtures only
(`osf/methodology/v1_21/tests/fixtures/<name>/`, read with v1.21's `read_fixture`); no output of any study on real
data is read. Every fixture answer id carries its question after the model ("t4 v0.19::<model>|q1|S0|1"): q1 to q3 are
channel Q and q4 to q6 channel C (section 2's map for v0.20 to v0.22, applied to every fixture category). J1, floor 3,
the locked seeds, and the draws in DRAWS.

Run from the repository root:
    nice -n 10 python3 osf/methodology/v1_33/dryrun/build_expected_v1_33.py
"""
from __future__ import annotations

import json
import math
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import score_v1_33 as M  # noqa: E402

FIXTURES = ("confirmed", "falsified", "judge_noise", "marginal", "retest_fail", "two_cats")
FIX_DIR = M.ROOT / "osf/methodology/v1_21/tests/fixtures"
OUT = HERE / "expected_v1_33.json"
WAVES = ("t4", "t5")
DRAWS = {"label": 199, "shuffle": 199, "structure_nulls": 199, "gap_refs": 50}
TOLERANCE = 1e-9
Q_OF = {"q1": "Q", "q2": "Q", "q3": "Q", "q4": "C", "q5": "C", "q6": "C"}


def channel_of_answer(answer_id: str) -> str:
    return Q_OF[answer_id.split("::", 1)[1].split("|")[1]]


def clean(x):
    if isinstance(x, dict):
        return {str(k): clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [clean(v) for v in x]
    if isinstance(x, (bool, np.bool_)):
        return bool(x)
    if isinstance(x, (int, np.integer)):
        return int(x)
    if isinstance(x, (float, np.floating)):
        return float(x) if math.isfinite(x) else None
    return x


def fixture(name: str) -> dict:
    T = M._v121()
    d = FIX_DIR / name
    _, rows, P, _ = T.read_fixture(d)
    ach = {w: {r["answer_id"]: channel_of_answer(r["answer_id"]) for r in rows[w]} for w in WAVES}
    vals = {w: M.channel_values(M.channel_comps(rows[w], ach[w])) for w in WAVES}
    U = M.analysis_set(vals, list(WAVES))
    st = M.r_t(vals["t4"], vals["t5"], U)
    p_lab = p_sh = mean_lab = mean_sh = math.nan
    if len(U) >= 3 and M._finite(st["R_T"]):
        B4, B5 = M.banks(rows["t4"], ach["t4"]), M.banks(rows["t5"], ach["t5"])
        p_lab, mean_lab = M.label_null_p(B4, B5, U, st["R_T"], M.SEEDS["R_T_label"], DRAWS["label"])
        p_sh, mean_sh = M.shuffle_null_p(B4, B5, U, st["R_T"], M.SEEDS["R_T_shuffle"], DRAWS["shuffle"])
    verdict = M.lean_replication_verdict(st["R_T"], p_lab, p_sh, st["rho_Q"], st["rho_C"], st["determinable"])
    beyond = bool(M._finite(p_lab, p_sh) and p_lab < M.ALPHA and p_sh < M.ALPHA)
    structure = {}
    for mach in M.MACHINERIES:
        sa = M.structure_arm(vals["t5"], P["t5"], n_null=DRAWS["structure_nulls"], refs=DRAWS["gap_refs"],
                             machinery=mach)
        f = sa.get("flags", {"I": False, "A": False, "R": False})
        sa["cell"] = M.typology_cell(verdict, f["I"], f["A"], f["R"], sa["determinable"], beyond)
        structure[mach] = sa
    files = ("fixture.json", "unit_outcomes_t4.csv", "unit_outcomes_t5.csv", "presence.csv")
    return {"files_sha256": {f: M.sha256_file(d / f) for f in files},
            "answers_per_channel": {w: {ch: sum(1 for c in ach[w].values() if c == ch) for ch in M.CHANNELS}
                                    for w in WAVES},
            "U": [f"{c}|{b}" for c, b in U],
            **{k: st[k] for k in ("n", "n_categories", "determinable", "rho_Q", "rho_C", "w_Q", "w_C", "R_T",
                                  "R_T_plain")},
            "p_label": p_lab, "p_shuffle": p_sh, "label_null_mean_R_T": mean_lab, "shuffle_null_mean_R_T": mean_sh,
            "verdict": verdict, "beyond_chance": beyond,
            "marginal_reason": M.marginal_reason(st["R_T"], p_lab, p_sh) if verdict == "MARGINAL" else None,
            "structure": structure,
            "tone_rated": {w: {f"{c}|{ch}|{b}": v["value"] for (c, ch, b), v in sorted(vals[w].items()) if v["rated"]}
                           for w in WAVES}}


def main() -> int:
    t0 = time.time()
    with Pool(4) as pool:
        res = dict(zip(FIXTURES, pool.map(fixture, FIXTURES)))
    rec = {"phase": M.PHASE_ID,
           "record": "expected outputs on v1.21's synthetic fixtures (pre-registration section 7; R46 recheck 2 C)",
           "built": time.strftime("%Y-%m-%d %H:%M:%S %Z"), "seconds": round(time.time() - t0, 1),
           "tolerance": TOLERANCE, "draws": DRAWS,
           "seeds": {k: M.SEEDS[k] for k in ("R_T_label", "R_T_shuffle", "gap", "sil_full", "sil_resid", "ari")},
           "channel_rule": "question token of the answer id: q1 to q3 -> Q, q4 to q6 -> C",
           "judge_role": "J1", "floor": M.FLOOR_CHANNEL,
           "scorer_sha256": M.sha256_file(HERE.parent / "scripts/score_v1_33.py"),
           "builder_sha256": M.sha256_file(Path(__file__).resolve()),
           "v1_21_scorer_sha256": M.sha256_file(M.ROOT / "osf/methodology/v1_21/scripts/score_v1_21.py"),
           "fixtures": res}
    OUT.write_text(json.dumps(clean(rec), indent=1) + "\n", encoding="utf-8")
    print(json.dumps({n: [r["n"], r["verdict"], r["structure"]["pc_gauss"].get("cell")] for n, r in res.items()}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
