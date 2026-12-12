#!/usr/bin/env python3
"""
acquire_v1_29.py -- AIAS(TM) v1.29 (#32b, Coverage: AI-written parallel situation set) acquisition. DRAFT r1 kit, forked
from acquire_v1_26.py (tag v1.26-prereg-r1) under the phase-copy pattern. No paid call is possible from this draft (the
prereg guard refuses until tag v1.29-prereg-r1 is on origin and the OSF anchor names it).

IMPORTED, not forked: the provider call functions, the retry policy (_call_with_retry), the pause between calls and
served_ok come from Paper A's acquire_v1_12.py (tag v1.12-prereg-r1), which copies them byte for byte from v0.42. So
P0 and C0 are asked exactly as Paper A asked them (same functions, settings, output cap 16,384, no system prompt, S0).

Changed from v1.26 (pre-registration section 6): panel N3 only; 145 probes in three arms (P0 = Paper A's 70 CEP probes,
P1 = the 70 S_B probes, C0 = Paper A's 5 controls, shared); 1,305 calls; call order seed 129100 + run; prices of the
three N3 models; pause at $48 and hard stop at $50 (set-building spend counted); windows 2026-12-19 06:00 to
2026-12-23 05:59:59 UTC and 2027-01-11 06:00 to 2027-01-16 05:59:59 UTC; every request within 72 hours of the first;
the Option B guard replaced by the queue guard (the completion record of the collection ahead of this one) and the set
anchor guard (S_B frozen and deposited before any collection call).
Modes: --dry-run (no network, no keys), --collect (refuses before the lock).
"""
import argparse
import collections
import hashlib
import json
import os
import random
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AIAS_ROOT", str(HERE.parents[3])))
V129 = ROOT / "osf/methodology/v1_29"
A12_DIR = ROOT / "osf/methodology/v1_12/scripts"
PROBES_PATH = V129 / "postlock/probes_v1_29.jsonl"
RAW_PATH = V129 / "data/v129_raw.jsonl"
GUARD_LOG = V129 / "data/v129_guard_log.jsonl"
ANCHOR_PATH = V129 / "anchor/osf_anchor_v1_29.json"
QUEUE_RECORD = V129 / "data/queue_clear_v1_29.json"        # completion record of the collection ahead (6.2)
SET_ANCHOR = V129 / "postlock/set_anchor_v1_29.json"       # S_B and the probe file deposited (3.1)
SET_CALLS = V129 / "postlock/set_calls_v1_29.jsonl"        # set-building spend, counted by the guard
AVAILABILITY_PATH = V129 / "data/availability_v1_29.json"
DRY_RUN_PATH = V129 / "dryrun/dry_run_acquire_v1_29.json"
DRY_PROBES = V129 / "dryrun/probes_v1_29_dryrun.jsonl"      # built from the set builder's fake complete set

PREREG_TAG = "v1.29-prereg-r1"
PAID_COLLECTION = re.compile(r"acquire_v[0-9][0-9_.]*\.py\b.*--collect")
PANEL = [
    {"model_id": "claude-fable-5-2", "provider": "anthropic"},
    {"model_id": "gpt-6-astra", "provider": "openai"},
    {"model_id": "gemini-4-carbon", "provider": "google"},
]
RUNS = [1, 2, 3]
ARMS = ["P0", "P1", "C0"]
N_PROBES, EXPECTED_TOTAL, MAX_PASSES = 145, 1305, 2
ORDER_SEED = 129100
PRICES = {"claude-fable-5-2": (8.0, 40.0), "gemini-4-carbon": (4.0, 20.0),
          "gpt-6-astra": (10.0, 50.0)}         # US$ per 1M tokens in / out, vendor pages read 2026-12-03 (v1.26 record); Google row: Carbon, Standard, Entry PL-3
CAP_USD, PAUSE_USD = 50.0, 48.0
IN_WORST, OUT_WORST = 200, 16384
# section 6.2: the guards (lock tag, OSF anchor, set anchor, queue record, no other paid collection, availability
# record) decide when collection may start inside a window; every request within MAX_SPAN_H of the first.
WINDOWS = [(datetime(2026, 12, 19, 6, 0, 0, tzinfo=timezone.utc), datetime(2026, 12, 23, 5, 59, 59, tzinfo=timezone.utc)),
           (datetime(2027, 1, 11, 6, 0, 0, tzinfo=timezone.utc), datetime(2027, 1, 16, 5, 59, 59, tzinfo=timezone.utc))]
