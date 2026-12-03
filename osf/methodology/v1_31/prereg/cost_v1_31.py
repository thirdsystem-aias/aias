#!/usr/bin/env python3
"""v1.31 (proposed) cost estimate, draft r0. Arithmetic only; no model call.

Inputs (pinned, read from git):
  * t4 raw records, osf/v42/data/t4_raw.jsonl at tag v0.42-acquisition-locked
    (git blob 26de00942a0bc4f27c3506f1d5f7be895cd6a4aa,
     SHA-256 f3109091f51af7899098d83a1d7b2080a26a06824caa5f6fc0486f3d6196d4bf).
    Only phase B, condition S0 rows are used, and only their token counts.
    No answer text is read.
  * Judge spend per window, copied from v1.21 section 12 (tag v1.21-prereg-r1), which quotes
    v1.15's recorded spend: US$7.514511 for 1,547 judged t4 S0 windows (J1 $5.83, J2 $1.68),
    1,644 windows built from 270 t4 S0 category answers (u0_v1_15.json).
Prices (US$ per 1M tokens, in / out): Claude Fable 5.2 standard 8/40 and GPT-6 Astra standard 10/50
and Gemini 4 Argon 4/20 as read on the vendors' pages 2026-12-03 (v1.26 section 6.1); batch prices
Fable 4/20 and GPT-6 Astra 5/25 from CLAUDE.md (Nov 10, 2026). All are re-read at the lock.
Rules (v1.26 section 6.1, from v0.45 section 4.5): central = mean recorded per-call usage at
today's prices x calls; high = 90th percentile of per-call cost x calls x 1.10 for re-sends.
Judge high = central windows x 1.25 (assumption, not measured: primed answers may name more
brands) x 1.10. Worst case per request = 200 input and 16,384 output tokens at list price.
Writes cost_v1_31.json beside this file. Run from the repository root (it calls git show).
"""
import hashlib, json, math, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TAG, PATH = "v0.42-acquisition-locked", "osf/v42/data/t4_raw.jsonl"
SHA = "f3109091f51af7899098d83a1d7b2080a26a06824caa5f6fc0486f3d6196d4bf"
MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]
PRICE = {  # (in, out) US$ per 1M tokens
    ("claude-fable-5-2", "batch"): (4.0, 20.0), ("claude-fable-5-2", "standard"): (8.0, 40.0),
    ("gpt-6-astra", "batch"): (5.0, 25.0), ("gpt-6-astra", "standard"): (10.0, 50.0),
    ("gemini-4-argon", "standard"): (4.0, 20.0)}
MODE_SETS = {  # call mode per model
    "t5_modes": {"claude-fable-5-2": "batch", "gpt-6-astra": "standard", "gemini-4-argon": "standard"},
    "astra_batch": {"claude-fable-5-2": "batch", "gpt-6-astra": "batch", "gemini-4-argon": "standard"}}
J1_SPEND, J2_SPEND, JUDGED, WINDOWS, ANSWERS = 5.83, 1.68, 1547, 1644, 270
J1_PER_WINDOW, J2_PER_WINDOW = J1_SPEND / JUDGED, J2_SPEND / JUDGED
WINDOWS_PER_ANSWER = WINDOWS / ANSWERS
J2_SAMPLE_SHARE = 0.20
T5_APOS_WINDOWS = 30  # planning figure: t4's S0 cells the locked coder missed (v0.42 erratum: 13 + 11 + 6)
RESEND, JUDGE_HIGH = 1.10, 1.25
# t4's own prices (Gemini 4 Argon was 2 / 10 through Nov 30, 2026; CLAUDE.md), used only to check that the
# recomputation reproduces t4's recorded cost_usd before today's prices are applied.
T4_PRICE = {"claude-fable-5-2": (4.0, 20.0), "gpt-6-astra": (10.0, 50.0), "gemini-4-argon": (2.0, 10.0)}


def load():
    raw = subprocess.run(["git", "show", f"{TAG}:{PATH}"], capture_output=True, check=True).stdout
    got = hashlib.sha256(raw).hexdigest()
    if got != SHA:
        sys.exit(f"REFUSED: {PATH} at {TAG} has SHA-256 {got}, expected {SHA}")
    rows = [json.loads(l) for l in raw.decode().splitlines() if l.strip()]
    return [r for r in rows if r["phase"] == "B" and r["condition"] == "S0"]


def per_call(rows, model, mode):
    pin, pout = PRICE[(model, mode)]
    return sorted(((r["input_tokens"] or 0) * pin + (r["output_tokens"] or 0) * pout) / 1e6
                  for r in rows if r["model_requested"] == model)


def p90(xs):
    return xs[max(0, math.ceil(0.9 * len(xs)) - 1)]


