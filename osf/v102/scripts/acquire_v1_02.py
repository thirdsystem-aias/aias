#!/usr/bin/env python3
"""acquire_v1_02.py -- v1.02, collection. The calls, the retries, the Message Batches path and the raw lines are those of v0.79's collector,
imported and not copied. Resumes where it stopped: an answered call is never sent again. Up to three attempts a request, each logged.

  --dry-run               builds the calls, prints the numbers and the cost estimate, sends nothing
  --collect --stage 1     the first 49 questions, one a brand
  --collect --stage 2     the other 245; refused unless the gate said GO
All are refused unless the availability record, the lock tag on origin and the anchor file naming its commit are in place, no locked file
differs from the tag, the window is open, and no other paid collection runs."""
import argparse
import json
import random
import sys
from concurrent.futures import ThreadPoolExecutor
from functools import partial

import config_v1_02 as K
import acquire_v0_79 as AQ
import budget_v1_02 as BG
import google_batch as GB
import build_v1_02 as BD
import lock_v1_02 as LK

AQ.WINDOW_START, AQ.WINDOW_HARD_END = K.WINDOW_START, K.WINDOW_HARD_END
AQ.MAX_BATCH = K.MAX_BATCH
RAW, JOURNAL = K.DATA / "v102_raw.jsonl", K.DATA / "v102_batches.jsonl"
JOBS = K.DATA / "v102_google_jobs.jsonl"
STATE, AVAILABLE = K.DATA / "v102_budget_state.json", K.DATA / "v102_availability.json"
STAGES = ("1", "2")


def questions(stage):
    """The locked questions of a stage, in one fixed random order, for each model."""
    locked = [json.loads(x) for x in (K.PREREG / "probes_v1_02.jsonl").read_text(encoding="utf-8").splitlines()]
    if locked != BD.probes() or len(locked) != K.N_PROBES:
        sys.exit("ABORT: the questions differ from the locked file")
    ps = [p for p in locked if p["phase"] == stage]
    random.Random(K.SEED_ORDER).shuffle(ps)
    return [{"call_id": f"{p['probe_id']}|{m['model_id']}", "substrate": p["substrate"], "phase": p["phase"], "probe_id": p["probe_id"], "brand_id": p.get("brand"), "frame_id": p["cell"],
             "model": m, "condition": "S0", "run": 1, "block": 0, "system": None, "prompt": p["prompt"]} for m in K.PANEL for p in ps]


GOOGLE_STAGES, GOOGLE_UNIT = STAGES, None      # jobs are cut from the random order as it stands


def google_route(ledger, raw=RAW, journal=JOBS, **k):
    """Gemini's way: Google's batch service, by the rules at the top of google_batch.py. It knows the questions of all stages, to take over a job that an earlier run left."""
    return GB.Route(AQ, "v102", raw, journal, ledger, [s for st in STAGES for s in questions(st)], unit=GOOGLE_UNIT, **k)


def good(path):
    """call_id -> its first answered line."""
    out = {}
    if path.exists():
        for x in path.read_text(encoding="utf-8").splitlines():
            r = json.loads(x)
            if r.get("status") == "ok" and (r.get("text") or "").strip():
                out.setdefault(r["call_id"], r)
    return out


def run(specs, ledger, path, runners, log=print):
    """One worker a model."""
    done, write = set(good(path)), AQ.make_writer(path, log)
    todo = [s for s in specs if s["call_id"] not in done]
    groups = [[s for s in todo if s["model"]["model_id"] == m] for m in dict.fromkeys(s["model"]["model_id"] for s in todo)]
    if not groups:
        return "done"
    log(f"{len(todo)} calls to send; {ledger.summary()}")
    with ThreadPoolExecutor(max_workers=len(groups)) as pool:
        res = list(pool.map(lambda g: runners[g[0]["model"]["mode"]](g, ledger, write), groups))
    for st in ("stop", "pause"):
        if st in res:
            log(f"HALT ({st}): {ledger.halt_reason or ''} {ledger.summary()}")
            return st
    return "done"


def dry_run():
    n = [len(questions(st)) for st in STAGES]
    for st, k in zip(STAGES, n):
        print(f"stage {st}: {k} calls")
    ok = sum(n) == K.N_CALLS
    print(f"TOTAL calls: {sum(n)} (expected {K.N_CALLS}) -> {'OK' if ok else 'MISMATCH'}")
    print("sampling settings sent to Claude:", AQ.confirm_no_sampling_params() or "none")
    d = json.loads((K.PREREG / "cost_estimate_v1_02.json").read_text(encoding="utf-8"))["total"]
    print(f"cost: expected ${d['expected']:.2f}, high ${d['high']:.2f}; pause at ${K.PAUSE_USD:.0f}, hard stop at ${K.STOP_USD:.0f}")
    print("nothing sent.")
    return 0 if ok else 1


def models_on_record():
    m = json.loads(AVAILABLE.read_text(encoding="utf-8"))["models"] if AVAILABLE.exists() else {}
    bad = K.blocking([k for k, v in m.items() if v.get("available")])
    if bad:
        sys.exit("REFUSED: not on record as served: " + ", ".join(bad))


def collect(stage, note=None):
    AQ.other_collection_guard()
    AQ.window_open_guard()
    models_on_record()
    commit = LK.lock_commit()
    fault = LK.anchor_fault(commit)
    if fault:
        sys.exit("REFUSED: " + fault)
    if stage != "1":
        LK.said("v102_gate.json", "GO")
    AQ.require_keys()
    ledger = BG.Ledger(RAW, STATE)
    if note:
        ledger.approve("past_80", note)      # the name in the old ledger; here it means past the pause
    google = google_route(ledger)      # sets aside the money of a job that an earlier run left open
    AQ.DEADLINE = GB.deadline(AQ, RAW, [JOURNAL, JOBS])      # 72 hours from the first question
    google.ready()
    specs = questions(stage)
    n = AQ.recover_batches([s for st in STAGES for s in questions(st)], ledger, AQ.make_writer(RAW), JOURNAL, RAW)
    print(f"tag {commit[:8]}; {n} batches recovered; {len(specs)} calls in this stage; {ledger.summary()}; no request after {AQ.DEADLINE.isoformat()}")
    st = run(specs, ledger, RAW, {"batch": GB.by_maker(partial(AQ.run_anthropic_batch, journal=JOURNAL), google.run), "standard": GB.live(AQ.run_sync)})
    left = len({s["call_id"] for s in specs} - set(good(RAW)))
    print(f"result: {st}; {left} calls without an answer; {ledger.summary()}")
    return {"done": 0, "pause": 5, "stop": 6}[st]


def settle(name, usd, who):
    """A person's word on what Google billed for a job that it didn't finish, or that nobody can find. A dated entry says the same."""
    AQ.other_collection_guard()
    AQ.require_keys()
    google_route(BG.Ledger(RAW, STATE)).settle(name, usd, who)
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="AIAS v1.02 collection")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--collect", action="store_true")
    ap.add_argument("--stage", choices=STAGES)
    ap.add_argument("--approve-past-pause", metavar="WHO, WHEN")
    ap.add_argument("--google-settle", nargs=3, metavar=("JOB", "USD", "WHO, WHEN"))
    a = ap.parse_args()
    if a.google_settle:
        sys.exit(settle(*a.google_settle))
    if a.dry_run == a.collect or (a.collect and not a.stage):
        ap.error("choose --dry-run, or --collect with --stage")
    sys.exit(dry_run() if a.dry_run else collect(a.stage, a.approve_past_pause))
