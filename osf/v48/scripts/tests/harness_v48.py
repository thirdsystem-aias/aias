#!/usr/bin/env python3
"""
harness_v48.py - runs a dispatcher (t3's run_acquisition_v41.py or this study's
run_acquisition_v48.py) against LOCAL FAKES of the four SDK call boundaries.
No request leaves the machine: socket connect is replaced by a function that
raises and counts attempts, the API keys are dummies, and every proxy points at
a closed local port.

Usage: harness_v48.py <log.jsonl> <dispatcher.py> [dispatcher args...]
Env:   FAKE_SERVED  JSON {alias: returned id} overriding the t3 served ids
       FAKE_OUT_TOKENS  output tokens each fake answer reports (default 5)
       FAKE_THINK_TOKENS  thinking tokens each fake Gemini answer reports (default 0)
"""
import json
import os
import runpy
import socket
import sys
import threading
import time
from types import SimpleNamespace as NS

LOG, TARGET, ARGS = sys.argv[1], sys.argv[2], sys.argv[3:]
for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY", "GEMINI_API_KEY"):
    os.environ[k] = "test-dummy-not-a-key"
for k in ("HTTPS_PROXY", "HTTP_PROXY", "https_proxy", "http_proxy", "ALL_PROXY"):
    os.environ[k] = "http://127.0.0.1:9"
os.environ.pop("NO_PROXY", None)
os.environ.pop("no_proxy", None)

CONNECTS = {"n": 0}


def _no_net(self, *a, **k):
    CONNECTS["n"] += 1
    raise OSError("harness_v48: network disabled in tests")


socket.socket.connect = _no_net
socket.socket.connect_ex = _no_net
socket.create_connection = lambda *a, **k: _no_net(None)
time.sleep = lambda s: None

SERVED = {"claude-opus-4-5": "claude-opus-4-5-20251101", "claude-sonnet-4-5": "claude-sonnet-4-5-20250929",
          "gpt-4o": "gpt-4o-2024-08-06", "gpt-4o-mini": "gpt-4o-mini-2024-07-18",
          "gemini-2.5-flash": "gemini-2.5-flash", "gemini-2.5-flash-lite": "gemini-2.5-flash-lite"}
SERVED.update(json.loads(os.environ.get("FAKE_SERVED", "{}")))
OUT = int(os.environ.get("FAKE_OUT_TOKENS", "5"))
THINK = int(os.environ.get("FAKE_THINK_TOKENS", "0"))
_L = threading.Lock()


def ctx():
    for name in ("v48_provenance", "v41_provenance"):
        m = sys.modules.get(name)
        if m is not None:
            return dict(m.CURRENT)
    return {"substrate": "?", "phase": "?"}


def log(sdk, model, prompt, **params):
    c = ctx()
    model = model[len("models/"):] if model.startswith("models/") else model
    with _L, open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps({"substrate": c["substrate"], "phase": c["phase"], "sdk": sdk,
                            "model": model, "prompt": prompt, **params}) + "\n")
    return model


def answer(prompt):
    return "Yes." if ("Answer yes or no" in prompt or "yes or no" in prompt.lower()) else "1. Example Brand - a stub answer."


def fake_anthropic(self, *a, **k):
    p = k["messages"][0]["content"]
    m = log("anthropic", k["model"], p, max_tokens=k.get("max_tokens"), temperature=k.get("temperature"))
    return NS(model=SERVED[m], stop_reason="end_turn", content=[NS(type="text", text=answer(p))],
              usage=NS(input_tokens=len(p) // 4 + 1, output_tokens=OUT))


def fake_openai(self, *a, **k):
    p = k["messages"][0]["content"]
    m = log("openai", k["model"], p, max_tokens=k.get("max_tokens"), temperature=k.get("temperature"))
    return NS(model=SERVED[m], choices=[NS(finish_reason="stop", message=NS(content=answer(p)))],
              usage=NS(prompt_tokens=len(p) // 4 + 1, completion_tokens=OUT))


def _google_resp(model, p):
    fr = NS(name="STOP")
    text = answer(p)
    return NS(text=text, model_version=SERVED[model],
              candidates=[NS(finish_reason=fr, content=NS(parts=[NS(text=text)]))],
              usage_metadata=NS(prompt_token_count=len(p) // 4 + 1, candidates_token_count=OUT,
                                thoughts_token_count=THINK))


def fake_google_old(self, *a, **k):
    p = a[0] if a else k.get("contents")
    gc = k.get("generation_config")
    cap = (gc.get("max_output_tokens") if isinstance(gc, dict) else getattr(gc, "max_output_tokens", None)) if gc else None
    m = log("google-generativeai", self.model_name, p, max_tokens=cap,
            temperature=(gc.get("temperature") if isinstance(gc, dict) else None) if gc else None)
    return _google_resp(m, p)


def fake_google_new(self, *a, **k):
    p = k["contents"]
    cfg = k.get("config")
    m = log("google-genai", k["model"], p, max_tokens=getattr(cfg, "max_output_tokens", None),
            temperature=getattr(cfg, "temperature", None))
    return _google_resp(m, p)


from anthropic.resources.messages import Messages            # noqa: E402
from openai.resources.chat.completions import Completions    # noqa: E402
import google.generativeai as gga                            # noqa: E402
from google.genai.models import Models                       # noqa: E402

Messages.create = fake_anthropic
Completions.create = fake_openai
gga.GenerativeModel.generate_content = fake_google_old
Models.generate_content = fake_google_new

sys.argv = [TARGET] + ARGS
code = 0
try:
    runpy.run_path(TARGET, run_name="__main__")
except SystemExit as e:
    code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    if e.code not in (None, 0):
        print("dispatcher exit:", e.code)
with open(LOG + ".net", "w") as f:
    f.write(json.dumps({"socket_connect_attempts": CONNECTS["n"]}))
sys.exit(code)
