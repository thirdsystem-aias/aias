#!/usr/bin/env python3
"""
descriptives_v0_64.py -- AIAS(TM) v0.64 "Muse Spark": the pre-registered descriptives that score_v0_64.py does not compute.

Written after scoring, as the pre-registration allows (section 5.2: "computed after scoring from the raw file and the coded
tables by a separate script written to these definitions and deposited with its output"). No verdict depends on it. It makes
no model or API call, reads no key, never writes into osf/v64/data, osf/v64/prereg or v64_verdicts.json, and is deterministic
(no random draw: every quantity is a count, a mean or an average-rank percentile).

Computes, on the primary coding S-Q (typographic quotes mapped), from osf/v64/data/v64_raw.jsonl, osf/v64/data/coded/ and the
panel's frozen S-Q tables (read from git objects exactly as score_v0_64.py reads them):
  MC_Complete                      non-empty final answers over the 454 designed calls (section 2.6)
  served ids per block             distinct served model ids and equality with the requested id (section 5.2)
  2.7 item 1                       delta_b = u_M(b) - u_N3(b) and the two ten-brand lists ("rarely" = panel mean mentions per
                                   model-run below 1, or M's mean mentions per run below 1)
  2.7 item 2                       per-substrate pi_hat for M (and the panel, beside it)
  2.7 item 4                       share of brands below the recall floor (mean k per run < 1), M and each panel model
  2.7 item 5                       words per answer, registry brands named per Phase B answer, finish reasons, refusals and
                                   non-answers, reasoning tokens per call
  2.7 item 8                       input, output and reasoning tokens and spend per block, from recorded usage
  P_S0                             P = 100 (C_P + 2 pi_hat) / 3 for M (C_P in {0, 1}) and the panel's P (C_P = share of the
                                   three models that code the brand recognised), per brand and per substrate
  2.7 item 3                       recognition share per model by substrate (Muse Spark and each panel model); Muse Spark's non-recognised units
  2.4                              rho_pw between Muse Spark's own P and each unit's share of its category's LIST choices (descriptive)
  2.2                              the panel's pairwise rho_pw at t5 (S-Q coding)
  MC_Design, MC_KeyHygiene         every live unit once at every position in each Latin square; the key-hygiene record (v64_keyhygiene.jsonl)
  precision                        the simulated standard deviation of the observed U_P that section 2.4 asks the paper to quote,
                                   READ from the pre-registered power note's output (power_onechooser_out_v0_64.json); it is not
                                   recomputed here and no bootstrap interval is offered in its place.
Output: osf/v64/descriptives/v64_descriptives.json
Run from anywhere:  python3 osf/v64/scripts/descriptives_v0_64.py
"""
import collections
import json
import statistics
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_v0_64 as SC             # noqa: E402  (imports v0.42's coder first; re-executes this file under its HOME shim)
import numpy as np                   # noqa: E402
from scipy.stats import rankdata     # noqa: E402

S45, S, C, CORE, CFG = SC.S45, SC.S, SC.C, SC.CORE, SC.CFG
V64 = SC.V64
RUNS = (1, 2, 3)
OUT = V64 / "descriptives" / "v64_descriptives.json"
DECLARED_GROUP = {("v0.19", "Denon")}           # the registries' one unit of the declared group (section 9)