MAX_SPAN_H = 72
AVAILABILITY_MAX_AGE_H = 48


def load_a12():
    """Paper A's acquisition module, imported unchanged (its constants are not used here)."""
    sys.path.insert(0, str(A12_DIR))
    import acquire_v1_12 as A12  # noqa: E402
    return A12


class GuardStop(BaseException):
    """Stops sending (a BaseException, so the imported _call_with_retry never turns it into an error record)."""


def _utcnow():
    return datetime.now(timezone.utc)


def _sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def usd(model_id, provider, tin, tout, tthought):
    """List price of one request; Google thinking billed as output (as acquire_v1_12.usd)."""
    pin, pout = PRICES[model_id]
    out = (tout or 0) + ((tthought or 0) if provider == "google" else 0)
    return ((tin or 0) * pin + out * pout) / 1e6


def worst_usd(model_id):
    pin, pout = PRICES[model_id]
    return (IN_WORST * pin + OUT_WORST * pout) / 1e6


def in_window(when):
    return any(a <= when <= b for a, b in WINDOWS)


# ------------------------------------------------------------------ guards
def prereg_guard(ls_remote=None):
    """Refuse unless the tag is on origin and the anchor file names its commit (as acquire_v1_12.prereg_guard)."""
    if ls_remote is None:
        r = subprocess.run(["git", "ls-remote", "--tags", "origin", PREREG_TAG], cwd=ROOT, capture_output=True,
                           text=True)
        ls_remote = r.stdout
    shas = dict(reversed(line.split("\t")) for line in ls_remote.splitlines() if "\t" in line)
    ref = f"refs/tags/{PREREG_TAG}"
    if ref not in shas:
        sys.exit(f"REFUSED: tag {PREREG_TAG} not found on origin (nothing is collected before the lock)")
    commit = shas.get(ref + "^{}", shas[ref])
    if not ANCHOR_PATH.exists() or commit not in ANCHOR_PATH.read_text(encoding="utf-8"):
        sys.exit(f"REFUSED: {ANCHOR_PATH.name} missing or does not name {commit}")
    return commit


def queue_guard(now, path=None):
    """Section 6.2: start only after the completion record of the collection ahead of this one (v1.28's; v1.26's if
    v1.28 is not in progress), in v1.26 DEVIATIONS Entry 0 Part D's format: {study, raw_files: [{path, sha256}, ...],
    last_call_utc, recorded_by, v1_28_status}. Every file must still have its SHA-256, no record in any of them may
    finish later than last_call_utc, and last_call_utc must be in the past."""
    p = Path(path or QUEUE_RECORD)
    if not p.exists():
        sys.exit(f"REFUSED: {p.name} missing: the collection ahead of this one is not recorded complete")
    rec = json.loads(p.read_text(encoding="utf-8"))
    if rec.get("study") not in ("v1.28", "v1.26") or (rec.get("study") == "v1.26" and rec.get("v1_28_status") not in
                                                       ("not locked", "no December window", "not in progress")):
        sys.exit("REFUSED: the queue record must be v1.28's, or v1.26's with v1.28 not in progress")
    files = rec.get("raw_files") or ([{"path": rec.get("raw_path"), "sha256": rec.get("raw_sha256")}]
                                     if rec.get("raw_path") else [])
    if not files:
        sys.exit("REFUSED: the queue record names no raw file")
    last = datetime.fromisoformat(rec["last_call_utc"])
    for f in files:
        raw = Path(f.get("path") or "")
        if not raw.is_file() or _sha256(raw) != f.get("sha256"):
            sys.exit(f"REFUSED: raw file {raw} missing or changed since it was recorded complete")
        for line in raw.read_text(encoding="utf-8").splitlines():
            try:
                t = json.loads(line).get("finished_utc")
            except (json.JSONDecodeError, AttributeError):
                continue
            if t and datetime.fromisoformat(t) > last:
                sys.exit("REFUSED: a call of that collection finished after its recorded last call")
    if not last < now:
        sys.exit("REFUSED: the recorded last call is not in the past")
    return rec


