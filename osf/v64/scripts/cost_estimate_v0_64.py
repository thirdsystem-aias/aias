#!/usr/bin/env python3
"""
cost_estimate_v0_64.py -- AIAS(TM) v0.64 cost estimate (r2, section 4.6). No model is called; no network.

Reproduces the table of the text (US$1.23 central / 4.85 high / 14.32 stress for 454 calls) from RECORDED USAGE FIELDS ONLY
(input, output and thinking token counts; never answer text):
  Part 1 blocks: v0.45's t5 S0 calls (Phase B 90, Phase A 112 per model) at tag v0.45-acquisition-locked
  Part 2 blocks: v0.46's choice calls (LIST 180, OPEN 72 per model) at the scored commit 33e3fbb0
priced at Meta's standard price (input 1.25 and output 4.25 US$ per million tokens; budget_v0_64.PRICE row).
Output counts include reasoning (Google's thinking tokens added; the others report reasoning inside output).
  central = mean over the three providers of the provider's per-call mean cost, +2% for re-sends
  high    = (largest provider 90th-percentile (linear interpolation, numpy default) input tokens, largest provider 90th-percentile output tokens), +10%
  stress  = the high input and three times the high output, +10%
Writes cost_estimate_v0_64.json / .txt beside it (prereg/). Usage: python3 cost_estimate_v0_64.py [--out-dir DIR]
"""
import argparse
import ast
import json
from decimal import Decimal, ROUND_HALF_UP
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import config_v0_64 as CFG   # noqa: E402

