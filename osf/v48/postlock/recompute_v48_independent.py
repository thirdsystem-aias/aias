#!/usr/bin/env python3
"""v0.48 independent recomputation (post-scoring check; descriptive, changes nothing).

Recomputes the v0.48 headline statistics WITHOUT importing score_v48.py or any scorer / coder module of the
program (no score_v0_42, score_v0_45, score_v41, score_v33, score_v0_31, code_* import). Standard library for
ranks, correlations, phi, Presence and verdict rules; numpy is used only for the random-number generator
(numpy.random.default_rng, so the permutation and bootstrap draws follow the pre-registered seeds) and for the
percentile of the bootstrap draws.

Two layers:
  A. Inputs rebuilt from the per-substrate coded files where the pre-registration defines them:
     - N3 (t5 S0): pi_hat, phi (mean over >= 2 defined runs) and P from osf/v45/data/coded/*.csv;
     - L5 at overlap: k per model for v0.19 (phase_b_results.csv 'mentioned') and v0.23 (scored json
       brand_mentions); C_P from every substrate's Phase A file (v0.19 recognition_yes; v0.20-v0.22 recognized
       yes/no; v0.23 r_level, R0 -> 0, R_ERR -> not coded); v0.20-v0.22 k are taken from the brand table's
       k_<model> columns (their mention coding is the locked per-substrate text matcher, not re-implemented);
     - L5 at t3: the locked t3 k_per_model of osf/v41/v41_three_wave_table.csv with Sonnet 4.5 and the dropped
       model removed.
     Each rebuilt column is compared with osf/v48/v48_brand_table.csv.
  B. Statistics recomputed from the brand table columns: rho_pw (Pearson r of within-substrate average ranks
     centred on the substrate mean rank), one-sided within-substrate permutation p (10,000 draws, p = (1+hits)/
     (N+1)), within-substrate bootstrap percentile 95% interval (10,000 resamples), level shift, verdicts, splice.

Usage:  python3 osf/v48/postlock/recompute_v48_independent.py [--out osf/v48/postlock/recompute_v48_independent.json]
"""
import argparse
import csv
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np   # RNG and percentile only

ROOT = Path(__file__).resolve().parents[3]
V48 = ROOT / "osf/v48"
TABLE = V48 / "v48_brand_table.csv"
VERDICTS = V48 / "v48_verdicts.json"
N3_CODED = ROOT / "osf/v45/data/coded"
T3_TABLE = ROOT / "osf/v41/v41_three_wave_table.csv"
L5_DATA = V48 / "data"

PANEL6 = ["claude-opus-4-5", "claude-sonnet-4-5", "gpt-4o", "gpt-4o-mini", "gemini-2.5-flash", "gemini-2.5-flash-lite"]
L5_ALIASES = ["claude-opus-4-5", "gpt-4o", "gpt-4o-mini", "gemini-2.5-flash", "gemini-2.5-flash-lite"]
RETAINED = ["claude-opus-4-5", "gpt-4o", "gpt-4o-mini", "gemini-2.5-flash-lite"]   # read from verdicts, checked below
N3 = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]
F = 6                      # category questions per model per substrate
N_PERM = N_BOOT = 10000
SEEDS = {"H_Overlap_Presence": 480041, "H_Overlap_Index_Presence": 480041, "H_Overlap_Consistency": 480043,
         "C_Legacy_Continuity": 480044, "descriptives": 480045}
SUBS = ["v0.19", "v0.20", "v0.21", "v0.22", "v0.23"]
SUBDIR = {"v0.19": "v19", "v0.20": "v20", "v0.21": "v21", "v0.22": "v22", "v0.23": "v23"}
S_COI = {("v0.19", "Denon"), ("v0.20", "Eucerin"), ("v0.22", "BMW"), ("v0.22", "Bentley"), ("v0.22", "Chevrolet"),
         ("v0.23", "Jack Daniel's")}
TOL = 1e-9


# ----------------------------------------------------------------------------------------------- statistics
def avg_ranks(vals):
    """1-based average ranks (ties share the mean rank)."""
    order = sorted(range(len(vals)), key=lambda i: vals[i])
    r = [0.0] * len(vals)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        mean_rank = (i + j) / 2.0 + 1.0
        for t in range(i, j + 1):
            r[order[t]] = mean_rank
        i = j + 1
    return r


