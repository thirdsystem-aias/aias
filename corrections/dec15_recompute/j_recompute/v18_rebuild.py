"""v1.8 J numbers under the registered J, with the ties rule and the
apostrophe re-code, rebuilt from the frozen t1/t2 response records (own code; no program scorer
imported).

Inputs (git show only): t1 phase_b files and the v0.35 roster at 94f6618 (blobs equal to the v1.8
materialization manifest), registries at 94f6618, the locked instrument table and verdicts at
85d2202 (v1.8-results-r1) for the reproduction check.

J as scored (J_impl): mean Jaccard over pairs of models that both name the brand.
J as registered (J_def): mean over all model pairs of the 6-model panel with a non-empty union
  (a pair of one naming and one non-naming model scores 0).
E[J|sizes]: each model's frame set is a uniform random subset of its observed size of the F = 6
  frames, independent across models; exact hypergeometric expectation per pair; mixed pairs 0.
J_adj = (J_def - E) / (1 - E)   (the locked small-set contingency's fallback).
Ties rule: values rounded to 9 decimals before ranking (equal values share an average rank).
"""
import json
import sys
from fractions import Fraction
from itertools import combinations
from math import comb

import numpy as np
from scipy import stats

import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import recio as IO
from recio import PANEL, M, F

MF = M * F
OMNI = ["v0.19", "v0.20", "v0.21", "v0.22", "v0.23"]
T1 = {"v0.19": "osf/v19/phase_b_results.csv", "v0.20": "osf/v20/phase_b_results.csv",
      "v0.21": "osf/v21/phase_b_results.csv", "v0.22": "osf/v22/phase_b_results.csv",
      "v0.23": "osf/v23/data/v23_phase_b_scored.json"}
T2 = {"v0.19": "osf/v34/data/v19/phase_b_results.csv", "v0.20": "osf/v34/data/v20/phase_b_results.csv",
      "v0.21": "osf/v34/data/v21/phase_b_results.csv", "v0.22": "osf/v34/data/v22/phase_b_results.csv",
      "v0.23": "osf/v34/data/v23/v23_phase_b_scored.json"}


def wave_frames(paths, recode):
    """{sub: {brand: {model: set(frames)}}} and {sub: {brand: [k per PANEL model]}} for one wave."""
    frames, counts, orders = {}, {}, {}
    for sub in OMNI:
        p = paths[sub]
        if sub == "v0.19":
            fr, od = IO.frames_v19(p, with_order=True)
            cnt = {b: [len(fr[b][m]) for m in PANEL] for b in fr}
        elif sub == "v0.23":
            fr, od = IO.frames_v23(p, with_order=True)
            c23 = IO.counts_v23(p)
            cnt = {b: [c23[b][m] for m in PANEL] for b in c23}
        else:
            fr, od = IO.frames_raw_text(sub, p, recode, with_order=True)
            c = IO.counts_raw_text(sub, p, recode)
            cnt = {b: [c[b][m] for m in PANEL] for b in c}
        # the frame view must sum to the response-count view (the scorer's Stage-0 backstop)
        for b, vec in cnt.items():
            got = [len(fr.get(b, {}).get(m, ())) for m in PANEL]
            assert got == vec, (sub, b, got, vec)
        frames[sub], counts[sub], orders[sub] = fr, cnt, od
    return frames, counts, orders


def phi_of(k):
    k = np.asarray(k, float)
    pi = float(k.sum() / MF)
    if pi <= 0.0:
        return None, pi, "zero"
    if pi >= 1.0:
        return None, pi, "saturated"
    return float(((k - F * pi) ** 2).sum() / (F * pi * (1.0 - pi)) / (M - 1)), pi, "defined"


def phi_exact(k):
    s = sum(k)
    pi = Fraction(s, MF)
    if s == 0 or s == MF:
        return None
    return sum((Fraction(x) - F * pi) ** 2 for x in k) / (F * pi * (1 - pi)) / (M - 1)


def e_pair(a, b):
    tot = Fraction(0)
    for i in range(max(0, a + b - F), min(a, b) + 1):
        tot += Fraction(comb(a, i) * comb(F - a, b - i), comb(F, b)) * Fraction(i, a + b - i)
    return tot


