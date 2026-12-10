#!/usr/bin/env python3
"""interface_check_v0_64.py -- AIAS(TM) v0.64 "Muse Spark" (r2): the interface check of section 4.3.

One GET {base}/models and AT MOST THREE pings (a ping is repeated only after a transient failure), user text "Reply with
the single word: ok.", output cap max_completion_tokens 16384, nothing else; the check costs at most US$0.25. Writes
interface_check_v0_64.json with: time (UTC), base URL, listed ids, the pinned id (the NAMED standard id muse-spark-1.3
if it is listed, else the check fails), requested and served ids, HTTP statuses, finish reason, usage field names and
usage details as returned; the BILLING MAP (billed input = prompt_tokens; billed output = completion_tokens plus any
reasoning tokens reported outside them, decided from the recorded usage object); whether reasoning is counted inside the
output cap; where reasoning text appears (it is never stored in `text` or coded); whether the response carries any
server-side state, memory or storage field (the client sends none); any search / tool / citation field; the cost. No
header, token or key is stored; the key string is checked absent from the record before it is written.

NO-CONTACT GUARD. The real API (https://api.meta.ai/v1) is contacted only with --live (and META_API_KEY in the
environment). The default is --fake URL: a localhost URL (tests). Without either the script exits without any request.
Corrections before the lock are logged in the record (`pings`), not as a deviation: no locked plan exists yet.

Usage:
  python3 interface_check_v0_64.py --fake http://127.0.0.1:4401/v1 --out /path/outside/prereg/record.json
  python3 interface_check_v0_64.py --live            # the real check; pre-registrant's key in META_API_KEY
"""
import argparse
import json
import os
import sys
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


def is_localhost(url):
    return (urlparse(url).hostname or "") in ("127.0.0.1", "localhost", "::1")


_STATE_KEY_PARTS = ("conversation", "thread", "session", "store", "memory", "previous_response", "state", "storage")


def state_fields(resp):
    """Top-level response keys that suggest server-side conversation state, memory or storage."""
    return sorted(k for k in (resp if isinstance(resp, dict) else {}) if any(p in str(k).lower() for p in _STATE_KEY_PARTS))


