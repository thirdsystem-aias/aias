#!/usr/bin/env python3
"""cost_estimate_v0_71.py -- calls x tokens x list price. Three names are about 20 tokens. Hidden reasoning is taken from recorded
studies: about 130 for Claude Fable 5.2 (v0.66), 60 to 219 for GPT-6 Astra (v1.29, v0.45), 794 on average and 1,073 at the 90th
percentile for Gemini 4 Carbon (v1.29). The high figures are about two to three times the expected ones."""
import json

import budget_v0_71 as BG
import config_v0_71 as K

TOKENS = {"claude-fable-5-2": (70, 100, 200, 500), "gpt-6-astra": (70, 100, 250, 700), "gemini-4-carbon": (70, 400, 850, 1800)}      # in; out: low, expected, high


def main(write=True):
    rows, tot, n = [], [0.0] * 3, K.N_CALLS // len(K.PANEL)
    for p in K.PANEL:
        i, *o = TOKENS[p["model_id"]]
        pin, pout = BG.prices(p["model_id"], p["mode"])
        usd = [n * (i * pin + x * pout) / 1e6 for x in o]
        tot = [a + b for a, b in zip(tot, usd)]
        rows.append({"model": p["model_id"], "mode": p["mode"], "calls": n, "input_tokens": i, "output_tokens": dict(zip(("low", "expected", "high"), o)), "usd_per_million": [pin, pout],
                     "usd": dict(zip(("low", "expected", "high"), (round(x, 2) for x in usd)))})
    hold = sum(K.MAX_BATCH * BG.worst_case(p["model_id"], "S0", "batch") if p["mode"] == "batch" else 2 * BG.worst_case(p["model_id"], "S0") for p in K.PANEL)
    t = dict(zip(("low", "expected", "high"), (round(x, 2) for x in tot)))
    d = {"rows": rows, "total": {**t, "central": t["expected"]}, "pause_usd": K.PAUSE_USD, "hard_stop_usd": K.STOP_USD, "most_held_at_once_usd": round(hold, 2)}
    if write:
        (K.PREREG / "cost_estimate_v0_71.json").write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
    return d


if __name__ == "__main__":
    d = main()
    print(d["total"], "held at once at most", d["most_held_at_once_usd"])
    for r in d["rows"]:
        print(r)
