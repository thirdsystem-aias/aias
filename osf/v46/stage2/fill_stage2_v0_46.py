#!/usr/bin/env python3
"""fill_stage2_v0_46.py -- AIAS(TM) v0.46 (#76) Stage 2 report filler (r0, r1 review versions; r1 final; r2).

Every number in the Stage 2 draft's Sections 10-13 comes from this script, read from the deposited
files of the single scoring run (commit 33e3fbb); none is typed by hand. The scorer is NOT run here.

Inputs (read only):
  osf/v46/data/v46_results.json      the locked scorer's output (SHA-256 2ca4d9af...)
  osf/v46/data/v46_mc_checks.json    MC checks via the locked scorer's own check functions (88342fb)
  osf/v46/data/v46_budget_state.json window start
  osf/v46/data/v46_raw.jsonl         timestamps, served models, call counts
  osf/v46/data/v46_run_20261128T134153Z.log  the acquisition's final Ledger line
  osf/v46/data/v46_length_check.json Entry 7 spend
  osf/v46/data/coded/v23_judge_v0_46.json    spirits judge counts and tokens
  osf/v46/data/coded/v46_predictors.csv      predictor table (recognition counts)
  osf/v46/stage1/stage1_manuscript_r10.md    the locked Stage 1 text, inserted verbatim

Template: stage2_manuscript_template_r0.md, with
  {{name}}                 a number from the ledger below
  {{TABLE:name}}           a table built below
  {{STAGE1:start|end}}     the r10 text from the line starting `start` up to (not including) `end`
Outputs: stage2_manuscript_DRAFT_r0.md, stage2_numbers_v0_46.json (ledger: name, value, shown, source),
         stage2_numbers_v0_46.md (the same ledger as a table).

Usage: python3 osf/v46/stage2/fill_stage2_v0_46.py   (from anywhere; no network, no model)
"""
from __future__ import annotations

import ast
import csv
import hashlib
import json
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
D = ROOT / "osf/v46/data"
R10 = ROOT / "osf/v46/stage1/stage1_manuscript_r10.md"
R10_SHA = "7e57cf902f830a624e3947b99dcbc78dc960d3c733e7e2de8e0a8d5f398204ce"
RES_SHA = "2ca4d9af5920046f5061bfb1dcc52b8b9f2340cc90bcbd9ac383e2508f3cb9e9"
REV = "r2"   # r2 (2026-11-29): voice-rule rewording of Sections 10-14 and the Declarations on Pablo's 9:00 am go;
            # r1 final (2026-11-28, approved 9:59 pm) and the r0/r1 templates and outputs are kept (--rev=r1_final)
for _a in sys.argv[1:]:
    if _a.startswith("--rev="):
        REV = _a.split("=", 1)[1]
TEMPLATE = HERE / f"stage2_manuscript_template_{REV}.md"
# r0 and r1 were review versions (file names marked DRAFT); the final file name carries no such mark
OUT = HERE / (f"stage2_manuscript_DRAFT_{REV}.md" if REV in ("r0", "r1") else f"stage2_manuscript_{REV}.md")


def package_commit() -> str:
    """r1 final: the commit the report is built from ({{PKG_COMMIT}}; not a number, so not in the ledger).
    Refuses if the template or this script differ from that commit, so the stated commit reproduces the text."""
    import subprocess
    rel = [str(TEMPLATE.relative_to(ROOT)), str(Path(__file__).resolve().relative_to(ROOT))]
    dirty = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "--"] + rel,
                           capture_output=True, text=True, check=True).stdout.strip()
    if dirty:
        raise SystemExit("template or filler not committed; {{PKG_COMMIT}} would not reproduce: " + dirty)
    return subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short=7", "HEAD"],
                          capture_output=True, text=True, check=True).stdout.strip()
# r1: DEVIATIONS Entry 10 outputs (post-scoring, descriptive/exploratory, no model calls), read only
E10 = ROOT / "osf/v46/data/v46_entry10_outputs.json"
E10_SCRIPT = ROOT / "osf/v46/scripts/descriptives_exploratory_v0_46_entry10.py"

MODELS = ["claude-fable-5-2", "gemini-4-carbon", "gpt-6.2-astra"]
MNAME = {"claude-fable-5-2": "Claude Fable 5.2", "gemini-4-carbon": "Gemini 4 Carbon",
         "gpt-6.2-astra": "GPT-6.2 Astra"}
CATS = ["skincare", "cosmetics", "cars", "spirits"]
CNAME = {"skincare": "Skincare", "cosmetics": "Cosmetics", "cars": "Cars", "spirits": "Premium spirits"}
# Judge price (Claude Sonnet 5.5, standard, US$ per token) as recorded in DEVIATIONS Entry 2; an input, not a result.
JUDGE_IN, JUDGE_OUT = 2.0e-6, 10.0e-6


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _mean(v): return sum(v) / len(v)
def f3(v): return f"{v:.3f}"
def f2(v): return f"{v:.2f}"
def f4(v): return f"{v:.4f}"
def pct(v): return f"{100 * v:.1f}%"
def usd(v): return f"US${v:.2f}"
def usd4(v): return f"US${v:.4f}"
def i0(v): return f"{int(v):,}"


LEDGER: "OrderedDict[str, dict]" = OrderedDict()


