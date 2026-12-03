"""AIAS 4.0 rehearsal, step 1: SYNTHETIC inputs in the real schemas, in a scratch git repository, then the release
scorer's three modes (--calibration, --dissociation, --class) with the locked draws (10,000 / 10,000).

Nothing here reads a program score. The 112 unit KEYS (substrate, brand) are the real registry keys, taken from the
v1.22 rehearsal's synthetic G*_t5 file; every value is generated (the scorer tests' make_repo), and:
  - v1.22 Stage 1: the v1.22 rehearsal's synthetic outputs (out/PASS or out/FAIL, schema of score_v1_22.py),
    at tag v1.22-stage1-scored (the ref the 4.0 CONFIG reads);
  - v0.45: unit table in score_v0_45.score()'s columns, coded t5 Phase B tables and t5 raw calls, at v0.45-scored;
  - the AIAS 6.0 Preview: a results file whose "structure" block is made by the Preview's own locked structure()
    on synthetic scores (Grounding MARGINAL, so its rows are descriptive), at aias-6-0-preview-data-locked;
  - AIAS 3.0: profile / calibration / dissociation (class A) and a values file in 3.0's values schema, at
    aias-3-0-data-locked.

  python3 rehearse_scorer_aias4.py CASE OUT_DIR [--draws N]     CASE = PASS | FAIL
"""
import argparse
import csv
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
ROOT = HERE.parents[2]
SCRIPTS = ROOT / "osf/aias_4_0/scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(SCRIPTS / "tests"))
import score_aias_4_0 as S  # noqa: E402
import test_score_aias_4_0 as T  # noqa: E402

# The v1.22 rehearsal's synthetic Stage 1 files (v1.22's locked stage1() on generated inputs). Set AIAS4_V122_REH to a
# read-only copy (aias-4.0-ready, 2026-12-03: copied once, never read from another lane's worktree during a run).
import os  # noqa: E402
V122_REH = Path(os.environ.get("AIAS4_V122_REH",
                               str(Path.home() / "aias/_worktrees/v1.22-pipeline/osf/methodology/v1_22/rehearsal/out")))


def real_keys():
    with open(V122_REH / "PASS/stage1/g_star_t5_v1_22.csv", newline="", encoding="utf-8") as f:
        return [(r["substrate"], r["brand"]) for r in csv.DictReader(f)]


def git(root, *a, env=None):
    return subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True, text=True, env=env).stdout.strip()


def put(root, rel, data):
    p = Path(root) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))


def preview_doc(root, cfg, seed=11):
    """The Preview's results schema: K at the top, structure() from the Preview's locked code on synthetic scores."""
    P6 = S.P6
    rng = np.random.default_rng(seed)
    v112 = {(r["substrate"], r["brand"]): r for r in
            csv.DictReader(open(root / cfg["v1.12"]["unit_table"], newline="", encoding="utf-8"))}
    v113 = json.loads((root / cfg["v1.13"]["verdicts"]).read_text())["units"]
    inv = {v: k for k, v in S.CODER_SUB.items()}
    scores = {}
    for (c, b), r in v112.items():
        u = v113.get(f"{inv[c]}|{b}") or {}
        num = lambda x: float(x) if x not in ("", None) else None  # noqa: E731
        scores[(c, b)] = {"P": num(r["P_comparator"]), "C": num(r["C_star_comparator"]),
                          "R": float(rng.uniform(0, 100)), "S": float(rng.uniform(0, 100)),
                          "Cov": num(r["cov_star"]), "G": u.get("G_star") if u.get("rated") else None}
    states = {"R": P6.MARGINAL, "S": P6.FAIL, "Cov": P6.PASS, "G": P6.MARGINAL}
    res = P6.structure(scores, states, n_perm=200, boot=False)
    return {"SYNTHETIC": True, "note": "SYNTHETIC rehearsal file (AIAS 4.0 lane G); structure() of the Preview's "
            "locked scorer on generated scores; NOT the Preview's results",
            "phase": P6.PHASE_ID, "prereg_tag": P6.PREREG_TAG, "K": res["K"], "gate_states": res["gate_states"],
            "labels": res["labels"], "structure": res}


