#!/usr/bin/env python3
"""
cost_t6_r4.py -- AIAS(TM) t6 repeat wave (provisional v0.47), pre-registration r4, section 4.5. Sends nothing; no model is
called. Self-contained: it imports only the locked t5 cost helpers (osf/v45/scripts/reestimate_t4_v0_45.py, tag
v0.45-prereg-r1) and the t6 price table (budget_v0_47.py), and reads two public, locked files through `git show`, keeping
the usage fields only (never an answer text): t4's raw file at tag v0.42-acquisition-locked and t5's raw file at tag
v0.45-acquisition-locked.

Design priced (r3 decision R2-D, unchanged): N3 = Claude Fable 5.2 (Batches), GPT-6 Astra (standard), Gemini 4 Carbon
(standard, S0 blocks only), blocks 1-7 in t5's order; block 4x last = the two extra arms (GPT-6.3 Astra standard, Claude
Opus 5.5 Batches) on Phase B x S0 x 3 runs (180 calls). 966 calls.

Bases. Two bases, each re-priced at t6 prices (2027-02-12): t4's recorded usage (v0.42) and t5's recorded usage (v0.45, the
more recent measurement: 876 of 876 answered, collected 2026-12-03). Central = the basis's usage parts re-priced; high =
per model x question type the 90th percentile of per-call cost x calls x 1.10 (the t5 r1 rule). The headline figure is the
t5 basis; the t4 basis is reported beside it.
  Google's slot: Gemini 4 Argon's S0 line scaled by the measured Carbon/Argon ratios of study v0.49's length check
  (1.827 central, 1.895 high; 12 search-off calls; osf/v49/prereg/cost_carbon_r4_out.txt at tag v0.49-prereg-r1). Carbon's
  S1 calls are not made, so no search-on ratio enters.
  GPT-6.3 Astra arm: PROXY = the basis's recorded gpt-6-astra usage on Phase B x S0 priced at $8 / $40 (no GPT-6.3 Astra
  usage exists in the repository; the interface check is a separate record). Claude Opus 5.5 arm: PROXY = the basis's
  recorded Claude Fable 5.2 usage on Phase B x S0 priced at Opus 5.5's Batches prices ($2 / $10); both are labelled as proxies.
  Judge reserve $2.50 as in t5.
Outputs: the JSON read by acquire_v0_47.py --dry-run (designs, first key = the headline) and a text table.
Usage: python3 osf/t6_draft/scripts/cost_t6_r4.py [--json OUT] [--txt OUT]
"""
import argparse
import hashlib
import json
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "osf" / "v45" / "scripts"))
import budget_v0_47 as BG            # noqa: E402
import reestimate_t4_v0_45 as RE     # noqa: E402

T6_DATE = "2027-02-12T12:00:00+00:00"
RATIO_CENTRAL, RATIO_HIGH = 1.827, 1.895
GOOGLE_T45 = "gemini-4-argon"
GPT_ARM, OPUS_ARM = "gpt-6.3-astra", "claude-opus-5-5"
T5_TAG, T5_RAW = "v0.45-acquisition-locked", "osf/v45/data/t5_raw.jsonl"
RESEND_HIGH = RE.RESEND_HIGH
QTYPES = ("B-S0", "A-yn", "A-open", "B-S1")


def read_basis(which):
    if which == "t4":
        data = RE.read_t4_bytes()
    else:
        data = subprocess.run(["git", "-C", str(ROOT), "show", f"{T5_TAG}:{T5_RAW}"], capture_output=True, check=True).stdout
    return RE.usage_lines(data), hashlib.sha256(data).hexdigest()


def per_call(lines):
    calls = defaultdict(list)
    for r in lines:
        calls[r["call_id"]].append(r)
    out = {}
    for cid, rs in calls.items():
        r0 = rs[0]
        parts = [p for r in rs for p in (r["usage_parts"] or [])]
        out[cid] = {"model": r0["model_requested"], "block": RE.block_of(r0), "qtype": RE.qtype(r0), "parts": parts}
    return out


