#!/usr/bin/env python3
"""
v1.29 paper -- filler (forked from fill_paper_v1_28.py). Every number in the paper is a {{key}} in
v1_29_paper_template.md, resolved here from a recorded file of the locked, already-scored study and logged with its
file and key in v1_29_paper_draft_provenance.json. Nothing is re-scored. The only arithmetic is formatting, counts and
sums of recorded fields (calls, per-call costs, call times), min/max over recorded values, and percent of recorded shares.
The output files of record (verdicts, unit table, SCORED_ONCE) are checked against the SHA-256 that the OSF read-back
recorded (postlock/osf_deposit_results_v1_29.json). Refuses a template key with no value.
r1 additions: S7 from the post-lock audit of PL-6 (labelled as computed after scoring), the Financial interests paragraph of
19 December 2026 (asserted verbatim), the pre-lock trial figures, the record-derived times, and the OSF folder listing
(papers/v1_29/osf_listing_v1_29_r1.json, taken through the public API on 19 December 2026).
Usage: python3 papers/v1_29/fill_paper_v1_29.py
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S = ROOT / "osf/methodology/v1_29"
M = ROOT / "osf/methodology"
HERE = Path(__file__).resolve().parent
FILES = {
    "verdicts": S / "outputs/v129_verdicts.json",
    "table": S / "outputs/v129_unit_table.csv",
    "scored": S / "outputs/SCORED_ONCE_v1_29.json",
    "raw": S / "data/v129_raw.jsonl",
    "guard": S / "data/v129_guard_log.jsonl",
    "prereg": S / "prereg/PRE_REGISTRATION_v1_29.md",
    "manifest": S / "prereg/LOCK_MANIFEST_v1_29.sha256",
    "anchor": S / "anchor/osf_anchor_v1_29.json",
    "precision": S / "prereg/precision_v1_29.json",
    "sim": S / "dryrun/sim_v1_29.json",
    "trial1": S / "prereg/trial_v1_29.json",
    "trial2": S / "prereg/trial_r3_v1_29.json",
    "setrec": S / "postlock/parallel_set_v1_29.json",
    "setcalls": S / "postlock/set_calls_v1_29.jsonl",
    "same": S / "postlock/same_situation_v1_29.json",
    "bfree": S / "postlock/mc_brandfree_v1_29.json",
    "osfdep": S / "postlock/osf_deposit_results_v1_29.json",
    "v119": M / "v1_19/outputs/v119_verdicts.json",
    "audit": S / "postlock/s7_audit/s7_postlock_audit_v1_29.json",
    "tcalls1": S / "prereg/trial_calls_v1_29.jsonl",
    "tcalls2": S / "prereg/trial_calls_r3_v1_29.jsonl",
    "setanchor": S / "postlock/set_anchor_v1_29.json",
    "osfgaps": S / "postlock/osf_deposit_gaps_pl6_v1_29.json",
    "osfpl34": S / "postlock/osf_deposit_pl3_pl4_v1_29.json",
    "osflist": HERE / "osf_listing_v1_29_r1.json",
    "devanchor": S / "anchor/DEVIATIONS.md",
}
FIN_TEXT = ("Apart from the employment declared above, the author held no shares, paid position or patent in any entity whose "
            "interests the results could affect when this paper was posted. Since December 16, 2026, his website, thirdsystem.ai, "
            "has offered paid brand diagnostics based on the AIAS measure, to be provided by a company, Third System, that he is "
            "setting up. It had no clients when this paper was posted.")
VAL, PROV, VAL_RAW = {}, {}, {}
f3 = lambda x: f"{x:.3f}".replace("-", "−")
f2 = lambda x: f"{x:.2f}"
f0 = lambda x: f"{x:.0f}"
pct = lambda x: f"{100 * x:.1f}"
pct0 = lambda x: f"{100 * x:.0f}"
CAT = ["v0.19", "v0.20", "v0.21", "v0.22", "v0.23"]


def rel(src):
    return str(FILES[src].relative_to(ROOT))


def put(name, value, fmt, src, key):
    VAL[name] = fmt(value) if fmt else str(value)
    PROV[name] = {"text": VAL[name], "value": value if isinstance(value, (int, float, str, bool)) else str(value),
                  "file": rel(src), "key": key}


def leaf(doc, path):
    o = doc
    for k in path.split("/"):
        o = o[int(k)] if isinstance(o, list) else o[k]
    return o


def load():
    d = {}
    dep = json.loads(FILES["osfdep"].read_text())
    want = {Path(f["osf_path"]).name: f["sha256"] for f in dep["files"]}
    for k in ("verdicts", "table", "scored"):
        h = hashlib.sha256(FILES[k].read_bytes()).hexdigest()
        if h != want[FILES[k].name]:
            sys.exit(f"ERROR: {FILES[k].name} is not the file the OSF read-back recorded")
    for k, p in FILES.items():
        if p.suffix == ".json":
            d[k] = json.loads(p.read_text())
        elif p.suffix == ".md":
            d[k] = p.read_text(encoding="utf-8")
        elif p.suffix == ".jsonl":
            d[k] = [json.loads(l) for l in p.open()]
    rawh = hashlib.sha256(FILES["raw"].read_bytes()).hexdigest()
    if rawh != d["scored"]["raw_sha256"]:
        sys.exit("ERROR: the raw file is not the one the scoring run read")
    with FILES["table"].open() as f:
        d["table_rows"] = list(csv.DictReader(f))
    return d


def coi_paragraph():
    p = FILES["prereg"]
    want = [l.split()[0] for l in FILES["manifest"].read_text().splitlines() if l.strip().endswith("PRE_REGISTRATION_v1_29.md")]
    if not want or hashlib.sha256(p.read_bytes()).hexdigest() != want[0]:
        sys.exit("ERROR: the pre-registration is not the locked file")
    m = re.search(r"^\*\*Conflict of interest\.\*\* (.+)$", p.read_text(encoding="utf-8"), re.M)
    coi = m.group(1).strip()
    old = "this pre-registration is locked and deposited before any v1.29 call"
    new = "the pre-registration was locked and deposited before any v1.29 call"
    if coi.count(old) != 1:
        sys.exit("ERROR: the COI paragraph does not contain the expected locked phrase")
    coi = coi.replace(old, new)
    # conformance to the source records (Entry 0 Part B): the canonical phrasings must be present
    for need in ("Harman International (audio systems)", "Samsung SDI (battery cells)", "Samsung Display (infotainment)",
                 "tier-2/3 component supply relationships", "non-competitive", "no operational restriction on registry composition",
                 "AKG was substituted with Denon before the v0.19 pre-registration lock",
                 "AKG's parent, Harman International, is a Samsung subsidiary"):
        if need not in coi:
            sys.exit(f"ERROR: COI paragraph lacks the canonical phrase: {need}")
    return coi.replace("$", r"\$") + " <!-- [voice:answer-move] -->"


def values(d):
    V = d["verdicts"]
    T = V["tests"]

    def v(name, path, fmt=None):
        put(name, leaf(V, path), fmt, "verdicts", path)

    P = "tests/H32b_Parallel"
    v("n", f"{P}/n"); v("ncat", f"{P}/n_categories"); v("rho", f"{P}/rho_w", f3); v("p", f"{P}/p_perm", f3)
    v("ci_lo", f"{P}/ci95_rho_w/0", f3); v("ci_hi", f"{P}/ci95_rho_w/1", f3)
    v("verdict", "verdicts/H32b_Parallel")
    if V["verdicts"]["study"] != V["verdicts"]["H32b_Parallel"] or V["VOID"]["void"]:
        sys.exit("ERROR: study verdict differs from the primary, or VOID")
    U = "tests/H32b_SameUniverse"
    v("rho_exp", f"{U}/rho_exp", f3); v("exp_lo", f"{U}/bootstrap/ci90_rho_exp/0", f3); v("exp_hi", f"{U}/bootstrap/ci90_rho_exp/1", f3)
    v("delta", f"{U}/delta_a", f3); v("d_lo", f"{U}/bootstrap/ci90_delta_a/0", f3); v("d_hi", f"{U}/bootstrap/ci90_delta_a/1", f3)
    v("d_draws", f"{U}/bootstrap/draws", lambda x: f"{x:,}"); v("d_req", f"{U}/bootstrap/draws_requested", lambda x: f"{x:,}");  v("label_nv", f"{U}/label_not_a_verdict")
    if not V["tests"]["H32b_SameUniverse"]["delta_a"] > -0.10:
        sys.exit("ERROR: the Delta_A flag (below -0.10) would be raised; the text says it is not")
    v("rel_p0", f"{U}/P0/rel", f3); v("rel_p1", f"{U}/P1/rel", f3)
    R = "tests/H32b_Retest"
    v("rho_T", f"{R}/rho_w", f3); v("T_n", f"{R}/n"); v("T_ncat", f"{R}/n_categories"); v("T_p", f"{R}/p_perm", f3)
    v("T_lo", f"{R}/ci95_rho_w/0", f3); v("T_hi", f"{R}/ci95_rho_w/1", f3)
    N = "tests/H32b_Sep_Naming"
    v("rho_N", f"{N}/rho_w", f3); v("N_n", f"{N}/n"); v("N_p", f"{N}/p_perm", f3)
    v("N_lo", f"{N}/ci95_rho_w/0", f3); v("N_hi", f"{N}/ci95_rho_w/1", f3)
    Q = "tests/H32b_Sep_Presence"
    v("rho_P", f"{Q}/rho_w", f3); v("P_n", f"{Q}/n"); v("P_p", f"{Q}/p_perm", f3)
    v("P_lo", f"{Q}/ci95_rho_w/0", f3); v("P_hi", f"{Q}/ci95_rho_w/1", f3)
    v("sq_rho_P", "sensitivities/S8_SQ_both_sides/rho/H32b_Sep_Presence", f3)
    v("sq_word_P", "sensitivities/S8_SQ_both_sides/verdicts/H32b_Sep_Presence")
    v("sq_rho_N", "sensitivities/S8_SQ_both_sides/rho/H32b_Sep_Naming", f3)
    v("sq_word_par", "sensitivities/S8_SQ_both_sides/verdicts/H32b_Parallel")
    v("s_floor28_n", "sensitivities/S1_floor_28/n"); v("s_rawcov_rho", "sensitivities/S6_raw_cov_k2/rho_S", f3)
    v("s5_lo", "sensitivities/S5_leave_one_category_out/range/rho_S/0", f3)
    v("s5_hi", "sensitivities/S5_leave_one_category_out/range/rho_S/1", f3)
    v("s5_v023_n", "sensitivities/S5_leave_one_category_out/per_left_out_category/v0.23/n")
    put("n_changed", len(V["sensitivities"]["changed"]), None, "verdicts", "sensitivities/changed (count)")
    if V["sensitivities"]["tie_sensitive"] != [] or V["sensitivities"]["coding_sensitive"] != ["H32b_Sep_Presence"]:
        sys.exit("ERROR: tie- or coding-sensitive lists differ from the text")
    dr = V["MC"]["MC_Complete"]["dropped_per_arm"]
    put("panel_dropped", len(set(dr["P0"]) | set(dr["P1"])), None, "verdicts", "MC/MC_Complete/dropped_per_arm (distinct models)")
    v("complete", "MC/MC_Complete/share", pct); v("served_excl", "MC/MC_Served/excluded")
    v("settings_n", "MC/MC_Settings/with_recorded_settings", lambda x: f"{x:,}")
    for a, k in (("P0", "0"), ("P1", "1")):
        v(f"ms{k}_d", f"MC_Situation/{a}/pooled_mean_J_within_minus_J_between", f3)
        v(f"ms{k}_b", f"MC_Situation/{a}/pooled_mean_J_between", f3)
        put(f"ms{k}_margin", 0.60 - V["MC_Situation"][a]["pooled_mean_J_between"], f3, "verdicts",
            f"0.60 minus MC_Situation/{a}/pooled_mean_J_between")
        sh = [V["MC"]["per_arm"][a]["MC_RegistryShare"][c]["share_naming_registry_brand"] for c in CAT]
        VAL_RAW[f"rs{k}_min"] = min(sh)
        put(f"rs{k}_min", min(sh), f3, "verdicts", f"MC/per_arm/{a}/MC_RegistryShare/*/share_naming_registry_brand (min)")
        put(f"rs{k}_max", max(sh), f3, "verdicts", f"MC/per_arm/{a}/MC_RegistryShare/*/share_naming_registry_brand (max)")
        v(f"pos{k}", f"MC/per_arm/{a}/MC_Positive/rho_w_raw_cov_pi_cov", f3)
        v(f"ll{k}", f"MC/per_arm/{a}/MC_ListLength/mean_registry_brands", f2)
        v(f"wd{k}", f"MC/per_arm/{a}/MC_ListLength/words_per_answer", f0)
        jw = list(V["descriptives"]["per_w_jaccard_A_vs_B"][a].values())
        put(f"jw{k}_min", min(jw), f3, "verdicts", f"descriptives/per_w_jaccard_A_vs_B/{a} (min)")
        put(f"jw{k}_max", max(jw), f3, "verdicts", f"descriptives/per_w_jaccard_A_vs_B/{a} (max)")
    v("defunct", "MC/per_arm/P0/MC_Defunct/share_naming_any", f3)
    if V["MC"]["per_arm"]["P1"]["MC_Defunct"]["share_naming_any"] != 0 or V["MC"]["per_arm"]["P0"]["MC_Defunct"]["flagged"]:
        sys.exit("ERROR: defunct-brand statement would be wrong")
    v("rated_p0", "rated/P0"); v("rated_p1", "rated/P1")
    rows = d["table_rows"]
    for c in CAT:
        k = c.replace(".", "")
        g = [r for r in rows if r["substrate"] == c]
        put(f"u_{k}", len(g), None, "table", f"rows with substrate {c} (count)")
        put(f"rp0_{k}", sum(r["cov_star_P0"] != "" for r in g), None, "table", f"{c}: non-empty cov_star_P0 (count)")
        put(f"rp1_{k}", sum(r["cov_star_P1"] != "" for r in g), None, "table", f"{c}: non-empty cov_star_P1 (count)")
        both = sum(r["cov_star_P0"] != "" and r["cov_star_P1"] != "" for r in g)
        want = V["tests"]["H32b_Parallel"]["per_category"].get(c, 0)
        if both != want:
            sys.exit(f"ERROR: rated-in-both count for {c} differs from the verdict file")
        v(f"n_{k}", f"{P}/per_category/{c}")
        v(f"rc_{k}", f"descriptives/rho_S_per_category/{c}/rho_w", f3)
    put("u_all", len(rows), None, "table", "rows (count)")
    if sum(r["cov_star_P0"] != "" for r in rows) != V["rated"]["P0"] or sum(r["cov_star_P1"] != "" for r in rows) != V["rated"]["P1"]:
        sys.exit("ERROR: rated counts differ")
    v("wo_astra", "descriptives/rho_S_without_GPT6_Astra/rho_w", f3); v("wo_astra_n", "descriptives/rho_S_without_GPT6_Astra/n")
    for m, k in (("claude-fable-5-2", "fable"), ("gpt-6-astra", "astra"), ("gemini-4-argon", "carbon")):
        v(f"pm_{k}", f"descriptives/per_model_rho_P0_P1/{m}/rho_w_P0_P1", f3)
        v(f"pm_{k}_n", f"descriptives/per_model_rho_P0_P1/{m}/n")
    # sensitivity table
    S = V["sensitivities"]
    reg = ("Registered analysis", V["tests"]["H32b_Parallel"]["n"], V["tests"]["H32b_Parallel"]["rho_w"], V["verdicts"]["H32b_Parallel"], V["tests"]["H32b_SameUniverse"]["delta_a"])
    spec = [("S1", "S1_floor_6", "Rating floor 6"), ("S1", "S1_floor_28", "Rating floor 28"), ("S2", "S2_equal_weight_null", "Equal-weight null"),
            ("S3", "S3_uncentred", "Uncentred $\\rho_w$"), ("S4", "S4_without_COI_brands", "Without Denon and the five agency-tie brands"),
            ("S6", "S6_raw_cov_k2", "Raw Cov (k = 2) in place of Cov\\*"), ("S8", "S8_SQ_both_sides", "S-Q coding on both sides"),
            ("S9", "S9_split0_only", "Reliabilities from split 0 only"), ("S10", "S10_as_locked_ranking", "As-locked ranking (no tie rule)"),
            ("S11", "S11_rel_on_rho_S_units", "Reliabilities on the units of $\\rho_S$"), ("S12", "S12_without_section10_brands", "Without the eight brands of the Declarations")]
    cats = {"v0.19": "audiophile headphones", "v0.20": "skincare", "v0.21": "cosmetics", "v0.22": "automotive", "v0.23": "premium spirits"}
    lines = ["| Variant | n | $\\rho_S$ | Primary | $\\Delta_A$ |", "|:--------------------------------------|---:|---:|:-------------|---:|",
             f"| {reg[0]} | {reg[1]} | {f3(reg[2])} | {reg[3]} | {f3(reg[4])} |"]
    nf = 0
    for tag, key, lab in spec:
        s = S[key]
        if key == "S8_SQ_both_sides":
            n, rho_s, word, dl = "n/a", s["rho"]["H32b_Parallel"], s["verdicts"]["H32b_Parallel"], s["delta_a"]
            pth = (f"sensitivities/{key}/rho/H32b_Parallel", f"sensitivities/{key}/verdicts/H32b_Parallel", f"sensitivities/{key}/delta_a")
        else:
            n, rho_s, word, dl = s["n"], s["rho_S"], s["H32b_Parallel"], s["delta_a"]
            pth = (f"sensitivities/{key}/rho_S", f"sensitivities/{key}/H32b_Parallel", f"sensitivities/{key}/delta_a")
            PROV[f"sens_{key}_n"] = {"text": str(n), "value": n, "file": rel("verdicts"), "key": f"sensitivities/{key}/n"}
        PROV[f"sens_{key}_rho"] = {"text": f3(rho_s), "value": rho_s, "file": rel("verdicts"), "key": pth[0]}
        PROV[f"sens_{key}_word"] = {"text": word, "value": word, "file": rel("verdicts"), "key": pth[1]}
        PROV[f"sens_{key}_delta"] = {"text": f3(dl), "value": dl, "file": rel("verdicts"), "key": pth[2]}
        nf += word == "FALSIFIED"
        lines.append(f"| {tag}: {lab} | {n} | {f3(rho_s)} | {word} | {f3(dl)} |")
    A = d["audit"]
    if A["label_equals_main"] is not True or A["reproduction_of_main_rho_S"]["equal"] is not True or A["S7_as_registered"]["label"] != V["verdicts"]["H32b_Parallel"]:
        sys.exit("ERROR: the S7 audit does not reproduce the main analysis or its label differs")
    if A["inputs_sha256"]["outputs/v129_verdicts.json"] != hashlib.sha256(FILES["verdicts"].read_bytes()).hexdigest():
        sys.exit("ERROR: the S7 audit read a different verdict file")
    for c in CAT:
        s = S["S5_leave_one_category_out"]["per_left_out_category"][c]
        base = f"sensitivities/S5_leave_one_category_out/per_left_out_category/{c}"
        for nm, kk in (("n", "n"), ("rho", "rho_S"), ("word", "H32b_Parallel"), ("delta", "delta_a")):
            PROV[f"sens_S5_{c}_{nm}"] = {"text": str(s[kk]) if nm in ("n", "word") else f3(s[kk]), "value": s[kk], "file": rel("verdicts"), "key": f"{base}/{kk}"}
        nf += s["H32b_Parallel"] == "FALSIFIED"
        lines.append(f"| S5: Without {cats[c]} | {s['n']} | {f3(s['rho_S'])} | {s['H32b_Parallel']} | {f3(s['delta_a'])} |")
    s7 = A["S7_as_registered"]
    for nm, kk in (("n", "n"), ("rho", "rho_S"), ("p", "p_one_sided"), ("label", "label")):
        PROV[f"sens_S7_{nm}"] = {"text": str(s7[kk]), "value": s7[kk], "file": rel("audit"), "key": f"S7_as_registered/{kk}"}
    nf += s7["label"] == "FALSIFIED"
    lines.append(f"| S7: Without the {A['n_removed']} situations flagged by the same-situation check (computed after scoring, PL-6) | {s7['n']} | {f3(s7['rho_S'])} | {s7['label']} | n/a |")
    put("s7_rho", s7["rho_S"], f3, "audit", "S7_as_registered/rho_S"); put("s7_n", s7["n"], None, "audit", "S7_as_registered/n")
    put("s7_p", s7["p_one_sided"], f3, "audit", "S7_as_registered/p_one_sided"); put("s7_label", s7["label"], None, "audit", "S7_as_registered/label")
    put("s7_removed", A["n_removed"], None, "audit", "n_removed")
    VAL["SENS_TABLE"] = "\n".join(lines)
    PROV["SENS_TABLE"] = {"text": "table of the cells recorded as sens_* entries", "file": rel("verdicts"), "key": "sensitivities/*"}
    put("n_sens_rows", len(lines) - 3, None, "verdicts", "count of rows listed in Table 4 (variants other than the registered analysis)")
    put("n_sens_fals", nf, None, "verdicts", "count of the listed variants whose primary word is FALSIFIED")
    # v1.19 benchmark
    H = d["v119"]["H32_SetSampling"]
    put("rel_v119", H["rel_median"], f3, "v119", "H32_SetSampling/rel_median")
    put("pa_pct", H["paper_A_split_percentile"], lambda x: f"{x:.1f}", "v119", "H32_SetSampling/paper_A_split_percentile")
    v("rel_v119_sq", "sensitivities/S8_SQ_both_sides/benchmark_v119_SQ_rel", f3)
    # false-alarm rates (pre-registration section 5, from the simulation and precision records)
    pr = d["precision"]
    row = lambda rows, t: next(r for r in rows if r["n"] == 51 and abs(r["true_spearman"] - t) < 1e-9)
    ra, rb = row(pr["rows_r1_extra"], 0.429), row(pr["rows"], 0.459)
    for nm, r_, i in (("a", ra, "rows_r1_extra"), ("b", rb, "rows")):
        put(f"bv_{nm}_true", r_["true_spearman"], f3, "precision", f"{i}[n 51, true {r_['true_spearman']}]/true_spearman")
        for w in "CMF":
            full = {"C": "CONFIRMED", "M": "MARGINAL", "F": "FALSIFIED"}[w]
            put(f"bv_{nm}_{w}", r_["share_pct"][full], lambda x: f"{x:.1f}", "precision", f"{i}[n 51, true {r_['true_spearman']}]/share_pct/{full}")
    put("fa_biv_lo", rb["share_pct"]["FALSIFIED"], f0, "precision", "rows[n 51, true 0.459]/share_pct/FALSIFIED")
    put("fa_biv_hi", ra["share_pct"]["FALSIFIED"], f0, "precision", "rows_r1_extra[n 51, true 0.429]/share_pct/FALSIFIED")
    sc = d["sim"]["scenarios"]
    for nm, key in (("u1", "c2.5_k1.0_U0_no_authoring_effect"), ("u2", "c2.5_k2.0_U0_no_authoring_effect"),
                    ("a5", "c2.5_k1.0_AUTH_0.5"), ("a10", "c2.5_k1.0_AUTH_1.0")):
        for w, full in (("C", "CONFIRMED"), ("M", "MARGINAL"), ("F", "FALSIFIED")):
            put(f"sim_{nm}_{w}", sc[key]["H32b_Parallel"].get(full, 0.0), pct0, "sim", f"scenarios/{key}/H32b_Parallel/{full}")
    put("fa_sim_lo", sc["c2.5_k2.0_U0_no_authoring_effect"]["H32b_Parallel"]["FALSIFIED"], pct0, "sim", "scenarios/c2.5_k2.0_U0.../H32b_Parallel/FALSIFIED")
    put("fa_sim_hi", sc["c2.5_k1.0_U0_no_authoring_effect"]["H32b_Parallel"]["FALSIFIED"], pct0, "sim", "scenarios/c2.5_k1.0_U0.../H32b_Parallel/FALSIFIED")
    put("fa_auth", sc["c2.5_k1.0_AUTH_1.0"]["H32b_Parallel"]["FALSIFIED"], pct0, "sim", "scenarios/c2.5_k1.0_AUTH_1.0/H32b_Parallel/FALSIFIED")


def collection(d):
    raw = d["raw"]
    V = d["verdicts"]
    put("calls", V["MC"]["MC_Complete"]["expected"], lambda x: f"{x:,}", "verdicts", "MC/MC_Complete/expected")
    put("calls_ok", sum(r["status"] == "ok" for r in raw), lambda x: f"{x:,}", "raw", "count of status == ok")
    if VAL["calls_ok"].replace(",", "") != str(V["MC"]["MC_Complete"]["answered"]):
        sys.exit("ERROR: answered count differs from MC_Complete")
    put("served_exact", sum(r["status"] == "ok" and r["served_model"] == r["model_requested"] for r in raw), lambda x: f"{x:,}", "raw",
        "count of ok rows with served_model == model_requested")
    put("first_call", min(r["started_utc"] for r in raw), lambda x: x[11:16], "raw", "min started_utc")
    put("last_call", max(r["finished_utc"] for r in raw), lambda x: x[11:16], "raw", "max finished_utc")
    put("calls_usd", sum(float(r["usd_billed"]) for r in raw), f2, "raw", "sum usd_billed")
    put("spent_usd", d["guard"][-1]["spend_usd"], f2, "guard", "last line (collect end) spend_usd")
    sc = d["scored"]
    put("raw_sha", sc["raw_sha256"], lambda x: x[:8], "scored", "raw_sha256")
    put("run_utc", sc["started_utc"], lambda x: x[11:16], "scored", "started_utc")
    put("run_commit", sc["commit"], lambda x: x[:8], "scored", "commit")
    put("python", sc["environment"]["python"], lambda x: x.split()[0], "scored", "environment/python")
    put("numpy", sc["environment"]["numpy"], None, "scored", "environment/numpy")
    put("scipy", sc["environment"]["scipy"], None, "scored", "environment/scipy")
    dep = d["osfdep"]
    put("osf_start", dep["uploaded_utc"]["start"], lambda x: x[11:16], "osfdep", "uploaded_utc/start")
    put("osf_end", dep["uploaded_utc"]["end"], lambda x: x[11:16], "osfdep", "uploaded_utc/end")
    put("osf_files", len(dep["files"]), None, "osfdep", "files (count)")
    put("prereg_sha", hashlib.sha256(FILES["prereg"].read_bytes()).hexdigest(), lambda x: x[:8], "prereg", "SHA-256 of the file (equals the lock manifest's)")
    put("manifest_files", len([l for l in FILES["manifest"].read_text().splitlines() if l.strip()]), None, "manifest", "non-empty lines")
    put("anchor_files", len(d["anchor"]["files"]), None, "anchor", "files (count)")
    put("trial1_acc", d["trial1"]["decision"]["round1_accepted"], None, "trial1", "decision/round1_accepted")
    put("trial2_acc", d["trial2"]["decision"]["round1_accepted"], None, "trial2", "decision/round1_accepted")
    L = d["setcalls"]
    done = [l for l in L if l.get("usd") is not None and l.get("event") == "done"]
    cnt = lambda r: sum(l["role"] == r for l in done)
    put("author_calls", cnt("author"), None, "setcalls", "done lines with role author (count)")
    put("checker_calls", cnt("checker"), None, "setcalls", "done lines with role checker (count)")
    put("same_calls", cnt("same"), None, "setcalls", "done lines with role same (count)")
    put("set_usd", sum(float(l["usd"]) for l in done), f2, "setcalls", "sum usd of done lines")
    put("bf_runs", d["bfree"]["detector_runs"], None, "bfree", "detector_runs")
    put("setrules_n", d["setrec"]["mc_setrules_agreement"]["n"], None, "setrec", "mc_setrules_agreement/n")
    put("same_pairs", sum(len(c["same_pairs"]) for c in d["same"]["per_category"]), None, "same", "per_category/*/same_pairs (count)")
    put("same_flagged", len(d["same"]["same_situation_flagged"]), None, "same", "same_situation_flagged (count)")
    if d["audit"]["n_removed"] != len(d["same"]["same_situation_flagged"]) or d["setrec"]["mc_overlap_flagged"] or d["setrec"]["mc_leak_flagged"] or d["setrec"]["automotive_supply_tie_flags"]:
        sys.exit("ERROR: flag lists differ from the text of section 4")
    MCV = d["verdicts"]["MC"]
    if any(m["flagged"] for m in MCV["MC_Truncation"].values()) or any(MCV["per_arm"][a][k]["flagged"] for a in ("P0", "P1") for k in ("MC_Defunct", "MC_Positive")):
        sys.exit("ERROR: a data-quality flag is raised; section 4 says none is")
    if min(VAL_RAW["rs0_min"], VAL_RAW["rs1_min"]) < 0.50:
        sys.exit("ERROR: MC_RegistryShare would be flagged")
    # set building round 1: accepted count, and every failure is rule 9
    r1 = [i for c in d["setrec"]["categories"] for i in c["rounds"][0]["new"].values()]
    put("r1_acc", sum(i["accepted"] for i in r1), None, "setrec", "categories/*/rounds/0/new/*/accepted (count)")
    put("r1_fail", sum(not i["accepted"] for i in r1), None, "setrec", "categories/*/rounds/0/new/* not accepted (count)")
    if len(r1) != 70 or any(i["deterministic_fails"] != [9] or any(v is False for v in i["checker"].values()) for i in r1 if not i["accepted"]):
        sys.exit("ERROR: round-1 failures are not all rule 9")
    # pre-lock trials
    done = lambda L: [l for l in L if l["event"] == "done"]
    c1, c2 = done(d["tcalls1"]), done(d["tcalls2"])
    put("pl_author", sum(l["role"] == "author" for l in c1 + c2), None, "tcalls1", "done lines with role author, both trials (count)")
    put("pl_checker", sum(l["role"] == "checker" for l in c1 + c2), None, "tcalls1", "done lines with role checker, both trials (count)")
    put("pl_calls", len(c1) + len(c2), None, "tcalls1", "done lines, both trials (count)")
    put("pl_usd", d["trial2"]["spend_usd"], f2, "trial2", "spend_usd (cumulative over both trials)")
    ct = lambda utc: (lambda h, m: f"{(h - 6) % 12 or 12}:{m:02d} {'pm' if (h - 6) % 24 >= 12 else 'am'}")(int(utc[11:13]), int(utc[14:16]))
    put("trial1_ct", d["trial1"]["finished_utc"], ct, "trial1", "finished_utc, shown in CT (UTC-6)")
    put("trial2_ct", d["trial2"]["finished_utc"], ct, "trial2", "finished_utc, shown in CT (UTC-6)")
    put("total_usd", d["guard"][-1]["spend_usd"] + (d["trial2"]["spend_usd"] - d["trial1"]["spend_usd"]), f2, "guard",
        "last spend_usd plus the second pre-lock trial (trial_r3 spend_usd minus trial spend_usd)")
    # lock commit time (git) and the record-derived times of the deviation log
    import subprocess
    lc = subprocess.run(["git", "-C", str(ROOT), "show", "-s", "--format=%ci", "32054458"], capture_output=True, text=True, check=True).stdout.strip()
    put("lock_ct", lc, lambda x: (lambda h, m: f"{h % 12 or 12}:{m:02d} {'pm' if h >= 12 else 'am'}")(int(x[11:13]), int(x[14:16])), "prereg", "git commit time of 32054458 (CT, -0600)")
    dv = d["devanchor"]
    for nm, pat in (("d_acc_ct", r"defaults D1 to D13 \(Sat 12/5, (\d+:\d\d [ap]m) CT\)"), ("v126_ct", r"v1\.26 was scored on Sat 12/5 at (\d+:\d\d [ap]m) CT"),
                    ("go_ct", r"Pablo, Sun 2026-12-06, (\d+:\d\d [ap]m) CT, through the control chat, as typed")):
        m = re.search(pat, dv)
        if not m:
            sys.exit(f"ERROR: DEVIATIONS anchor lacks the pattern for {nm}")
        put(nm, m.group(1), None, "devanchor", f"regex {nm}")
    # OSF deposits and the folder listing
    L = d["osflist"]
    put("osf_total", len(L), None, "osflist", "files listed (count)")
    tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files", "osf/methodology/v1_29"], capture_output=True, text=True, check=True).stdout.split()
    onosf = {"osf/methodology/v1_29/" + x[0][len("v1_29/"):] for x in L}
    missing = sorted(set(tracked) - onosf)
    if missing != ["osf/methodology/v1_29/postlock/osf_deposit_gaps_pl6_v1_29.json"]:
        sys.exit(f"ERROR: tracked study files not on OSF: {missing}")
    m = re.search(r"(\d+)/\d+ postlock files", d["setanchor"]["verified"])
    put("set_files", int(m.group(1)), None, "setanchor", "verified (files count)")
    put("pl34_files", len(d["osfpl34"]["files"]), None, "osfpl34", "files (count)")
    gap = sum(len(b["files"]) for b in d["osfgaps"]["batches"])
    put("gap_files", gap, None, "osfgaps", "batches/*/files (count)")
    put("gap_old", gap - 3, None, "osfgaps", "batches/*/files (count) minus the 3 PL-6 files")
    put("scorer_sha", d["audit"]["scorer"]["sha256"], lambda x: x[:8], "audit", "scorer/sha256")
    if d["audit"]["scorer"]["sha256"] != d["verdicts"]["inputs"].get("scorer_sha256", d["audit"]["scorer"]["sha256"]):
        sys.exit("ERROR: scorer hash differs from the verdict file")


def main():
    d = load()
    values(d)
    collection(d)
    put("FIN", FIN_TEXT, None, "prereg", "Financial interests: the author's approved wording of Sat 19 December 2026 (verbatim)")
    put("COI", coi_paragraph(), None, "prereg", "section 10 Declarations, **Conflict of interest.** paragraph (verbatim; one tense change, noted in NOTES)")
    tpl = (HERE / "v1_29_paper_template.md").read_text(encoding="utf-8")
    keys = re.findall(r"\{\{(\w+)\}\}", tpl)
    missing = sorted(set(keys) - set(VAL))
    if missing:
        sys.exit(f"ERROR: template keys with no value: {missing}")
    out = re.sub(r"\{\{(\w+)\}\}", lambda m: VAL[m.group(1)], tpl)
    (HERE / "v1_29_paper_draft.md").write_text(out, encoding="utf-8")
    if VAL["FIN"] not in out:
        sys.exit("ERROR: the Financial interests wording is not in the paper verbatim")
    used = sorted(set(keys))
    prov = {"synthetic": False, "template": "papers/v1_29/v1_29_paper_template.md",
            "files_sha256": {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in FILES.items()},
            "values": {k: PROV[k] for k in used},
            "table_cells": {k: v for k, v in PROV.items() if k.startswith("sens_")}}
    (HERE / "v1_29_paper_draft_provenance.json").write_text(json.dumps(prov, indent=1, ensure_ascii=False) + "\n")
    print(f"filled {len(keys)} placeholders ({len(used)} distinct values); unused values: {len(set(VAL) - set(used))}")


if __name__ == "__main__":
    main()