def pearson(a, b):
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    da = [v - ma for v in a]
    db = [v - mb for v in b]
    sab = sum(p * q for p, q in zip(da, db))
    d = math.sqrt(sum(p * p for p in da) * sum(q * q for q in db))
    return sab / d if d > 0 else float("nan")


def group_index(groups):
    """Index lists per substrate, substrates in order of first appearance."""
    out = {}
    for i, g in enumerate(groups):
        out.setdefault(g, []).append(i)
    return list(out.values())


def centred_ranks(vals, groups):
    out = [0.0] * len(vals)
    for gi in group_index(groups):
        r = avg_ranks([vals[i] for i in gi])
        m = sum(r) / len(r)
        for i, v in zip(gi, r):
            out[i] = v - m
    return out


def rho_pw(x, y, groups):
    if len(x) < 3:
        return float("nan")
    return pearson(centred_ranks(x, groups), centred_ranks(y, groups))


def spearman(x, y):
    return pearson(avg_ranks(x), avg_ranks(y)) if len(x) >= 3 else float("nan")


def perm_p(x, y, groups, obs, seed, n_draws=N_PERM):
    """Within-substrate shuffle of y; draws taken as rng.permutation(index array) per substrate, in order."""
    rng = np.random.default_rng(seed)
    gidx = [np.array(g) for g in group_index(groups)]
    rx = centred_ranks(x, groups)
    hits = 0
    for _ in range(n_draws):
        yp = list(y)
        for gi in gidx:
            perm = rng.permutation(gi)
            for dst, src in zip(gi, perm):
                yp[dst] = y[src]
        r = pearson(rx, centred_ranks(yp, groups))
        hits += r >= obs - 1e-12
    return (1 + hits) / (n_draws + 1)


def boot(x, y, groups, seed, n_boot=N_BOOT):
    rng = np.random.default_rng(seed)
    gidx = [np.array(g) for g in group_index(groups)]
    rhos, deltas = [], []
    for _ in range(n_boot):
        idx = np.concatenate([rng.choice(gi, size=len(gi), replace=True) for gi in gidx]).tolist()
        xb, yb, gb = [x[i] for i in idx], [y[i] for i in idx], [groups[i] for i in idx]
        r = rho_pw(xb, yb, gb)
        if math.isfinite(r):
            rhos.append(r)
        deltas.append(sum(b - a for a, b in zip(xb, yb)) / len(xb))
    pr = np.percentile(rhos, [2.5, 97.5]).tolist()
    pd = np.percentile(deltas, [2.5, 97.5]).tolist()
    return pr, pd


def test(rows, xcol, ycol, seed, keep=lambda r: True, with_boot=True):
    keys = [r for r in rows if keep(r) and r[xcol] is not None and r[ycol] is not None
            and math.isfinite(r[xcol]) and math.isfinite(r[ycol])]
    x = [r[xcol] for r in keys]
    y = [r[ycol] for r in keys]
    g = [r["substrate"] for r in keys]
    rho = rho_pw(x, y, g)
    out = {"n": len(keys), "rho": rho, "p_perm": perm_p(x, y, g, rho, seed),
           "delta": sum(b - a for a, b in zip(x, y)) / len(x),
           "per_substrate": {s: spearman([a for a, gg in zip(x, g) if gg == s], [b for b, gg in zip(y, g) if gg == s])
                             for s in SUBS}}
    if with_boot:
        out["ci95_rho"], out["ci95_delta"] = boot(x, y, g, seed)
    return out


def verdict_stab(rho, p):            # section 4.2 / 4.4 (first bullet)
    if rho >= 0.70 and p < 0.05:
        return "CONFIRMED"
    return "FALSIFIED" if rho < 0.50 else "PARTIAL"


def verdict_cont(rho, p):            # section 4.3
    if rho >= 0.70 and p < 0.05:
        return "PASS"
    return "FAIL" if rho < 0.50 else "MARGINAL"


