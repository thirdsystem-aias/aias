#!/usr/bin/env python3
"""cost_estimate_v1_02.py -- calls x tokens x list price. Output tokens a call, hidden thinking included: a guess that lies between a name alone
(v0.71) and a free answer (v0.75). The first step measures the real length. --write"""
import json
import sys

import budget_v1_02 as BG
import build_v1_02 as B
import config_v1_02 as K

OUT = {"claude-fable-5-2": (180, 450, 900), "gpt-6-astra": (150, 230, 450), "gemini-4-carbon": (650, 1000, 1950)}


def main():
    ps, rows = B.probes(), []
    for st in "12":
        q = [p for p in ps if p["phase"] == st]
        tin = sum(len(p["prompt"]) / 3.5 + 12 for p in q) / len(q)
        for m in K.PANEL:
            pin, pout = BG.prices(m["model_id"], m["mode"], "2027-01-01")
            rows.append({"stage": st, "model": m["model_id"], "calls": len(q), "input_tokens": round(tin), "output_tokens": list(OUT[m["model_id"]]), "usd": [round(len(q) * (tin * pin + x * pout) / 1e6, 2) for x in OUT[m["model_id"]]]})
    by = {s: [round(sum(r["usd"][i] for r in rows if r["stage"] == s), 2) for i in range(3)] for s in "12"}
    t = [round(by["1"][i] + by["2"][i], 2) for i in range(3)]
    return {"rows": rows, "by_stage_low_expected_high": by, "total": {"low": t[0], "expected": t[1], "high": t[2]}, "pause_usd": K.PAUSE_USD, "hard_stop_usd": K.STOP_USD}


if __name__ == "__main__":
    d = main()
    print(d["by_stage_low_expected_high"], d["total"])
    if "--write" in sys.argv:
        (K.PREREG / "cost_estimate_v1_02.json").write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
