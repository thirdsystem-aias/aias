"""Collector: builds recompute.csv, labels.csv from the variant outputs. No scorer is imported here."""
import json, csv, sys, math, os
import numpy as np
from scipy import stats

O = os.environ["RECOMPUTE_WORK"]   # work folder holding trees/, out/ and the two tables
VARS = ("pub", "ties", "apos", "both")
TIES = {"pub": False, "ties": True, "apos": False, "both": True}


def flat(d, p=""):
    out = {}
    if isinstance(d, dict):
        for k, v in d.items(): out.update(flat(v, p + "/" + str(k)))
    elif isinstance(d, list):
        for i, v in enumerate(d): out.update(flat(v, p + f"[{i}]"))
    else: out[p] = d
    return out


def load(path): return flat(json.load(open(path)))
SRC = {
    "v17": {v: load(f"{O}/trees/{v}/osf/methodology/v1_7/v1_7_cpc_verdicts.json") for v in VARS},
    "v18": {v: load(f"{O}/trees/{v}/osf/methodology/v1_8/v1_8_verdicts.json") for v in VARS},
    "v37": {v: load(f"{O}/trees/{v}/osf/v37/v37_verdicts.json") for v in VARS},
    "core": {v: {k: x for k, x in load(f"{O}/out/{v}/run_core/core.json").items() if "/tables/" not in k} for v in VARS},
    "v42": {v: load(f"{O}/out/{v}/v42/v42_verdicts.json") for v in VARS},
}


def rk(x, ties):
    x = np.asarray(x, float)
    return stats.rankdata(np.round(x, 9) if ties else x)


def sp(x, y, ties):
    a, b = rk(x, ties), rk(y, ties)
    return float(np.corrcoef(a, b)[0, 1])


def sp_p(x, y, ties):
    r = sp(x, y, ties); n = len(x)
    t = r * math.sqrt((n - 2) / (1 - r * r))
    return r, float(2 * stats.t.sf(abs(t), n - 2))


def csvrows(p): return list(csv.DictReader(open(p, newline="")))


# derived statistics -------------------------------------------------------------
def d_cv_mu_v17(v):
    R = csvrows(f"{O}/trees/{v}/osf/methodology/v1_7/data/v1_7_cpc.csv")
    R = [r for r in R if r["in_market"] == "True" and r["cpc_status"] == "defined"]
    cv = [float(r["sd_pop"]) / float(r["mean_r"]) for r in R]; mu = [float(r["mean_r"]) for r in R]
    return sp(cv, mu, TIES[v]), len(R)


def d_phi55(v):
    R = csvrows(f"{O}/trees/{v}/osf/methodology/v1_8/v1_8_instrument_table.csv")
    R = [r for r in R if r["phi_defined"] == "True" and r["cpc_raw_defined"] == "True"]
    return sp_p([float(r["phi"]) for r in R], [float(r["pi_hat"]) for r in R], TIES[v]) + (len(R),)


def d_max_pi_gain(v):
    return max(SRC["v18"][v][k] for k in SRC["v18"][v] if k.startswith("/verdicts/H_LowRecallDefined/stat/gain_brands[") and k.endswith("/pi_hat"))


SRC["d"] = {v: {"cv_mu": d_cv_mu_v17(v), "phi55": d_phi55(v), "maxpi": d_max_pi_gain(v)} for v in VARS}

C = lambda v: SRC["core"][v]
def cand(i, v, tail): return C(v)[f"/v19_stage1/candidates[{i}]/{tail}"]
def agg(w, key, v): return C(v)[f"/agg_summaries/{w}/{key}"]
def s2(h, key, v): return C(v)[f"/v19_stage2/verdicts/{h}/{key}"]
def v41(h, key, v): return C(v)[f"/v41/verdicts/{h}/{key}"]
V18 = lambda v: SRC["v18"][v]
V17 = lambda v: SRC["v17"][v]
V37 = lambda v: SRC["v37"][v]
V42 = lambda v: SRC["v42"][v]

