#!/usr/bin/env python3
"""
fill_paper_v1_22.py -- fills papers/v1_22/v1_22_paper_template.md from v1.22's Stage 1 outputs (Grounding Paper B).

No number is typed in the template or here: every {{KEY}} is a leaf of a committed output file (or a named rounding
of one), and the provenance of each key (file and JSON path) is written beside the filled paper. Verdict words are
printed exactly as the scorer wrote them. The fill refuses if a key the template needs is missing, if any template
syntax is left, or if the Stage 1 file's verdicts and the HB2 carry file disagree.

Inputs (branch v1.22-results, commit c0b92d2, tag v1.22-stage1-scored):
  osf/methodology/v1_22/outputs/stage1/v122_stage1.json                 (locked scorer, Stage 1, run once)
  osf/methodology/v1_22/outputs/stage1/v122_hb2_for_v045.json           (HB2 as carried into v0.45)
  osf/methodology/v1_22/outputs/stage1_supplement/v122_stage1_supplement.json
  osf/methodology/v1_22/outputs/aias4_interface_check.json
  osf/methodology/v1_22/data/t5_brand_table_v1_22.csv.check.json
  osf/methodology/v1_22/data/reaudit/v1_22_sdri_t5.csv.record.json, window_pass3.json
Section 3.12 (study v1.25; branch gb-remaining-prereg, commit 1994664, copied byte-identical):
  osf/methodology/v1_25/outputs/stage1/v125_verdicts.json               (SHA-256 f2080888..., checked)
  osf/methodology/v1_13/audit/v1_13_audit_checks.json, window_pass1.json, window_pass2.json  (AQ4 contrast)

Usage: python3 papers/v1_22/fill_paper_v1_22.py
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "osf/methodology/v1_22"
PAPER = ROOT / "papers/v1_22"
FILES = {
    "S1": D / "outputs/stage1/v122_stage1.json",
    "HB2C": D / "outputs/stage1/v122_hb2_for_v045.json",
    "SUP": D / "outputs/stage1_supplement/v122_stage1_supplement.json",
    "A4": D / "outputs/aias4_interface_check.json",
    "T5C": D / "data/t5_brand_table_v1_22.csv.check.json",
    "SDRI": D / "data/reaudit/v1_22_sdri_t5.csv.record.json",
    "WIN": D / "data/reaudit/window_pass3.json",
    # Section 3.12 (study v1.25): its Stage 1 verdict file, copied byte-identical from branch gb-remaining-prereg,
    # commit 1994664 (SHA-256 f2080888...), and Paper A's pass-1 and pass-2 audit records for the AQ4 contrast.
    "V125": ROOT / "osf/methodology/v1_25/outputs/stage1/v125_verdicts.json",
    "AQ": ROOT / "osf/methodology/v1_13/audit/v1_13_audit_checks.json",
    "WIN1": ROOT / "osf/methodology/v1_13/audit/window_pass1.json",
    "WIN2": ROOT / "osf/methodology/v1_13/audit/window_pass2.json",
}
V125_SHA_PREFIX = "f2080888"
CAT = {"v19": "headphones", "v20": "skincare", "v21": "cosmetics", "v22": "automotive", "v23": "spirits"}
CLASS = {"brand_owned": "brand-owned", "reference": "reference", "forum_ugc": "forum/UGC", "news": "news",
         "review_editorial": "review/editorial", "retailer": "retailer"}
PROV = {"FABLE": "anthropic", "GPT": "openai", "GEMINI": "google"}
MODELS = (("claude-fable-5-2", "FABLE"), ("gpt-6-astra", "GPT"), ("gemini-4-argon", "GEMINI"))


def r3(x):
    s = f"{x:.3f}"
    return s.replace("-", "−") if x < 0 else s


def p3(x):
    return f"{x:.3f}"


def p4(x):
    return f"{x:.4f}"


def pct(x):
    return f"{100 * x:.1f}%"


def main():
    J = {k: json.loads(p.read_text()) for k, p in FILES.items()}
    S, V, P = J["S1"], {}, {}

    def put(key, value, src, path):
        V[key] = value
        P[key] = {"file": str(FILES[src].relative_to(ROOT)), "path": path}

    R = S["results"]
    for hb in ("HB1", "HB4"):
        for i, leg in enumerate(R[hb]["legs"]):
            c = leg["condition"]
            base = f"results.{hb}.legs[{i}]"
            put(f"{hb}_{c}_RHO", r3(leg["rho_w"]), "S1", base + ".rho_w")
            put(f"{hb}_{c}_P", p3(leg["p"]), "S1", base + ".p")
            put(f"{hb}_{c}_LO", r3(leg["ci90"]["lo"]), "S1", base + ".ci90.lo")
            put(f"{hb}_{c}_HI", r3(leg["ci90"]["hi"]), "S1", base + ".ci90.hi")
            put(f"{hb}_{c}_N", str(leg["n"]), "S1", base + ".n")
            put(f"{hb}_{c}_PERSUB", ", ".join(f"{CAT[k]} {v}" for k, v in leg["per_substrate"].items()), "S1",
                base + ".per_substrate")
        put(f"{hb}_V", R[hb]["verdict"], "S1", f"results.{hb}.verdict")
    L = S["parity"]["B-P1"]["legs"]
    for k, key in (("H1_Sep_Presence_S1", "PA_H1_S1"), ("H1_Sep_Presence_S0", "PA_H1_S0"),
                   ("H2_Sep_Consistency_S1", "PA_H2_S1"), ("H2_Sep_Consistency_S0", "PA_H2_S0")):
        put(key, r3(L[k]["recomputed"]), "S1", f"parity.B-P1.legs.{k}.recomputed")
    put("BP1_UNITS", str(S["parity"]["B-P1"]["units"]), "S1", "parity.B-P1.units")
    put("BP3_N", str(S["parity"]["B-P3"]["compared"]), "S1", "parity.B-P3.compared")
    h = R["HB2"]
    put("HB2_N", str(h["n"]), "S1", "results.HB2.n")
    put("HB2_RHO", r3(h["rho_pw"]), "S1", "results.HB2.rho_pw")
    put("HB2_P", p4(h["p_perm_one_sided"]), "S1", "results.HB2.p_perm_one_sided")
    put("HB2_LO", r3(h["ci95"][0]), "S1", "results.HB2.ci95[0]")
    put("HB2_HI", r3(h["ci95"][1]), "S1", "results.HB2.ci95[1]")
    put("HB2_V", h["verdict"], "S1", "results.HB2.verdict")
    put("HB2_V045", J["HB2C"]["HB2"]["v045_verdict"], "HB2C", "HB2.v045_verdict")
    if J["HB2C"]["verdict"] != h["verdict"] or J["HB2C"]["HB2"]["rho_pw"] != h["rho_pw"]:
        sys.exit("ERROR: HB2 carry file disagrees with Stage 1")
    h = R["HB3"]
    rows, lit, kept, drops = [], [], [], []
    for i, pr in enumerate(h["pairs"]):
        a, b = pr["pair"]
        n_lit = pr["n"] + sum(pr["dropped_substrates"].values())   # rated in both, before v1.13 paired()'s drop
        lit.append(n_lit)
        kept.append(pr["n"])
        rows.append(f"| runs {a} and {b} | {n_lit} | {pr['n']} | {r3(pr['rho_w'])} | "
                    f"{'yes' if pr['qualifies'] else 'no (below 30)'} |")
        if pr["dropped_substrates"]:
            cats = " and ".join(f"{CAT[k]} ({v} units)" for k, v in pr["dropped_substrates"].items())
            drops.append(f"{cats} out of runs {a} and {b}")
    put("HB3_TABLE", "\n".join(rows), "S1",
        "results.HB3.pairs[*] (rated in both = n + sum(dropped_substrates); then n, rho_w, qualifies)")
    lst = lambda v: ", ".join(map(str, v[:-1])) + " and " + str(v[-1])
    put("HB3_LIT_LIST", lst(lit), "S1", "results.HB3.pairs[*].n + sum(dropped_substrates)")
    put("HB3_N_LIST", lst(kept), "S1", "results.HB3.pairs[*].n")
    d = drops[0] if len(drops) == 1 else ", ".join(drops[:-1]) + ", and " + drops[-1] if drops else ""
    put("HB3_DROPS", "The rule takes " + d if drops else "The rule drops no category", "S1",
        "results.HB3.pairs[*].dropped_substrates")
    words = {0: "no pair", 1: "one pair", 2: "two pairs", 3: "all three pairs"}
    put("HB3_NQ_LIT", words[sum(1 for x in lit if x >= 30)], "S1",
        "results.HB3.pairs[*] rated-in-both >= 30 (count)")
    put("HB3_NQ", str(h["n_qualifying_pairs"]), "S1", "results.HB3.n_qualifying_pairs")
    put("HB3_REL1", r3(h["rel1"]), "S1", "results.HB3.rel1")
    put("HB3_REL3", r3(h["rel3"]), "S1", "results.HB3.rel3")
    put("HB3_V", h["verdict"], "S1", "results.HB3.verdict")
    put("R_V", R["R"], "S1", "results.R")
    put("GB", S["verdicts"]["GB"], "S1", "verdicts.GB")
    put("PA_VERDICT", S["paper_A_verdict"], "S1", "paper_A_verdict")
    sp = S["six_run_pairs"]
    within = [x["rho_w"] for x in sp if x["within_wave"]]
    cross = [x["rho_w"] for x in sp if not x["within_wave"]]
    put("SIX_N_PAIRS", str(len(sp)), "S1", "six_run_pairs")
    put("SIX_WITHIN_MIN", r3(min(within)), "S1", "six_run_pairs[within_wave].rho_w (min)")
    put("SIX_WITHIN_MAX", r3(max(within)), "S1", "six_run_pairs[within_wave].rho_w (max)")
    put("SIX_CROSS_MIN", r3(min(cross)), "S1", "six_run_pairs[cross].rho_w (min)")
    put("SIX_CROSS_MAX", r3(max(cross)), "S1", "six_run_pairs[cross].rho_w (max)")
    put("SIX_N_MIN", str(min(x["n"] for x in sp)), "S1", "six_run_pairs[*].n (min)")
    put("SIX_N_MAX", str(max(x["n"] for x in sp)), "S1", "six_run_pairs[*].n (max)")
    put("SIX_N30", str(sum(1 for x in sp if x["n"] >= 30)), "S1", "six_run_pairs[*].n >= 30 (count)")
    for w in ("t4", "t5", "pool"):
        put(f"RATED_{w.upper()}", str(R["rated"][w]), "S1", f"results.rated.{w}")
    for w in ("t4", "t5"):
        mq = S["MQ"][w]
        W = w.upper()
        for m, lab in MODELS:
            put(f"MQ2_{W}_{lab}", pct(mq["MQ2"][m]["share"]), "S1", f"MQ.{w}.MQ2.{m}.share")
            put(f"MQ8_{W}_{lab}", pct(J["SUP"]["MQ"][w]["MQ8"][PROV[lab]]["share_cited_in_sources"]), "SUP",
                f"MQ.{w}.MQ8.{PROV[lab]}.share_cited_in_sources")
        put(f"MQ3_{W}", pct(mq["MQ3"]["share"]), "S1", f"MQ.{w}.MQ3.share")
        put(f"MQ3_{W}_PAIRS", f"{mq['MQ3']['pairs']:,}", "S1", f"MQ.{w}.MQ3.pairs")
        put(f"MQ5_{W}_ZERO", pct(mq["MQ5"]["zero_share"]), "S1", f"MQ.{w}.MQ5.zero_share")
        put(f"MQ1_{W}", str(J["SUP"]["MQ"][w]["MQ1_parsed_s1_records"]), "SUP", f"MQ.{w}.MQ1_parsed_s1_records")
        put(f"MQ6_{W}", r3(J["SUP"]["MQ"][w]["MQ6"]["rho_gstar_g"]), "SUP", f"MQ.{w}.MQ6.rho_gstar_g")
        ans = mq["MQ10_answered_by_model"]
        put(f"MQ10_{W}", "all " + str(min(ans.values())) if len(set(ans.values())) == 1
            else ", ".join(str(v) for v in ans.values()), "S1", f"MQ.{w}.MQ10_answered_by_model")
        served_ok = all(v == [k] for k, v in mq["MQ9_served_ids"].items())
        put(f"MQ9_{W}", "the requested ID for every model" if served_ok else "a different ID", "S1",
            f"MQ.{w}.MQ9_served_ids")
    put("MQ5_T5_FLAT", ", ".join(CAT[s] for s in S["MQ"]["t5"]["MQ5"]["flat_substrates"]) or "none", "S1",
        "MQ.t5.MQ5.flat_substrates")
    put("MQ3_POOL", pct(S["MQ"]["pool"]["MQ3"]["share"]), "S1", "MQ.pool.MQ3.share")
    put("MQ6_POOL", r3(J["SUP"]["MQ"]["pool"]["MQ6"]["rho_gstar_g"]), "SUP", "MQ.pool.MQ6.rho_gstar_g")
    put("C5_USED", "was not used" if not S["MQ"]["t5"]["C5_arm_used"] else "was used", "S1", "MQ.t5.C5_arm_used")
    mq7 = J["SUP"]["MQ"]["MQ7_frozen_lists"]
    put("MQ7", "match their anchored hashes" if all(v["match"] for v in mq7.values()) else "DO NOT MATCH", "SUP",
        "MQ.MQ7_frozen_lists[*].match")
    for hb in ("HB44", "HB44b", "HB47b"):
        h = R[hb]
        put(f"{hb}_RHO", r3(h["rho_w"]), "S1", f"results.{hb}.rho_w")
        put(f"{hb}_P", p3(h["p"]), "S1", f"results.{hb}.p")
        put(f"{hb}_LO", r3(h["ci90"]["lo"]), "S1", f"results.{hb}.ci90.lo")
        put(f"{hb}_HI", r3(h["ci90"]["hi"]), "S1", f"results.{hb}.ci90.hi")
        put(f"{hb}_N", str(h["n"]), "S1", f"results.{hb}.n")
        put(f"{hb}_V", h["verdict"], "S1", f"results.{hb}.verdict")
        put(f"{hb}_DROP", ", ".join(f"{CAT[k]} ({v} units)" for k, v in h["dropped_substrates"].items()) or "none",
            "S1", f"results.{hb}.dropped_substrates")
    sup_pool = [k.split("|") for k in J["SUP"]["D48_with_R_star_S1_t4"]["R_star_S1_t4_column"]]
    if len(sup_pool) != R["rated"]["pool"]:
        sys.exit("ERROR: supplement's pooled-rated list differs from Stage 1's rated.pool")
    out_cats = sorted({c for c, _ in sup_pool} - set(R["HB46"]["categories_with_both"]))
    put("HB46_OUT", " and ".join(f"{CAT[c]}'s {sum(1 for x, _ in sup_pool if x == c)} rated units" for c in out_cats)
        if out_cats else "no rated unit", "SUP", "D48_with_R_star_S1_t4.R_star_S1_t4_column (keys per category not in "
        "results.HB46.categories_with_both)")
    put("HB48b_MISS", str(R["rated"]["pool"] - R["HB48b"]["n"]), "S1", "results.rated.pool minus results.HB48b.n")
    d46w = J["SUP"]["D46_search_surfaced_per_wave"]
    put("D46_T4", str(len(d46w["t4"])), "SUP", "D46_search_surfaced_per_wave.t4")
    put("D46_T5", str(len(d46w["t5"])), "SUP", "D46_search_surfaced_per_wave.t5")
    put("HB47b_ELIG", str(R["HB47b"]["eligible_il_units"]), "S1", "results.HB47b.eligible_il_units")
    for hb in ("HB46", "HB46b"):
        h = R[hb]
        put(f"{hb}_D", r3(h["delta"]), "S1", f"results.{hb}.delta")
        put(f"{hb}_P", p3(h["p"]), "S1", f"results.{hb}.p")
        put(f"{hb}_V", h["verdict"], "S1", f"results.{hb}.verdict")
        put(f"{hb}_NF", str(h["n_F"]), "S1", f"results.{hb}.n_F")
        put(f"{hb}_NNF", str(h["n_nonF"]), "S1", f"results.{hb}.n_nonF")
        put(f"{hb}_CATS", ", ".join(CAT[c] for c in h["categories_with_both"]), "S1",
            f"results.{hb}.categories_with_both")
    h = R["HB47"]
    put("HB47_N", str(h["n"]), "S1", "results.HB47.n")
    put("HB47_PERCAT", ", ".join(f"{CAT[k]} {v}" for k, v in h["per_category"].items()), "S1",
        "results.HB47.per_category")
    put("HB47_DBAR", f"{h['dbar']:.2f}", "S1", "results.HB47.dbar")
    put("HB47_SD", f"{h['sd']:.2f}", "S1", "results.HB47.sd")
    put("HB47_P", p3(h["p"]), "S1", "results.HB47.p")
    put("HB47_V", h["verdict"], "S1", "results.HB47.verdict")
    h = R["HB48"]
    put("HB48_N", str(h["n"]), "S1", "results.HB48.n")
    put("HB48_R", r3(h["R"]), "S1", "results.HB48.R")
    put("HB48_P", p4(h["p"]), "S1", "results.HB48.p")
    put("HB48_V", h["verdict"], "S1", "results.HB48.verdict")
    put("HB48_PERCLASS", "; ".join(f"{CLASS[k]} {r3(v)}" for k, v in h["per_class"].items()), "S1",
        "results.HB48.per_class")
    h = R["HB48b"]
    put("HB48b_N", str(h["n"]), "S1", "results.HB48b.n")
    put("HB48b_KFULL", str(h["full"]["k"]), "S1", "results.HB48b.full.k")
    put("HB48b_KRES", str(h["residual"]["k"]), "S1", "results.HB48b.residual.k")
    put("HB48b_ARI", r3(h["ari_vs_presence_tiers"]), "S1", "results.HB48b.ari_vs_presence_tiers")
    put("HB48b_V", h["cell"], "S1", "results.HB48b.cell")
    de = S["descriptives"]
    d44 = de["D44"]
    for t, lab in (("rich_top_tercile", "RICH"), ("sparse_bottom_tercile", "SPARSE")):
        put(f"D44_{lab}_MED", f"{d44[t]['median_g_star_pool']:.1f}", "S1", f"descriptives.D44.{t}.median_g_star_pool")
        put(f"D44_{lab}_RATED", f"{d44[t]['rated']} of {d44[t]['units']}", "S1", f"descriptives.D44.{t}.rated/units")
    jac = de["D45_t4_t5"]["jaccard_top20_domains_by_model"]
    for m, lab in MODELS:
        put(f"D45_JAC_{lab}", f"{jac[m]:.2f}", "S1", f"descriptives.D45_t4_t5.jaccard_top20_domains_by_model.{m}")
    d46 = de["D46"]
    put("D46_SURF_N", str(len(d46["F_units_search_surfaced"])), "S1", "descriptives.D46.F_units_search_surfaced")
    put("D46_DEFUNCT_ANS", str(sum(v["s1_answers"] for v in d46["defunct_D"].values())), "S1",
        "descriptives.D46.defunct_D[*].s1_answers (sum)")
    put("D46_BO_F", pct(d46["class_mix_answers_naming_F"]["brand_owned"]), "S1",
        "descriptives.D46.class_mix_answers_naming_F.brand_owned")
    put("D46_BO_NF", pct(d46["class_mix_answers_naming_nonF"]["brand_owned"]), "S1",
        "descriptives.D46.class_mix_answers_naming_nonF.brand_owned")
    d48 = de["D48"]
    for k, lab in (("own-site-led and named", "ON"), ("own-site-led and seldom named", "OS"),
                   ("third-party-led and named", "TN"), ("third-party-led and seldom named", "TS")):
        put(f"D48_{lab}", str(d48[k]), "S1", f"descriptives.D48.{k}")
    vc = S["verdict_changes"]
    names = {"S-COI": "S-COI (without Denon and the five agency-tie brands)",
             "S-Wave": "S-Wave (structure tests on t₅ alone)", "S-Cited": "S-Cited (cited sources only)"}
    rows = []
    for sname, ch in vc.items():
        if sname.startswith("S-LOCO:"):
            lab = f"S-LOCO, without {CAT[sname.split(':')[1]]}"
        else:
            lab = names.get(sname, sname)
        cells = "; ".join(f"{t}: {pv} $\\rightarrow$ {sv}" for t, (sv, pv) in ch.items())
        rows.append(f"| {lab} | {cells} |")
    put("SENS_TABLE", "\n".join(rows), "S1", "verdict_changes (each entry is [sensitivity, primary])")
    unchanged = [k for k in S["sensitivities"] if k not in ("S-LOCO", "_not_available") and k not in vc]
    unchanged += [f"S-LOCO without {CAT[k]}" for k in S["sensitivities"]["S-LOCO"] if f"S-LOCO:{k}" not in vc]
    put("SENS_UNCHANGED", ", ".join(unchanged) if unchanged else "none", "S1", "sensitivities minus verdict_changes")
    put("SENS_NA", " and ".join(S["sensitivities"]["_not_available"]), "S1", "sensitivities._not_available")
    pass_s = [k for k, ch in vc.items() if ch.get("GB", [None])[0] == "PASS"]
    lab_pass = [f"S-LOCO without {CAT[k.split(':')[1]]}" if k.startswith("S-LOCO:") else k for k in pass_s]
    put("SENS_PASS_N", {1: "one", 2: "two", 3: "three", 4: "four"}.get(len(pass_s), str(len(pass_s))), "S1",
        "verdict_changes[*].GB[0] == PASS (count)")
    put("SENS_PASS_LIST", ", ".join(lab_pass[:-1]) + " and " + lab_pass[-1] if len(lab_pass) > 1 else "".join(lab_pass),
        "S1", "verdict_changes[*].GB[0] == PASS")
    put("SIL_T1_CHANGES", "gives the same reading for every test" if not J["SUP"]["S-IL-t1"]["verdict_changes"]
        else "gives a different reading for at least one test",
        "SUP", "S-IL-t1.verdict_changes")
    put("SIL_T1_UNITS", str(J["SUP"]["S-IL-t1"]["units"]), "SUP", "S-IL-t1.units")
    put("T5C_N", str(J["T5C"]["v045_check"]["compared_values"]), "T5C", "v045_check.compared_values")
    put("T5C_MIS", str(J["T5C"]["v045_check"]["n_mismatches"]), "T5C", "v045_check.n_mismatches")
    put("SDRI_ROWS", str(J["SDRI"]["rows"]), "SDRI", "rows")
    put("SDRI_RATED", str(J["SDRI"]["rated_SDRI"]), "SDRI", "rated_SDRI")
    put("WIN_REQ", str(J["WIN"]["requests"]), "WIN", "requests")
    put("WIN_START", J["WIN"]["start_utc"][11:16], "WIN", "start_utc (HH:MM)")
    put("WIN_END", J["WIN"]["end_utc"][11:16], "WIN", "end_utc (HH:MM)")
    put("A4_OUTCOME", J["A4"]["outcome"], "A4", "outcome")
    put("A4_GB", J["A4"]["read_gate_GB"], "A4", "read_gate_GB")
    put("SCORER_SHA", S["scorer_sha256"][:12], "S1", "scorer_sha256 (first 12)")
    put("WRITTEN_UTC", S["written_utc"][11:16], "S1", "written_utc (HH:MM)")
    put("DECISION_TEXT", S["decision"]["text"], "S1", "decision.text")
    put("DECISION_DATE", S["decision"]["date"], "S1", "decision.date")
    put("DECISION_TIME", S["decision"]["time"], "S1", "decision.time")
    put("N_PERM", f"{S['draws']['permutation']:,}", "S1", "draws.permutation")
    put("N_BOOT", f"{S['draws']['bootstrap']:,}", "S1", "draws.bootstrap")

    # ---- Section 3.12: study v1.25 (structured-data stability, pass 1 to pass 3) ----
    if not hashlib.sha256(FILES["V125"].read_bytes()).hexdigest().startswith(V125_SHA_PREFIX):
        sys.exit("ERROR: v125_verdicts.json is not the pinned Stage 1 file (SHA-256 f2080888...)")
    W = J["V125"]
    put("V125_TAG", W["prereg_tag"], "V125", "prereg_tag")
    for key, name in (("RT", "H_SDRI_Retest"), ("RTS", "H_SDRI_Retest_site"), ("RTK", "H_SDRI_Retest_kg")):
        t = W["tests"][name]
        b = f"tests.{name}"
        put(f"{key}_N", str(t["n"]), "V125", b + ".n")
        put(f"{key}_RHO", r3(t["rho_w"]), "V125", b + ".rho_w")
        put(f"{key}_P", p4(t["p_one_sided"]), "V125", b + ".p_one_sided")
        put(f"{key}_LO", r3(t["ci90"]["lo"]), "V125", b + ".ci90.lo")
        put(f"{key}_HI", r3(t["ci90"]["hi"]), "V125", b + ".ci90.hi")
        put(f"{key}_V", t["verdict"], "V125", b + ".verdict")
        put(f"{key}_PERSUB", ", ".join(f"{CAT[k]} {v}" for k, v in t["per_substrate"].items()), "V125",
            b + ".per_substrate")
        put(f"{key}_DROP", ", ".join(CAT[k] for k in t["dropped_substrates"]) or "none", "V125",
            b + ".dropped_substrates")
        s = W["sensitivities"][f"S-COI/{name}"]
        sb = f"sensitivities.S-COI/{name}"
        put(f"{key}_COI_N", str(s["n"]), "V125", sb + ".n")
        put(f"{key}_COI_RHO", r3(s["rho_w"]), "V125", sb + ".rho_w")
        put(f"{key}_COI_P", p4(s["p_one_sided"]), "V125", sb + ".p_one_sided")
        put(f"{key}_COI_V", s["verdict"], "V125", sb + ".verdict")
    nperm = {t["n_perm"] for t in W["tests"].values()}
    nboot = {t["ci90"]["draws"] for t in W["tests"].values()}
    if len(nperm) != 1 or len(nboot) != 1:
        sys.exit("ERROR: v1.25 tests differ in draws")
    put("V125_NPERM", f"{nperm.pop():,}", "V125", "tests[*].n_perm")
    put("V125_NBOOT", f"{nboot.pop():,}", "V125", "tests[*].ci90.draws")
    vc = W["verdict_changes_under_sensitivities"]
    put("V125_COI_CHANGES", "gives the same reading for every test" if not vc
        else "gives a different reading for " + ", ".join(map(str, vc)), "V125",
        "verdict_changes_under_sensitivities")
    dc = W["D_Change"]
    put("DC_UNITS", str(dc["units_in_both"]), "V125", "D_Change.units_in_both")
    put("DC_SITE_CH", str(dc["site_set_changed"]["changed"]), "V125", "D_Change.site_set_changed.changed")
    put("DC_SITE_N", str(dc["site_set_changed"]["n"]), "V125", "D_Change.site_set_changed.n")
    put("DC_SITE_PCT", pct(dc["site_set_changed"]["changed"] / dc["site_set_changed"]["n"]), "V125",
        "D_Change.site_set_changed.changed / n")
    put("DC_KG_CH", str(dc["kg_set_changed"]["changed"]), "V125", "D_Change.kg_set_changed.changed")
    put("DC_KG_N", str(dc["kg_set_changed"]["n"]), "V125", "D_Change.kg_set_changed.n")
    fl = dc["indicator_flips"]
    put("DC_FLIPS_SITE", ", ".join(f"{i} {fl[i]['flipped']}" for i in ("i1", "i2", "i3", "i4", "i5")), "V125",
        "D_Change.indicator_flips.i1..i5.flipped")
    put("DC_FLIPS_SITE_N", str(fl["i1"]["n"]), "V125", "D_Change.indicator_flips.i1.n")
    if len({fl[i]["n"] for i in ("i1", "i2", "i3", "i4", "i5")}) != 1:
        sys.exit("ERROR: site indicators differ in n")
    put("DC_FLIPS_KG", str(sum(fl[i]["flipped"] for i in ("i6", "i7", "i8"))), "V125",
        "D_Change.indicator_flips.i6..i8.flipped (sum)")
    tr = dc["p1_outcome_transitions"]
    lab = {"ok": "fetched", "blocked": "blocked", "robots_unavailable": "robots.txt unreadable"}
    put("DC_TRANS", "; ".join(f"{lab[a]} to {lab[b]} {v}" for a, b, v in
                              ((*k.split("->"), v) for k, v in tr.items())), "V125", "D_Change.p1_outcome_transitions")
    put("DC_LOST", str(sum(v for k, v in tr.items() if k.split("->")[0] == "ok" and k.split("->")[1] != "ok")),
        "V125", "D_Change.p1_outcome_transitions[ok->not ok] (sum)")
    put("DC_GAINED", str(sum(v for k, v in tr.items() if k.split("->")[0] != "ok" and k.split("->")[1] == "ok")),
        "V125", "D_Change.p1_outcome_transitions[not ok->ok] (sum)")
    from datetime import datetime
    t1 = datetime.fromisoformat(J["WIN1"]["start_utc"])
    t2 = datetime.fromisoformat(J["WIN2"]["start_utc"])
    t3 = datetime.fromisoformat(J["WIN"]["start_utc"].replace("Z", "+00:00"))
    put("GAP13_DAYS", str((t3 - t1).days), "WIN", "start_utc minus window_pass1.start_utc (whole days)")
    g12 = t2 - t1
    put("GAP12", f"{g12.days} days {round(g12.seconds / 3600)} hours", "WIN2",
        "start_utc minus window_pass1.start_utc (hours rounded, as Paper A's AQ4 text)")
    aq = J["AQ"]["AQ4"]
    put("AQ4_BOTH", str(aq["units_ok_in_both"]), "AQ", "AQ4.units_ok_in_both")
    put("AQ4_CH", str(aq["changed"]), "AQ", "AQ4.changed")
    put("AQ4_PCT", f"{100 * aq['share_changed']:.0f}%", "AQ", "AQ4.share_changed")

    tpl = (PAPER / "v1_22_paper_template.md").read_text(encoding="utf-8")
    need = set(re.findall(r"\{\{([A-Za-z0-9_]+)\}\}", tpl))
    missing = sorted(need - set(V))
    if missing:
        sys.exit(f"ERROR: template keys without a value: {missing}")
    out = re.sub(r"\{\{([A-Za-z0-9_]+)\}\}", lambda m: V[m.group(1)], tpl)
    for bad in ("{{", "{%"):
        if bad in out:
            sys.exit(f"ERROR: template syntax {bad!r} left in the filled paper")
    (PAPER / "v1_22_paper_draft.md").write_text(out, encoding="utf-8")
    prov = {"synthetic": False,
            "inputs_sha256": {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in FILES.items()},
            "inputs": {k: str(p.relative_to(ROOT)) for k, p in FILES.items()},
            "values": {k: {"value": V[k], **P[k]} for k in sorted(need)}}
    (PAPER / "v1_22_paper_draft_provenance.json").write_text(json.dumps(prov, indent=1, ensure_ascii=False))
    print(f"filled {len(need)} keys -> {PAPER / 'v1_22_paper_draft.md'}")


if __name__ == "__main__":
    main()