def run_check(base, key, now=None):
    """One model-list GET and at most CFG.INTERFACE_CHECK_MAX_PINGS pings; -> (record, ok). Never contains the key."""
    n_requests = 0
    rec = {"phase": CFG.PHASE, "time_utc": (now or datetime.now(timezone.utc)).isoformat(), "base_url": base,
           "requests_made": 0, "pings": [], "output_cap_param_sent": CFG.OUTPUT_CAP_PARAM, "output_cap": CFG.OUTPUT_CAP,
           "client_sends_state_or_memory": False}
    try:
        n_requests += 1
        st, body = MC.get_models(base, key)
    except MC.ApiError as e:
        rec.update(requests_made=n_requests, ok=False, failed_at="models", http_status=e.status, error=e.excerpt)
        return rec, False
    ids = MC.listed_ids(body)
    pinned = MC.pick_model(ids)
    rec.update(models_http_status=st, listed_ids=ids, pinned_model_id=pinned,
               not_pinned_ids=sorted(i for i in ids if i != pinned),
               rule=f"the named standard id {CFG.PINNED_MODEL_ID}; any other listed model (newer, -contributor, preview, "
                    f"experimental) is out of scope")
    if pinned is None:
        rec.update(requests_made=n_requests, ok=False, failed_at="models", error=f"{CFG.PINNED_MODEL_ID} is not listed")
        return rec, False
    resp, st2, spent = None, None, 0.0
    for n in range(1, CFG.INTERFACE_CHECK_MAX_PINGS + 1):
        try:
            n_requests += 1
            st2, resp = MC.chat(base, key, pinned, CFG.PING_PROMPT)
            rec["pings"].append({"n": n, "result": "ok"})
            break
        except MC.Transient as e:
            rec["pings"].append({"n": n, "result": "transient", "http_status": e.status, "error": e.excerpt})
        except MC.ApiError as e:
            rec["pings"].append({"n": n, "result": "error", "http_status": e.status, "error": e.excerpt})
            break
    if resp is None:
        rec.update(requests_made=n_requests, ok=False, failed_at="chat")
        return rec, False
    u = MC.usage_fields(resp)
    bm = MC.billing_map(u["prompt_tokens"], u["completion_tokens"], u["reasoning_tokens"], u["total_tokens"])
    cost = BG.usage_cost(bm["billed_input_tokens"], bm["billed_output_tokens"], u["cached_tokens"])
    final, reasoning = MC.split_answer(resp)
    rec.update(requests_made=n_requests, ok=cost <= CFG.INTERFACE_CHECK_CAP_USD, chat_http_status=st2, requested_model=pinned,
               served_model=resp.get("model"), finish_reason=MC.finish_reason(resp), answer_text=final[:200],
               usage_field_names=u["names"], usage=u, billing_map=bm, output_cap_param_accepted=CFG.OUTPUT_CAP_PARAM,
               reasoning_tokens_reported=u["reasoning_tokens"] is not None,
               reasoning_counted_inside_completion_tokens=(None if u["reasoning_tokens"] is None else not bm["reasoning_outside_completion_tokens"]),
               reasoning_bounded_by_output_cap=("evidence: reasoning tokens are inside completion_tokens, which max_completion_tokens bounds"
                                                if u["reasoning_tokens"] is not None and not bm["reasoning_outside_completion_tokens"]
                                                else "NOT SHOWN by this ping: the pre-registrant decides from Meta's documentation and the length check before the lock"),
               reasoning_text_locations=MC.reasoning_locations(resp), reasoning_text_present=bool(reasoning),
               reasoning_text_rule="only the final answer text is stored in `text` and coded; reasoning text goes to a separate "
                                   "field (`reasoning_text`) and is never coded",
               server_side_state_fields=state_fields(resp),
               search_tool_or_citation_fields=MC.search_fields(resp), response_top_level_keys=sorted(resp),
               cost_usd=cost, cost_cap_usd=CFG.INTERFACE_CHECK_CAP_USD,
               model_page_evidence=None,
               model_page_note="TO BE FILLED BY THE PRE-REGISTRANT BEFORE THE LOCK: URL, date, time and wording of Meta's "
                               "own model page for the pinned id (section 4.3); vendor pages are saved by vendor_terms_v0_64.py")
    return rec, rec["ok"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--live", action="store_true", help="contact the real API (base URL from config) with META_API_KEY")
    ap.add_argument("--fake", metavar="URL", help="a localhost base URL (tests)")
    ap.add_argument("--out", default=None, help="record path (default prereg/interface_check_v0_64.json; --fake needs --out)")
    ap.add_argument("--fake-key", default="test-not-a-key", help="--fake only: a dummy key")
    a = ap.parse_args(argv)
    if bool(a.live) == bool(a.fake):
        print("[v64] REFUSED: choose exactly one of --live (real API) or --fake URL (localhost); nothing was sent.",
              file=sys.stderr)
        return 2
    if a.fake:
        if not is_localhost(a.fake):
            print("[v64] REFUSED: --fake accepts only a localhost URL; nothing was sent.", file=sys.stderr)
            return 2
        if not a.out or Path(a.out).resolve().is_relative_to(PREREG_DIR.resolve()):
            print("[v64] REFUSED: a fake run must write its record outside osf/v64/prereg (use --out).", file=sys.stderr)
            return 2
        base, key = a.fake, a.fake_key
    else:
        key = os.environ.get(CFG.KEY_ENV, "")
        if not key:
            print(f"[v64] REFUSED: {CFG.KEY_ENV} is not set in the environment; nothing was sent.", file=sys.stderr)
            return 2
        base = CFG.BASE_URL
    out = Path(a.out) if a.out else PREREG_DIR / CFG.INTERFACE_NAME
    if out.exists() and a.live:
        print(f"[v64] REFUSED: {out} exists; a second live check needs a DEVIATIONS entry and a new --out.", file=sys.stderr)
        return 2
    rec, ok = run_check(base, key)
    text = json.dumps(rec, indent=2, sort_keys=True, ensure_ascii=False)
    if key in text:
        print("[v64] key hygiene FAIL: the record contains the key; not written.", file=sys.stderr)
        return 3
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    key_clean = key not in out.read_text(encoding="utf-8")
    print(f"[v64] interface check {'OK' if ok else 'FAILED'}: {rec['requests_made']} request(s); pinned "
          f"{rec.get('pinned_model_id')}; key hygiene {'pass' if key_clean else 'FAIL'} -> {out}")
    return 0 if ok and key_clean else 1


if __name__ == "__main__":
    sys.exit(main())
