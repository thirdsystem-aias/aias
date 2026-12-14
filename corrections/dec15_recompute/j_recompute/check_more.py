"""Independent check, part 2: v1.7 (A rows), v0.37 (D rows), v0.42 (F rows) and the v1.8
labels, published coding and combined run, with separate code (definitions read from score_v1_7.py,
score_v0_37.py, score_v0_42.py; nothing imported from them or from the Consistency recompute)."""
import json
import sys

import numpy as np
from scipy import stats

import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import recio as IO
import rankstats as ST
import v18_rebuild as V18
import waves as WV

import os as _os
OUT = _os.environ.get("RECOMPUTE_OUT") or _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "results")
TRIO = ["v0.20", "v0.21", "v0.22"]
DEFUNCT = {"Pontiac", "Oldsmobile", "Plymouth", "Mercury", "Saturn"}


def channel_counts(sub, recode):
    """{brand: {model: [cat_hits, cult_hits]}} at t1 from the phase_b CSV (channel column)."""
    brands = IO.registry_brands(sub)
    match = IO.make_matcher(brands, recode)
    out = {b: {m: [0, 0] for m in IO.PANEL} for b in brands}
    for r in IO.read_csv(IO.BASE, f"osf/v{sub[-2:]}/phase_b_results.csv"):
        if r["model"] not in IO.PANEL or r["channel"] not in ("R_cat", "R_cult"):
            continue
        j = 0 if r["channel"] == "R_cat" else 1
        for b in match(r["response_text"]):
            out[b][r["model"]][j] += 1
    return out


def recog_t1(sub):
    rec = {}
    for r in IO.read_csv(IO.BASE, f"osf/v{sub[-2:]}/phase_a_results.csv"):
        rec.setdefault(r["brand"], {})[r["model"]] = r["recognized"].strip().lower() == "yes"
    return rec


def v17_records(recode):
    recs = []
    for sub in TRIO:
        cc, rg = channel_counts(sub, recode), recog_t1(sub)
        for b in IO.registry_brands(sub):
            r = np.array([sum(cc[b][m]) for m in sorted(IO.PANEL)], float)
            mu, sd = float(r.mean()), float(np.std(r, ddof=0))
            cpc = (1.0 / (1.0 + sd / mu)) if mu >= 1.0 else None
            cp = sum(1 for v in rg.get(b, {}).values() if v)
            rc, ru = sum(cc[b][m][0] for m in IO.PANEL), sum(cc[b][m][1] for m in IO.PANEL)
            pres = float(np.mean([cp / 6 * 100, rc / 18 * 100, ru / 18 * 100]))
            recs.append({"sub": sub, "b": b, "in_market": not (sub == "v0.22" and b in DEFUNCT),
                         "cpc": cpc, "pres": pres, "mean_r": mu, "C_P": cp, "R_cat": rc, "R_cult": ru})
    return recs


def v17_stats(recs):
    d = [r for r in recs if r["in_market"] and r["cpc"] is not None]
    o = {"A01_pooled_abs_rho": abs(ST.spearman([r["cpc"] for r in d], [r["pres"] for r in d])), "n": len(d)}
    for sub in TRIO:
        s = [r for r in d if r["sub"] == sub]
        o[f"rho_{sub}"] = ST.spearman([r["cpc"] for r in s], [r["pres"] for r in s])
    o["A08_defined_share"] = len(d) / sum(1 for r in recs if r["in_market"])
    o["A09_rho_cv_meanr"] = ST.spearman([1 / r["cpc"] - 1 for r in d], [r["mean_r"] for r in d])
    return o


def v37_stats(recs, t1_metrics):
    il = {(r["sub"], r["b"]): r["R_cult"] - r["R_cat"] for r in recs}
    rows = []
    for sub in TRIO:
        for b, m in t1_metrics[sub].items():
            if m["phi"] is not None:
                rows.append((sub, il[(sub, b)], m["phi"]))
    xs, ys, gs = [], [], []
    for sub in TRIO:
        s = [r for r in rows if r[0] == sub]
        xs.append(ST.rank([r[1] for r in s])); ys.append(ST.rank([r[2] for r in s]))
    rho = float(stats.pearsonr(np.concatenate(xs), np.concatenate(ys))[0])
    return {"D01_pooled_rho_il_phi": rho, "n": len(rows)}


N3 = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]
SQ = "47f1748"


def t4_phi_n3():
    """t4 phi on N3, condition S0: per run phi_m on the three models' counts (a run counts only if each
    model answered all 6 frames of the substrate); brand value = mean over defined runs if >= 2 of 3."""
    k, ans = {}, {}
    for s in ("19", "20", "21", "22", "23"):
        for r in IO.read_csv(SQ, f"osf/v45/sensitivity/t4_SQ/coded/v{s}_phase_b.csv"):
            if r["condition"] != "S0":
                continue
            key = (r["model"], r["run"], r["substrate"])
            ans.setdefault(key, set()).add(r["call_id"])
            kb = key + (r["brand"],)
            k[kb] = k.get(kb, 0) + int(r["mentioned"])
    brands = {(kb[2], kb[3]) for kb in k}
    out = {}
    for (s, b) in brands:
        vals = []
        for run in ("1", "2", "3"):
            if any(len(ans.get((m, run, s), ())) != 6 for m in N3):
                continue
            kk = [k.get((m, run, s, b), 0) for m in N3]
            pi = sum(kk) / (6 * 3)
            if 0 < pi < 1:
                kv = np.asarray(kk, float)
                vals.append(float(((kv - 6 * pi) ** 2).sum() / (6 * pi * (1 - pi)) / 2))
        out[(s, b)] = float(np.mean(vals)) if len(vals) >= 2 else None
    return out