SHA = {"v17": "scorer + data at v1.7-prereg-r3 / aias-2-0-data-locked (94f6618)",
       "v18": "score_v1_8.py + data at v1.8-results-r1 (85d2202) over aias-2-0-data-locked (94f6618)",
       "v37": "score_v0_37.py at v0.37-results-locked over 94f6618",
       "v41": "score_v41.py + data at 94f6618 (= v0.41-scoring-locked)",
       "v19": "score_v1_9.py + data at 94f6618 (= v1.9-scoring-locked)",
       "agg": "aias_2_0_synthesis_data.py at 94f6618 (aias-2-0-data-locked)",
       "v42": "score_v0_42.py at ffdfd27 (t4-paper), t4 S-Q coded tables at 47f1748, t3 table from the v0.41 run of the same variant",
       "d": "derived from the variant's v1_7 / v1_8 output tables"}

ROWS = []
def row(sid, stat, study, printed, nov30, getter, src, fmt=4, note=""):
    ROWS.append(dict(id=sid, stat=stat, study=study, printed=printed, nov30=nov30, get=getter, src=src, fmt=fmt, note=note))

# ---- v1.7
row("A01", "CV-CPC with Presence, pooled |rho|, n = 38", "v1.7", "0.766", "none", lambda v: V17(v)["/H_CPC_Dissociates/pooled/composite/abs_rho"], "v17")
row("A02", "  95% interval, lower", "v1.7", "0.601", "none", lambda v: V17(v)["/H_CPC_Dissociates/pooled/composite/ci_low"], "v17")
row("A03", "  95% interval, upper", "v1.7", "0.885", "none", lambda v: V17(v)["/H_CPC_Dissociates/pooled/composite/ci_high"], "v17")
row("A04", "  p value", "v1.7", "2.0e-8", "none", lambda v: V17(v)["/H_CPC_Dissociates/pooled/composite/p"], "v17", fmt="sci")
for i, (s, pr) in enumerate((("v0.20", "0.939"), ("v0.21", "0.846"), ("v0.22", "0.637"))):
    row(f"A0{5+i}", f"  per-category rho, {s}", "v1.7", pr, "none", (lambda s: lambda v: V17(v)[f"/H_CPC_Dissociates/per_substrate/{s}/composite/rho"])(s), "v17")
