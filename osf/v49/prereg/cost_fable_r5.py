"""v0.49 DRAFT r5: Claude Fable 5.2 line re-estimated from the 12 Fable records of the pre-lock length check, the same way
cost_carbon_r4.py did Carbon. No network, no model call.

Why: Fable's length check cost $0.3054 against its own estimate $0.207 central / $0.2922 high (it overran its high), so
v0.40's usage no longer describes the Fable line either (review of r4, should-fix 4). Method as cost_carbon_r4.py:
per-call cost from the recorded tokens at the prices read 2026-12-08 (Fable on the Batch route, $4 / $20 per 1M);
central = mean per-call cost x 460 calls; high = 90th percentile per-call cost x 460 x 1.10. The GPT-6.2 Astra line is
taken unchanged from cost_v0_49.json (pinned); the Carbon line is cost_carbon_r4.py's (re-computed here from the journal).

Usage (from this directory, no -I): python3 cost_fable_r5.py > cost_fable_r5_out.txt
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cost_v0_49 as base  # noqa: E402  (pinned module; only p90 is used)

JOURNAL = os.path.join(HERE, "length_check", "out", "length_check_journal_2026-12-08.jsonl")
PRICES = os.path.join(HERE, "length_check", "prices_read_2026-12-08.json")
COSTJ = os.path.join(HERE, "cost_v0_49.json")
SUMMARY = os.path.join(HERE, "length_check", "out", "length_check_summary_2026-12-08.json")
N_MAIN = 32 * 5 + 5 * 12 * 5       # 460 calls per model
N_Q0 = 12 * 5                      # Q0 control calls per model (section 5.3: 180 across three models)
N_PERSONA = 4 * 12 * 5
CAP = 16384
PAUSE, HARD = 80.0, 100.0


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def line(recs, model, pin, pout):
    rs = [r for r in recs if r["model"] == model]
    costs = []
    for r in rs:
        u = r["usage"]
        out = u["output_tokens"] + ((u["thinking_tokens"] or 0) if model == "gemini-4-carbon" else 0)
        c = u["input_tokens"] * pin + out * pout
        assert abs(c - r["cost_usd"]) < 1e-6, (r["call_id"], c, r["cost_usd"])
        costs.append(c)
    return costs


def main():
    prices = json.load(open(PRICES))["models"]
    recs = [r for r in map(json.loads, open(JOURNAL)) if r.get("type") == "record"]
    print("journal", os.path.relpath(JOURNAL, HERE), "sha256", sha(JOURNAL), "records", len(recs))
    print("prices", os.path.relpath(PRICES, HERE), "sha256", sha(PRICES))
    print("cost_v0_49.json sha256", sha(COSTJ))
    res = {}
    for m in ("claude-fable-5-2", "gemini-4-carbon"):
        p = prices[m]
        cs = line(recs, m, p["input_usd_per_m"] / 1e6, p["output_usd_per_m"] / 1e6)
        mean, p90 = sum(cs) / len(cs), base.p90(cs)
        res[m] = {"records": len(cs), "per_call_mean": mean, "per_call_p90": p90,
                  "central": mean * N_MAIN, "high": p90 * N_MAIN * 1.10}
        print(f"{m}: {len(cs)} records, sum ${sum(cs):.4f} (journal check ok), per-call mean ${mean:.5f}, p90 ${p90:.5f}; "
              f"460 calls central ${res[m]['central']:.2f}, high ${res[m]['high']:.2f}")
    cj = json.load(open(COSTJ))["designs"]["MAIN_S0"]["rows"]
    gpt = [r for r in cj if r["model"] == "gpt-6.2-astra"][0]
    res["gpt-6.2-astra"] = {"central": gpt["central"], "high": gpt["high"]}
    print(f"gpt-6.2-astra: central ${gpt['central']:.2f}, high ${gpt['high']:.2f} (cost_v0_49.json, unchanged)")
    old = {"claude-fable-5-2": [r for r in cj if r["model"] == "claude-fable-5-2"][0]}
    print(f"claude-fable-5-2 in r4 (v0.40 usage): central ${old['claude-fable-5-2']['central']:.2f}, high ${old['claude-fable-5-2']['high']:.2f}")
    central = sum(v["central"] for v in res.values())
    high = sum(v["high"] for v in res.values())
    print(f"MAIN total (r5): 1380 calls, central ${central:.2f}, high ${high:.2f}")
    print(f"MAIN high margin under ${HARD:.0f} cap: ${HARD - high:.2f}; under ${PAUSE:.0f} pause: ${PAUSE - high:.2f}")
    s = json.load(open(SUMMARY))
    lc = s["spend_usd"]
    print(f"length check spend ${lc}; MAIN high + length check: ${high + lc:.2f}; margin under cap ${HARD - high - lc:.2f}; "
          f"under pause ${PAUSE - high - lc:.2f}")
    per_call = central / (3 * N_MAIN)
    print(f"mean per-call central ${per_call:.5f}; Q0 control (180 calls) about ${per_call * 3 * N_Q0:.2f} central; "
          f"five runs instead of three adds (2/5 of MAIN) ${0.4 * central:.2f} central")
    worst_fable = [r for r in cj if r["model"] == "claude-fable-5-2"][0]["worst_at_cap"]
    print(f"Fable batch worst case per request (guard): see cost_v0_49.json; per-call worst ${worst_fable / N_MAIN:.5f}")
    json.dump({"main_central": round(central, 2), "main_high": round(high, 2), "per_model": res,
               "length_check_spend": lc, "q0_central": round(per_call * 3 * N_Q0, 2),
               "five_vs_three_runs_central": round(0.4 * central, 2)},
              open(os.path.join(HERE, "cost_r5.json"), "w"), indent=2)


if __name__ == "__main__":
    main()