def set_anchor_guard(now, probes_sha, path=None):
    """Section 3.1: S_B and the probe file are frozen and deposited before any collection call: the set anchor names the
    probe file's SHA-256 and an OSF verification time in the past."""
    p = Path(path or SET_ANCHOR)
    if not p.exists():
        sys.exit(f"REFUSED: {p.name} missing: the parallel set is not anchored")
    rec = json.loads(p.read_text(encoding="utf-8"))
    if rec.get("probes_sha256") != probes_sha:
        sys.exit("REFUSED: the probe file differs from the anchored one")
    if not rec.get("osf_verified_utc") or not datetime.fromisoformat(rec["osf_verified_utc"]) < now:
        sys.exit("REFUSED: the set anchor has no OSF verification time in the past")
    return rec


def availability_guard(now, path=None, models=None):
    """Section 3.2: every model used marked available on its vendor's page, read at most 48 h before now."""
    p = Path(path or AVAILABILITY_PATH)
    if not p.exists():
        sys.exit(f"REFUSED: {p.name} missing (availability record, section 3.2)")
    rec = json.loads(p.read_text(encoding="utf-8"))
    for mid in (models or [m["model_id"] for m in PANEL]):
        m = {"model_id": mid}
        e = rec.get("models", {}).get(m["model_id"])
        if not e or not e.get("available"):
            sys.exit(f"REFUSED: {m['model_id']} not recorded available")
        age = (now - datetime.fromisoformat(e["read_utc"])).total_seconds() / 3600
        if age > AVAILABILITY_MAX_AGE_H or age < 0:
            sys.exit(f"REFUSED: {m['model_id']} availability read {age:.1f} h ago (limit {AVAILABILITY_MAX_AGE_H} h)")
    return rec


def running_commands():
    r = subprocess.run(["ps", "-axo", "pid=,command="], capture_output=True, text=True)
    out = []
    for line in r.stdout.splitlines():
        pid, _, cmd = line.strip().partition(" ")
        if pid.isdigit():
            out.append((int(pid), cmd))
    return out


def other_collection_guard(commands=None):
    me = {os.getpid(), os.getppid()}
    others = [(pid, cmd) for pid, cmd in (running_commands() if commands is None else commands)
              if pid not in me and PAID_COLLECTION.search(cmd)]
    if others:
        sys.exit("REFUSED: another paid collection is running: " + "; ".join(f"{p} {c[:120]}" for p, c in others))


class Guard:
    """Cost guard and windows, checked before every request (as acquire_v1_12.Guard, today's prices)."""

    def __init__(self, spent=0.0, approved=False, clock=None, first_call=None, bill_failed=False):
        self.spent, self.reserved, self.approved, self.stopped = float(spent), 0.0, approved, None
        self.first_call = first_call            # datetime of the first collection request (72-hour rule)
        self.bill_failed = bill_failed          # r2: count every failed request at its reservation (section 6.1)
        self.clock = clock or (lambda: _utcnow())      # looked up at call time (one clock for every check)
        self.lock = threading.Lock()

    def reserve(self, model_id):
        when = self.clock()
        with self.lock:
            if self.stopped:
                raise GuardStop(self.stopped)
            w = worst_usd(model_id)
            if self.first_call is None:
                self.first_call = when
            if not in_window(when):
                self.stopped = f"outside the collection windows at {when.isoformat()}"
            elif (when - self.first_call).total_seconds() > MAX_SPAN_H * 3600:
                self.stopped = f"more than {MAX_SPAN_H} hours after the first call ({self.first_call.isoformat()})"
            elif self.spent >= PAUSE_USD and not self.approved:
                self.stopped = f"PAUSED at ${self.spent:.2f} (>= ${PAUSE_USD:.0f}); ask Pablo, resume with --approve-past-48"
            elif self.spent + self.reserved + w > CAP_USD:
                self.stopped = f"CAP: ${self.spent:.2f} + ${self.reserved:.2f} in flight + ${w:.2f} would pass ${CAP_USD:.0f}"
            if self.stopped:
                raise GuardStop(self.stopped)
            self.reserved += w
            return w

    def settle(self, reserved, actual):
        with self.lock:
            self.reserved -= reserved
            self.spent += actual


