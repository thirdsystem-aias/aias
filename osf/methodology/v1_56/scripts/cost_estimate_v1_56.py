#!/usr/bin/env python3
"""cost_estimate_v1_56.py -- calls x cost of one call. Nothing is sent.

Answers (one or two sentences): the recorded averages a call of the same three models for short answers, as v0.80's
estimate has them (v0.71 and v0.73, December 23, 2026): low, expected, high.
Readers: no reading of this kind is on record, so these are worked out from list prices and guessed lengths: 1,000
tokens in (the rule, the fact sheet, the answer; the rule and the empty sheet are about 2,700 characters); out 30, 250 or 800 tokens for claude-sonnet-5-5 (Batch, 1 / 5 USD per
million; it may think before it answers) and 30, 40 or 100 for gpt-4o (2.50 / 10).

  cost_estimate_v1_56.py [FACTS]   FACTS: the number of facts if the list isn't there yet (150 if not given)
"""
import json
import sys

import config_v1_56 as K

ANSWER = {"claude-fable-5-2": (0.0032, 0.0075, 0.0126), "gpt-6-astra": (0.0049, 0.0058, 0.0105), "gemini-4-carbon": (0.0154, 0.0183, 0.0296)}
TOKENS_IN = 1000
READER = {"claude-sonnet-5-5": tuple((TOKENS_IN * 1.0 + out * 5.0) / 1e6 for out in (30, 250, 800)),
          "gpt-4o": tuple((TOKENS_IN * 2.5 + out * 10.0) / 1e6 for out in (30, 40, 100))}
KEYS = ("low", "expected", "high")


def estimate(facts):
    answers = facts * len(K.ROUNDS)
    readings = facts * len(K.MODELS) * len(K.ROUNDS) + 2 * facts + min(K.N_PLANTED_NONE, facts)
    rows = [{"model": m, "role": "answers", "calls": answers, "usd": {k: round(answers * c, 2) for k, c in zip(KEYS, ANSWER[m])}} for m in K.MODELS]
    rows += [{"model": m, "role": "reader", "calls": readings, "usd": {k: round(readings * c, 2) for k, c in zip(KEYS, READER[m])}} for m in K.READERS]
    total = {k: round(sum(r["usd"][k] for r in rows), 2) for k in KEYS}
    google = {k: round(sum(r["usd"][k] for r in rows if r["model"].startswith("gemini")), 2) for k in KEYS}
    return {"facts": facts, "rows": rows, "total": {**total, "central": total["expected"]}, "google": google,
            "pause_usd": K.PAUSE_USD, "hard_stop_usd": K.STOP_USD, "reader_reserve_usd": K.READER_RESERVE_USD}


if __name__ == "__main__":
    facts = K.N_PROBES or (int(sys.argv[1]) if len(sys.argv) > 1 else 150)
    e = estimate(facts)
    (K.PREREG / "cost_estimate_v1_56.json").write_text(json.dumps(e, indent=1) + "\n", encoding="utf-8")
    for r in e["rows"]:
        print(f"{r['model']:18s} {r['role']:8s} {r['calls']:5d} calls  " + "  ".join(f"{k} ${r['usd'][k]:.2f}" for k in KEYS))
    print("total   " + "  ".join(f"{k} ${e['total'][k]:.2f}" for k in KEYS))
    print("Google  " + "  ".join(f"{k} ${e['google'][k]:.2f}" for k in KEYS))
    print(f"pause at ${K.PAUSE_USD:.0f}, stop at ${K.STOP_USD:.0f}, of which ${K.READER_RESERVE_USD:.0f} is kept for the readers")
