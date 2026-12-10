#!/usr/bin/env python3
"""meta_client_v0_64.py -- AIAS(TM) v0.64 (r2): a minimal OpenAI-compatible chat client for Meta's API, standard
library only (urllib). Used by interface_check_v0_64.py and acquire_v0_64.py.

Request (section 4.4): {"model", "messages": [{"role": "user", "content": prompt}], "max_completion_tokens": 16384} and
NOTHING else (no system prompt, temperature, top_p, reasoning_effort, n, stop, tools, web_search_options).
The Authorization header is built here from the key passed in by the caller, is never stored, printed or returned, and no
response header is returned. HTTP errors carry the status and a short body excerpt only (the key is scrubbed from it).
No request is made at import time. The caller decides the base URL; this module refuses nothing by itself, the callers
refuse a non-localhost base unless the live flag was given.
"""
import json
import re
import socket
import urllib.error
import urllib.request

import config_v0_64 as CFG


class ApiError(Exception):
    def __init__(self, status, excerpt, transient):
        super().__init__(f"HTTP {status}: {excerpt}")
        self.status, self.excerpt, self.transient = status, excerpt, transient


class Transient(ApiError):
    pass


def _scrub(text, key):
    text = (text or "")[:400]
    return text.replace(key, "[key]") if key else text


def build_chat_body(model, prompt):
    """The one request body used for every study call (and the ping)."""
    return {"model": model, "messages": [{"role": "user", "content": prompt}],
            CFG.OUTPUT_CAP_PARAM: CFG.OUTPUT_CAP}


def _request(url, key, body=None, timeout=None):
    data = None if body is None else json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST" if body is not None else "GET")
    req.add_header("Authorization", f"Bearer {key}")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    req.add_header("User-Agent", "aias-v0-64-collector")
    try:
        with urllib.request.urlopen(req, timeout=timeout or CFG.REQUEST_TIMEOUT_S) as r:
            status, raw = r.status, r.read()
    except urllib.error.HTTPError as e:
        excerpt = _scrub(e.read().decode("utf-8", "replace") if hasattr(e, "read") else "", key)
        cls = Transient if (e.code == 429 or e.code >= 500) else ApiError
        raise cls(e.code, excerpt, e.code == 429 or e.code >= 500) from None
    except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError) as e:
        raise Transient(None, _scrub(f"{type(e).__name__}: {e}", key), True) from None
    try:
        return status, json.loads(raw.decode("utf-8"))
    except ValueError:
        raise ApiError(status, "response body is not JSON", False) from None


def get_models(base, key):
    """GET {base}/models -> (status, body)."""
    return _request(base.rstrip("/") + CFG.MODELS_PATH, key)


def chat(base, key, model, prompt, timeout=None):
    """POST {base}/chat/completions -> (status, body)."""
    return _request(base.rstrip("/") + CFG.CHAT_PATH, key, build_chat_body(model, prompt), timeout)


def listed_ids(models_body):
    """Model ids from an OpenAI-style list ({"data": [{"id": ...}]}) or a bare list."""
    items = models_body.get("data") if isinstance(models_body, dict) else models_body
    out = []
    for it in items or []:
        mid = it.get("id") if isinstance(it, dict) else it
        if isinstance(mid, str):
            out.append(mid)
    return out


def pick_model(ids):
    """Review W36 item 12: the named standard id CFG.PINNED_MODEL_ID if Meta lists it, else None (the run pauses).
    Newer listed models, -contributor, preview and experimental ids are out of scope."""
    return CFG.PINNED_MODEL_ID if CFG.PINNED_MODEL_ID in set(ids) else None


# ---------------------------------------------------------------- response parsing
_THINK_RE = re.compile(r"<think(?:ing)?>(.*?)</think(?:ing)?>", re.S | re.I)


