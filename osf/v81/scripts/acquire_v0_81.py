#!/usr/bin/env python3
"""
acquire_v0_81.py -- v0.81: asks DeepSeek the 816 questions of v0.80, byte for byte, twice. The guards, the retry rule, the raw file and the
spend ledger are v0.80's own functions, imported. An answered call is never sent again: run it once more for what failed.

  --dry-run   build the calls, print the numbers, send nothing
  --check     ask DeepSeek's free model list whether the model is served; writes data/v81_availability.json. No question, no cost
  --collect   refused unless v0.80's answers are complete and tagged on origin, the lock tag and the anchor file are in place, the anchor is older
              than v0.80's first answer, no locked file differs, the model is recorded as served, the window is open and no other paid
              collection runs
The key is read from the environment variable DEEPSEEK_API_KEY by name. It is never printed or written.
"""
import argparse
import hashlib
import json
import os
import random
import re
import subprocess
import sys
import threading
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

import config_v0_81 as K
import lock_v0_81 as LK
import acquire_v0_80 as A              # v0.80's collector: its functions only; nothing in it runs on import
import budget_v0_45 as B               # the price table and the ledger of the fifth wave

RAW, STATE, AVAILABLE = K.DATA / "v81_raw.jsonl", K.DATA / "v81_budget_state.json", K.DATA / "v81_availability.json"
ANCHOR = K.ANCHOR / "osf_anchor_v0_81.json"
B.PROVIDER[K.MODEL], B.TOKEN_PRICES[K.MODEL], B.SEARCH_FEE["deepseek"] = "deepseek", K.PRICE, 0.0
BROKEN = ("insufficient_system_resource", "aborted")      # the server stopped by itself: asked again in the next pass
FATAL = re.compile(r"\b(401|402|403)\b|insufficient balance", re.I)


def utc():
    return datetime.now(timezone.utc)


def probes():
    raw = K.PROBES.read_bytes()
    if hashlib.sha256(raw).hexdigest() != K.FROM_V80["osf/v80/prereg/probes_v0_80.jsonl"]:
        sys.exit("REFUSED: the questions aren't v0.80's locked ones")
    return [json.loads(x) for x in raw.decode("utf-8").splitlines()]


def specs():
    """Run 1 in one random order, then run 2 in another."""
    out, rng = [], random.Random(K.SEED_ORDER)
    for run in K.RUNS:
        ps = probes()
        rng.shuffle(ps)
        out += [{"call_id": A.call_id(p["substrate"], p["phase"], p["probe_id"], K.MODEL, "S0", run), "run": run, **p} for p in ps]
    return out


def ask(prompt):
    """One request. Only the model, the question and the cap on the answer are set; the rest is the vendor's default."""
    import openai
    for x in ("OPENAI_ORG_ID", "OPENAI_PROJECT_ID", "OPENAI_CUSTOM_HEADERS"):
        os.environ.pop(x, None)      # the library would send these names of another vendor's account along
    client = openai.OpenAI(api_key=os.environ[K.KEY_NAME], base_url=K.BASE_URL, max_retries=0, timeout=900)
    try:
        r = client.chat.completions.create(model=K.MODEL, messages=[{"role": "user", "content": prompt}], max_tokens=K.MAX_TOKENS)
    except (openai.RateLimitError, openai.APIConnectionError, openai.APITimeoutError) as e:
        raise A.Transient(type(e).__name__) from e
    except openai.APIStatusError as e:
        if e.status_code >= 500:
            raise A.Transient(f"HTTP {e.status_code}") from e
        raise RuntimeError(f"HTTP {e.status_code}") from None      # the message of the vendor can quote part of the key: it isn't kept
    c, u = r.choices[0], r.usage
    return {"text": c.message.content or "", "served_model": r.model, "fingerprint": getattr(r, "system_fingerprint", None), "finish_reason": c.finish_reason,
            "tokens_in": u.prompt_tokens, "tokens_out": u.completion_tokens, "tokens_thought": getattr(u.completion_tokens_details, "reasoning_tokens", None)}