row("A08", "CV-CPC defined, share of in-market brands", "v1.7", "56.7%", "none", lambda v: V17(v)["/H_CPC_Defined/pooled_defined_rate"], "v17", fmt="pct")
row("A09", "rho(CV, mean recall), 38 defined brands", "v1.7", "-0.77", "none (v1.7 erratum item 4: -0.77)", lambda v: SRC["d"][v]["cv_mu"][0], "d", fmt=3)
# ---- v1.8
row("B01", "|rho(CV-CPC, mean recall)|, n = 55", "v1.8", "0.682", "none", lambda v: V18(v)["/verdicts/H_CV_Reproduces/stat/abs_rho"], "v18")
row("B02", "phi vs mean recall, pooled over 197 observations (as printed)", "v1.8", "0.091", "0.091 kept; v1.8 erratum item 1: -0.054 standardised, 84-brand value -0.082/-0.065", lambda v: V18(v)["/verdicts/H_MeanIndependent/stat/pooled/abs_rho"], "v18")
row("B03", "phi vs mean recall, 84 brands (the erratum's replacement for 0.091)", "v1.8", "-0.082", "-0.065 (v1.8 erratum item 1, ties resolved)", lambda v: V18(v)["/verdicts/H_MeanIndependent/stat/per_framing/v0.34/rho"], "v18")
row("B04", "phi vs mean recall, 29 low-recall brands", "v1.8", "0.107", "0.107", lambda v: V18(v)["/verdicts/H_MeanIndependent/stat/per_framing/v0.36/rho"], "v18")
row("B05", "phi vs mean recall, the 55 brands where CV-CPC is defined", "v1.8", "+0.02 (p = 0.86)", "none", lambda v: SRC["d"][v]["phi55"][0], "d", fmt=3)
row("B06", "  p value of B05", "v1.8", "0.86", "none", lambda v: SRC["d"][v]["phi55"][1], "d", fmt=3)
row("B07", "highest pooled naming rate among the 29 gained brands", "v1.8", "0.139", "none", lambda v: SRC["d"][v]["maxpi"], "d", fmt=3)
row("B08", "rho(phi, J), n = 74", "v1.8", "-0.403", "none (exact-tie value -0.397)", lambda v: V18(v)["/verdicts/H_PositionalDissociation/stat/rho"], "v18")
row("B09", "phi two-wave rank agreement (t1 to t2), n = 83", "v1.8", "0.645", "0.642", lambda v: V18(v)["/two_wave_reproducibility/phi_t1_t2_rank_agreement/rho"], "v18")
# ---- AIAS 2.0 / v1.9
row("C01", "|rho(C*, P)| May (t1), n = 55", "v1.9 / AIAS 2.0", "0.073", "0.072", lambda v: agg("t1", "rho_Cstar_P", v), "agg")
row("C02", "|rho(C*, P)| June (t2), n = 54", "v1.9 / AIAS 2.0", "0.082", "0.082", lambda v: agg("t2", "rho_Cstar_P", v), "agg")
row("C03", "|rho(C*, P)| November (t3), n = 54, H_Dissociation_t3", "v1.9 / AIAS 2.0", "0.189", "0.189 (apostrophe 0.1887)", lambda v: s2("H_Dissociation_t3", "rho", v), "v19")
row("C04", "Presence retest, 3 weeks, n = 112", "v1.9 / AIAS 2.0", "0.970", "none", lambda v: C(v)["/agg_retest_t1_t2/P[0]"], "agg")
row("C05", "Presence retest, 5 months, n = 112", "v1.9 / AIAS 2.0", "0.954", "0.956", lambda v: s2("H_Presence_Score_Reliability", "rho", v), "v19")
row("C06", "C* retest, 3 weeks, n = 53", "v1.9 / AIAS 2.0", "0.736", "0.740", lambda v: C(v)["/agg_retest_t1_t2/C[0]"], "agg")
row("C07", "C* retest, 5 months, n = 52", "v1.9 / AIAS 2.0", "0.647", "0.648", lambda v: s2("H_Consistency_Reliability", "rho", v), "v19")
row("C08", "  question-structure null, mean", "v1.9 / AIAS 2.0", "0.438", "none", lambda v: s2("H_Consistency_Reliability", "frame_structure_null/null_mean", v), "v19")
row("C09", "  question-structure null, 95th percentile", "v1.9 / AIAS 2.0", "0.585", "none", lambda v: s2("H_Consistency_Reliability", "frame_structure_null/null_p95", v), "v19")
row("C10", "  p value against the null", "v1.9 / AIAS 2.0", "0.008", "none", lambda v: s2("H_Consistency_Reliability", "frame_structure_null/p_frame", v), "v19", fmt=4)
row("C11", "Composites rho(A, P), lowest of the eight floored values", "v1.9 / AIAS 2.0", "0.971", "none", lambda v: min(cand(i, v, f"{t}/K2/rho") for i in (0, 1, 4, 5) for t in ("t1", "t2")), "v19")
row("C12", "Composites rho(A, P), highest of the eight floored values", "v1.9 / AIAS 2.0", "0.997", "none", lambda v: max(cand(i, v, f"{t}/K2/rho") for i in (0, 1, 4, 5) for t in ("t1", "t2")), "v19")
row("C13", "H_NoComposite_t3 rho(A, P)", "v1.9 / AIAS 2.0", "0.969", "none", lambda v: s2("H_NoComposite_t3", "rho_A_P", v), "v19")
row("C14", "Shrinkage K1, t1 (C_phi SHRINK ADD)", "v1.9", "0.715", "none", lambda v: cand(2, v, "t1/K1/rho"), "v19")
row("C15", "Shrinkage K1, t2", "v1.9", "0.773", "none", lambda v: cand(2, v, "t2/K1/rho"), "v19")
row("C16", "Shrinkage windfall at t1, lowest of four (points)", "v1.9", "10.3", "none", lambda v: min(cand(i, v, "t1/K3/dA") for i in (2, 3, 6, 7)), "v19", fmt=1)
row("C17", "Shrinkage windfall at t1, highest of four (points)", "v1.9", "14.2", "none", lambda v: max(cand(i, v, "t1/K3/dA") for i in (2, 3, 6, 7)), "v19", fmt=1)
row("C18", "Allowance dP + 5 at t1 (points)", "v1.9", "7.3", "none", lambda v: cand(2, v, "t1/K3/dP") + 5.0, "v19", fmt=1)
row("C19", "C_phiJ FLOOR ADD retest", "v1.9", "0.868", "none", lambda v: cand(4, v, "retest_C"), "v19")
row("C20", "C_phiJ FLOOR ADD K1, t1", "v1.9", "0.456", "none", lambda v: cand(4, v, "t1/K1/rho"), "v19")
row("C21", "C_phiJ FLOOR ADD K1, t2", "v1.9", "0.530", "none", lambda v: cand(4, v, "t2/K1/rho"), "v19")
row("C22", "Only K2 pass (C_phiJ SHRINK ADD) K2, t1", "v1.9", "0.944", "none", lambda v: cand(6, v, "t1/K2/rho"), "v19")
row("C23", "  same, t2", "v1.9", "0.946", "none", lambda v: cand(6, v, "t2/K2/rho"), "v19")
row("C24", "Brands rated, t1 (of 112)", "AIAS 2.0", "55", "none", lambda v: agg("t1", "n_rated", v), "agg", fmt=0)
row("C25", "Brands rated, t2", "AIAS 2.0", "54", "none", lambda v: agg("t2", "n_rated", v), "agg", fmt=0)
row("C26", "Brands rated, t3", "AIAS 2.0", "54", "none", lambda v: agg("t3", "n_rated", v), "agg", fmt=0)
# ---- v0.37
row("D01", "Identity load with Consistency, pooled rho, n = 53", "v0.37", "-0.008", "-0.003", lambda v: V37(v)["/verdicts/H_IL_Consistency/stat/rho"], "v37")
row("D02", "  permutation p", "v0.37", "0.955", "about 0.985", lambda v: V37(v)["/verdicts/H_IL_Consistency/stat/p_perm"], "v37")
row("D03", "  partial rho (recognition and mean recall)", "v0.37", "0.004", "+0.007", lambda v: V37(v)["/verdicts/H_IL_Presence_Robustness/stat/rho_partial"] if "/verdicts/H_IL_Presence_Robustness/stat/rho_partial" in V37(v) else float("nan"), "v37")
for i, (s, pr, nv) in enumerate((("v0.20", "0.137", "+0.150"), ("v0.21", "-0.172", "-0.170"), ("v0.22", "-0.125", "-0.125"))):
    row(f"D0{4+i}", f"  per-category rho, {s}", "v0.37", pr, nv, (lambda s: lambda v: V37(v)[f"/verdicts/H_IL_Cross_Substrate/per_substrate/{s}/rho"] if f"/verdicts/H_IL_Cross_Substrate/per_substrate/{s}/rho" in V37(v) else float("nan"))(s), "v37")
