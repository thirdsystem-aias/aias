"""Recompute the v1.8 J numbers from the locked results.

Independent of the other recompute scripts in this repository. Reads only the locked results at tag v1.8-results-r1
(instrument table and verdicts JSON) with `git show`, so no working tree is touched.

J as implemented (scorer): mean Jaccard over pairs of models that BOTH name the brand.
J as defined (prereg r4 COMPUTATION["J"]; paper 2.3): mean over model pairs (m, m') of the
6-model panel with non-empty union. A pair of one naming and one non-naming model scores 0, so
    J_def = J_impl * C(n,2) / (C(n,2) + n*(6-n)),   n = number of models naming the brand.
E[J|sizes]: each model's frame set is a uniform random subset of its observed size k of F = 6
frames, independent across models; per pair the exact hypergeometric expectation of
|A & B| / |A | B|; mixed pairs have expectation 0. J_adj = (J - E) / (1 - E).
Spearman: "float" = scipy on floats, as the scorer does; "exact" = average ranks on exact
fractions, so equal values share a rank.
Usage: python3 recompute_v1_8_j.py /path/to/aias/repo
"""
import csv, io, json, subprocess, sys
from fractions import Fraction
from itertools import combinations
from math import comb
import numpy as np
from scipy import stats

REPO = sys.argv[1] if len(sys.argv) > 1 else "."
TAG = "v1.8-results-r1"
F = 6
M = 6


def show(path):
    return subprocess.run(["git", "-C", REPO, "show", f"{TAG}:{path}"], check=True,
                          capture_output=True, text=True).stdout


rows = list(csv.DictReader(io.StringIO(show("osf/methodology/v1_8/v1_8_instrument_table.csv"))))
verd = json.loads(show("osf/methodology/v1_8/v1_8_verdicts.json"))


def frac(x, den=10**7):
    f = Fraction(x).limit_denominator(den)
    assert abs(float(f) - x) < 1e-12, (x, f)
    return f


def e_pair(a, b):
    tot = Fraction(0)
    for i in range(max(0, a + b - F), min(a, b) + 1):
        p = Fraction(comb(a, i) * comb(F - a, b - i), comb(F, b))
        tot += p * Fraction(i, a + b - i)
    return tot


def avg_ranks(vals):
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


def rho_exact(x, y):
    return float(stats.pearsonr(avg_ranks(x), avg_ranks(y))[0])


def rho_float(x, y):
    r, p = stats.spearmanr(np.array(x, float), np.array(y, float))
    return float(r), float(p)


units = []
for r in rows:
    k = json.loads(r["k_per_model"])
    assert len(k) == M and max(k) <= F
    u = {"sub": r["substrate"], "brand": r["brand"], "k": k, "n": sum(1 for v in k if v > 0),
         "mu": float(r["mu"]), "phi_def": r["phi_defined"] == "True",
         "J_flag": r["J_defined"] == "True"}
    u["mu_x"] = Fraction(sum(k), M * F)
    assert abs(float(u["mu_x"]) - u["mu"]) < 1e-12
    if u["phi_def"]:
        u["phi"] = float(r["phi"])
        u["phi_x"] = frac(u["phi"])
    if u["J_flag"]:
        u["J_impl"] = float(r["J"])
        u["J_impl_x"] = frac(u["J_impl"], 10**6)
        n = u["n"]
        assert n == int(r["J_n_models"]) and n >= 2
        both, union = comb(n, 2), comb(n, 2) + n * (M - n)
        u["J_dx"] = u["J_impl_x"] * both / union
        u["J_d"] = u["J_impl"] * both / union
        ks = [v for v in k if v > 0]
        E = sum((e_pair(a, b) for a, b in combinations(ks, 2)), Fraction(0)) / union
        u["E"] = E
        u["J_adj_x"] = (u["J_dx"] - E) / (1 - E)
        u["J_adj"] = (u["J_d"] - float(E)) / (1 - float(E))
    units.append(u)

out = {}
P = [u for u in units if u["phi_def"]]
JD = [u for u in units if u["phi_def"] and u["J_flag"]]
out["n_units"] = len(units)
out["n_phi_defined"] = len(P)
out["n_J_defined"] = len(JD)
out["n_readings_differ"] = sum(1 for u in JD if u["J_dx"] != u["J_impl_x"])
out["naming_count_distribution"] = {n: sum(1 for u in JD if u["n"] == n) for n in range(2, 7)}