def price(model, parts):
    return sum(BG.part_cost(model, p, T6_DATE) for p in parts)


def line_for(calls, model_basis, price_model, blocks_keep=None, scale=1.0, qkeep=None):
    """Cost rows per block for the calls of `model_basis`, priced as `price_model` (a proxy re-prices another model's usage)."""
    cs = [c for c in calls.values() if c["model"] == model_basis and (qkeep is None or c["qtype"] in qkeep)]
    for c in cs:
        c["_u"] = price(price_model, c["parts"]) * scale
    p90 = {}
    for q in QTYPES:
        v = [c["_u"] for c in cs if c["qtype"] == q]
        p90[q] = RE._p90(v) if v else 0.0
    rows = {}
    for c in cs:
        r = rows.setdefault(c["block"], {"calls": 0, "central": 0.0, "high": 0.0})
        r["calls"] += 1
        r["central"] += c["_u"]
        r["high"] += p90[c["qtype"]] * RESEND_HIGH
    return rows


def blocks_for(lines):
    calls = per_call(lines)
    fab = line_for(calls, "claude-fable-5-2", "claude-fable-5-2")
    gpt = line_for(calls, "gpt-6-astra", "gpt-6-astra")
    gem = line_for(calls, GOOGLE_T45, GOOGLE_T45)
    gpt63 = line_for(calls, "gpt-6-astra", GPT_ARM, qkeep=("B-S0",))
    opus = line_for(calls, "claude-fable-5-2", OPUS_ARM, qkeep=("B-S0",))
    rows = []
    for label, ph, cond, run in RE.BLOCKS:
        f, g, e = fab[label], gpt[label], gem.get(label, {"calls": 0, "central": 0.0, "high": 0.0})
        if cond == "S1":                       # Carbon's search-on calls are not made (R2-D)
            gc = gh = 0.0
            gn = 0
        else:
            gc, gh, gn = e["central"] * RATIO_CENTRAL, e["high"] * RATIO_HIGH, e["calls"]
        rows.append({"block": label, "calls": f["calls"] + g["calls"] + gn, "central": f["central"] + g["central"] + gc,
                     "high": f["high"] + g["high"] + gh, "google_central": gc, "google_high": gh})
    s0b = [b for b in gpt63 if b[0] in "123"]
    arm = {"block": "4x extra arms B-S0 x3", "calls": sum(gpt63[b]["calls"] + opus[b]["calls"] for b in s0b),
           "central": sum(gpt63[b]["central"] + opus[b]["central"] for b in s0b),
           "high": sum(gpt63[b]["high"] + opus[b]["high"] for b in s0b), "google_central": 0.0, "google_high": 0.0,
           "gpt63_central": sum(gpt63[b]["central"] for b in s0b), "gpt63_high": sum(gpt63[b]["high"] for b in s0b),
           "opus_central": sum(opus[b]["central"] for b in s0b), "opus_high": sum(opus[b]["high"] for b in s0b)}
    rows.append(arm)
    for lvl in ("central", "high"):
        cum = BG.JUDGE_RESERVE_USD
        for r in rows:
            cum += r[lvl]
            r[f"cum_{lvl}"] = cum
    return rows


