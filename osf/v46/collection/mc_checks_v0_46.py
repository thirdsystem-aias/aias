#!/usr/bin/env python3
"""mc_checks_v0_46.py -- v0.46 (#76): the outcome-neutral checks still pending after coding (section 5.6), computed
with the locked scorer's OWN functions (score_v0_46.make_cfg, drop_rules, checks), without running the scorer and
without any test of H1-H5 (run_tests, sensitivities and descriptives are not called). NO MODEL IS CALLED.

Inputs the locked score() does not pass to make_cfg are supplied here from the files, as section 5.4 / 5.6 define them:
  predictor_answered  per model: answered predictor calls (status ok, non-empty text) / 168 designed (96 A + 72 B)
  recalled_by_all     per category: at least one live unit with >= 1 Phase B mention by every panel model
                      (v0.42 coded Phase B tables, condition S0, runs 1-3)
MC_Judge: the judge record names J1's winner and J1's verdict passes. MC_Complete over all 1,260 calls from the raw file.

Usage: python3 osf/v46/collection/mc_checks_v0_46.py --out osf/v46/data/v46_mc_checks.json
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "osf" / "v46" / "scripts"))
import score_v0_46 as S  # noqa: E402
import build_probes_v0_46 as B  # noqa: E402

D = ROOT / "osf" / "v46" / "data"
SUB_CAT = {"v0.20": "skincare", "v0.21": "cosmetics", "v0.22": "cars", "v0.23": "spirits"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--coded", default=str(D / "coded" / "v46_choices_coded.jsonl"))
    ap.add_argument("--predictors", default=str(D / "coded" / "v46_predictors.csv"))
    ap.add_argument("--raw", default=str(D / "v46_raw.jsonl"))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    coded = S.read_jsonl(a.coded)
    pred = S.read_predictors(a.predictors)
    raw = S.read_jsonl(a.raw)
    models = sorted({S.mkey(r) for r in coded})          # as score() does
    live = B.live_units()
    out = {"models": models, "inputs": {"coded": a.coded, "predictors": a.predictors, "raw": a.raw}}

    # live units without P (would leave the unit out of the percentiles)
    out["live_units_without_P"] = [f"{c}/{b}" for c, bs in live.items() for b in bs
                                   if (pred.get((c, b)) or {}).get("P") is None]
    out["live_units_rated"] = {c: sum((pred.get((c, b)) or {}).get("R_star") is not None for b in bs)
                               for c, bs in live.items()}

    # MC_Complete over all 1,260 calls
    ans = [r for r in raw if r.get("status") == "ok" and (r.get("text") or "").strip()]
    out["MC_Complete_all"] = {"answered_nonempty": len(ans), "designed": 1260, "share": len(ans) / 1260,
                              "threshold": ">= 0.98", "pass": len(ans) / 1260 >= 0.98}

    # predictor blocks answered per model (section 5.4: below 90% drops the model from every test)
    pa = {}
    for m in models:
        rs = [r for r in raw if r.get("part") == "predictor" and r.get("model") == m]
        ok = [r for r in rs if r.get("status") == "ok" and (r.get("text") or "").strip()
              and S.C.served_ok(r.get("model"), r.get("served_model"))]
        pa[m] = len(ok) / 168
    out["predictor_answered"] = pa

    # recalled by every model: Phase B mentions per (category, brand, model)
    key2name = {}
    with open(a.predictors, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            key2name[(r["substrate"], r["unit_key"])] = (r["category"], r["brand"])
    ment = defaultdict(int)
    for sub in ("v20", "v21", "v22", "v23"):
        with open(D / "coded" / f"{sub}_phase_b.csv", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["condition"] != "S0":
                    continue
                cb = key2name.get((r["substrate"], r["brand"]))
                if cb:
                    ment[(cb[0], cb[1], r["model"])] += int(r["mentioned"])
    rba, rba_units = {}, {}
    for c, bs in live.items():
        us = [b for b in bs if all(ment[(c, b, m)] > 0 for m in models)]
        rba[c] = bool(us)
        rba_units[c] = us
    out["recalled_by_every_model_units"] = rba_units

    cfg = S.make_cfg(pred, models, predictor_answered=pa, recalled_by_all=rba)
    drops, shares = S.drop_rules(coded, cfg)
    out["categories"] = cfg["cats"]
    out["spirits_left_out"] = cfg["spirits_out"]
    out["drops"] = drops
    out["shares"] = {f"{k[0]}/{k[1]}": v for k, v in shares.items()}
    out["checks"] = S.checks(coded, cfg, shares)

    # MC_Judge
    jr = json.loads((D / "coded" / "v23_judge_v0_46.json").read_text(encoding="utf-8"))
    j1 = json.loads((ROOT / "osf" / "v45" / "data" / "judge_parity_J1_v0_45.json").read_text(encoding="utf-8"))
    out["MC_Judge"] = {"judge_used": jr["judge"], "j1_winner": j1.get("judge"),
                       "j1_pass": bool((j1.get("verdict") or {}).get("pass")),
                       "pass": jr["judge"] == j1.get("judge") and bool((j1.get("verdict") or {}).get("pass"))}
    Path(a.out).write_text(json.dumps(out, indent=1, sort_keys=True, default=str, ensure_ascii=False),
                           encoding="utf-8")
    print(json.dumps(out, indent=1, sort_keys=True, default=str, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