def j_parts(mf, order):
    """J as scored (float on the scorer's model order, and exact), J as registered, E, J_adj."""
    named_in_order = [frozenset(mf[m]) for m in order if mf.get(m)]
    n = len(named_in_order)
    if n < 2:
        return None
    vals, ex = [], []
    for a, b in combinations(named_in_order, 2):
        u = a | b
        vals.append(len(a & b) / len(u))
        ex.append(Fraction(len(a & b), len(u)))
    j_impl = float(np.mean(vals))
    j_impl_x = sum(ex, Fraction(0)) / len(ex)
    # registered J: enumerate all 15 pairs of the panel, keep those with a non-empty union
    sets = [frozenset(mf.get(m, ())) for m in PANEL]
    tot, cnt = Fraction(0), 0
    for a, b in combinations(sets, 2):
        u = a | b
        if u:
            tot += Fraction(len(a & b), len(u))
            cnt += 1
    j_def_x = tot / cnt
    assert cnt == comb(n, 2) + n * (M - n)
    assert j_def_x == j_impl_x * comb(n, 2) / cnt          # the identity used in the 5 December audit
    ks = [len(s) for s in sets if s]
    E = sum((e_pair(a, b) for a, b in combinations(ks, 2)), Fraction(0)) / cnt
    j_adj_x = (j_def_x - E) / (1 - E)
    return {"n": n, "J_impl": j_impl, "J_impl_x": j_impl_x, "J_def_x": j_def_x,
            "E_x": E, "J_adj_x": j_adj_x}


def build_table(frames, counts, orders, roster_groups):
    rows = []
    for sub in OMNI:
        for b, k in counts[sub].items():
            phi, pi, part = phi_of(k)
            r = {"substrate": sub, "brand": b, "k": list(k), "pi": pi, "mu": pi,
                 "phi": phi, "phi_x": phi_exact(k), "part": part, "phi_def": part == "defined",
                 "mu_count": float(np.mean(k)), "cpc_raw_def": float(np.mean(k)) >= 1.0,
                 "group": roster_groups.get((sub, b), "")}
            jp = j_parts(frames[sub].get(b, {}), orders[sub].get(b, [])) if b in frames[sub] else None
            r["J_def_flag"] = jp is not None
            if jp:
                r.update(jp)
            rows.append(r)
    return rows


# ---------------------------------------------------------------------------- statistics
def avg_ranks_exact(vals):
    order = sorted(range(len(vals)), key=lambda i: vals[i])
    r = [0.0] * len(vals)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        for t in range(i, j + 1):
            r[order[t]] = (i + j) / 2 + 1
        i = j + 1
    return np.array(r)


def prep(v, ties):
    v = np.asarray([float(x) for x in v], float)
    return np.round(v, 9) if ties else v


def srho(x, y, ties):
    r, p = stats.spearmanr(prep(x, ties), prep(y, ties))
    return float(r), float(p), len(x)


def rho_exact(x, y):
    return float(stats.pearsonr(avg_ranks_exact(list(x)), avg_ranks_exact(list(y)))[0])


def framings(rows):
    keys = {"v0.34": [r for r in rows],
            "v0.35": [r for r in rows if r["group"] in ("non_phantom", "phantom_analyzable")],
            "v0.36": [r for r in rows if r["phi_def"] and not r["cpc_raw_def"]]}
    return keys


def pooled_rho(rows, ties, standardise=False):
    xs, ys = [], []
    for fr, rs in framings(rows).items():
        d = [r for r in rs if r["phi_def"]]
        rx = stats.rankdata(prep([r["phi"] for r in d], ties))
        ry = stats.rankdata(prep([r["mu"] for r in d], ties))
        if standardise:
            rx = (rx - rx.mean()) / rx.std()
            ry = (ry - ry.mean()) / ry.std()
        xs.append(rx)
        ys.append(ry)
    r, p = stats.pearsonr(np.concatenate(xs), np.concatenate(ys))
    return float(r), float(p), int(sum(len(x) for x in xs))


