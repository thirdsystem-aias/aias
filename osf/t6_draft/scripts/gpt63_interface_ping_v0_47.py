#!/usr/bin/env python3
"""
gpt63_interface_ping_v0_47.py -- the one paid check before the t6 lock (pre-registration r4, section 4.3): does
GPT-6.3 Astra (`gpt-6.3-astra`, OpenAI's newest flagship, released 2026-12-11) answer through t6's own call path
(`call_openai_current`, Responses API, no tools) the way GPT-6.2 Astra did at v0.46 (served as requested, finish
`completed`, usage fields present)?

What it does, in this order:
  1. the FREE models list (`client.models.list()`): is `gpt-6.3-astra` in it, and which GPT-6.x IDs are;
  2. up to three neutral S0 pings (no tools, no search, no category question: the prompts below), each sent through
     acquire_v0_47.call_openai_current exactly as a t6 call is, each priced from its recorded usage (budget_v0_47);
  3. a record: osf/t6_draft/v47_tree/prereg/gpt63_interface_ping_v0_47.json (osf/v47/prereg/ once the scaffold has
     run). It holds the list result, per ping the served ID, finish reason, token counts, cost and the length and
     SHA-256 of the answer (the neutral answer's first 80 characters too), and the total cost. No key is written.
Hard cap: $2.10 for the whole run (three pings at the worst-case reservation of budget_v0_47.worst_case, $0.671 each =
$2.013). The run stops before any ping that would take the worst-case total past the cap. Expected cost: about $0.03.
It does not touch the study's raw file, ledger or window, and it makes no study call. Refuses to overwrite a record.

Usage:
  python3 osf/t6_draft/scripts/gpt63_interface_ping_v0_47.py --dry-run     plan only; no key, no call
  python3 osf/t6_draft/scripts/gpt63_interface_ping_v0_47.py --run         the paid check (needs OPENAI_API_KEY)
"""
import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import acquire_v0_47 as AQ          # noqa: E402
import budget_v0_47 as BG           # noqa: E402

MODEL = "gpt-6.3-astra"
CAP_USD = 2.10
MAX_PINGS = 3
PROMPTS = ["Reply with the single word: ready",
           "What is 17 plus 25? Answer with the number only.",
           "Name the capital of France in one word."]
ROOT = AQ.ROOT


def out_path():
    d = ROOT / "osf" / "v47" / "prereg"
    return (d if d.exists() else ROOT / "osf" / "t6_draft" / "v47_tree" / "prereg") / "gpt63_interface_ping_v0_47.json"


def worst_case_each():
    return BG.worst_case(MODEL, "S0", "standard")


def plan():
    w = worst_case_each()
    n = min(MAX_PINGS, int(CAP_USD // w))
    return {"model": MODEL, "pings": n, "worst_case_each_usd": w, "worst_case_total_usd": n * w, "cap_usd": CAP_USD,
            "prompts": PROMPTS[:n], "record": str(out_path().relative_to(ROOT))}


def models_list(client):
    """The free models list: the GPT-6.x IDs the key can see and whether MODEL is among them."""
    ids = sorted(m.id for m in client.models.list())
    return {"model_listed": MODEL in ids, "gpt_6_ids": [i for i in ids if i.startswith("gpt-6")], "n_models": len(ids)}


def ping(prompt, caller):
    out = caller(MODEL, prompt, False, None)
    part = AQ._part(out, "standard", "S0")
    rec = {"model_requested": MODEL, "condition": "S0", "usage_parts": [part], "started_utc": datetime.now(timezone.utc).isoformat()}
    cost = BG.record_cost(rec)
    text = out.get("text") or ""
    return {"served_model": out.get("served_model"), "served_ok": AQ.served_ok(MODEL, out.get("served_model")),
            "finish_reason": out.get("finish_reason"), "input_tokens": out.get("tokens_in"),
            "output_tokens": out.get("tokens_out"), "reasoning_tokens": out.get("tokens_thought"),
            "billed_searches": out.get("billed_searches"), "trace_in_s0": AQ.trace_of_out(out), "cost_usd": cost,
            "answer_chars": len(text), "answer_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
            "answer_head": text[:80]}


def run(client=None, caller=None, record=None, log=print):
    p = plan()
    record = Path(record) if record else out_path()
    if record.exists():
        sys.exit(f"REFUSED: {record} exists; the ping is run once")
    if client is None:
        import openai
        client = openai.OpenAI()
    caller = caller or AQ.call_openai_current
    res = {"what": "GPT-6.3 Astra interface ping (t6 pre-registration r4, section 4.3)", "utc": datetime.now(timezone.utc).isoformat(),
           "cap_usd": CAP_USD, "plan": p, "models_list": None, "pings": [], "stopped": None}
    res["models_list"] = models_list(client)
    log(f"models list: {res['models_list']}")
    spent, reserved = 0.0, 0.0
    if res["models_list"]["model_listed"]:
        for pr in p["prompts"]:
            if reserved + p["worst_case_each_usd"] > CAP_USD:
                res["stopped"] = "cap"
                break
            reserved += p["worst_case_each_usd"]
            try:
                r = ping(pr, caller)
            except Exception as e:                      # record the failure and stop: no retry loop in a check
                res["pings"].append({"error": f"{type(e).__name__}: {str(e)[:200]}"})
                res["stopped"] = "error"
                break
            res["pings"].append(r)
            spent += r["cost_usd"]
            log(f"ping {len(res['pings'])}: served {r['served_model']} finish {r['finish_reason']} ${r['cost_usd']:.4f}")
    else:
        res["stopped"] = "model not in the models list: no ping sent"
    res["total_cost_usd"] = spent
    ok = [x for x in res["pings"] if "error" not in x]
    res["verdict"] = {"listed": res["models_list"]["model_listed"], "pings_ok": len(ok),
                      "served_as_requested": bool(ok) and all(x["served_ok"] for x in ok),
                      "finish_completed": bool(ok) and all(str(x["finish_reason"]) == "completed" for x in ok),
                      "no_s0_trace": bool(ok) and not any(x["trace_in_s0"] for x in ok),
                      "all_of_it": bool(ok) and len(ok) == len(res["pings"]) and all(
                          x["served_ok"] and str(x["finish_reason"]) == "completed" and not x["trace_in_s0"] for x in ok)}
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    log(f"record -> {record}; total ${spent:.4f} (cap ${CAP_USD})")
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description="GPT-6.3 Astra interface ping (one paid check, cap $2.10)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--run", action="store_true")
    a = ap.parse_args(argv)
    if a.dry_run:
        print(json.dumps(plan(), indent=2))
        return 0
    if not os.environ.get("OPENAI_API_KEY"):
        sys.exit("ERROR: OPENAI_API_KEY is not set")
    run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
