"""Independent check: v0.41 and v1.9 Stage-2 / AIAS 2.0 values, published coding and the
combined run (ties rule + apostrophe re-code), from a separate three-wave extraction (waves).
Definitions read from score_v41.py and score_v1_9.py at 94f6618; nothing imported from them."""
import json
import sys

import numpy as np

import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import recio as IO
import rankstats as ST
import v19_candidates as V19
import waves as WV

OMNI = ["v0.19", "v0.20", "v0.21", "v0.22", "v0.23"]
import os as _os
OUT = _os.environ.get("RECOMPUTE_OUT") or _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "results")


def ordered(metrics):
    """Brand order as the locked extractors give it (registry order; v0.19/v0.23 sorted)."""
    return {s: ({b: metrics[s][b] for b in sorted(metrics[s])} if s in ("v0.19", "v0.23") else metrics[s])
            for s in OMNI}


def reproduce_three_wave(W):
    ref = IO.read_csv(IO.BASE, "osf/v41/v41_three_wave_table.csv")
    bad, dphi, dJ, n = [], 0.0, 0.0, 0
    for r in ref:
        m = W[("published", r["wave"])]["metrics"][r["substrate"]][r["brand"]]
        n += 1
        if json.loads(r["k_per_model"]) != m["k"] or int(r["C_P"]) != m["C_P"]:
            bad.append((r["substrate"], r["brand"], r["wave"]))
        if r["phi"] not in ("", "None") and m["phi"] is not None:
            dphi = max(dphi, abs(float(r["phi"]) - m["phi"]))
        elif (r["phi"] in ("", "None")) != (m["phi"] is None):
            bad.append((r["substrate"], r["brand"], r["wave"], "phi"))
        if r["J"] not in ("", "None"):
            dJ = max(dJ, abs(float(r["J"]) - m["J_scored"]))
    return {"rows": n, "mismatches": bad, "max_abs_diff_phi": dphi, "max_abs_diff_J": dJ}


def pairs(wa, wb, key="phi"):
    xs, ys, gs, keys = [], [], [], []
    for s in OMNI:
        for b in wa[s]:
            if b in wb[s] and wa[s][b][key] is not None and wb[s][b][key] is not None:
                xs.append(wa[s][b][key]); ys.append(wb[s][b][key]); gs.append(s); keys.append((s, b))
    return np.array(xs), np.array(ys), np.array(gs), keys


def v41(w1, w2, w3, with_p=True):
    o = {}
    x, y, g, keys = pairs(w2, w3)
    o["E01_phi_retest_t2_t3"], o["E01_n"] = ST.spearman(x, y), len(x)
    loso = {s: ST.spearman(x[g != s], y[g != s]) for s in OMNI}
    o["E05_loso_min"], o["E06_loso_max"] = min(loso.values()), max(loso.values())
    per = {}
    for s in OMNI:
        bs = [b for b in w2[s] if b in w3[s]]
        per[s] = ST.spearman([w2[s][b]["pi_hat"] for b in bs], [w3[s][b]["pi_hat"] for b in bs])
    o["presence_per_substrate_t2_t3"] = per
    rows = [(s, b, w1[s][b]["phi"], w2[s][b]["phi"], w3[s][b]["phi"]) for s in OMNI for b in w1[s]
            if b in w2[s] and b in w3[s] and None not in (w1[s][b]["phi"], w2[s][b]["phi"], w3[s][b]["phi"])]
    v1, v2, v3 = (np.array([r[i] for r in rows], float) for i in (2, 3, 4))
    o["E09_D_phi"] = ST.spearman(v1, v2) - ST.spearman(v1, v3)
    o["D_phi_parts"] = [ST.spearman(v1, v2), ST.spearman(v1, v3), len(rows)]
    pr = [(s, b, w1[s][b]["pi_hat"], w2[s][b]["pi_hat"], w3[s][b]["pi_hat"]) for s in OMNI for b in w1[s]
          if b in w2[s] and b in w3[s]]
    gp = np.array([r[0] for r in pr])
    p1, p2, p3 = (np.array([r[i] for r in pr], float) for i in (2, 3, 4))
    o["E12_D_recall"] = ST.pw_rho(p1, p2, gp) - ST.pw_rho(p1, p3, gp)
    phi2 = [w2[s][b]["phi"] for s, b in keys]; phi3 = [w3[s][b]["phi"] for s, b in keys]
    pi2 = [w2[s][b]["pi_hat"] for s, b in keys]; pi3 = [w3[s][b]["pi_hat"] for s, b in keys]
    dphi = ST.within_pct(phi3, g) - ST.within_pct(phi2, g)
    dpi = ST.within_pct(pi3, g) - ST.within_pct(pi2, g)
    o["E15_drift_rho"] = ST.spearman(dphi, dpi)
    if with_p:
        o["E16_drift_p_two_sided"] = ST.perm_p(dphi, dpi, g, o["E15_drift_rho"], 410044, "two")
    o["E17_baseline_t2"] = ST.spearman(ST.within_pct(phi2, g), ST.within_pct(pi2, g))
    ph = [(s, b) for s in OMNI for b in w2[s] if b in w3[s] and np.mean(w2[s][b]["k"]) < 1.0]
    o["E18_phantom_retained"] = [sum(1 for s, b in ph if np.mean(w3[s][b]["k"]) < 1.0), len(ph)]
    return o


