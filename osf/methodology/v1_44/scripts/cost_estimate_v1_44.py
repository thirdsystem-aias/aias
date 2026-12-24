#!/usr/bin/env python3
"""cost_estimate_v1_44.py -- calls x tokens x list price.

Newest models: v0.75's planned tokens for the same questions, which come from recorded answers of the same models to situation questions (v1.29, December
19, 2026). Older models: never asked these questions; their recorded answers to the six in use in skincare and makeup (v0.68, December 23, 2026, the same
limit of 16,384 tokens) averaged 285 tokens (Claude Opus 4.5), 287 (GPT-4o), 359 (GPT-4o mini) and 1,190 (Gemini 2.5 Flash-Lite). Expected: these, rounded up.
Low: 0.8 of it. High: twice it, which is above the 90th percentile of single answers.
"""
import json

import budget_v1_44 as BG
import config_v1_44 as K

TOKENS = {"claude-opus-4-5": (75, 240, 300, 600), "gpt-4o": (65, 240, 300, 600), "gpt-4o-mini": (65, 290, 360, 720), "gemini-2.5-flash-lite": (65, 960, 1200, 2400),
          "claude-fable-5-2": (90, 550, 700, 1300), "gpt-6-astra": (65, 330, 450, 850), "gemini-4-carbon": (75, 1400, 1800, 2900)}


def main():
    rows, tot = [], [0.0] * 3
    for p in K.PANEL:
        m, (i, *o) = p["model_id"], TOKENS[p["model_id"]]
        pin, pout = BG.prices(m, p["mode"], "2027-01-05")
        n = sum(K.asked(m, c, r) for c in K.CATEGORY for r in range(1, K.RUNS + 1)) * K.N_BANK
        usd = [n * (i * pin + x * pout) / 1e6 for x in o]
        tot = [a + b for a, b in zip(tot, usd)]
        rows.append({"model": m, "mode": p["mode"], "calls": n, "input_tokens": i, "output_tokens": dict(zip(("low", "expected", "high"), o)), "usd_per_million": [pin, pout], "usd": dict(zip(("low", "expected", "high"), (round(x, 2) for x in usd)))})
    t = dict(zip(("low", "expected", "high"), (round(x, 2) for x in tot)))
    old = {k: round(sum(r["usd"][k] for r in rows if r["model"] in K.OLD), 2) for k in t}
    (K.PREREG / "cost_estimate_v1_44.json").write_text(json.dumps({"rows": rows, "total": {**t, "central": t["expected"]}, "older_models_only": old, "pause_usd": K.PAUSE_USD, "hard_stop_usd": K.STOP_USD}, indent=1) + "\n", encoding="utf-8")
    print("| Model | Calls | Tokens out: low / expected / high | $ per million, in / out | Low | Expected | High |\n|---|---|---|---|---|---|---|")
    for r in rows:
        o, u = r["output_tokens"], r["usd"]
        print(f"| {r['model']}{' (batch)' if r['mode'] == 'batch' else ''} | {r['calls']} | {o['low']:,} / {o['expected']:,} / {o['high']:,} | {r['usd_per_million'][0]:g} / {r['usd_per_million'][1]:g} | ${u['low']:.2f} | ${u['expected']:.2f} | ${u['high']:.2f} |")
    print(f"| **Total** | **{K.N_CALLS:,}** | | | **${t['low']:.2f}** | **${t['expected']:.2f}** | **${t['high']:.2f}** |\nolder models only:", old)


if __name__ == "__main__":
    main()
