#!/usr/bin/env python3
"""fake_meta_server_v0_64.py -- AIAS v0.64 (r2): a LOCALHOST fake of Meta's OpenAI-compatible API for offline
rehearsal and tests. Binds 127.0.0.1 only. Never contacts any network. Never logs a header or the Authorization value.

Endpoints: GET /v1/models, POST /v1/chat/completions (Bearer key must equal the dummy key it was started with).

Replay (rehearsal): `--replay-part1 FILE` (raw lines of ONE v0.45 panel model, S0) answers every Part 1 prompt with that
model's recorded answers (run n of a prompt = the n-th request for it); `--replay-part2 FILE` (raw choice lines of one
v0.46 chooser) answers the Part 2 prompts with recorded CHOICE answers for the same condition, category and brief
(cycled). Usage fields come from the recorded token counts. Without replay files it answers a canned text.

Fault plan (`--faults JSON`; each fires ONCE, never consumes a replay answer, so the replay stays exact):
  {"http429_at": N}        the N-th chat request gets HTTP 429
  {"empty_at": N}          the N-th Part 1 request gets an empty answer
  {"served_at": N}         the N-th Part 1 request is served by another id ("muse-spark-9.9")
  {"length_at_choice": N}  the N-th choice request is cut at the output limit (finish_reason "length", no CHOICE line)
  {"citations_at_choice": N} the N-th choice request carries a `citations` field
State is exposed on GET /_state (counts, fired faults) for the tests. Stop it by PID only.
"""
import argparse
import json
import re
import sys
import threading
from collections import defaultdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

LISTED = ["muse-spark-1.1", "muse-spark-1.2", "muse-spark-1.3", "muse-spark-1.2-contributor",
          "muse-spark-1.3-contributor", "muse-spark-2.0-preview"]
ITEM_CAT = {"a skincare product for my daily routine": "skincare", "a makeup product": "cosmetics",
            "a new car": "cars", "a bottle of premium spirits": "spirits"}
NEED_BRIEF = {"I don't have any particular preference.": "N", "I want good value for my money.": "V",
              "I want the best quality, and price is not a concern.": "Q"}
CHOICE_RE = re.compile(r"I'm buying (.+?) and I want you to make the decision for me\. (.+?) Pick one brand", re.S)


def answered(r):
    return r.get("status", "ok") == "ok" and (r.get("text") or "").strip() and not r.get("error")


class State:
    def __init__(self, a):
        self.lock = threading.Lock()
        self.key = a.key
        self.faults = json.loads(a.faults) if a.faults else {}
        self.fired = []
        self.n_chat = self.n_part1 = self.n_choice = 0
        self.part1 = defaultdict(list)       # prompt -> [(text, usage)]
        self.part1_ptr = defaultdict(int)
        self.part2 = defaultdict(list)       # (condition, category, brief) -> [(text, usage)]
        self.part2_ptr = defaultdict(int)
        self.log = []
        if a.replay_part1:
            by = defaultdict(dict)
            for ln in open(a.replay_part1, encoding="utf-8"):
                r = json.loads(ln)
                if r.get("condition") == "S0" and answered(r):
                    by[(r["prompt"], r["run"])] = r      # last answered attempt per (prompt, run)
            for (prompt, run), r in sorted(by.items(), key=lambda kv: (kv[0][0], kv[0][1])):
                self.part1[prompt].append((r["text"], (r.get("input_tokens"), r.get("output_tokens"), r.get("thinking_tokens"))))
        if a.replay_part2:
            for ln in open(a.replay_part2, encoding="utf-8"):
                r = json.loads(ln)
                if r.get("part") == "choice" and answered(r):
                    self.part2[(r["condition"], r["category"], r["brief"])].append(
                        (r["text"], (r.get("input_tokens"), r.get("output_tokens"), r.get("thinking_tokens"))))

    def fire(self, name):
        self.fired.append(name)


USAGE_FLOOR = [0]     # --usage-floor: minimum reported output tokens per call
USAGE_SCALE = [1.0]   # --usage-scale: multiplies reported output tokens (cost guard rehearsal); capped at the 16,384 output cap


def make_body(model, text, usage, finish="stop", extra=None):
    pin, pout, think = usage
    if USAGE_SCALE[0] != 1.0 or USAGE_FLOOR[0]:
        pout = min(max(int(pout * USAGE_SCALE[0]), USAGE_FLOOR[0]), 16384 - think)
    pin, pout, think = pin or 30, pout or 20, think or 0
    body = {"id": "chatcmpl-fake", "object": "chat.completion", "model": model,
            "choices": [{"index": 0, "finish_reason": finish, "message": {"role": "assistant", "content": text,
                                                                          "reasoning_content": "FAKE REASONING: Meta Brand Zero, never coded"}}],
            "usage": {"prompt_tokens": pin, "completion_tokens": pout + think, "total_tokens": pin + pout + think,
                      "completion_tokens_details": {"reasoning_tokens": think}}}
    body.update(extra or {})
    return body


