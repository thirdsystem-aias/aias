#!/usr/bin/env python3
"""cost_estimate_v0_80.py -- calls x recorded cost of one call of the same models.

Short answers (names only). Recorded averages a call: v0.71 (432 calls a model, a situation and three names) $0.0068 Claude, $0.0053 GPT, $0.0166 Gemini;
v0.73 (160 calls a model, five or ten names) $0.0032, $0.0049, $0.0154. Low is v0.73; expected is v0.71 plus a tenth for longer questions; high is v0.71's 90th percentile plus a quarter.
Today's six (running text): v0.44 and v0.45 for Claude and GPT; for Gemini 4 Carbon v0.75's status note, about $8 for 169 calls.
"""
import json

import config_v0_80 as K

SHORT = {"claude-fable-5-2": (0.0032, 0.0075, 0.0126), "gpt-6-astra": (0.0049, 0.0058, 0.0105), "gemini-4-carbon": (0.0154, 0.0183, 0.0296)}
LONG = {"claude-fable-5-2": (0.0139, 0.0176, 0.030), "gpt-6-astra": (0.0255, 0.0331, 0.055), "gemini-4-carbon": (0.033, 0.047, 0.070)}


def estimate(categories=len(K.CATEGORIES), questions=K.N_MAIN, bridge=len(K.BRIDGE)):
    n, b = categories * questions + bridge * 6, bridge * 6
    return [{"model": m, "short_calls": n, "long_calls": b, "usd": {k: round(n * s + b * g, 2) for k, s, g in zip(("low", "expected", "high"), SHORT[m], LONG[m])}} for m in K.MODELS]


if __name__ == "__main__":
    r = estimate()
    t = {k: round(sum(x["usd"][k] for x in r), 2) for k in ("low", "expected", "high")}
    (K.PREREG / "cost_estimate_v0_80.json").write_text(json.dumps({"rows": r, "total": {**t, "central": t["expected"]}, "pause_usd": K.PAUSE_USD, "hard_stop_usd": K.STOP_USD}, indent=1) + "\n", encoding="utf-8")
    for name, a in (("small: 12 categories x 36", (12, 36, 4)), ("medium: 16 x 48", (16, 48, 4)), ("large: 20 x 72", (20, 72, 4))):
        q = estimate(*a)
        print(name, "calls", sum(x["short_calls"] + x["long_calls"] for x in q), {k: round(sum(x["usd"][k] for x in q), 2) for k in ("low", "expected", "high")}, "Gemini", q[2]["usd"])
