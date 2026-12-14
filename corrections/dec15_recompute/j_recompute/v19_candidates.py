"""v1.9 Stage-1 candidate table (8 candidates, K1-K3 at t1 and t2, t1->t2 retests)
recomputed with my own code, under J as scored and under the J v1.8 registered (J_def; and the
chance-corrected J_adj as a side reading), for the published coding and the combined run
(ties rule + apostrophe re-code). Question answered: would any candidate label change?

Definitions transcribed from osf/methodology/v1_9/scripts/score_v1_9.py and score_v41.py at
94f6618 (read, not imported). Data read with git show at 94f6618.
"""
import json
import sys
from fractions import Fraction

import numpy as np
from scipy import stats

import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import recio as IO
from recio import PANEL, M, F
import v18_rebuild as V18

import os as _os
OUT = _os.environ.get("RECOMPUTE_OUT") or _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "results")
PA = {"t1": {"v0.19": "osf/v19/phase_a_results.csv", "v0.20": "osf/v20/phase_a_results.csv",
             "v0.21": "osf/v21/phase_a_results.csv", "v0.22": "osf/v22/phase_a_results.csv",
             "v0.23": "osf/v23/data/v23_phase_a_scored.json"},
      "t2": {s: f"osf/v34/data/v{s[-2:]}/phase_a_results.csv" for s in ("v0.19", "v0.20", "v0.21", "v0.22")}
      | {"v0.23": "osf/v34/data/v23/v23_phase_a_scored.json"},
      "t3": {s: f"osf/v41/data/v{s[-2:]}/phase_a_results.csv" for s in ("v0.19", "v0.20", "v0.21", "v0.22")}
      | {"v0.23": "osf/v41/data/v23/v23_phase_a_scored.json"}}
PB = {"t1": V18.T1, "t2": V18.T2,
      "t3": {s: f"osf/v41/data/v{s[-2:]}/phase_b_results.csv" for s in ("v0.19", "v0.20", "v0.21", "v0.22")}
      | {"v0.23": "osf/v41/data/v23/v23_phase_b_scored.json"}}
KAPPA, C0, N_FLOOR, K1_MAX, K2_MAX, K3_SLACK = 6, 50.0, 6, 0.50, 0.95, 5.0
PHI_MAX = F * M / (M - 1)
CANDS = [(c, l, f) for c in ("C_phi", "C_phiJ") for l in ("FLOOR", "SHRINK") for f in ("ADD", "MOD")]


def recog(paths):
    out = {}
    for sub, p in paths.items():
        agg = {}
        if sub == "v0.19":
            for r in IO.read_csv(IO.BASE, p):
                if r["panel_model"] in PANEL:
                    agg.setdefault(r["brand"], {})[r["panel_model"]] = 1 if str(r["recognition_yes"]).strip() == "1" else 0
        elif sub == "v0.23":
            for r in IO.read_json(IO.BASE, p):
                if r.get("model_id") in PANEL:
                    lvl = str(r.get("r_level", "")).strip().upper()
                    agg.setdefault(r["brand_id"], {})[r["model_id"]] = 0 if lvl in ("", "R0", "NONE") else 1
        else:
            for r in IO.read_csv(IO.BASE, p):
                if r["model"] in PANEL:
                    agg.setdefault(r["brand"], {})[r["model"]] = 1 if str(r["recognized"]).strip().lower() == "yes" else 0
        out[sub] = {b: [agg[b].get(m, 0) for m in PANEL] for b in agg}
    return out


def wave(tag, recode):
    """{sub: {brand: metrics}} with J as scored (v0.41 model order), J_def, J_adj (exact)."""
    IO.FIRST_MENTION_ORDER[0] = True
    fr, cnt, od = V18.wave_frames(PB[tag], recode)
    IO.FIRST_MENTION_ORDER[0] = False
    rg = recog(PA[tag])
    out = {}
    for sub in V18.OMNI:
        out[sub] = {}
        for b, k in cnt[sub].items():
            phi, pi, part = V18.phi_of(k)
            jp = V18.j_parts(fr[sub].get(b, {}), od[sub].get(b, []))
            m = {"k": k, "pi_hat": pi, "phi": phi, "C_P": int(sum(rg[sub].get(b, [0] * M))),
                 "J_scored": None, "J_scored_x": None, "J_def_x": None, "J_adj_x": None}
            if jp:
                m.update({"J_scored": jp["J_impl"], "J_scored_x": jp["J_impl_x"],
                          "J_def_x": jp["J_def_x"], "J_adj_x": jp["J_adj_x"]})
            out[sub][b] = m
    return out


