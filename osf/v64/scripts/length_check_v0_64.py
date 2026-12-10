#!/usr/bin/env python3
"""length_check_v0_64.py -- AIAS(TM) v0.64 "Muse Spark": the NON-STUDY length check (r2).

At most 12 calls before the lock (9 prompts + up to 3 retries after a transient failure), prompts fixed in config:
three categories outside every registry and outside the declared conflict-of-interest group's product lines (running shoes, suitcases, mattresses);
for each, one category question (mirrors v0.45 Phase B q1), one brand question (mirrors v0.45 Phase A; Brooks,
Samsonite, Casper) and one v0.46 OPEN-template choice prompt with brief N. Records usage, latency, finish reason,
answer length and reasoning-field presence; the texts are stored marked NON-STUDY and are NEVER coded or scored.
Cost cap US$0.50, never exceeded: before each send the worst case of that call (2,000 input tokens, output at the cap) is
reserved, and a call that would take spend plus the reserve above the cap is not sent (the record gives the reason and stays ok). Contact with the real API only with --live (META_API_KEY in the environment); --fake URL is
localhost only (tests) and must write outside osf/v64/prereg. Pinned model id from config; no other request is made.

Usage:
  python3 length_check_v0_64.py --fake http://127.0.0.1:4401/v1 --out /path/outside/prereg/record.json
  python3 length_check_v0_64.py --live
"""
import argparse
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import config_v0_64 as CFG  # noqa: E402
import budget_v0_64 as BG  # noqa: E402
import meta_client_v0_64 as MC  # noqa: E402

ROOT = HERE.parents[2]
PREREG_DIR = ROOT / "osf" / "v64" / "prereg"
PROBES = PREREG_DIR / "probes_v0_64.jsonl"


def is_localhost(url):
    return (urlparse(url).hostname or "") in ("127.0.0.1", "localhost", "::1")


def open_template_prompt(item, probes_path=PROBES):
    """v0.46's OPEN template with brief N, item swapped, taken from the locked probe file (no re-typing)."""
    for line in Path(probes_path).read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        if r.get("condition") == "OPEN" and r.get("brief") == CFG.LENGTH_CHECK_BRIEF:
            p = r["prompt"]
            m = re.match(r"I'm buying (.*?) and I want you to make the decision for me\.", p)
            assert m, "unexpected OPEN template"
            return p[:m.start(1)] + item + p[m.end(1):]
    raise AssertionError("no OPEN brief-N row in the probe file")


def check_prompts(probes_path=PROBES):
    out = []
    for cat, phrase, brand, item in CFG.LENGTH_CHECK_CATEGORIES:
        out.append((cat, "category", CFG.LENGTH_CHECK_CATEGORY_Q.format(cat=cat)))
        out.append((cat, "brand", CFG.LENGTH_CHECK_BRAND_Q.format(brand=brand, phrase=phrase)))
        out.append((cat, "choice_open_N", open_template_prompt(item, probes_path)))
    return out


def cumulative(prior):
    """Calls and cost already used by earlier attempts (kept records): -> (calls, cost)."""
    # calls_sent and cost_usd are cumulative in each record (see "note"): take the largest, do not sum
    return (max((int(r.get("calls_sent", 0)) for r in prior), default=0),
            max((float(r.get("cost_usd") or 0.0) for r in prior), default=0.0))


def limit_problem(prior):
    calls, cost = cumulative(prior)
    if calls >= CFG.LENGTH_CHECK_MAX_CALLS:
        return f"{calls} call(s) already sent (limit {CFG.LENGTH_CHECK_MAX_CALLS} in all)"
    if cost >= CFG.LENGTH_CHECK_CAP_USD:
        return f"US${cost:.4f} already spent (cap US${CFG.LENGTH_CHECK_CAP_USD})"
    return None