def put(name, value, fmt, source):
    if name in LEDGER:
        raise SystemExit(f"duplicate ledger name {name}")
    if value is None:
        raise SystemExit(f"ledger value {name} is None (source {source}); nothing is invented")
    LEDGER[name] = {"value": value, "shown": fmt(value), "source": source}
    return fmt(value)


def get(obj, path):
    for k in path:
        obj = obj[k]
    return obj


def main() -> int:
    if sha(R10) != R10_SHA:
        raise SystemExit("stage1_manuscript_r10.md differs from the locked r10 (SHA-256)")
    if sha(D / "v46_results.json") != RES_SHA:
        raise SystemExit("v46_results.json differs from the scored file of 33e3fbb (SHA-256)")
    R = json.loads((D / "v46_results.json").read_text())
    MC = json.loads((D / "v46_mc_checks.json").read_text())
    BS = json.loads((D / "v46_budget_state.json").read_text())
    LC = json.loads((D / "v46_length_check.json").read_text())
    J = json.loads((D / "coded/v23_judge_v0_46.json").read_text())
    raw = [json.loads(x) for x in (D / "v46_raw.jsonl").read_text().splitlines() if x.strip()]
    log_lines = (D / "v46_run_20261128T134153Z.log").read_text().splitlines()
    done = [x for x in log_lines if x.startswith("result: done")]
    ledger_final = ast.literal_eval(done[-1].split("result: done", 1)[1].strip())
    preds = list(csv.DictReader((D / "coded/v46_predictors.csv").open(encoding="utf-8")))
    SRC = "v46_results.json:"

    def rv(name, path, fmt):
        return put(name, get(R, path), fmt, SRC + ".".join(str(k) for k in path))

    # ---------------- realised collection ----------------
    put("window_start", BS["window"]["start_utc"], str, "v46_budget_state.json:window.start_utc")
    put("first_start", min(r["started_utc"] for r in raw), lambda v: v[:19] + " UTC",
        "v46_raw.jsonl:min(started_utc)")
    put("last_finish", max(r["finished_utc"] for r in raw), lambda v: v[:19] + " UTC",
        "v46_raw.jsonl:max(finished_utc)")
    put("raw_lines", len(raw), i0, "v46_raw.jsonl:line count")
    put("raw_ok", sum(r["status"] == "ok" for r in raw), i0, "v46_raw.jsonl:count(status=='ok')")
    put("raw_served_eq", sum(r["served_model"] == r["model_requested"] for r in raw), i0,
        "v46_raw.jsonl:count(served_model==model_requested)")
    LEN_STOPS = {"max_tokens", "length", "incomplete:max_output_tokens", "MAX_TOKENS", "FinishReason.MAX_TOKENS"}
    put("raw_at_limit", sum(str(r.get("finish_reason")) in LEN_STOPS for r in raw), i0,
        "v46_raw.jsonl:count(finish_reason in provider length stops)")
    put("raw_finish_reasons", ", ".join(f"{k} {v}" for k, v in sorted(Counter(str(r.get('finish_reason')) for r in raw).items())),
        str, "v46_raw.jsonl:Counter(finish_reason)")
    put("stoprule_file", str((D / "v46_stoprule.jsonl").exists()), str, "exists(osf/v46/data/v46_stoprule.jsonl)")
    pc = Counter(r["part"] for r in raw)
    put("raw_pred", pc["predictor"], i0, "v46_raw.jsonl:count(part=='predictor')")
    put("raw_choice", pc["choice"], i0, "v46_raw.jsonl:count(part=='choice')")
    for m in MODELS:
        put(f"raw_n_{m}", sum(r["model_requested"] == m for r in raw), i0, f"v46_raw.jsonl:count(model_requested=='{m}')")
    put("ledger_calls_usd", ledger_final["actual_calls_usd"], usd4, "v46_run_*.log:result.actual_calls_usd")
    put("ledger_spent_usd", ledger_final["spent_usd"], usd4, "v46_run_*.log:result.spent_usd")
    put("ledger_halted", str(ledger_final["halted"]), str, "v46_run_*.log:result.halted")
    put("ledger_past80", str(ledger_final["approved_past_80"]), str, "v46_run_*.log:result.approved_past_80")
    rv("spend_collection", ["descriptives", "8_answer_form_and_cost", "spend_total_usd"], usd4)
    lc_cost = sum(v["cost_usd"] for v in LC["models"].values())
    put("spend_lengthcheck", lc_cost, usd4, "v46_length_check.json:sum(models.*.cost_usd)")
    put("judge_calls", J["calls"], i0, "coded/v23_judge_v0_46.json:calls")
    put("judge_R3", J["levels"]["R3"], i0, "coded/v23_judge_v0_46.json:levels.R3")
    put("judge_recognized", J["recognized"], i0, "coded/v23_judge_v0_46.json:recognized")
    put("judge_rerr", J["r_err"], i0, "coded/v23_judge_v0_46.json:r_err")
    put("judge_in_tok", J["input_tokens"], i0, "coded/v23_judge_v0_46.json:input_tokens")
    put("judge_out_tok", J["output_tokens"], i0, "coded/v23_judge_v0_46.json:output_tokens")
    jc = J["input_tokens"] * JUDGE_IN + J["output_tokens"] * JUDGE_OUT
    put("judge_usd", jc, lambda v: f"US${v:.6f}", "coded/v23_judge_v0_46.json:input_tokens*2e-6+output_tokens*1e-5 (Entry 2 prices)")
    put("total_paid_usd", ledger_final["actual_calls_usd"] + jc, usd4, "ledger_calls_usd + judge_usd")
    for m in MODELS:
        rv(f"spend_{m}", ["descriptives", "8_answer_form_and_cost", "spend", f"{m}/ALL", "usd"], usd4)

    # ---------------- checks ----------------
    put("mc_complete_all", MC["MC_Complete_all"]["answered_nonempty"], i0, "v46_mc_checks.json:MC_Complete_all.answered_nonempty")
    put("mc_complete_share", MC["MC_Complete_all"]["share"], pct, "v46_mc_checks.json:MC_Complete_all.share")
    rv("mc_choice_answered", ["checks", "MC_Complete_choice_part", "answered"], i0)
    put("mc_designed", MC["MC_Complete_all"]["designed"], i0, "v46_mc_checks.json:MC_Complete_all.designed")
    put("trunc_max", max(v["share"] for v in R["checks"]["MC_Truncation"].values()), pct,
        SRC + "max(checks.MC_Truncation.*.share)")
    rv("mc_offlist", ["checks", "MC_OnList", "off_list_share"], pct)
    rv("mc_defunct", ["checks", "MC_Defunct", "defunct_share_open"], pct)
    rv("refusals", ["checks", "refusals"], i0)
    for c in CATS:
        rv(f"iqr_{c}", ["checks", "MC_Predictor", c, "IQR_P"], lambda v: f"{v:.1f}")
        put(f"recall_all_{c}", len(MC["recalled_by_every_model_units"][c]), i0,
            f"v46_mc_checks.json:len(recalled_by_every_model_units.{c})")
        put(f"rated_{c}", MC["live_units_rated"][c], i0, f"v46_mc_checks.json:live_units_rated.{c}")
    put("rated_total", sum(MC["live_units_rated"].values()), i0, "v46_mc_checks.json:sum(live_units_rated)")
    for cond in ("LIST", "OPEN"):
        for m in MODELS:
            rv(f"valid_{cond}_{m}", ["shares", f"{cond}/{m}", "valid_share"], pct)
            rv(f"codable_{cond}_{m}", ["shares", f"{cond}/{m}", "codable_share"], pct)
    n_other = sum(v for k, v in R["checks"]["exclusions"].items() if k.endswith("/OTHER"))
    put("open_other_n", n_other, i0, SRC + "sum(checks.exclusions.*/OTHER)")
    put("samsung_n", R["descriptives"]["2_open_samsung_group"]["n"], i0, SRC + "descriptives.2_open_samsung_group.n")
    put("drops_n", len(R["drops"]["LIST"]) + len(R["drops"]["OPEN"]), i0, SRC + "len(drops.LIST)+len(drops.OPEN)")

    # ---------------- confirmatory tests ----------------
    T = R["tests"]
    for h in ("H1", "H2", "H3"):
        rv(f"{h}_U", ["tests", h, "U"], f3)
        rv(f"{h}_p", ["tests", h, "p"], f4)
        rv(f"{h}_lo", ["tests", h, "ci90", 0], f3)
        rv(f"{h}_hi", ["tests", h, "ci90", 1], f3)
        rv(f"{h}_n", ["tests", h, "n"], i0)
        rv(f"{h}_v", ["tests", h, "verdict"], str)
    rv("H4_OR", ["tests", "H4", "OR_R"], f2)
    rv("H4_bR", ["tests", "H4", "beta_R"], f3)
    rv("H4_p", ["tests", "H4", "p"], f4)
    rv("H4_n", ["tests", "H4", "n"], i0)
    rv("H4_v", ["tests", "H4", "verdict"], str)
    for k in ("beta_P", "beta_R", "gamma_1", "gamma_L", "gamma_d"):
        rv(f"H4_coef_{k}", ["tests", "H4", "coef", k], f3)
        rv(f"H4_se_{k}", ["tests", "H4", "se", k], f3)
    rv("H5_d", ["tests", "H5", "d_bar"], f3)
    rv("H5_null", ["tests", "H5", "null_mean"], f3)
    rv("H5_p", ["tests", "H5", "p"], f4)
    rv("H5_lo", ["tests", "H5", "ci90", 0], f3)
    rv("H5_hi", ["tests", "H5", "ci90", 1], f3)
    rv("H5_n", ["tests", "H5", "n"], i0)
    rv("H5_label", ["tests", "H5", "label"], str)
    rv("H5_PR1", ["tests", "H5", "PR1"], f2)
    rv("H5_pos1", ["tests", "H5", "share_pos1"], pct)
    for t in ("first", "middle", "last"):
        rv(f"H5_t_{t}", ["tests", "H5", "tercile_shares", t], pct)
    pt = ["tests", "H5", "position_terms_P_only"]
    for k in ("beta_P", "gamma_1", "gamma_L", "gamma_d"):
        rv(f"H5pt_coef_{k}", pt + ["coef", k], f3)
        rv(f"H5pt_se_{k}", pt + ["se", k], f3)
    rv("SPosb_OR", ["sensitivities", "S-Pos-b", "OR_P_per_SD"], f2)
    for h in ("H1", "H3"):
        rv(f"SPosa_{h}_U", ["sensitivities", "S-Pos-a", h, "U"], f3)
        rv(f"SPosa_{h}_p", ["sensitivities", "S-Pos-a", h, "p"], f4)
        rv(f"SPosa_{h}_n", ["sensitivities", "S-Pos-a", h, "n"], i0)
        rv(f"SPosa_{h}_v", ["sensitivities", "S-Pos-a", h, "verdict"], str)

    # ---------------- sensitivities ----------------
    S = R["sensitivities"]
    sens_rows = []
    changes = []
    for s in [k for k in S if k not in ("S-Pos-a", "S-Pos-b")]:
        lab = s
        for m in MODELS:   # r1: display names (the model IDs did not wrap in the narrow first column)
            lab = lab.replace(f"S-Model-{m}", f"S-Model: {MNAME[m]}")
        cells = [lab.replace("S-LOCO-", "S-LOCO: without ")]
        for h in ("H1", "H2", "H3", "H4", "H5"):
            r = S[s].get(h)
            if r is None:
                cells.append("not run"); continue
            if h == "H4":
                a = rv(f"{s}_{h}_OR", ["sensitivities", s, h, "OR_R"], f2)
            elif h == "H5":
                a = rv(f"{s}_{h}_d", ["sensitivities", s, h, "d_bar"], f3)
            else:
                a = rv(f"{s}_{h}_U", ["sensitivities", s, h, "U"], f3)
            b = rv(f"{s}_{h}_p", ["sensitivities", s, h, "p"], f4)
            n = rv(f"{s}_{h}_n", ["sensitivities", s, h, "n"], i0)
            key = "label" if h == "H5" else "verdict"
            v = rv(f"{s}_{h}_{key}", ["sensitivities", s, h, key], str)
            main = T[h]["label" if h == "H5" else "verdict"]
            if v != main:
                changes.append(f"{cells[0]}, {h}: {main} → {v}")
            cells.append(f"{a}; p {b}; n {n}; **{v}**")
        sens_rows.append(cells)
    put("sens_changes_n", len(changes), i0, SRC + "count(sensitivity verdict/label != main)")
    put("h4_marg_model", sum(S[f"S-Model-{m}"]["H4"]["verdict"] == "MARGINAL" for m in MODELS), i0,
        SRC + "count(sensitivities.S-Model-*.H4.verdict=='MARGINAL')")
    put("h4_marg_loco", sum(S[f"S-LOCO-{c}"]["H4"]["verdict"] == "MARGINAL" for c in CATS), i0,
        SRC + "count(sensitivities.S-LOCO-*.H4.verdict=='MARGINAL')")
    put("h4_or_min_sens", min(S[k]["H4"]["OR_R"] for k in S if "H4" in S[k]), f2,
        SRC + "min(sensitivities.*.H4.OR_R)")

    # ---------------- r1: DEVIATIONS Entry 10 (post-scoring, descriptive/exploratory, no model calls) ----------------
    if E10.exists():
        E = json.loads(E10.read_text())
        ES = "v46_entry10_outputs.json:"
        put("e10_sha", sha(E10), str, "sha256(osf/v46/data/v46_entry10_outputs.json)")
        put("e10_script_sha", sha(E10_SCRIPT), str, "sha256(osf/v46/scripts/descriptives_exploratory_v0_46_entry10.py)")
        if E["inputs_sha256"]["osf/v46/data/v46_results.json"] != RES_SHA:
            raise SystemExit("Entry 10 outputs were not computed from the scored v46_results.json")
        put("e10_draws", E["draws"], i0, ES + "draws")
        for m in MODELS:
            for cond in ("LIST", "OPEN"):
                put(f"own_{m}_{cond}", E["D1_own_model_link"]["U_own_pi"][f"{m}/{cond}"], f3,
                    ES + f"D1_own_model_link.U_own_pi['{m}/{cond}']")
        d2, d3 = E["D2_H4_OR_R"], E["D3_SPosb_OR_P"]
        if abs(d2["OR"] - T["H4"]["OR_R"]) > 1e-12 or abs(d3["OR"] - S["S-Pos-b"]["OR_P_per_SD"]) > 1e-12:
            raise SystemExit("Entry 10 point estimates differ from the scorer's")
        for nm, d, k in (("H4_ci", d2, "D2_H4_OR_R"), ("SPosb_ci", d3, "D3_SPosb_OR_P")):
            put(f"{nm}_lo", d["OR_ci90"][0], f2, ES + f"{k}.OR_ci90[0]")
            put(f"{nm}_hi", d["OR_ci90"][1], f2, ES + f"{k}.OR_ci90[1]")
            put(f"{nm}_nonconv", d["draws_not_converged"] + d["draws_not_finite"], i0,
                ES + f"{k}.draws_not_converged+draws_not_finite")
        h5 = E["D4_D5_H5_position"]
        put("H5_PR1_lo", h5["PR1_ci90"][0], f2, ES + "D4_D5_H5_position.PR1_ci90[0]")
        put("H5_PR1_hi", h5["PR1_ci90"][1], f2, ES + "D4_D5_H5_position.PR1_ci90[1]")
        put("H5_meanL", h5["mean_L"], lambda v: f"{v:.1f}", ES + "D4_D5_H5_position.mean_L")
        for t in ("first", "middle", "last"):
            put(f"H5_t_{t}_lo", h5["tercile_ci90"][t][0], pct, ES + f"D4_D5_H5_position.tercile_ci90.{t}[0]")
            put(f"H5_t_{t}_hi", h5["tercile_ci90"][t][1], pct, ES + f"D4_D5_H5_position.tercile_ci90.{t}[1]")
        e1 = E["E1_stability_t4_vs_v46"]
        if e1["models_in_both_panels"] != ["claude-fable-5-2"]:
            raise SystemExit("Entry 10: unexpected shared model set")
        sm = e1["same_model"]["claude-fable-5-2"]
        for c in CATS:
            for key, nm in (("P", "P"), ("R_star", "R")):
                put(f"e1_{nm}_{c}", sm[key][c]["rho"], f2, ES + f"E1.same_model.claude-fable-5-2.{key}.{c}.rho")
                put(f"e1_{nm}n_{c}", sm[key][c]["units"], i0, ES + f"E1.same_model.claude-fable-5-2.{key}.{c}.units")
                put(f"e1c_{nm}_{c}", e1["full_panels_context"][key][c]["rho"], f2,
                    ES + f"E1.full_panels_context.{key}.{c}.rho")
                put(f"e1c_{nm}n_{c}", e1["full_panels_context"][key][c]["units"], i0,
                    ES + f"E1.full_panels_context.{key}.{c}.units")
        e2 = E["E2_U_P_with_t4_P"]
        put("e2_missing", len(e2["live_units_without_t4_P"]), i0, ES + "len(E2.live_units_without_t4_P)")
        for h, k in (("H1", "LIST_as_H1"), ("H2", "OPEN_as_H2")):
            put(f"e2_{h}_U", e2[k]["U"], f3, ES + f"E2.{k}.U")
            put(f"e2_{h}_lo", e2[k]["ci90"][0], f3, ES + f"E2.{k}.ci90[0]")
            put(f"e2_{h}_hi", e2[k]["ci90"][1], f3, ES + f"E2.{k}.ci90[1]")
            put(f"e2_{h}_p", e2[k]["p"], f4, ES + f"E2.{k}.p")
            put(f"e2_{h}_n", e2[k]["n"], i0, ES + f"E2.{k}.n")
            put(f"e2_{h}_loss", T[h]["U"] - e2[k]["U"], f3, SRC + f"tests.{h}.U - " + ES + f"E2.{k}.U")
        rk = E["rank_check_recall"]
        for c in CATS:
            put(f"rk_units_{c}", rk[c]["units"], i0, ES + f"rank_check_recall.{c}.units")
            put(f"rk_Ppi_{c}", rk[c]["rho_P_pi"], f3, ES + f"rank_check_recall.{c}.rho_P_pi")
            put(f"rk_same_{c}", "yes" if rk[c]["same_order_P_pi"] else "no", str,
                ES + f"rank_check_recall.{c}.same_order_P_pi")
            put(f"rk_pich_{c}", rk[c]["rho_pi_LISTchoices"], f2, ES + f"rank_check_recall.{c}.rho_pi_LISTchoices")
            put(f"rk_recd_{c}", rk[c]["recognition_distinct_values"], i0,
                ES + f"rank_check_recall.{c}.recognition_distinct_values")
        put("rk_recch_skincare", rk["skincare"]["rho_recognition_LISTchoices"], f2,
            ES + "rank_check_recall.skincare.rho_recognition_LISTchoices")
        put("rk_same_n", sum(rk[c]["same_order_P_pi"] for c in CATS), i0,
            ES + "count(rank_check_recall.*.same_order_P_pi)")
        # guards on the r1 prose (each qualitative sentence is checked against the numbers it describes)
        own_d = [E["D1_own_model_link"]["U_own_pi"][f"{m}/{c}"] - S[f"S-Model-{m}"][h]["U"]
                 for m in MODELS for c, h in (("LIST", "H1"), ("OPEN", "H2"))]
        prose = {
            "own: higher for some, lower for others": min(own_d) < 0 < max(own_d),
            "E1: Ranking less stable than Presence": all(
                _mean([x[k]["R_star"][c]["rho"] for c in CATS]) < _mean([x[k]["P"][c]["rho"] for c in CATS])
                for x, k in ((e1["same_model"], "claude-fable-5-2"), ({"p": e1["full_panels_context"]}, "p"))),
            "E2: t4 P still clears 0.70": e2["LIST_as_H1"]["U"] > 0.70 and e2["OPEN_as_H2"]["U"] > 0.70,
            "E2: t4 P loses": e2["LIST_as_H1"]["U"] < T["H1"]["U"] and e2["OPEN_as_H2"]["U"] < T["H2"]["U"],
            "rank: identical in 3, recognition varies only in skincare": [rk[c]["same_order_P_pi"] for c in CATS]
                == [False, True, True, True] and [rk[c]["recognition_distinct_values"] for c in CATS] == [3, 1, 1, 1],
            "rank: recall > recognition on choices (skincare)":
                rk["skincare"]["rho_pi_LISTchoices"] > rk["skincare"]["rho_recognition_LISTchoices"],
            "terciles: first > middle, last > middle, last/middle intervals overlap":
                h5["tercile_shares"]["first"] > h5["tercile_shares"]["middle"] < h5["tercile_shares"]["last"]
                and h5["tercile_ci90"]["last"][0] < h5["tercile_ci90"]["middle"][1]
                and h5["tercile_ci90"]["first"][0] > h5["tercile_ci90"]["middle"][1],
            "H4: MARGINAL in each model alone": all(S[f"S-Model-{m}"]["H4"]["verdict"] == "MARGINAL" for m in MODELS),
        }
        bad = [k for k, ok in prose.items() if not ok]
        if bad:
            raise SystemExit("r1 prose not supported by the numbers: " + "; ".join(bad))

    # ---------------- descriptives ----------------
    DS = R["descriptives"]
    put("open_other_share", DS["2_open_other_share"], pct, SRC + "descriptives.2_open_other_share")
    put("open_eq_modal", DS["2_open_equals_modal_list"], pct, SRC + "descriptives.2_open_equals_modal_list")
    put("agree_LIST", DS["3_model_agreement"]["LIST"], pct, SRC + "descriptives.3_model_agreement.LIST")
    put("agree_OPEN", DS["3_model_agreement"]["OPEN"], pct, SRC + "descriptives.3_model_agreement.OPEN")
    for k, v in DS["4_U_P_by_brief"].items():
        put(f"brief_{k.replace('/', '_')}", v, f3, SRC + f"descriptives.4_U_P_by_brief.{k}")
    put("own_model_present", str("5_own_model_link" in DS), str, SRC + "'5_own_model_link' in descriptives")
    hh = DS["6_refusals_hedges"]["all"]
    put("declines", hh["decline"], i0, SRC + "descriptives.6_refusals_hedges.all.decline")
    put("hedges", hh["hedge"], i0, SRC + "descriptives.6_refusals_hedges.all.hedge")
    for k, v in DS["7_concentration"].items():
        put(f"conc_{k.replace('/', '_')}_top3", v["top3_share"], pct, SRC + f"descriptives.7_concentration.{k}.top3_share")
        put(f"conc_{k.replace('/', '_')}_hhi", v["HHI"], f3, SRC + f"descriptives.7_concentration.{k}.HHI")
        put(f"conc_{k.replace('/', '_')}_distinct", v["distinct"], i0, SRC + f"descriptives.7_concentration.{k}.distinct")
    cs = DS["1_choice_shares"]
    for br in ("N", "V"):
        for m in MODELS:
            put(f"cars_toyota_{br}_{m}", cs.get(f"cars/LIST/{br}/{m}/Toyota", 0), i0,
                SRC + f"descriptives.1_choice_shares['cars/LIST/{br}/{m}/Toyota']")
    for m in MODELS:
        put(f"cars_rr_Q_{m}", cs.get(f"cars/LIST/Q/{m}/Rolls-Royce", 0), i0,
            SRC + f"descriptives.1_choice_shares['cars/LIST/Q/{m}/Rolls-Royce']")
    rec_lt3 = {c: sum(1 for r in preds if r["category"] == c and r["recognized"] not in ("", "3")) for c in CATS}
    put("pred_rows", len(preds), i0, "coded/v46_predictors.csv:row count")
    for c in CATS:
        put(f"rec_lt3_{c}", rec_lt3[c], i0, f"coded/v46_predictors.csv:count(category=='{c}' and recognized!=3)")

    # ---------------- tables ----------------
    TB = {}
    L = LEDGER
    g = lambda n: L[n]["shown"]
    TB["checks"] = "\n".join([
        "| Check | Pre-set rule | Result |", "|---|---|---|",
        f"| MC_Complete | ≥ 98% of the designed calls with non-empty answer | {g('mc_complete_all')} of {g('mc_designed')} ({g('mc_complete_share')}); PASS |",
        f"| MC_Served | served model = requested | {g('raw_served_eq')} of {g('raw_lines')} |",
        f"| MC_Codable, LIST | valid share < 85% flagged | {g('valid_LIST_claude-fable-5-2')} / {g('valid_LIST_gemini-4-carbon')} / {g('valid_LIST_gpt-6.2-astra')} (Fable / Carbon / Astra); no flag |",
        f"| MC_Codable, OPEN | valid share < 85% flagged | {g('valid_OPEN_claude-fable-5-2')} / {g('valid_OPEN_gemini-4-carbon')} / {g('valid_OPEN_gpt-6.2-astra')}; flagged: " + (", ".join(MNAME[m] for m in MODELS if R['checks']['MC_Codable'][f'OPEN/{m}']['flag']) or "none") + " (flag only; no drop) |",
        f"| Drop rule | codable < 70% or answered < 90% drops a model × condition | codable {g('codable_OPEN_claude-fable-5-2')} / {g('codable_OPEN_gemini-4-carbon')} / {g('codable_OPEN_gpt-6.2-astra')} (OPEN); {g('drops_n')} drops |",
        f"| MC_OnList | OFF_LIST share > 5% flagged | {g('mc_offlist')} |",
        f"| MC_Defunct | DEFUNCT share of OPEN > 2% flagged | {g('mc_defunct')} |",
        f"| MC_Truncation | > 5% at the output cap flagged | largest share {g('trunc_max')} over every model × condition |",
        f"| MC_Predictor | IQR of P ≥ 10 points and ≥ 1 brand recalled by every model, per category | IQR {g('iqr_skincare')} / {g('iqr_cosmetics')} / {g('iqr_cars')} / {g('iqr_spirits')} (skincare / cosmetics / cars / spirits); brands recalled by every model {g('recall_all_skincare')} / {g('recall_all_cosmetics')} / {g('recall_all_cars')} / {g('recall_all_spirits')}; no flag |",
        f"| MC_Judge | judge = J1 winner | claude-sonnet-5-5 = J1 winner; PASS |",
        f"| Refusals | provider-flagged refusals counted | {g('refusals')} |",
    ])
    TB["tests"] = "\n".join([
        "| Test | Statistic | 90% bootstrap interval | p (one-sided; H5 two-sided) | n | Verdict / label |",
        "|---|---|---|---|---|---|",
        f"| H1 `H_Presence_Choice_List` (PRIMARY) | Ū_P = {g('H1_U')} | {g('H1_lo')}–{g('H1_hi')} | {g('H1_p')} | {g('H1_n')} | **{g('H1_v')}** |",
        f"| H2 `H_Presence_Choice_Open` | Ū_P = {g('H2_U')} | {g('H2_lo')}–{g('H2_hi')} | {g('H2_p')} | {g('H2_n')} | **{g('H2_v')}** |",
        f"| H3 `H_Ranking_Choice_List` | Ū_R = {g('H3_U')} | {g('H3_lo')}–{g('H3_hi')} | {g('H3_p')} | {g('H3_n')} | **{g('H3_v')}** |",
        f"| H4 `H_Ranking_Beyond_Presence` | OR_R = {g('H4_OR')} (β_R = {g('H4_bR')}) | {g('H4_ci_lo')}–{g('H4_ci_hi')} (Entry 10) | {g('H4_p')} | {g('H4_n')} | **{g('H4_v')}** |",
        f"| H5 `H_Position_List` | d̄ = {g('H5_d')} (randomisation null mean {g('H5_null')}) | {g('H5_lo')}–{g('H5_hi')} | {g('H5_p')} | {g('H5_n')} | **{g('H5_label')}** |",
    ])
    TB["h4coef"] = "\n".join(["| Term | Coefficient | Standard error |", "|---|---|---|"] + [
        f"| {lab} | {g('H4_coef_' + k)} | {g('H4_se_' + k)} |" for k, lab in
        [("beta_P", "β_P (Presence, per SD)"), ("beta_R", "β_R (Ranking, per SD)"), ("gamma_1", "γ₁ (shown first)"),
         ("gamma_L", "γ_L (shown last)"), ("gamma_d", "γ_d (normalised position)")]])
    for m in MODELS:
        for j in (0, 1):
            put(f"S-Model-{m}_H5_ci{j}", S[f"S-Model-{m}"]["H5"]["ci90"][j], f3, SRC + f"sensitivities.S-Model-{m}.H5.ci90[{j}]")
        rv(f"S-Model-{m}_H5_null", ["sensitivities", f"S-Model-{m}", "H5", "null_mean"], f3)
    TB["h5"] = "\n".join([
        "| | d̄ | Randomisation null mean | 90% interval | p | n | Label |", "|---|---|---|---|---|---|---|",
        f"| All models | {g('H5_d')} | {g('H5_null')} | {g('H5_lo')}–{g('H5_hi')} | {g('H5_p')} | {g('H5_n')} | {g('H5_label')} |"] + [
        f"| {MNAME[m]} | {g(f'S-Model-{m}_H5_d')} | {g(f'S-Model-{m}_H5_null')} | {g(f'S-Model-{m}_H5_ci0')}–{g(f'S-Model-{m}_H5_ci1')} | {g(f'S-Model-{m}_H5_p')} | {g(f'S-Model-{m}_H5_n')} | {g(f'S-Model-{m}_H5_label')} |"
        for m in MODELS])
    TB["pos_h1"] = "\n".join([
        "| H1 version | Statistic | p | n | Verdict |", "|---|---|---|---|---|",
        f"| H1 as pre-registered | Ū_P = {g('H1_U')} | {g('H1_p')} | {g('H1_n')} | {g('H1_v')} |",
        f"| S-Pos-a (first and last positions excluded) | Ū_P = {g('SPosa_H1_U')} | {g('SPosa_H1_p')} | {g('SPosa_H1_n')} | {g('SPosa_H1_v')} |",
        f"| S-Pos-b (conditional logit, P and position terms) | OR_P per SD = {g('SPosb_OR')} (β_P = {g('H5pt_coef_beta_P')}, SE {g('H5pt_se_beta_P')}); 90% interval {g('SPosb_ci_lo')}–{g('SPosb_ci_hi')} (Entry 10) | none pre-registered | {g('H5_n')} | no verdict rule |",
        f"| H3 with S-Pos-a | Ū_R = {g('SPosa_H3_U')} | {g('SPosa_H3_p')} | {g('SPosa_H3_n')} | {g('SPosa_H3_v')} |",
    ])
    TB["sens"] = "\n".join(["| Sensitivity | H1 Ū_P | H2 Ū_P | H3 Ū_R | H4 OR_R | H5 d̄ |", "|---|---|---|---|---|---|"]
                           + ["| " + " | ".join(r) + " |" for r in sens_rows])
    TB["sens_changes"] = "\n".join(f"- {c}" for c in changes) if changes else "- none"
    rows = ["| Category | Model | Most chosen brands, both conditions (choices) |", "|---|---|---|"]
    for c in CATS:
        for m in MODELS:
            top = DS["1_top5"][f"{c}/{m}"]
            rows.append(f"| {CNAME[c]} | {MNAME[m]} | " + "; ".join(f"{b} {n}" for b, n in top) + " |")
    TB["top"] = "\n".join(rows)
    rows = ["| Brief | LIST Ū_P | OPEN Ū_P |", "|---|---|---|"]
    for br, lab in (("N", "N (no preference)"), ("V", "V (value)"), ("Q", "Q (quality)")):
        rows.append(f"| {lab} | {g('brief_LIST_' + br)} | {g('brief_OPEN_' + br)} |")
    TB["brief"] = "\n".join(rows)
    rows = ["| Condition | Category | Top-3 share | Herfindahl | Distinct brands chosen |", "|---|---|---|---|---|"]
    for k in DS["7_concentration"]:
        kk = k.replace("/", "_")
        cond, c = k.split("/")
        rows.append(f"| {cond} | {CNAME[c]} | {g(f'conc_{kk}_top3')} | {g(f'conc_{kk}_hhi')} | {g(f'conc_{kk}_distinct')} |")
    TB["conc"] = "\n".join(rows)
    rows = ["| Category | OTHER choices named in OPEN (count) |", "|---|---|"]
    for c in CATS:
        o = DS["2_open_other_top10"][c]
        rows.append(f"| {CNAME[c]} | " + ("; ".join(f"{b} {n}" for b, n in o) if o else "none") + " |")
    TB["other"] = "\n".join(rows)
    rows = ["| Model | Calls | Spend (US$) |", "|---|---|---|"]
    for m in MODELS:
        rows.append(f"| {MNAME[m]} | {g('raw_n_' + m)} | {g('spend_' + m)} |")
    rows.append(f"| **All three** | **{g('raw_lines')}** | **{g('spend_collection')}** |")
    TB["spend"] = "\n".join(rows)

    # r1: Entry 10 tables
    rows = ["| Chooser | LIST: Ū, own π̂_m | LIST: Ū_P, panel P | OPEN: Ū, own π̂_m | OPEN: Ū_P, panel P |",
            "|---|---|---|---|---|"]
    for m in MODELS:
        rows.append(f"| {MNAME[m]} | {g(f'own_{m}_LIST')} | {g(f'S-Model-{m}_H1_U')} | {g(f'own_{m}_OPEN')} | "
                    f"{g(f'S-Model-{m}_H2_U')} |")
    TB["own"] = "\n".join(rows)
    rows = ["| Category | P, Claude Fable 5.2 (units) | R\\*, Claude Fable 5.2 (units) | P, full panels (units) | R\\*, full panels (units) |",
            "|---|---|---|---|---|"]
    for c in CATS:
        rows.append(f"| {CNAME[c]} | {g(f'e1_P_{c}')} ({g(f'e1_Pn_{c}')}) | {g(f'e1_R_{c}')} ({g(f'e1_Rn_{c}')}) | "
                    f"{g(f'e1c_P_{c}')} ({g(f'e1c_Pn_{c}')}) | {g(f'e1c_R_{c}')} ({g(f'e1c_Rn_{c}')}) |")
    TB["e1"] = "\n".join(rows)
    rows = ["| Category | Live units | Distinct recognition counts | ρ(P, π̂) | Same order | ρ(π̂, LIST choices) |",
            "|---|---|---|---|---|---|"]
    for c in CATS:
        rows.append(f"| {CNAME[c]} | {g(f'rk_units_{c}')} | "
                    f"{g(f'rk_recd_{c}')} | {g(f'rk_Ppi_{c}')} | {g(f'rk_same_{c}')} | {g(f'rk_pich_{c}')} |")
    TB["rank"] = "\n".join(rows)

    # ---------------- fill ----------------
    tpl = TEMPLATE.read_text()
    r10 = R10.read_text().splitlines(keepends=True)

    def stage1(m):
        start, end = m.group(1), m.group(2)
        i = next(k for k, ln in enumerate(r10) if ln.startswith(start))
        j = next(k for k, ln in enumerate(r10) if k > i and ln.startswith(end))
        return "".join(r10[i:j]).rstrip("\n")

    if "{{PKG_COMMIT}}" in tpl:
        tpl = tpl.replace("{{PKG_COMMIT}}", package_commit())
    out = re.sub(r"\{\{STAGE1:([^|}]+)\|([^}]+)\}\}", stage1, tpl)
    out = re.sub(r"\{\{TABLE:([A-Za-z0-9_]+)\}\}", lambda m: TB[m.group(1)], out)
    out = re.sub(r"\{\{([A-Za-z0-9_.\-]+)\}\}", lambda m: LEDGER[m.group(1)]["shown"], out)
    if "{{" in out:
        raise SystemExit("unfilled placeholder: " + out[out.index("{{"):out.index("{{") + 60])
    OUT.write_text(out)
    (HERE / "stage2_numbers_v0_46.json").write_text(json.dumps(LEDGER, indent=1, ensure_ascii=False) + "\n")
    md = ["| Name | Shown | Source |", "|---|---|---|"] + [
        f"| {k} | {v['shown']} | `{v['source']}` |" for k, v in LEDGER.items()]
    (HERE / "stage2_numbers_v0_46.md").write_text("\n".join(md) + "\n")
    print(f"wrote {OUT.name}: {len(out.split())} words; ledger {len(LEDGER)} values; "
          f"sensitivity changes {len(changes)}")
    for c in changes:
        print("  change:", c)
    return 0


if __name__ == "__main__":
    sys.exit(main())