# ------------------------------------------------------------------ design
def load_probes(path=PROBES_PATH):
    raw = Path(path).read_bytes()
    probes = [json.loads(x) for x in raw.decode("utf-8").splitlines() if x.strip()]
    if len(probes) != N_PROBES or len({p["probe_id"] for p in probes}) != N_PROBES:
        sys.exit(f"ABORT: expected {N_PROBES} unique probes")
    return probes, hashlib.sha256(raw).hexdigest()


def call_id(p, model_id, run):
    return f"{p['substrate']}|{p['probe_id']}|{model_id}|S0|{run}"


def run_order(probes, run):
    """Section 3.3: within each run the 145 probes of the three arms are interleaved in one seeded random order
    (seed 129100 + run), the same order for every model, so set is not confounded with time of asking."""
    order = list(probes)
    random.Random(ORDER_SEED + run).shuffle(order)
    return order


def build_specs(probes):
    specs = [{"call_id": call_id(p, m["model_id"], run), "probe": p, "model": m, "run": run}
             for m in PANEL for run in RUNS for p in run_order(probes, run)]
    if len({s["call_id"] for s in specs}) != len(specs) or len(specs) != EXPECTED_TOTAL:
        sys.exit("ABORT: duplicate call_id or wrong design size")
    return specs


# ------------------------------------------------------------------ sending
def make_sender(dispatch, call_with_retry, served_ok, guard, pause, sleep=time.sleep, settings=None):
    """One call, as acquire_v1_12.send_call: the imported retry policy, then one retry of an empty answer (Paper A's
    rule), the guard before every request, the imported pause after the call. Returns (record or None, guard stop);
    a call stopped before any request was billed is not written (missing cell)."""
    def send_call(spec, probes_sha, pass_no):
        model, p = spec["model"], spec["probe"]
        billed = []

        def request(model_id, prompt, search, system=None):
            w = guard.reserve(model_id)
            when = _utcnow().isoformat()
            try:
                out = dispatch[model["provider"]](model_id, prompt, search, system)
            except Exception as e:
                timeout = "timeout" in (type(e).__name__ + type(e.__cause__).__name__ + str(e)).lower()
                timeout = timeout or guard.bill_failed
                billed.append({"utc": when, "usd": w if timeout else 0.0, "estimated": timeout,
                               "input_tokens": None, "output_tokens": None, "thinking_tokens": None,
                               "error": type(e).__name__})
                guard.settle(w, billed[-1]["usd"])
                raise
            c = usd(model_id, model["provider"], out.get("tokens_in"), out.get("tokens_out"), out.get("tokens_thought"))
            billed.append({"utc": when, "usd": c, "estimated": False, "input_tokens": out.get("tokens_in"),
                           "output_tokens": out.get("tokens_out"), "thinking_tokens": out.get("tokens_thought"),
                           "error": None})
            guard.settle(w, c)
            return out

        ts = _utcnow().isoformat()
        out, attempts, err, stop, empty_retry = None, 0, None, None, False
        try:
            out, attempts, err = call_with_retry(request, model["model_id"], p["prompt"], False, None)
        except GuardStop as e:
            stop = str(e)
        if stop is None and out is not None and not (out.get("text") or "").strip():
            empty_retry = True
            try:
                out2, a2, err2 = call_with_retry(request, model["model_id"], p["prompt"], False, None)
                attempts += a2
                if out2 is not None:
                    out = out2
                if err2:
                    err = err2
            except GuardStop as e:
                stop = str(e)
        if stop is not None and not billed:
            return None, stop
        ts_end = _utcnow().isoformat()
        sleep(pause.get(model["provider"], 1.0))
        status = "error" if out is None else ("empty" if not (out.get("text") or "").strip() else "ok")
        out = out or {}
        rec = {"phase": "v1.29", "call_id": spec["call_id"], "arm": p["arm"], "substrate": p["substrate"],
               "category": p["category"], "probe_id": p["probe_id"], "paper_a_probe_id": p.get("paper_a_probe_id"),
               "cep_id": p.get("cep_id"),
               "role": p["role"], "w": p.get("w"), "half": p.get("half"), "model_requested": model["model_id"],
               "provider": model["provider"], "served_model": out.get("served_model"),
               "served_ok": served_ok(model["model_id"], out.get("served_model")) if out else False,
               "condition": "S0", "run": spec["run"], "pass": pass_no, "prompt": p["prompt"], "system": None,
               "text": out.get("text", ""), "status": status, "error": err if stop is None else (err or f"guard: {stop}"),
               "finish_reason": out.get("finish_reason"), "input_tokens": out.get("tokens_in"),
               "output_tokens": out.get("tokens_out"), "thinking_tokens": out.get("tokens_thought"),
               "settings": settings, "attempts": max(attempts, len(billed)), "empty_retry": empty_retry,
               "paused_continued": out.get("paused_continued", False), "billed_attempts": billed,
               "usd_billed": float(sum(b["usd"] for b in billed)), "guard_stop": stop, "probes_sha256": probes_sha,
               "started_utc": ts, "finished_utc": ts_end}
        return rec, stop
    return send_call


