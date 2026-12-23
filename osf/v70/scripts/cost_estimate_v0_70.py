#!/usr/bin/env python3
"""cost_estimate_v0_70.py -- calls x tokens x list price.

No recorded study asked for 50 bare names, so the length is built up: 50 numbered names are about 400 tokens (counted at 8 a
line). To that come hidden tokens as recorded elsewhere: Claude Fable 5.2 about 130 on a yes-or-no answer (v0.66), GPT-6 Astra
60 to 219 on open questions (v1.29, v0.45), Gemini 4 Carbon 794 on average and 1,073 at the 90th percentile (v1.29). A task
this long may make them reason more, so the high figures are two to three times the expected ones.
"""
import json

import budget_v0_70 as BG
import config_v0_70 as K

TOKENS = {"claude-fable-5-2": (100, 500, 650, 1200), "gpt-6-astra": (80, 460, 700, 2000), "gemini-4-carbon": (100, 1000, 1500, 4000)}      # in; out: low, expected, high


def main():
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
    (K.PREREG / "cost_estimate_v0_70.json").write_text(json.dumps({"rows": rows, "total": {**t, "central": t["expected"]}, "pause_usd": K.PAUSE_USD, "hard_stop_usd": K.STOP_USD,
                                                                   "most_held_at_once_usd": round(hold, 2)}, indent=1) + "\n", encoding="utf-8")
    print(t, "held at once at most", round(hold, 2))


if __name__ == "__main__":
    main()
