#!/usr/bin/env python3
"""v0.49 acquisition runner (PRE_REGISTRATION section 5.3, 5.6, 11): 3 models x 92 prompts x 5 runs = 1,380 calls.

DRAFT r6 KIT. Written, tested and dry-run in mock mode only. It has never made a real model call. `--collect` refuses
until every guard below passes; `--mock` runs the whole path on fake providers with every socket blocked and spends nothing.

Modes (exactly one):
  --mock        full path on fake providers, journal, crash, resume, batch recovery, re-run pass, summary; no network, no money
  --collect     the paid collection (refused unless all guards pass)

Guards of --collect (section 5.6, 11.2): the lock tag v0.49-prereg* is on origin; the OSF anchor record exists; t6's completion
record exists; no other acquire_v*.py --collect runs; the UTC window is open; the model re-read record is less than 48 hours old
and shows each locked model as not retired and still listed under its id (pre-first-call gate; a newer flagship is recorded in
the record and does not stop the collection); prices_read_<today>.json with every model read today; the pinned files match their SHA-256; ANTHROPIC_API_KEY,
OPENAI_API_KEY and GOOGLE_API_KEY (or GEMINI_API_KEY) are present in the environment.

Money: hard cap $100 for all v0.49 calls including re-sends and the $0.8988 pre-lock check; before each request (each Fable
batch chunk counts all its requests) the worst case (16,384 output tokens plus input) is added to recorded spend and requests in
flight and nothing is sent past the cap. A Fable batch is at most 115 requests; if its worst case does not fit under the cap, the
batch is SPLIT to the number of requests that fit (ledger.fit) and the rest wait; with no request fitting the run stops and
reports. At $80 RECORDED spend (spend including the pre-lock check) the collection PAUSES for Pablo before the next request or
batch; it does not resume on its own.

Stop rules: an answer that stops at the length limit before naming a brand stops the collection (section 5.6, as v0.40 4.7/4.8);
a served model id that is neither the requested id nor the requested id plus a date suffix (-YYYYMMDD) stops it too (section 5.1).
Order (section 5.3): per model and run, P0 first (seed 490100 + run), then Q0 and personas (seed 490200 + run); the same order for
every model; Fable's P0 requests go first, in 4 batches of at most 115. One re-run pass for failed calls.
"""
import argparse
import hashlib
import json
import os
import random
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "length_check"))
sys.dont_write_bytecode = True

import length_check_v0_49 as LC  # noqa: E402  (pins v0.40's call functions and checks them at import)

PROBES_PATH = HERE / "probes_v0_49.jsonl"
PROBES_SHA256 = "d60dde1a0b8cadab400c0b0a99d72bc08222fc0d7e1ba912ce7b18e8f1bf8901"
MODELS = LC.MODELS
RUNS = 5
N_PROMPTS = 92
N_CALLS = len(MODELS) * RUNS * N_PROMPTS          # 1,380
CAP_USD = 100.0
PAUSE_USD = 80.0
PRELOCK_SPEND_USD = 0.8988                        # the length check, counted against the cap (section 5.6)
BATCH_SIZE = 115
SEED_P0, SEED_OTHER = 490100, 490200
MAX_PASSES = 2                                    # first pass plus one re-run pass
WINDOWS = [(datetime(2027, 2, 15, 0, 0, tzinfo=timezone.utc), datetime(2027, 3, 5, 23, 59, tzinfo=timezone.utc)),
           (datetime(2027, 3, 8, 0, 0, tzinfo=timezone.utc), datetime(2027, 3, 19, 23, 59, tzinfo=timezone.utc))]
REREAD_MAX_AGE = timedelta(hours=48)
LOCK_TAG_GLOB = LC.LOCK_TAG_GLOB


class Refused(LC.Refused):
    pass


