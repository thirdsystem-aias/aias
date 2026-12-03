#!/usr/bin/env python3
"""
v48_provenance.py - provenance SIDECAR for the Option B legacy round (L5), study v0.48.

Forked from osf/v41/scripts/v41_provenance.py (t3). Logging only. Per provider call
(each SDK call, retries included) it tees the requested alias, the provider-returned
model id (Anthropic/OpenAI `model`, Gemini `model_version`), finish reason, input,
output and thinking tokens, the call's cost at the pre-registered prices and the
cumulative spend. It never touches a runner's output schema.

Changes from v41: the sidecar path is set by the dispatcher (set_sidecar), so tests
and the dry run write to a scratch directory; columns input_tokens, max_tokens_requested,
cost_usd and cum_spend_usd added (budget guard, MC_Served, MC_Truncation); the alias
from the old Gemini SDK ("models/gemini-2.5-flash") is stored without "models/".
"""
import csv
import threading
from datetime import datetime, timezone
from pathlib import Path

FIELDS = ["substrate", "phase", "call_index", "alias", "returned_model_id",
          "finish_reason", "input_tokens", "output_tokens", "thinking_tokens",
          "max_tokens_requested", "cost_usd", "cum_spend_usd", "timestamp"]

_LOCK = threading.Lock()
_COUNTER = {}
SIDECAR = {"path": None}
CURRENT = {"substrate": "?", "phase": "?"}


def set_sidecar(path) -> None:
    SIDECAR["path"] = Path(path)
    _COUNTER.clear()


def set_context(substrate: str, phase: str) -> None:
    CURRENT["substrate"] = substrate
    CURRENT["phase"] = phase


def norm_alias(alias) -> str:
    a = alias or ""
    return a[len("models/"):] if a.startswith("models/") else a


def _b(v):
    return "" if v is None else v


def record(alias, returned_model_id, finish_reason=None, input_tokens=None,
           output_tokens=None, thinking_tokens=None, max_tokens_requested=None,
           cost_usd=None, cum_spend_usd=None) -> None:
    """Append one provenance row. Thread-safe (runners use thread pools)."""
    p = SIDECAR["path"]
    if p is None:
        raise RuntimeError("v48_provenance: sidecar path not set")
    sub, ph = CURRENT["substrate"], CURRENT["phase"]
    with _LOCK:
        p.parent.mkdir(parents=True, exist_ok=True)
        is_new = not p.exists()
        idx = _COUNTER.get((sub, ph), 0) + 1
        _COUNTER[(sub, ph)] = idx
        with open(p, "a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            if is_new:
                w.writeheader()
            w.writerow({
                "substrate": sub, "phase": ph, "call_index": idx,
                "alias": norm_alias(alias), "returned_model_id": returned_model_id or "",
                "finish_reason": "" if finish_reason is None else str(finish_reason),
                "input_tokens": _b(input_tokens), "output_tokens": _b(output_tokens),
                "thinking_tokens": _b(thinking_tokens),
                "max_tokens_requested": _b(max_tokens_requested),
                "cost_usd": "" if cost_usd is None else f"{cost_usd:.8f}",
                "cum_spend_usd": "" if cum_spend_usd is None else f"{cum_spend_usd:.8f}",
                "timestamp": datetime.now(timezone.utc).isoformat(),
            })
