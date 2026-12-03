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
}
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
    rows = []
    for i, pr in enumerate(h["pairs"]):
        a, b = pr["pair"]
        rows.append(f"| runs {a} and {b} | {pr['n']} | {r3(pr['rho_w'])} | "
                    f"{'yes' if pr['qualifies'] else 'no (below 30)'} |")
    put("HB3_TABLE", "\n".join(rows), "S1", "results.HB3.pairs[*]")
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
    put("SIL_T1_CHANGES", "changes no verdict" if not J["SUP"]["S-IL-t1"]["verdict_changes"] else "changes verdicts",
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
