#!/usr/bin/env python3
"""v0.64 paper values: every number the paper prints, read from the scored files (never typed).

Forked in spirit from papers/v0_65/values_v0_65.py (branch v0.65-paper-r2-dec03). Reads
  osf/v64/v64_verdicts.json                    (score_v0_64.py --run, the single locked run; SHA-256 recorded below)
  osf/v64/descriptives/v64_descriptives.json   (descriptives_v0_64.py, written after scoring; no verdict depends on it)
  osf/v64/data/v64_raw.jsonl                   (call times only)
  osf/v64/prereg/power_onechooser_out_v0_64.json (the pre-registered power note; simulated SD of the observed U_P)
  osf/v64/data/coded/v64_predictors.csv        (spirits unit names)
and writes papers/v0_64/v64_values.json: {key: {value, display, source}}. Design constants (bars, counts, dates) are
quoted from the locked pre-registration (osf/v64/prereg/PRE_REGISTRATION_v0_64.md, tag v0.64-prereg-r3) and carry that
source. Display rules: correlations, U and rates to 3 decimals with a true minus sign; permutation p below 0.001 shown as
"< 0.001", otherwise 4 decimals.

Run from the worktree root:  python3 papers/v0_64/values_v0_64.py
"""
import csv
import hashlib
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VER = ROOT / "osf/v64/v64_verdicts.json"
DES = ROOT / "osf/v64/descriptives/v64_descriptives.json"
RAW = ROOT / "osf/v64/data/v64_raw.jsonl"
POW = ROOT / "osf/v64/prereg/power_onechooser_out_v0_64.json"
PRED = ROOT / "osf/v64/data/coded/v64_predictors.csv"
OUT = ROOT / "papers/v0_64/v64_values.json"
PRE = "pre-registration §"
V = {}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def num(x, nd=3, sign=False):
    s = f"{x:+.{nd}f}" if sign else f"{x:.{nd}f}"
    return ("−" + s[1:]) if s.startswith("-") else s


def pdisp(p):
    return "< 0.001" if p < 0.001 else num(p, 4)


def put(key, value, display, source):
    if key in V:
        sys.exit(f"duplicate key {key}")
    V[key] = {"value": value, "display": display, "source": source}


def const(key, value, display=None, where=""):
    put(key, value, str(value) if display is None else display, f"{PRE}{where} (locked text)")


def ci(lo_hi, nd=3):
    return f"{num(lo_hi[0], nd)} to {num(lo_hi[1], nd)}"


def money(x):
    return f"US${x:,.2f}"


ver = json.loads(VER.read_text(encoding="utf-8"))
des = json.loads(DES.read_text(encoding="utf-8"))
pw = json.loads(POW.read_text(encoding="utf-8"))
CODED = [json.loads(l) for l in open(ROOT / "osf/v64/data/coded/v64_choices_coded.jsonl", encoding="utf-8") if l.strip()]
NAMES = {}
with open(PRED, encoding="utf-8") as f:
    for r in csv.DictReader(f):
        NAMES[(r["substrate"], r["unit_key"])] = r["brand"]
dn = lambda s, b: NAMES.get((s, b), b)  # noqa: E731
MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]
MNAME = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-argon": "Gemini 4 Argon"}
SUBS = ["v0.19", "v0.20", "v0.21", "v0.22", "v0.23"]
SNAME = {"v0.19": "audiophile headphones (v0.19)", "v0.20": "skincare (v0.20)", "v0.21": "cosmetics (v0.21)",
         "v0.22": "automotive (v0.22)", "v0.23": "premium spirits (v0.23)"}
CATS = ["skincare", "cosmetics", "cars", "spirits"]
HNAME = {"H1": "H_Muse_Presence_Choice_List", "H2": "H_Muse_Presence_Choice_Open", "H3": "H_Muse_Ranking_Choice_List",
         "H4": "H_Muse_Ranking_Beyond_Presence", "H5": "H_Muse_Position_List"}
ABBR = {"CONFIRMED": "C", "MARGINAL": "M", "FALSIFIED": "F", "UNDETERMINED": "U"}


