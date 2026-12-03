#!/usr/bin/env python3
"""
cost_v48.py - cost estimate and guard worst case for the Option B legacy round (L5), v0.48.

Method (section 7, as index-rules v1.2 A3.1 and r0/r1 of this pre-registration):
  per model x question type, tokens per call = t3's recorded output tokens plus thinking
  tokens (osf/v41/data/v41_provenance.csv, all rows for that alias and substrate/phase);
  central = mean x calls x output price; high = 90th percentile (linear interpolation)
  x calls x 1.10 (re-sends) x output price. Input: 100 tokens per call at the input
  price. Judge (v0.23 coding): 120 calls x J1's recorded mean ($0.625662 / 216).
Prices: vendor pricing pages read 2026-12-03 (guard_v48.PRICES; prereg/price_reads_v48.md).
Every figure is written unrounded to the JSON; the table shows 4 decimals, and each
displayed total is the rounded unrounded total (so a column can differ from the sum of
its rounded cells by rounding, which the JSON shows).

Usage: python3 cost_v48.py <v41_provenance.csv> <out.json>
"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from guard_v48 import PRICES, DEFAULT_OUTPUT_LIMIT   # noqa: E402

L5 = ["claude-opus-4-5", "gpt-4o", "gpt-4o-mini", "gemini-2.5-flash", "gemini-2.5-flash-lite"]
QTYPES = [("yesno", 88), ("open_v23", 24), ("category", 24), ("category_v23", 6)]
J1_TOTAL_USD, J1_CALLS, JUDGE_CALLS = 0.625662, 216, 120
INPUT_TOKENS_PER_CALL = 100
# caps the runners send (section 2.3), per model: list of (calls, cap or None)
CAPS = {"anthropic_openai": [(16 + 6, 1024), (72, 64), (18, 2048), (30, 2048)],
        "google": [(16 + 6, 1024), (72 + 18, None), (30, 2048)]}


def qtype(sub, phase):
    if sub == "v23":
        return "open_v23" if phase == "A" else "category_v23"
    return "yesno" if phase == "A" else "category"


def p90(xs):
    s = sorted(xs)
    k = (len(s) - 1) * 0.9
    lo = int(k)
    hi = min(lo + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (k - lo)


def main():
    rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
    tok = {}
    for r in rows:
        a = r["alias"][7:] if r["alias"].startswith("models/") else r["alias"]
        if a not in L5:
            continue
        t = float(r["output_tokens"] or 0) + float(r["thinking_tokens"] or 0)
        tok.setdefault((a, qtype(r["substrate"], r["phase"])), []).append(t)
    out = {"source_rows": len(rows), "models": {}, "prices_per_1M": {m: PRICES[m] for m in L5 + ["claude-sonnet-5-5"]}}
    cen_tot = high_tot = 0.0
    for m in L5:
        pout = PRICES[m][1]
        cells, c_sum, h_sum = {}, 0.0, 0.0
        for q, n in QTYPES:
            xs = tok[(m, q)]
            mean, q90 = sum(xs) / len(xs), p90(xs)
            c = mean * n * pout / 1e6
            h = q90 * n * 1.10 * pout / 1e6
            cells[q] = {"t3_rows": len(xs), "mean_tokens": mean, "p90_tokens": q90, "calls": n,
                        "central_usd": c, "high_usd": h}
            c_sum += c
            h_sum += h
        out["models"][m] = {"cells": cells, "central_usd": c_sum, "high_usd": h_sum}
        cen_tot += c_sum
        high_tot += h_sum
    inp = 142 * INPUT_TOKENS_PER_CALL * sum(PRICES[m][0] for m in L5) / 1e6
    judge_per = J1_TOTAL_USD / J1_CALLS
    judge = JUDGE_CALLS * judge_per
    out.update({"output_central_usd": cen_tot, "output_high_usd": high_tot, "input_usd": inp,
                "judge_per_call_usd": judge_per, "judge_usd": judge,
                "total_central_usd": cen_tot + inp + judge, "total_high_usd": high_tot + inp + judge})
    # guard worst case: every call at the cap the runner sends (Gemini v0.20-v0.22: model limit)
    worst = {}
    for m in L5:
        g = "google" if m.startswith("gemini") else "anthropic_openai"
        toks = sum(n * (cap or DEFAULT_OUTPUT_LIMIT[m]) for n, cap in CAPS[g])
        worst[m] = {"output_tokens_at_caps": toks, "usd": toks * PRICES[m][1] / 1e6}
    out["worst_case_output_at_caps"] = worst
    out["worst_case_total_usd"] = sum(v["usd"] for v in worst.values()) + inp + judge
    json.dump(out, open(sys.argv[2], "w"), indent=1)
    print(f"{'model':24s} {'yes/no':>8s} {'open':>8s} {'cat':>8s} {'cat23':>8s} {'central':>9s} {'high':>9s}")
    for m in L5:
        c = out["models"][m]
        print(f"{m:24s} " + " ".join(f"{c['cells'][q]['central_usd']:8.4f}" for q, _ in QTYPES)
              + f" {c['central_usd']:9.4f} {c['high_usd']:9.4f}")
        print(f"{'  high cells':24s} " + " ".join(f"{c['cells'][q]['high_usd']:8.4f}" for q, _ in QTYPES))
    print(f"output central {cen_tot:.6f}  high {high_tot:.6f}  input {inp:.6f}  judge {judge:.6f}")
    print(f"TOTAL central {out['total_central_usd']:.6f}  high {out['total_high_usd']:.6f}")
    print("worst case at caps:", {m: round(v['usd'], 4) for m, v in worst.items()},
          f"total incl. input+judge {out['worst_case_total_usd']:.4f}")


if __name__ == "__main__":
    main()