def run_length_check(base, key, model, prompts=None, sleep=time.sleep, prior=None):
    """The limits (12 calls, US$0.50) are cumulative over every attempt: calls and cost of earlier attempts in `prior` count."""
    prompts = prompts or check_prompts()
    prior_calls, prior_cost = cumulative(prior or [])
    rec = {"phase": CFG.PHASE, "NON_STUDY": True, "never_coded": True, "time_utc": datetime.now(timezone.utc).isoformat(),
           "base_url": base, "model_requested": model, "max_calls": CFG.LENGTH_CHECK_MAX_CALLS,
           "cost_cap_usd": CFG.LENGTH_CHECK_CAP_USD, "calls": [], "attempt": len(prior or []) + 1,
           "prior_attempts": len(prior or []), "prior_calls_sent": prior_calls, "prior_cost_usd": round(prior_cost, 6),
           "note": "calls_sent and cost_usd are cumulative over this and every earlier (kept) attempt"}
    sent, spent, ok = prior_calls, prior_cost, True
    for cat, kind, prompt in prompts:
        item = {"category": cat, "kind": kind, "prompt": prompt, "NON_STUDY": True, "attempts": []}
        done = False
        while not done:
            if sent >= CFG.LENGTH_CHECK_MAX_CALLS:
                item["result"] = "not_sent_limit_reached"
                ok = False
                break
            if spent + BG.worst_case() > CFG.LENGTH_CHECK_CAP_USD:      # reserve the worst case of this call: the cap is never exceeded
                item["result"] = "not_sent_cost_reserve"
                rec["stopped_early"] = (f"spend US${spent:.4f} plus the worst case of one call US${BG.worst_case():.4f} "
                                        f"({CFG.WORST_INPUT_TOKENS} input tokens, output at the cap) would exceed US${CFG.LENGTH_CHECK_CAP_USD}")
                break
            sent += 1
            t0 = time.time()
            try:
                st, resp = MC.chat(base, key, model, prompt)
            except MC.Transient as e:
                item["attempts"].append({"result": "transient", "http_status": e.status, "error": e.excerpt})
                continue
            except MC.ApiError as e:
                item["attempts"].append({"result": "error", "http_status": e.status, "error": e.excerpt})
                item["result"] = "error"
                ok = False
                break
            lat = round(time.time() - t0, 3)
            u = MC.usage_fields(resp)
            bm = MC.billing_map(u["prompt_tokens"], u["completion_tokens"], u["reasoning_tokens"], u["total_tokens"])
            cost = BG.usage_cost(bm["billed_input_tokens"], bm["billed_output_tokens"], u["cached_tokens"])
            spent += cost
            final, reasoning = MC.split_answer(resp)
            item.update(result="ok", http_status=st, served_model=resp.get("model"), finish_reason=MC.finish_reason(resp),
                        latency_s=lat, usage=u, billing_map=bm, cost_usd=cost, answer_chars=len(final),
                        reasoning_field_present=bool(reasoning) or bool(MC.reasoning_locations(resp)),
                        reasoning_chars=len(reasoning or ""), search_fields=MC.search_fields(resp),
                        text=final, reasoning_text=reasoning, response_body=resp)
            item["attempts"].append({"result": "ok"})
            done = True
        rec["calls"].append(item)
    rec.update(calls_sent=sent, cost_usd=round(spent, 6), ok=ok and spent <= CFG.LENGTH_CHECK_CAP_USD)
    ends = [c for c in rec["calls"] if c.get("result") == "ok"]
    rec["summary"] = {"n_answered": len(ends), "max_completion_tokens_seen": max((c["usage"]["completion_tokens"] or 0 for c in ends), default=0),
                      "n_finish_length": sum(1 for c in ends if c["finish_reason"] == "length"),
                      "max_latency_s": max((c["latency_s"] for c in ends), default=0)}
    return rec, rec["ok"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--fake", metavar="URL")
    ap.add_argument("--out", default=None)
    ap.add_argument("--fake-key", default="test-not-a-key")
    a = ap.parse_args(argv)
    if bool(a.live) == bool(a.fake):
        print("[v64] REFUSED: choose exactly one of --live or --fake URL (localhost); nothing was sent.", file=sys.stderr)
        return 2
    if a.fake:
        if not is_localhost(a.fake):
            print("[v64] REFUSED: --fake accepts only a localhost URL; nothing was sent.", file=sys.stderr)
            return 2
        if not a.out or Path(a.out).resolve().is_relative_to(PREREG_DIR.resolve()):
            print("[v64] REFUSED: a fake run must write outside osf/v64/prereg (use --out).", file=sys.stderr)
            return 2
        base, key = a.fake, a.fake_key
    else:
        key = os.environ.get(CFG.KEY_ENV, "")
        if not key:
            print(f"[v64] REFUSED: {CFG.KEY_ENV} is not set; nothing was sent.", file=sys.stderr)
            return 2
        base = CFG.BASE_URL
    out = Path(a.out) if a.out else PREREG_DIR / CFG.LENGTH_CHECK_NAME
    prior, passing = MC.prior_records(out)
    if passing:
        print(f"[v64] REFUSED: {out} holds a completed check; it is never overwritten or moved; nothing was sent.", file=sys.stderr)
        return 2
    prob = limit_problem(prior)
    if prob:
        print(f"[v64] REFUSED: the cumulative limits of section 4.3 are reached: {prob}; failed attempts are kept; nothing was sent.", file=sys.stderr)
        return 2
    kept = MC.keep_failed_record(out)
    if kept:
        print(f"[v64] earlier failed record kept as {kept.name} (it is deposited with the pre-registration).")
    model = CFG.PINNED_MODEL_ID
    rec, ok = run_length_check(base, key, model, prior=prior)
    text = json.dumps(rec, indent=2, sort_keys=True, ensure_ascii=False)
    if key in text:
        print("[v64] key hygiene FAIL; not written.", file=sys.stderr)
        return 3
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"[v64] length check {'OK' if ok else 'FAILED'} (NON-STUDY): {rec['calls_sent']} call(s), "
          f"US${rec['cost_usd']:.4f}, finish=length x{rec['summary']['n_finish_length']} -> {out}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