def verdict_cons(n, rho, p):         # section 4.4 (second bullet)
    if n < 40:
        return "UNDETERMINED"
    if rho >= 0.50 and p < 0.05:
        return "CONFIRMED"
    return "FALSIFIED" if rho < 0.30 else "PARTIAL"


# ----------------------------------------------------------------------------------------------- inputs
def fnum(s):
    return None if s is None or str(s).strip() == "" else float(s)


def phi_m(k):
    """phi on a panel of len(k) models, 6 questions each; None unless 0 < pi < 1."""
    m = len(k)
    pi = sum(k) / (m * F)
    if pi <= 0.0 or pi >= 1.0:
        return None
    return sum((v - F * pi) ** 2 for v in k) / (F * pi * (1.0 - pi)) / (m - 1)


def read_csv(p):
    with open(p, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def registry_order(rows):
    """The order in which the scorer's dictionaries list the brands, rebuilt from the data files (not from the
    scorer): substrates v0.19 .. v0.23; v0.19 and v0.23 brands sorted; v0.20 to v0.22 in registry order, read as
    the first-appearance order of the brands in each substrate's L5 Phase A file. The draws of a seeded
    permutation or bootstrap depend on this order; the statistics themselves do not."""
    pos = {}
    for s in ("v0.20", "v0.21", "v0.22"):
        seen = list(dict.fromkeys(r["brand"] for r in read_csv(L5_DATA / SUBDIR[s] / "phase_a_results.csv")))
        pos.update({(s, b): i for i, b in enumerate(seen)})
    def key(r):
        s, b = r["substrate"], r["brand"]
        return (SUBS.index(s), pos[(s, b)] if (s, b) in pos else 0, b)
    return sorted(rows, key=key)


def load_table():
    rows = []
    for r in read_csv(TABLE):
        d = dict(r)
        for c in r:
            if c.startswith(("pi_", "P_", "phi_L5_overlap", "phi_N3_S0")) and "partition" not in c:
                d[c] = fnum(r[c])
            if c.startswith(("k_", "place_")):
                d[c] = None if r[c] == "" else int(float(r[c]))
        rows.append(d)
    return rows


def rebuild_n3(runs=("1", "2", "3")):
    """t5 S0 from the coded tables: pi (answered calls as denominator), phi (>= 2 of 3 runs defined), P."""
    k = defaultdict(int)
    ans = defaultdict(set)
    rec = defaultdict(dict)
    for s in SUBS:
        for r in read_csv(N3_CODED / f"{SUBDIR[s]}_phase_b.csv"):
            if r["condition"] != "S0" or r["model"] not in N3:
                continue
            ans[(r["model"], r["run"], s)].add(r["call_id"])
            k[(r["model"], r["run"], s, r["brand"])] += int(r["mentioned"])
        for r in read_csv(N3_CODED / f"{SUBDIR[s]}_phase_a.csv"):
            if r["condition"] == "S0" and r["run"] == "1" and r["model"] in N3 and r["recognized"] not in ("", None):
                rec[(s, r["brand"])][r["model"]] = int(float(r["recognized"]))
    out = {}
    brands = {(s, b) for (_m, _r, s, b) in k} | set(rec)
    for (s, b) in brands:
        num = sum(k[(m, r, s, b)] for m in N3 for r in runs)
        den = sum(len(ans[(m, r, s)]) for m in N3 for r in runs)
        pi = num / den if den else float("nan")
        vals = []
        for r in ("1", "2", "3"):
            if all(len(ans[(m, r, s)]) == F for m in N3):
                ph = phi_m([k[(m, r, s, b)] for m in N3])
                if ph is not None:
                    vals.append(ph)
        phi = sum(vals) / len(vals) if len(vals) >= 2 else None
        cps = rec.get((s, b), {})
        cp = sum(cps.values()) / len(cps) if cps else None
        P = 100 * (cp + 2 * pi) / 3 if cp is not None else None
        out[(s, b)] = {"pi": pi, "phi": phi, "P": P}
    return out


def r_level_bin(lvl):
    lvl = str(lvl or "").strip().upper()
    if lvl == "R_ERR":
        return None
    return 0 if lvl in ("", "R0", "NONE") else 1


def rebuild_l5_overlap(table_rows):
    """k (v0.19 and v0.23 from the coded files; v0.20-v0.22 from the table), pi, phi, C_P and P on RETAINED."""
    k = defaultdict(int)
    rec = defaultdict(dict)
    d = L5_DATA
    for r in read_csv(d / "v19/phase_b_results.csv"):
        if r["panel_model"] in L5_ALIASES and str(r["mentioned"]).strip() == "1":
            k[("v0.19", r["brand"], r["panel_model"])] += 1
    for r in read_csv(d / "v19/phase_a_results.csv"):
        if r["panel_model"] in L5_ALIASES:
            rec[("v0.19", r["brand"])][r["panel_model"]] = 1 if str(r["recognition_yes"]).strip() == "1" else 0
    for s in ("v0.20", "v0.21", "v0.22"):
        for r in read_csv(d / SUBDIR[s] / "phase_a_results.csv"):
            if r["model"] in L5_ALIASES:
                rec[(s, r["brand"])][r["model"]] = 1 if str(r["recognized"]).strip().lower() == "yes" else 0
    for r in json.load(open(d / "v23/v23_phase_b_scored.json", encoding="utf-8")):
        if r.get("model_id") in L5_ALIASES:
            for b, v in (r.get("brand_mentions") or {}).items():
                if v:
                    k[("v0.23", b, r["model_id"])] += 1
    rlevels = defaultdict(lambda: defaultdict(int))
    for r in json.load(open(d / "v23/v23_phase_a_scored.json", encoding="utf-8")):
        m = r.get("model_id")
        if m in L5_ALIASES:
            rlevels[m][str(r.get("r_level"))] += 1
            b = r_level_bin(r.get("r_level"))
            if b is not None:
                rec[("v0.23", r["brand_id"])][m] = b
    out, k_check = {}, []
    for t in table_rows:
        s, b = t["substrate"], t["brand"]
        kv = {}
        for m in L5_ALIASES:
            if s in ("v0.19", "v0.23"):
                kv[m] = k[(s, b, m)]
                k_check.append(kv[m] == t[f"k_{m}"])
            else:
                kv[m] = t[f"k_{m}"]
        kr = [kv[m] for m in RETAINED]
        pi = sum(kr) / (F * len(RETAINED))
        cps = {m: v for m, v in rec.get((s, b), {}).items() if m in RETAINED}
        cp = sum(cps.values()) / len(cps) if cps else None
        out[(s, b)] = {"pi": pi, "phi": phi_m(kr), "P": 100 * (cp + 2 * pi) / 3 if cp is not None else None}
    return out, k_check, {m: dict(v) for m, v in rlevels.items()}


def rebuild_l5_t3():
    idx = [PANEL6.index(m) for m in RETAINED]
    out = {}
    for r in read_csv(T3_TABLE):
        if r["wave"] == "t3":
            kk = json.loads(r["k_per_model"])
            out[(r["substrate"], r["brand"])] = sum(kk[i] for i in idx) / (F * len(idx))
    return out


# ----------------------------------------------------------------------------------------------- run records
def run_records():
    prov = read_csv(L5_DATA / "v48_provenance.csv")
    per_alias = defaultdict(int)
    served = defaultdict(lambda: defaultdict(int))
    for r in prov:
        per_alias[r["alias"]] += 1
        served[r["alias"]][r["returned_model_id"]] += 1
    coding = read_csv(L5_DATA / "coding/v48_provenance_coding.csv")
    return {
        "L5_calls": len(prov),
        "L5_calls_per_alias": dict(per_alias),
        "L5_served_ids": {a: dict(v) for a, v in served.items()},
        "L5_cost_sum_usd": round(sum(float(r["cost_usd"]) for r in prov), 8),
        "L5_first_call_utc": min(r["timestamp"] for r in prov),
        "L5_last_call_utc": max(r["timestamp"] for r in prov),
        "coding_requests": len(coding),
        "coding_requests_by_phase": {ph: sum(1 for r in coding if r["phase"] == ph) for ph in sorted({r["phase"] for r in coding})},
        "coding_cost_sum_usd": round(sum(float(r["cost_usd"]) for r in coding), 8),
    }


# ----------------------------------------------------------------------------------------------- main
def close(a, b, tol=TOL):
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= tol


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(V48 / "postlock/recompute_v48_independent.json"))
    args = ap.parse_args()
    V = json.load(open(VERDICTS, encoding="utf-8"))
    assert V["panel"]["L5_retained"] == RETAINED, V["panel"]["L5_retained"]
    assert V["panel"]["N3_retained"] == N3, V["panel"]["N3_retained"]
    rows = registry_order(load_table())
    res = {"script": "osf/v48/postlock/recompute_v48_independent.py", "imports": "stdlib + numpy (RNG, percentile)",
           "brand_rows": len(rows)}

    # ---- layer A: inputs from the coded files
    n3 = rebuild_n3()
    l5, k_check, rlev = rebuild_l5_overlap(rows)
    t3 = rebuild_l5_t3()
    cmp = {}
    for col, src, f in (("pi_N3_S0", n3, "pi"), ("phi_N3_S0", n3, "phi"), ("P_N3_S0", n3, "P"),
                        ("pi_L5_overlap", l5, "pi"), ("phi_L5_overlap", l5, "phi"), ("P_L5_overlap", l5, "P")):
        ok = sum(close(src[(r["substrate"], r["brand"])][f], r[col]) for r in rows)
        cmp[col] = f"{ok}/{len(rows)}"
    cmp["pi_L5_t3"] = f"{sum(close(t3[(r['substrate'], r['brand'])], r['pi_L5_t3']) for r in rows)}/{len(rows)}"
    cmp["k_v19_v23_cells_from_coded_files"] = f"{sum(k_check)}/{len(k_check)}"
    res["layer_A_inputs_rebuilt_vs_table"] = cmp
    res["L5_v23_r_levels_by_model"] = rlev
    res["run_records"] = run_records()

    # ---- layer B: statistics from the brand table
    tests = {
        "H_Overlap_Presence": test(rows, "pi_L5_overlap", "pi_N3_S0", SEEDS["H_Overlap_Presence"]),
        "C_Legacy_Continuity": test(rows, "pi_L5_t3", "pi_L5_overlap", SEEDS["C_Legacy_Continuity"]),
        "H_Overlap_Index_Presence": test(rows, "P_L5_overlap", "P_N3_S0", SEEDS["H_Overlap_Index_Presence"]),
        "H_Overlap_Consistency": test(rows, "phi_L5_overlap", "phi_N3_S0", SEEDS["H_Overlap_Consistency"]),
    }
    t = tests
    t["H_Overlap_Presence"]["verdict"] = verdict_stab(t["H_Overlap_Presence"]["rho"], t["H_Overlap_Presence"]["p_perm"])
    t["C_Legacy_Continuity"]["verdict"] = verdict_cont(t["C_Legacy_Continuity"]["rho"], t["C_Legacy_Continuity"]["p_perm"])
    t["H_Overlap_Index_Presence"]["verdict"] = verdict_stab(t["H_Overlap_Index_Presence"]["rho"], t["H_Overlap_Index_Presence"]["p_perm"])
    c = t["H_Overlap_Consistency"]
    c["verdict"] = verdict_cons(c["n"], c["rho"], c["p_perm"])
    splice = ("Splice established" if t["H_Overlap_Presence"]["verdict"] == "CONFIRMED"
              and t["C_Legacy_Continuity"]["verdict"] == "PASS" else "not established")
    breaks = [s for s, v in t["H_Overlap_Presence"]["per_substrate"].items() if v < 0.30]
    # sensitivities (seed 480045)
    for r in rows:
        r["_scoi"] = (r["substrate"], r["brand"]) in S_COI or (r["substrate"], r["brand_name"]) in S_COI
    n3r1 = rebuild_n3(runs=("1",))
    for r in rows:
        r["pi_N3_S0_run1"] = n3r1[(r["substrate"], r["brand"])]["pi"]
    sens = {"S_COI": test(rows, "pi_L5_overlap", "pi_N3_S0", SEEDS["descriptives"], keep=lambda r: not r["_scoi"]),
            "N3_run1_only": test(rows, "pi_L5_overlap", "pi_N3_S0_run1", SEEDS["descriptives"])}
    res["tests"], res["splice"], res["series_break_categories"], res["sensitivities"] = tests, splice, breaks, sens

    # ---- draw-order robustness: the same tests with the brands in the brand table's (alphabetical) order
    trows = load_table()
    rob = {}
    for h, (xc, yc) in {"H_Overlap_Presence": ("pi_L5_overlap", "pi_N3_S0"),
                        "C_Legacy_Continuity": ("pi_L5_t3", "pi_L5_overlap"),
                        "H_Overlap_Index_Presence": ("P_L5_overlap", "P_N3_S0"),
                        "H_Overlap_Consistency": ("phi_L5_overlap", "phi_N3_S0")}.items():
        o = test(trows, xc, yc, SEEDS[h])
        rob[h] = {"rho": o["rho"], "p_perm": o["p_perm"], "ci95_rho": o["ci95_rho"]}
    res["robustness_table_order_draws"] = rob

    # ---- comparison with the scorer's file
    comp = []
    def add(name, mine, theirs, tol=TOL):
        if isinstance(mine, str) or isinstance(theirs, str):
            ok = mine == theirs
        else:
            ok = close(float(mine), float(theirs), tol)
        comp.append({"statistic": name, "scorer": theirs, "independent": mine, "match": ok})
    for h, mine in tests.items():
        sc = V["verdicts"][h]
        add(f"{h} n", mine["n"], sc["n"])
        add(f"{h} rho", mine["rho"], sc["rho"])
        add(f"{h} p_perm", mine["p_perm"], sc["p_perm"])
        add(f"{h} delta", mine["delta"], sc["delta"])
        add(f"{h} ci95_rho lo", mine["ci95_rho"][0], sc["ci95_rho"][0])
        add(f"{h} ci95_rho hi", mine["ci95_rho"][1], sc["ci95_rho"][1])
        for s in SUBS:
            add(f"{h} rho {s}", mine["per_substrate"][s], sc["per_substrate"][s]["rho"])
        add(f"{h} verdict", mine["verdict"], sc["verdict"])
    add("splice outcome", splice, V["splice"]["outcome"])
    add("series-break categories", json.dumps(breaks), json.dumps(V["splice"]["categories_with_series_break_label"]))
    for nm, key in (("S_COI", "S_COI"), ("N3_run1_only", "N3_run1_only")):
        sc = V["descriptives"]["sensitivities"][key]
        add(f"sensitivity {nm} n", sens[nm]["n"], sc["n"])
        add(f"sensitivity {nm} rho", sens[nm]["rho"], sc["rho"])
        add(f"sensitivity {nm} p_perm", sens[nm]["p_perm"], sc["p_perm"])
    rr, mb = res["run_records"], V["manipulation_checks"]["MC_Budget"]
    add("L5 calls (sidecar rows)", rr["L5_calls"], V["manipulation_checks"]["MC_Complete"]["answered"])
    add("L5 spend USD (sum of sidecar cost_usd)", rr["L5_cost_sum_usd"], mb["acquisition_usd"], 1e-8)
    add("coding spend USD (sum of coding sidecar cost_usd)", rr["coding_cost_sum_usd"], mb["coding_usd"], 1e-8)
    add("total spend USD", round(rr["L5_cost_sum_usd"] + rr["coding_cost_sum_usd"], 8), mb["total_usd"], 1e-8)
    res["comparison"] = comp
    res["all_match"] = all(c["match"] for c in comp)
    json.dump(res, open(args.out, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print(json.dumps(cmp, indent=1))
    print(json.dumps(rr, indent=1))
    print(json.dumps(rlev))
    for c in comp:
        print(f"{'OK ' if c['match'] else 'XX '} {c['statistic']}: scorer={c['scorer']} independent={c['independent']}")
    print("table-order draws:", json.dumps(rob))
    print("ALL MATCH" if res["all_match"] else "MISMATCH PRESENT")
    return 0 if res["all_match"] else 1


if __name__ == "__main__":
    sys.exit(main())