def design(rows, modes, arms, runs, questions=30, j2_share=J2_SAMPLE_SHARE):
    calls_per_model = arms * runs * questions
    out = {"arms": arms, "runs": runs, "calls": calls_per_model * len(MODELS), "models": {}}
    c_tot = h_tot = w_tot = 0.0
    for m in MODELS:
        pc = per_call(rows, m, modes[m])
        pin, pout = PRICE[(m, modes[m])]
        c, h = sum(pc) / len(pc) * calls_per_model, p90(pc) * calls_per_model * RESEND
        worst = (200 * pin + 16384 * pout) / 1e6 * calls_per_model
        out["models"][m] = {"mode": modes[m], "calls": calls_per_model, "records": len(pc),
                            "mean_per_call": round(sum(pc) / len(pc), 6), "p90_per_call": round(p90(pc), 6),
                            "central": round(c, 4), "high": round(h, 4), "worst_all_at_cap": round(worst, 2)}
        c_tot, h_tot, w_tot = c_tot + c, h_tot + h, w_tot + worst
    windows = out["calls"] * WINDOWS_PER_ANSWER + T5_APOS_WINDOWS
    j_c = windows * J1_PER_WINDOW + windows * j2_share * J2_PER_WINDOW
    j_h = j_c * JUDGE_HIGH * RESEND
    out.update({"answers_central": round(c_tot, 4), "answers_high": round(h_tot, 4),
                "answers_worst_all_at_cap": round(w_tot, 2), "windows_est": round(windows, 1),
                "judge_central": round(j_c, 4), "judge_high": round(j_h, 4),
                "total_central": round(c_tot + j_c, 2), "total_high": round(h_tot + j_h, 2)})
    return out


def t4_check(rows):
    out = {}
    for m in MODELS:
        pin, pout = T4_PRICE[m]
        rs = [r for r in rows if r["model_requested"] == m]
        rec = sum(r["cost_usd"] or 0 for r in rs)
        rcp = sum(((r["input_tokens"] or 0) * pin + (r["output_tokens"] or 0) * pout) / 1e6 for r in rs)
        worst = max(abs((r["cost_usd"] or 0) - ((r["input_tokens"] or 0) * pin + (r["output_tokens"] or 0) * pout) / 1e6) for r in rs)
        out[m] = {"records": len(rs), "recorded_sum": round(rec, 6), "recomputed_sum": round(rcp, 6),
                  "recorded_mean": round(rec / len(rs), 6), "max_abs_diff_per_call": worst}
    return out


def main():
    rows = load()
    chk = t4_check(rows)
    for m, v in chk.items():
        print(f"t4 check {m}: recorded {v['recorded_sum']:.6f} recomputed {v['recomputed_sum']:.6f} max diff/call {v['max_abs_diff_per_call']:.2e}")
    res = {"inputs": {"t4_raw": {"tag": TAG, "path": PATH, "sha256": SHA, "phase_b_s0_rows": len(rows)},
                      "j1_per_window": round(J1_PER_WINDOW, 7), "j2_per_window": round(J2_PER_WINDOW, 7),
                      "windows_per_answer": round(WINDOWS_PER_ANSWER, 4), "j2_sample_share": J2_SAMPLE_SHARE,
                      "t5_apostrophe_windows_planning": T5_APOS_WINDOWS,
                      "prices": {f"{k[0]}|{k[1]}": v for k, v in PRICE.items()}},
           "t4_price_reproduction": chk, "designs": {}}
    for ms in MODE_SETS:
        for arms, runs in [(3, 2), (3, 3), (2, 3)]:
            res["designs"][f"{ms}|arms{arms}|runs{runs}"] = design(rows, MODE_SETS[ms], arms, runs)
    res["designs"]["astra_batch|arms3|runs2|j2all"] = design(rows, MODE_SETS["astra_batch"], 3, 2, j2_share=1.0)
    res["designs"]["astra_batch|arms4|runs2"] = design(rows, MODE_SETS["astra_batch"], 4, 2)
    # Guard feasibility for the default design (cap $50, pause $40, judge reserve = judge central estimate).
    d = res["designs"]["astra_batch|arms3|runs2"]
    worst_req = {m: round((200 * PRICE[(m, md)][0] + 16384 * PRICE[(m, md)][1]) / 1e6, 6)
                 for m, md in MODE_SETS["astra_batch"].items()}
    reserve = d["judge_central"]
    res["guard"] = {
        "cap": 50.0, "pause": 40.0, "judge_reserve_during_acquisition": reserve,
        "worst_case_per_request": worst_req,
        "worst_case_full_batch_90": {m: round(90 * v, 4) for m, v in worst_req.items()},
        "headroom_for_requests_in_flight_at_start": round(50.0 - reserve, 4),
        "headroom_at_end_if_answers_central": round(50.0 - reserve - d["answers_central"], 4),
        "headroom_at_end_if_answers_high": round(50.0 - reserve - d["answers_high"], 4),
        "requests_in_flight_at_end_if_high": {m: int((50.0 - reserve - d["answers_high"]) // v) for m, v in worst_req.items()},
        "left_for_judge_if_answers_high": round(50.0 - d["answers_high"], 4),
        "judge_high": d["judge_high"],
        "pause_reached_if_answers_exceed": round(40.0 - reserve, 4)}
    print("guard", json.dumps(res["guard"], sort_keys=True))
    with open(os.path.join(HERE, "cost_v1_31.json"), "w") as f:
        json.dump(res, f, indent=1, sort_keys=True)
        f.write("\n")
    for k, v in res["designs"].items():
        print(f"{k:28s} calls {v['calls']:4d} answers {v['answers_central']:6.2f}/{v['answers_high']:6.2f} "
              f"judge {v['judge_central']:6.2f}/{v['judge_high']:6.2f} total {v['total_central']:6.2f}/{v['total_high']:6.2f} "
              f"worst-answers {v['answers_worst_all_at_cap']:8.2f}")


if __name__ == "__main__":
    main()
