#!/usr/bin/env python3
"""
harness_code_v48.py - runs code_v48.py against a LOCAL FAKE of the Anthropic SDK call boundary (study v0.48).
No request leaves the machine: socket connect raises and counts attempts, the API keys are dummies, every proxy
points at a closed local port. The fake judge answers "R2" to every recognition request and logs every request's
parameters (model, max_tokens, whether temperature was sent, extra_body, the first characters of the system prompt,
the v48 sidecar context).

Usage: harness_code_v48.py <log.jsonl> <code_v48.py> [args...]
"""
import json
import os
import runpy
import socket
import sys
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
    raise OSError("harness_code_v48: network disabled in tests")


socket.socket.connect = _no_net
socket.socket.connect_ex = _no_net
socket.create_connection = lambda *a, **k: _no_net(None)
time.sleep = lambda s: None


def fake_anthropic(self, *a, **k):
    prov = sys.modules.get("v48_provenance")
    rec = {"model": k.get("model"), "max_tokens": k.get("max_tokens"), "has_temperature": "temperature" in k,
           "extra_body": k.get("extra_body"), "system_head": (k.get("system") or "")[:48],
           "ctx": dict(prov.CURRENT) if prov else None}
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec) + "\n")
    return NS(model="claude-sonnet-5-5", stop_reason="end_turn",
              content=[NS(type="thinking", thinking=""), NS(type="text", text="R2")],
              usage=NS(input_tokens=400, output_tokens=3))


from anthropic.resources.messages import Messages   # noqa: E402
Messages.create = fake_anthropic

sys.argv = [TARGET] + ARGS
code = 0
try:
    runpy.run_path(TARGET, run_name="__main__")
except SystemExit as e:
    code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
with open(LOG + ".net", "w") as f:
    f.write(json.dumps({"socket_connect_attempts": CONNECTS["n"]}))
sys.exit(code)