def discordant(rows, jkey, ties):
    """Scorer's percentile rule within each framing; union across framings."""
    union, per = set(), {}
    for fr, rs in framings(rows).items():
        el = [r for r in rs if r["phi_def"] and r["J_def_flag"]]
        n = len(el)
        if n < 2:
            per[fr] = 0
            continue
        pphi = (stats.rankdata(prep([r["phi"] for r in el], ties)) - 1.0) / (n - 1.0)
        pj = (stats.rankdata(prep([r[jkey] for r in el], ties)) - 1.0) / (n - 1.0)
        d = [(r["substrate"], r["brand"]) for i, r in enumerate(el)
             if abs((1.0 - pphi[i]) - pj[i]) >= 0.50]
        per[fr] = len(d)
        union |= set(d)
    return len(union), per, sorted(union)


def add_float_paths(rows):
    for r in rows:
        if r["J_def_flag"]:
            n = r["n"]
            both, union = comb(n, 2), comb(n, 2) + n * (M - n)
            r["J_def"] = r["J_impl"] * both / union                    # float path of the 5 December audit
            e = float(r["E_x"])
            r["J_adj"] = (r["J_def"] - e) / (1 - e)
            r["J_def_xf"] = float(r["J_def_x"])
            r["J_adj_xf"] = float(r["J_adj_x"])
            r["J_impl_xf"] = float(r["J_impl_x"])


def stats_block(rows, ties):
    P = [r for r in rows if r["phi_def"]]
    JD = [r for r in P if r["J_def_flag"]]
    LR = [r for r in P if not r["cpc_raw_def"]]
    jimpl = "J_impl_xf" if ties else "J_impl"
    jdef = "J_def_xf" if ties else "J_def"
    jadj = "J_adj_xf" if ties else "J_adj"
    o = {"n_units": len(rows), "n_phi_defined": len(P), "n_J": len(JD), "n_low_recall": len(LR),
         "n_saturated": sum(1 for r in rows if r["part"] == "saturated")}
    phi = [r["phi"] for r in JD]
    mu = [r["mu"] for r in JD]
    o["rho_phi_Jscored"], o["p_phi_Jscored"], _ = srho(phi, [r[jimpl] for r in JD], ties)
    o["rho_Jscored_mu"], o["p_Jscored_mu"], _ = srho([r[jimpl] for r in JD], mu, ties)
    o["rho_Jreg_mu"], o["p_Jreg_mu"], _ = srho([r[jdef] for r in JD], mu, ties)
    o["rho_phi_Jreg_raw"], _, _ = srho(phi, [r[jdef] for r in JD], ties)
    o["rho_phi_Jadj"], o["p_phi_Jadj"], _ = srho(phi, [r[jadj] for r in JD], ties)
    o["rho_Jadj_mu"], _, _ = srho([r[jadj] for r in JD], mu, ties)
    o["contingency_fires_registered"] = abs(o["rho_Jreg_mu"]) > 0.50
    o["contingency_fires_scored"] = abs(o["rho_Jscored_mu"]) > 0.50
    nd_s, per_s, _ = discordant(rows, jimpl, ties)
    nd_a, per_a, list_a = discordant(rows, jadj, ties)
    o["n_discordant_Jscored"], o["discordant_per_framing_Jscored"] = nd_s, per_s
    o["n_discordant_Jadj"], o["discordant_per_framing_Jadj"] = nd_a, per_a
    o["discordant_Jadj_units"] = list_a
    a = abs(o["rho_phi_Jscored"])
    o["verdict_as_scored"] = ("CONFIRMED" if a <= 0.70 and nd_s >= 1 else
                              "PARTIAL" if a <= 0.70 else "FALSIFIED")
    test = o["rho_phi_Jadj"] if o["contingency_fires_registered"] else o["rho_phi_Jreg_raw"]
    nd = nd_a if o["contingency_fires_registered"] else discordant(rows, jdef, ties)[0]
    o["registered_test_rho"] = test
    o["verdict_registered"] = ("CONFIRMED" if abs(test) <= 0.70 and nd >= 1 else
                               "PARTIAL" if abs(test) <= 0.70 else "FALSIFIED (redundant)")
    o["rho_phi_mu_84"], _, _ = srho([r["phi"] for r in P], [r["mu"] for r in P], ties)
    o["rho_phi_mu_29"], _, _ = srho([r["phi"] for r in LR], [r["mu"] for r in LR], ties)
    o["pooled_197"], o["p_pooled_197"], o["n_pooled"] = pooled_rho(rows, ties)
    o["pooled_standardised"], _, _ = pooled_rho(rows, ties, standardise=True)
    return o