def guard(rows):
    out = {}
    n3 = [r for r in rows if not r["block"].startswith("4x")]
    for lvl in ("central", "high"):
        pause = next((r["block"] for r in rows if r[f"cum_{lvl}"] >= BG.PAUSE_AT_USD), None)
        stop = next((r["block"] for r in rows if r[f"cum_{lvl}"] >= BG.BUDGET_CAP_USD), None)
        b5 = next(r for r in rows if r["block"].startswith("5 "))
        proj = b5[f"cum_{lvl}"] + 2 * b5[lvl]
        n3_total = sum(r[lvl] for r in n3)
        # the N3 overrun (against this level's figure) at which the $80 pause moves into block 7: R + f x N3(1..7) >= 80
        f7 = (BG.PAUSE_AT_USD - BG.JUDGE_RESERVE_USD) / n3_total
        out[lvl] = {"total": rows[-1][f"cum_{lvl}"], "n3_total": n3_total, "pause_80_in_block": pause,
                    "hard_stop_100_in_block": stop, "after_block_5": b5[f"cum_{lvl}"], "projected_after_block_5": proj,
                    "projection_pauses": proj > BG.BUDGET_CAP_USD,
                    "n3_overrun_pct_that_puts_the_80_pause_inside_block_7": round(100 * (f7 - 1), 2),
                    "kept_if_stopped_at_100": [r["block"] for r in rows if r[f"cum_{lvl}"] <= BG.BUDGET_CAP_USD]}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=None)
    ap.add_argument("--txt", default=None)
    a = ap.parse_args(argv)
    res = {"t6_price_date": T6_DATE, "judge_reserve_usd": BG.JUDGE_RESERVE_USD,
           "ratios": {"central": RATIO_CENTRAL, "high": RATIO_HIGH, "source": "osf/v49/prereg/cost_carbon_r4_out.txt at v0.49-prereg-r1 (commit 40628432); 12 search-off Carbon calls"},
           "prices": {GPT_ARM: BG.TOKEN_PRICES[GPT_ARM], OPUS_ARM: BG.TOKEN_PRICES[OPUS_ARM],
                      "gemini-4-carbon": BG.TOKEN_PRICES["gemini-4-carbon"]}, "bases": {}, "designs": {}}
    L = [f"t6 price date {T6_DATE[:10]}; judge reserve ${BG.JUDGE_RESERVE_USD:.2f}; Carbon/Argon ratio {RATIO_CENTRAL} central, "
         f"{RATIO_HIGH} high; Google asked in S0 only (R2-D)"]
    for which in ("t5", "t4"):
        lines, sha = read_basis(which)
        rows = blocks_for(lines)
        g = guard(rows)
        res["bases"][which] = {"raw_sha256": sha, "lines": len(lines), "blocks": rows, "guard": g}
        c, h = rows[-1]["cum_central"], rows[-1]["cum_high"]
        res["designs"][f"r4 {which} basis: N3 (Carbon S0 only) + extra arms, block 4x last"] = {"central": c, "high": h}
        L.append(f"\n== {which} basis (raw SHA-256 {sha[:16]}..., {len(lines)} lines); cumulative includes the reserve")
        for r in rows:
            L.append(f"  {r['block']:22s} {r['calls']:4d}  ${r['central']:6.2f} / ${r['high']:6.2f}   cum "
                     f"${r['cum_central']:6.2f} / ${r['cum_high']:6.2f}   (Google ${r['google_central']:.2f} / ${r['google_high']:.2f})")
        x = rows[-1]
        L.append(f"  block 4x parts: GPT-6.3 Astra proxy ${x['gpt63_central']:.2f} / ${x['gpt63_high']:.2f}; Claude Opus 5.5 proxy "
                 f"${x['opus_central']:.2f} / ${x['opus_high']:.2f}")
        for lvl, v in g.items():
            L.append(f"  {lvl}: total ${v['total']:.2f} (N3 alone ${v['n3_total']:.2f}); $80 pause in block {v['pause_80_in_block']}; "
                     f"$100 reached in block {v['hard_stop_100_in_block']}; after block 5 ${v['after_block_5']:.2f}, projected "
                     f"${v['projected_after_block_5']:.2f} -> {'PAUSE' if v['projection_pauses'] else 'no pause'}; an N3 overrun of "
                     f"{v['n3_overrun_pct_that_puts_the_80_pause_inside_block_7']:.1f}% puts the $80 pause inside block 7")
            L.append(f"    blocks kept if the guard stops at $100: {', '.join(v['kept_if_stopped_at_100'])}")
    text = "\n".join(L) + "\n"
    print(text, end="")
    res["source_scripts"] = ["osf/v47/scripts/cost_t6_r4.py", "osf/v45/scripts/reestimate_t4_v0_45.py",
                             "osf/v47/scripts/budget_v0_47.py"]
    if a.json:
        Path(a.json).write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    if a.txt:
        Path(a.txt).write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
