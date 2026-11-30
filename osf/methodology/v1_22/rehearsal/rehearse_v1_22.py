#!/usr/bin/env python3
"""v1.22 rehearsal driver: the LOCKED scorer's real-data Stage 1 path (score_v1_22.main --stage 1 -> run_stage1 ->
load_wave_real, B-P0..B-P3, stage1, sensitivities, outputs) on SYNTHETIC files in the real schemas.

SYNTHETIC ONLY. The locked scorer is imported unchanged; this driver replaces exactly three things, each recorded in
the output's guard block and in REHEARSAL_SUBSTITUTIONS.json:
  1. guard_stage: the origin lookup of tag v1.22-prereg-r1 is replaced by the LOCAL tag (no network); v0.45's
     acquisition tag and scored commit, which do not exist yet, are not required. Everything else of the guard runs:
     the anchor names the tag's commit, the section-1 route (decision record) is RUN, the output folder is empty,
     B-P0 (hashes of v1.13's scorer and frozen lists, v1.19's roster).
  2. paper_a_verdict: reads the SYNTHETIC Paper A document of the case (so that B-P1 runs on the synthetic t4).
  3. OUT_DIR: rehearsal/out/<case>/ instead of osf/methodology/v1_22/outputs/ (the real folder stays empty).

Usage: python3 rehearse_v1_22.py --case-dir synthetic/PASS --out out/PASS [--draws 10000] [--gap-b 500]
       [--sdri-t5 FILE]
"""
import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASE = HERE.parent
sys.path.insert(0, str(PHASE / "scripts"))
import score_v1_22 as S  # noqa: E402

MARK = "SYNTHETIC v1.22 rehearsal output -- not a v1.22 result"


