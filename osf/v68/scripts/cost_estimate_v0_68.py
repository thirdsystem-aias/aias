#!/usr/bin/env python3
"""cost_estimate_v0_68.py -- calls x tokens x list price, from recorded usage (usage fields only; no answer text is read).

Newest models: the same 30 questions, search off, at the fifth wave (90 answers a model). Gemini 4 Carbon was not asked them:
its visible answer is taken from Gemini 4 Argon's and its thinking from Carbon's own 435 answers in study v1.29.
Older models: the same questions on December 3 (30 answers a model), when answers were capped at 1,024 or 2,048 tokens;
their length is multiplied by 1.5 (expected) and by 3 (high), since this study lifts the cap.
Low: mean tokens x 0.8. Expected: mean tokens. High: 90th percentile x 1.10 for repeats.
"""
import csv
import io
import json
from collections import defaultdict

import budget_v0_68 as BG
import config_v0_68 as K
from lock_v0_68 import git_bytes


def pct(v, q):
    v = sorted(v)
    return v[min(len(v) - 1, int(q * len(v)))]


def main():
    out, tin = defaultdict(list), defaultdict(list)
    for x in git_bytes(*K.T5_RAW[:2]).decode("utf-8").splitlines():
        r = json.loads(x)
        if r["phase"] == "B" and r["condition"] == "S0" and r["status"] == "ok":
            out[r["model_requested"]].append(r["output_tokens"])
            tin[r["model_requested"]].append(r["input_tokens"])
    for r in csv.DictReader(io.StringIO(git_bytes(K.L5[0], K.L5[1] + "/v48_provenance.csv").decode("utf-8"))):
        if r["phase"] == "B":
            out[r["alias"]].append(int(r["output_tokens"] or 0) + int(r["thinking_tokens"] or 0))
            tin[r["alias"]].append(int(r["input_tokens"] or 0))
    think = {"mean": 794, "p90": 1073}          # Carbon, v1.29: 435 answers (token counts recorded there)
    rows, tot = [], dict.fromkeys(("low", "expected", "high"), 0.0)
    for p in K.PANEL:
        m = p["model_id"]
        src = "gemini-4-argon" if m == "gemini-4-carbon" else m
        o, i, add = out[src], sum(tin[src]) / len(tin[src]), think if m == "gemini-4-carbon" else {"mean": 0, "p90": 0}
        old = any(m in s for s in K.OLD_SEATS)
        mean, p90 = sum(o) / len(o) + add["mean"], pct(o, 0.9) + add["p90"]
        toks = {"low": 0.8 * mean, "expected": mean * (1.5 if old else 1), "high": p90 * 1.10 * (3 if old else 1)}
        pin, pout = BG.prices(m, p["mode"])
        n = K.N_PROBES * K.RUNS
        usd = {k: n * (i * pin + v * pout) / 1e6 for k, v in toks.items()}
        for k in tot:
            tot[k] += usd[k]
        rows.append({"model": m, "mode": p["mode"], "calls": n, "input_tokens": round(i), "output_tokens": {k: round(v) for k, v in toks.items()},
                     "usd_per_million": [pin, pout], "usd": {k: round(v, 2) for k, v in usd.items()}, "based_on_answers": len(o)})
    hold = sum(K.MAX_BATCH * BG.worst_case(p["model_id"], "S0", "batch") if p["mode"] == "batch" else 2 * BG.worst_case(p["model_id"], "S0") for p in K.PANEL)
    res = {"rows": rows, "total": {**{k: round(v, 2) for k, v in tot.items()}, "central": round(tot["expected"], 2)},
           "pause_usd": K.PAUSE_USD, "hard_stop_usd": K.STOP_USD, "most_held_at_once_usd": round(hold, 2)}
    (K.PREREG / "cost_estimate_v0_68.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    print("| Model | Calls | Input tokens | Output tokens, low / expected / high | $ per million, in / out | Low | Expected | High |\n|---|---|---|---|---|---|---|---|")
    for r in rows:
        t, u = r["output_tokens"], r["usd"]
        print(f"| {r['model']} ({r['mode']}) | {r['calls']} | {r['input_tokens']} | {t['low']:,} / {t['expected']:,} / {t['high']:,} | {r['usd_per_million'][0]:g} / {r['usd_per_million'][1]:g} | ${u['low']:.2f} | ${u['expected']:.2f} | ${u['high']:.2f} |")
    t = res["total"]
    print(f"| **Total** | **{K.N_CALLS:,}** | | | | **${t['low']:.2f}** | **${t['expected']:.2f}** | **${t['high']:.2f}** |\n\nmost held at once: ${hold:.2f}")


if __name__ == "__main__":
    main()
