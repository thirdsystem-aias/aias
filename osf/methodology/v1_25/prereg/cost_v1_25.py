#!/usr/bin/env python3
"""cost_v1_25.py -- AIAS(TM) v1.25 (#33) cost estimate, DRAFT r0. No network.

Prices: the vendors' pages read on 2026-12-03 (pre-registration section 6.2; PRICES below, US$ per 1M tokens,
standard synchronous tier, the call mode of Paper A). Usage: Paper A's own recorded usage on the same 75 probes
(osf/methodology/v1_12/data/v112_raw.jsonl, SHA-256 pinned), per call: input, output and thinking tokens.

Central = per model, the mean recorded tokens per call of Paper A at today's prices x calls.
High    = per model, the 90th percentile of Paper A's per-call cost at today's prices x calls x 1.10 (re-sends), the
          rule of v0.45 section 4.5. GPT-6.2 Astra has no record: its tokens are GPT-6 Astra's (proxy) and its high
          case doubles the proxy's 90th-percentile tokens before the 1.10 (a newer model may reason longer).
Worst   = every call at the 16,384-token output cap (200 input tokens), the guard's per-request reservation.
Also reproduces Paper A's recorded total at Paper A's prices (a check of the arithmetic, test_cost_v1_25.py).
"""
import csv
import hashlib
import json
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
RAW_A = ROOT / "osf/methodology/v1_12/data/v112_raw.jsonl"
RAW_A_SHA256 = "e23b66526b8e745a1d59098c2389daefbd07cc40e6bd271424a0eb7117106c11"
OUT_CSV, OUT_JSON = HERE / "cost_v1_25.csv", HERE / "cost_v1_25.json"

PRICES = {  # read 2026-12-03 (section 6.2)
    "claude-fable-5-2": (8.0, 40.0),
    "gpt-6.2-astra": (8.0, 40.0),
    "gemini-4-argon": (4.0, 20.0),
    "gpt-6-astra": (10.0, 50.0),
}
PAPER_A_PRICES = {"claude-fable-5-2": (8.0, 40.0), "claude-opus-5-5": (4.0, 20.0), "gpt-6-astra": (10.0, 50.0),
                  "gemini-4-argon": (2.0, 10.0)}   # v1.12 section 6.6, in force Nov 14-16, 2026
PROVIDER = {"claude-fable-5-2": "anthropic", "gpt-6.2-astra": "openai", "gemini-4-argon": "google",
            "gpt-6-astra": "openai", "claude-opus-5-5": "anthropic"}
PROXY = {"gpt-6.2-astra": "gpt-6-astra"}
HIGH_PROXY_FACTOR = 2.0
RESEND = 1.10
CALLS_PER_MODEL = 3 * 75 * 3          # arms x probes x runs = 675
IN_WORST, OUT_WORST = 200, 16384
CAP, PAUSE = 100.0, 80.0


def load_raw(path=RAW_A):
    raw = Path(path).read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != RAW_A_SHA256:
        raise SystemExit(f"REFUSED: Paper A raw file changed: {sha}")
    return [json.loads(x) for x in raw.decode("utf-8").splitlines() if x.strip()], sha


def call_cost(r, prices, model=None):
    """List price of one recorded call (Google thinking billed as output, as acquire_v1_12.usd)."""
    m = model or r["model_requested"]
    pin, pout = prices[m]
    out = (r.get("output_tokens") or 0) + ((r.get("thinking_tokens") or 0) if PROVIDER[m] == "google" else 0)
    return ((r.get("input_tokens") or 0) * pin + out * pout) / 1e6


def q90(xs):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(0.9 * len(xs)))]


def estimate(rows):
    by = {}
    for r in rows:
        by.setdefault(r["model_requested"], []).append(r)
    table = []
    for m in PRICES:
        src = PROXY.get(m, m)
        costs = [call_cost(r, PRICES, model=m) for r in by[src]]
        central = st.mean(costs) * CALLS_PER_MODEL
        high = q90(costs) * (HIGH_PROXY_FACTOR if m in PROXY else 1.0) * CALLS_PER_MODEL * RESEND
        pin, pout = PRICES[m]
        worst = (IN_WORST * pin + OUT_WORST * pout) / 1e6 * CALLS_PER_MODEL
        table.append({"model": m, "usage_source": src, "calls": CALLS_PER_MODEL, "price_in": pin, "price_out": pout,
                      "mean_usd_per_call": st.mean(costs), "p90_usd_per_call": q90(costs),
                      "central_usd": central, "high_usd": high, "worst_usd": worst})
    tot = {k: sum(t[k] for t in table) for k in ("calls", "central_usd", "high_usd", "worst_usd")}
    return table, tot


def guard_worst_case():
    """If every request ended at the cap: calls sent before the $80 pause and before the $100 stop (round-robin)."""
    per = [(IN_WORST * PRICES[m][0] + OUT_WORST * PRICES[m][1]) / 1e6 for m in PRICES]
    spent, n, paused_at = 0.0, 0, None
    while True:
        w = per[n % len(per)]
        if paused_at is None and spent >= PAUSE:
            paused_at = (n, spent)
        if spent + w > CAP:
            return {"pause_after_calls": paused_at[0] if paused_at else None,
                    "pause_at_usd": paused_at[1] if paused_at else None, "stop_after_calls": n, "stop_at_usd": spent}
        spent += w
        n += 1


def paper_a_reproduction(rows):
    """Paper A's recorded usd_billed against its usage at its own prices."""
    rec = sum((r.get("usd_billed") or 0) for r in rows)
    calc = sum(call_cost(r, PAPER_A_PRICES) for r in rows)
    return {"recorded_usd": rec, "recomputed_usd": calc}


def main():
    rows, sha = load_raw()
    table, tot = estimate(rows)
    with open(OUT_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0]))
        w.writeheader()
        for t in table:
            w.writerow({k: (round(v, 6) if isinstance(v, float) else v) for k, v in t.items()})
        w.writerow({"model": "TOTAL", "calls": tot["calls"], "central_usd": round(tot["central_usd"], 6),
                    "high_usd": round(tot["high_usd"], 6), "worst_usd": round(tot["worst_usd"], 6)})
    doc = {"phase": "v1.25", "draft": "r0", "prices_read": "2026-12-03", "paper_a_raw_sha256": sha,
           "calls_per_model": CALLS_PER_MODEL, "table": table, "total": tot, "cap_usd": CAP, "pause_usd": PAUSE,
           "guard_if_every_call_at_cap": guard_worst_case(), "paper_a_reproduction": paper_a_reproduction(rows)}
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    for t in table:
        print(f"{t['model']:18s} central ${t['central_usd']:.2f} high ${t['high_usd']:.2f} worst ${t['worst_usd']:.2f}")
    print(f"TOTAL {tot['calls']} calls central ${tot['central_usd']:.2f} high ${tot['high_usd']:.2f} "
          f"worst ${tot['worst_usd']:.2f}; guard {doc['guard_if_every_call_at_cap']}; reproduction "
          f"{doc['paper_a_reproduction']}")


if __name__ == "__main__":
    main()