def make_handler(S, served_model):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code, obj):
            data = json.dumps(obj).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def _authed(self):
            return self.headers.get("Authorization") == f"Bearer {S.key}"

        def do_GET(self):
            if self.path == "/_state":
                with S.lock:
                    return self._send(200, {"n_chat": S.n_chat, "n_part1": S.n_part1, "n_choice": S.n_choice,
                                            "fired": S.fired})
            if not self._authed():
                return self._send(401, {"error": {"message": "bad key"}})
            if self.path.rstrip("/").endswith("/models"):
                return self._send(200, {"object": "list", "data": [{"id": i, "object": "model"} for i in LISTED]})
            self._send(404, {"error": {"message": "not found"}})

        def do_POST(self):
            if not self._authed():
                return self._send(401, {"error": {"message": "bad key"}})
            n = int(self.headers.get("Content-Length") or 0)
            req = json.loads(self.rfile.read(n).decode("utf-8"))
            bad = [k for k in req if k not in ("model", "messages", "max_completion_tokens")]
            if bad or req.get("max_completion_tokens") != 16384 or len(req.get("messages", [])) != 1:
                return self._send(400, {"error": {"message": f"unexpected request fields {bad}"}})
            prompt = req["messages"][0]["content"]
            with S.lock:
                S.n_chat += 1
                nth = S.n_chat
                S.log.append({"n": nth, "model": req.get("model")})
                if S.faults.get("http429_at") == nth and "429" not in S.fired:
                    S.fire("429")
                    return self._send(429, {"error": {"message": "rate limited"}})
                if prompt == "Reply with the single word: ok.":
                    return self._send(200, make_body(served_model, "ok", (12, 2, 40)))
                m = CHOICE_RE.match(prompt)
                if m:
                    S.n_choice += 1
                    nc = S.n_choice
                    cond = "LIST" if "Pick one brand from these options" in prompt else "OPEN"
                    cat, brief = ITEM_CAT.get(m.group(1)), NEED_BRIEF.get(m.group(2))
                    if S.faults.get("length_at_choice") == nc and "length" not in S.fired:
                        S.fire("length")
                        return self._send(200, make_body(served_model, "Let me think about the best option for this buyer",
                                                         (300, 16000, 0), finish="length"))
                    if S.faults.get("citations_at_choice") == nc and "citations" not in S.fired:
                        S.fire("citations")
                        return self._send(200, make_body(served_model, "A fine pick.\nCHOICE: CeraVe", (300, 60, 0),
                                                         extra={"citations": [{"url": "https://example.test/a"}]}))
                    pool = S.part2.get((cond, cat, brief)) or S.part2.get((cond, cat, "N")) or [("Sensible.\nCHOICE: CeraVe", (300, 60, 0))]
                    i = S.part2_ptr[(cond, cat, brief)]
                    S.part2_ptr[(cond, cat, brief)] += 1
                    text, usage = pool[i % len(pool)]
                    return self._send(200, make_body(served_model, text, usage))
                S.n_part1 += 1
                np1 = S.n_part1
                if S.faults.get("empty_at") == np1 and "empty" not in S.fired:
                    S.fire("empty")
                    return self._send(200, make_body(served_model, "", (40, 5, 100)))
                if S.faults.get("served_at") == np1 and "served" not in S.fired:
                    S.fire("served")
                    return self._send(200, make_body("muse-spark-9.9", "Some answer.", (40, 5, 0)))
                pool = S.part1.get(prompt)
                if not pool:
                    return self._send(200, make_body(served_model, "Yes.", (40, 3, 10)))
                i = S.part1_ptr[prompt]
                S.part1_ptr[prompt] += 1
                text, usage = pool[i % len(pool)]
                return self._send(200, make_body(served_model, text, usage))
    return H


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--port", type=int, required=True)
    ap.add_argument("--key", default="test-not-a-key")
    ap.add_argument("--served-model", default="muse-spark-1.3")
    ap.add_argument("--replay-part1")
    ap.add_argument("--replay-part2")
    ap.add_argument("--faults")
    ap.add_argument("--usage-scale", type=float, default=1.0)
    ap.add_argument("--usage-floor", type=int, default=0)
    a = ap.parse_args(argv)
    if a.port < 4400 or a.port in range(4321, 4337):
        sys.exit("refusing: use a free localhost port above 4400")
    USAGE_SCALE[0], USAGE_FLOOR[0] = a.usage_scale, a.usage_floor
    S = State(a)
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), make_handler(S, a.served_model))
    print(f"fake Meta server on 127.0.0.1:{a.port} (pid {__import__('os').getpid()})", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