def exact_block(rows):
    P = [r for r in rows if r["phi_def"]]
    JD = [r for r in P if r["J_def_flag"]]
    mux = [Fraction(sum(r["k"]), MF) for r in JD]
    phx = [r["phi_x"] for r in JD]
    return {"rho_phi_Jscored": rho_exact(phx, [r["J_impl_x"] for r in JD]),
            "rho_Jreg_mu": rho_exact([r["J_def_x"] for r in JD], mux),
            "rho_phi_Jadj": rho_exact(phx, [r["J_adj_x"] for r in JD]),
            "rho_Jscored_mu": rho_exact([r["J_impl_x"] for r in JD], mux),
            "rho_phi_Jreg_raw": rho_exact(phx, [r["J_def_x"] for r in JD]),
            "rho_phi_mu_84": rho_exact([r["phi_x"] for r in P], [Fraction(sum(r["k"]), MF) for r in P])}


def two_wave(recode, ties):
    _, c1, _ = wave_frames(T1, recode)
    _, c2, _ = wave_frames(T2, recode)
    pairs = []
    for sub in OMNI:
        for b in sorted(set(c1[sub]) & set(c2[sub])):
            p1, _, s1 = phi_of(c1[sub][b])
            p2, _, s2 = phi_of(c2[sub][b])
            if s1 == "defined" and s2 == "defined":
                pairs.append((p1, p2))
    x, y = zip(*pairs)
    r, p, n = srho(x, y, ties)
    return {"rho": r, "p": p, "n": n}


def main():
    import os as _os
    out_dir = _os.environ.get("RECOMPUTE_OUT") or _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "results")
    _os.makedirs(out_dir, exist_ok=True)
    roster = {(r["substrate"], r["brand"]): r["group"].strip()
              for r in IO.read_csv(IO.BASE, "osf/v35/data/v35_phantom_roster.csv")}
    locked = {(r["substrate"], r["brand"]): r
              for r in IO.read_csv(IO.V18_RESULTS, "osf/methodology/v1_8/v1_8_instrument_table.csv")}
    lv = IO.read_json(IO.V18_RESULTS, "osf/methodology/v1_8/v1_8_verdicts.json")["verdicts"]
    res = {"inputs": {p: IO.blob(IO.BASE, p) for p in list(T1.values()) + list(T2.values())
                      + ["osf/v35/data/v35_phantom_roster.csv"]}}
    tables = {}
    for name, recode in (("published_coding", False), ("apostrophe_recode", True)):
        fr, cnt, od = wave_frames(T1, recode)
        rows = build_table(fr, cnt, od, roster)
        add_float_paths(rows)
        tables[name] = rows
    # --- reproduction of the locked instrument table (published coding) ---
    rows = tables["published_coding"]
    mism, dmaxJ, dmaxphi, n_cmp = [], 0.0, 0.0, 0
    for r in rows:
        L = locked[(r["substrate"], r["brand"])]
        n_cmp += 1
        if json.loads(L["k_per_model"]) != r["k"]:
            mism.append((r["substrate"], r["brand"], L["k_per_model"], r["k"]))
        if (L["J_defined"] == "True") != r["J_def_flag"]:
            mism.append((r["substrate"], r["brand"], "J_defined"))
        if r["J_def_flag"]:
            dmaxJ = max(dmaxJ, abs(float(L["J"]) - r["J_impl"]))
            assert int(L["J_n_models"]) == r["n"]
        if r["phi_def"]:
            dmaxphi = max(dmaxphi, abs(float(L["phi"]) - r["phi"]))
    res["reproduction"] = {"units_compared": n_cmp, "mismatches": mism,
                           "max_abs_diff_J": dmaxJ, "max_abs_diff_phi": dmaxphi,
                           "locked_rho_phi_J": lv["H_PositionalDissociation"]["stat"]["rho"],
                           "locked_n_discordant": lv["H_PositionalDissociation"]["stat"]["n_discordant_union"],
                           "locked_pooled_phi_mu": lv["H_MeanIndependent"]["stat"]["pooled"]["rho"]}
    # --- which units the re-code moves ---
    a = {(r["substrate"], r["brand"]): r for r in tables["apostrophe_recode"]}
    res["recode_changes"] = [{"unit": f"{r['substrate']} {r['brand']}", "k_published": r["k"],
                              "k_recoded": a[(r["substrate"], r["brand"])]["k"],
                              "J_scored": [str(r.get("J_impl_x")), str(a[(r["substrate"], r["brand"])].get("J_impl_x"))],
                              "J_registered": [str(r.get("J_def_x")), str(a[(r["substrate"], r["brand"])].get("J_def_x"))],
                              "J_adj": [str(r.get("J_adj_x")), str(a[(r["substrate"], r["brand"])].get("J_adj_x"))]}
                             for r in rows if r["k"] != a[(r["substrate"], r["brand"])]["k"]
                             or r.get("J_impl_x") != a[(r["substrate"], r["brand"])].get("J_impl_x")]
    tables["locked_table"] = rows_from_locked(locked, roster)
    for name, rws in tables.items():
        for ties in (False, True):
            key = f"{name}__{'ties' if ties else 'float'}"
            res[key] = stats_block(rws, ties)
            res[key]["two_wave_phi"] = two_wave(name == "apostrophe_recode", ties)
        res[f"{name}__exact"] = exact_block(rws)
    with open(f"{out_dir}/v18_rebuild_results.json", "w") as fh:
        json.dump(res, fh, indent=2, default=str)
    write_table(tables, f"{out_dir}/v18_instrument_rebuild.csv")
    for k, v in res.items():
        print(k, json.dumps(v, default=str)[:2000])