def main():
    # ---------------------------------------------------------------- design constants (locked pre-registration)
    const("model_id", "muse-spark-1.3", None, "4.3")
    for k, v, w in [("n_calls", 454, "4.2"), ("n_p1_calls", 202, "4.2"), ("n_p2_calls", 252, "4.2"), ("n_units", 112, "2.1"),
                    ("n_live", 90, "2.1"), ("n_list", 180, "2.4"), ("n_open", 72, "2.5"), ("n_phase_b", 90, "4.2"), ("n_phase_a", 112, "4.2"),
                    ("min_list", 150, "2.4"), ("min_open", 40, "2.5"), ("min_rank", 67, "2.5"), ("bar_u_conf", "0.70", "2.4"),
                    ("bar_u_fals", "0.60", "2.4"), ("bar_or_conf", "1.25", "2.5"), ("bar_or_fals", "1.05", "2.5"),
                    ("bar_rho_conf", "0.70", "2.2"), ("bar_rho_fals", "0.50", "2.2"), ("margin_conf", "0.05", "2.3"),
                    ("margin_fals", "0.10", "2.3"), ("v46_pooled", "0.849", "1"), ("v46_open", "0.866", "1"), ("v46_rank", "0.752", "1"),
                    ("v46_or", "2.17", "1"), ("v46_d", "0.484", "1"), ("v46_n_list", 540, "1"), ("v46_n_open", 174, "1"),
                    ("seed_p1", 640001, "2.1"), ("budget_cap", "US$100", "4.6"), ("pause", "US$20", "4.6")]:
        const(k, v, None, w)
    # ---------------------------------------------------------------- run record
    raw = [json.loads(l) for l in open(RAW, encoding="utf-8") if l.strip()]
    t0 = min(datetime.fromisoformat(r["started_utc"]) for r in raw)
    t1 = max(datetime.fromisoformat(r["finished_utc"]) for r in raw)
    ct = timezone(timedelta(hours=-6))
    fmt = lambda t: t.astimezone(ct).strftime("%-d December 2026, %H:%M")   # noqa: E731
    put("run.first", t0.isoformat(), fmt(t0) + " US Central", "osf/v64/data/v64_raw.jsonl started_utc (earliest)")
    put("run.last", t1.isoformat(), fmt(t1) + " US Central", "osf/v64/data/v64_raw.jsonl finished_utc (latest)")
    mins = (t1 - t0).total_seconds() / 60
    put("run.minutes", mins, f"{round(mins)}", "raw file, last finish minus first start")
    put("run.lines", len(raw), str(len(raw)), "osf/v64/data/v64_raw.jsonl line count")
    put("sha.verdicts", sha(VER), sha(VER)[:8] + "..." + sha(VER)[-4:], "SHA-256 of osf/v64/v64_verdicts.json")
    put("sha.verdicts_full", sha(VER), sha(VER), "SHA-256 of osf/v64/v64_verdicts.json")
    put("sha.desc", sha(DES), sha(DES)[:8] + "..." + sha(DES)[-4:], "SHA-256 of osf/v64/descriptives/v64_descriptives.json")

    # ---------------------------------------------------------------- gates and manipulation checks
    g = ver["gates"]
    put("G1.prompts", g["G1"]["prompts_checked"], str(g["G1"]["prompts_checked"]), "v64_verdicts.json gates.G1.prompts_checked")
    put("G1.pass", g["G1"]["pass"], "passed" if g["G1"]["pass"] else "FAILED", "gates.G1.pass")
    put("G2.pass", g["G2"]["pass"], "passed" if g["G2"]["pass"] else "FAILED", "gates.G2.pass")
    put("G2.U", g["G2"]["U_pooled"], num(g["G2"]["U_pooled"]), "gates.G2.U_pooled (v0.46's pooled U_P reproduced)")
    put("G3.pass", g["G3"]["pass"], "passed" if g["G3"]["pass"] else "FAILED", "gates.G3.pass")
    put("G3.rated", g["G3"]["rated_units"], str(g["G3"]["rated_units"]), "gates.G3.rated_units")
    put("served.excl", len(ver["excluded_served_mismatch"]), str(len(ver["excluded_served_mismatch"])), "excluded_served_mismatch")
    cq = ver["answers_with_U2018_U2019_per_block"]
    for b, n in cq.items():
        put(f"curly.{b}", n, str(n), "answers_with_U2018_U2019_per_block")
    put("curly.p1", sum(cq[b] for b in ("M1", "M2", "M3", "M4")), str(sum(cq[b] for b in ("M1", "M2", "M3", "M4"))), "same, Part 1 blocks")
    put("curly.p2", sum(cq[b] for b in ("C1", "C2", "C3")), str(sum(cq[b] for b in ("C1", "C2", "C3"))), "same, Part 2 blocks")
    tr = ver["mc_truncation"]
    put("trunc.max", max(x["at_cap"] for x in tr.values()), str(max(x["at_cap"] for x in tr.values())), "mc_truncation")
    mc = des["MC_Complete"]
    put("MC.complete.n", mc["answered_nonempty"], str(mc["answered_nonempty"]), "descriptives MC_Complete")
    put("MC.complete.share", mc["share"], f"{mc['share']*100:.0f}%", "descriptives MC_Complete")
    put("MC.retry", mc["retry_lines"], str(mc["retry_lines"]), "descriptives MC_Complete.retry_lines")
    put("served.distinct", des["served_ids_distinct"], ", ".join(des["served_ids_distinct"]), "descriptives served_ids_distinct")
    put("served.all_equal", all(v["all_equal_requested"] for v in des["served_ids_per_block"].values()), "equal to the requested id in every block",
        "descriptives served_ids_per_block")
    p2 = ver["S-Q"]["part2"]
    ck = p2["checks"]
    put("MC.open_valid", ck["MC_Codable"]["OPEN/muse-spark-1.3"]["valid_share"], num(ck["MC_Codable"]["OPEN/muse-spark-1.3"]["valid_share"]), "S-Q.part2.checks.MC_Codable")
    put("MC.open_flag", ck["MC_Codable"]["OPEN/muse-spark-1.3"]["flag"], "flagged" if ck["MC_Codable"]["OPEN/muse-spark-1.3"]["flag"] else "not flagged", "MC_Codable")
    put("MC.list_valid", ck["MC_Codable"]["LIST/muse-spark-1.3"]["valid_share"], num(ck["MC_Codable"]["LIST/muse-spark-1.3"]["valid_share"]), "MC_Codable")
    put("MC.offlist", ck["MC_OnList"]["off_list_share"], num(ck["MC_OnList"]["off_list_share"]), "MC_OnList")
    put("MC.defunct", ck["MC_Defunct"]["defunct_share_open"], num(ck["MC_Defunct"]["defunct_share_open"]), "MC_Defunct")
    put("MC.refusals", ck["refusals"], str(ck["refusals"]), "MC refusals")
    for c in CATS:
        put(f"MC.iqr.{c}", ck["MC_Predictor"][c]["IQR_P"], f"{ck['MC_Predictor'][c]['IQR_P']:.1f}", "MC_Predictor")
    ex = ck["exclusions"]
    n_valid_open = ver["S-Q"]["part2"]["tests"]["H2"]["n"]
    put("open.valid_n", n_valid_open, str(n_valid_open), "S-Q.part2.tests.H2.n")
    put("open.other_n", sum(ex.values()), str(sum(ex.values())), "S-Q.part2.checks.exclusions (OTHER codes)")
    for c in ("cars", "cosmetics", "spirits"):
        put(f"open.other.{c}", ex[f"OPEN/muse-spark-1.3/{c}/OTHER"], str(ex[f"OPEN/muse-spark-1.3/{c}/OTHER"]), "S-Q.part2.checks.exclusions")
    d = p2["descriptives"]
    put("open.other_share", d["2_open_other_share"], num(d["2_open_other_share"]), "descriptives.2_open_other_share")
    put("open.eq_modal", d["2_open_equals_modal_list"], num(d["2_open_equals_modal_list"]), "descriptives.2_open_equals_modal_list")
    put("agree.list", d["3_model_agreement"]["LIST"], num(d["3_model_agreement"]["LIST"]), "descriptives.3_model_agreement")
    put("agree.open", d["3_model_agreement"]["OPEN"], num(d["3_model_agreement"]["OPEN"]), "descriptives.3_model_agreement")
    put("samsung.n", d["2_open_samsung_group"]["n"], str(d["2_open_samsung_group"]["n"]), "descriptives.2_open_samsung_group")
    put("hedges", d["6_refusals_hedges"]["all"]["hedge"], str(d["6_refusals_hedges"]["all"]["hedge"]), "descriptives.6_refusals_hedges")
    oth = d["2_open_other_top10"]
    put("open.other_names", oth, "; ".join(f"{c}: " + ", ".join(f"{b} ({n})" for b, n in oth[c]) for c in CATS if oth.get(c)),
        "descriptives.2_open_other_top10")

    # ---------------------------------------------------------------- Part 2 tests, both codings
    for cod, tag in (("S-Q", "sq"), ("S-Q0", "q0")):
        t = ver[cod]["part2"]["tests"]
        for H in ("H1", "H2", "H3"):
            r = t[H]
            put(f"P2.{tag}.{H}.U", r["U"], num(r["U"]), f"{cod}.part2.tests.{H}.U")
            put(f"P2.{tag}.{H}.p", r["p"], pdisp(r["p"]), f"{cod}.part2.tests.{H}.p")
            put(f"P2.{tag}.{H}.ci", r["ci90"], ci(r["ci90"]), f"{cod}.part2.tests.{H}.ci90")
            put(f"P2.{tag}.{H}.n", r["n"], str(r["n"]), f"{cod}.part2.tests.{H}.n")
            put(f"P2.{tag}.{H}.verdict", r["verdict"], r["verdict"], f"{cod}.part2.tests.{H}.verdict")
        r = t["H4"]
        put(f"P2.{tag}.H4.OR", r["OR_R"], num(r["OR_R"], 2), f"{cod}.part2.tests.H4.OR_R")
        put(f"P2.{tag}.H4.p", r["p"], pdisp(r["p"]), f"{cod}.part2.tests.H4.p")
        put(f"P2.{tag}.H4.n", r["n"], str(r["n"]), f"{cod}.part2.tests.H4.n")
        put(f"P2.{tag}.H4.beta_R", r["beta_R"], num(r["beta_R"]), f"{cod}.part2.tests.H4.beta_R")
        put(f"P2.{tag}.H4.beta_P", r["coef"]["beta_P"], num(r["coef"]["beta_P"]), f"{cod}.part2.tests.H4.coef.beta_P")
        put(f"P2.{tag}.H4.verdict", r["verdict"], r["verdict"], f"{cod}.part2.tests.H4.verdict")
        put(f"P2.{tag}.H4.conv", r["converged"], "converged" if r["converged"] else "did not converge", f"{cod}.part2.tests.H4.converged")
        r = t["H5"]
        put(f"P2.{tag}.H5.d", r["d_bar"], num(r["d_bar"]), f"{cod}.part2.tests.H5.d_bar")
        put(f"P2.{tag}.H5.p", r["p"], pdisp(r["p"]), f"{cod}.part2.tests.H5.p")
        put(f"P2.{tag}.H5.ci", r["ci90"], ci(r["ci90"]), f"{cod}.part2.tests.H5.ci90")
        put(f"P2.{tag}.H5.label", r["label"], r["label"], f"{cod}.part2.tests.H5.label")
        put(f"P2.{tag}.H5.n", r["n"], str(r["n"]), f"{cod}.part2.tests.H5.n")
    t = p2["tests"]
    put("H5.null", t["H5"]["null_mean"], num(t["H5"]["null_mean"]), "S-Q.part2.tests.H5.null_mean")
    put("H5.pos1", t["H5"]["share_pos1"], num(t["H5"]["share_pos1"]), "S-Q.part2.tests.H5.share_pos1")
    ts = t["H5"]["tercile_shares"]
    for k in ("first", "middle", "last"):
        put(f"H5.ter.{k}", ts[k], f"{ts[k]*100:.1f}%", "S-Q.part2.tests.H5.tercile_shares")
    put("H5.OR_P", t["H5"]["position_terms_P_only"]["OR_P_per_SD"], num(t["H5"]["position_terms_P_only"]["OR_P_per_SD"], 2),
        "S-Q.part2.tests.H5.position_terms_P_only.OR_P_per_SD")
    put("H4.g1", t["H4"]["coef"]["gamma_1"], num(t["H4"]["coef"]["gamma_1"], 2, True), "S-Q.part2.tests.H4.coef.gamma_1")
    put("H4.gd", t["H4"]["coef"]["gamma_d"], num(t["H4"]["coef"]["gamma_d"], 2, True), "S-Q.part2.tests.H4.coef.gamma_d")
    # q0 equals sq everywhere?
    same_q0 = all(ver["S-Q"]["part2"]["tests"][h].get("verdict", ver["S-Q"]["part2"]["tests"][h].get("label"))
                  == ver["S-Q0"]["part2"]["tests"][h].get("verdict", ver["S-Q0"]["part2"]["tests"][h].get("label")) for h in HNAME)
    put("q0.p2.same", same_q0, "the same" if same_q0 else "NOT the same", "summary: S-Q vs S-Q0 Part 2 labels")
    put("q0.p2.U_same", ver["S-Q"]["part2"]["tests"]["H1"]["U"] == ver["S-Q0"]["part2"]["tests"]["H1"]["U"],
        "identical" if ver["S-Q"]["part2"]["tests"]["H1"]["U"] == ver["S-Q0"]["part2"]["tests"]["H1"]["U"] else "different", "H1 U, both codings")
    keyset = lambda tt: {h: (tt[h].get("U"), tt[h].get("OR_R"), tt[h].get("d_bar"), tt[h].get("p")) for h in tt}   # noqa: E731
    ident = keyset(ver["S-Q"]["part2"]["tests"]) == keyset(ver["S-Q0"]["part2"]["tests"])
    put("q0.p2.all", ident, "identical" if ident else "NOT identical", "S-Q vs S-Q0 part2.tests (U, OR_R, d_bar, p of H1 to H5)")
    nsn = sum(1 for r in raw if r.get("nosearch_fields") or r.get("search"))
    put("nosearch.n", nsn, str(nsn), "osf/v64/data/v64_raw.jsonl lines with a non-empty nosearch_fields or search field")
    sm = ver["summary"]
    put("summary.all_same", all(r["same"] for r in sm), "the same" if all(r["same"] for r in sm) else "NOT the same", "summary[].same")
    put("summary.n", len(sm), str(len(sm)), "summary")

    # ---------------------------------------------------------------- Part 2 sensitivities
    sens = p2["sensitivities"]
    specs = [("Primary", None), ("S-COI", "S-COI"), ("S-Recall", "S-Recall"), ("S-PanelP", "S-PanelP"), ("S-Pos-a", "S-Pos-a"),
             ("LOCO-skincare", "S-LOCO-skincare"), ("LOCO-cosmetics", "S-LOCO-cosmetics"), ("LOCO-cars", "S-LOCO-cars"),
             ("LOCO-spirits", "S-LOCO-spirits")]
    for nm, key in specs:
        src = t if key is None else sens[key]
        for H in ("H1", "H2", "H3", "H4", "H5"):
            if H not in src:
                put(f"SENS.{nm}.{H}.cell", None, "not defined", f"S-Q.part2.sensitivities.{key}")
                continue
            r = src[H]
            if H == "H4":
                est, lab = num(r["OR_R"], 2), r["verdict"]
            elif H == "H5":
                est, lab = num(r["d_bar"]), r["label"]
            else:
                est, lab = num(r["U"]), r["verdict"]
            put(f"SENS.{nm}.{H}.cell", [est, lab], est + " " + (ABBR.get(lab, "") if H != "H5" else ("s" if lab == "order-sensitive" else lab)),
                f"S-Q.part2.sensitivities.{key}.{H}" if key else f"S-Q.part2.tests.{H}")
            put(f"SENS.{nm}.{H}.n", r["n"], str(r["n"]), "same")
            put(f"SENS.{nm}.{H}.verdict", lab, lab, "same")
            if H in ("H1", "H2", "H3"):
                put(f"SENS.{nm}.{H}.U", r["U"], num(r["U"]), "same")
            if H == "H4":
                put(f"SENS.{nm}.H4.OR", r["OR_R"], num(r["OR_R"], 2), "same")
                put(f"SENS.{nm}.H4.p", r["p"], num(r["p"], 3), "same")
    put("PosB.beta", sens["S-Pos-b"]["coef"]["beta_P"], num(sens["S-Pos-b"]["coef"]["beta_P"]), "sensitivities.S-Pos-b.coef.beta_P")
    put("PosB.OR", sens["S-Pos-b"]["OR_P_per_SD"], num(sens["S-Pos-b"]["OR_P_per_SD"], 2), "sensitivities.S-Pos-b.OR_P_per_SD")
    # verdict changes across sensitivities
    changes = []
    for nm, key in specs[1:]:
        for H in ("H1", "H2", "H3", "H4"):
            if H in sens[key] and sens[key][H]["verdict"] != t[H]["verdict"]:
                changes.append((nm, H, t[H]["verdict"], sens[key][H]["verdict"]))
    put("SENS.changes", changes, "; ".join(f"{nm}: {HNAME[H]} {a} to {b}" for nm, H, a, b in changes) or "none", "derived from S-Q.part2.sensitivities")
    put("SENS.n_changes", len(changes), str(len(changes)), "derived")
    # LOCO cars H4
    for nm in ("LOCO-cars", "LOCO-cosmetics", "LOCO-spirits", "LOCO-skincare"):
        for H in ("H3", "H4"):
            put(f"LOCO.{nm}.{H}", sens["S-" + nm if nm.startswith("LOCO") else nm][H]["verdict"], sens["S-" + nm][H]["verdict"], f"sensitivities.S-{nm}.{H}")
    put("PanelP.H1", sens["S-PanelP"]["H1"]["U"], num(sens["S-PanelP"]["H1"]["U"]), "S-PanelP.H1.U")
    put("PanelP.H4", sens["S-PanelP"]["H4"]["OR_R"], num(sens["S-PanelP"]["H4"]["OR_R"], 2), "S-PanelP.H4.OR_R")
    put("PanelP.H1.verdict", sens["S-PanelP"]["H1"]["verdict"], sens["S-PanelP"]["H1"]["verdict"], "S-PanelP.H1.verdict")

    # v0.46 comparators from the verdict file
    v46 = ver["v46_locked_for_comparison"]
    put("v46.pooled", v46["pooled_U"], num(v46["pooled_U"]), "v64_verdicts.json v46_locked_for_comparison.pooled_U")
    for m, x in v46["per_chooser_U"].items():
        put(f"v46.{m}", x, num(x), "v46_locked_for_comparison.per_chooser_U")
    put("v46.lo", min(v46["per_chooser_U"].values()), num(min(v46["per_chooser_U"].values())), "same")
    put("v46.hi", max(v46["per_chooser_U"].values()), num(max(v46["per_chooser_U"].values())), "same")

    # descriptives (Part 2)
    by = d["4_U_P_by_brief"]
    for k, x in by.items():
        put(f"brief.{k}", x, num(x), "S-Q.part2.descriptives.4_U_P_by_brief")
    for k, x in d["7_concentration"].items():
        put(f"conc.{k}.top3", x["top3_share"], f"{x['top3_share']*100:.0f}%", "S-Q.part2.descriptives.7_concentration")
        put(f"conc.{k}.hhi", x["HHI"], num(x["HHI"]), "same")
        put(f"conc.{k}.distinct", x["distinct"], str(x["distinct"]), "same")
    top5 = d["1_top5"]
    for c in CATS:
        rows = top5[f"{c}/muse-spark-1.3"]
        # ties at the fifth place are named (review W47, N7): counts re-read from the coded choices, checked against 1_top5
        import collections as _co
        SUBOF = {"skincare": "v0.20", "cosmetics": "v0.21", "cars": "v0.22", "spirits": "v0.23"}
        cnt = _co.Counter(dn(SUBOF[c], r["unit"]) for r in CODED if r["code"] == "VALID" and r["category"] == c)
        assert [n for _, n in rows] == [n for _, n in sorted(cnt.items(), key=lambda x: (-x[1], x[0]))[:len(rows)]], c
        floor_n = rows[-1][1]
        groups = {}
        for b_, n_ in cnt.items():
            if n_ >= floor_n:
                groups.setdefault(n_, []).append(b_)
        parts = []
        for n_ in sorted(groups, reverse=True):
            names = sorted(groups[n_])
            parts.append(f"{names[0]} ({n_})" if len(names) == 1 else " and ".join(names) + f" ({n_} each)")
        disp5 = ", ".join(parts)
        put(f"top5.{c}", rows, disp5, "S-Q.part2.descriptives.1_top5 and v64_choices_coded.jsonl (ties at the fifth place named)")
    lst = [x for k, x in d["1_choice_shares"].items() if "/LIST/" in k]
    put("list.valid_n", sum(lst), str(sum(lst)), "S-Q.part2.descriptives.1_choice_shares (LIST)")
    put("list.distinct", len({k.split("/")[-1] + k.split("/")[0] for k in d["1_choice_shares"] if "/LIST/" in k}), str(len({k.split('/')[-1] + k.split('/')[0] for k in d['1_choice_shares'] if '/LIST/' in k})),
        "S-Q.part2.descriptives.1_choice_shares (distinct brands chosen in LIST)")
    ls = d["1_choice_shares"]
    put("cars.toyota", ls["cars/LIST/N/muse-spark-1.3/Toyota"] + ls["cars/LIST/V/muse-spark-1.3/Toyota"],
        str(ls["cars/LIST/N/muse-spark-1.3/Toyota"] + ls["cars/LIST/V/muse-spark-1.3/Toyota"]), "1_choice_shares cars/LIST N and V Toyota")
    put("cars.rr", ls["cars/LIST/Q/muse-spark-1.3/Rolls-Royce"], str(ls["cars/LIST/Q/muse-spark-1.3/Rolls-Royce"]), "1_choice_shares cars/LIST/Q Rolls-Royce")
    # form and cost
    af = des["item5_answer_form"]
    wt = af["words_and_tokens_per_block"]
    put("form.words.list", wt["muse-spark-1.3/C1"]["words"]["mean"], f"{wt['muse-spark-1.3/C1']['words']['mean']:.0f}", "descriptives item5 C1 words mean")
    put("form.words.open", wt["muse-spark-1.3/C2"]["words"]["mean"], f"{wt['muse-spark-1.3/C2']['words']['mean']:.0f}", "descriptives item5 C2 words mean")
    put("form.words.b", (wt["muse-spark-1.3/M1"]["words"]["sum"] + wt["muse-spark-1.3/M2"]["words"]["sum"] + wt["muse-spark-1.3/M3"]["words"]["sum"]) / 90,
        f"{(wt['muse-spark-1.3/M1']['words']['sum'] + wt['muse-spark-1.3/M2']['words']['sum'] + wt['muse-spark-1.3/M3']['words']['sum'])/90:.0f}", "descriptives item5 M1-M3 words sum / 90")
    put("form.words.a_med", wt["muse-spark-1.3/M4"]["words"]["median"], f"{wt['muse-spark-1.3/M4']['words']['median']:.0f}", "descriptives item5 M4 words median")
    put("form.words.a_mean", wt["muse-spark-1.3/M4"]["words"]["mean"], f"{wt['muse-spark-1.3/M4']['words']['mean']:.0f}", "descriptives item5 M4 words mean")
    rt = af["reasoning_tokens_per_call_by_block"]
    for b in ("M1", "M4", "C1", "C2"):
        put(f"form.think.{b}", rt[b]["mean"], f"{rt[b]['mean']:,.0f}", "descriptives item5 reasoning_tokens_per_call_by_block")
    reg = af["registry_brands_per_phase_b_answer_M"]["all"]
    put("reg.M.mean", reg["mean"], f"{reg['mean']:.1f}", "descriptives item5 registry_brands_per_phase_b_answer_M")
    for m in MODELS:
        x = af["registry_brands_per_phase_b_answer_panel"][m]["all"]
        put(f"reg.{m}.mean", x["mean"], f"{x['mean']:.1f}", "descriptives item5 registry_brands_per_phase_b_answer_panel")
    fr = af["finish_reasons_per_block"]
    put("finish.all_stop", all(set(v) == {"stop"} for v in fr.values()), "stop" if all(set(v) == {"stop"} for v in fr.values()) else "mixed", "descriptives item5 finish reasons")
    put("form.unanswered", af["unanswered_calls"], str(af["unanswered_calls"]), "descriptives item5")
    cost = des["item8_cost_per_block"]
    tot = des["item8_cost_total"]["usd_all_raw_lines"]
    put("cost.total", tot, money(tot), "descriptives item8_cost_total.usd_all_raw_lines")
    p1c = sum(cost[b]["usd"] for b in ("M1", "M2", "M3", "M4"))
    p2c = sum(cost[b]["usd"] for b in ("C1", "C2", "C3"))
    put("cost.p1", p1c, money(p1c), "descriptives item8 M1-M4")
    put("cost.p2", p2c, money(p2c), "descriptives item8 C1-C3")
    for b in cost:
        put(f"cost.{b}", cost[b]["usd"], money(cost[b]["usd"]), "descriptives item8_cost_per_block")
        put(f"tok.in.{b}", cost[b]["input_tokens"], f"{cost[b]['input_tokens']:,}", "descriptives item8_cost_per_block")
        put(f"tok.out.{b}", cost[b]["output_tokens"], f"{cost[b]['output_tokens']:,}", "descriptives item8_cost_per_block")
        put(f"tok.think.{b}", cost[b]["thinking_tokens"], f"{cost[b]['thinking_tokens']:,}", "descriptives item8_cost_per_block")
    # precision of U_P
    pr = des["precision_of_U_P"]["rows_at_true_U_0.75_and_0.80"]
    sd1 = pr["H1 one chooser scale=2.0 r=1.0 target=0.75 N=180"]["sd_U"]
    sd2 = pr["H1 one chooser scale=2.0 r=0.81 target=0.75 N=180"]["sd_U"]
    sd3 = pr["H1 one chooser scale=0.7 r=1.0 target=0.75 N=180"]["sd_U"]
    sd4 = pr["H1 one chooser scale=0.7 r=0.81 target=0.75 N=180"]["sd_U"]
    put("prec.sd_hi_a", sd1, num(sd1), "power_onechooser_out_v0_64.json, scale 2.0, r 1.0, target 0.75: sd_U")
    put("prec.sd_hi_b", sd2, num(sd2), "same, r 0.81")
    put("prec.sd_lo_a", sd3, num(sd3), "same, scale 0.7, r 1.0")
    put("prec.sd_lo_b", sd4, num(sd4), "same, scale 0.7, r 0.81")
    put("prec.top3", des["precision_of_U_P"]["observed_LIST_top3_share_mean_over_categories"],
        num(des["precision_of_U_P"]["observed_LIST_top3_share_mean_over_categories"], 2), "descriptives precision_of_U_P (mean of the four LIST top-3 shares)")
    for k, nm in (("target=0.7 N=180", "p70"),):
        for sc, lab in (("2.0", "hi"), ("0.7", "lo")):
            for r in ("1.0", "0.81"):
                x = pw[f"H1 one chooser scale={sc} r={r} {k}"]
                put(f"prec.conf70.{lab}.{r}", x["P_CONFIRMED"], num(x["P_CONFIRMED"], 2), f"power_onechooser_out scale {sc} r {r} target 0.7 P_CONFIRMED")
    put("prec.conf75.hi", pw["H1 one chooser scale=2.0 r=1.0 target=0.75 N=180"]["P_CONFIRMED"], num(pw["H1 one chooser scale=2.0 r=1.0 target=0.75 N=180"]["P_CONFIRMED"], 2), "power_onechooser_out")
    put("prec.conf75.hi2", pw["H1 one chooser scale=2.0 r=0.81 target=0.75 N=180"]["P_CONFIRMED"], num(pw["H1 one chooser scale=2.0 r=0.81 target=0.75 N=180"]["P_CONFIRMED"], 2), "power_onechooser_out")

    # ---------------------------------------------------------------- Part 1
    for cod, tag in (("S-Q", "sq"), ("S-Q0", "q0")):
        a = ver[cod]["part1"]["H_Muse_Order_Agreement"]
        put(f"OA.{tag}.rho", a["rho"], num(a["rho"]), f"{cod}.part1.H_Muse_Order_Agreement.rho")
        put(f"OA.{tag}.rho_u", a["rho_uncentred_v041"], num(a["rho_uncentred_v041"]), "same, rho_uncentred_v041")
        put(f"OA.{tag}.p", a["p_perm"], pdisp(a["p_perm"]), "same, p_perm")
        put(f"OA.{tag}.ci", a["ci95_rho"], ci(a["ci95_rho"]), "same, ci95_rho")
        put(f"OA.{tag}.n", a["n"], str(a["n"]), "same")
        put(f"OA.{tag}.verdict", a["verdict"], a["verdict"], "same")
        put(f"OA.{tag}.floor", a["confirm_floor_min_LOO_minus_0.05"], num(a["confirm_floor_min_LOO_minus_0.05"], 4), "same, confirm_floor_min_LOO_minus_0.05")
        put(f"OA.{tag}.minloo", a["min_LOO"], num(a["min_LOO"], 4), "same, min_LOO")
        put(f"OA.{tag}.rel1", a["mean_within_run_pair_rho_pw"], num(a["mean_within_run_pair_rho_pw"]), "same, mean_within_run_pair_rho_pw")
        put(f"OA.{tag}.rel3M", a["rel3_M"], num(a["rel3_M"]), "same, rel3_M")
        put(f"OA.{tag}.rel3P", a["rel3_panel"], num(a["rel3_panel"]), "same, rel3_panel")
        put(f"OA.{tag}.rhostar", a["disattenuated_rho_star"], num(a["disattenuated_rho_star"]), "same, disattenuated_rho_star")
        put(f"OA.{tag}.delta", a["delta_x_minus_y"], num(a["delta_x_minus_y"], 3, True), "same, delta_x_minus_y")
        put(f"OA.{tag}.delta_ci", a["ci95_delta_x_minus_y"], ci(a["ci95_delta_x_minus_y"]), "same, ci95_delta_x_minus_y")
        for m in MODELS:
            put(f"OA.{tag}.loo.{m}", a["panel_LOO_rho_pw"][m], num(a["panel_LOO_rho_pw"][m], 4), "same, panel_LOO_rho_pw")
            put(f"OA.{tag}.with.{m}", a["rho_pw_with_each_panel_model"][m], num(a["rho_pw_with_each_panel_model"][m]), "same, rho_pw_with_each_panel_model")
        for k, x in a["rho_pw_with_each_two_model_mean"].items():
            put(f"OA.{tag}.pair.{k}", x, num(x), "same, rho_pw_with_each_two_model_mean")
        for s in SUBS:
            put(f"OA.{tag}.sub.{s}", a["per_substrate"][s]["rho"], num(a["per_substrate"][s]["rho"]), "same, per_substrate")
        c = ver[cod]["part1"]["H_Muse_Concentration"]
        put(f"CO.{tag}.C", c["C_M"], num(c["C_M"], 4), f"{cod}.part1.H_Muse_Concentration.C_M")
        put(f"CO.{tag}.ci", c["ci90_C_M"], ci(c["ci90_C_M"], 4), "same, ci90_C_M")
        put(f"CO.{tag}.verdict", c["verdict"], c["verdict"], "same")
        put(f"CO.{tag}.min", c["panel_min"], num(c["panel_min"], 4), "same, panel_min")
        put(f"CO.{tag}.max", c["panel_max"], num(c["panel_max"], 4), "same, panel_max")
        put(f"CO.{tag}.band", c["confirmed_band"], f"{num(c['confirmed_band'][0], 4)} to {num(c['confirmed_band'][1], 4)}", "same, confirmed_band")
        put(f"CO.{tag}.fals", c["falsified_outside"], f"below {num(c['falsified_outside'][0], 4)} or above {num(c['falsified_outside'][1], 4)}", "same, falsified_outside")
        put(f"CO.{tag}.hhi", c["HHI_mean_M"], num(c["HHI_mean_M"], 4), "same, HHI_mean_M")
        for m in MODELS:
            put(f"CO.{tag}.panel.{m}", c["panel"][m]["C"], num(c["panel"][m]["C"], 4), "same, panel.C")
            put(f"CO.{tag}.hhi.{m}", c["panel"][m]["HHI_mean"], num(c["panel"][m]["HHI_mean"], 4), "same, panel.HHI_mean")
        for s in SUBS:
            put(f"CO.{tag}.top3.{s}", c["top3_by_substrate_M"][s], num(c["top3_by_substrate_M"][s]), "same, top3_by_substrate_M")
            put(f"CO.{tag}.ment.{s}", c["mentions_by_substrate_M"][s], str(c["mentions_by_substrate_M"][s]), "same, mentions_by_substrate_M")
        k = ver[cod]["part1"]["H_Muse_KnownNotNamed"]
        put(f"KN.{tag}.d", k["d"], num(k["d"], 3, True), f"{cod}.part1.H_Muse_KnownNotNamed.d")
        put(f"KN.{tag}.ci", k["ci90"], ci(k["ci90"]), "same, ci90")
        put(f"KN.{tag}.M", k["KNN"]["muse-spark-1.3"], num(k["KNN"]["muse-spark-1.3"]), "same, KNN")
        for m in MODELS:
            put(f"KN.{tag}.{m}", k["KNN"][m], num(k["KNN"][m]), "same, KNN")
        put(f"KN.{tag}.rec", k["recognised_by_M"], str(k["recognised_by_M"]), "same, recognised_by_M")
    cq_ = ver["S-Q"]["part1"]["H_Muse_Concentration"]
    put("CO.sq.gap", cq_["panel_min"] - cq_["C_M"], num(cq_["panel_min"] - cq_["C_M"], 3), "S-Q.part1.H_Muse_Concentration.panel_min minus C_M")
    a = ver["S-Q"]["part1"]["H_Muse_Order_Agreement"]
    put("OA.answered", a["answered_phase_b"], str(a["answered_phase_b"]), "S-Q.part1.H_Muse_Order_Agreement.answered_phase_b")
    put("OA.nperm", 10000, "10,000", "S-Q.part1 (n_perm 10,000; scorer config)")
    kk = ver["S-Q"]["part1"]["H_Muse_KnownNotNamed"]
    put("KN.never_n", len(kk["recognised_never_named_by_M"]), str(len(kk["recognised_never_named_by_M"])), "S-Q.part1.H_Muse_KnownNotNamed.recognised_never_named_by_M")
    by_sub = {}
    for x in kk["recognised_never_named_by_M"]:
        by_sub.setdefault(x["substrate"], []).append(dn(x["substrate"], x["brand"]))
    put("KN.never_list", by_sub, "; ".join(f"{SNAME[s]}: " + ", ".join(by_sub[s]) for s in SUBS if s in by_sub),
        "S-Q.part1.H_Muse_KnownNotNamed.recognised_never_named_by_M (spirits names from v64_predictors.csv)")
    put("KN.never_declared", [x for x in kk["recognised_never_named_by_M"] if (x["substrate"], x["brand"]) == ("v0.19", "Denon")],
        "none" if not any((x["substrate"], x["brand"]) == ("v0.19", "Denon") for x in kk["recognised_never_named_by_M"]) else "Denon", "same, checked for the declared-group unit")
    put("KN.amb", kk["ambiguous_phase_a_answers"], str(kk["ambiguous_phase_a_answers"]), "same, ambiguous_phase_a_answers")
    for s in SUBS:
        for m in ["muse-spark-1.3"] + MODELS:
            put(f"KN.sub.{s}.{m}", kk["per_substrate"][s][m], num(kk["per_substrate"][s][m]), "same, per_substrate")
    # part 1 S-COI
    sc = ver["part1_S-COI"]
    put("COI1.OA.rho", sc["H_Muse_Order_Agreement"]["rho"], num(sc["H_Muse_Order_Agreement"]["rho"]), "part1_S-COI.H_Muse_Order_Agreement.rho")
    put("COI1.OA.n", sc["H_Muse_Order_Agreement"]["n"], str(sc["H_Muse_Order_Agreement"]["n"]), "same")
    put("COI1.OA.verdict", sc["H_Muse_Order_Agreement"]["verdict"], sc["H_Muse_Order_Agreement"]["verdict"], "same")
    put("COI1.OA.floor", sc["H_Muse_Order_Agreement"]["confirm_floor_min_LOO_minus_0.05"], num(sc["H_Muse_Order_Agreement"]["confirm_floor_min_LOO_minus_0.05"], 4), "same")
    put("COI1.CO.C", sc["H_Muse_Concentration"]["C_M"], num(sc["H_Muse_Concentration"]["C_M"], 4), "part1_S-COI.H_Muse_Concentration.C_M")
    put("COI1.CO.verdict", sc["H_Muse_Concentration"]["verdict"], sc["H_Muse_Concentration"]["verdict"], "same")
    put("COI1.CO.band", sc["H_Muse_Concentration"]["confirmed_band"], f"{num(sc['H_Muse_Concentration']['confirmed_band'][0], 4)} to {num(sc['H_Muse_Concentration']['confirmed_band'][1], 4)}", "same")
    put("COI1.KN.d", sc["H_Muse_KnownNotNamed"]["d"], num(sc["H_Muse_KnownNotNamed"]["d"], 3, True), "part1_S-COI.H_Muse_KnownNotNamed.d")
    put("COI1.KN.ci", sc["H_Muse_KnownNotNamed"]["ci90"], ci(sc["H_Muse_KnownNotNamed"]["ci90"], 4), "same")
    put("COI1.s23", sc["H_Muse_Order_Agreement"]["per_substrate"]["v0.23"]["rho"], num(sc["H_Muse_Order_Agreement"]["per_substrate"]["v0.23"]["rho"]), "same, per_substrate v0.23")

    # ---------------------------------------------------------------- descriptives, Part 1 (script of osf/v64/scripts/descriptives_v0_64.py)
    i2 = des["item2_pi_hat_by_substrate"]
    for s in SUBS + ["all"]:
        put(f"PI.M.{s}", i2["M"][s]["mean"], num(i2["M"][s]["mean"]), "descriptives item2_pi_hat_by_substrate.M")
        put(f"PI.N3.{s}", i2["panel_N3"][s]["mean"], num(i2["panel_N3"][s]["mean"]), "descriptives item2_pi_hat_by_substrate.panel_N3")
        put(f"PI.M.named.{s}", i2["M"][s]["named_at_least_once"], str(i2["M"][s]["named_at_least_once"]), "descriptives item2")
        put(f"PI.N3.named.{s}", i2["panel_N3"][s]["named_at_least_once"], str(i2["panel_N3"][s]["named_at_least_once"]), "descriptives item2")
    fl = des["item4_below_recall_floor"]
    for m, key in [("M", "M")] + [(x, x) for x in MODELS]:
        put(f"FLOOR.{m}.all", fl[key]["all"], f"{fl[key]['all']*100:.1f}%", "descriptives item4_below_recall_floor")
        put(f"FLOOR.{m}.n", fl[key]["n_below_all"], str(fl[key]["n_below_all"]), "descriptives item4")
    ps = des["P_S0"]
    for s in SUBS:
        put(f"PS0.M.{s}", ps["M_by_substrate"][s]["mean"], f"{ps['M_by_substrate'][s]['mean']:.1f}", "descriptives P_S0.M_by_substrate")
        put(f"PS0.N3.{s}", ps["panel_by_substrate"][s]["mean"], f"{ps['panel_by_substrate'][s]['mean']:.1f}", "descriptives P_S0.panel_by_substrate")
    put("PS0.M.all", ps["M_all"]["mean"], f"{ps['M_all']['mean']:.1f}", "descriptives P_S0.M_all")
    put("PS0.N3.all", ps["panel_all"]["mean"], f"{ps['panel_all']['mean']:.1f}", "descriptives P_S0.panel_all")
    put("PS0.corr", ps["pearson_P_M_vs_P_panel"], num(ps["pearson_P_M_vs_P_panel"]), "descriptives P_S0.pearson_P_M_vs_P_panel")
    put("PS0.rec", ps["recognised_by_M"], str(ps["recognised_by_M"]), "descriptives P_S0.recognised_by_M")
    it = des["item1_delta"]
    put("D1.n_panel_rare", it["n_panel_rare"], str(it["n_panel_rare"]), "descriptives item1_delta")
    put("D1.n_M_rare", it["n_M_rare"], str(it["n_M_rare"]), "descriptives item1_delta")

    def rows(lst):
        out = []
        for r in lst:
            sub = {"v0.19": "headphones", "v0.20": "skincare", "v0.21": "cosmetics", "v0.22": "automotive", "v0.23": "spirits"}[r["substrate"]]
            out.append(f"| {dn(r['substrate'], r['brand'])} | {sub} | {num(r['u_M'], 2)} | {num(r['u_N3'], 2)} | {num(r['delta'], 2, True)} | "
                       f"{num(r['M_mean_mentions_per_run'], 1)} | {num(r['panel_mean_mentions_per_model_run'], 2)} |")
        return "\n".join(out)
    put("D1.pos.rows", it["M_names_panel_rarely_top10_positive"], rows(it["M_names_panel_rarely_top10_positive"]), "descriptives item1_delta.M_names_panel_rarely_top10_positive")
    put("D1.neg.rows", it["panel_names_M_rarely_top10_negative"], rows(it["panel_names_M_rarely_top10_negative"]), "descriptives item1_delta.panel_names_M_rarely_top10_negative")
    put("D1.declared", it["declared_group_units_in_either_list"], "Denon" if it["declared_group_units_in_either_list"] else "none", "descriptives item1_delta.declared_group_units_in_either_list")
    # hedge: PI for spirits
    put("spirits.A", i2["M"]["v0.23"]["named_at_least_once"], str(i2["M"]["v0.23"]["named_at_least_once"]), "descriptives item2")

    bc = des["part2_U_P_by_category_and_condition"]
    for cond in ("LIST", "OPEN"):
        for c in ["all"] + CATS:
            x = bc[cond][c]
            put(f"CAT.{cond}.{c}.U", x["U"], num(x["U"]), "descriptives part2_U_P_by_category_and_condition (point estimate)")
            put(f"CAT.{cond}.{c}.n", x["n"], str(x["n"]), "same")
    # ---------------------------------------------------------------- r1 additions (review W47)
    # OTHER choices: short forms of registry units versus brands outside the registry
    oth = des_v = None
    sv = ver["S-Q"]["part2"]
    oth = sv["descriptives"]["2_open_other_top10"]
    shorts = [(b, n) for c in CATS for (b, n) in oth.get(c, []) if b.replace("’", "'") in ("e.l.f.", "L'Oréal")]
    n_short = sum(n for _, n in shorts)
    n_oth_all = sum(sv["checks"]["exclusions"].get(f"OPEN/muse-spark-1.3/{c}/OTHER", 0) for c in CATS)
    assert sum(n for c in CATS for _, n in oth.get(c, [])) == n_oth_all, "top-10 lists must cover every OTHER choice"
    put("open.short_n", n_short, str(n_short), "S-Q.part2.descriptives.2_open_other_top10 (e.l.f. and L'Oréal)")
    put("open.short_names", shorts, " and ".join(f"{b} ({n})" for b, n in shorts), "same")
    put("open.outside_n", n_oth_all - n_short, str(n_oth_all - n_short), "OTHER total minus short forms")
    n_v = V["open.valid_n"]["value"]
    put("open.valid_if_short_n", n_v + n_short, str(n_v + n_short), "valid + short forms (hypothetical count)")
    put("open.valid_if_short_share", (n_v + n_short) / 72, num((n_v + n_short) / 72), "same, over 72 OPEN calls")
    put("open.eq_modal_n", round(V["open.eq_modal"]["value"] * n_v), str(round(V["open.eq_modal"]["value"] * n_v)),
        "descriptives.2_open_equals_modal_list x valid OPEN choices (share is over valid choices)")
    # answer-form statistics for Phase A
    a_rows = [r for r in raw if r.get("block") == "M4"]
    wd = lambda r: len((r.get("text") or "").split())  # noqa: E731
    yn = [r for r in a_rows if r["substrate"] != "v23"]
    sp = [wd(r) for r in a_rows if r["substrate"] == "v23"]
    assert all(wd(r) == 1 for r in yn)
    put("form.a.oneword_n", len(yn), str(len(yn)), "raw file, M4 answers outside premium spirits (all one word)")
    put("form.a.spirits_n", len(sp), str(len(sp)), "raw file, M4 premium spirits answers")
    put("form.a.spirits_mean", sum(sp) / len(sp), f"{sum(sp) / len(sp):,.0f}", "raw file, M4 premium spirits mean words")
    # manipulation checks written by the descriptives script
    mx = des["manipulation_checks_extra"]
    put("MCX.design", mx["MC_Design_every_live_unit_once_at_every_position_in_each_square"], "yes" if mx["MC_Design_every_live_unit_once_at_every_position_in_each_square"] else "NO", "descriptives manipulation_checks_extra")
    put("MCX.kh_n", mx["MC_KeyHygiene"]["checks"], str(mx["MC_KeyHygiene"]["checks"]), "descriptives manipulation_checks_extra (v64_keyhygiene.jsonl)")
    put("MCX.kh_pass", mx["MC_KeyHygiene"]["passed"], str(mx["MC_KeyHygiene"]["passed"]), "same")
    put("MCX.events", mx["events_in_v64_events_jsonl"], str(len(mx["events_in_v64_events_jsonl"])), "descriptives (one day_of_model_check event at the launch)")
    # precision rows at a true 0.70 and the concentrated range
    for r_, lab in (("1.0", "a"), ("0.81", "b")):
        x = pw[f"H1 one chooser scale=2.0 r={r_} target=0.7 N=180"]["sd_U"]
        put(f"prec.sd70_{lab}", x, num(x), f"power_onechooser_out scale 2.0 r {r_} target 0.7: sd_U")
    t3 = [v["mean_top3_share"] for k, v in pw.items() if "scale=2.0" in k]
    put("prec.c_lo", min(t3), num(min(t3), 2), "power_onechooser_out scale 2.0 rows: mean_top3_share (min)")
    put("prec.c_hi", max(t3), num(max(t3), 2), "same (max)")
    const("heavy.band", "0.94 to 0.98", None, "8")
    const("heavy.conf", "3.7%", None, "8")
    const("sd_band", "0.07 to 0.09", None, "8")
    const("prereg.pw_range", "0.81 to 0.86", None, "2.5 (pairwise rho_pw at t5, primary coding)")
    put("OSF.n", 37, "37", "OSF public API listing of osf.io/ec6wh v64/prereg, v64/prereg/scripts and v64/anchor, read by the independent review W47 (REVIEW.md); re-check at release")
    put("OSF.window", "18:11 and 18:13 US Central (00:11:07 to 00:13:41 UTC on 11 December 2026)", "18:11 and 18:13 US Central on 10 December 2026 (00:11:07 to 00:13:41 UTC on 11 December)", "same")
    # S3: items the pre-registration says are reported alongside
    rp = des["section_2_4_rho_pw_P_vs_list_choice_share"]
    put("RPC.rho", rp["rho_pw"], num(rp["rho_pw"]), "descriptives section_2_4_rho_pw_P_vs_list_choice_share")
    put("RPC.n", rp["n_units"], str(rp["n_units"]), "same")
    pwr = des["section_2_2_panel_pairwise_rho_pw"]
    put("PW.min", pwr["min"], num(pwr["min"]), "descriptives section_2_2_panel_pairwise_rho_pw (S-Q)")
    put("PW.max", pwr["max"], num(pwr["max"]), "same")
    rc = des["item3_recognition_share_by_model_and_substrate"]
    for s in SUBS + ["all"]:
        x = rc["M"][s]
        put(f"REC.M.{s}", x["share"], f"{x['recognised']} of {x['n']}", "descriptives item3_recognition_share_by_model_and_substrate")
        for m in MODELS:
            x = rc["panel_models"][m][s]
            put(f"REC.{m}.{s}", x["share"], f"{x['recognised']} of {x['n']}", "same")
    SUBLAB = {"v0.19": "audiophile headphones", "v0.20": "skincare", "v0.21": "cosmetics", "v0.22": "automotive", "v0.23": "premium spirits"}
    nr = rc["M_not_recognised"]
    put("REC.M.names", nr, " and ".join(f"{x['brand']} ({SUBLAB[x['substrate']]})" for x in nr), "descriptives item3 M_not_recognised")
    put("REC.M.n_not", len(nr), str(len(nr)), "same")
    # Declarations, carried verbatim from pre-registration section 9
    import re
    pre_txt = (ROOT / "osf/v64/prereg/PRE_REGISTRATION_v0_64.md").read_text(encoding="utf-8")
    sec9 = pre_txt.split("## §9 Declarations", 1)[1].split("## §10", 1)[0]
    for key, lab in (("coi", "Conflict of interest"), ("fin", "Financial interests"),
                     ("meta", "Meta and the model developers compared"), ("funding", "Funding"), ("ethics", "Ethics")):
        m = re.search(r"\*\*" + re.escape(lab) + r"\.\*\*\s*(.+?)(?:\n\n|\Z)", sec9, re.S)
        assert m, lab
        put(f"DECL.{key}", m.group(1).strip(), m.group(1).strip(), "pre-registration §9 (verbatim)")
    m = re.search(r"## Use of AI tools \{-\}\s*(.+?)(?:\n\n|\n---|\Z)", sec9, re.S)
    assert m
    put("DECL.ai", m.group(1).strip(), m.group(1).strip(), "pre-registration §9 (verbatim)")
    # Part 2 table inputs for the first-choice table: top5 above; LIST by brief per category
    OUT.write_text(json.dumps({"_meta": {"verdicts_sha256": sha(VER), "descriptives_sha256": sha(DES), "raw_sha256": sha(RAW),
                                         "power_out_sha256": sha(POW), "script": "papers/v0_64/values_v0_64.py"},
                               "values": V}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(V)} keys)")


if __name__ == "__main__":
    main()