pub = verd["verdicts"]["H_PositionalDissociation"] if "verdicts" in verd else verd["H_PositionalDissociation"]
out["published_verdict"] = pub["verdict"]
out["published_rho_phi_J"] = pub["stat"]["rho"]
out["published_n_discordant"] = pub["stat"].get("n_discordant_union")
out["rho_phi_Jimpl_float"], _ = rho_float([u["phi"] for u in JD], [u["J_impl"] for u in JD])
out["rho_phi_Jimpl_exact"] = rho_exact([u["phi_x"] for u in JD], [u["J_impl_x"] for u in JD])

out["rho_Jimpl_mu_float"], out["p_Jimpl_mu_float"] = rho_float([u["J_impl"] for u in JD], [u["mu"] for u in JD])
out["rho_Jimpl_mu_exact"] = rho_exact([u["J_impl_x"] for u in JD], [u["mu_x"] for u in JD])
out["rho_Jdef_mu_float"], out["p_Jdef_mu_float"] = rho_float([u["J_d"] for u in JD], [u["mu"] for u in JD])
out["rho_Jdef_mu_exact"] = rho_exact([u["J_dx"] for u in JD], [u["mu_x"] for u in JD])

out["rho_phi_Jadj_float"], out["p_phi_Jadj_float"] = rho_float([u["phi"] for u in JD], [u["J_adj"] for u in JD])
out["rho_phi_Jadj_exact"] = rho_exact([u["phi_x"] for u in JD], [u["J_adj_x"] for u in JD])
out["rho_Jadj_mu_exact"] = rho_exact([u["J_adj_x"] for u in JD], [u["mu_x"] for u in JD])
out["rho_phi_Jdef_float"], _ = rho_float([u["phi"] for u in JD], [u["J_d"] for u in JD])
out["rho_phi_Jdef_exact"] = rho_exact([u["phi_x"] for u in JD], [u["J_dx"] for u in JD])

TRIG, CEIL = 0.50, 0.70
fires = abs(out["rho_Jdef_mu_float"]) > TRIG and abs(out["rho_Jdef_mu_exact"]) > TRIG
red = abs(out["rho_phi_Jadj_float"]) > CEIL and abs(out["rho_phi_Jadj_exact"]) > CEIL
out["contingency_fires_under_definition"] = fires
out["contingency_fires_under_implementation"] = abs(out["rho_Jimpl_mu_float"]) > TRIG
out["verdict_under_definition"] = "FALSIFIED (|rho| > 0.70, redundant)" if (fires and red) else "CHECK"

out["rho_phi_mu_84_float"], _ = rho_float([u["phi"] for u in P], [u["mu"] for u in P])
out["rho_phi_mu_84_exact"] = rho_exact([u["phi_x"] for u in P], [u["mu_x"] for u in P])
out["distinct_phi_float"] = len({u["phi"] for u in P})
out["distinct_phi_exact"] = len({u["phi_x"] for u in P})

for name in ["Sisley", "Audeze", "Stax", "Honda"]:
    u = next(u for u in JD if u["brand"] == name)
    out[f"unit_{name}"] = {"k": u["k"], "n": u["n"], "J_impl": str(u["J_impl_x"]),
                           "J_def": str(u["J_dx"]), "E": str(u["E"]),
                           "J_adj": f"{u['J_adj_x']} = {float(u['J_adj_x']):.6f}"}

# pooled rho(phi, mu) with ranks standardised within each framing (Nov 30 erratum item 1):
# v0.34 and v0.35 = the 84 phi-defined units; v0.36 = phi-defined and CV_raw-undefined (29)
for u, r in zip(units, rows):
    u["cv_raw_def"] = r["cpc_raw_defined"] == "True"
LR = [u for u in P if not u["cv_raw_def"]]
out["n_low_recall_v036"] = len(LR)
out["rho_phi_mu_29_float"], _ = rho_float([u["phi"] for u in LR], [u["mu"] for u in LR])
out["rho_phi_mu_29_exact"] = rho_exact([u["phi_x"] for u in LR], [u["mu_x"] for u in LR])


def z(v):
    v = np.asarray(v, float)
    return (v - v.mean()) / v.std()


def pooled(exact):
    xs, ys = [], []
    for S in (P, P, LR):
        if exact:
            rx, ry = avg_ranks([u["phi_x"] for u in S]), avg_ranks([u["mu_x"] for u in S])
        else:
            rx = stats.rankdata([u["phi"] for u in S]); ry = stats.rankdata([u["mu"] for u in S])
        xs.append(z(rx)); ys.append(z(ry))
    return float(stats.pearsonr(np.concatenate(xs), np.concatenate(ys))[0])


out["pooled_standardised_rho_phi_mu_float"] = pooled(False)
out["pooled_standardised_rho_phi_mu_exact"] = pooled(True)

for kk, v in out.items():
    print(f"{kk}: {v}")
