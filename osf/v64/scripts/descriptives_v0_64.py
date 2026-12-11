#!/usr/bin/env python3
"""
descriptives_v0_64.py -- AIAS(TM) v0.64 "Muse Spark": the post-scoring descriptives that the locked pre-registration
(PRE_REGISTRATION_v0_64.md r3, section 5.2) assigns to "a separate script written to these definitions and deposited with
its output; no verdict depends on them".

Computed here (definitions of the pre-registration win over any comment below):
  - MC_Complete (section 2.6): share of the 454 calls ending with non-empty answer text after the retry policy (bar 98%).
  - Served model ids per block (section 4.3, 5.2) and the calls excluded at collection as served-id mismatches
    (from the raw records' status/served_resends and acquire_v0_64.py's event journal v64_events.jsonl).
  - Section 2.7 item 1: Delta_b = u_M(b) - u_N3(b), within-category percentiles of pi_hat (average ranks for ties;
    v0.46's percentile u = (avg rank - 0.5) / n, score_core_v0_64.percentiles); "rarely" = mean mentions per model-run
    below 1 (pi_hat * 6 < 1). Ten largest positive Delta among brands the panel rarely names; ten largest negative Delta
    among brands M rarely names; with category; declared-group brands flagged (Denon, section 5.5).
  - Item 2: per-substrate pi_hat for M (no phi, no partition counts).
  - Item 4: share of brands below the recall floor (mean k per run < 1) for M and each panel model.
  - Item 5: words per answer; registry brands named per Phase B answer; finish reasons; refusals and non-answers;
    reasoning tokens per call.
  - Item 8: input, output, reasoning tokens and spend per block, from recorded usage (usage_parts; budget_v0_64 prices).
  - P_S0 = 100 (C_P + 2 pi_hat) / 3 for M (section 2.2, "Reported alongside"; v0.45's presence_P with one model) and the
    panel's P from v0.45 (v45_unit_table.csv and sensitivity/out/v45_unit_table_SQ.csv at tag v0.45-scored).
Items 3, 6 and 7 are in score_v0_64.py's output (osf/v64/v64_verdicts.json) and are not recomputed here.

Primary coding is S-Q (osf/v64/data/coded, panel S-Q t5 tables at tag v0.45-scored); S-Q0 (osf/v64/data/coded/q0 against
v0.45's locked primary tables) is given beside it. The panel is read from git objects through score_v0_64.load_panel.
Makes no model or API call. Writes osf/v64/descriptives/descriptives_v0_64.json and .md; refuses if they exist.
"""
import argparse
import collections
import json
import statistics
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

NAN = float("nan")
FLOOR_F = 6                                    # questions per category per run (v0.42 score_v0_42.F); pi_hat * 6 = mean k per run
DECLARED_GROUP = {("v0.19", "Denon")}          # section 5.5: "Denon, the registries' one unit of the declared group"
CATEGORY = {"v0.19": "audiophile headphones", "v0.20": "skincare", "v0.21": "cosmetics", "v0.22": "automotive",
            "v0.23": "premium spirits"}
REFUSAL_REASONS = ("refusal", "safety", "content_filter")   # v0.45 answer_form's list


# ------------------------------------------------------------------------------------------------ pure helpers (tested)
def _finite(x):
    return x is not None and x == x and x not in (float("inf"), float("-inf"))


def percentiles_by_substrate(pi):
    """{(sub, brand): u} with u = (average rank - 0.5) / n within substrate (v0.46's percentile); non-finite pi left out."""
    from scipy.stats import rankdata
    by = collections.defaultdict(list)
    for (s, b), v in pi.items():
        if _finite(v):
            by[s].append((b, v))
    out = {}
    for s, items in by.items():
        r = rankdata([v for _b, v in items])
        for (b, _v), ri in zip(items, r):
            out[(s, b)] = (ri - 0.5) / len(items)
    return out