def rows_from_locked(locked, roster):
    """Rows built from the locked instrument table alone (the route of the 5 December audit): J as scored read from
    the table, J as registered by the identity J_def = J_impl * C(n,2) / (C(n,2) + n(6-n))."""
    rows = []
    for (sub, b), L in locked.items():
        k = json.loads(L["k_per_model"])
        phi, pi, part = phi_of(k)
        r = {"substrate": sub, "brand": b, "k": k, "pi": pi, "mu": pi,
             "phi": float(L["phi"]) if L["phi"] else None, "phi_x": phi_exact(k), "part": part,
             "phi_def": L["phi_defined"] == "True", "cpc_raw_def": L["cpc_raw_defined"] == "True",
             "mu_count": float(np.mean(k)), "group": roster.get((sub, b), ""),
             "J_def_flag": L["J_defined"] == "True"}
        assert r["mu"] == float(L["mu"])
        if r["J_def_flag"]:
            n = int(L["J_n_models"])
            assert n == sum(1 for x in k if x > 0)
            jf = float(L["J"])
            jx = Fraction(jf).limit_denominator(10**6)
            assert abs(float(jx) - jf) < 1e-12
            both, union = comb(n, 2), comb(n, 2) + n * (M - n)
            ks = [x for x in k if x > 0]
            E = sum((e_pair(a, c) for a, c in combinations(ks, 2)), Fraction(0)) / union
            jd = jx * both / union
            r.update({"n": n, "J_impl": jf, "J_impl_x": jx, "J_def_x": jd, "E_x": E,
                      "J_adj_x": (jd - E) / (1 - E)})
        rows.append(r)
    add_float_paths(rows)
    return rows


def write_table(tables, path):
    import csv
    cols = ["coding", "substrate", "brand", "k_per_model", "pi_hat", "phi", "phi_exact",
            "phi_defined", "cpc_raw_defined", "v35_group", "J_defined", "J_n_models",
            "J_scored", "J_registered", "E_J_given_sizes", "J_adj"]
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for name, rows in tables.items():
            for r in rows:
                w.writerow([name, r["substrate"], r["brand"], json.dumps(r["k"]), repr(r["pi"]),
                            "" if r["phi"] is None else repr(r["phi"]),
                            "" if r["phi_x"] is None else str(r["phi_x"]),
                            r["phi_def"], r["cpc_raw_def"], r["group"], r["J_def_flag"],
                            r.get("n", ""),
                            str(r["J_impl_x"]) if r["J_def_flag"] else "",
                            str(r["J_def_x"]) if r["J_def_flag"] else "",
                            str(r["E_x"]) if r["J_def_flag"] else "",
                            str(r["J_adj_x"]) if r["J_def_flag"] else ""])


if __name__ == "__main__":
    main()