# ---------------------------------------------------------------------------------------------- prompts and order
def load_prompts(path=PROBES_PATH, check=True):
    b = Path(path).read_bytes()
    if check and hashlib.sha256(b).hexdigest() != PROBES_SHA256:
        raise Refused("REFUSED: probes_v0_49.jsonl does not match its pinned SHA-256")
    rows = [json.loads(l) for l in b.decode("utf-8").splitlines() if l.strip()]
    if check and len(rows) != N_PROMPTS:
        raise Refused(f"REFUSED: expected {N_PROMPTS} prompts, found {len(rows)}")
    return rows


def call_id(model, row, run):
    return f"v49|{model}|{row['prompt_id']}|{run}"


def run_order(rows, run):
    """P0 prompts in a seeded order (490100 + run), then the control and persona prompts (490200 + run); same for every model."""
    p0 = [r for r in rows if r["cond"] == "P0"]
    rest = [r for r in rows if r["cond"] != "P0"]
    random.Random(SEED_P0 + run).shuffle(p0)
    random.Random(SEED_OTHER + run).shuffle(rest)
    return p0, rest


def build_calls(rows, models=MODELS, runs=RUNS):
    """{model: [call, ...]} in execution order. Sync models: run by run, P0 block then the rest. Fable (Batches API): all P0
    requests first (runs in order), then all the rest, so a pause or stop can only shorten the persona block."""
    out = {}
    for m in models:
        def mk(r, run):
            return {"call_id": call_id(m, r, run), "model": m, "run": run, "prompt_id": r["prompt_id"], "cond": r["cond"],
                    "probe_id": r["probe_id"], "category": r["category"], "prompt": r["prompt"],
                    "prompt_sha256": r["prompt_sha256"]}
        orders = [(run, *run_order(rows, run)) for run in range(1, runs + 1)]
        if m in LC.BATCH_MODELS:
            calls = [mk(r, run) for run, p0, _ in orders for r in p0] + [mk(r, run) for run, _, rest in orders for r in rest]
        else:
            calls = [mk(r, run) for run, p0, rest in orders for r in p0 + rest]
        out[m] = calls
    return out


# ---------------------------------------------------------------------------------------------- guards
def check_window(now, windows=WINDOWS):
    if not any(a <= now <= b for a, b in windows):
        raise Refused("REFUSED: outside the collection window (Mon 2027-02-15 to Fri 2027-03-05 UTC; fallback 2027-03-08 to 03-19)")


def check_model_reread(path, now, locked=MODELS):
    """Pre-first-call gate (section 5.1, r6): a record made within 48 hours before the first call, listing every locked model
    with retired = false and a boolean locked_model_is_newest_ga. A newer flagship (locked_model_is_newest_ga = false) is
    recorded and does not stop the collection: the locked model is kept unless it is retired, shut down or no longer served."""
    p = Path(path)
    if not p.is_file():
        raise Refused(f"REFUSED: model re-read record not found: {p}")
    d = json.loads(p.read_text(encoding="utf-8"))
    try:
        t = datetime.fromisoformat(d["read_utc"].replace("Z", "+00:00"))
    except Exception:
        raise Refused("REFUSED: model re-read record has no valid read_utc")
    if t.tzinfo is None:
        t = t.replace(tzinfo=timezone.utc)
    age = now - t
    if age < timedelta(0) or age > REREAD_MAX_AGE:
        raise Refused(f"REFUSED: model re-read is {age} old (must be within 48 hours before the first call)")
    ms = d.get("models") or {}
    for m in locked:
        e = ms.get(m)
        if not isinstance(e, dict) or e.get("retired") is not False or not isinstance(e.get("locked_model_is_newest_ga"), bool):
            raise Refused(f"REFUSED: model re-read does not confirm {m} as not retired (or lacks locked_model_is_newest_ga)")
        if not str(e.get("source_url") or "").startswith("https://"):
            raise Refused(f"REFUSED: model re-read has no source_url for {m}")
    return d


def served_id_ok(requested, served):
    if served is None:
        return False
    return served == requested or re.match(r"^%s-\d{8}$" % re.escape(requested), served) is not None


