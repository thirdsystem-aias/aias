#!/usr/bin/env python3
"""cost_estimate_v0_85.py -- calls x tokens x list price. Output tokens, thinking included, are what the same three models used on this program's
short questions: low v0.72 (a few names), expected v0.71 (one bank for a described need), high as if every call
ran as long as the longest tenth of v0.71. --write   prereg/cost_estimate_v0_85.json"""
import json
import sys

import budget_v0_85 as BG
import config_v0_85 as K

OUT = {"claude-fable-5-2": (64, 331, 494), "gpt-6-astra": (100, 182, 303), "gemini-4-carbon": (515, 819, 1175)}


def main():
    ps = [json.loads(x) for x in (K.PREREG / "probes_v0_85.jsonl").read_text(encoding="utf-8").splitlines()]
    tin, rows = sum(len(p["prompt"]) / 3.8 + 12 for p in ps) / len(ps), []
    for p in K.PANEL:
        pin, pout = BG.prices(p["model_id"], p["mode"])
        rows.append({"model": p["model_id"], "calls": len(ps), "input_tokens": round(tin), "output_tokens": OUT[p["model_id"]], "usd_per_million": [pin, pout], "usd": [round(len(ps) * (tin * pin + x * pout) / 1e6, 2) for x in OUT[p["model_id"]]]})
    t = [round(sum(r["usd"][i] for r in rows), 2) for i in range(3)]
    hold = sum(K.MAX_BATCH * BG.worst_case(p["model_id"], "S0", "batch") if p["mode"] == "batch" else 2 * BG.worst_case(p["model_id"], "S0") for p in K.PANEL)
    return {"rows": rows, "total": {"low": t[0], "expected": t[1], "high": t[2], "central": t[1]}, "pause_usd": K.PAUSE_USD, "hard_stop_usd": K.STOP_USD, "most_held_at_once_usd": round(hold, 2)}


if __name__ == "__main__":
    d = main()
    print(d["total"], [(r["model"], r["usd"]) for r in d["rows"]], "held at most", d["most_held_at_once_usd"])
    if "--write" in sys.argv:
        (K.PREREG / "cost_estimate_v0_85.json").write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
