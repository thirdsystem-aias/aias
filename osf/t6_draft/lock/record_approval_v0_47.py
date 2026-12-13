#!/usr/bin/env python3
"""Record the $80 approval of decision D7 once, when collection starts and before the first call
(osf/v47/prereg/LOCK_STEPS.md step 11a). No model call.

Decision D7 (confirmed 2026-12-12, 18:40 US Central) answers the $80 pause in advance: it is approved inside blocks 5 to 7
and inside block 4x, and the $100 hard stop stays in force. The script writes that approval, with its note, into
osf/v47/data/t6_budget_state.json through the ledger's own `approve("past_80", ...)`, so the ledger and the status script
read it as any other approval. It refuses when the raw file already holds a line (the first call has been made), when the
approval exists, or when the budget state is unreadable. It never records the projection approval: that pause ends the run
after block 5 (decision D7, P1).
Usage: python3 osf/v47/lock/record_approval_v0_47.py [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
sys.path.insert(0, str(ROOT / "osf/v47/scripts"))
import budget_v0_47 as BG  # noqa: E402

RAW = ROOT / "osf/v47/data/t6_raw.jsonl"
STATE = ROOT / "osf/v47/data/t6_budget_state.json"
NOTE = ("decision D7 of the pre-registration (confirmed 2026-12-12, 18:40 US Central): the $80 pause is approved inside blocks 5 "
        "to 7 and inside block 4x; the $100 hard stop is unchanged; the projection pause after block 5 is not approved")


def record(raw=RAW, state=STATE, note=NOTE, dry_run=False):
    raw, state = Path(raw), Path(state)
    if raw.exists() and raw.read_text(encoding="utf-8").strip():
        raise SystemExit("REFUSED: the raw file already holds a line; the approval is recorded before the first call")
    led = BG.Ledger(raw, state)
    if led.approved("past_80"):
        raise SystemExit("REFUSED: the $80 approval is already recorded")
    if dry_run:
        return {"past_80": {"note": note}}
    return led.approve("past_80", note)["approvals"]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    out = record(dry_run=a.dry_run)
    print(("would record: " if a.dry_run else f"recorded in {STATE}: ") + str(out["past_80"]["note"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