def split_answer(body):
    """(final answer text, reasoning text or None). Only the final text is stored in `text` and coded; reasoning text
    (a `reasoning_content` / `reasoning` / `thinking` field, reasoning content parts, or <think> blocks) goes to a
    separate field that no coder reads (review W36 item 14)."""
    try:
        m = body["choices"][0]["message"]
        c = m.get("content")
    except (KeyError, IndexError, TypeError, AttributeError):
        return "", None
    reasoning = [m[k] for k in ("reasoning_content", "reasoning", "thinking") if isinstance(m.get(k), str) and m.get(k)]
    if isinstance(c, list):
        for p in c:
            if isinstance(p, dict) and p.get("type") in ("reasoning", "thinking"):
                reasoning.append(p.get("text") or p.get("thinking") or "")
        c = "".join(p.get("text", "") for p in c if isinstance(p, dict) and p.get("type") in (None, "text"))
    if not isinstance(c, str):
        c = ""
    found = _THINK_RE.findall(c)
    if found:
        reasoning += found
        c = _THINK_RE.sub("", c)
    return c, ("\n".join(reasoning) if reasoning else None)


def provider_refusal(body):
    """A provider-flagged refusal: choices[0].message.refusal when it is a non-empty string (else None). Copied to the raw
    record's top-level `refusal`, which v0.46's coder reads (is_refusal), so that the call codes NONE and not MISSING."""
    try:
        r = body["choices"][0]["message"].get("refusal")
    except (KeyError, IndexError, TypeError, AttributeError):
        return None
    return r if isinstance(r, str) and r.strip() else None


def message_text(body):
    return split_answer(body)[0]


def reasoning_locations(body):
    """Where reasoning text appears in the response ([] if nowhere): message keys, content part types, <think> tags."""
    out = []
    try:
        m = body["choices"][0]["message"]
    except (KeyError, IndexError, TypeError, AttributeError):
        return out
    out += [f"message.{k}" for k in ("reasoning_content", "reasoning", "thinking") if m.get(k)]
    c = m.get("content")
    if isinstance(c, list):
        out += [f"message.content[{i}].type={p.get('type')}" for i, p in enumerate(c)
                if isinstance(p, dict) and p.get("type") in ("reasoning", "thinking")]
    elif isinstance(c, str) and _THINK_RE.search(c):
        out.append("message.content:<think> block")
    return out


def finish_reason(body):
    try:
        return body["choices"][0].get("finish_reason")
    except (KeyError, IndexError, TypeError, AttributeError):
        return None


def billing_map(prompt_tokens, completion_tokens, reasoning_tokens, total_tokens):
    """Billing map (review W36 item 14), decided from the usage object: billed input = prompt_tokens; billed output =
    completion_tokens, PLUS reasoning_tokens when the object shows them reported outside completion_tokens (total_tokens
    equals prompt + completion + reasoning, or reasoning exceeds completion). -> dict."""
    pt, ct, rt, tt = (x or 0 for x in (prompt_tokens, completion_tokens, reasoning_tokens, total_tokens))
    outside = bool(rt) and ((tt and tt >= pt + ct + rt and tt != pt + ct) or rt > ct)
    return {"billed_input_tokens": pt, "billed_output_tokens": ct + (rt if outside else 0),
            "reasoning_outside_completion_tokens": outside,
            "rule": "billed input = prompt_tokens; billed output = completion_tokens"
                    + (" + reasoning_tokens (reported outside)" if outside else " (reasoning, if any, is inside it)")}


def attempt_paths(out):
    """Earlier attempts kept beside a record: <stem>.attempt1<suffix>, <stem>.attempt2<suffix>, ... (never deleted)."""
    from pathlib import Path
    out = Path(out)
    ps = [p for p in out.parent.glob(f"{out.stem}.attempt*{out.suffix}") if re.fullmatch(r"\d+", p.name[len(out.stem) + len(".attempt"):-len(out.suffix)])]
    return sorted(ps, key=lambda p: int(re.search(r"attempt(\d+)", p.name).group(1)))


