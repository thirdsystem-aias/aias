#!/usr/bin/env python3
"""budget_v0_64.py -- AIAS(TM) v0.64 "Muse Spark" (r2): Meta's price row, the cost of a call from its ACTUAL
recorded usage, and the collection budget guard (PRE_REGISTRATION_v0_64.md section 4.6).

Hand-edited copy of osf/v45/scripts/budget_v0_45.py (v0.42's Ledger). Changed: ONE price row (Meta, standard id, per 1M
tokens: input 1.25, cached input 0.15, output 4.25; the `-contributor` ids are not priced and are refused); cost from
the usage fields of an OpenAI-compatible chat response (prompt_tokens, completion_tokens, optional cached tokens in
prompt_tokens_details); two pause levels (config PAUSE_LEVELS_USD: US$20 and US$80, each lifted by its own recorded
approval); judge reserve US$1.50; the interface-check spend carried into the ledger. Unchanged logic: worst case reserved
before every request; hard stop at US$100 including reservations; thread-safe; spend read from the raw file.
Output is billed on completion_tokens (Meta's docs; reasoning tokens are assumed to be inside it and the interface
check records whether the API reports them inside it). Cost uses recorded usage fields only, never answer text.
"""
import json
import threading
from datetime import datetime, timezone
from pathlib import Path

import config_v0_64 as CFG

P_IN, P_CACHED, P_OUT = (CFG.PRICE_USD_PER_M[k] for k in ("input", "cached_input", "output"))


def is_priced(model):
    """Only the standard `muse-spark-X.Y` id has a price here (-contributor and preview ids are excluded by design)."""
    return bool(model) and CFG.MODEL_ID_RE.match(str(model)) is not None


def served_base(model):
    """A dated snapshot ('muse-spark-1.3-2026-12-10') is priced as its base id."""
    import re
    m = re.fullmatch(r"(muse-spark-\d+\.\d+)-\d{4}-?\d{2}-?\d{2}", str(model or ""))
    return m.group(1) if m else model


def usage_cost(prompt_tokens, completion_tokens, cached_tokens=0):
    """USD of one billed request from its usage fields (None counts as 0)."""
    pt, ct, cached = prompt_tokens or 0, completion_tokens or 0, min(cached_tokens or 0, prompt_tokens or 0)
    return ((pt - cached) * P_IN + cached * P_CACHED + ct * P_OUT) / 1e6


def part_cost(part):
    return usage_cost(part.get("input_tokens"), part.get("output_tokens"), part.get("cached_tokens"))


def record_cost(rec):
    """USD of one raw line, from its recorded usage_parts (every billed request of the attempt chain)."""
    model = rec.get("model_requested") or rec.get("model")
    if not is_priced(served_base(model)):
        return 0.0
    parts = rec.get("usage_parts")
    if parts is None:
        parts = [{"input_tokens": rec.get("input_tokens"), "output_tokens": rec.get("output_tokens"),
                  "cached_tokens": rec.get("cached_tokens")}] if rec.get("input_tokens") is not None or \
            rec.get("output_tokens") is not None else []
    return sum(part_cost(p) for p in parts)


def worst_case(model=None):
    """Reservation for one request: input at CFG.WORST_INPUT_TOKENS, output at the cap."""
    return (CFG.WORST_INPUT_TOKENS * P_IN + CFG.OUTPUT_CAP * P_OUT) / 1e6


class Ledger:
    """Thread-safe spend ledger for one collection. spent = judge reserve + interface-check cost + cost of every raw
    line already written; requests reserve their worst case first."""

    def __init__(self, raw_path, state_path, cap=None, pause_levels=None, judge_reserve=None, extra_spent=0.0):
        self.raw_path, self.state_path = Path(raw_path), Path(state_path)
        self.cap = CFG.BUDGET_CAP_USD if cap is None else cap
        self.pause_levels = list(CFG.PAUSE_LEVELS_USD if pause_levels is None else pause_levels)
        self.judge_reserve = CFG.JUDGE_RESERVE_USD if judge_reserve is None else judge_reserve
        self.extra = extra_spent
        self.lock = threading.Lock()
        self.actual = 0.0
        self.reserved = {}
        self._next = 0
        self.halted = None          # None | "pause" | "stop"
        self.halt_reason = None
        if self.raw_path.exists():
            for line in self.raw_path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    try:
                        self.actual += record_cost(json.loads(line))
                    except (json.JSONDecodeError, KeyError):
                        continue

    # ---- approvals (one per pause level, plus the projection pause)
    @staticmethod
    def level_name(level):
        return f"past_{int(level)}"

    def state(self):
        if self.state_path.exists():
            try:
                return json.loads(self.state_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                return {}
        return {}

    def approved(self, kind):
        return bool((self.state().get("approvals") or {}).get(kind))

    def approve(self, kind, note):
        allowed = {self.level_name(l) for l in self.pause_levels} | {"projection"}
        if kind not in allowed:
            raise ValueError(kind)
        st = self.state()
        st.setdefault("approvals", {})[kind] = {"note": note, "utc": datetime.now(timezone.utc).isoformat(),
                                                "spent_at_approval_usd": round(self.spent(), 4)}
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        self.state_path.write_text(json.dumps(st, indent=2), encoding="utf-8")
        return st

    def halt(self, kind, reason):
        with self.lock:
            self.halted, self.halt_reason = kind, reason

    # ---- accounting
    def spent(self):
        return self.judge_reserve + self.extra + self.actual

    def _pause_needed(self):
        """The lowest pause level that spend has reached and that has no approval, else None."""
        for lv in sorted(self.pause_levels):
            if self.spent() >= lv and not self.approved(self.level_name(lv)):
                return lv
        return None

    def reserve(self, amount):
        """-> (status, token). status: 'ok' | 'wait' | 'pause' | 'stop'."""
        with self.lock:
            if self.halted:
                return self.halted, None
            lv = self._pause_needed()
            if lv is not None:
                self.halted, self.halt_reason = "pause", f"spend ${self.spent():.2f} >= ${lv:.0f}"
                return "pause", None
            if self.spent() + sum(self.reserved.values()) + amount > self.cap:
                if self.reserved and self.spent() + amount <= self.cap:
                    return "wait", None
                self.halted, self.halt_reason = "stop", f"spend ${self.spent():.2f} + worst case would pass ${self.cap:.0f}"
                return "stop", None
            self._next += 1
            self.reserved[self._next] = amount
            return "ok", self._next

    def settle(self, token, actual_usd):
        with self.lock:
            if token is not None:
                self.reserved.pop(token, None)
            self.actual += actual_usd

    def summary(self):
        with self.lock:
            return {"actual_calls_usd": round(self.actual, 4), "judge_reserve_usd": self.judge_reserve,
                    "interface_check_usd": round(self.extra, 6), "spent_usd": round(self.spent(), 4),
                    "reserved_in_flight_usd": round(sum(self.reserved.values()), 4),
                    "pause_levels_usd": self.pause_levels, "cap_usd": self.cap,
                    "approvals": sorted((self.state().get("approvals") or {})), "halted": self.halted,
                    "halt_reason": self.halt_reason}


def projection(spent_usd, block_cost_usd, remaining_calls=None, basis_calls=None):
    """Section 4.6 (iii): spend + (M4's actual cost x remaining Part 2 calls / M4's calls). -> USD."""
    rem = CFG.PROJECTION_REMAINING_CALLS if remaining_calls is None else remaining_calls
    basis = CFG.PROJECTION_BASIS_CALLS if basis_calls is None else basis_calls
    return spent_usd + block_cost_usd * rem / basis
