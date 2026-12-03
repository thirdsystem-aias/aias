#!/usr/bin/env python3
"""v1.28 nit N6 (draft r1, lane C3b, Thu 2026-12-03): what re-asking v0.44's 48 category questions (432 calls, D5's
alternative) would cost at December standard prices, on v0.44's RECORDED Phase B token counts. Reads only the token,
cost and status fields of v0.44's raw record by git blob at 306af42 (SHA-256 pinned); no answer text is read.

Method: first find, per provider, the billing rule that reproduces v0.44's recorded cost_usd at the prices of its call
(Fable on the Batch API at $4/$20, GPT-6 Astra $10/$50, Gemini 4 Argon $2/$10 before Dec 1): output only, or output
plus thinking tokens. Then reprice with that rule at December standard prices (Fable $8/$40, Astra $10/$50, Argon
$4/$20). ESTIMATE: it assumes a re-ask would use as many tokens as the November answers did.
"""
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PIN = "4b4f06b5e653d0216d06a40212affd66f027ff1900a9fbeabc9777572c95825e"
NOV = {"claude-fable-5-2": (4.0, 20.0), "gpt-6-astra": (10.0, 50.0), "gemini-4-argon": (2.0, 10.0)}
DEC = {"claude-fable-5-2": (8.0, 40.0), "gpt-6-astra": (10.0, 50.0), "gemini-4-argon": (4.0, 20.0)}


def main():
    raw = subprocess.run(["git", "-C", str(ROOT), "show", "306af42:osf/v44/data/v44_raw.jsonl"], capture_output=True).stdout
    assert hashlib.sha256(raw).hexdigest() == PIN
    recs = [json.loads(x) for x in raw.decode("utf-8").splitlines() if x.strip()]
    b = [r for r in recs if r.get("phase") == "B"]
    out = {"phase_b_records": len(b), "answered": sum(r.get("status") == "ok" for r in b)}
    rule = {}
    for m in NOV:
        rs = [r for r in b if r["model_requested"] == m and r.get("cost_usd") is not None]
        rec = sum(float(r["cost_usd"]) for r in rs)
        pin, pout = NOV[m]
        a = sum((r["input_tokens"] or 0) * pin + (r["output_tokens"] or 0) * pout for r in rs) / 1e6
        t = sum((r["input_tokens"] or 0) * pin + ((r["output_tokens"] or 0) + (r["thinking_tokens"] or 0)) * pout
                for r in rs) / 1e6
        rule[m] = "output+thinking" if abs(t - rec) < abs(a - rec) else "output"
        out[m] = {"records_with_cost": len(rs), "recorded_usd": round(rec, 4), "repriced_nov_output_only": round(a, 4),
                  "repriced_nov_output_plus_thinking": round(t, 4), "rule": rule[m]}
    total = 0.0
    for m in DEC:
        rs = [r for r in b if r["model_requested"] == m]
        pin, pout = DEC[m]
        th = rule[m] == "output+thinking"
        c = sum((r["input_tokens"] or 0) * pin + ((r["output_tokens"] or 0) + ((r["thinking_tokens"] or 0) if th else 0))
                * pout for r in rs) / 1e6
        out[m]["december_standard_usd_estimate"] = round(c, 2)
        total += c
    out["december_standard_total_usd_estimate"] = round(total, 2)
    out["recorded_phase_b_total_usd"] = round(sum(float(r["cost_usd"]) for r in b if r.get("cost_usd") is not None), 2)
    (Path(__file__).resolve().parent / "phase_b_reask_cost_v1_28.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
