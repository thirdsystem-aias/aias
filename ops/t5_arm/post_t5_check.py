#!/usr/bin/env python3
"""post_t5_check.py -- read-only check of the v0.45 t5 collection, after it ends (or while it runs). No Claude, no
model call, no network, no write inside the repository (it writes one JSON summary under _runner_tmp, or --out).

It reads, with the locked modules' own functions (acquire_v0_45, budget_v0_45; imported, never edited):
  - calls answered vs expected (acquire_v0_45.EXPECTED_TOTAL = 876; prereg section 4.2 table "Total ... 876"),
  - per model and per block: raw lines, answered calls, statuses, errors, empty answers,
  - spend from the recorded usage (budget_v0_45.Ledger: judge reserve $2.50 included) against the locked $80 pause
    and $100 cap (budget_v0_45.PAUSE_AT_USD / BUDGET_CAP_USD; prereg section 4.5) and the r1 central estimate
    ($72.90 with the reserve, prereg section 4.5 "By block" table, block 7),
  - approvals recorded, open batches (batch journal), MC_Served (answers served by another model ID),
  - the collect log's result lines (exit 0 done / 5 pause / 6 stop) and refusals,
and prints a verdict with the next locked step (LOCK_STEPS 10-12).

  python3 ops/t5_arm/post_t5_check.py [--out FILE]
  AIAS_ROOT=<dir with osf/v45/data/...> (rehearsal only) reads another data root; the scripts always come from
  T5_SCRIPTS (default ~/aias/_worktrees/v0.45/osf/v45/scripts).
Exit: 0 COMPLETE; 3 needs attention or incomplete; 4 running or no data.
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
V45 = Path.home() / "aias" / "_worktrees" / "v0.45"
os.environ.setdefault("AIAS_ROOT", str(V45))
SCRIPTS = Path(os.environ.get("T5_SCRIPTS", str(V45 / "osf" / "v45" / "scripts")))
sys.path.insert(0, str(SCRIPTS))
import acquire_v0_45 as AQ  # noqa: E402
import budget_v0_45 as BG  # noqa: E402

CENTRAL_WITH_RESERVE = 72.90   # prereg v0.45 section 4.5, "By block" table, row 7, cumulative central
HIGH_WITH_RESERVE = 152.05     # same row, cumulative high
SNAP = re.compile(r"-(\d{4}-\d{2}-\d{2}|\d{8})$")


def served_ok(req, served):   # as osf/v45/lock/status_v0_45.py
    if not served:
        return True
    s = served[len("models/"):] if served.startswith("models/") else served
    return s == req or (s.startswith(req) and bool(SNAP.fullmatch(s[len(req):])))


def main():
    out = None
    if "--out" in sys.argv:
        out = Path(sys.argv[sys.argv.index("--out") + 1])
    now = dt.datetime.now(dt.timezone.utc)
    R = {"checked_utc": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "root": str(AQ.ROOT), "attention": []}
    att = R["attention"]
    procs = [(p, c[:120]) for p, (pp, c) in AQ.process_table().items() if AQ.PAID_COLLECTION.search(c) and p != os.getpid()]
    R["collection_processes"] = procs
    expected = AQ.EXPECTED_TOTAL
    R["expected_calls"] = expected
    lines, bad_json = [], 0
    if AQ.RAW_PATH.exists():
        for l in AQ.RAW_PATH.read_text(encoding="utf-8").splitlines():
            if l.strip():
                try:
                    lines.append(json.loads(l))
                except json.JSONDecodeError:
                    bad_json += 1
    done = AQ.done_ids(AQ.RAW_PATH)
    R.update(raw_file=str(AQ.RAW_PATH), raw_lines=len(lines), unparseable_lines=bad_json,
             distinct_call_ids=len({r.get("call_id") for r in lines}), answered=len(done), missing=expected - len(done))
    if bad_json:
        att.append(f"{bad_json} raw line(s) are not valid JSON")
    by_model, by_block = defaultdict(Counter), defaultdict(Counter)
    errs = defaultdict(Counter)
    for r in lines:
        m = r.get("model_requested")
        by_model[m]["lines"] += 1
        by_model[m]["status_" + str(r.get("status"))] += 1
        if r.get("error"):
            errs[m][str(r["error"])[:100]] += 1
        if r.get("status", "ok") == "ok" and not (r.get("text") or "").strip():
            by_model[m]["empty"] += 1
        try:
            b = AQ.BLOCKS.index((r["phase"], r["condition"], r["run"])) + 1
        except (KeyError, ValueError):
            b = "?"
        if r.get("call_id") in done:
            by_block[b]["answered_lines"] += 1
    first_model = {}
    for r in lines:
        first_model.setdefault(r.get("call_id"), r.get("model_requested"))
    ans_model = Counter(first_model.get(cid) for cid in done)
    R["per_model"] = {m: dict(c, answered=ans_model.get(m, 0), expected=expected // 3,
                              top_errors=errs[m].most_common(3)) for m, c in sorted(by_model.items(), key=str)}
    R["per_block_answered_lines"] = {str(k): dict(v) for k, v in sorted(by_block.items(), key=str)}
    for m in [p["model_id"] for p in AQ.PANEL]:
        if lines and ans_model.get(m, 0) == 0:
            att.append(f"{m}: no answered call (replacement rule? prereg 4.3 rule 1: calls failing with model-not-found)")
    L = BG.Ledger(AQ.RAW_PATH, AQ.STATE_PATH)
    s = L.summary()
    R["budget"] = s
    R["budget_reference"] = {"pause_at_usd": BG.PAUSE_AT_USD, "cap_usd": BG.BUDGET_CAP_USD,
                             "judge_reserve_usd": BG.JUDGE_RESERVE_USD, "central_with_reserve_usd": CENTRAL_WITH_RESERVE,
                             "high_with_reserve_usd": HIGH_WITH_RESERVE,
                             "source": "osf/v45/prereg/PRE_REGISTRATION_v0_45.md section 4.5; budget_v0_45.py"}
    spent = s["spent_usd"]
    if spent > BG.BUDGET_CAP_USD:
        att.append(f"spend ${spent:.2f} is above the ${BG.BUDGET_CAP_USD:.0f} cap")
    if spent >= BG.PAUSE_AT_USD and not s["approved_past_80"]:
        att.append(f"spend ${spent:.2f} >= ${BG.PAUSE_AT_USD:.0f} pause without a recorded approval (collection should be paused)")
    R["approvals"] = L.state().get("approvals") or {}
    R["open_batches"] = [e.get("batch_id") for e in AQ.open_batches(AQ.BATCH_LOG)] if AQ.BATCH_LOG.exists() else []
    if R["open_batches"] and not procs:
        att.append(f"{len(R['open_batches'])} batch(es) left open with no collection running: relaunch (LOCK_STEPS 10) to record them")
    mism = [(r.get("call_id"), r.get("served_model")) for r in lines
            if r.get("status") == "ok" and not served_ok(r.get("model_requested") or "", r.get("served_model"))]
    R["mc_served_mismatches"] = len(mism)
    if mism:
        att.append(f"MC_Served: {len(mism)} answer(s) served by another model ID, e.g. {mism[:3]} (prereg 4.3 rule 1)")
    log = AQ.RAW_PATH.parent / "collect_v0_45.log"
    results, refusals = [], []
    if log.exists():
        for l in log.read_text(errors="replace").splitlines():
            if l.startswith("result: "):
                results.append(l[:300])
            if re.search(r"REFUSED|ABORT|Traceback", l):
                refusals.append(l[:200])
    R["collect_log"] = str(log)
    R["result_lines"] = results[-5:]
    R["refusal_lines"] = refusals[-5:]
    last = results[-1].split()[1] if results else None
    if lines:
        R["window_deadline_utc"] = AQ.collection_deadline(AQ.RAW_PATH).isoformat()
    if procs:
        verdict, nxt, rc = "RUNNING", "wait; watch with ops/t5_arm/status_t5.sh", 4
    elif not lines:
        verdict, nxt, rc = "NO_DATA", "no t5 raw line: the collection has not run (see the arm log and the collect log)", 4
    elif last == "pause":
        verdict, nxt, rc = "PAUSED_NEEDS_PABLO", ("exit 5: send Pablo spend, answered calls and what remains; only on his "
                                                  "explicit OK relaunch with --approve-past-80 / --approve-projection (LOCK_STEPS 10)"), 3
    elif last == "stop":
        verdict, nxt, rc = "STOPPED", "exit 6 ($100 or window): over; unsent calls are missing cells (prereg 5.4); then LOCK_STEPS 12", 3
    elif len(done) >= expected and not R["open_batches"]:
        verdict, nxt, rc = "COMPLETE", "LOCK_STEPS 12: acquisition tag v0.45-acquisition-locked (push = Pablo's gate)", 0
    elif last == "done":
        verdict, nxt, rc = "INCOMPLETE", f"exit 0 with {len(done)}/{expected} answered: LOCK_STEPS 11 re-run pass (once, inside the window)", 3
    else:
        verdict, nxt, rc = "INTERRUPTED", "no result line after the last run: relaunch (ops/t5_arm/arm_t5.sh --resume = LOCK_STEPS 10)", 3
    if att and rc == 0:
        rc = 3
    R.update(verdict=verdict, next_step=nxt)
    print(f"t5 post-collection check {R['checked_utc']} (root {AQ.ROOT})")
    print(f"  answered {len(done)} of {expected} (raw lines {len(lines)}, distinct call ids {R['distinct_call_ids']})")
    for m, c in R["per_model"].items():
        print(f"  {m}: {c}")
    print(f"  spend ${spent:.4f} (incl. ${BG.JUDGE_RESERVE_USD:.2f} judge reserve); pause ${BG.PAUSE_AT_USD:.0f}, cap "
          f"${BG.BUDGET_CAP_USD:.0f}; r1 central ${CENTRAL_WITH_RESERVE:.2f} / high ${HIGH_WITH_RESERVE:.2f} with the reserve")
    print(f"  approvals {json.dumps(R['approvals'])}; open batches {R['open_batches']}; MC_Served mismatches {len(mism)}")
    print(f"  last result line: {results[-1] if results else 'none'}")
    for a in att:
        print(f"  ATTENTION: {a}")
    print(f"VERDICT: {verdict} -> {nxt}")
    if out is None:
        out = Path.home() / "aias" / "_worktrees" / "_runner_tmp" / f"t5_postcheck_{now.strftime('%Y%m%dT%H%M%SZ')}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(R, indent=2, default=str), encoding="utf-8")
    print(f"summary: {out}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