SPEC = ("C_phi", "FLOOR", "ADD")


def keyed(rows):
    return {(x["s"], x["b"]): x for x in rows}


def rho_rows(rows, a, b):
    r = [x for x in rows if x[a] is not None and x[b] is not None]
    return ST.pw_rho([x[a] for x in r], [x[b] for x in r], [x["s"] for x in r]), len(r)


def retest(ra, rb, field):
    kb = keyed(rb)
    pr = [(x, kb[(x["s"], x["b"])]) for x in ra if (x["s"], x["b"]) in kb
          and x[field] is not None and kb[(x["s"], x["b"])][field] is not None]
    return ST.pw_rho([a[field] for a, _ in pr], [b[field] for _, b in pr], [a["s"] for a, _ in pr]), len(pr)


def perm_within(r2, r3, g, obs, seed, draws=10_000):
    rng = np.random.default_rng(seed)
    gidx = ST.group_index(g)
    idx = np.arange(len(r3))
    hits = 0
    for _ in range(draws):
        for gi in gidx:
            idx[gi] = rng.permutation(gi)
        hits += ST.pearson(r2, r3[idx]) >= obs - 1e-12
    return (hits + 1) / (draws + 1)


def frame_null_cstar(w2, t3raw, obs, seed=190020, draws=10_000):
    """Within-frame model-shuffle null for C* (C_phi + FLOOR), as described in score_v1_9.py."""
    kept = list(IO.PANEL)
    rng = np.random.default_rng(seed)
    prep = []
    for s in OMNI:
        frames = t3raw["frames"][s]
        fr = sorted({f for b in frames.values() for m, fs in b.items() if m in kept for f in fs}, key=str)
        fidx = {f: i for i, f in enumerate(fr)}
        units = []
        for b in t3raw["counts"][s]:
            if b not in w2[s]:
                continue
            c2 = V19.c_star(w2[s][b], "C_phi", "FLOOR", "scored", False)
            if c2 is None:
                continue
            hits = [(kept.index(m), fidx[f]) for m, fs in frames.get(b, {}).items() if m in kept for f in fs]
            cp = int(sum(t3raw["recog"][s].get(b, [0] * 6)))
            units.append((c2, np.array(hits, int).reshape(-1, 2), cp))
        prep.append((s, len(fr), units))
    nulls = []
    for _ in range(draws):
        xs, ys, gs = [], [], []
        for s, nf, units in prep:
            perm = np.array([rng.permutation(len(kept)) for _ in range(nf)]).reshape(nf, len(kept))
            for c2, hits, cp in units:
                k = np.zeros(len(kept), int)
                if len(hits):
                    np.add.at(k, perm[hits[:, 1], hits[:, 0]], 1)
                import v18_rebuild as V18
                phi, pi, _ = V18.phi_of(list(k))
                c3 = V19.c_star({"k": list(k), "pi_hat": pi, "phi": phi, "C_P": cp,
                                 "J_scored": None, "J_scored_x": None, "J_def_x": None, "J_adj_x": None},
                                "C_phi", "FLOOR", "scored", False)
                if c3 is not None:
                    xs.append(c2); ys.append(c3); gs.append(s)
        nulls.append(ST.pw_rho(xs, ys, gs))
    nulls = np.array([x for x in nulls if np.isfinite(x)])
    p = (np.sum(nulls >= obs - 1e-12) + 1) / (len(nulls) + 1)
    return {"p_frame": float(p), "null_mean": float(nulls.mean()),
            "null_p95": float(np.percentile(nulls, 95)), "draws": int(len(nulls))}