def below_floor(pi_value, f=FLOOR_F):
    """Mean mentions per (model-)run below 1: pi_hat * 6 < 1. A 1e-9 tolerance keeps a brand with mean exactly 1
    (e.g. 3/18 * 6, 9/54 * 6, which floating point can put a hair under 1) out of the floor."""
    return _finite(pi_value) and pi_value * f < 1 - 1e-9


def floor_share(pi):
    """Share of brands (finite pi_hat) below the recall floor; -> (share, n_below, n)."""
    vals = [v for v in pi.values() if _finite(v)]
    n_below = sum(1 for v in vals if below_floor(v))
    return (n_below / len(vals) if vals else NAN), n_below, len(vals)


def delta_lists(pi_m, pi_panel, top=10, names=None, flagged=frozenset()):
    """Section 2.7 item 1. Delta_b = u_M(b) - u_N3(b). positive: the `top` largest Delta > 0 among brands the panel rarely
    names (panel pi * 6 < 1); negative: the `top` most negative Delta < 0 among brands M rarely names (M pi * 6 < 1).
    Order: Delta (descending / ascending), then substrate, then brand. Ties straddling the cut are counted."""
    names = names or {}
    um, up = percentiles_by_substrate(pi_m), percentiles_by_substrate(pi_panel)
    rows = []
    for k in pi_m:
        if k in um and k in up:
            rows.append({"substrate": k[0], "category": CATEGORY.get(k[0], k[0]), "unit": k[1],
                         "brand": names.get(k, k[1]), "pi_M": pi_m[k], "pi_N3": pi_panel[k],
                         "mean_k_per_run_M": pi_m[k] * FLOOR_F, "mean_k_per_model_run_N3": pi_panel[k] * FLOOR_F,
                         "u_M": um[k], "u_N3": up[k], "delta": um[k] - up[k],
                         "declared_group": k in flagged})

    def pick(pool, sign):
        n_rare = len(pool)
        pool = [r for r in pool if (r["delta"] > 0 if sign > 0 else r["delta"] < 0)]
        pool.sort(key=lambda r: (-sign * r["delta"], r["substrate"], r["brand"]))
        sel = pool[:top]
        ties = 0
        if len(pool) > top:
            cut = sel[-1]["delta"]
            ties = sum(1 for r in pool[top:] if abs(r["delta"] - cut) < 1e-12)
        return sel, {"rarely_named": n_rare, "eligible_with_sign": len(pool), "listed": len(sel), "further_ties_at_cut": ties}

    pos, pos_meta = pick([r for r in rows if below_floor(r["pi_N3"])], +1)
    neg, neg_meta = pick([r for r in rows if below_floor(r["pi_M"])], -1)
    return {"positive_panel_rarely_names": pos, "positive_meta": pos_meta,
            "negative_M_rarely_names": neg, "negative_meta": neg_meta, "all": rows}