def names_map():
    """Spirits units are coded S01..; their brand names come from the predictors table's unit_key column."""
    import csv
    out = {}
    with open(V64 / "data/coded/v64_predictors.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out[(r["substrate"], r["unit_key"])] = r["brand"]
    return out


def pct(vals_by_key, group_of):
    """u = (average rank - 0.5) / n within each group (v0.46's percentile definition, score_core.percentiles)."""
    out, groups = {}, collections.defaultdict(list)
    for k in vals_by_key:
        groups[group_of(k)].append(k)
    for g, keys in groups.items():
        r = rankdata(np.array([vals_by_key[k] for k in keys], float))
        for k, ri in zip(keys, r):
            out[k] = (ri - 0.5) / len(keys)
    return out


def final_lines(raw):
    return CORE.final_answers(raw)


def main():
    raw = [json.loads(l) for l in open(V64 / "data/v64_raw.jsonl", encoding="utf-8") if l.strip()]
    fin = final_lines(raw)
    nm = names_map()
    disp = lambda k: nm.get(k, k[1])          # noqa: E731
    out = {"phase": "v0.64", "coding": "S-Q (primary)", "note": __doc__.split("\n")[2].strip(), "deterministic": True}

    # ---- MC_Complete and served ids -------------------------------------------------------------------------------
    designed = CFG.EXPECTED_TOTAL
    ans = [r for r in fin.values() if CORE._answered(r)]
    blocks = collections.OrderedDict((b, {"calls": 0, "answered": 0, "served": collections.Counter(), "finish": collections.Counter(),
                                          "refusal_field": 0}) for b in CFG.BLOCK_ORDER)
    for r in fin.values():
        b = blocks[r["block"]]
        b["calls"] += 1
        b["answered"] += int(CORE._answered(r))
        b["served"][str(r.get("served_model"))] += 1
        b["finish"][str(r.get("finish_reason"))] += 1
        b["refusal_field"] += int(bool(r.get("refusal")))
    out["MC_Complete"] = {"designed_calls": designed, "final_call_ids": len(fin), "answered_nonempty": len(ans),
                          "share": len(ans) / designed, "pass_98pct": len(ans) / designed >= 0.98,
                          "raw_lines": len(raw), "retry_lines": len(raw) - len(fin)}
    out["served_ids_per_block"] = {b: {"calls": v["calls"], "answered": v["answered"], "served": dict(v["served"]),
                                       "all_equal_requested": set(v["served"]) == {"muse-spark-1.3"}}
                                   for b, v in blocks.items()}
    out["served_ids_distinct"] = sorted({str(r.get("served_model")) for r in fin.values()})
    out["requested_id"] = "muse-spark-1.3"

    # ---- Part 1 data ----------------------------------------------------------------------------------------------
    brands = S45.brands_list()
    mw = SC.MuseWave(raw, V64 / "data/coded", brands)
    M, PAN = mw.model, list(S.MODELS)
    with tempfile.TemporaryDirectory() as tmp:
        w5s, _w5p, pin = SC.load_panel(tmp)
    keys = [k for k in mw.D.brands]
    subs = sorted({k[0] for k in keys})

    pi_M = S.pi_hat(mw.D, [M], "S0")
    pi_N3 = S.pi_hat(w5s.D, PAN, "S0")
    # item 2: per-substrate pi_hat
    def sub_stats(pi):
        o = {}
        for s in subs:
            v = [pi[k] for k in keys if k[0] == s and np.isfinite(pi[k])]
            o[s] = {"n_brands": len(v), "mean": float(np.mean(v)), "median": float(np.median(v)), "min": float(min(v)),
                    "max": float(max(v)), "named_at_least_once": int(sum(1 for x in v if x > 0))}
        v = [pi[k] for k in keys if np.isfinite(pi[k])]
        o["all"] = {"n_brands": len(v), "mean": float(np.mean(v)), "median": float(np.median(v)),
                    "named_at_least_once": int(sum(1 for x in v if x > 0))}
        return o
    out["item2_pi_hat_by_substrate"] = {"M": sub_stats(pi_M), "panel_N3": sub_stats(pi_N3)}
    out["item2_pi_hat_by_brand"] = [{"substrate": k[0], "brand": disp(k), "pi_M": pi_M[k], "pi_N3": pi_N3[k]} for k in keys]

    # item 1: delta_b
    uM, uN = pct(pi_M, lambda k: k[0]), pct(pi_N3, lambda k: k[0])
    delta = {k: uM[k] - uN[k] for k in keys}
    panel_mean_mentions = {k: sum(w5s.D.kk("S0", m, r, k[0], k[1]) for m in PAN for r in RUNS) / (len(PAN) * len(RUNS)) for k in keys}
    m_mean_mentions = {k: sum(mw.D.kk("S0", M, r, k[0], k[1]) for r in RUNS) / len(RUNS) for k in keys}
    panel_rare = [k for k in keys if panel_mean_mentions[k] < 1]
    m_rare = [k for k in keys if m_mean_mentions[k] < 1]
    top_pos = sorted(panel_rare, key=lambda k: (-delta[k], k))[:10]
    top_neg = sorted(m_rare, key=lambda k: (delta[k], k))[:10]
    row = lambda k: {"substrate": k[0], "brand": disp(k), "delta": delta[k], "u_M": uM[k], "u_N3": uN[k],   # noqa: E731
                     "pi_M": pi_M[k], "pi_N3": pi_N3[k], "panel_mean_mentions_per_model_run": panel_mean_mentions[k],
                     "M_mean_mentions_per_run": m_mean_mentions[k], "declared_group": k in DECLARED_GROUP}
    out["item1_delta"] = {"definition": "delta_b = u_M(b) - u_N3(b); u = (average rank of pi_hat - 0.5) / n within substrate",
                          "n_panel_rare": len(panel_rare), "n_M_rare": len(m_rare),
                          "M_names_panel_rarely_top10_positive": [row(k) for k in top_pos],
                          "panel_names_M_rarely_top10_negative": [row(k) for k in top_neg],
                          "declared_group_units_in_either_list": [list(k) for k in (top_pos + top_neg) if k in DECLARED_GROUP]}

    # item 4: below the recall floor
    def below_floor(model, D):
        mm = {k: sum(D.kk("S0", model, r, k[0], k[1]) for r in RUNS) / len(RUNS) for k in keys}
        o = {s: float(np.mean([mm[k] < 1 for k in keys if k[0] == s])) for s in subs}
        o["all"] = float(np.mean([mm[k] < 1 for k in keys]))
        o["n_below_all"] = int(sum(mm[k] < 1 for k in keys))
        return o
    out["item4_below_recall_floor"] = {"definition": "brands with mean k per run below 1 (three runs, six questions)",
                                       "M": below_floor(M, mw.D), **{m: below_floor(m, w5s.D) for m in PAN}}

    # P_S0
    rec_M = S.recognition_codes(mw.D, M, "S0")
    def c_bin(codes):
        return None if not codes else int(sum(codes) / len(codes) > 0.5)
    CM = {k: c_bin(rec_M.get(k)) for k in keys}
    rec_p = {m: S.recognition_codes(w5s.D, m, "S0") for m in PAN}
    CP = {}
    for k in keys:
        b = [c_bin(rec_p[m].get(k)) for m in PAN]
        b = [x for x in b if x is not None]
        CP[k] = (sum(b) / len(b)) if b else None
    P_M = {k: (100.0 * (CM[k] + 2 * pi_M[k]) / 3.0 if CM[k] is not None else None) for k in keys}
    P_N = {k: (100.0 * (CP[k] + 2 * pi_N3[k]) / 3.0 if CP[k] is not None else None) for k in keys}
    def mean_of(d, s=None):
        v = [d[k] for k in keys if d[k] is not None and (s is None or k[0] == s)]
        return {"n": len(v), "mean": float(np.mean(v)) if v else None, "median": float(np.median(v)) if v else None}
    both = [k for k in keys if P_M[k] is not None and P_N[k] is not None]
    out["P_S0"] = {"definition": "P = 100 (C_P + 2 pi_hat)/3; M: C_P in {0,1}; panel: C_P = share of the three models coding the brand recognised",
                   "M_by_substrate": {s: mean_of(P_M, s) for s in subs}, "M_all": mean_of(P_M),
                   "panel_by_substrate": {s: mean_of(P_N, s) for s in subs}, "panel_all": mean_of(P_N),
                   "recognised_by_M": int(sum(1 for k in keys if CM[k] == 1)), "units_without_M_recognition_code": int(sum(1 for k in keys if CM[k] is None)),
                   "pearson_P_M_vs_P_panel": float(np.corrcoef([P_M[k] for k in both], [P_N[k] for k in both])[0, 1]),
                   "by_brand": [{"substrate": k[0], "brand": disp(k), "P_M": P_M[k], "P_panel": P_N[k]} for k in keys]}

    # item 3 (section 2.7): recognition share per model by substrate (Phase A; a code is 1 when more than half of the model's
    # Phase A answers for the brand code the brand recognised); M's non-recognised units are named
    def rec_share(cmap):
        o = {}
        for s in subs:
            v = [cmap[k] for k in keys if k[0] == s and cmap[k] is not None]
            o[s] = {"n": len(v), "recognised": int(sum(v)), "share": float(np.mean(v)) if v else None}
        v = [cmap[k] for k in keys if cmap[k] is not None]
        o["all"] = {"n": len(v), "recognised": int(sum(v)), "share": float(np.mean(v)) if v else None}
        return o
    out["item3_recognition_share_by_model_and_substrate"] = {
        "definition": "share of a substrate's brands that the model's Phase A answers code recognised (S-Q coding)",
        "M": rec_share(CM), "panel_models": {m: rec_share({k: c_bin(rec_p[m].get(k)) for k in keys}) for m in PAN},
        "M_not_recognised": [{"substrate": k[0], "brand": disp(k)} for k in keys if CM[k] == 0]}

    # item 5: answer form
    fb = collections.defaultdict(lambda: collections.Counter())
    for r in mw.B:
        if r["condition"] == "S0":
            fb[(r["substrate"], r["call_id"])]["n"] += int(r["mentioned"])
    reg_M = {s: [c["n"] for (ss, _), c in fb.items() if ss == s] for s in subs}
    def reg_stats(rows_by_sub):
        allv = [x for v in rows_by_sub.values() for x in v]
        return {"all": {"n_answers": len(allv), "mean": float(np.mean(allv)), "median": float(np.median(allv))},
                **{s: {"n_answers": len(v), "mean": float(np.mean(v)), "median": float(np.median(v))} for s, v in rows_by_sub.items() if v}}
    panel_reg = {}
    for m in PAN:
        pb = collections.defaultdict(int)
        for r in w5s.B:
            if r["model"] == m and r["condition"] == "S0":
                pb[(r["substrate"], r["call_id"])] += int(r["mentioned"])
        panel_reg[m] = reg_stats({s: [v for (ss, _), v in pb.items() if ss == s] for s in subs})
    d8 = CORE.descriptive_8(raw)
    def tok_sum(block):
        rs = [r for r in raw if r.get("block") == block]
        f = lambda key: sum(int(r.get(key) or 0) for r in rs)   # noqa: E731
        return {"lines": len(rs), "input_tokens": f("input_tokens"), "cached_tokens": f("cached_tokens"), "output_tokens": f("output_tokens"),
                "thinking_tokens": f("thinking_tokens"), "usd": round(sum(float(r["cost_usd"]) for r in rs if isinstance(r.get("cost_usd"), (int, float))), 6)}
    out["item5_answer_form"] = {
        "registry_brands_per_phase_b_answer_M": reg_stats(reg_M), "registry_brands_per_phase_b_answer_panel": panel_reg,
        "words_and_tokens_per_block": {k: v for k, v in d8["form"].items() if "/M" in k or "/C" in k},
        "finish_reasons_per_block": {b: dict(v["finish"]) for b, v in blocks.items()},
        "refusal_field_nonempty_per_block": {b: v["refusal_field"] for b, v in blocks.items()},
        "unanswered_calls": designed - len(ans), "errors_on_final_lines": int(sum(1 for r in fin.values() if r.get("error"))),
        "reasoning_tokens_per_call_by_block": {b: ({"mean": float(np.mean([int(r.get("thinking_tokens") or 0) for r in fin.values() if r["block"] == b])),
                                                    "median": float(np.median([int(r.get("thinking_tokens") or 0) for r in fin.values() if r["block"] == b]))})
                                               for b in CFG.BLOCK_ORDER}}
    # item 8: cost
    out["item8_cost_per_block"] = {b: tok_sum(b) for b in CFG.BLOCK_ORDER}
    out["item8_cost_total"] = {"usd_all_raw_lines": d8["spend_total_usd"], "raw_lines": d8["raw_lines"], "calls": d8["calls"],
                               "note": "recorded cost_usd of every raw line; the v0.23 recognition judge (24 calls) is not in the raw file"}

    # ---- Part 2: U_P by category and condition (section 5.6 asks for per-category breakdowns) ----------------------------
    coded = CORE.read_jsonl(str(V64 / "data/coded/v64_choices_coded.jsonl"))
    pred = CORE.read_predictors(str(V64 / "data/coded/v64_predictors.csv"))
    cfg = CORE.make_cfg(pred, [M])
    uP = CORE.utable(cfg, "P")
    okc = [r for r in coded if r["code"] == "VALID" and r["category"] in cfg["cats"] and r["unit"] in cfg["live"][r["category"]]
           and not CORE.samsung_group(r)]
    byc = {}
    for cond in ("LIST", "OPEN"):
        allv = [uP[r["category"]][r["unit"]] for r in okc if r["condition"] == cond and r["unit"] in uP[r["category"]]]
        byc[cond] = {"all": {"n": len(allv), "U": float(np.mean(allv))}}
        for c in cfg["cats"]:
            v = [uP[c][r["unit"]] for r in okc if r["condition"] == cond and r["category"] == c and r["unit"] in uP[c]]
            byc[cond][c] = {"n": len(v), "U": float(np.mean(v)) if v else None}
    h1 = json.load(open(V64 / "v64_verdicts.json", encoding="utf-8"))["S-Q"]["part2"]["tests"]["H1"]["U"]
    assert abs(byc["LIST"]["all"]["U"] - h1) < 1e-12, "the point estimate must reproduce the scored H1 U"
    out["part2_U_P_by_category_and_condition"] = {"definition": "mean within-category percentile u_P of the valid choices (point estimates only; no test, no interval)",
                                                  "reproduces_scored_H1_U": True, **byc}

    # ---- section 2.4: rho_pw(P, c) over the live units (c = share of a unit's category LIST choices), and section 2.2:
    # the panel's pairwise rho_pw at t5 (S-Q coding) -------------------------------------------------------------------
    px, cy, nunits, ncho = [], [], 0, 0
    for c in cfg["cats"]:
        units = [u for u in cfg["live"][c] if u in uP[c]]
        counts = collections.Counter(r["unit"] for r in okc if r["condition"] == "LIST" and r["category"] == c)
        tot = sum(counts[u] for u in units)
        n = len(units)
        rp = rankdata(np.array([uP[c][u] for u in units], float)) - (n + 1) / 2.0
        rc = rankdata(np.array([counts[u] / tot for u in units], float)) - (n + 1) / 2.0
        px += list(rp)
        cy += list(rc)
        nunits += n
        ncho += tot
    out["section_2_4_rho_pw_P_vs_list_choice_share"] = {
        "definition": "Pearson correlation of within-category average ranks (centred on each category's mean rank) of Muse Spark's own P and of the unit's share of the category's LIST choices, pooled over categories; descriptive, no test",
        "rho_pw": float(np.corrcoef(px, cy)[0, 1]), "n_units": nunits, "n_list_choices": ncho}
    scfg = S.Cfg(10, 10)
    pw_rho = {}
    for i, a in enumerate(PAN):
        for b in PAN[i + 1:]:
            r_ = S.presence_test(S.pi_hat(w5s.D, [a], "S0"), S.pi_hat(w5s.D, [b], "S0"), 1, scfg, with_p=False).get("rho")
            pw_rho[f"{a} vs {b}"] = float(r_)
    out["section_2_2_panel_pairwise_rho_pw"] = {
        "definition": "rho_pw of pi_hat (S0, three runs) between each pair of the panel's three models at t5, S-Q coding (the quantity whose range section 2.5 quotes as already above 0.70)",
        "pairs": pw_rho, "min": min(pw_rho.values()), "max": max(pw_rho.values())}

    # ---- manipulation checks that score_v0_64.py does not write (section 2.6): MC_Design, MC_KeyHygiene, launch model-list check
    design = {}
    for r in fin.values():
        if r.get("part") == "choice" and r.get("condition") == "LIST":
            design.setdefault((r["category"], r["square"]), []).append(r["order"])
    ok_design = True
    for (cat, sq), orders in design.items():
        L = len(orders[0])
        ok_design &= (len(orders) == L and all(len(set(o)) == L for o in orders)
                      and all(len({o[p] for o in orders}) == L for p in range(L)))
    kh = [json.loads(l) for l in open(V64 / "data/v64_keyhygiene.jsonl", encoding="utf-8") if l.strip()]
    ev = [json.loads(l) for l in open(V64 / "data/v64_events.jsonl", encoding="utf-8") if l.strip()]
    out["manipulation_checks_extra"] = {
        "MC_Design_every_live_unit_once_at_every_position_in_each_square": bool(ok_design),
        "MC_Design_category_square_cells": {f"{c}/square{s}": len(o) for (c, s), o in sorted(design.items())},
        "MC_KeyHygiene": {"checks": len(kh), "passed": int(sum(1 for k in kh if k.get("result") == "pass"))},
        "events_in_v64_events_jsonl": [e.get("event") for e in ev]}

    # ---- precision of U_P, from the pre-registered power note --------------------------------------------------------
    pw = json.load(open(V64 / "prereg/power_onechooser_out_v0_64.json", encoding="utf-8"))
    ver = json.load(open(V64 / "v64_verdicts.json", encoding="utf-8"))
    conc = ver["S-Q"]["part2"]["descriptives"]["7_concentration"]
    top3 = [v["top3_share"] for k, v in conc.items() if k.startswith("LIST/")]
    rows = {k: {f: v[f] for f in ("mean_U", "sd_U", "mean_top3_share", "P_CONFIRMED")} for k, v in pw.items()
            if "target=0.75" in k or "target=0.8 " in k}
    out["precision_of_U_P"] = {
        "source": "osf/v64/prereg/power_onechooser_out_v0_64.json (the pre-registered power note; simulated, 400 studies per row, N = 180)",
        "observed_U_P": ver["S-Q"]["part2"]["tests"]["H1"]["U"], "observed_LIST_top3_share_mean_over_categories": float(np.mean(top3)),
        "rows_at_true_U_0.75_and_0.80": rows,
        "reading": "sd_U is the simulated standard deviation of the observed U_P; the bootstrap interval over calls holds the brands fixed and is not the precision of U_P against the bar"}

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    print(f"wrote {OUT}")
    print("MC_Complete", out["MC_Complete"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