def send(s, asker=None):
    """-> one raw line. An empty answer is asked once more, as in v0.80; both are paid and counted."""
    t0, parts, tries, out, err = utc(), [], 0, None, None
    for again in (False, True):
        t = utc()
        got, n, err = A._call_with_retry(asker or ask, s["prompt"])
        tries += n
        if got is None:
            break
        out = got
        parts.append({"mode": "peak" if K.peak(t) or K.peak(utc()) else "standard", "input_tokens": got["tokens_in"], "output_tokens": got["tokens_out"], "thinking_tokens": got["tokens_thought"], "n_searches": 0})
        if got["text"].strip():
            break
    o = out or {}
    if o.get("finish_reason") in BROKEN:
        err = "the server stopped: " + o["finish_reason"]
    r = {"call_id": s["call_id"], "substrate": s["substrate"], "phase": s["phase"], "probe_id": s["probe_id"], "frame_id": s["frame_id"], "model_requested": K.MODEL, "provider": "deepseek",
         "served_model": o.get("served_model"), "fingerprint": o.get("fingerprint"), "condition": "S0", "run": s["run"], "system": None, "prompt": s["prompt"], "text": o.get("text", ""),
         "status": "error" if err or not out else "ok" if o["text"].strip() else "empty", "error": err, "finish_reason": o.get("finish_reason"), "input_tokens": o.get("tokens_in"), "output_tokens": o.get("tokens_out"),
         "thinking_tokens": o.get("tokens_thought"), "search": None, "attempts": tries, "empty_retry": len(parts) > 1, "started_utc": t0.isoformat(), "finished_utc": utc().isoformat(), "usage_parts": parts}
    r["cost_usd"] = B.record_cost(r)
    return r


def served_ok(name):
    return bool(re.fullmatch(K.SERVED, str(name or "").lower()))


def run(todo, ledger, write, sender=send, workers=K.WORKERS, deadline=None):
    """The first call goes alone: if another model answers, or the account is empty, nothing more is sent. -> 'done' | 'pause' | 'stop'"""
    halt, bad, lock, room = threading.Event(), [0], threading.Lock(), threading.Event()
    worst = 2 * B.worst_case(K.MODEL, "S0", "peak")

    def one(s):
        while not halt.is_set():
            if deadline and utc() > deadline:
                ledger.halt("stop", "the window is over")
            st, tok = ledger.reserve(worst)
            if st == "wait":
                room.wait(1)
                continue
            if st != "ok":
                halt.set()
                return
            r = sender(s)
            write(r)
            ledger.settle(tok, r["cost_usd"])
            wrong = r["status"] == "ok" and not served_ok(r["served_model"])
            with lock:
                bad[0] = bad[0] + 1 if r["status"] == "error" else 0
            if wrong or bad[0] >= 20 or FATAL.search(r["error"] or ""):
                ledger.halt("stop", f"served by {r['served_model']}" if wrong else f"errors: {r['error']}")
                halt.set()
            return
    if todo:
        one(todo[0])
        with ThreadPoolExecutor(workers) as pool:
            list(pool.map(one, todo[1:]))
    return ledger.halted or "done"


def on_origin(tag):
    r = subprocess.run(["git", "ls-remote", "--tags", "origin", tag], cwd=K.ROOT, capture_output=True, text=True)
    return r.returncode == 0 and f"refs/tags/{tag}" in r.stdout


def locked_first(anchor_text, v80_raw):
    """The anchor was written before the first call of v0.80. Only the times of v0.80's lines are read. -> the time of that call"""
    first = min(datetime.fromisoformat(json.loads(x)["started_utc"]) for x in v80_raw.splitlines() if x.strip())
    if datetime.fromisoformat(json.loads(anchor_text)["written_utc"]) >= first:
        sys.exit(f"REFUSED: v0.80's first call ({first.isoformat()}) came before this study was locked")
    return first


def window(now, first=None):
    """-> the last moment for a new request: 72 hours after the first call, and never after the end of the window."""
    if not K.WINDOW_START <= now <= K.WINDOW_HARD_END:
        sys.exit(f"REFUSED: the window is {K.WINDOW_START.isoformat()} to {K.WINDOW_HARD_END.isoformat()}")
    return min((first or now) + timedelta(hours=72), K.WINDOW_HARD_END)