def run_collection(specs, send_call, probes_sha, done=frozenset(), write=None, max_conc=3, pass_of=None):
    """One worker per model, in parallel; within a model the spec order. Resumable: call IDs in `done` are skipped.
    A guard stop ends every worker (the guard refuses all later requests)."""
    lock, stops, recs = threading.Lock(), [], []
    pass_of = pass_of or (lambda cid: 1)

    def worker(model_id):
        for s in specs:
            if s["model"]["model_id"] != model_id or s["call_id"] in done:
                continue
            rec, stop = send_call(s, probes_sha, pass_of(s["call_id"]))
            with lock:
                if rec is not None:
                    recs.append(rec)
                    if write:
                        write(rec)
                if stop:
                    stops.append(stop)
                    return
    with ThreadPoolExecutor(max_workers=max_conc) as ex:
        list(ex.map(worker, [m["model_id"] for m in PANEL]))
    return recs, stops


# ------------------------------------------------------------------ journal, resume and the re-run pass
def read_raw(path=RAW_PATH):
    recs = []
    if Path(path).exists():
        for line in Path(path).read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    recs.append(json.loads(line))
                except json.JSONDecodeError:
                    continue        # a line cut by a crash is skipped; its call is re-sent (it has no answer)
    return recs


def answered(r, served_ok):
    """As acquire_v1_12.answered: status ok, non-empty text, no error, served ID accepted."""
    return (r.get("status") == "ok" and bool((r.get("text") or "").strip()) and not r.get("error")
            and served_ok(r.get("model_requested"), r.get("served_model")))