def _num_stats(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return None
    return {"n": len(xs), "mean": statistics.mean(xs), "median": statistics.median(xs), "min": min(xs), "max": max(xs),
            "sum": sum(xs)}


def _refused(r):
    fr = str(r.get("finish_reason") or "").lower()
    msg_ref = None
    try:
        msg_ref = r["response_body"]["choices"][0]["message"].get("refusal")
    except (KeyError, IndexError, TypeError, AttributeError):
        pass
    return any(x in fr for x in REFUSAL_REASONS) or bool(r.get("refusal")) or bool(msg_ref)


def _answered(r):
    return r.get("status") == "ok" and bool((r.get("text") or "").strip())


# ------------------------------------------------------------------------------------------------ collection records
def mc_complete(raw, expected=454, bar=0.98):
    final = {}
    for r in raw:
        final[r["call_id"]] = r                       # one line per call in v64_raw.jsonl; the last line wins if not
    n_ans = sum(1 for r in final.values() if _answered(r))
    by_block = collections.Counter(r.get("block") for r in final.values())
    ans_block = collections.Counter(r.get("block") for r in final.values() if _answered(r))
    return {"definition": "share of the 454 calls ending with non-empty answer text after the retry policy (section 2.6)",
            "calls_expected": expected, "raw_lines": len(raw), "distinct_calls": len(final), "answered_nonempty": n_ans,
            "value": n_ans / expected, "bar": bar, "pass": n_ans / expected >= bar,
            "status_counts": dict(collections.Counter(r.get("status") for r in final.values())),
            "calls_per_block": dict(by_block), "answered_per_block": dict(ans_block)}


def served_ids(raw, events):
    per = collections.defaultdict(lambda: {"served_model": collections.Counter(), "response_body_model": collections.Counter()})
    for r in raw:
        b = r.get("block")
        per[b]["served_model"][str(r.get("served_model"))] += 1
        per[b]["response_body_model"][str((r.get("response_body") or {}).get("model"))] += 1
    excl = [{"call_id": r["call_id"], "block": r.get("block"), "served": r.get("served_model")}
            for r in raw if r.get("status") == "served_mismatch" or r.get("served_mismatch")]
    resent = [{"call_id": r["call_id"], "block": r.get("block"), "served_resends": r.get("served_resends")}
              for r in raw if (r.get("served_resends") or 0) > 0]
    ev = [e for e in events if str(e.get("event", "")).startswith("served_mismatch")]
    return {"per_block": {b: {k: dict(v) for k, v in d.items()} for b, d in per.items()},
            "excluded_at_collection_served_mismatch": excl, "calls_with_served_resend": resent,
            "served_mismatch_events_in_journal": ev, "events_in_journal": dict(collections.Counter(e.get("event") for e in events))}


def answer_form(raw, B_by_mode, A_rows):
    """Item 5, per block (Part 1 blocks M1-M4 are the pre-registered ones; Part 2 blocks are added for completeness)."""
    named = {mode: collections.Counter() for mode in B_by_mode}
    for mode, rows in B_by_mode.items():
        for r in rows:
            named[mode][r["call_id"]] += int(r["mentioned"])
    labels = {r["call_id"]: (r["substrate"], r.get("label")) for r in A_rows}
    out = {}
    for blk in sorted({r.get("block") for r in raw}, key=lambda b: ("MC".index(b[0]), b)):
        rs = [r for r in raw if r.get("block") == blk]
        ans = [r for r in rs if _answered(r)]
        d = {"calls": len(rs), "answered_nonempty": len(ans),
             "words_per_answer": _num_stats([len((r.get("text") or "").split()) for r in ans]),
             "finish_reasons": dict(collections.Counter(str(r.get("finish_reason")) for r in rs)),
             "refusals": sum(1 for r in rs if _refused(r)),
             "non_answers_empty_or_failed": len(rs) - len(ans),
             "reasoning_tokens_per_call": _num_stats([r.get("thinking_tokens") for r in rs]),
             "output_tokens_per_call": _num_stats([r.get("output_tokens") for r in rs])}
        if blk in ("M1", "M2", "M3"):
            for mode in B_by_mode:
                d[f"registry_brands_named_per_answer_{mode}"] = _num_stats([named[mode].get(r["call_id"], 0) for r in ans])
        if blk == "M4":
            lab = [labels.get(r["call_id"]) for r in ans]
            d["phase_a_label_counts"] = dict(collections.Counter(f"{s}:{l}" if s == "v0.23" else str(l) for s, l in
                                                                 [x or ("?", None) for x in lab]))
            d["phase_a_non_answers_v19_v22"] = sum(1 for x in lab if x and x[0] != "v0.23" and x[1] not in ("yes", "no"))
            d["phase_a_v23_not_R1_R3"] = sum(1 for x in lab if x and x[0] == "v0.23" and x[1] not in ("R1", "R2", "R3"))
            d["phase_a_uncoded"] = sum(1 for x in lab if x is None)
        out[blk] = d
    return out


def usage_by_block(raw, record_cost):
    out, tot = {}, collections.Counter()
    for blk in sorted({r.get("block") for r in raw}, key=lambda b: ("MC".index(b[0]), b)):
        c = collections.Counter()
        for r in raw:
            if r.get("block") != blk:
                continue
            c["calls"] += 1
            parts = r.get("usage_parts") or []
            c["billed_requests"] += len(parts)
            for p in parts:
                c["input_tokens"] += p.get("input_tokens") or 0
                c["cached_input_tokens"] += p.get("cached_tokens") or 0
                c["output_tokens_incl_reasoning"] += p.get("output_tokens") or 0
                c["reasoning_tokens"] += p.get("reasoning_tokens") or 0
            c["spend_usd_recomputed"] += record_cost(r)
            c["spend_usd_recorded_cost_field"] += r.get("cost_usd") or 0.0
        out[blk] = dict(c)
        tot.update(c)
    out["TOTAL"] = dict(tot)
    return out


# ------------------------------------------------------------------------------------------------ Part 1 from coded tables
def _csv_from_git(repo, ref, path):
    import csv
    import hashlib
    import io
    import subprocess
    p = subprocess.run(["git", "-C", str(repo), "show", f"{ref}:{path}"], capture_output=True, timeout=120, check=True)
    rows = list(csv.DictReader(io.StringIO(p.stdout.decode("utf-8"))))
    return rows, hashlib.sha256(p.stdout).hexdigest()


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def part1_mode(SC, mw, w5, names, pred_csv, panel_P_rows):
    S, S45 = SC.S, SC.S45
    M, PAN = mw.model, list(S.MODELS)
    pi_m = S.pi_hat(mw.D, [M], "S0")
    pi_n3 = S.pi_hat(w5.D, PAN, "S0")
    pi_each = {m: S.pi_hat(w5.D, [m], "S0") for m in PAN}
    dl = delta_lists(pi_m, pi_n3, names=names, flagged=DECLARED_GROUP)
    per_sub = collections.OrderedDict()
    for (s, b), v in pi_m.items():
        per_sub.setdefault(s, {"category": CATEGORY[s], "brands": collections.OrderedDict()})["brands"][names.get((s, b), b)] = v
    for s, d in per_sub.items():
        vals = [v for v in d["brands"].values() if _finite(v)]
        d["n_brands"], d["mean_pi_hat"] = len(vals), (statistics.mean(vals) if vals else None)
        d["brands_named_at_least_once"] = sum(1 for v in vals if v > 0)
        d["answered_phase_b_calls"] = sum(mw.D.n("S0", M, r, s) for r in SC.RUNS)
        d["registry_mentions"] = sum(mw.D.kk("S0", M, r, s, b) for r in SC.RUNS for (ss, b) in mw.D.brands if ss == s)
    floor = {M: floor_share(pi_m)}
    floor.update({m: floor_share(pi_each[m]) for m in PAN})
    floor["N3_pooled (not pre-registered; mean k per model-run)"] = floor_share(pi_n3)
    floor = {m: {"share": v[0], "below": v[1], "n": v[2]} for m, v in floor.items()}
    floor_by_sub = {m: {s: floor_share({k: v for k, v in pi.items() if k[0] == s})[0] for s in CATEGORY}
                    for m, pi in [(M, pi_m)] + [(m, pi_each[m]) for m in PAN]}
    # P_S0 for M (v0.45 presence_P with one model: C_P in {0,1}) and the panel's P (v0.45's unit table; recomputed check)
    P_m = S45.presence_P(mw, [M])
    P_pan_recomputed = S45.presence_P(w5, PAN)
    P_pan_v45 = {(r["substrate"], r["brand"]): _f(r.get("P_t5_S0")) for r in panel_P_rows}
    diff_pan = [abs(P_pan_recomputed[k] - P_pan_v45[k]) for k in P_pan_v45
                if P_pan_v45[k] is not None and P_pan_recomputed.get(k) is not None]
    pred = {(r["substrate"], r["unit_key"]): _f(r["P"]) for r in pred_csv}
    diff_pred = [abs(P_m[k] - v) for k, v in pred.items() if v is not None and P_m.get(k) is not None]
    P_table = [{"substrate": s, "category": CATEGORY[s], "unit": b, "brand": names.get((s, b), b),
                "P_S0_M": P_m.get((s, b)), "pi_M": pi_m[(s, b)], "P_t5_S0_panel_v45": P_pan_v45.get((s, b)),
                "declared_group": (s, b) in DECLARED_GROUP} for (s, b) in mw.D.brands]
    Pm_vals = [r["P_S0_M"] for r in P_table if r["P_S0_M"] is not None]
    Pp_vals = [r["P_t5_S0_panel_v45"] for r in P_table if r["P_t5_S0_panel_v45"] is not None]
    return {"delta_b": {k: v for k, v in dl.items() if k != "all"}, "delta_b_all_units": dl["all"],
            "pi_hat_M_by_substrate": per_sub, "floor_share": floor, "floor_share_by_substrate": floor_by_sub,
            "P_S0": {"M_mean": statistics.mean(Pm_vals) if Pm_vals else None, "panel_v45_mean": statistics.mean(Pp_vals) if Pp_vals else None,
                     "M_units_with_P": len(Pm_vals), "panel_units_with_P": len(Pp_vals),
                     "check_panel_P_recomputed_vs_v45_table_max_abs_diff": max(diff_pan) if diff_pan else None,
                     "check_M_P_vs_v64_predictors_csv_max_abs_diff": max(diff_pred) if diff_pred else None,
                     "check_M_P_vs_v64_predictors_units": len(diff_pred), "table": P_table}}


def unit_names(pred_rows):
    return {(r["substrate"], r["unit_key"]): r["brand"] for r in pred_rows}


# ------------------------------------------------------------------------------------------------ main
def compute(v64_dir):
    import csv
    import hashlib
    import score_v0_64 as SC          # imports v0.42's coder and scorer and v0.45's scorer unchanged
    import budget_v0_64 as BG
    v64_dir = Path(v64_dir)
    data = v64_dir / "data"
    raw = [json.loads(l) for l in open(data / "v64_raw.jsonl", encoding="utf-8") if l.strip()]
    events = [json.loads(l) for l in open(data / "v64_events.jsonl", encoding="utf-8") if l.strip()]
    pred_sq = list(csv.DictReader(open(data / "coded/v64_predictors.csv", newline="", encoding="utf-8")))
    pred_q0 = list(csv.DictReader(open(data / "coded/q0/v64_predictors.csv", newline="", encoding="utf-8")))
    names = unit_names(pred_sq)
    brands = SC.S45.brands_list()
    out = {"phase": "v0.64", "script": "osf/v64/scripts/descriptives_v0_64.py",
           "prereg": "osf/v64/prereg/PRE_REGISTRATION_v0_64.md (r3, tag v0.64-prereg-r3), sections 2.6, 2.7, 5.2",
           "no_verdict_depends_on_these": True,
           "inputs_sha256": {p: hashlib.sha256((v64_dir / p).read_bytes()).hexdigest()
                             for p in ("data/v64_raw.jsonl", "data/v64_events.jsonl", "data/coded/v64_predictors.csv",
                                       "data/coded/q0/v64_predictors.csv", "v64_verdicts.json")}}
    out["MC_Complete"] = mc_complete(raw)
    out["served_ids"] = served_ids(raw, events)
    out["item8_usage_and_spend_by_block"] = usage_by_block(raw, BG.record_cost)
    out["item8_prices_usd_per_million"] = dict(BG.CFG.PRICE_USD_PER_M)
    with tempfile.TemporaryDirectory() as tmp:
        w5s, w5p, pin = SC.load_panel(tmp)
        out["panel_pins"] = pin
        mw, mw0 = SC.MuseWave(raw, data / "coded", brands), SC.MuseWave(raw, data / "coded/q0", brands)
        out["M_model"], out["M_excluded_served_mismatch_in_scoring"] = mw.model, sorted(mw.excl)
        out["answered_phase_b"], out["answered_phase_a"] = mw.answered_B, mw.answered_A
        out["item5_answer_form"] = answer_form(raw, {"S-Q": mw.B, "S-Q0": mw0.B}, mw.A)
        pP_sq, sha_sq = _csv_from_git(SC.REPO, "v0.45-scored", "osf/v45/sensitivity/out/v45_unit_table_SQ.csv")
        pP_q0, sha_q0 = _csv_from_git(SC.REPO, "v0.45-scored", "osf/v45/v45_unit_table.csv")
        out["panel_P_sources"] = {"S-Q": {"ref": "v0.45-scored", "path": "osf/v45/sensitivity/out/v45_unit_table_SQ.csv", "sha256": sha_sq},
                                  "S-Q0": {"ref": "v0.45-scored", "path": "osf/v45/v45_unit_table.csv", "sha256": sha_q0}}
        out["S-Q"] = part1_mode(SC, mw, w5s, names, pred_sq, pP_sq)
        out["S-Q0"] = part1_mode(SC, mw0, w5p, names, pred_q0, pP_q0)
    v = json.load(open(v64_dir / "v64_verdicts.json", encoding="utf-8"))
    out["cross_reference_v64_verdicts"] = {
        "excluded_served_mismatch": v.get("excluded_served_mismatch"),
        "answers_with_U2018_U2019_per_block": v.get("answers_with_U2018_U2019_per_block"),
        "mc_truncation": v.get("mc_truncation"),
        "note": "items 3, 6, 7 of section 2.7 are in v64_verdicts.json (S-Q.part1.H_Muse_KnownNotNamed, S-Q.part2, "
                "S-Q.part1.H_Muse_Order_Agreement rel1/rel3) and are not recomputed here"}
    return out


def _r(x, n=4):
    return "" if x is None else (f"{x:.{n}f}" if isinstance(x, float) else str(x))


def markdown(o):
    L = ["# v0.64 Muse Spark: post-scoring descriptives (no verdict depends on these)", "",
         "Written by `osf/v64/scripts/descriptives_v0_64.py` to the definitions of PRE_REGISTRATION_v0_64.md r3 "
         "(sections 2.6, 2.7 items 1, 2, 4, 5, 8; 5.2). Primary coding S-Q; S-Q0 beside it. Full values in descriptives_v0_64.json.", ""]
    mc = o["MC_Complete"]
    L += [f"**MC_Complete:** {mc['answered_nonempty']}/{mc['calls_expected']} = {_r(mc['value'])} (bar {mc['bar']}; "
          f"{'pass' if mc['pass'] else 'FAIL'}). Served-id mismatches excluded at collection: "
          f"{len(o['served_ids']['excluded_at_collection_served_mismatch'])}; calls with a served-id re-send: "
          f"{len(o['served_ids']['calls_with_served_resend'])}.", "",
          "| Block | Calls | Served ids | Finish reasons | Input tok | Output tok (incl. reasoning) | Reasoning tok | Spend US$ |",
          "|---|---|---|---|---|---|---|---|"]
    U, AF, SV = o["item8_usage_and_spend_by_block"], o["item5_answer_form"], o["served_ids"]["per_block"]
    for b, u in U.items():
        sv = "; ".join(f"{k} ({n})" for k, n in SV.get(b, {}).get("served_model", {}).items()) if b != "TOTAL" else ""
        fr = "; ".join(f"{k} ({n})" for k, n in AF.get(b, {}).get("finish_reasons", {}).items()) if b != "TOTAL" else ""
        L.append(f"| {b} | {u['calls']} | {sv} | {fr} | {u['input_tokens']} | {u['output_tokens_incl_reasoning']} | "
                 f"{u['reasoning_tokens']} | {_r(u['spend_usd_recomputed'], 6)} |")
    L += ["", "| Block | Words per answer (mean / median) | Reasoning tok per call (mean / median / max) | Refusals | Brands named per Phase B answer S-Q (S-Q0) |",
          "|---|---|---|---|---|"]
    for b, d in AF.items():
        w, rt = d["words_per_answer"] or {}, d["reasoning_tokens_per_call"] or {}
        nb = ""
        if "registry_brands_named_per_answer_S-Q" in d:
            nb = f"{_r(d['registry_brands_named_per_answer_S-Q']['mean'], 3)} ({_r(d['registry_brands_named_per_answer_S-Q0']['mean'], 3)})"
        L.append(f"| {b} | {_r(w.get('mean'), 1)} / {_r(w.get('median'), 1)} | {_r(rt.get('mean'), 1)} / {_r(rt.get('median'), 1)} / "
                 f"{rt.get('max')} | {d['refusals']} | {nb} |")
    for mode in ("S-Q", "S-Q0"):
        m = o[mode]
        L += ["", f"## {mode}", "", "**Floor share** (share of the 112 brands with mean k per run < 1):", "",
              "| Model | Share | Below / n |", "|---|---|---|"]
        for k, v in m["floor_share"].items():
            L.append(f"| {k} | {_r(v['share'])} | {v['below']} / {v['n']} |")
        L += ["", "**Per-substrate pi_hat for M** (summary; per-brand values in the JSON):", "",
              "| Substrate | Category | Answered Phase B calls | Registry mentions | Mean pi_hat | Brands named at least once / n |",
              "|---|---|---|---|---|---|"]
        for s, d in m["pi_hat_M_by_substrate"].items():
            L.append(f"| {s} | {d['category']} | {d['answered_phase_b_calls']} | {d['registry_mentions']} | {_r(d['mean_pi_hat'])} | "
                     f"{d['brands_named_at_least_once']} / {d['n_brands']} |")
        for key, title in (("positive_panel_rarely_names", "largest positive Delta_b among brands the panel rarely names"),
                           ("negative_M_rarely_names", "largest negative Delta_b among brands M rarely names")):
            meta = m["delta_b"][key.split("_")[0] + "_meta"]
            L += ["", f"**{title}** (rarely named: {meta['rarely_named']}; with that sign: {meta['eligible_with_sign']}; "
                  f"further ties at the cut: {meta['further_ties_at_cut']}):", "",
                  "| # | Brand | Category | Delta | u_M | u_N3 | pi_M | pi_N3 | Declared group |", "|---|---|---|---|---|---|---|---|---|"]
            for i, r in enumerate(m["delta_b"][key], 1):
                L.append(f"| {i} | {r['brand']} | {r['category']} | {_r(r['delta'])} | {_r(r['u_M'])} | {_r(r['u_N3'])} | "
                         f"{_r(r['pi_M'])} | {_r(r['pi_N3'])} | {'FLAG' if r['declared_group'] else ''} |")
        P = m["P_S0"]
        L += ["", f"**P_S0:** mean over {P['M_units_with_P']} units, M {_r(P['M_mean'], 2)}; panel (v0.45 P_t5_S0) "
              f"{_r(P['panel_v45_mean'], 2)} over {P['panel_units_with_P']} units. Checks: panel P recomputed vs v0.45 table, "
              f"max |diff| {_r(P['check_panel_P_recomputed_vs_v45_table_max_abs_diff'], 12)}; M's P vs v64_predictors.csv "
              f"({P['check_M_P_vs_v64_predictors_units']} units), max |diff| {_r(P['check_M_P_vs_v64_predictors_csv_max_abs_diff'], 12)}."]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description="AIAS v0.64 post-scoring descriptives (no verdicts)")
    ap.add_argument("--v64-dir", default=str(HERE.parent))
    ap.add_argument("--out-dir", default=str(HERE.parent / "descriptives"))
    a = ap.parse_args()
    od = Path(a.out_dir)
    js, md = od / "descriptives_v0_64.json", od / "descriptives_v0_64.md"
    if js.exists() or md.exists():
        print(f"[v64-desc] REFUSED: {js} or {md} exists", file=sys.stderr)
        return 3
    o = compute(a.v64_dir)
    od.mkdir(parents=True, exist_ok=True)
    js.write_text(json.dumps(o, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    md.write_text(markdown(o), encoding="utf-8")
    print(f"[v64-desc] wrote {js} and {md}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
