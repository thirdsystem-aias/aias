#!/usr/bin/env python3
"""cost_estimate_v0_75.py -- calls x tokens x list price.

Tokens come from recorded answers of the same three models. Questions of the bank are like the situation questions of v1.29 (December 19, 2026,
skincare, makeup and premium spirits): Claude Fable 5.2 wrote 487 to 630 tokens on average by category and set, GPT-6 Astra 277 to 371, Gemini 4 Carbon
1,242 to 1,830 with its hidden reasoning. The six in use were longer at the fifth wave and in v0.44: 673 to 1,004, 506 to 661 and 1,055 to 1,224 (Gemini 4
Argon, whose successor writes more), and far longer for spirits: 3,554, 2,131 and 1,582. Hotels and car insurance ran about 1.3 times as long as skincare
there, which the expected figures allow for. The high figures are close to the longest single answers recorded.
"""
import json

import budget_v0_75 as BG
import config_v0_75 as K

# tokens in; out: low, expected, high (hidden reasoning included)
TOKENS = {"the bank": {"claude-fable-5-2": (90, 550, 700, 1300), "gpt-6-astra": (65, 330, 450, 850), "gemini-4-carbon": (75, 1400, 1800, 2900)},
          "the six, spirits": {"claude-fable-5-2": (95, 3000, 3600, 5500), "gpt-6-astra": (55, 1700, 2150, 3700), "gemini-4-carbon": (80, 1800, 2500, 3800)},
          "the six, other categories": {"claude-fable-5-2": (30, 650, 800, 1450), "gpt-6-astra": (22, 450, 600, 1050), "gemini-4-carbon": (46, 1200, 1700, 2700)}}
CALLS = {"the bank": len(K.CATEGORIES) * K.N_BANK * K.RUNS, "the six, spirits": K.N_SIX * K.RUNS, "the six, other categories": (len(K.CATEGORIES) - 1) * K.N_SIX * K.RUNS}


def main():
    rows, tot = [], [0.0] * 3
    for p in K.PANEL:
        pin, pout = BG.prices(p["model_id"], p["mode"], "2026-12-24")
        for kind, t in TOKENS.items():
            i, *o = t[p["model_id"]]
            usd = [CALLS[kind] * (i * pin + x * pout) / 1e6 for x in o]
            tot = [a + b for a, b in zip(tot, usd)]
            rows.append({"model": p["model_id"], "mode": p["mode"], "questions": kind, "calls": CALLS[kind], "input_tokens": i, "output_tokens": dict(zip(("low", "expected", "high"), o)), "usd_per_million": [pin, pout],
                         "usd": dict(zip(("low", "expected", "high"), (round(x, 2) for x in usd)))})
    hold = sum(K.MAX_BATCH * BG.worst_case(p["model_id"], "S0", "batch") if p["mode"] == "batch" else 2 * BG.worst_case(p["model_id"], "S0") for p in K.PANEL)
    t = dict(zip(("low", "expected", "high"), (round(x, 2) for x in tot)))
    (K.PREREG / "cost_estimate_v0_75.json").write_text(json.dumps({"rows": rows, "total": {**t, "central": t["expected"]}, "pause_usd": K.PAUSE_USD, "hard_stop_usd": K.STOP_USD,
                                                                    "most_held_at_once_usd": round(hold, 2)}, indent=1) + "\n", encoding="utf-8")
    for m in K.MODELS:
        print(m, [round(sum(r["usd"][x] for r in rows if r["model"] == m), 2) for x in ("low", "expected", "high")])
    print(t, "held at once at most", round(hold, 2))


if __name__ == "__main__":
    main()