def make_guard(substitutions):
    def rehearsal_guard(stage, v045_scored_commit=None, t6_tags=()):
        commit = (S.git("rev-parse", f"{S.PREREG_TAG}^{{commit}}") or b"").decode().strip()
        if not commit:
            raise S.Refused(f"REFUSED (rehearsal): local tag {S.PREREG_TAG} missing")
        if json.loads(S.ANCHOR.read_text(encoding="utf-8")).get("commit") != commit:
            raise S.Refused("REFUSED (rehearsal): anchor does not name the tag's commit")
        verdict, _ = S.paper_a_verdict()
        route = S.paper_b_route(verdict, S.read_decision())
        if route != "RUN":
            raise S.Refused(f"NOT RUN: route {route}")
        out = S.OUT_DIR / f"stage{stage}"
        if out.exists() and any(out.iterdir()):
            raise S.Refused(f"REFUSED: {out} is not empty (each stage runs once).")
        b_p0 = S.b_p0()
        S._GUARD["passed"] = stage
        return {"prereg_commit": commit, "route": route, "B-P0": b_p0, "rehearsal_substitutions": substitutions}
    return rehearsal_guard


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--case-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--draws", type=int, default=S.N_PERM)
    ap.add_argument("--gap-b", type=int, default=S.GAP_B)
    ap.add_argument("--sdri-t5")
    a = ap.parse_args(argv)
    cd, out = Path(a.case_dir).resolve(), Path(a.out).resolve()
    subs = ["origin lookup of v1.22-prereg-r1 -> local tag (no network)",
            "v0.45-acquisition-locked and v0.45's scored commit not required (they do not exist before t5)",
            f"Paper A verdict document -> {cd / 'paper_a_verdicts_SYNTHETIC.json'}",
            f"OUT_DIR -> {out}"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "REHEARSAL_SUBSTITUTIONS.json").write_text(json.dumps({"_synthetic": MARK, "substitutions": subs},
                                                                 indent=1), encoding="utf-8")
    S.OUT_DIR = out
    orig = S.paper_a_verdict
    syn = cd / "paper_a_verdicts_SYNTHETIC.json"
    S.paper_a_verdict = lambda path=syn: orig(path)
    S.guard_stage = make_guard(subs)
    argv1 = ["--stage", "1",
             "--t4", str(cd / "t4/t4_raw.jsonl"), "--t4-coded", str(cd / "t4/coded"),
             "--t4-brand-table", str(cd / "t4/_brand_table/v42_brand_table_SYNTHETIC.csv"),
             "--t5", str(cd / "t5/t5_raw.jsonl"), "--t5-coded", str(cd / "t5/coded"),
             "--t5-brand-table", str(cd / "t5/_brand_table/t5_brand_table_SYNTHETIC.csv"),
             "--probes-t4", str(cd / "probes/probes_t4.jsonl"), "--probes-t5", str(cd / "probes/probes_t5.jsonl"),
             "--v045-unit-table", str(cd / "t5/_score/v45_unit_table.csv"), "--v045-scored-commit", "SYNTHETIC",
             "--draws", str(a.draws), "--gap-b", str(a.gap_b)]
    if a.sdri_t5:
        argv1 += ["--sdri-t5", str(Path(a.sdri_t5).resolve())]
    t0 = time.time()
    rc = S.main(argv1)
    secs = round(time.time() - t0, 1)
    p = out / "stage1" / "v122_stage1.json"
    doc = json.loads(p.read_text(encoding="utf-8"))
    doc["_synthetic"] = MARK
    p.write_text(json.dumps(doc, indent=2), encoding="utf-8")
    summ = {"_synthetic": MARK, "case_dir": str(cd), "exit": rc, "seconds_stage1": secs, "draws": a.draws,
            "gap_b": a.gap_b, "finished_utc": datetime.now(timezone.utc).isoformat(), "verdicts": doc["verdicts"],
            "parity": {k: (v if isinstance(v, str) else v.get("passed")) for k, v in doc["parity"].items()},
            "rated": doc["results"]["rated"], "labels": doc["labels"],
            "HB1_legs": [(l["condition"], l["rho_w"], l["n"]) for l in doc["results"].get("HB1", {}).get("legs", [])],
            "HB2": {k: doc["results"].get("HB2", {}).get(k) for k in ("rho_pw", "p_perm_one_sided", "n", "verdict")},
            "HB3": {k: doc["results"].get("HB3", {}).get(k) for k in ("rel3", "p", "verdict")},
            "HB4_legs": [(l["condition"], l["rho_w"], l["n"]) for l in doc["results"].get("HB4", {}).get("legs", [])],
            "verdict_changes": doc.get("verdict_changes"),
            "sensitivities_not_available": (doc.get("sensitivities") or {}).get("_not_available"),
            "files": sorted(x.name for x in (out / "stage1").iterdir())}
    # Supplement (postlock/scripts/stage1_supplement_v1_22.py), with the origin lookup replaced by the local tag
    sys.path.insert(0, str(PHASE / "postlock" / "scripts"))
    import stage1_supplement_v1_22 as SUP  # noqa: E402
    S.tag_commit_on_origin = lambda tag: (S.git("rev-parse", f"{tag}^{{commit}}") or b"").decode().strip() or None
    sup_argv = [x for x in argv1 if x not in ("--stage", "1")]
    drop = {"--probes-t4", "--probes-t5", "--v045-unit-table", "--v045-scored-commit", "--gap-b"}
    clean, i = [], 0
    while i < len(sup_argv):
        if sup_argv[i] in drop:
            i += 2
            continue
        clean.append(sup_argv[i])
        i += 1
    t1 = time.time()
    SUP.main(clean)
    summ["seconds_supplement"] = round(time.time() - t1, 1)
    sp = out / "stage1_supplement" / "v122_stage1_supplement.json"
    sdoc = json.loads(sp.read_text(encoding="utf-8"))
    sdoc["_synthetic"] = MARK
    sp.write_text(json.dumps(sdoc, indent=2), encoding="utf-8")
    summ["supplement"] = {"S-IL-t1_changes": (sdoc.get("S-IL-t1") or {}).get("verdict_changes"),
                          "MQ7": {k: v.get("match") for k, v in (sdoc["MQ"].get("MQ7_frozen_lists") or {}).items()
                                  if isinstance(v, dict)},
                          "D48_R_star": "R_star_S1_t4_column" in (sdoc.get("D48_with_R_star_S1_t4") or {})}
    (out / "rehearsal_summary.json").write_text(json.dumps(S._jsonable(summ), indent=1, default=str),
                                                encoding="utf-8")
    print(json.dumps(S._jsonable(summ), default=str))
    return rc


if __name__ == "__main__":
    sys.exit(main())
