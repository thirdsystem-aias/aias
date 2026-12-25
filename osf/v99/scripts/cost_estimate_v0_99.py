#!/usr/bin/env python3
"""cost_estimate_v0_99.py -- calls x cost of one call of the same models with five short names. Low and high are v0.80's own estimate (v0.73's average; v0.71's
longest tenth plus a quarter). Expected is what v0.80 paid, once prereg/size_v0_99.json holds it, and v0.80's estimate until then.
--write   prereg/cost_estimate_v0_99.json"""
import json
import sys

import config_v0_99 as K

CALL = {"claude-fable-5-2": (0.0032, 0.0075, 0.0126), "gpt-6-astra": (0.0049, 0.0058, 0.0105), "gemini-4-carbon": (0.0154, 0.0183, 0.0296)}


def main():
    c, e = len(K.CATEGORIES), len([x for x in K.EXTRA if x in K.CATEGORIES])
    parts = {"main": c * (K.N_PEOPLE + K.N_TWINS + 3 * K.N_EACH), "bare": c * K.N_BARE, "extra": e * K.N_MORE}
    per = {m: (v[0], K.USD_PER_CALL.get(m, v[1]), max(v[2], 1.6 * K.USD_PER_CALL.get(m, 0))) for m, v in CALL.items()}
    rows = [{"part": p, "calls": 3 * n, "usd": [round(sum(n * per[m][i] for m in K.MODELS), 2) for i in range(3)]} for p, n in parts.items()]
    t = [round(sum(r["usd"][i] for r in rows), 2) for i in range(3)]
    return {"rows": rows, "by_model": {m: [round(sum(parts.values()) * x, 2) for x in per[m]] for m in K.MODELS}, "from_v0_80_s_bill": bool(K.USD_PER_CALL),
            "total": {"low": t[0], "expected": t[1], "high": t[2], "central": t[1]}, "pause_usd": K.PAUSE_USD, "hard_stop_usd": K.STOP_USD}


if __name__ == "__main__":
    d = main()
    print(d["rows"], d["total"], d["by_model"])
    if "--write" in sys.argv:
        (K.PREREG / "cost_estimate_v0_99.json").write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