def dry_run():
    S = specs()
    t = json.loads((K.PREREG / "cost_estimate_v0_81.json").read_text(encoding="utf-8"))
    print(f"TOTAL calls: {len(S)} (expected {K.N_CALLS}) -> {'OK' if len(S) == K.N_CALLS == len({s['call_id'] for s in S}) else 'MISMATCH'}; {len(probes())} questions, asked {len(K.RUNS)} times")
    print("the questions are v0.80's, byte for byte")
    print("cost estimate, USD:", t["usd"], "; budget: pause at", K.PAUSE_USD, ", hard stop at", K.STOP_USD, f"; reserved a call: {2 * B.worst_case(K.MODEL, 'S0', 'peak'):.3f}")
    print("window:", K.WINDOW_START.isoformat(), "to", K.WINDOW_HARD_END.isoformat(), "\nnothing sent.")
    return 0 if len(S) == K.N_CALLS else 1


def fetch_list():
    q = urllib.request.Request(K.BASE_URL + "/models", headers={"Authorization": "Bearer " + os.environ[K.KEY_NAME]})
    with urllib.request.urlopen(q, timeout=30) as r:
        return json.loads(r.read())


def check(fetch=fetch_list):
    got = [m for m in fetch().get("data", []) if m.get("id") == K.MODEL]
    K.DATA.mkdir(exist_ok=True)
    AVAILABLE.write_text(json.dumps({"model": K.MODEL, "available": bool(got), "entry": got[:1], "checked_utc": utc().isoformat()}, indent=1) + "\n", encoding="utf-8")
    print(K.MODEL, "is served:", bool(got), got[:1])
    return 0 if got else 1


def collect(note):
    A.other_collection_guard()
    if not os.environ.get(K.KEY_NAME):
        sys.exit(f"REFUSED: the environment variable {K.KEY_NAME} isn't set")
    if not on_origin(K.V80_DATA):
        sys.exit(f"REFUSED: v0.80's answers aren't complete: tag {K.V80_DATA} isn't on origin")
    commit = LK.lock_commit()
    if not ANCHOR.exists() or commit not in ANCHOR.read_text(encoding="utf-8"):
        sys.exit("REFUSED: the anchor file is missing or names another commit")
    try:
        locked_first(ANCHOR.read_text(encoding="utf-8"), LK.git_bytes(K.V80_DATA, K.V80_RAW).decode("utf-8"))
    except subprocess.CalledProcessError:
        sys.exit(f"REFUSED: v0.80's answers aren't here: fetch the tag {K.V80_DATA}")
    if not AVAILABLE.exists() or not json.loads(AVAILABLE.read_text(encoding="utf-8"))["available"]:
        sys.exit("REFUSED: run --check first")
    first = min((datetime.fromisoformat(json.loads(x)["started_utc"]) for x in RAW.read_text(encoding="utf-8").splitlines() if x.strip()), default=None) if RAW.exists() else None
    end = window(utc(), first)
    ledger = B.Ledger(RAW, STATE, cap=K.STOP_USD, pause_at=K.PAUSE_USD, judge_reserve=0.0)
    if note:
        ledger.approve("past_80", note)      # the ledger's old name for "past the pause"
    done = A.done_ids(RAW)
    todo = [s for s in specs() if s["call_id"] not in done]
    print(f"locked at {commit}; {len(todo)} calls to send, {len(done)} done; no new request after {end.isoformat()}", flush=True)
    st = run(todo, ledger, A.make_writer(RAW), deadline=end)
    print("result:", st, {k: v for k, v in ledger.summary().items() if k in ("spent_usd", "halt_reason")}, "; still open:", K.N_CALLS - len(A.done_ids(RAW)))
    return {"done": 0, "pause": 5, "stop": 6}[st]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="v0.81")
    g = ap.add_mutually_exclusive_group(required=True)
    for x in ("--dry-run", "--check", "--collect"):
        g.add_argument(x, action="store_true")
    ap.add_argument("--approve-past-pause", metavar="NOTE", help="who allowed it, and when")
    a = ap.parse_args()
    sys.exit(dry_run() if a.dry_run else check() if a.check else collect(a.approve_past_pause))