REPO = HERE.parents[2]
SRC45 = ("v0.45-acquisition-locked", "osf/v45/data/t5_raw.jsonl")
SRC46 = ("33e3fbb0", "osf/v46/data/v46_raw.jsonl")
P_IN, P_OUT = CFG.PRICE_USD_PER_M["input"] / 1e6, CFG.PRICE_USD_PER_M["output"] / 1e6
def r2(x):
    """US$ to cents, halves rounded up (as the draft's table)."""
    return float(Decimal(str(round(float(x), 6))).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


RESEND = {"central": 1.02, "high": 1.10, "stress": 1.10}
PCT_METHOD = "linear"    # numpy default; the independent review (W36) used it and gets 1.23 / 4.85 / 14.32
BLOCKS = [("M1-M3 Phase B S0", 90), ("M4 Phase A S0", 112), ("C1+C3 LIST", 180), ("C2 OPEN", 72)]
# Reproduction target (review W36 item 16): totals 1.23 / 4.85 / 14.32. The draft's table printed 4.86 for the high total
# (its blocks sum to 4.85) and 2.73 for C1+C3 stress (linear 90th percentiles give 2.74); the text of r2 carries the script's values.
LOCKED = {"central": [0.44, 0.37, 0.32, 0.10, 1.23], "high": [1.36, 2.23, 0.97, 0.29, 4.85],
          "stress": [4.07, 6.66, 2.74, 0.85, 14.32]}


def load(ref, path):
    raw = subprocess.run(["git", "-C", str(REPO), "show", f"{ref}:{path}"], check=True, capture_output=True).stdout.decode()
    last = {}
    for line in raw.splitlines():
        r = json.loads(line)
        if r.get("status") == "ok":
            last[r["call_id"]] = r
    return list(last.values())


def tokens(r):
    """(input, output incl. reasoning) from the usage fields only."""
    parts = r.get("usage_parts")
    if isinstance(parts, str):
        parts = ast.literal_eval(parts)
    google = r.get("provider") == "google"
    if parts:
        i = sum(p.get("input_tokens") or 0 for p in parts)
        o = sum((p.get("output_tokens") or 0) + ((p.get("thinking_tokens") or 0) if google else 0) for p in parts)
    else:
        i = r.get("input_tokens") or 0
        o = (r.get("output_tokens") or 0) + ((r.get("thinking_tokens") or 0) if google else 0)
    return int(i), int(o)


def groups():
    a, b = load(*SRC45), load(*SRC46)
    sel = {
        "M1-M3 Phase B S0": [r for r in a if r["phase"] == "B" and r["condition"] == "S0"],
        "M4 Phase A S0": [r for r in a if r["phase"] == "A" and r["condition"] == "S0"],
        "C1+C3 LIST": [r for r in b if r.get("part") == "choice" and r["condition"] == "LIST"],
        "C2 OPEN": [r for r in b if r.get("part") == "choice" and r["condition"] == "OPEN"]}
    out = {}
    for name, rows in sel.items():
        by = {}
        for r in rows:
            by.setdefault(r["provider"], []).append(tokens(r))
        out[name] = by
    return out


def block_costs(by, n, pct):
    prov = sorted(by)
    cen = np.mean([np.mean([i * P_IN + o * P_OUT for i, o in by[p]]) for p in prov]) * n * RESEND["central"]
    hi_in = max(np.percentile([i for i, _ in by[p]], pct, method=PCT_METHOD) for p in prov)
    hi_out = max(np.percentile([o for _, o in by[p]], pct, method=PCT_METHOD) for p in prov)
    high = (hi_in * P_IN + hi_out * P_OUT) * n * RESEND["high"]
    stress = (hi_in * P_IN + 3 * hi_out * P_OUT) * n * RESEND["stress"]
    return {"central": cen, "high": high, "stress": stress}, {"providers": prov, "calls_per_provider": {p: len(by[p]) for p in prov},
                                                              "p90_input": float(hi_in), "p90_output": float(hi_out)}


def estimate(pct=90):
    g = groups()
    rows, tot = [], {"central": 0.0, "high": 0.0, "stress": 0.0}
    for name, n in BLOCKS:
        c, info = block_costs(g[name], n, pct)
        rows.append({"block": name, "calls": n, **{k: r2(v) for k, v in c.items()}, **info})
        for k in tot:
            tot[k] += c[k]
    return {"percentile": pct, "blocks": rows, "total_calls": sum(n for _, n in BLOCKS),
            "total": {k: r2(v) for k, v in tot.items()}, "judge_reserve_usd": CFG.JUDGE_RESERVE_USD,
            "sources": {"part1": f"git {SRC45[0]}:{SRC45[1]}", "part2": f"git {SRC46[0]}:{SRC46[1]}"},
            "price_usd_per_m": CFG.PRICE_USD_PER_M}


def compare(est):
    """Every block cell and every total must equal LOCKED (the reviewed values; see the note at LOCKED)."""
    res, ok = {}, True
    for lv in ("central", "high", "stress"):
        got = [r[lv] for r in est["blocks"]] + [est["total"][lv]]
        blocks_ok = got[:4] == LOCKED[lv][:4]
        tot_diff = round(got[4] - LOCKED[lv][4], 2)
        res[lv] = {"reproduced": got, "locked": LOCKED[lv], "blocks_match": blocks_ok, "total_diff_usd": tot_diff,
                   "total_exact": tot_diff == 0}
        ok = ok and blocks_ok and tot_diff == 0
    return res, ok


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--out-dir", default=str(HERE.parent / "prereg"))
    a = ap.parse_args()
    est = estimate()
    est["comparison_with_draft"], est["reproduces_draft"] = compare(est)
    d = Path(a.out_dir)
    d.mkdir(parents=True, exist_ok=True)
    (d / "cost_estimate_v0_64.json").write_text(json.dumps(est, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = [f"{r['block']:20s} {r['calls']:4d} calls  central {r['central']:6.2f}  high {r['high']:6.2f}  stress {r['stress']:6.2f}"
             for r in est["blocks"]]
    lines.append(f"{'Muse Spark calls':20s} {est['total_calls']:4d} calls  central {est['total']['central']:6.2f}  "
                 f"high {est['total']['high']:6.2f}  stress {est['total']['stress']:6.2f}")
    lines.append(f"reproduces the draft table (every block and the totals 1.23 / 4.85 / 14.32): {est['reproduces_draft']}; total differences {({k: v['total_diff_usd'] for k, v in est['comparison_with_draft'].items()})}")
    (d / "cost_estimate_v0_64.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if est["reproduces_draft"] else 1


if __name__ == "__main__":
    sys.exit(main())
