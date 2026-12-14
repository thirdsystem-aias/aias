"""Five rows of the Consistency recompute table (D06, E18, F23, G04, H05), checked with separate code.
E18 and G04 come out of check_waves.py (check_waves_results.json); this script computes D06
(v0.37 per-category rho, automotive), F23 (v0.42 Presence across generation, automotive) and H05
(v0.30 raw CV-CPC against recognition level, skincare). Definitions read from score_v0_37.py,
score_v0_42.py and score_v30.py at their locked commits; own code."""
import json
import sys

import numpy as np

import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import recio as IO
import rankstats as ST
import waves as WV
import check_more as CM

import os as _os
OUT = _os.environ.get("RECOMPUTE_OUT") or _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "results")


def d06(recs, t1m):
    il = {r["b"]: r["R_cult"] - r["R_cat"] for r in recs if r["sub"] == "v0.22"}
    s = [(il[b], m["phi"]) for b, m in t1m["v0.22"].items() if m["phi"] is not None]
    return {"rho": ST.spearman([a for a, _ in s], [p for _, p in s]), "n": len(s)}


def f23(t3m):
    k, ans = {}, {}
    for r in IO.read_csv(CM.SQ, "osf/v45/sensitivity/t4_SQ/coded/v22_phase_b.csv"):
        if r["condition"] != "S0" or r["model"] not in CM.N3:
            continue
        ans.setdefault((r["model"], r["run"]), set()).add(r["call_id"])
        k[r["brand"]] = k.get(r["brand"], 0) + int(r["mentioned"])
    den = sum(len(v) for v in ans.values())
    bs = list(t3m["v0.22"])
    x = [t3m["v0.22"][b]["pi_hat"] for b in bs]
    y = [k.get(b, 0) / den for b in bs]
    return {"rho": ST.spearman(x, y), "n": len(bs), "answered_calls": den}


def h05(recode):
    """v0.30 skincare: s = hits/frames per model; defined iff 0 < mu < 0.98; cpc_raw = sd/mu;
    L = recognition count C_P; rho_raw = Spearman(cpc_raw, L) over defined brands."""
    sub = "v0.20"
    brands = IO.registry_brands(sub)
    match = IO.make_matcher(brands, recode)
    rows = [r for r in IO.read_csv(IO.BASE, "osf/v20/phase_b_results.csv") if r["model"] in IO.PANEL]
    frames = {m: {r["frame_id"] for r in rows if r["model"] == m} for m in IO.PANEL}
    hits = {b: {m: 0 for m in IO.PANEL} for b in brands}
    for r in rows:
        for b in match(r["response_text"]):
            hits[b][r["model"]] += 1
    rec = CM.recog_t1(sub)
    cpc, L = [], []
    for b in brands:
        s = np.array([hits[b][m] / len(frames[m]) for m in IO.PANEL], float)
        mu = float(s.mean())
        if mu == 0.0 or mu >= 0.98:
            continue
        cpc.append(float(np.std(s, ddof=0)) / mu)
        L.append(sum(1 for m in IO.PANEL if rec.get(b, {}).get(m, False)))
    return {"rho": ST.spearman(cpc, L), "n": len(cpc)}


def main():
    W = WV.load()
    waves = json.load(open(f"{OUT}/check_waves_results.json"))
    res = {}
    for coding, recode in (("published", False), ("recode", True)):
        recs = CM.v17_records(recode)
        for ties in (False, True):
            ST.TIES[0] = ties
            key = f"{coding}|{'ties' if ties else 'float'}"
            wv = waves[key]
            res[key] = {"D06": d06(recs, W[(coding, "t1")]["metrics"]),
                        "E18": wv["v0.41"]["E18_phantom_retained"],
                        "F23": f23(W[(coding, "t3")]["metrics"]),
                        "G04": wv["v1.9_stage2_and_aias2"]["C07_cstar_retest_t2_t3"],
                        "H05": h05(recode)}
            print(key, json.dumps(res[key]))
    ST.TIES[0] = False
    json.dump(res, open(f"{OUT}/check_draws_results.json", "w"), indent=2)


if __name__ == "__main__":
    main()
