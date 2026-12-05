#!/usr/bin/env python3
"""v1.31 (proposed) cost and guard figures for draft r1. Arithmetic only; no model call. Run from the repository root.

Reuses r0's cost_v1_31.py (unchanged; imported) and adds what review R40 asked for:
  * guard_r1: the r1 reserve rule (section 6.1) for option A (GPT-6 Astra on its Batch API, cap $50) and
    option B (GPT-6 Astra synchronous as t5, cap $60): judge reserve = the judge's high estimate (never less),
    answers' stop, pause, headroom at the answers' high estimate, requests that can be in flight there;
  * judge_split: J1 and J2 separately, central and high;
  * t5_usage: t5's recorded usage on the same 30 questions (osf/v45/data/t5_raw.jsonl at tag
    v0.45-acquisition-locked; token counts and recorded cost only, no answer text), beside t4's;
  * argon: Gemini 4 Argon's thinking tokens at t4 and t5, and what its Batch tier (2 / 10, Google's page as
    R40 read it on Dec 3) would save;
  * ledger: per-paper totals under both packaging choices.
Writes cost_v1_31_r1.json beside this file.
"""
import hashlib, json, math, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cost_v1_31 as C  # noqa: E402  (r0's script, unchanged)

T5_TAG, T5_PATH = "v0.45-acquisition-locked", "osf/v45/data/t5_raw.jsonl"
ARGON_BATCH = (2.0, 10.0)
OPTIONS = {"A_batch_cap50": dict(modes=C.MODE_SETS["astra_batch"], cap=50.0),
           "B_sync_cap60": dict(modes=C.MODE_SETS["t5_modes"], cap=60.0)}


def load_t5():
    raw = subprocess.run(["git", "show", f"{T5_TAG}:{T5_PATH}"], capture_output=True, check=True).stdout
    rows = [json.loads(l) for l in raw.decode().splitlines() if l.strip()]
    return hashlib.sha256(raw).hexdigest(), [r for r in rows if r["phase"] == "B" and r["condition"] == "S0"]


def worst(m, mode, pin=None):
    pi, po = pin or C.PRICE[(m, mode)]
    return (200 * pi + 16384 * po) / 1e6


def main():
    t4 = C.load()
    t5_sha, t5 = load_t5()
    res = {"inputs": {"t5_raw": {"tag": T5_TAG, "path": T5_PATH, "sha256": t5_sha, "phase_b_s0_rows": len(t5)}}}
    # usage beside t4's (default design: 3 arms x 2 runs, option A modes)
    res["designs"] = {}
    for name, rows in (("t4_usage", t4), ("t5_usage", t5)):
        for opt, o in OPTIONS.items():
            res["designs"][f"{name}|{opt}"] = C.design(rows, o["modes"], 3, 2)
        res["designs"][f"{name}|A_batch_cap50|two_arms_three_runs"] = C.design(rows, C.MODE_SETS["astra_batch"], 2, 3)
    res["t5_recorded_cost"] = {m: {"records": sum(r["model_requested"] == m for r in t5),
                                   "recorded_sum": round(sum(r["cost_usd"] or 0 for r in t5 if r["model_requested"] == m), 6)}
                               for m in C.MODELS}
    # judge split (t4 basis, as r0)
    d = res["designs"]["t4_usage|A_batch_cap50"]
    w = d["windows_est"]
    j1c, j2c = w * C.J1_PER_WINDOW, w * C.J2_SAMPLE_SHARE * C.J2_PER_WINDOW
    f = C.JUDGE_HIGH * C.RESEND
    res["judge_split"] = {"windows_central": w, "J1_central": round(j1c, 4), "J1_high": round(j1c * f, 4),
                          "J2_sample_central": round(j2c, 4), "J2_sample_high": round(j2c * f, 4),
                          "judge_high": round((j1c + j2c) * f, 4)}
    jh = res["judge_split"]["judge_high"]
    # guard r1
    res["guard_r1"] = {}
    for opt, o in OPTIONS.items():
        dd = res["designs"][f"t4_usage|{opt}"]
        cap = o["cap"]
        stop = cap - jh
        head_high = cap - jh - dd["answers_high"]
        wr = {m: round(worst(m, o["modes"][m]), 6) for m in C.MODELS}
        res["guard_r1"][opt] = {
            "cap": cap, "pause": round(0.8 * cap, 2), "judge_reserve_min": jh,
            "answers_stop_recorded": round(stop, 4), "pause_reached_if_answers_exceed": round(0.8 * cap - jh, 4),
            "answers_central": dd["answers_central"], "answers_high": dd["answers_high"],
            "total_central": dd["total_central"], "total_high": dd["total_high"],
            "headroom_at_answers_high": round(head_high, 4),
            "worst_case_per_request": wr,
            "requests_in_flight_at_answers_high": {m: int(head_high // v) for m, v in wr.items()},
            "headroom_at_answers_central": round(cap - jh - dd["answers_central"], 4)}
    # Argon facts
    def thinking(rows):
        a = [r for r in rows if r["model_requested"] == "gemini-4-argon"]
        return {"records": len(a), "thinking_tokens_sum": int(sum((r.get("thinking_tokens") or 0) for r in a)),
                "output_tokens_sum": int(sum((r.get("output_tokens") or 0) for r in a))}
    am = res["designs"]["t4_usage|A_batch_cap50"]["models"]["gemini-4-argon"]
    batch_pc = sorted(((r["input_tokens"] or 0) * ARGON_BATCH[0] + (r["output_tokens"] or 0) * ARGON_BATCH[1]) / 1e6
                      for r in t4 if r["model_requested"] == "gemini-4-argon")
    res["argon"] = {"t4": thinking(t4), "t5": thinking(t5), "standard_central": am["central"],
                    "batch_central": round(sum(batch_pc) / len(batch_pc) * am["calls"], 4),
                    "batch_saving_central": round(am["central"] - sum(batch_pc) / len(batch_pc) * am["calls"], 4)}
    # per-paper ledger (CLAUDE.md: at most $100 of paid model calls per paper)
    res["ledger"] = {"rule_per_paper": 100.0,
                     "standalone": {opt: o["cap"] for opt, o in OPTIONS.items()},
                     "bundle_with_v1_23_v1_24_and_rows_19_20_24": {
                         opt: {"v1_31_cap": o["cap"], "v1_23": 0.0, "v1_24": 0.0,
                               "left_for_rows_19_20_24": 100.0 - o["cap"]} for opt, o in OPTIONS.items()},
                     "v1_21_judge_run_planning": 7.99, "v1_21_assigned_to": "v1.21's own paper"}
    with open(os.path.join(HERE, "cost_v1_31_r1.json"), "w") as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for k, v in res["designs"].items():
        print(f"{k:45s} {v['total_central']:6.2f} / {v['total_high']:6.2f}  (answers {v['answers_central']:.2f}/{v['answers_high']:.2f})")
    print(json.dumps({"judge_split": res["judge_split"], "guard_r1": res["guard_r1"], "argon": res["argon"],
                      "t5_recorded_cost": res["t5_recorded_cost"]}, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