def check_collect_guards(now, reread_path, prices_path, anchor_path, t6_record, remote_tags=LC.remote_lock_tags,
                         processes=LC.list_processes, A=None, today=None):
    today = today or now.astimezone().date().isoformat()
    check_window(now)
    if not remote_tags():
        raise Refused("REFUSED: no tag v0.49-prereg* on origin (the study is not locked)")
    if not anchor_path or not Path(anchor_path).is_file():
        raise Refused("REFUSED: the OSF anchor record does not exist")
    if not t6_record or not Path(t6_record).is_file():
        raise Refused("REFUSED: t6's completion record does not exist (one paid collection at a time)")
    mine = str(os.getpid())
    others = [l for l in processes() if LC.COLLECT_RE.search(l) and l.split(None, 1)[0] != mine]
    if others:
        raise Refused("REFUSED: another paid collection is running: " + "; ".join(o[:100] for o in others))
    check_model_reread(reread_path, now)
    prices, sha = LC.load_prices(prices_path, today)
    if A is not None:
        LC.check_models_supported(A)
    return prices, sha


# ---------------------------------------------------------------------------------------------- records
def make_record(call, out, status, err, attempts, route, prices, batch_id=None, custom_id=None, note=None):
    out = out or {}
    m = call["model"]
    cost = 0.0
    if out:
        cost = LC.call_cost(m, out.get("tokens_in"), out.get("tokens_out"), out.get("tokens_thought"), prices)
    rec = {"type": "record", "call_id": call["call_id"], "model": m, "served_model": out.get("served_model"),
           "run": call["run"], "prompt_id": call["prompt_id"], "cond": call["cond"], "probe_id": call["probe_id"],
           "category": call["category"], "prompt_sha256": call["prompt_sha256"], "prompt": call["prompt"],
           "settings": dict(LC.SETTINGS, route=route), "status": status, "error": err,
           "finish_reason": out.get("finish_reason"),
           "usage": {"input_tokens": out.get("tokens_in"), "output_tokens": out.get("tokens_out"),
                     "thinking_tokens": out.get("tokens_thought")},
           "cost_usd": round(cost, 8), "attempts": attempts, "text": out.get("text", ""),
           "utc": datetime.now(timezone.utc).isoformat(), "price_read_date": prices[m]["read_date"],
           "served_id_ok": served_id_ok(m, out.get("served_model")) if out else None}
    if batch_id:
        rec["batch_id"], rec["custom_id"] = batch_id, custom_id
    if note:
        rec["note"] = note
    return rec


def length_stop(rec, SR, named_fn):
    """True when the answer stopped at the length limit before naming a brand (section 5.6)."""
    if rec["status"] not in ("ok", "empty"):
        return False
    a = SR.assess(LC.to_v40_shape(dict(rec, probe_id=rec["probe_id"], opening_id=rec["cond"])), named_fn)
    return bool(a and a["cut_before_brand"])


# ---------------------------------------------------------------------------------------------- the run
class Ctx:
    """Everything a run needs; tests build it with fakes."""

    def __init__(self, prices, journal_path, A, SR, named_fn, senders, client, cap=CAP_USD, pause=PAUSE_USD,
                 prelock_spend=0.0, sleep=time.sleep, poll=30, pause_s=1.0, log=print):
        self.prices, self.A, self.SR, self.named_fn = prices, A, SR, named_fn
        self.senders, self.client, self.sleep, self.poll, self.pause_s, self.log = senders, client, sleep, poll, pause_s, log
        self.journal = LC.Journal(journal_path)
        self.cap, self.pause, self.prelock = cap, pause, prelock_spend
        self.ledger = LC.Ledger(cap, self.journal.spend() + prelock_spend)

    def recorded_spend(self):
        return self.journal.spend() + self.prelock


def event(ctx, name, **kw):
    ctx.journal.append(dict({"type": "event", "event": name, "utc": datetime.now(timezone.utc).isoformat()}, **kw))


