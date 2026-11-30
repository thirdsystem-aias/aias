#!/usr/bin/env python3
"""
cost_t6_draft.py -- AIAS(TM) t6 repeat wave (target 2027-02-12), pre-registration DRAFT r0/r1, cost section.
Sends nothing; no model is called. A thin wrapper over the LOCKED t5 cost code (osf/v45/scripts, tag
v0.45-prereg-r1), so every figure comes from the same functions t5's r1 estimate used:

  (1) N3 repeat (claude-fable-5-2 Batch, gpt-6-astra standard, gemini-4-argon standard), 876 calls:
      reestimate_t4_v0_45.estimate() on t4's locked raw file (usage fields only; SHA-256 checked by that script),
      with the price date moved from 2026-12-03 to 2027-02-12. Prices: budget_v0_45 (as locked), re-read on the
      vendors' pages 2026-11-30 and unchanged for these three models.
  (2) Newest-flagship arm, OpenAI gpt-6.2-astra (standard, synchronous): PROXY = t4's recorded gpt-6-astra usage
      (same calls, tokens and searches) priced at gpt-6.2-astra's list price ($8 / $40 per 1M tokens, web search
      $10 per 1,000; OpenAI pricing page read 2026-11-30). No gpt-6.2-astra usage exists in the repo; the proxy is
      labelled as such. Central = sum at that price; high = per question type the 90th percentile x calls x 1.10
      (the t5 r1 rule).
  (3) Current-arm Anthropic model claude-opus-5-5 (Batch): cost_estimate_v0_45.cost_of() on its own measured
      v0.39 basis (osf/v39/data/v39_raw.json), wave date t6 -- the basis t5's r0 used for its "Claude Opus 5.5
      continuity arm" row.
  Judge reserve: budget_v0_45.JUDGE_RESERVE_USD ($2.50) is kept as in t5 (t6 codes 72 answers with the J1 winner;
  no new parity run unless the judge changes).
Usage: python3 osf/t6_draft/scripts/cost_t6_draft.py [--json OUT] [--txt OUT]
"""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
V45 = HERE.parents[1] / "v45" / "scripts"
sys.path.insert(0, str(V45))
import budget_v0_45 as BG            # noqa: E402
import reestimate_t4_v0_45 as RE     # noqa: E402
import cost_estimate_v0_45 as CE     # noqa: E402

T6_DATE = "2027-02-12T12:00:00+00:00"
NEW_GPT = "gpt-6.2-astra"
NEW_GPT_PRICES = {"standard": (8.0, 40.0), "batch": (4.0, 20.0)}   # OpenAI pricing page, read 2026-11-30
QTYPES = ("B-S0", "A-yn", "A-open", "B-S1")


def n3_repeat(lines):
    RE.T5_DATE = T6_DATE           # same method, t6 price date
    return RE.estimate(lines)


def gpt62_proxy(lines):
    BG.TOKEN_PRICES[NEW_GPT] = dict(NEW_GPT_PRICES)
    BG.PROVIDER[NEW_GPT] = "openai"
    calls = defaultdict(list)
    for r in lines:
        if r["model_requested"] == "gpt-6-astra":
            calls[r["call_id"]].append(r)
    per = []
    for rs in calls.values():
        usd = sum(BG.part_cost(NEW_GPT, p, T6_DATE) for r in rs for p in (r["usage_parts"] or []))
        per.append({"block": RE.block_of(rs[0]), "qtype": RE.qtype(rs[0]), "usd": usd})
    p90 = {q: RE._p90([c["usd"] for c in per if c["qtype"] == q]) for q in QTYPES}
    blocks = []
    for label, *_ in RE.BLOCKS:
        cs = [c for c in per if c["block"] == label]
        blocks.append({"block": label, "calls": len(cs), "central": sum(c["usd"] for c in cs),
                       "high": sum(p90[c["qtype"]] for c in cs) * RE.RESEND_HIGH})
    return {"model": NEW_GPT, "basis": "t4 gpt-6-astra recorded usage priced at gpt-6.2-astra list prices (proxy)",
            "p90_per_call": p90, "blocks": blocks}


