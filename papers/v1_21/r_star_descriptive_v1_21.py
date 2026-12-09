#!/usr/bin/env python3
"""
r_star_descriptive_v1_21.py - the pre-registered descriptive rho_w(TONE, R*) at t5 (v1.21 sections 4.3 and 10:
"rho_w(TONE, v1.14's modal position) at t5 when v1.14 Stage 2's table exists"; no gate role). Written for paper r1
(9 December 2026), after Stage C, because Stage C ran without v1.14 Stage 2's t5 rank table ("v1.14 Stage 2's t5 rank
table not supplied"). It changes no locked file and no verdict; its output is a separate file.

Inputs (read only):
  * v1.14 Stage 2's t5 rank table: git origin/v1.14-stage2 (commit c3b73d13),
    osf/methodology/v1_14/outputs/stage2/rank_table_t5_v1_14.csv; its SHA-256 must equal the one Stage 2 recorded
    (stage2_v1_14.json, rank_table_t5_sha256).
  * R* per (category, brand) exactly as v1.14 Stage 2 builds it (score_v1_14.stage2_core / wave_rows): rule
    lead_item, condition S0, status ok, rankable, the models of the retest panel; v1.10's units_cat_brand with
    v1.10's rating floor (6 rankable mentions) and the statistic MODE. score_v1_10.py at origin/v1.14-stage2 has
    the same git blob as the copy on this branch (checked below), so the local copy is imported.
  * TONE at t5: the locked scorer score_v1_21.py on the deposited Stage J outputs (read_stage_j, measure "TONE"),
    and sep() with the pre-registered draw counts - the code path Stage C would have run with --t5-rank.
Output: papers/v1_21/r_star_descriptive_v1_21.json
"""
import csv
import hashlib
import io
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "osf/methodology/v1_21/scripts"))
REF = "origin/v1.14-stage2"
RANK = "osf/methodology/v1_14/outputs/stage2/rank_table_t5_v1_14.csv"
STAGE2 = "osf/methodology/v1_14/outputs/stage2/stage2_v1_14.json"


def git(*a) -> bytes:
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, check=True).stdout


def main() -> int:
    commit = git("rev-parse", REF).decode().strip()
    rank_b = git("show", f"{REF}:{RANK}")
    st2 = json.loads(git("show", f"{REF}:{STAGE2}"))
    sha = hashlib.sha256(rank_b).hexdigest()
    if sha != st2["rank_table_t5_sha256"]:
        sys.exit("REFUSED: rank table differs from the one v1.14 Stage 2 recorded")
    if git("rev-parse", f"{REF}:scripts/score_v1_10.py") != git("rev-parse", "HEAD:scripts/score_v1_10.py"):
        sys.exit("REFUSED: score_v1_10.py differs from v1.14 Stage 2's copy")
    import score_v1_10 as R
    import score_v1_21 as T
    models = set(st2["models_in_retest"])
    rows = []
    for r in csv.DictReader(io.StringIO(rank_b.decode("utf-8"))):
        if (r["status"] != "ok" or r["rankable"] != "1" or r["condition"] != "S0" or r["rule"] != "lead_item"
                or not r["brand"] or r["k_mid"] == "" or r["model"] not in models):
            continue
        rows.append({"panel": "N3", "wave": r["wave"], "category": r["category"], "answer_id": r["answer_id"],
                     "model": r["model"], "run_idx": int(r["run_idx"]) if r["run_idx"] != "" else None,
                     "brand": r["brand"], "k_mid": float(r["k_mid"]), "k_min": int(r["k_min"]),
                     "n": int(r["n_named"])})
    U = R.units_cat_brand(rows, R.RATING_FLOOR)
    R5 = {k: float(v["MODE"]) for k, v in U.items() if v.get("rated")}
    sj, waves = T.read_stage_j(ROOT / "osf/methodology/v1_21/outputs")
    T5 = T.measure(waves["t5"], "TONE")
    draws = T.Draws()
    res = T.sep(T5, R5, draws)
    res.pop("verdict", None)
    rated_tone = sum(1 for v in T5.values() if v["rated"])
    out = {"what": "v1.21 pre-registered descriptive (sections 4.3, 10): rho_w(TONE, R*) at t5; no gate role; "
                   "computed after Stage C for paper r1; no verdict file changed",
           "rank_table": {"ref": REF, "commit": commit, "path": RANK, "sha256": sha,
                          "sha256_recorded_by_stage2": st2["rank_table_t5_sha256"]},
           "stage2_created_utc": st2["created_utc"], "stage2_models_in_retest": sorted(models), "rows_used": len(rows),
           "R_star_units": len(U), "R_star_rated": len(R5), "TONE_rated_t5": rated_tone,
           "draws": draws.as_dict(),
           "rho_w_TONE_vs_modal_position": res,
           "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    p = HERE / "r_star_descriptive_v1_21.json"
    p.write_text(json.dumps(T._clean(out), indent=2) + "\n", encoding="utf-8")
    print(json.dumps(T._clean(out), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
