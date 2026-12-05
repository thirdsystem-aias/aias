#!/usr/bin/env python3
"""v1.28 draft r0 (labels updated at r2): cost estimate of the Coverage collection on the eight v0.44 industries
(arithmetic, not a quote).

Method = v1.26's `cost_v1_26.py` (locked at tag v1.26-prereg-r1), applied to this design:
  Central = per model, the mean of Paper A's recorded per-call usage at the prices below x calls.
  High    = per model, the 90th percentile of Paper A's per-call cost at the prices below x calls x 1.10 (re-sends).
  Worst   = every call at 200 input and 16,384 output tokens (the output cap).
Paper A's raw record is read from git (949be61, SHA-256 checked). Google thinking is billed as output, as v1.26 does.
Design: 8 industries x (14 CEP probes + 1 control C0) x 3 runs = 360 calls per model; N3 = 1,080 calls.
Option C3 arm: Claude Opus 5.5 added (360 calls) so that v1.19's sensitivity S-C3 can be run.
Prices: N3 as read on 2026-12-03 for v1.26 (section 6.1); Claude Opus 5.5 as read on 2026-11-10 for v1.12 (section 6.6).
All four were re-read on the vendors' pages on 2026-12-03 at about 3:45 pm CT for v1.28 r1 and are unchanged
(model_verification_v1_28.json); r2 changed only these labels (review R34 N7), no number.
Usage: python3 cost_v1_28.py --repo ~/aias --out cost_v1_28.json
"""
import argparse
import hashlib
import json
import statistics as st
import subprocess

RAW = ("949be61", "osf/methodology/v1_12/data/v112_raw.jsonl",
       "e23b66526b8e745a1d59098c2389daefbd07cc40e6bd271424a0eb7117106c11")
PRICES = {"claude-fable-5-2": (8.0, 40.0), "gpt-6-astra": (10.0, 50.0), "gemini-4-argon": (4.0, 20.0),
          "claude-opus-5-5": (4.0, 20.0)}
PROVIDER = {"claude-fable-5-2": "anthropic", "gpt-6-astra": "openai", "gemini-4-argon": "google",
            "claude-opus-5-5": "anthropic"}
N3 = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]
INDUSTRIES, PROBES_PER_INDUSTRY, RUNS = 8, 15, 3
CALLS_PER_MODEL = INDUSTRIES * PROBES_PER_INDUSTRY * RUNS          # 360
RESEND, IN_WORST, OUT_WORST, CAP, PAUSE = 1.10, 200, 16384, 100.0, 80.0


def q90(xs):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(0.9 * len(xs)))]        # v1.26's percentile rule


def call_cost(r, m):
    pin, pout = PRICES[m]
    out = (r.get("output_tokens") or 0) + ((r.get("thinking_tokens") or 0) if PROVIDER[m] == "google" else 0)
    return ((r.get("input_tokens") or 0) * pin + out * pout) / 1e6


def worst(m):
    pin, pout = PRICES[m]
    return (IN_WORST * pin + OUT_WORST * pout) / 1e6


def guard(models):
    """Calls sent round-robin over the models, each at its worst case, until the $80 pause and the $100 stop."""
    spent, n, pause = 0.0, 0, None
    while True:
        m = models[n % len(models)]
        if spent + worst(m) > CAP:
            return {"pause_after_calls": pause[0], "pause_at_usd": round(pause[1], 2), "stop_after_calls": n,
                    "stop_at_usd": round(spent, 2)}
        spent += worst(m)
        n += 1
        if pause is None and spent >= PAUSE:
            pause = (n, spent)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    data = subprocess.check_output(["git", "-C", a.repo, "show", f"{RAW[0]}:{RAW[1]}"])
    sha = hashlib.sha256(data).hexdigest()
    if sha != RAW[2]:
        raise SystemExit(f"REFUSED: Paper A raw file has SHA-256 {sha}")
    rows = [json.loads(x) for x in data.decode("utf-8").splitlines() if x.strip()]
    table = []
    for m in N3 + ["claude-opus-5-5"]:
        costs = [call_cost(r, m) for r in rows if r["model_requested"] == m]
        table.append({"model": m, "paper_a_calls": len(costs), "price_in": PRICES[m][0], "price_out": PRICES[m][1],
                      "mean_usd_per_call": st.mean(costs), "p90_usd_per_call": q90(costs),
                      "calls": CALLS_PER_MODEL, "central_usd": round(st.mean(costs) * CALLS_PER_MODEL, 2),
                      "high_usd": round(q90(costs) * CALLS_PER_MODEL * RESEND, 2),
                      "worst_usd": round(worst(m) * CALLS_PER_MODEL, 2)})
    def total(ms):
        t = [x for x in table if x["model"] in ms]
        return {"models": ms, "calls": CALLS_PER_MODEL * len(ms),
                "central_usd": round(sum(x["central_usd"] for x in t), 2),
                "high_usd": round(sum(x["high_usd"] for x in t), 2),
                "worst_usd": round(sum(x["worst_usd"] for x in t), 2), "guard_if_every_call_at_cap": guard(ms)}
    doc = {"phase": "v1.28", "draft": "r0; labels r2", "paper_a_raw": {"commit": RAW[0], "path": RAW[1], "sha256": sha},
           "design": {"industries": INDUSTRIES, "probes_per_industry": PROBES_PER_INDUSTRY, "runs": RUNS,
                      "calls_per_model": CALLS_PER_MODEL},
           "prices_note": "N3 prices as read 2026-12-03 (v1.26 section 6.1); Opus 5.5 as read 2026-11-10 (v1.12 "
                          "section 6.6); all four re-read 2026-12-03 about 3:45 pm CT, unchanged "
                          "(model_verification_v1_28.json)",
           "table": table, "default_N3": total(N3), "option_N3_plus_C3_arm": total(N3 + ["claude-opus-5-5"]),
           "cap_usd": CAP, "pause_usd": PAUSE}
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(json.dumps(doc, indent=1) + "\n")
    print(json.dumps({k: doc[k] for k in ("default_N3", "option_N3_plus_C3_arm")}, indent=1))
    for x in table:
        print(x["model"], round(x["mean_usd_per_call"], 6), round(x["p90_usd_per_call"], 6), x["central_usd"],
              x["high_usd"], x["worst_usd"])


if __name__ == "__main__":
    main()