# ---- v0.41
row("E01", "phi retest, 5 months (H_Phi_LongHorizon), n = 80", "v0.41", "0.681", "0.686 (0.673 with apostrophe only)", lambda v: v41("H_Phi_LongHorizon", "rho", v), "v41")
row("E02", "  question-structure null, mean", "v0.41", "0.357", "none", lambda v: v41("H_Phi_LongHorizon", "frame_structure_null/null_mean", v), "v41")
row("E03", "  question-structure null, 95th percentile", "v0.41", "0.509", "none", lambda v: v41("H_Phi_LongHorizon", "frame_structure_null/null_p95", v), "v41")
row("E04", "  p value against the null", "v0.41", "0.0001", "none", lambda v: v41("H_Phi_LongHorizon", "frame_structure_null/p_frame", v), "v41")
row("E05", "  leave-one-category-out, lowest", "v0.41", "0.637", "0.645", lambda v: min(v41("H_Phi_LongHorizon", f"sensitivity/leave_one_substrate_out/{s}", v) for s in ("v0.19", "v0.20", "v0.21", "v0.22", "v0.23")), "v41")
row("E06", "  leave-one-category-out, highest", "v0.41", "0.730", "0.732", lambda v: max(v41("H_Phi_LongHorizon", f"sensitivity/leave_one_substrate_out/{s}", v) for s in ("v0.19", "v0.20", "v0.21", "v0.22", "v0.23")), "v41")
row("E07", "Recall Presence retest per category, lowest (v0.23)", "v0.41", "0.927", "none", lambda v: min(v41("H_Presence_LongHorizon", f"per_substrate/{s}/rho", v) for s in ("v0.19", "v0.20", "v0.21", "v0.22", "v0.23")), "v41")
row("E08", "Recall Presence retest per category, highest (v0.22)", "v0.41", "0.976", "none", lambda v: max(v41("H_Presence_LongHorizon", f"per_substrate/{s}/rho", v) for s in ("v0.19", "v0.20", "v0.21", "v0.22", "v0.23")), "v41")
row("E09", "Decay of phi stability, D", "v0.41", "0.019", "0.011", lambda v: v41("H_Horizon_Decay", "phi/D", v), "v41")
row("E10", "  interval, lower", "v0.41", "-0.132", "about -0.135", lambda v: v41("H_Horizon_Decay", "phi/ci95[0]", v), "v41")
row("E11", "  interval, upper", "v0.41", "0.168", "about 0.161", lambda v: v41("H_Horizon_Decay", "phi/ci95[1]", v), "v41")
row("E12", "Decay of recall stability, D", "v0.41", "0.002", "none", lambda v: v41("H_Horizon_Decay", "pi_hat/D", v), "v41")
row("E13", "  interval, lower", "v0.41", "-0.025", "none", lambda v: v41("H_Horizon_Decay", "pi_hat/ci95[0]", v), "v41")
row("E14", "  interval, upper", "v0.41", "0.032", "none", lambda v: v41("H_Horizon_Decay", "pi_hat/ci95[1]", v), "v41")
row("E15", "Drift: change in phi rank vs change in recall rank, n = 80", "v0.41", "0.032", "0.026", lambda v: v41("H_Drift_Dissociation", "rho", v), "v41")
row("E16", "  two-sided p", "v0.41", "0.777", "about 0.82", lambda v: v41("H_Drift_Dissociation", "p_perm_two_sided", v), "v41")
row("E17", "  June coupling baseline", "v0.41", "0.151", "0.158", lambda v: v41("H_Drift_Dissociation", "baseline_coupling_t2_rho", v), "v41")
row("E18", "Brands below the recall floor in June still below in November", "v0.41", "56 of 58", "none", lambda v: v41("H_Phantom_LongPersistence", "pooled/retained_t3", v), "v41", fmt=0)
for i, (s, pr, nm) in enumerate((("v0.19", "0.419", "headphones"), ("v0.20", "0.783", "skincare"), ("v0.21", "0.890", "cosmetics"), ("v0.22", "0.960", "automotive"), ("v0.23", "0.762", "spirits"))):
    row(f"E2{i}", f"CV-CPC retest t1 to t2, {nm} (v0.34 statistic, rebuilt by the v0.41 scorer)", "v0.34 via v0.41", pr, "none", (lambda s: lambda v: C(v)[f"/P3_cvcpc_t1_t2/{s}/rho"])(s), "v41")