def values_3_0():
    return {"synthetic": True, "status": "SYNTHETIC rehearsal stand-in for AIAS 3.0's data-lock values file",
            "part": None, "flags": {"RETEST_RUN": False, "PRED_RESULT": False, "COMPOSITE_ADOPTED": False},
            "values": {"CLASS": "A",
                       "HEADLINE": ("On the newest models, AI Availability is measured on three separable components "
                                    "— Presence, Consistency and Coverage — reported side by side, from one week of "
                                    "answers."),
                       "CAL_COMPOSITE_SENTENCE": "One combined score (ADD3 | Cov* | SHRINK) passed (synthetic).",
                       "CAL_BRIDGE_SENTENCE": "SYNTHETIC bridge sentence (AIAS 3.0's W2 stand-in)."}}


def build(case, scratch, seed):
    T.all_keys = real_keys
    if scratch.exists():
        shutil.rmtree(scratch)
    scratch.mkdir(parents=True)
    root, cfg = T.make_repo(scratch, gb="PASS", seed=seed, late_stage1=True)
    # real refs (as the 4.0 CONFIG names them) on commits after the lock, as on the day
    s1 = V122_REH / case / "stage1"
    put(root, cfg["v1.22"]["stage1"], (s1 / "v122_stage1.json").read_bytes())
    put(root, cfg["v1.22"]["g_star_t5"], (s1 / "g_star_t5_v1_22.csv").read_bytes())
    put(root, cfg["preview"]["results"], json.dumps(preview_doc(root, cfg), indent=1, default=float))
    put(root, "osf/aias_3_0/outputs/aias_3_0_values.json", json.dumps(values_3_0(), indent=1, ensure_ascii=False))
    put(root, cfg["v0.45"]["verdicts"], json.dumps({"phase": "v0.45", "_synthetic": "SYNTHETIC rehearsal stand-in"}))
    cfg.pop("process_list", None)            # MQ_Concurrent reads the Mac's real process list, as on the day
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", f"SYNTHETIC day inputs ({case}): v1.22 Stage 1, Preview results, 3.0 values")
    for t in ("v1.22-stage1-scored", "aias-6-0-preview-data-locked", "v0.45-scored", "aias-3-0-data-locked"):
        git(root, "tag", "-f", t)
    cfg["v1.22"]["ref"], cfg["preview"]["ref"], cfg["v0.45"]["ref"] = ("v1.22-stage1-scored",
                                                                      "aias-6-0-preview-data-locked", "v0.45-scored")
    cfg["v1.22"]["g_stats_t5"] = None        # as the real CONFIG: v1.22 Stage 1 writes no per-unit g, o at t5 (Q4)
    cfg["v1.22"]["g_star_pool"] = None       # as the real CONFIG: no G*_pool file (SG "not computed")
    return root, cfg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("case", choices=("PASS", "FAIL"))
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--draws", type=int, default=S.N_PERM)
    ap.add_argument("--seed", type=int, default=3)
    a = ap.parse_args()
    out = a.out_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    root, cfg = build(a.case, out / "scratch_repo", a.seed)
    times = {"build_inputs_s": round(time.time() - t0, 1)}
    print(f"[{a.case}] synthetic inputs in {root} ({times['build_inputs_s']} s)", flush=True)
    results = {}
    for mode in ("calibration", "dissociation", "class"):
        t1 = time.time()
        try:
            doc = S.run(mode, root, cfg, n_perm=a.draws, n_boot=a.draws)
            results[mode] = {"ok": True, "label": doc.get("label")}
        except S.Refused as e:
            results[mode] = {"ok": False, "refused": str(e)}
        except S.Halt as e:
            results[mode] = {"ok": False, "halt": str(e)}
        times[f"{mode}_s"] = round(time.time() - t1, 1)
        print(f"[{a.case}] --{mode}: {results[mode]} ({times[f'{mode}_s']} s)", flush=True)
    od = root / cfg["out_dir"]
    files = sorted(str(p.relative_to(od)) for p in od.rglob("*") if p.is_file()) if od.exists() else []
    if od.exists():
        shutil.copytree(od, out / "outputs", dirs_exist_ok=True)
    rec = {"case": a.case, "SYNTHETIC": True, "draws": a.draws, "times": times, "results": results,
           "outputs": files, "scratch_repo": str(root),
           "refs": {k: git(root, "rev-parse", "--short", k) for k in
                    ("aias-4-0-prereg-r1^{commit}", "v1.22-stage1-scored", "v0.45-scored",
                     "aias-6-0-preview-data-locked", "aias-3-0-data-locked")}}
    (out / "scorer_run.json").write_text(json.dumps(rec, indent=1))
    print(json.dumps(rec, indent=1))


if __name__ == "__main__":
    main()
