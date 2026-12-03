#!/usr/bin/env python3
"""
guard_v48.py - budget guard for the Option B legacy round (L5), study v0.48.

The verbatim t3 runners have no budget guard, so the dispatcher wraps every SDK
call (retries included) with this guard:

  * before a call: reserve its worst case = input (prompt characters, which bound
    the token count from above) + output at the cap the runner sends
    (max_tokens / max_output_tokens), or at the model's output limit when the
    runner sends no cap (Gemini in v0.20-v0.22: 65,536, models.get read 2026-12-03).
    The call is NOT sent if spend + open reservations + this reservation would pass
    the HARD STOP ($10). Once spend reaches the PAUSE level ($5) no further call is
    sent either; the round then waits for the pre-registrant's go (section 7).
  * after a call: spend += recorded usage x price (input; output plus thinking).

A blocked call raises GuardBlocked inside the runner, which records it as a failed
call; it counts as unanswered (section 5.3). Prices: vendor pricing pages read
2026-12-03 (prereg/price_reads_v48.md).
"""
import json
import threading
from pathlib import Path

PAUSE_USD = 5.00
HARD_STOP_USD = 10.00

# US$ per 1M tokens (input, output). Read on the vendors' pages 2026-12-03.
PRICES = {
    "claude-opus-4-5":       (5.00, 25.00),
    "claude-sonnet-4-5":     (3.00, 15.00),   # retired; only in filter-off tests
    "gpt-4o":                (2.50, 10.00),
    "gpt-4o-mini":           (0.15, 0.60),
    "gemini-2.5-flash":      (0.30, 2.50),
    "gemini-2.5-flash-lite": (0.10, 0.40),
    "claude-sonnet-5-5":     (2.00, 10.00),   # v0.23 judge (coding step)
}
DEFAULT_OUTPUT_LIMIT = {"gemini-2.5-flash": 65536, "gemini-2.5-flash-lite": 65536}


class GuardBlocked(Exception):
    """Raised before a call that the guard does not allow; nothing is sent. The message
    carries no number, so no runner mistakes it for an HTTP status (v0.20-v0.22 treat
    401 or 403 in an error text as an auth failure and abort the phase)."""


def _norm(alias):
    a = alias or ""
    return a[len("models/"):] if a.startswith("models/") else a


class Guard:
    def __init__(self, state_path=None, pause=PAUSE_USD, stop=HARD_STOP_USD, spent=0.0):
        self.pause, self.stop = pause, stop
        self.spent = float(spent)
        self.open = {}            # reservation id -> usd
        self.next_id = 0
        self.state = "running"    # running | paused | stopped
        self.blocked = 0
        self.max_committed = 0.0
        self.lock = threading.Lock()
        self.state_path = Path(state_path) if state_path else None

    def reserve(self, alias, prompt_chars, max_out):
        m = _norm(alias)
        if m not in PRICES:
            raise GuardBlocked(f"guard: no price for {m!r}; call not sent")
        pin, pout = PRICES[m]
        cap = max_out if max_out else DEFAULT_OUTPUT_LIMIT.get(m)
        if cap is None:
            raise GuardBlocked(f"guard: no output cap known for {m!r}; call not sent")
        usd = (max(int(prompt_chars), 1) * pin + int(cap) * pout) / 1e6
        with self.lock:
            if self.state != "running":
                self.blocked += 1
                raise GuardBlocked(f"budget guard {self.state}; call not sent")
            committed = self.spent + sum(self.open.values()) + usd
            if committed > self.stop:
                self.state = "stopped"
                self.blocked += 1
                self._save()
                raise GuardBlocked("budget guard hard stop reached; call not sent")
            rid = self.next_id
            self.next_id += 1
            self.open[rid] = usd
            self.max_committed = max(self.max_committed, committed)
            return rid

    def settle(self, rid, alias, in_tok, out_tok, think_tok):
        pin, pout = PRICES[_norm(alias)]
        cost = ((in_tok or 0) * pin + ((out_tok or 0) + (think_tok or 0)) * pout) / 1e6
        with self.lock:
            self.open.pop(rid, None)
            self.spent += cost
            if self.state == "running" and self.spent >= self.pause:
                self.state = "paused"
            self._save()
            return cost, self.spent

    def release(self, rid):
        """A call that raised before any usage was returned: drop its reservation."""
        with self.lock:
            self.open.pop(rid, None)

    def _save(self):
        if self.state_path:
            self.state_path.parent.mkdir(parents=True, exist_ok=True)
            self.state_path.write_text(json.dumps({
                "spent_usd": round(self.spent, 8), "state": self.state,
                "pause_usd": self.pause, "hard_stop_usd": self.stop,
                "blocked_calls": self.blocked,
                "max_committed_usd": round(self.max_committed, 8)}, indent=1))