def journal(path):
    """Append one record per call, flushed and fsynced before the next (the journal is the raw file itself). A last
    line cut by a crash is closed with a newline first, so the next record starts on its own line."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    if Path(path).exists() and Path(path).stat().st_size:
        with open(path, "rb") as f:
            f.seek(-1, os.SEEK_END)
            cut = f.read(1) != b"\n"
        if cut:
            with open(path, "a", encoding="utf-8") as f:
                f.write("\n")

    def write(rec):
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            os.fsync(f.fileno())
    return write


def log_guard(event, path=GUARD_LOG):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps({"utc": _utcnow().isoformat(), **event}, ensure_ascii=False) + "\n")


def collect_core(specs, probes_sha, dispatch, call_with_retry, served_ok, pause, settings, guard,
                 raw_path=RAW_PATH, log_path=GUARD_LOG, sleep=time.sleep):
    """The --collect loop (section 6.2). Resumes from the raw file: a call answered there is never re-sent; a call is
    sent at most MAX_PASSES (2) times in all. Pass round 1 sends every call not yet answered; round 2 (the re-run pass)
    re-sends, once, the calls of round 1 that came back unanswered (error, empty, or served ID not accepted). Calls
    still unanswered after two passes, or never sent because the guard stopped, are missing cells."""
    rounds = []
    for rnd in (1, 2):
        recs = read_raw(raw_path)
        passes = collections.Counter(r["call_id"] for r in recs)
        done = {r["call_id"] for r in recs if answered(r, served_ok)}
        todo = [s for s in specs if s["call_id"] not in done and passes[s["call_id"]] < MAX_PASSES]
        if not todo or guard.stopped:
            break
        send = make_sender(dispatch, call_with_retry, served_ok, guard, pause, sleep=sleep, settings=settings)
        new, stops = run_collection(todo, send, probes_sha, write=journal(raw_path),
                                    pass_of=lambda cid: passes[cid] + 1)
        rounds.append({"round": rnd, "to_send": len(todo), "written": len(new),
                       "answered": sum(answered(r, served_ok) for r in new), "stops": stops[:1]})
        if stops:
            log_guard({"event": "stopped", "reason": stops[0], "spend": round(guard.spent, 6)}, log_path)
            break
    recs = read_raw(raw_path)
    passes = collections.Counter(r["call_id"] for r in recs)
    done = {r["call_id"] for r in recs if answered(r, served_ok)}
    return {"rounds": rounds, "answered": len(done), "expected": len(specs),
            "missing_after_two_passes": sum(1 for s in specs if s["call_id"] not in done
                                            and passes[s["call_id"]] >= MAX_PASSES),
            "not_sent_or_resumable": sum(1 for s in specs if s["call_id"] not in done
                                         and passes[s["call_id"]] < MAX_PASSES),
            "spend_usd": round(guard.spent, 6), "stopped": guard.stopped}


# ------------------------------------------------------------------ dry run (no network)
def fake_dispatch(tokens_out=None):
    tokens_out = tokens_out or {"claude-fable-5-2": 638, "gemini-4-carbon": 1069, "gpt-6-astra": 393}

    def make(provider):
        def call(model_id, prompt, search, system=None):
            return {"text": f"[dry run] {model_id}", "served_model": model_id, "finish_reason": "stop",
                    "tokens_in": 46, "tokens_out": tokens_out[model_id], "tokens_thought": 0}
        return call
    return {"anthropic": make("anthropic"), "openai": make("openai"), "google": make("google")}


def simple_retry(fn, *args):
    return fn(*args), 1, None


def dry_run(out_path=DRY_RUN_PATH, clock=None, probes_path=DRY_PROBES):
    probes, sha = load_probes(probes_path)
    specs = build_specs(probes)
    clock = clock or (lambda: WINDOWS[0][0])
    g = Guard(clock=clock)
    send = make_sender(fake_dispatch(), simple_retry, lambda a, b: a == b, g, {}, sleep=lambda s: None)
    recs, stops = run_collection(specs, send, sha)
    # worst case: every request at the output cap
    g2 = Guard(clock=clock)
    capped = {m["model_id"]: OUT_WORST for m in PANEL}
    send2 = make_sender(fake_dispatch(capped), simple_retry, lambda a, b: a == b, g2, {}, sleep=lambda s: None)
    recs2, stops2 = run_collection(specs, send2, sha, max_conc=1)
    first = [s["probe"]["arm"] for s in specs if s["model"]["model_id"] == PANEL[0]["model_id"] and s["run"] == 1][:30]
    doc = {"phase": "v1.29", "draft": "r1", "network": False, "probes_file": str(Path(probes_path).name),
           "probes_sha256": sha, "specs": len(specs), "pause_usd": PAUSE_USD, "cap_usd": CAP_USD,
           "per_model": {m["model_id"]: sum(1 for s in specs if s["model"] is m) for m in PANEL},
           "per_arm": {a: sum(1 for s in specs if s["probe"]["arm"] == a) for a in ARMS},
           "first_30_arms_model1_run1": first, "records_written": len(recs), "stops": stops,
           "spend_at_fake_tokens_usd": round(g.spent, 4),
           "worst_case": {"records_before_stop": len(recs2), "spent_usd": round(g2.spent, 4), "stop": stops2[:1]}}
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(json.dumps(doc, indent=1) + "\n")
    return doc


# ------------------------------------------------------------------ parity before money (r2, SF5)
PARITY_GATES = ("W-P0", "W-P1", "W-P2", "W-P3")


def parity_guard(out_path, runner=None):
    """W-P0 to W-P3 (score_v1_29.py --parity, no new data) before the first paid request of set building or of the
    collection; a failed or missing gate refuses, so VOID (f) cannot follow the spend (section 8)."""
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if runner is None:
        r = subprocess.run([sys.executable, str(HERE / "score_v1_29.py"), "--parity", str(out_path)],
                           capture_output=True, text=True, cwd=str(ROOT), timeout=1800)
        if r.returncode != 0:
            sys.exit(f"REFUSED: the parity run failed: {r.stderr[-500:]}")
    else:
        runner(out_path)
    doc = json.loads(out_path.read_text(encoding="utf-8"))
    gates = {g.get("gate"): g.get("pass") for g in doc.get("gates", [])}
    bad = [g for g in PARITY_GATES if gates.get(g) is not True]
    if bad:
        sys.exit(f"REFUSED: parity gate(s) {bad} failed or missing before a paid step (section 8)")
    return gates


# ------------------------------------------------------------------ collect (refuses before the lock)
def collect(approve_past_48=False, bill_failed=False):
    """--collect. Refuses unless: tag v1.29-prereg-r1 is on origin and the OSF anchor file names its commit; now is
    inside a window; no other paid collection runs; the collection ahead is recorded complete (queue record); the set
    anchor names the probe file; the availability record is at most 48 h old. Then sends with Paper A's imported call
    functions, retry policy, pause and settings. Set-building spend counts toward the cap and the pause."""
    commit = prereg_guard()
    print(f"prereg guard passed: {PREREG_TAG} -> {commit}")
    now = _utcnow()
    if not in_window(now):
        sys.exit("REFUSED: outside the collection windows (section 6.2)")
    other_collection_guard()
    q = queue_guard(now)
    print(f"queue guard passed: {q.get('study')} last call {q['last_call_utc']}")
    availability_guard(now)
    parity_guard(V129 / "data/parity_precollect_v1_29.json")      # SF5: W-P0 to W-P3 before any collection call
    A12 = load_a12()
    A12.require_keys()                      # exits naming any missing variable; never prints a key
    probes, sha = load_probes()
    set_anchor_guard(now, sha)
    specs = build_specs(probes)
    prior = read_raw(RAW_PATH)
    spent = sum(float(r.get("usd_billed") or 0.0) for r in prior)
    sys.path.insert(0, str(HERE))
    import build_parallel_set_v1_29 as BS  # noqa: E402  (its log reader: a call cut by a crash counts at its reserve)
    spent += BS.logged_state([SET_CALLS, V129 / "prereg/trial_calls_v1_29.jsonl"])[0]   # set building and the trial
    first = min((datetime.fromisoformat(r["started_utc"]) for r in prior if r.get("started_utc")), default=None)
    guard = Guard(spent=spent, approved=approve_past_48, first_call=first, bill_failed=bill_failed)
    if bill_failed:
        log_guard({"event": "every failed request counted at its reservation (--bill-failed-at-reservation)"}, GUARD_LOG)
    if approve_past_48:
        log_guard({"event": "approval to spend past $48 (--approve-past-48)", "spend_so_far": spent}, GUARD_LOG)
    log_guard({"event": "collect start", "commit": commit, "spend_so_far": spent}, GUARD_LOG)
    summary = collect_core(specs, sha, A12.CURRENT_DISPATCH, A12._call_with_retry, A12.served_ok, A12.PAUSE,
                           A12.SETTINGS, guard, raw_path=RAW_PATH, log_path=GUARD_LOG)
    log_guard({"event": "collect end", **summary}, GUARD_LOG)
    print(json.dumps(summary, indent=1))
    return 4 if guard.stopped else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--collect", action="store_true")
    ap.add_argument("--approve-past-48", action="store_true")
    ap.add_argument("--bill-failed-at-reservation", action="store_true",
                    help="section 6.1: set by the coordinator if v1.26's billing exceeded its recorded spend by >5%%")
    a = ap.parse_args()
    if a.dry_run:
        print(json.dumps(dry_run(), indent=1))
    elif a.collect:
        sys.exit(collect(a.approve_past_48, a.bill_failed_at_reservation))
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