def opus_current_arm():
    basis = CE.load_basis()
    out = {}
    designs = {"B S0 x3 (90 calls)": [("claude-opus-5-5", "batch", "B", "S0", 3)],
               "B S0 x3 + A S0 x1 (202 calls)": CE.cells([("claude-opus-5-5", "batch")], 3, 0, 1),
               "full t4 design (292 calls)": CE.cells([("claude-opus-5-5", "batch")])}
    for name, d in designs.items():
        c = CE.cost_of(d, basis, "t6")
        out[name] = {"calls": c["calls"], "central": c["central"], "high": c["high"]}
    return out


def sums(blocks, which):
    return {k: sum(b[k] for b in blocks if b["block"][0] in which) for k in ("calls", "central", "high")}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=None)
    ap.add_argument("--txt", default=None)
    a = ap.parse_args(argv)
    lines = RE.usage_lines(RE.read_t4_bytes())
    n3 = n3_repeat(lines)
    g = gpt62_proxy(lines)
    o = opus_current_arm()
    R = BG.JUDGE_RESERVE_USD
    L = [f"t6 price date {T6_DATE[:10]}; judge reserve ${R:.2f}; t4 raw re-priced on its own dates: "
         f"${n3['checks']['recorded_calls_usd']:.4f} recorded, max line diff {n3['checks']['max_abs_recorded_minus_repriced_t4']:.2e}",
         "\n== (1) N3 repeat, by block (central / high; cumulative incl. reserve)"]
    for r in n3["blocks"]:
        L.append(f"  {r['block']:13s} {r['calls']:4d}  ${r['central']:6.2f} / ${r['high']:6.2f}   cum "
                 f"${r['cumulative_central']:6.2f} / ${r['cumulative_high']:6.2f}")
    t = n3["totals"]
    L.append(f"  N3 total {t['calls']} calls ${t['central']:.2f} / ${t['high']:.2f}; with reserve "
             f"${t['central_with_reserve']:.2f} / ${t['high_with_reserve']:.2f}")
    for m, pm in n3["per_model"].items():
        L.append(f"    {m:17s} ${pm['t5_central_usd']:6.2f} / ${pm['t5_high_usd']:6.2f}")
    L.append(f"\n== (2) {NEW_GPT} arm, PROXY ({g['basis']})")
    for r in g["blocks"]:
        L.append(f"  {r['block']:13s} {r['calls']:4d}  ${r['central']:6.2f} / ${r['high']:6.2f}")
    s0, s1, al = sums(g["blocks"], "1234"), sums(g["blocks"], "567"), sums(g["blocks"], "1234567")
    L.append(f"  S0 blocks 1-4: {s0['calls']} calls ${s0['central']:.2f} / ${s0['high']:.2f}; S1 blocks 5-7: "
             f"{s1['calls']} calls ${s1['central']:.2f} / ${s1['high']:.2f}; all: ${al['central']:.2f} / ${al['high']:.2f}")
    L.append("\n== (3) claude-opus-5-5 current arm, Batch, v0.39 basis")
    for k, v in o.items():
        L.append(f"  {k:30s} ${v['central']:6.2f} / ${v['high']:6.2f}")
    n3s0 = sums(n3["blocks"], "1234")
    b0 = sums(g["blocks"], "123")
    ob = o["B S0 x3 (90 calls)"]
    L.append(f"  gpt-6.2-astra B S0 blocks 1-3 only: {b0['calls']} calls ${b0['central']:.2f} / ${b0['high']:.2f}")
    L.append("\n== designs (central / high, incl. reserve)")
    designs = {
        "D5 N3 + gpt-6.2-astra B S0 x3 + opus-5-5 B S0 x3": (t["central"] + R + b0["central"] + ob["central"],
                                                            t["high"] + R + b0["high"] + ob["high"]),
        "D5 cumulative after N3 blocks 1-4 and both arms": (n3s0["central"] + R + b0["central"] + ob["central"],
                                                           n3s0["high"] + R + b0["high"] + ob["high"]),
        "D0 N3 repeat only (t5's design)": (t["central"] + R, t["high"] + R),
        "D1 N3 repeat + gpt-6.2-astra S0 blocks 1-4": (t["central"] + R + s0["central"], t["high"] + R + s0["high"]),
        "D2 D1 + opus-5-5 B S0 x3": (t["central"] + R + s0["central"] + o["B S0 x3 (90 calls)"]["central"],
                                     t["high"] + R + s0["high"] + o["B S0 x3 (90 calls)"]["high"]),
        "D3 D1 + opus-5-5 B S0 x3 + A S0 x1": (t["central"] + R + s0["central"] + o["B S0 x3 + A S0 x1 (202 calls)"]["central"],
                                              t["high"] + R + s0["high"] + o["B S0 x3 + A S0 x1 (202 calls)"]["high"]),
        "D4 N3 + gpt-6.2-astra full design": (t["central"] + R + al["central"], t["high"] + R + al["high"]),
        "N3 S0 blocks 1-4 only + reserve": (n3s0["central"] + R, n3s0["high"] + R),
    }
    for k, (c, h) in designs.items():
        L.append(f"  {k:45s} ${c:7.2f} / ${h:7.2f}")
    # D5 in collection order: N3 blocks 1-4, block 4x (both extra arms, B S0 x3), N3 blocks 5-7; same guard rules.
    order = [dict(r) for r in n3["blocks"][:4]]
    order.append({"block": "4x extra arms B-S0 x3", "calls": b0["calls"] + ob["calls"],
                  "central": b0["central"] + ob["central"], "high": b0["high"] + ob["high"]})
    order += [dict(r) for r in n3["blocks"][4:]]
    L.append("\n== D5 by block, collection order (cumulative incl. reserve); $80 pause and block-5 projection")
    d5_guard = {}
    for lvl in ("central", "high"):
        cum, pause = R, None
        for r in order:
            start, cum = cum, cum + r[lvl]
            r[f"cum_{lvl}"] = cum
            if pause is None and cum >= BG.PAUSE_AT_USD:
                pause = r["block"]
            if r["block"].startswith("5 "):
                proj = cum + 2 * r[lvl]
                d5_guard[lvl] = {"pause_80_in_block": pause, "spend_after_block_5": cum, "projected": proj,
                                 "projection_pauses": proj > BG.BUDGET_CAP_USD}
        d5_guard[lvl]["pause_80_in_block"] = pause
    for r in order:
        L.append(f"  {r['block']:22s} {r['calls']:4d}  ${r['central']:6.2f} / ${r['high']:6.2f}   cum "
                 f"${r['cum_central']:6.2f} / ${r['cum_high']:6.2f}")
    for lvl, gd in d5_guard.items():
        L.append(f"  {lvl}: $80 pause in block {gd['pause_80_in_block']}; after block 5 ${gd['spend_after_block_5']:.2f}, "
                 f"projected ${gd['projected']:.2f} -> {'PAUSE' if gd['projection_pauses'] else 'no pause'}")
    text = "\n".join(L) + "\n"
    print(text, end="")
    res = {"t6_price_date": T6_DATE, "judge_reserve_usd": R, "n3": {"blocks": n3["blocks"], "totals": t,
           "per_model": n3["per_model"], "guard": n3["guard"], "checks": n3["checks"]}, "gpt_6_2_astra_proxy": g,
           "opus_5_5": o, "d5_blocks": order, "d5_guard": d5_guard, "designs": {k: {"central": c, "high": h} for k, (c, h) in designs.items()},
           "prices_new": {NEW_GPT: NEW_GPT_PRICES}, "source_scripts": ["osf/v45/scripts/reestimate_t4_v0_45.py",
           "osf/v45/scripts/cost_estimate_v0_45.py", "osf/v45/scripts/budget_v0_45.py"]}
    if a.json:
        Path(a.json).write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    if a.txt:
        Path(a.txt).write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
