#!/usr/bin/env python3
"""
p6_arm_v1_34.py -- AIAS(TM) v1.34: the P6 contingent arm. The collection script is a STUB and refuses to run.

The arm cannot be coded until the t6 pre-registration locks (its file names, run counts and record identifier come from that
lock; the script will be a fork of t6's locked acquisition script, section 9.7). The specification is in p6_arm_spec_v1_34.txt.
No model is called and no network is used here.

What is coded now are the two pure rules that the lock fixes, so that they can be tested before any call exists:
  * unsent_calls: the arm's call list (section 11, reasons a to e);
  * record_approval and budget_action: the arm's own 80 USD approval, recorded before its first call as t6 does with its P4
    (decision 2 of 2026-12-13), and its 100 USD hard stop.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import config_v1_34 as CFG  # noqa: E402

MESSAGE = ("REFUSED: the P6 contingent arm is not coded. It needs the locked t6 pre-registration; "
           "see p6_arm_spec_v1_34.txt. Stage 1 runs without the arm (and reports no P6 arm label) until its records exist.")

REASONS = {"a": "t6's projection pause after block 5 (t6 r5 section 4.5, decision P1)",
           "b": "t6's $80 pause, if it stayed in place (not expected: t6 records its approval before its first call, decision P4)",
           "c": "t6's $100 stop",
           "d": "a stop of one model by one of t6's collection guards, not cleared within t6's window (t6 r5 section 4.4, decision P2)",
           "e": "the close of t6's window"}


def unsent_calls(design, t6_call_ids, events):
    """The arm's call list.

    design        the search-on calls of t6's design for blocks 5 to 7 on the Anthropic and OpenAI models: dicts with `call_id`,
                  `model`, `provider` and `block` (5, 6 or 7). Calls of any other provider are never listed.
    t6_call_ids   the call ids that t6's raw file at its acquisition-locked tag holds a record for (answered or not). A call with a
                  record was sent: it is not sent again, whether it stayed unanswered or t6's guards made it final.
    events        what t6's record shows: `projection_pause_after_block` (int or None), `pause_80_in_place` (bool), `stop_100`
                  (bool), `model_guard_stops` (models stopped by a guard and not cleared in the window) and `window_closed` (bool).

    Returns the unsent calls, each with the first of the reasons (a) to (e) that applies, in this order; a call that is unsent
    for none of them is not the arm's. Calls are asked under t6's own guards, and a trip in the arm stops that model for the rest of
    the arm (`stop_model_on_trip`)."""
    sent = set(t6_call_ids)
    out = []
    for c in design:
        if c.get("provider") not in CFG.PROVIDERS or c["call_id"] in sent:
            continue
        reason = None
        pp = events.get("projection_pause_after_block")
        if pp is not None and c["block"] > pp:
            reason = "a"
        elif events.get("pause_80_in_place"):
            reason = "b"
        elif events.get("stop_100"):
            reason = "c"
        elif c["model"] in (events.get("model_guard_stops") or ()):
            reason = "d"
        elif events.get("window_closed"):
            reason = "e"
        if reason:
            out.append(dict(c, reason=reason, reason_text=REASONS[reason], stop_model_on_trip=True))
    return out


def record_approval(approval_path, raw_path, now=None):
    """Writes the arm's approval of its own 80 USD line once, before its first call (as t6's lock/record_approval does with P4).
    Refuses after any raw line exists or when the approval is already there. The 100 USD stop is unchanged."""
    ap, rp = Path(approval_path), Path(raw_path)
    if ap.exists():
        raise SystemExit("REFUSED: the P6 arm's approval is already recorded.")
    if rp.exists() and rp.read_text(encoding="utf-8").strip():
        raise SystemExit("REFUSED: the arm has already sent a call, so its approval can no longer be recorded in advance.")
    rec = {"approved_line_usd": CFG.P6_PAUSE_USD, "hard_stop_usd": CFG.P6_CAP_USD,
           "recorded_utc": now or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "note": "the arm's own 80 USD line is approved in advance; the 100 USD stop stays in force; counted apart from t6's ledger"}
    ap.parent.mkdir(parents=True, exist_ok=True)
    ap.write_text(json.dumps(rec, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return rec


def budget_action(spent_usd, approval_recorded):
    """The arm's own spend against its own line and cap: 'stop' at or above the 100 USD cap; 'pause' at or above 80 USD unless the
    approval was recorded in advance; otherwise 'go'. A pause does not resume without the record."""
    if spent_usd >= CFG.P6_CAP_USD:
        return "stop"
    if spent_usd >= CFG.P6_PAUSE_USD and not approval_recorded:
        return "pause"
    return "go"


def main(argv=None):
    print(MESSAGE, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