def centred_within(v, g):
    r = ST.within_ranks(v, g)
    for gi in ST.group_index(g):
        r[gi] = r[gi] - r[gi].mean()
    return r


def v42_phi(t3_metrics, t4):
    keys = [(s, b) for s in V18.OMNI for b in t3_metrics[s]
            if t3_metrics[s][b]["phi"] is not None and t4.get((s, b)) is not None]
    x = np.array([t3_metrics[s][b]["phi"] for s, b in keys])
    y = np.array([t4[(s, b)] for s, b in keys])
    g = np.array([s for s, _ in keys])
    rho = ST.pearson(centred_within(x, g), centred_within(y, g))
    per = {s: ST.spearman(x[g == s], y[g == s]) for s in V18.OMNI}
    label = "UNDETERMINED" if len(keys) < 40 else "FALSIFIED" if rho < 0.30 else "MARGINAL (or CONFIRMED if >= 0.50 and p < .05)"
    return {"F04_rho_pw": rho, "n": len(keys), "per_substrate": per, "label_from_rho": label}


def v18_labels(recode):
    roster = {(r["substrate"], r["brand"]): r["group"].strip()
              for r in IO.read_csv(IO.BASE, "osf/v35/data/v35_phantom_roster.csv")}
    fr, cnt, od = V18.wave_frames(V18.T1, recode)
    rows = V18.build_table(fr, cnt, od, roster)
    for r in rows:
        k = np.asarray(r["k"], float)
        r["cpc_raw"] = float(np.std(k) / k.mean()) if r["cpc_raw_def"] else None
    cv = [r for r in rows if r["cpc_raw_def"] and r["part"] != "zero"]
    rho_cv = ST.spearman([r["cpc_raw"] for r in cv], [r["mu"] for r in cv])
    nonzero = [r for r in rows if r["part"] != "zero"]
    phi_def = {(r["substrate"], r["brand"]) for r in nonzero if r["phi_def"]}
    cv_def = {(r["substrate"], r["brand"]) for r in nonzero if r["cpc_raw_def"]}
    gain = [r for r in nonzero if r["phi_def"] and not r["cpc_raw_def"]]
    full, contains = len(phi_def) == len(nonzero), cv_def <= phi_def
    pooled = V18.pooled_rho(rows, ST.TIES[0])[0]
    pj = ST.spearman([r["phi"] for r in rows if r["phi_def"] and r["J_def_flag"]],
                     [r["J_impl"] for r in rows if r["phi_def"] and r["J_def_flag"]])
    for r in rows:
        if r["J_def_flag"]:
            r["J_impl_xf"] = float(r["J_impl_x"])
    nd = V18.discordant(rows, "J_impl_xf" if ST.TIES[0] else "J_impl", ST.TIES[0])[0]
    ph = [r for r in rows if r["group"] == "phantom_analyzable" and r["phi_def"]]
    return {"B01_abs_rho_cv_mu": abs(rho_cv), "B01_n": len(cv),
            "H_CV_Reproduces": "CONFIRMED" if abs(rho_cv) >= 0.50 else "FALSIFIED",
            "pooled_197": pooled, "H_MeanIndependent": "CONFIRMED" if abs(pooled) <= 0.50 else "FALSIFIED",
            "gain": len(gain), "coverage_full": full, "contains": contains,
            "H_LowRecallDefined": "CONFIRMED" if gain and full and contains else "CHECK",
            "rho_phi_J_scored": pj, "n_discordant": nd,
            "H_PositionalDissociation_as_scored": "CONFIRMED" if abs(pj) <= 0.70 and nd >= 1 else "CHECK",
            "n_phantom_defined": len(ph), "H_PhantomSignature": "NULL" if len(ph) >= 3 else "UNDETERMINED",
            "H_GradedRecognition": "FORWARD-SPEC (fixed by design; no data path)"}


def main():
    W = WV.load()
    t4 = t4_phi_n3()
    res = {}
    for coding, recode in (("published", False), ("recode", True)):
        recs = v17_records(recode)
        for ties in (False, True):
            ST.TIES[0] = ties
            key = f"{coding}|{'ties' if ties else 'float'}"
            t1m, t3m = W[(coding, "t1")]["metrics"], W[(coding, "t3")]["metrics"]
            res[key] = {"v1.7": v17_stats(recs), "v0.37": v37_stats(recs, t1m),
                        "v0.42": v42_phi(t3m, t4), "v1.8_labels": v18_labels(recode)}
            print(key, json.dumps(res[key], default=str))
    ST.TIES[0] = False
    json.dump(res, open(f"{OUT}/check_more_results.json", "w"), indent=2, default=str)


if __name__ == "__main__":
    main()