def after_record(ctx, rec):
    """Stop rules checked after every recorded answer. Returns None or the stop reason."""
    if rec["status"] in ("ok", "empty") and rec.get("served_id_ok") is False:
        event(ctx, "stop", reason="served_id", model=rec["model"], call_id=rec["call_id"], served=rec.get("served_model"))
        return "stop-served-id"
    if length_stop(rec, ctx.SR, ctx.named_fn):
        event(ctx, "stop", reason="length_before_brand", model=rec["model"], call_id=rec["call_id"])
        return "stop-length"
    return None


def finish_batch(ctx, batch_id, ids):
    """Poll until ended; write one record per request in ids {custom_id: (call, attempt)}. -> (stop reason or None, spent)."""
    A, client = ctx.A, ctx.client
    while True:
        b = client.messages.batches.retrieve(batch_id)
        if getattr(b, "processing_status", None) == "ended":
            break
        ctx.sleep(ctx.poll)
    results = {r.custom_id: r.result for r in client.messages.batches.results(batch_id)}
    spent, stop = 0.0, None
    for cid, (call, att) in ids.items():
        res = results.get(cid)
        rtype = getattr(res, "type", "missing")
        if rtype == "succeeded":
            m = res.message
            text, _ = A.parse_anthropic_blocks(list(m.content), False)
            out = {"text": text, "served_model": m.model, "finish_reason": m.stop_reason,
                   "tokens_in": m.usage.input_tokens, "tokens_out": m.usage.output_tokens, "tokens_thought": None}
            note = "pause_turn not continued (no tools, none expected)" if m.stop_reason == "pause_turn" else None
            rec = make_record(call, out, "ok" if text.strip() else "empty", None, att, "batch", ctx.prices, batch_id, cid, note)
        else:
            err = getattr(res, "error", None)
            etype = getattr(getattr(err, "error", err), "type", None) if err is not None else None
            rec = make_record(call, None, "error", f"batch result {rtype}" + (f": {etype}" if etype else ""), att, "batch",
                              ctx.prices, batch_id, cid)
        ctx.journal.append(rec)
        spent += rec["cost_usd"]
        stop = stop or after_record(ctx, rec)
    return stop, spent


def recover_batches(ctx, calls):
    by_id = {c["call_id"]: c for c in calls}
    seen = {(r.get("batch_id"), r.get("custom_id")) for r in ctx.journal.records()}
    for ev in ctx.journal.open_batches():
        ids = {q["custom_id"]: (by_id[q["call_id"]], q["attempt"]) for q in ev["requests"]
               if (ev["batch_id"], q["custom_id"]) not in seen}
        ctx.log(f"recovering batch {ev['batch_id']}: {len(ids)} results to record")
        stop, spent = finish_batch(ctx, ev["batch_id"], ids)
        ctx.ledger.settle(0.0, spent)
        event(ctx, "recorded", batch_id=ev["batch_id"], recovered=True)
        if stop:
            return stop
    return None


