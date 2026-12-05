"""v0.29 numbers for the Dec 5, 2026 correction draft, read by code from the locked outputs.

Sources (git show, no working tree touched):
  v0.25 verdicts  cc36d7a:osf/v25/v25_verdicts.json   (= OSF v25, per A15 section 5)
  v0.26 verdicts  f89bb13:osf/v26/v26_verdicts.json   (= OSF v26)
  v0.29 verdicts  191a793:osf/v29/v29_verdicts.json   (= OSF v29/data)
  v0.29 prereg    v0.29-prereg-r1 (a66c8d8): DISCRIMINANT_EXCLUSIONS
Usage: python3 recompute_v0_29.py /path/to/aias/repo
"""
import json, re, subprocess, sys

REPO = sys.argv[1] if len(sys.argv) > 1 else "."


def show(spec):
    return subprocess.run(["git", "-C", REPO, "show", spec], check=True,
                          capture_output=True, text=True).stdout


def load(spec):
    return json.loads(show(spec).replace("NaN", "null"))


v25 = load("cc36d7a:osf/v25/v25_verdicts.json")
v26 = load("f89bb13:osf/v26/v26_verdicts.json")
v29 = load("191a793:osf/v29/v29_verdicts.json")
pre = show("v0.29-prereg-r1:prereg/v0_29_cv_baseline_content.py")

prim = next(h for h in v25["hypotheses"] if h["hypothesis"] == "H_CV_Primary")["statistics"]
pooled = v26["hypotheses"]["H_PV_Pooled"]
per = v26["per_substrate"]
excl = re.search(r"DISCRIMINANT_EXCLUSIONS\s*=\s*(\[.*?\])", pre).group(1)

out = {}
out["v25_primary_rho_p_n"] = (prim["rho"], prim["p_value"], prim["n"])
out["v25_primary_ci_verdict_file"] = (prim["ci_lower"], prim["ci_upper"], prim["bootstrap_method"])
out["v26_pooled_rho_p_n"] = (pooled["rho"], pooled["p"], pooled["n"])
out["v29_published_C1_C2_C3_verdict"] = (v29["result"]["C1_convergent"]["rho"],
                                         v29["result"]["C2_discriminant"]["rho"],
                                         v29["result"]["C3_campbell_fiske_gap"]["value"],
                                         v29["result"]["verdict"])
c3 = round(abs(prim["rho"]) - abs(pooled["rho"]), 4)
out["C3_recomputed_from_inherited_4dp"] = c3
out["C3_matches_published"] = c3 == v29["result"]["C3_campbell_fiske_gap"]["value"]
out["prereg_DISCRIMINANT_EXCLUSIONS"] = excl
out["v26_per_substrate"] = {k: (v.get("spearman_rho"), v.get("spearman_p"), v["n_listed"]) for k, v in per.items()}
# pooled n = 88 includes kitchen knives (v0.16 retrofit), headphones (v0.19), skincare (v0.20), cosmetics (v0.21)
n_excluded = sum(per[k]["n_listed"] for k in ("audiophile_headphones", "skincare", "cosmetics"))
out["pooled_brands_from_v19_v20_v21"] = f"{n_excluded} of {pooled['n']}"
kk = per["kitchen_knives"]
c3_lit = round(abs(prim["rho"]) - abs(round(kk["spearman_rho"], 4)), 4)
out["literal_exclusion_referent_v016_only"] = (round(kk["spearman_rho"], 4), round(kk["spearman_p"], 3), kk["n_listed"])
out["C3_under_literal_exclusion"] = c3_lit
c2_pass = abs(kk["spearman_rho"]) < 0.20 and kk["spearman_p"] >= 0.05
out["verdict_under_literal_exclusion"] = "CONFIRMED" if (prim["p_value"] < 0.05 and c2_pass and c3_lit > 0) else "CHECK"
v26_cell = v26["hypotheses"]["H_PV_CellA"]
out["v26_cellA_n_and_other_n_verdict_file"] = (v26_cell["n_cell_a"], v26_cell["n_other"])
for k, v in out.items():
    print(f"{k}: {v}")