# ---- v0.42
row("F01", "Presence order across model generation, rho_pw, n = 112", "v0.42", "0.827", "none (r2 of Nov 25 already applied to t4)", lambda v: V42(v)["/verdicts/H_Gen_Presence/rho"], "v42")
row("F02", "  interval, lower", "v0.42", "0.718", "none", lambda v: V42(v)["/verdicts/H_Gen_Presence/ci95_rho[0]"], "v42")
row("F03", "  interval, upper", "v0.42", "0.889", "none", lambda v: V42(v)["/verdicts/H_Gen_Presence/ci95_rho[1]"], "v42")
row("F04", "phi order across model generation, rho_pw, n = 73", "v0.42", "0.304", "none (v0.42 note: both waves re-coded 0.306)", lambda v: V42(v)["/verdicts/H_Gen_Phi/rho"], "v42")
row("F05", "  interval, lower", "v0.42", "0.047", "none", lambda v: V42(v)["/verdicts/H_Gen_Phi/ci95_rho[0]"], "v42")
row("F06", "  interval, upper", "v0.42", "0.516", "none", lambda v: V42(v)["/verdicts/H_Gen_Phi/ci95_rho[1]"], "v42")
row("F07", "  permutation p", "v0.42", "0.007", "none", lambda v: V42(v)["/verdicts/H_Gen_Phi/p_perm"], "v42")
for i, (s, nm, pr) in enumerate((("v0.19", "headphones", "0.492"), ("v0.20", "skincare", "0.057"), ("v0.21", "cosmetics", "0.049"), ("v0.22", "automotive", "0.809"), ("v0.23", "spirits", "0.312"))):
    row(f"F1{i}", f"phi across generation, {nm}", "v0.42", pr, "none", (lambda s: lambda v: V42(v)[f"/verdicts/H_Gen_Phi/per_substrate/{s}/rho"])(s), "v42")