def prior_records(out):
    """Every earlier record of a check: the kept attempts and a failed record still at `out`. -> (list of dicts, passing)
    where `passing` is True if the record at `out` is a completed (ok) one: such a record is never overwritten or moved."""
    from pathlib import Path
    out = Path(out)
    recs, passing = [], False
    for p in attempt_paths(out) + ([out] if out.exists() else []):
        try:
            r = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            r = {"unreadable": True, "ok": False, "requests_made": 10 ** 6, "pings": [], "calls_sent": 10 ** 6, "cost_usd": 10 ** 6}
        recs.append(r)
        if p == out and r.get("ok") is True:
            passing = True
    return recs, passing


def keep_failed_record(out):
    """Rename a failed record at `out` to the next attempt name (it is kept and deposited, never deleted). -> new path or None."""
    from pathlib import Path
    out = Path(out)
    if not out.exists():
        return None
    n = len(attempt_paths(out)) + 1
    dest = out.with_name(f"{out.stem}.attempt{n}{out.suffix}")
    out.rename(dest)
    return dest


def reasoning_bound_evidence(reasoning_tokens, reasoning_outside):
    """Section 4.3: evidence that reasoning is bounded by the output cap only from DIRECT evidence in the usage object:
    reasoning tokens reported above 0 and counted inside completion_tokens. Otherwise 'undetermined'."""
    if reasoning_tokens and not reasoning_outside:
        return "evidence: reasoning tokens (%d) are reported and counted inside completion_tokens, which max_completion_tokens bounds" % reasoning_tokens
    if reasoning_tokens and reasoning_outside:
        return "reasoning tokens are reported OUTSIDE completion_tokens: not bounded by the output cap; the pre-registrant decides before the lock (section 4.3)"
    return "undetermined: this ping reports no reasoning tokens above 0, which is no evidence either way; the length check or Meta's documentation decides, recorded before the lock"


def usage_fields(body):
    u = body.get("usage") if isinstance(body, dict) else None
    u = u if isinstance(u, dict) else {}
    ptd, ctd = u.get("prompt_tokens_details"), u.get("completion_tokens_details")
    ptd, ctd = ptd if isinstance(ptd, dict) else {}, ctd if isinstance(ctd, dict) else {}
    bm = billing_map(u.get("prompt_tokens"), u.get("completion_tokens"), ctd.get("reasoning_tokens"), u.get("total_tokens"))
    return {"prompt_tokens": u.get("prompt_tokens"), "completion_tokens": u.get("completion_tokens"),
            "total_tokens": u.get("total_tokens"), "cached_tokens": ptd.get("cached_tokens"),
            "reasoning_tokens": ctd.get("reasoning_tokens"),
            "billed_output_tokens": bm["billed_output_tokens"], "reasoning_outside": bm["reasoning_outside_completion_tokens"],
            "prompt_tokens_details": u.get("prompt_tokens_details"),
            "completion_tokens_details": u.get("completion_tokens_details"), "names": sorted(u)}


_SEARCH_KEY_PARTS = ("search", "ground", "citation", "annotation", "tool_call", "tool_use", "function_call")


def search_fields(body):
    """MC_NoSearch: paths in the response that carry a tool call, search record, citation list, annotation or
    grounding field with a non-empty value (any depth). A finish reason of tool_calls also counts."""
    found = []

    def walk(o, path):
        if isinstance(o, dict):
            for k, v in o.items():
                p = f"{path}.{k}" if path else str(k)
                if any(part in str(k).lower() for part in _SEARCH_KEY_PARTS) and v not in (None, [], {}, "", 0, False):
                    found.append(p)
                else:
                    walk(v, p)
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, f"{path}[{i}]")
    walk(body, "")
    if finish_reason(body) == "tool_calls":
        found.append("choices[0].finish_reason=tool_calls")
    return found