def run_batch_model(ctx, todo, n_batch0=0):
    pending = list(todo)
    n_batch = n_batch0
    while pending:
        if ctx.recorded_spend() >= ctx.pause:
            event(ctx, "pause", spend=ctx.recorded_spend())
            return "pause"
        worst = max(LC.worst_call(c["model"], c["prompt"], ctx.prices) for c in pending)
        k = ctx.ledger.fit(worst, min(BATCH_SIZE, len(pending)))
        if k == 0:
            return "cap"
        reserved = k * worst
        chunk, pending = pending[:k], pending[k:]
        n_batch += 1
        ids = {f"b{n_batch:02d}-{i:03d}": (c, 1) for i, c in enumerate(chunk)}
        reqs = [{"custom_id": cid, "params": ctx.A.anthropic_params(LC.fable_spec({"model": c["model"], "prompt": c["prompt"]}))}
                for cid, (c, _) in ids.items()]
        try:
            b = ctx.client.messages.batches.create(requests=reqs)
        except Exception as e:
            ctx.ledger.settle(reserved, 0.0)
            for cid, (c, att) in ids.items():
                ctx.journal.append(make_record(c, None, "error", f"batch create failed: {type(e).__name__}: {e}"[:300], att, "batch", ctx.prices))
            return "stop"
        event(ctx, "created", batch_id=b.id, requests=[{"custom_id": cid, "call_id": c["call_id"], "attempt": att} for cid, (c, att) in ids.items()])
        stop, spent = finish_batch(ctx, b.id, ids)
        ctx.ledger.settle(reserved, spent)
        event(ctx, "recorded", batch_id=b.id)
        ctx.log(f"batch {b.id}: {len(chunk)} requests, recorded spend ${ctx.recorded_spend():.4f}")
        if stop:
            return stop
    return "done"


def run_sync_model(ctx, todo):
    for c in todo:
        if ctx.recorded_spend() >= ctx.pause:
            event(ctx, "pause", spend=ctx.recorded_spend())
            return "pause"
        worst = LC.worst_call(c["model"], c["prompt"], ctx.prices)
        if not ctx.ledger.reserve(worst):
            return "cap"
        try:
            out, attempts, err = ctx.senders[c["model"]](c["model"], c["prompt"])
        except BaseException:
            ctx.ledger.settle(worst, 0.0)
            raise
        status = "error" if out is None else ("empty" if not (out.get("text") or "").strip() else "ok")
        rec = make_record(c, out, status, err, attempts, "sync", ctx.prices)
        ctx.journal.append(rec)
        ctx.ledger.settle(worst, rec["cost_usd"])
        stop = after_record(ctx, rec)
        ctx.sleep(ctx.pause_s)
        if stop:
            return stop
    return "done"


def run_collection(ctx, calls_by_model):
    """Returns 'done' | 'pause' | 'cap' | 'stop*'. Resumable. Pass 1 sends every call once; pass 2 (the one re-run pass) re-sends
    calls whose only records are errors or empty answers, once more."""
    all_calls = [c for cs in calls_by_model.values() for c in cs]
    stop = recover_batches(ctx, all_calls)
    if stop:
        return stop
    for p in range(1, MAX_PASSES + 1):
        done, errs = ctx.journal.done_ids(), ctx.journal.error_counts()
        for m in MODELS:
            todo = [c for c in calls_by_model[m] if c["call_id"] not in done and errs.get(c["call_id"], 0) < p]
            if not todo:
                continue
            nb = sum(1 for e in ctx.journal.lines() if e.get("type") == "event" and e.get("event") == "created")
            res = run_batch_model(ctx, todo, nb) if m in LC.BATCH_MODELS else run_sync_model(ctx, todo)
            if res != "done":
                return res
    return "done"


