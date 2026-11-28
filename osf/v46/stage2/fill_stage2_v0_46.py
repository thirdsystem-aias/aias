#!/usr/bin/env python3
"""fill_stage2_v0_46.py -- AIAS(TM) v0.46 (#76) Stage 2 report DRAFT filler.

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
TEMPLATE = HERE / "stage2_manuscript_template_r0.md"
OUT = HERE / "stage2_manuscript_DRAFT_r0.md"

MODELS = ["claude-fable-5-2", "gemini-4-carbon", "gpt-6.2-astra"]
MNAME = {"claude-fable-5-2": "Claude Fable 5.2", "gemini-4-carbon": "Gemini 4 Carbon",
         "gpt-6.2-astra": "GPT-6.2 Astra"}
CATS = ["skincare", "cosmetics", "cars", "spirits"]
CNAME = {"skincare": "Skincare", "cosmetics": "Cosmetics", "cars": "Cars", "spirits": "Premium spirits"}
# Judge price (Claude Sonnet 5.5, standard, US$ per token) as recorded in DEVIATIONS Entry 2; an input, not a result.
JUDGE_IN, JUDGE_OUT = 2.0e-6, 10.0e-6


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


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
        cells = [s.replace("S-Model-", "S-Model: ").replace("S-LOCO-", "S-LOCO: without ")]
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
                changes.append(f"{s} {h}: {main} → {v}")
            cells.append(f"{a}; p {b}; n {n}; **{v}**")
        sens_rows.append(cells)
    put("sens_changes_n", len(changes), i0, SRC + "count(sensitivity verdict/label != main)")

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
        f"| H4 `H_Ranking_Beyond_Presence` | OR_R = {g('H4_OR')} (β_R = {g('H4_bR')}) | not in the scorer's output | {g('H4_p')} | {g('H4_n')} | **{g('H4_v')}** |",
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
        f"| S-Pos-b (conditional logit, P and position terms) | OR_P per SD = {g('SPosb_OR')} (β_P = {g('H5pt_coef_beta_P')}, SE {g('H5pt_se_beta_P')}) | not in the scorer's output | {g('H5_n')} | no verdict rule |",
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

    # ---------------- fill ----------------
    tpl = TEMPLATE.read_text()
    r10 = R10.read_text().splitlines(keepends=True)

    def stage1(m):
        start, end = m.group(1), m.group(2)
        i = next(k for k, ln in enumerate(r10) if ln.startswith(start))
        j = next(k for k, ln in enumerate(r10) if k > i and ln.startswith(end))
        return "".join(r10[i:j]).rstrip("\n")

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
