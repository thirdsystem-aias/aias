#!/usr/bin/env python3
"""v1.22 Stage 1 supplement: locked-text items the locked scorer does not write (written 2026-11-29, before t5).

The locked score_v1_22.py (SHA-256 f2afe835..., lock manifest) computes every verdict, GB, the sensitivities it has
inputs for and D44-D48. Four items of the locked text are not in its Stage 1 output; this script computes them with
the same imported functions, AFTER Stage 1, into outputs/stage1_supplement/. None of them is a verdict input
(section 3.7: "no verdict unless stated"; section 7: sensitivities "never change one"), so GB is untouched.

  MQ  (section 3.7) "v1.13 section 4's MQ1-MQ8 on t5 and on the pool, imported unchanged": Stage 1 reports MQ2,
      MQ3, MQ5, MQ9, MQ10 (and MQ1/MQ4 act only as drop / halt rules inside the loader). Written here: MQ1 (parsed
      answered S1 records), MQ2 and MQ4 on the full N3 answers before the drop rules, MQ6 (coupling), MQ7 (frozen
      lists vs v1.13's anchor) and MQ8 (citations vs sources), per wave and, where defined, on the pool.
  S-IL-t1 (section 7, #47): v0.37's t1 IL-Direct (osf/methodology/v1_7/data/v1_7_cpc.csv, read as v1.19's
      load_il_t1 reads it) in place of IL_b -- Stage 1 lists it "not available" because run_stage1 never loads it.
      Re-scored with score_v1_22.core exactly as its own sensitivities are (no bootstrap; HB2 by retest_leg).
  D46 per wave (section 3.6 #46): "per wave, F units named in S1 but never in S0" -- Stage 1 pools both waves.
  D48 R* column (section 3.6 #48): "R*_S1 at t4 (v1.14 Stage 1) as a column, no test" -- run_stage1 passes none.

Guard: Stage 1's output must exist; the inputs given must hash to the ones Stage 1 recorded; the tag must be on
origin (as Stage 1); outputs/stage1_supplement/ must be empty.
Usage: the same input flags as score_v1_22.py --stage 1, plus --v114-stage1 FILE and --il-t1 FILE (defaults below).
"""
import argparse
import collections
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASE = HERE.parents[1]
sys.path.insert(0, str(PHASE / "scripts"))
import score_v1_22 as S  # noqa: E402

A = S.A
IL_T1 = S.REPO / "osf/methodology/v1_7/data/v1_7_cpc.csv"
V114_STAGE1 = Path.home() / "aias/_worktrees/v1.14/osf/methodology/v1_14/outputs/stage1/stage1_v1_14.json"


def load_il_t1(path, units):
    """v1.19's load_il_t1 (S-IL-t1, B11): IL-Direct = R_cult_total - R_cat_total on the trio; pi_hat = mean_r / 6;
    keyed here on v1.13 units through (coder substrate, coder key)."""
    byc = A._by_coder(units)
    out = {}
    for r in A.read_csv(path):
        k = byc.get((r["substrate"], r["brand"]))
        if k is not None and k[0] in S.TRIO:
            out[k] = {"il": float(r["R_cult_total"]) - float(r["R_cat_total"]), "pi_hat": float(r["mean_r"]) / 6.0}
    return out


def guard(a):
    s1 = S.OUT_DIR / "stage1" / "v122_stage1.json"
    if not s1.exists():
        raise S.Refused("REFUSED: Stage 1 output does not exist (the supplement runs after Stage 1)")
    doc = json.loads(s1.read_text(encoding="utf-8"))
    want = doc.get("inputs") or {}
    have = {"t4": {"raw": S.sha256_file(a.t4), "brand_table": S.sha256_file(a.t4_brand_table)},
            "t5": {"raw": S.sha256_file(a.t5), "brand_table": S.sha256_file(a.t5_brand_table)}}
    for w in ("t4", "t5"):
        for f in ("raw", "brand_table"):
            if (want.get(w) or {}).get(f) != have[w][f]:
                raise S.Refused(f"REFUSED: {w} {f} differs from the file Stage 1 read")
    commit = S.tag_commit_on_origin(S.PREREG_TAG)
    if not commit:
        raise S.Refused(f"REFUSED: tag {S.PREREG_TAG} is not on origin")
    out = S.OUT_DIR / "stage1_supplement"
    if out.exists() and any(out.iterdir()):
        raise S.Refused(f"REFUSED: {out} is not empty")
    S._GUARD["passed"] = 1
    return doc, commit


def wave_mq(label, raw, c5_raw, coded_dir, bt_path, w, units, classes):
    records = A.read_jsonl(raw)
    if c5_raw:
        records += [dict(r, _source="C5") for r in A.read_jsonl(c5_raw)]
    recs = A.dedupe_calls(records)
    s1_all = [r for r in recs if r.get("condition") == "S1" and A.is_answered(r)]
    _, coded_b = S.read_coded(coded_dir)
    named = A.named_index(coded_b, units)
    cat_n3 = A.select_calls(recs, S.N3, "S1", "B")
    ans_n3 = A.build_answers(cat_n3, named, units, classes)
    _, stats = S.gstar(w["answers"], units)
    pi_s1 = A.pi_t4(A.read_csv(bt_path), units, "S1")
    return {"MQ1_parsed_s1_records": len(s1_all), "MQ2_full_N3": A.mq2_search_use(ans_n3, S.N3),
            "MQ4_full_N3": A.mq4_google(ans_n3), "MQ6": A.mq6_coupling(stats, pi_s1),
            "MQ8": A.mq8_citations_vs_sources(cat_n3, classes)}, pi_s1