def jval(m, jver, ties):
    if jver == "scored":
        return (float(m["J_scored_x"]) if ties else m["J_scored"]) if m["J_scored"] is not None else None
    x = m["J_def_x"] if jver == "registered" else m["J_adj_x"]
    return None if x is None else float(x)


def presence(m):
    return 100.0 * (m["C_P"] / len(m["k"]) + 2.0 * m["pi_hat"]) / 3.0


def c_phi(m):
    if m["pi_hat"] >= 1.0:
        return 100.0
    if m["phi"] is None:
        return None
    return 100.0 * (1.0 - m["phi"] / PHI_MAX)


def c_phij(m, jver, ties):
    c = c_phi(m)
    if c is None:
        return None
    if m["pi_hat"] >= 1.0:
        return 100.0
    j = jval(m, jver, ties)
    return (c + 100.0 * j) / 2.0 if j is not None else c


def c_star(m, cons, low, jver, ties):
    c = c_phi(m) if cons == "C_phi" else c_phij(m, jver, ties)
    if c is None:
        return None
    n = sum(m["k"])
    if low == "FLOOR":
        return c if n >= N_FLOOR else None
    w = n / (n + KAPPA)
    return w * c + (1.0 - w) * C0


def composite(P, C, form):
    if form == "ADD":
        return P if C is None else (P + C) / 2.0
    return 0.5 * P if C is None else P * (0.5 + 0.5 * C / 100.0)


def within_ranks(v, g, ties):
    v = np.asarray(v, float)
    if ties:
        v = np.round(v, 9)
    g = np.asarray(g)
    out = np.empty(len(v))
    for grp in dict.fromkeys(g):
        idx = np.where(g == grp)[0]
        out[idx] = stats.rankdata(v[idx])
    return out


def pw_rho(x, y, g, ties):
    a, b = within_ranks(x, g, ties), within_ranks(y, g, ties)
    return float(np.corrcoef(a, b)[0, 1])


def unit_table(w, spec, jver, ties):
    cons, low, form = spec
    rows = []
    for s in V18.OMNI:
        for b, m in w[s].items():
            P = presence(m)
            C = c_star(m, cons, low, jver, ties)
            rows.append({"s": s, "b": b, "P": P, "C": C, "A": composite(P, C, form), "n": sum(m["k"])})
    return rows


def rho_rows(rows, a, b, ties):
    r = [x for x in rows if x[a] is not None and x[b] is not None]
    return pw_rho([x[a] for x in r], [x[b] for x in r], [x["s"] for x in r], ties), len(r)


def constraints(rows, ties):
    k1, n1 = rho_rows(rows, "C", "P", ties)
    k2, n2 = rho_rows(rows, "A", "P", ties)
    low = [x for x in rows if 1 <= x["n"] <= 2]
    zero = [x for x in rows if x["n"] == 0]
    dA = float(np.mean([x["A"] for x in low]) - np.mean([x["A"] for x in zero]))
    dP = float(np.mean([x["P"] for x in low]) - np.mean([x["P"] for x in zero]))
    return {"K1": k1, "K1_pass": abs(k1) <= K1_MAX, "n1": n1, "K2": k2, "K2_pass": abs(k2) <= K2_MAX,
            "dA": dA, "dP": dP, "K3_pass": dA <= dP + K3_SLACK, "n_low": len(low), "n_zero": len(zero)}


def retest(ra, rb, field, ties):
    kb = {(x["s"], x["b"]): x for x in rb}
    pairs = [(x, kb[(x["s"], x["b"])]) for x in ra if (x["s"], x["b"]) in kb
             and x[field] is not None and kb[(x["s"], x["b"])][field] is not None]
    return pw_rho([a[field] for a, _ in pairs], [b[field] for _, b in pairs], [a["s"] for a, _ in pairs], ties), len(pairs)


