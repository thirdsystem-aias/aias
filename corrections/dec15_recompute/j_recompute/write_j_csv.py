"""Write J_RECOMPUTE.csv from the result files of v18_rebuild.py, v19_candidates.py and
v18_E_alternatives.py (full precision; no rounding by hand)."""
import csv
import json
import os as _os

D = _os.environ.get("RECOMPUTE_OUT") or _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "results")
v18 = json.load(open(f"{D}/v18_rebuild_results.json"))
v19 = json.load(open(f"{D}/v19_candidates_registered_J.json"))["variants"]
alt = json.load(open(f"{D}/v18_E_alternatives.json"))
pf, pt, cf, ct = (v18[k] for k in ("published_coding__float", "published_coding__ties",
                                   "apostrophe_recode__float", "apostrophe_recode__ties"))
px, cx = v18["published_coding__exact"], v18["apostrophe_recode__exact"]

rows = [
    ["J01", "Test statistic of H_PositionalDissociation, n = 74 (published: rho(phi, J) with J as scored; registered: rho(phi, J_adj) because the contingency fires)", "v1.8",
     pf["rho_phi_Jscored"], pt["rho_phi_Jscored"], pf["rho_phi_Jadj"], pt["rho_phi_Jadj"], ct["rho_phi_Jadj"], ct["rho_phi_Jscored"]],
    ["J02", "rho(J, mu), n = 74 (small-set trigger 0.50)", "v1.8",
     pf["rho_Jscored_mu"], pt["rho_Jscored_mu"], pf["rho_Jreg_mu"], pt["rho_Jreg_mu"], ct["rho_Jreg_mu"], ct["rho_Jscored_mu"]],
    ["J03", "rho(phi, J_def) before the chance correction (reference only)", "v1.8",
     "", "", pf["rho_phi_Jreg_raw"], pt["rho_phi_Jreg_raw"], ct["rho_phi_Jreg_raw"], ""],
    ["J04", "rho(J_adj, mu) (reference only)", "v1.8", "", "", pf["rho_Jadj_mu"], pt["rho_Jadj_mu"], ct["rho_Jadj_mu"], ""],
    ["J05", "Discordant brands, percentile rule (verdict-bearing only if |rho| <= 0.70)", "v1.8",
     pf["n_discordant_Jscored"], pt["n_discordant_Jscored"], pf["n_discordant_Jadj"], pt["n_discordant_Jadj"], ct["n_discordant_Jadj"], ct["n_discordant_Jscored"]],
    ["J06", "n (phi defined and named by at least two models)", "v1.8", pf["n_J"], pt["n_J"], pf["n_J"], pt["n_J"], ct["n_J"], ct["n_J"]],
    ["J07", "H_PositionalDissociation verdict", "v1.8",
     pf["verdict_as_scored"], pt["verdict_as_scored"], pf["verdict_registered"], pt["verdict_registered"], ct["verdict_registered"], ct["verdict_as_scored"]],
]
for k in ("V0", "PP", "D84"):
    rows.append([f"J08-{k}", f"E[J|sizes] alternative {k}: rho(phi, J_adj) (exact ties); D84 is the 84-brand fork outside the locked domain",
                 "v1.8", "", "", "", alt["published"][k]["rho_phi_Jadj"],
                 alt["recode"][k]["rho_phi_Jadj"], ""])
cols = ["id", "statistic", "study", "published_float", "published_exact_ties",
        "registered_J_float_dec5", "registered_J_exact_ties_dec5", "registered_J_combined", "J_as_scored_combined"]

SPECS = ["C_phiJ+FLOOR+ADD", "C_phiJ+FLOOR+MOD", "C_phiJ+SHRINK+ADD", "C_phiJ+SHRINK+MOD"]


def cand(variant, spec):
    return next(r for r in v19[variant]["table"] if r["spec"] == spec)


i = 10
for spec in SPECS:
    for field, lab in (("K1_t1", "K1 at t1"), ("K1_t2", "K1 at t2"), ("K2_t1", "K2 at t1"), ("K2_t2", "K2 at t2"),
                       ("K3m_t1", "K3 margin dA - dP at t1 (points)"), ("K3m_t2", "K3 margin dA - dP at t2 (points)"),
                       ("retest_A", "retest of A, t1 to t2"), ("retest_C", "retest of C, t1 to t2"),
                       ("passes_all", "passes K1 to K3 at both waves")):
        def val(variant):
            r = cand(variant, spec)
            if field.startswith("K3m"):
                w = field[-2:]
                return r[f"dA_{w}"] - r[f"dP_{w}"]
            return r[field]
        rows.append([f"J{i}", f"v1.9 {spec}: {lab}", "v1.9",
                     val("published|float|J_scored"), val("published|ties|J_scored"),
                     val("published|float|J_registered"), val("published|ties|J_registered"),
                     val("recode|ties|J_registered"), val("recode|ties|J_scored")])
        i += 1
rows.append([f"J{i}", "v1.9 Stage 1 selection (candidates passing all constraints)", "v1.9",
             v19["published|float|J_scored"]["selected"] or "none (no composite)",
             v19["published|ties|J_scored"]["selected"] or "none (no composite)",
             v19["published|float|J_registered"]["selected"] or "none (no composite)",
             v19["published|ties|J_registered"]["selected"] or "none (no composite)",
             v19["recode|ties|J_registered"]["selected"] or "none (no composite)",
             v19["recode|ties|J_scored"]["selected"] or "none (no composite)"])
with open(f"{D}/J_RECOMPUTE.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(cols)
    w.writerows(rows)
print(len(rows), "rows")