def d46_per_wave(w, flags):
    fk = {k for k, v in flags.items() if v["F"]}
    s1 = set().union(*[a["named"] for a in w["answers"]]) if w["answers"] else set()
    return sorted(f"{k[0]}|{k[1]}" for k in fk if k in s1 and k not in w["named_s0"])


def main(argv=None):
    ap = argparse.ArgumentParser(description="v1.22 Stage 1 supplement")
    for x in ("t4", "t5"):
        ap.add_argument(f"--{x}", required=True)
        ap.add_argument(f"--{x}-coded", required=True)
        ap.add_argument(f"--{x}-brand-table", required=True)
    ap.add_argument("--t5-c5")
    ap.add_argument("--sdri", default=str(S.V113_SDRI))
    ap.add_argument("--sdri-t5")
    ap.add_argument("--draws", type=int, default=S.N_PERM)
    ap.add_argument("--il-t1", default=str(IL_T1))
    ap.add_argument("--v114-stage1", default=str(V114_STAGE1))
    a = ap.parse_args(argv)
    s1doc, commit = guard(a)
    units, classes = A.load_brand_domains(), A.load_classes()
    channels, _ = S.load_channels()
    flags = S.roster_flags(units)
    w4 = S.load_wave_real("t4", a.t4, a.t4_coded, a.t4_brand_table, units, classes, channels)
    w5 = S.load_wave_real("t5", a.t5, a.t5_coded, a.t5_brand_table, units, classes, channels, a.t5_c5)
    sdri, kg, site = S.read_sdri_cols(a.sdri, units)
    il = S.il_from_coded(w4["coded_b"], channels, units, S.N3, w4["excluded"])
    inp = {"units": units, "flags": flags, "il": il, "sdri": sdri, "sdri_kg": kg, "sdri_site": site,
           "sdri_t5": A.read_sdri(a.sdri_t5, units) if a.sdri_t5 else None, "waves": {"t4": w4, "t5": w5}}
    mq4, pi4 = wave_mq("t4", a.t4, None, a.t4_coded, a.t4_brand_table, w4, units, classes)
    mq5, pi5 = wave_mq("t5", a.t5, a.t5_c5, a.t5_coded, a.t5_brand_table, w5, units, classes)
    gp, stp = S.gstar(w4["answers"] + w5["answers"], units)
    anchor_path = A.ANCHOR
    anchor = json.loads(Path(anchor_path).read_text(encoding="utf-8")) if Path(anchor_path).exists() else None
    mq = {"t4": mq4, "t5": mq5,
          "pool": {"MQ6": A.mq6_coupling(stp, S._mean_waves(pi4, pi5)), "MQ8": "per wave (records are per wave)"},
          "MQ7_frozen_lists": A.mq7_frozen_lists(anchor) if anchor else {"status": f"{anchor_path} not found"}}
    out = {"phase": S.PHASE_ID, "stage": "1-supplement", "prereg_tag": S.PREREG_TAG, "prereg_commit": commit,
           "stage1_sha256": S.sha256_file(S.OUT_DIR / "stage1" / "v122_stage1.json"),
           "stage1_GB": s1doc["verdicts"]["GB"], "note": "no verdict or GB is computed or changed here", "MQ": mq,
           "D46_search_surfaced_per_wave": {"t4": d46_per_wave(w4, flags), "t5": d46_per_wave(w5, flags)}}
    if Path(a.il_t1).exists():
        il_t1 = load_il_t1(a.il_t1, units)
        r = S.core(inp, a.draws, 0, {"il": il_t1}, hb2_full=False)
        base = s1doc["verdicts"]
        out["S-IL-t1"] = {"file": str(a.il_t1), "sha256": S.sha256_file(a.il_t1), "units": len(il_t1),
                          "verdicts": r.get("verdicts"),
                          "verdict_changes": {h: [v, base.get(h)] for h, v in (r.get("verdicts") or {}).items()
                                              if base.get(h) is not None and v != base[h]}}
    else:
        out["S-IL-t1"] = {"status": f"{a.il_t1} not found"}
    if Path(a.v114_stage1).exists():
        src = A.load_ranking_source(a.v114_stage1, "S1")
        rstar = A.ranking_map(src, units)
        P1 = S._mean_waves(w4["P"]["S1"], w5["P"]["S1"])
        out["D48_with_R_star_S1_t4"] = dict(S.d48(gp, P1, rstar), _source={"file": src["file"], "sha256": src["sha256"]})
    else:
        out["D48_with_R_star_S1_t4"] = {"status": f"{a.v114_stage1} not found"}
    out["written_utc"] = datetime.now(timezone.utc).isoformat()
    out["script_sha256"] = S.sha256_file(__file__)
    S.write_json(S.OUT_DIR / "stage1_supplement" / "v122_stage1_supplement.json", out)
    print(json.dumps({"S-IL-t1": (out["S-IL-t1"].get("verdict_changes") if isinstance(out["S-IL-t1"], dict) else None),
                      "MQ7": "ok" if anchor else "anchor missing", "written": "stage1_supplement"}, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