# ---------------------------------------------------------------------------------------------- outputs
def finalize(journal_path, out_dir, calls_by_model, prelock=PRELOCK_SPEND_USD, today=None):
    """Write v49_raw.jsonl (one record per call, the last ok record else the last record) and v49_collect_summary.json."""
    recs = LC.Journal(journal_path).records()
    last = {}
    for r in recs:
        if r["call_id"] not in last or last[r["call_id"]]["status"] != "ok":
            last[r["call_id"]] = r
    order = [c["call_id"] for cs in calls_by_model.values() for c in cs]
    raw = [last[i] for i in order if i in last]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "v49_raw.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for r in raw:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
    cells = {}
    for c in (c for cs in calls_by_model.values() for c in cs):
        r = last.get(c["call_id"])
        k = (c["model"], c["cond"])
        cells.setdefault(k, [0, 0])
        cells[k][1] += 1
        if r and r["status"] == "ok":
            cells[k][0] += 1
    n_ok = sum(1 for r in raw if r["status"] == "ok")
    g1_cells = {f"{m}|{q}": round(a / b, 4) for (m, q), (a, b) in cells.items()}
    summary = {"kind": "v0_49_collect_summary", "calls_planned": len(order), "calls_recorded": len(raw), "calls_ok": n_ok,
               "mc_complete": round(n_ok / len(order), 4) if order else None,
               "g1_ok": bool(order) and n_ok / len(order) >= 0.98 and all(v >= 0.90 for v in g1_cells.values()),
               "completeness_by_model_condition": g1_cells,
               "spend_usd_collection": round(sum(r["cost_usd"] for r in recs), 4), "spend_usd_prelock_check": prelock,
               "spend_usd_recorded_total": round(sum(r["cost_usd"] for r in recs) + prelock, 4),
               "served_models": {m: sorted({r["served_model"] for r in raw if r["model"] == m and r.get("served_model")}) for m in MODELS},
               "events": [e for e in LC.Journal(journal_path).lines() if e.get("type") == "event" and e.get("event") in ("stop", "pause")]}
    (out / "v49_collect_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


# ---------------------------------------------------------------------------------------------- mock mode
class MockWorld:
    """Fake providers on a synthetic world (v49_synth.World): answers name units by condition; every socket blocked."""

    def __init__(self, world, rows, crash_after=None):
        self.world, self.by_prompt = world, {r["prompt"]: r for r in rows}
        self.n, self.crash_after = 0, crash_after

    def text(self, model, prompt, key):
        import numpy as np
        rng = np.random.default_rng(int(hashlib.sha256(f"{model}|{prompt}|{key}".encode()).hexdigest()[:12], 16))
        return self.world.text(model, self.by_prompt[prompt], rng)

    def senders(self):
        def mk(provider):
            def send(model_id, prompt):
                self.n += 1
                if self.crash_after is not None and self.n > self.crash_after:
                    raise KeyboardInterrupt("simulated crash")
                out = {"text": self.text(model_id, prompt, self.n), "served_model": model_id,
                       "finish_reason": LC.FAKE_FINISH[provider][0], "tokens_in": 60, "tokens_out": 300,
                       "tokens_thought": 0 if provider == "google" else None}
                return out, 1, None
            return send
        return {"gpt-6.2-astra": mk("openai"), "gemini-4-carbon": mk("google")}


class MockBatches:
    def __init__(self, mock, crash_on_first_poll=False):
        self.mock, self.store, self.n, self.crash, self.crashed = mock, {}, 0, crash_on_first_poll, False

    def create(self, requests):
        self.n += 1
        bid = f"msgbatch_mock_{self.n}"
        self.store[bid] = requests
        return LC._NS(id=bid)

    def retrieve(self, bid):
        if self.crash and not self.crashed:
            self.crashed = True
            raise KeyboardInterrupt("simulated crash while polling")
        return LC._NS(processing_status="ended")

    def results(self, bid):
        out = []
        for rq in self.store[bid]:
            prompt = rq["params"]["messages"][0]["content"]
            text = self.mock.text("claude-fable-5-2", prompt, rq["custom_id"] + bid)
            msg = LC._NS(content=[LC._NS(type="text", text=text)], model="claude-fable-5-2", stop_reason="end_turn",
                         usage=LC._NS(input_tokens=60, output_tokens=300))
            out.append(LC._NS(custom_id=rq["custom_id"], result=LC._NS(type="succeeded", message=msg)))
        return out


def mock_run(out_dir, world, rows=None, log=print, crash=True):
    """Full path on fakes with every socket blocked: crash after a batch is created, crash in a sync model, resume, finish."""
    A, SR = LC.load_vendor()
    LC.check_models_supported(A)
    rows = rows or load_prompts()
    calls = build_calls(rows)
    prices = LC.fixture_prices("MOCK")
    named_fn = SR.v40_named_fn()
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    jp = out / "mock_journal.jsonl"
    if jp.exists():
        jp.unlink()
    saved = LC.block_sockets()
    try:
        try:
            import socket
            socket.create_connection(("example.com", 80))
            raise AssertionError("socket not blocked")
        except LC._NoNet:
            pass
        mock = MockWorld(world, rows)
        client = LC._NS(messages=LC._NS(batches=MockBatches(mock, crash_on_first_poll=crash)))
        if crash:
            ctx = Ctx(prices, jp, A, SR, named_fn, mock.senders(), client, sleep=lambda s: None, pause_s=0, log=log)
            try:
                run_collection(ctx, calls)
                raise AssertionError("crash was not simulated")
            except KeyboardInterrupt:
                log("pass 1: simulated crash while polling a created batch")
            mock.crash_after = mock.n + 7
            ctx = Ctx(prices, jp, A, SR, named_fn, mock.senders(), client, sleep=lambda s: None, pause_s=0, log=log)
            try:
                run_collection(ctx, calls)
                raise AssertionError("second crash was not simulated")
            except KeyboardInterrupt:
                log("pass 2: simulated crash after 7 sync calls")
            mock.crash_after = None
        ctx = Ctx(prices, jp, A, SR, named_fn, mock.senders(), client, sleep=lambda s: None, pause_s=0, log=log)
        res = run_collection(ctx, calls)
        s = finalize(jp, out, calls)
        ids = [r["call_id"] for r in LC.Journal(jp).records() if r["status"] == "ok"]
        assert res == "done" and len(ids) == len(set(ids)) == N_CALLS, (res, len(ids), len(set(ids)))
        log(json.dumps({k: s[k] for k in ("calls_recorded", "calls_ok", "mc_complete", "g1_ok", "spend_usd_collection")}))
        return s, calls
    finally:
        LC.restore_sockets(saved)


# ---------------------------------------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--mock", action="store_true")
    g.add_argument("--collect", action="store_true")
    ap.add_argument("--out-dir", default=str(HERE / "out_collect"))
    ap.add_argument("--prices")
    ap.add_argument("--model-reread", help="the re-read record (within 48 h of the first call)")
    ap.add_argument("--anchor", help="the OSF anchor record")
    ap.add_argument("--t6-record", help="t6's completion record")
    a = ap.parse_args(argv)
    out_dir = Path(a.out_dir)
    try:
        if a.mock:
            import v49_synth as S
            mock_run(out_dir / "mock", S.World(seed=11))
            print("MOCK RUN OK (no model call was made)")
            return 0
        now = datetime.now(timezone.utc)
        today = datetime.now().astimezone().date().isoformat()
        A, SR = LC.load_vendor()
        prices_path = Path(a.prices) if a.prices else HERE / f"prices_read_{today}.json"
        prices, _ = check_collect_guards(now, a.model_reread, prices_path, a.anchor, a.t6_record, A=A, today=today)
        if not os.environ.get("GOOGLE_API_KEY") and os.environ.get("GEMINI_API_KEY"):
            os.environ["GOOGLE_API_KEY"] = os.environ["GEMINI_API_KEY"]
        missing = [v for v in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY") if not os.environ.get(v)]
        if missing:
            raise Refused("REFUSED: missing environment variables: " + ", ".join(missing))
        A.warm_imports()
        import anthropic
        rows = load_prompts()
        calls = build_calls(rows)
        out_dir.mkdir(parents=True, exist_ok=True)
        jp = out_dir / "v49_journal.jsonl"
        ctx = Ctx(prices, jp, A, SR, SR.v40_named_fn(), LC.real_senders(A), anthropic.Anthropic(), prelock_spend=PRELOCK_SPEND_USD)
        res = run_collection(ctx, calls)
        s = finalize(jp, out_dir, calls)
        print(res, json.dumps({k: s[k] for k in ("calls_recorded", "calls_ok", "mc_complete", "g1_ok", "spend_usd_recorded_total")}))
        return 0 if res == "done" else 4
    except LC.Refused as e:
        print(str(e), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