for i, (s, nm, pr) in enumerate((("v0.19", "headphones", "0.911"), ("v0.20", "skincare", "0.893"), ("v0.21", "cosmetics", "0.845"), ("v0.22", "automotive", "0.943"), ("v0.23", "spirits", "0.607"))):
    row(f"F2{i}", f"Recall Presence across generation, {nm}", "v0.42", pr, "none", (lambda s: lambda v: V42(v)[f"/verdicts/H_Gen_Presence/per_substrate/{s}/rho"])(s), "v42")
row("F30", "Search-on Presence order, rho_S", "v0.42", "0.910", "none", lambda v: V42(v)["/verdicts/H_Search_Presence/rho"], "v42")
sk = [k for k in SRC["v42"]["pub"] if k.startswith("/verdicts/H_Search_Presence/ci95")]
row("F31", "  interval, lower", "v0.42", "0.829", "none", lambda v: V42(v)["/verdicts/H_Search_Presence/ci95_rho[0]"] if "/verdicts/H_Search_Presence/ci95_rho[0]" in V42(v) else float("nan"), "v42")
row("F32", "  interval, upper", "v0.42", "0.945", "none", lambda v: V42(v)["/verdicts/H_Search_Presence/ci95_rho[1]"] if "/verdicts/H_Search_Presence/ci95_rho[1]" in V42(v) else float("nan"), "v42")
row("F40", "phi vs recall on the three newest models (t4 only), |rho_pw|, n = 79", "v0.42", "0.103", "none", lambda v: V42(v)["/verdicts/H_Gen_Phi/reported_alongside/mean_independence_S0/N3/abs"], "v42")


def fmtv(x, f):
    if x is None or (isinstance(x, float) and math.isnan(x)): return "n/a"
    if f == "sci": return f"{x:.2e}"
    if f == "pct": return f"{100*x:.1f}%"
    if f == 0: return f"{int(round(x))}"
    return f"{x:.{f}f}"


FULLCOLS = (("reproduced_published", "pub"), ("ties_only", "ties"), ("apostrophe_only", "apos"), ("combined", "both"))


def fmtfull(x, f):
    """Full-precision value for the *_7dp columns: seven decimals (six significant digits in
    scientific notation for the p value in scientific format; counts as integers). The flag
    columns in collect2.py are computed from these values, never from the four-decimal ones."""
    if x is None or (isinstance(x, float) and math.isnan(x)): return "n/a"
    if f == "sci": return f"{x:.6e}"
    if f == 0: return f"{int(round(x))}"
    return f"{x:.7f}"


def main():
    out = []
    for r in ROWS:
        vals = {v: r["get"](v) for v in VARS}
        f = r["fmt"]
        mv = lambda a, b: "yes" if fmtv(vals[a], f) != fmtv(vals[b], f) else "no"
        out.append({
            "id": r["id"], "statistic": r["stat"], "study": r["study"],
            "published_as_printed": r["printed"], "nov30_corrected": r["nov30"],
            "reproduced_published": fmtv(vals["pub"], f), "ties_only": fmtv(vals["ties"], f),
            "apostrophe_only": fmtv(vals["apos"], f), "combined": fmtv(vals["both"], f),
            "moves_when_combined": mv("pub", "both"),
            "combined_minus_published": ("" if f in ("sci",) or any(isinstance(vals[v], str) for v in VARS) else f"{vals['both']-vals['pub']:+.4f}" if f not in (0,) else f"{int(round(vals['both']-vals['pub'])):+d}"),
            "script_and_data_commit": SHA[r["src"]],
            **{c + "_7dp": fmtfull(vals[v], f) for c, v in FULLCOLS}})
    keys = list(out[0])
    with open(O + "/recompute.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(out)
    for o in out:
        print(o["id"], "|", o["statistic"][:58], "|", o["published_as_printed"], "|", o["nov30_corrected"][:18], "|", o["reproduced_published"], o["ties_only"], o["apostrophe_only"], o["combined"], o["moves_when_combined"])
    print(len(out), "statistics;", sum(1 for o in out if o["moves_when_combined"] == "yes"), "move when combined")


if __name__ == "__main__":
    main()