def v19s2(W, coding, with_null=True):
    w1, w2, w3 = (ordered(W[(coding, t)]["metrics"]) for t in ("t1", "t2", "t3"))
    r1, r2, r3 = (V19.unit_table(w, SPEC, "scored", False) for w in (w1, w2, w3))
    o = {}
    k3 = keyed(r3)
    prs = [(x, k3[(x["s"], x["b"])]) for x in r2 if (x["s"], x["b"]) in k3]
    g = np.array([a["s"] for a, _ in prs])
    rp2 = ST.within_ranks([a["P"] for a, _ in prs], g)
    rp3 = ST.within_ranks([b["P"] for _, b in prs], g)
    o["C05_presence_retest_t2_t3"], o["C05_n"] = ST.pearson(rp2, rp3), len(prs)
    o["C13_noComposite_rho_A_P_t3"], _ = rho_rows(r3, "A", "P")
    o["C03_dissociation_t3"], o["C03_n"] = rho_rows(r3, "C", "P")
    o["C07_cstar_retest_t2_t3"], o["C07_n"] = retest(r2, r3, "C")
    o["C01_coupling_t1"], o["C01_n"] = rho_rows(r1, "C", "P")
    o["C02_coupling_t2"], o["C02_n"] = rho_rows(r2, "C", "P")
    o["C04_presence_retest_t1_t2"], _ = retest(r1, r2, "P")
    o["C06_cstar_retest_t1_t2"], o["C06_n"] = retest(r1, r2, "C")
    o["rated"] = [sum(1 for x in r if x["C"] is not None) for r in (r1, r2, r3)]
    if with_null:
        o["presence_p_perm"] = perm_within(rp2, rp3, g, o["C05_presence_retest_t2_t3"], 190019)
        o["frame_null"] = frame_null_cstar(w2, W[(coding, "t3")], o["C07_cstar_retest_t2_t3"])
        rP, pP = o["C05_presence_retest_t2_t3"], o["presence_p_perm"]
        o["H_Presence_Score_Reliability"] = ("CONFIRMED" if rP >= 0.80 and pP < .05 else
                                             "FALSIFIED" if rP < 0.60 or pP >= .05 else "MARGINAL")
        rC, pf = o["C07_cstar_retest_t2_t3"], o["frame_null"]["p_frame"]
        o["H_Consistency_Reliability"] = ("CONFIRMED" if rC >= 0.50 and pf < .05 else
                                          "FALSIFIED" if rC < 0.30 or pf >= .05 else "MARGINAL")
    d = abs(o["C03_dissociation_t3"])
    o["H_Dissociation_t3"] = "CONFIRMED" if d <= 0.30 else "FALSIFIED" if d >= 0.50 else "MARGINAL"
    return o


def main():
    W = WV.load()
    res = {"three_wave_reproduction": reproduce_three_wave(W)}
    print("three-wave reproduction:", res["three_wave_reproduction"])
    for coding in ("published", "recode"):
        for ties in (False, True):
            ST.TIES[0] = ties
            key = f"{coding}|{'ties' if ties else 'float'}"
            w1, w2, w3 = (ordered(W[(coding, t)]["metrics"]) for t in ("t1", "t2", "t3"))
            res[key] = {"v0.41": v41(w1, w2, w3), "v1.9_stage2_and_aias2": v19s2(W, coding)}
            print(key, json.dumps(res[key], default=str))
    ST.TIES[0] = False
    json.dump(res, open(f"{OUT}/check_waves_results.json", "w"), indent=2, default=str)


if __name__ == "__main__":
    main()
