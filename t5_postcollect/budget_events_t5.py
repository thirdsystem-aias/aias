#!/usr/bin/env python3
"""
budget_events_t5.py -- reads the t5 collection log (osf/v45/data/collect_v0_45.log, written by the locked
acquire_v0_45.py --collect) and (1) says whether the collection has finished, (2) extracts the budget guard's pauses
and stops as the BUDGET_EVENTS list that papers/v0_45/fill_paper_v0_45.py needs in its facts file (RUNBOOK_t5 step 8).

Not a locked file; reads only. No model call, no network.

What the locked code prints (acquire_v0_45.py, v0.45 @ 47f1748):
  run_collection:  "HALT (pause|stop) in block N: {ledger summary}"      (line 905)
                   "PAUSE (projection) after block N: {ledger summary}"   (line 914)
  collect():       "result: done|pause|stop {ledger summary}"              (line 942; exit 0 / 5 / 6)
The summary is a Python dict repr with "halt_reason" (budget_v0_45.Ledger.summary): "spend $X >= $80" (pause),
"spend $X + worst case would pass $100" (stop), "projection: spend $X + 2 x block cost $Y = $Z > $100" or
"collection window ended at <utc>" (window stop). Each reason is copied verbatim; no number is computed here.
Approvals are NOT listed: budget_v0_45.Ledger writes them to t5_budget_state.json, and the fill adds them itself.

  python3 budget_events_t5.py --log LOG [--out facts_budget_events.json] [--state]
--state prints one word and exits: finished | paused | running | none
  finished = the last "result:" line is "done" or "stop" (a "done" with fewer than 876 answered calls still needs the
             re-run pass, LOCK_STEPS 11: the caller checks the answered count separately)
  paused   = the last "result:" line is "pause" (Pablo's OK needed, LOCK_STEPS 10)
  running  = a "prereg guard passed" line comes after the last "result:" line (an invocation in progress)
  none     = no invocation logged
"""
import argparse
import ast
import json
import re
import sys
from pathlib import Path

BLOCKS = [("B", "S0", 1), ("B", "S0", 2), ("B", "S0", 3), ("A", "S0", 1), ("B", "S1", 1), ("B", "S1", 2), ("B", "S1", 3)]
NAMES = {"B": "category questions", "A": "brand questions", "S0": "without search", "S1": "with web search"}
HALT = re.compile(r"^HALT \((pause|stop)\) in block (\d+): (\{.*\})\s*$")
PROJ = re.compile(r"^PAUSE \(projection\) after block (\d+): (\{.*\})\s*$")
RESULT = re.compile(r"^result: (done|pause|stop) (\{.*\})\s*$")
GUARD = re.compile(r"^prereg guard passed: ")


def block_words(n):
    ph, cond, run = BLOCKS[n - 1]
    return f"block {n} ({NAMES[ph]} {NAMES[cond]}, run {run})"


def summary(s):
    try:
        return ast.literal_eval(s)
    except Exception:
        return {}


def parse(lines):
    """-> (state, events, sources). events: BUDGET_EVENTS sentences; sources: [(line number, line)]."""
    events, sources, last_result, last_guard, last_kind = [], [], -1, -1, None
    for i, raw in enumerate(lines, 1):
        line = raw.rstrip("\n")
        if GUARD.match(line):
            last_guard = i
        m = RESULT.match(line)
        if m:
            last_result, last_kind = i, m.group(1)
            continue
        m = HALT.match(line)
        if m:
            kind, n, s = m.group(1), int(m.group(2)), summary(m.group(3))
            reason = s.get("halt_reason")
            if kind == "pause":
                text = f"the budget guard paused collection in {block_words(n)}"
            elif reason and str(reason).startswith("collection window ended"):
                text = f"collection stopped at the end of the collection window in {block_words(n)}"
            else:
                text = f"the budget guard stopped collection in {block_words(n)}"
            events.append(text + (f" ({reason})" if reason else " (no reason recorded in the log)"))
            sources.append((i, line[:300]))
            continue
        m = PROJ.match(line)
        if m:
            n, s = int(m.group(1)), summary(m.group(2))
            reason = s.get("halt_reason")
            events.append(f"the projection rule paused collection after {block_words(n)}" + (f" ({reason})" if reason else ""))
            sources.append((i, line[:300]))
    if last_guard < 0 and last_result < 0:
        state = "none"
    elif last_guard > last_result:
        state = "running"
    else:
        state = {"done": "finished", "stop": "finished", "pause": "paused"}[last_kind]
    return state, events, sources, last_kind


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--log", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=None, help="write {BUDGET_EVENTS, sources, last_result} here")
    ap.add_argument("--state", action="store_true")
    a = ap.parse_args(argv)
    lines = a.log.read_text(encoding="utf-8", errors="replace").splitlines() if a.log.exists() else []
    state, events, sources, last_kind = parse(lines)
    if a.state:
        print(state)
        return 0
    rec = {"BUDGET_EVENTS": events, "last_result": last_kind, "state": state, "log": str(a.log),
           "sources": [{"line": n, "text": t} for n, t in sources],
           "note": "copied from the collection log by t5_postcollect/budget_events_t5.py; approvals come from "
                   "t5_budget_state.json via the fill; read before use"}
    if a.out:
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"state": state, "last_result": last_kind, "BUDGET_EVENTS": events}, ensure_ascii=False))
    for n, t in sources:
        print(f"  log line {n}: {t}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
