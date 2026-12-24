#!/usr/bin/env python3
"""cost_estimate_v0_81.py -- calls x tokens x list price, off-peak and peak. No answer of this model is on record in the program, so the length of its
thinking is a guess: 500 tokens an answer (low), 1,500 (expected), 5,000 (high). The names themselves take about 30.
Question tokens: characters / 4, plus 10 for the frame of the request."""
import json

import acquire_v0_81 as Q
import config_v0_81 as K

OUT_TOKENS = {"low": 500, "expected": 1500, "high": 5000}


def estimate(price=K.PRICE["standard"]):
    tin = sum(len(p["prompt"]) / 4 + 10 for p in Q.probes()) * len(K.RUNS)
    return {k: round((tin * price[0] + K.N_CALLS * n * price[1]) / 1e6, 2) for k, n in OUT_TOKENS.items()}


if __name__ == "__main__":
    t = {"calls": K.N_CALLS, "output_tokens_an_answer": OUT_TOKENS, "usd": estimate(), "usd_in_peak_hours": estimate(K.PRICE["peak"]),
         "usd_if_every_answer_hit_the_cap": round(K.N_CALLS * K.MAX_TOKENS * K.PRICE["standard"][1] / 1e6, 2), "pause_usd": K.PAUSE_USD, "hard_stop_usd": K.STOP_USD}
    (K.PREREG / "cost_estimate_v0_81.json").write_text(json.dumps(t, indent=1) + "\n", encoding="utf-8")
    print(t)
