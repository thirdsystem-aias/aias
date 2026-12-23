#!/usr/bin/env python3
"""cost_estimate_v0_69.py -- calls x tokens x list price. The answers are one name long, so hidden reasoning sets the cost.

Recorded usage, answered calls, search off (token counts only; read on 2026-12-22 from the raw files named here):
  v0.66 (osf/v66/data/v66_raw.jsonl), yes-or-no questions, 466 to 468 answers a model
  v0.46 (osf/v46/data/v46_raw_choice.jsonl), "pick one brand" with a short reason, 72 answers a model; there OpenAI's
        model was GPT-6.2 Astra, so GPT-6 Astra's high figure is set by hand at 150 tokens
Low: the yes-or-no length. Expected: between the two. High: the 90th percentile of v0.46's choices plus 10% for repeats.
"""
import json

import budget_v0_69 as BG
import config_v0_69 as K

TOKENS = {  # input, then output with thinking: low, expected, high
    "claude-fable-5-2": (60, 132, 200, 451),
    "gpt-6-astra": (45, 24, 60, 150),
    "gemini-4-carbon": (70, 244, 560, 919),
}


def main():
    rows, tot = [], [0.0] * 3
    for p in K.PANEL:
        m, n = p["model_id"], K.N_PROBES * K.RUNS
        i, *o = TOKENS[m]
        pin, pout = BG.prices(m, p["mode"])
        usd = [n * (i * pin + x * pout) / 1e6 for x in o]
        tot = [a + b for a, b in zip(tot, usd)]
        rows.append({"model": m, "mode": p["mode"], "calls": n, "input_tokens": i, "output_tokens": dict(zip(("low", "expected", "high"), o)),
                     "usd_per_million": [pin, pout], "usd": dict(zip(("low", "expected", "high"), (round(x, 2) for x in usd)))})
    hold = sum(K.MAX_BATCH * BG.worst_case(p["model_id"], "S0", "batch") if p["mode"] == "batch" else 2 * BG.worst_case(p["model_id"], "S0") for p in K.PANEL)
    t = dict(zip(("low", "expected", "high"), (round(x, 2) for x in tot)))
    (K.PREREG / "cost_estimate_v0_69.json").write_text(json.dumps({"rows": rows, "total": {**t, "central": t["expected"]}, "pause_usd": K.PAUSE_USD, "hard_stop_usd": K.STOP_USD,
                                                                   "most_held_at_once_usd": round(hold, 2)}, indent=1) + "\n", encoding="utf-8")
    print(t, "held at once at most", round(hold, 2))


if __name__ == "__main__":
    main()
