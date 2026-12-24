#!/usr/bin/env python3
"""cost_estimate_v1_44.py -- calls x cost of an answer, from recorded usage (usage fields only; no answer text is read).

v0.68 asked the same seven models with the same limits on December 23, 2026: 144 answers a model in skincare and makeup, 72 in premium spirits.
Low       the 24 questions at v0.75's planned (expected) length for the newest models; everything else as in Expected
Expected  every answer as long as v0.68's mean in its category (hotels and car insurance: skincare and makeup)
High      every answer as long as v0.68's 90th percentile in its category, which can't happen on average
Bound     the longer of that and v0.75's planned high length (older models: twice v0.68's mean). It passes the stop; the text says what would be cut
"""
import json
from collections import defaultdict

import budget_v1_44 as BG
import build_v1_44 as BD
import config_v1_44 as K

# tokens in; out: v0.75's plan, and the longest planned
PLAN = {"claude-fable-5-2": (90, 700, 1300), "gpt-6-astra": (65, 450, 850), "gemini-4-carbon": (75, 1800, 2900),
        "claude-opus-4-5": (75, None, 600), "gpt-4o": (65, None, 600), "gpt-4o-mini": (65, None, 720), "gemini-2.5-flash-lite": (65, None, 2400)}


def p90(v):
    v = sorted(v)
    return v[min(len(v) - 1, int(0.9 * len(v)))]


def recorded():
    """{(model, kind of category): [USD an answer]}, {the same: [tokens out]}"""
    usd, tok = defaultdict(list), defaultdict(list)
    for x in BD.show(*K.V68_RAW).decode("utf-8").splitlines():
        r = json.loads(x)
        if r["substrate"] in K.V68_SUB and r["status"] == "ok":
            k = (r["model_requested"], "spirits" if r["substrate"] == "v23" else "others")
            usd[k].append(BG.record_cost(r))
            tok[k].append((r["output_tokens"] or 0) + ((r["thinking_tokens"] or 0) if r["provider"] == "google" else 0))
    return usd, tok


def main():
    usd, tok = recorded()
    probes, rows, tot = [json.loads(x) for x in (K.PREREG / "probes_v1_44.jsonl").read_text(encoding="utf-8").splitlines()], [], dict.fromkeys(("low", "expected", "high", "bound"), 0.0)
    for p in K.PANEL:
        m = p["model_id"]
        pin, pout = BG.prices(m, p["mode"], "2026-12-25")
        i, plan, top = PLAN[m]
        cost, u, n = lambda out: (i * pin + out * pout) / 1e6, dict.fromkeys(tot, 0.0), 0
        for q in probes:
            k, bank = (m, "spirits" if q["substrate"] == "v0.23" else "others"), q["frame_id"] == "bank"
            mean, hi, c = sum(usd[k]) / len(usd[k]), p90(usd[k]), sum(K.asked(m, q, r) for ph, _, r in K.BLOCKS if ph == q["phase"])
            n += c
            for name, v in (("low", cost(plan) if bank and plan else mean), ("expected", mean), ("high", hi), ("bound", max(hi, cost(top)) if bank else hi)):
                u[name] += c * v
        for k in tot:
            tot[k] += u[k]
        rows.append({"model": m, "mode": p["mode"], "calls": n, "tokens_out_v0_68": {c: [round(sum(tok[(m, c)]) / len(tok[(m, c)])), p90(tok[(m, c)])] for c in ("others", "spirits")},
                     "usd_per_million": [pin, pout], "usd": {k: round(v, 2) for k, v in u.items()}})
    t = {k: round(v, 2) for k, v in tot.items()}
    last = 2 * max(BG.worst_case(m, "S0") for m in K.OLD if not m.startswith("claude"))      # what the last calls, all of older models, have to reserve
    (K.PREREG / "cost_estimate_v1_44.json").write_text(json.dumps({"rows": rows, "total": {**t, "central": t["expected"]}, "pause_usd": K.PAUSE_USD, "hard_stop_usd": K.STOP_USD,
                                                                    "reserve_of_the_last_call_usd": round(last, 2)}, indent=1) + "\n", encoding="utf-8")
    for r in rows:
        print(r["model"], r["calls"], r["tokens_out_v0_68"], r["usd"])
    print(sum(r["calls"] for r in rows), K.N_CALLS, t, "last reserve", round(last, 2), "fits" if t["high"] + last <= K.STOP_USD else "DOES NOT FIT")


if __name__ == "__main__":
    main()