def stage1(w1, w2, jver, ties):
    table = []
    for spec in CANDS:
        r1, r2 = unit_table(w1, spec, jver, ties), unit_table(w2, spec, jver, ties)
        c1, c2 = constraints(r1, ties), constraints(r2, ties)
        rA, _ = retest(r1, r2, "A", ties)
        rC, nC = retest(r1, r2, "C", ties)
        ok = all(c[k] for c in (c1, c2) for k in ("K1_pass", "K2_pass", "K3_pass"))
        table.append({"spec": "+".join(spec), "t1": c1, "t2": c2, "retest_A": rA, "retest_C": rC,
                      "retest_C_n": nC, "passes_all": ok})
    sel = [r["spec"] for r in table if r["passes_all"]]
    return table, sel


def labels(table):
    return {r["spec"]: {"t1_K1": r["t1"]["K1_pass"], "t1_K2": r["t1"]["K2_pass"], "t1_K3": r["t1"]["K3_pass"],
                        "t2_K1": r["t2"]["K1_pass"], "t2_K2": r["t2"]["K2_pass"], "t2_K3": r["t2"]["K3_pass"],
                        "passes_all": r["passes_all"]} for r in table}


def main():
    calib = IO.read_json(IO.BASE, "osf/methodology/v1_9/v1_9_calibration.json")
    waves = {("published", t): wave(t, False) for t in ("t1", "t2")}
    waves.update({("recode", t): wave(t, True) for t in ("t1", "t2")})
    res = {"reproduction": {}, "variants": {}}
    tab, sel = stage1(waves[("published", "t1")], waves[("published", "t2")], "scored", False)
    dmax, where = 0.0, ""
    for mine, ref in zip(tab, calib["candidates"]):
        assert mine["spec"] == ref["spec"]
        for w in ("t1", "t2"):
            for a, b in (("K1", ref[w]["K1"]["rho"]), ("K2", ref[w]["K2"]["rho"]),
                         ("dA", ref[w]["K3"]["dA"]), ("dP", ref[w]["K3"]["dP"])):
                d = abs(mine[w][a] - b)
                if d > dmax:
                    dmax, where = d, f"{mine['spec']} {w} {a}"
        for a in ("retest_A", "retest_C"):
            d = abs(mine[a] - ref[a])
            if d > dmax:
                dmax, where = d, f"{mine['spec']} {a}"
        assert mine["passes_all"] == ref["passes_all"]
    res["reproduction"] = {"max_abs_diff": dmax, "at": where, "selected_locked": calib["selected"],
                           "selected_mine": sel or None}
    base_labels = labels(tab)
    for coding in ("published", "recode"):
        for ties in (False, True):
            for jver in ("scored", "registered", "registered_adj"):
                t, s = stage1(waves[(coding, "t1")], waves[(coding, "t2")], jver, ties)
                lb = labels(t)
                changed = {sp: {k: (base_labels[sp][k], v) for k, v in d.items() if base_labels[sp][k] != v}
                           for sp, d in lb.items()}
                changed = {k: v for k, v in changed.items() if v}
                res["variants"][f"{coding}|{'ties' if ties else 'float'}|J_{jver}"] = {
                    "selected": s or None, "label_changes_vs_published": changed,
                    "table": [{"spec": r["spec"], "K1_t1": r["t1"]["K1"], "K1_t2": r["t2"]["K1"],
                               "K2_t1": r["t1"]["K2"], "K2_t2": r["t2"]["K2"],
                               "dA_t1": r["t1"]["dA"], "dP_t1": r["t1"]["dP"],
                               "dA_t2": r["t2"]["dA"], "dP_t2": r["t2"]["dP"],
                               "retest_A": r["retest_A"], "retest_C": r["retest_C"],
                               "passes_all": r["passes_all"]} for r in t]}
    json.dump(res, open(f"{OUT}/v19_candidates_registered_J.json", "w"), indent=2, default=str)
    print("reproduction", res["reproduction"])
    for k, v in res["variants"].items():
        print(k, "selected:", v["selected"], "label changes:", v["label_changes_vs_published"])
        for r in v["table"]:
            if r["spec"].startswith("C_phiJ") or k.endswith("J_scored"):
                print("   ", r["spec"], " ".join(f"{a}={r[a]:.4f}" for a in r if a not in ("spec", "passes_all")), r["passes_all"])


if __name__ == "__main__":
    main()
