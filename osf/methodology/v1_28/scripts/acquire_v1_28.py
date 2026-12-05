#!/usr/bin/env python3
"""acquire_v1_28.py -- AIAS(TM) v1.28 Coverage collection (draft r1, lane C3b; r2, lane C8; Thu 2026-12-03). NOT LOCKED.

Collects Paper A's Coverage answers (situation probes) for the eight v0.44 industries on N3, S0: 120 probes x 3 runs x 3
models = 1,080 calls (pre-registration r1, section 4.3). Paper A's call functions (acquire_v1_12.py, SHA-256 in v1.12's
lock manifest) are imported unchanged, and ONLY on the --collect path; --dry-run uses fake providers, imports no network
code and makes no call. The --collect path still stops before any call (its wiring is open, section 13).

--collect refuses unless: tag v1.28-prereg-r1 is on origin and anchor/osf_anchor_v1_28.json names its commit; the
v1.26 completion record anchor/v126_complete_v1_28.json exists, every file it names still has its SHA-256 and its last
call is in the past; the availability record data/availability_v1_28.json was written within 48 hours; no other
acquire_v*.py --collect runs; the window is open; the R12 situation check's record prereg/situation_check_v1_28.json
says the check passed. Before each request the guard adds that request's worst case (200 input and 16,384 output
tokens at list price) to the recorded spend and the requests in flight and does not send it past $100; at $80 of
recorded spend it pauses (resume only with --approve-past-80, logged). The recorded spend the guard starts from is the
R12 check's recorded spend (all its rounds) plus, on a resume, the usd_billed of every record already in
data/v128_raw.jsonl (Paper A's record layout), so the check's cost counts inside the $100 (review R34 NS8). Unsent
calls are missing cells.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
V128 = HERE.parent
PROBES = V128 / "prereg/probes_v1_28.jsonl"
RAW = V128 / "data/v128_raw.jsonl"
JOURNAL = V128 / "data/v128_journal.jsonl"
ANCHOR = V128 / "anchor/osf_anchor_v1_28.json"
V126_DONE = V128 / "anchor/v126_complete_v1_28.json"
AVAIL = V128 / "data/availability_v1_28.json"
CHECK_RECORD = V128 / "prereg/situation_check_v1_28.json"   # R12 check (spend counted inside the $100)
DRY = V128 / "dryrun/dry_run_acquire_v1_28.json"
PREREG_TAG = "v1.28-prereg-r1"
A_ACQ = ROOT / "osf/methodology/v1_12/scripts/acquire_v1_12.py"
A_ACQ_SHA256 = "56c1869ae1c8464239a473cf414ef5e45fdc62031fbf64f2a8b9930ed01e86e6"   # v1.12 LOCK_MANIFEST
PANEL = [("anthropic", "claude-fable-5-2"), ("openai", "gpt-6-astra"), ("google", "gemini-4-argon")]
RUNS = (1, 2, 3)
PRICES = {"claude-fable-5-2": (8.0, 40.0), "gpt-6-astra": (10.0, 50.0), "gemini-4-argon": (4.0, 20.0)}  # read 2026-12-03
MAX_TOKENS, WORST_IN = 16384, 200
CAP, PAUSE_AT = 100.0, 80.0
# Option A at the lock (Pablo's ok): both windows close before Google routes gemini-4-argon to gemini-4-carbon (Dec 15)
WINDOWS = [(datetime(2026, 12, 6, 6, 0, tzinfo=timezone.utc), datetime(2026, 12, 9, 5, 59, 59, tzinfo=timezone.utc)),
           (datetime(2026, 12, 10, 6, 0, tzinfo=timezone.utc), datetime(2026, 12, 14, 5, 59, 59, tzinfo=timezone.utc))]
T6 = (datetime(2027, 2, 12, tzinfo=timezone.utc), datetime(2027, 2, 16, tzinfo=timezone.utc))   # [Feb 12 00:00, Feb 16 00:00) UTC: the days Feb 12 to 15
SPAN = timedelta(hours=72)
PAID = re.compile(r"acquire_v[0-9][0-9_.]*\.py\b.*--collect")


class Refused(RuntimeError):
    pass


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load_probes(path=PROBES):
    return [json.loads(x) for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip()]


def build_specs(probes):
    """One spec per call: per model, run 1, 2, 3, probes in file order (Paper A section 6.5)."""
    return [{"call_id": f"{p['substrate']}|{p['probe_id']}|{m}|S0|{r}", "provider": prov, "model": m, "run": r,
             "probe_id": p["probe_id"], "substrate": p["substrate"], "prompt": p["prompt"], "probe": p}
            for prov, m in PANEL for r in RUNS for p in probes]     # call_id as Paper A's (r2b)


def worst_usd(model):
    pin, pout = PRICES[model]
    return (WORST_IN * pin + MAX_TOKENS * pout) / 1e6


def usd(model, tin, tout):
    pin, pout = PRICES[model]
    return (tin * pin + tout * pout) / 1e6


def window_state(now, first_call=None):
    """(open?, reason). Calls only inside a window, never in t6's, all within 72 hours of the first call."""
    if T6[0] <= now < T6[1]:
        return False, "inside t6's window"
    if first_call is not None and now - first_call > SPAN:
        return False, "more than 72 hours after the first call"
    for a, b in WINDOWS:
        if a <= now <= b:
            return True, "open"
    return False, "outside both windows"


class Guard:
    """Recorded spend + worst case of the requests in flight; pause at $80, stop at $100."""
    def __init__(self, spent=0.0, approved_past_80=False):
        self.spent, self.inflight, self.ok80 = spent, {}, approved_past_80
        self.lock = threading.Lock()

    def reserve(self, cid, model):
        with self.lock:
            if self.spent >= PAUSE_AT and not self.ok80:
                return "PAUSE"
            w = worst_usd(model)
            if self.spent + sum(self.inflight.values()) + w > CAP:
                return "STOP"
            self.inflight[cid] = w
            return "SEND"

    def settle(self, cid, cost):
        with self.lock:
            self.inflight.pop(cid, None)
            self.spent += cost


def other_collections(cmds=None):
    if cmds is None:
        cmds = subprocess.run(["ps", "-axo", "command"], capture_output=True, text=True).stdout.splitlines()
    return [c for c in cmds if PAID.search(c) and "acquire_v1_28.py" not in c]


def v126_complete(now, path=V126_DONE):
    """The coordinator's record of v1.26's finished collection: {"files": [{"path", "sha256"}], "last_call_utc"}."""
    if not Path(path).exists():
        return False, "v1.26 completion record missing"
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    for f in d.get("files", []):
        if not (ROOT / f["path"]).exists() or sha256(ROOT / f["path"]) != f["sha256"]:
            return False, f"v1.26 file changed or missing: {f['path']}"
    last = datetime.fromisoformat(d["last_call_utc"].replace("Z", "+00:00"))
    return (last < now, "ok" if last < now else "v1.26's last call is not in the past")


def prereg_guard():
    r = subprocess.run(["git", "-C", str(ROOT), "ls-remote", "--tags", "origin", PREREG_TAG],
                       capture_output=True, text=True, timeout=60)
    if f"refs/tags/{PREREG_TAG}" not in r.stdout:
        raise Refused(f"tag {PREREG_TAG} is not on origin")
    commit = subprocess.run(["git", "-C", str(ROOT), "rev-parse", f"{PREREG_TAG}^{{commit}}"],
                            capture_output=True, text=True).stdout.strip()
    if not ANCHOR.exists() or json.loads(ANCHOR.read_text(encoding="utf-8")).get("commit") != commit:
        raise Refused("the OSF anchor does not name the tag's commit")


def journal_done(path=JOURNAL):
    """call_ids with an answered record (resume: one re-run pass sends only the others, v1.26 section 3.3)."""
    if not Path(path).exists():
        return set()
    return {json.loads(x)["call_id"] for x in Path(path).read_text(encoding="utf-8").splitlines()
            if x.strip() and json.loads(x).get("status") == "ok"}


def check_spend(path=CHECK_RECORD):
    """(recorded spend of the R12 check over all its rounds, whether the check passed). Refuses if the record is missing."""
    if not Path(path).exists():
        raise Refused("the R12 situation check record is missing (the check runs before the lock)")
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    spent = sum(float(c["cost_usd"]) for r in d.get("rounds", []) for c in r.get("calls", []))
    return spent, bool((d.get("summary") or {}).get("check_passed"))


def raw_spend(path=RAW):
    """On a resume: the usd_billed of every record already in the raw file (Paper A's record layout)."""
    if not Path(path).exists():
        return 0.0
    return sum(float(json.loads(x).get("usd_billed") or 0.0)
               for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip())


def starting_spend(check_path=CHECK_RECORD, raw_path=RAW):
    """The guard's starting spend (review R34 NS8): the R12 check's recorded spend plus the recorded spend of a resume."""
    c, _ok = check_spend(check_path)
    return c + raw_spend(raw_path)


def worst_case_run(start=0.0):
    """Every call ends at the cap; the three workers interleave; pause at $80 (then approved), stop before $100."""
    specs = build_specs(load_probes())
    order = [s for trip in zip(*[[x for x in specs if x["model"] == m] for _p, m in PANEL]) for s in trip]
    g, sent, paused_at, stopped_at = Guard(spent=start), 0, None, None
    for s in order:
        d = g.reserve(s["call_id"], s["model"])
        if d == "PAUSE" and paused_at is None:
            paused_at = (sent, round(g.spent, 2))
            g.ok80 = True
            d = g.reserve(s["call_id"], s["model"])
        if d == "STOP":
            stopped_at = (sent, round(g.spent, 2))
            break
        g.settle(s["call_id"], worst_usd(s["model"]))
        sent += 1
    return {"start_usd": round(start, 2), "pause_after_calls": paused_at[0] if paused_at else None,
            "spend_at_pause_usd": paused_at[1] if paused_at else None,
            "stop_after_calls": stopped_at[0] if stopped_at else None,
            "spend_at_stop_usd": stopped_at[1] if stopped_at else None}


MAX_PASSES = 2          # the main pass and one re-run pass (Paper A; v1.26 section 3.3)


def load_paper_a():
    """Paper A's acquire_v1_12.py, SHA-256 checked, as a module: stdlib only at import (the vendor SDKs are imported
    inside its call functions). Imported only on the --collect path and in the tests (with fake providers)."""
    if sha256(A_ACQ) != A_ACQ_SHA256:
        raise Refused("Paper A's acquire_v1_12.py is not the locked file")
    import importlib.util
    spec = importlib.util.spec_from_file_location("acquire_v1_12_locked", A_ACQ)
    mod = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(mod)
    return mod


def bind_paper_a(PA, start_spend, approve80=None, clock=None):
    """v1.28's windows, cap, pause and starting spend in Paper A's guard. Paper A's call functions, retry policy,
    served-ID rule, empty-answer re-ask and record layout stay unchanged (section 4.3); prices are Paper A's (Gemini 4
    Argon at $4 / $20 from 2026-12-01), equal to the prices read for v1.28."""
    PA.WINDOWS = list(WINDOWS)
    PA.CAP_USD, PA.PAUSE_USD = CAP, PAUSE_AT
    PA.GUARD = PA.Guard(spent=start_spend, approved=approve80)
    if clock is not None:                  # tests only: one clock for the guard, the window rule and the record times
        PA._utcnow = clock
        PA._now = lambda: clock().isoformat()
    return PA


def read_jsonl(path):
    if not Path(path).exists():
        return []
    out = []
    for x in Path(path).read_text(encoding="utf-8").splitlines():
        if x.strip():
            try:
                out.append(json.loads(x))
            except json.JSONDecodeError:
                continue
    return out


def run_collection(PA, specs, probes_sha, raw_path=RAW, start=0.0, approve80=None, clock=None, stop_after=None):
    """The loop: one worker per model in parallel, within a model in spec order (run 1, 2, 3, probes in file order);
    Paper A's send_call unchanged; before every request v1.28's window, t6 and 72-hour rule (a closed window stops
    sending: unsent calls are missing cells) and Paper A's guard with v1.28's cap, pause and starting spend; resumable
    (answered calls are skipped; a call is sent in at most two passes). stop_after: tests only (a simulated crash)."""
    import threading as _t
    from collections import Counter
    from concurrent.futures import ThreadPoolExecutor
    bind_paper_a(PA, start, approve80, clock)
    recs = read_jsonl(raw_path)
    passes = Counter(r["call_id"] for r in recs)
    done = {r["call_id"] for r in recs if PA.answered(r)}
    starts = [datetime.fromisoformat(r["started_utc"]) for r in recs if r.get("started_utc")]
    state = {"first": min(starts) if starts else None, "sent": 0}
    todo = [s for s in specs if s["call_id"] not in done and passes[s["call_id"]] < MAX_PASSES]
    lock = _t.Lock()
    Path(raw_path).parent.mkdir(parents=True, exist_ok=True)

    def one(s):
        if PA.GUARD.stopped:
            return
        now = PA._utcnow()
        with lock:
            if stop_after is not None and state["sent"] >= stop_after:
                PA.GUARD.stopped = "test: simulated stop"
                return
            ok, why = window_state(now, state["first"])
            if not ok:
                PA.GUARD.stopped = f"window: {why}"
                return
            state["first"] = state["first"] or now
            state["sent"] += 1
        spec = {"call_id": s["call_id"], "probe": s["probe"], "run": s["run"],
                "model": {"model_id": s["model"], "provider": s["provider"]}}
        rec, _stop = PA.send_call(spec, probes_sha, passes[s["call_id"]] + 1)
        if rec is None:
            return
        rec.update(phase="v1.28", paper_a_call_code_sha256=A_ACQ_SHA256)
        with lock:
            with open(raw_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                f.flush()
                os.fsync(f.fileno())

    def worker(m):
        for s in [x for x in todo if x["model"] == m]:
            one(s)
    with ThreadPoolExecutor(max_workers=len(PANEL)) as pool:
        list(pool.map(worker, [m for _p, m in PANEL]))
    return {"to_send": len(todo), "sent": state["sent"], "stopped": PA.GUARD.stopped, "spent_usd": PA.GUARD.spent}


def collect(approve80=False):
    now = datetime.now(timezone.utc)
    prereg_guard()
    ok, why = v126_complete(now)
    if not ok:
        raise Refused(why)
    if not AVAIL.exists() or now - datetime.fromisoformat(json.loads(AVAIL.read_text())["read_utc"]) > timedelta(hours=48):
        raise Refused("availability record missing or older than 48 hours")
    if other_collections():
        raise Refused("another paid collection is running")
    if not window_state(now)[0]:
        raise Refused("window closed: " + window_state(now)[1])
    if sha256(A_ACQ) != A_ACQ_SHA256:
        raise Refused("Paper A's acquire_v1_12.py is not the locked file")
    _c, passed = check_spend()
    if not passed:
        raise Refused("the R12 situation check has not passed (its record's summary)")
    PA = load_paper_a()
    PA.require_keys()
    probes = load_probes()
    out = run_collection(PA, build_specs(probes), sha256(PROBES), RAW, starting_spend(),
                         "approved past $80 by Pablo (--approve-past-80)" if approve80 else None)
    print(json.dumps(out, indent=1))
    return out


def block_sockets():
    """Every new socket, connection or name lookup in this process raises (tests run offline)."""
    import socket

    def _no(*_a, **_k):
        raise OSError("network blocked (v1.28 collection test)")

    class _Blocked(socket.socket):
        def __init__(self, *_a, **_k):
            raise OSError("network blocked (v1.28 collection test)")
    socket.socket, socket.create_connection, socket.getaddrinfo = _Blocked, _no, _no


def test_collect():
    """The --collect wiring end to end on fake providers (Paper A's module loaded, its call functions replaced by fakes),
    every socket blocked, records in a temporary folder. No vendor SDK is imported; no call leaves the machine."""
    import socket
    import tempfile
    block_sockets()
    try:
        socket.create_connection(("api.openai.com", 443), timeout=1)
        blocked = False
    except OSError:
        blocked = True
    tmp = Path(tempfile.mkdtemp(prefix="v128_collect_test_"))
    probes = load_probes()
    specs = build_specs(probes)
    sha = sha256(PROBES)
    t0 = datetime(2026, 12, 6, 7, 0, tzinfo=timezone.utc)

    def fakes(out_tokens=400, served=None, empty_first=()):
        seen = set()

        def mk(provider):
            def f(model_id, prompt, search, system=None):
                if search or system:
                    raise AssertionError("S0 only: no tools, no system prompt")
                key = (model_id, prompt)
                text = "1. **A brand**: a fit."
                if key in empty_first and key not in seen:
                    seen.add(key)
                    text = ""
                return {"text": text, "served_model": (served or {}).get(model_id, model_id), "finish_reason": "stop",
                        "tokens_in": 200, "tokens_out": out_tokens, "tokens_thought": 0, "paused_continued": False,
                        "search": None}
            return f
        return {pv: mk(pv) for pv in ("anthropic", "openai", "google")}

    def fresh(name, dispatch):
        PA = load_paper_a()
        PA.CURRENT_DISPATCH = dispatch
        PA.PAUSE = {"anthropic": 0.0, "openai": 0.0, "google": 0.0}
        return PA, tmp / f"{name}.jsonl"

    def summary(PA, path, res):
        recs = read_jsonl(path)
        ans = [r for r in recs if PA.answered(r)]
        per = {m: [r["call_id"] for r in recs if r["model_requested"] == m and r.get("pass") == 1] for _p, m in PANEL}
        order_ok = all(per[m] == [x["call_id"] for x in specs if x["model"] == m][:len(per[m])] for _p, m in PANEL)
        return {"records": len(recs), "answered": len(ans), "unique_answered": len({r["call_id"] for r in ans}),
                "per_model": {m: len(v) for m, v in per.items()}, "order_within_model_ok": order_ok,
                "phase_label": sorted({r["phase"] for r in recs}), "stopped": res["stopped"],
                "spent_usd": round(res["spent_usd"], 4)}
    out = {"sockets_blocked": blocked,
           "note": "the three model workers run in parallel, so only order-free results are recorded (byte-stable)"}
    clock = lambda: t0          # noqa: E731
    PA, f = fresh("full", fakes())
    out["full_run"] = summary(PA, f, run_collection(PA, specs, sha, f, 1.0, None, clock))
    PA, f = fresh("resume", fakes())
    r1 = run_collection(PA, specs, sha, f, 0.0, None, clock, stop_after=500)
    n1 = len(read_jsonl(f))
    PA, _ = fresh("resume", fakes())
    s2 = summary(PA, f, run_collection(PA, specs, sha, f, 0.0, None, clock))
    out["resume"] = {"first_pass_records": n1, "first_pass_stopped": r1["stopped"],
                     "after_resume": {k: s2[k] for k in ("records", "answered", "unique_answered", "order_within_model_ok",
                                                          "stopped")}}
    PA, f = fresh("guard", fakes(out_tokens=MAX_TOKENS))
    g1 = run_collection(PA, specs, sha, f, 2.0, None, clock)
    spent1 = sum(float(r.get("usd_billed") or 0) for r in read_jsonl(f))
    PA, _ = fresh("guard", fakes(out_tokens=MAX_TOKENS))
    g2 = run_collection(PA, specs, sha, f, 2.0 + spent1, "test approval", clock)
    total = 2.0 + sum(float(r.get("usd_billed") or 0) for r in read_jsonl(f))
    out["guard_worst_case"] = {"paused_at_80": str(g1["stopped"]).startswith("PAUSED") and 80.0 <= 2.0 + spent1 < 81.0,
                               "stopped_at_cap_after_approval": str(g2["stopped"]).startswith("CAP"),
                               "recorded_spend_plus_start_within_cap": total <= 100.0,
                               "calls_between": 160 <= len(read_jsonl(f)) <= 170}
    served = {"gemini-4-argon": "gemini-4-argon-lite"}
    PA, f = fresh("served", fakes(served=served))
    run_collection(PA, specs, sha, f, 0.0, None, clock)
    PA, _ = fresh("served", fakes(served=served))
    run_collection(PA, specs, sha, f, 0.0, None, clock)
    PA, _ = fresh("served", fakes(served=served))
    s3 = summary(PA, f, run_collection(PA, specs, sha, f, 0.0, None, clock))
    out["served_id_mismatch"] = {k: s3[k] for k in ("records", "answered", "unique_answered", "stopped")}
    out["served_id_mismatch"]["gemini_answered"] = sum(1 for r in read_jsonl(f) if PA.answered(r)
                                                       and r["model_requested"] == "gemini-4-argon")
    one = (specs[0]["model"], specs[0]["prompt"])
    PA, f = fresh("empty", fakes(empty_first={one}))
    run_collection(PA, specs[:3], sha, f, 0.0, None, clock)
    r0 = read_jsonl(f)[0]
    out["empty_answer_reasked"] = {"empty_retry": r0["empty_retry"], "status": r0["status"]}
    ticks = {"n": 0}

    def late():
        ticks["n"] += 1
        return t0 if ticks["n"] <= 20 else t0 + timedelta(hours=97)   # option A: inside the fallback window, past 72 hours
    PA, f = fresh("span", fakes())
    r4 = run_collection(PA, specs, sha, f, 0.0, None, late)
    out["72_hours_after_first_call"] = {"stopped": r4["stopped"], "records_below_1080": len(read_jsonl(f)) < 1080}
    PA, f = fresh("outside", fakes())
    r5 = run_collection(PA, specs, sha, f, 0.0, None, lambda: datetime(2026, 12, 20, 7, 0, tzinfo=timezone.utc))
    out["outside_windows"] = {"stopped": r5["stopped"], "records": len(read_jsonl(f))}
    return out


def dry_run(fake_tokens=(1200, 900)):
    """Fake providers: every call answers with fixed token counts; no import of network code, no call."""
    probes = load_probes()
    specs = build_specs(probes)
    per_model = {m: sum(s["model"] == m for s in specs) for _p, m in PANEL}
    per_ind = {}
    for s in specs:
        per_ind[s["substrate"]] = per_ind.get(s["substrate"], 0) + 1
    tin, tout = fake_tokens
    spend = sum(usd(s["model"], tin, tout) for s in specs)
    order = [s for trip in zip(*[[x for x in specs if x["model"] == m] for _p, m in PANEL]) for s in trip]
    g, sent, paused_at, stopped_at = Guard(), 0, None, None
    for s in order:                    # worst case: every call ends at the cap; the three workers interleave
        d = g.reserve(s["call_id"], s["model"])
        if d == "PAUSE" and paused_at is None:
            paused_at = (sent, round(g.spent, 2))
            g.ok80 = True
            d = g.reserve(s["call_id"], s["model"])
        if d == "STOP":
            stopped_at = (sent, round(g.spent, 2))
            break
        g.settle(s["call_id"], worst_usd(s["model"]))
        sent += 1
    cases = {t: window_state(datetime.fromisoformat(t))[1] for t in
             ("2026-12-06T05:59:59+00:00", "2026-12-06T06:00:00+00:00", "2026-12-09T12:00:00+00:00",
              "2026-12-12T12:00:00+00:00", "2026-12-14T06:00:00+00:00", "2027-02-13T12:00:00+00:00")}
    import tempfile
    tmp = Path(tempfile.mkdtemp(prefix="v128_guard_test_"))
    fake_check = {"rounds": [{"round": 1, "calls": [{"cost_usd": 0.25}] * 8}], "summary": {"check_passed": True}}
    (tmp / "check.json").write_text(json.dumps(fake_check), encoding="utf-8")
    (tmp / "raw.jsonl").write_text("".join(json.dumps({"call_id": f"x{i}", "usd_billed": 0.03}) + "\n"
                                           for i in range(100)), encoding="utf-8")
    try:
        check_spend(tmp / "missing.json")
        missing = "not refused"
    except Refused as e:
        missing = str(e)
    s_check = starting_spend(tmp / "check.json", tmp / "nothing.jsonl")
    s_both = starting_spend(tmp / "check.json", tmp / "raw.jsonl")
    guard_start = {"check_record_missing_refused": missing,
                   "fake_check_8_calls_at_0.25_usd": round(s_check, 2),
                   "plus_fake_resume_100_records_at_0.03_usd": round(s_both, 2),
                   "worst_case_from_check_at_its_cap": worst_case_run(2.00),
                   "worst_case_from_check_cap_plus_resume": worst_case_run(round(s_both, 2))}
    rec = {"phase": "v1.28", "draft": "r2", "mode": "dry-run (fake providers, no network, no model call)",
           "specs": len(specs), "per_model": per_model, "per_industry": per_ind, "probes_sha256": sha256(PROBES),
           "fake_tokens_per_call": {"in": tin, "out": tout}, "spend_at_fake_tokens_usd": round(spend, 2),
           "worst_case_guard": {"pause_after_calls": paused_at[0] if paused_at else None,
                                "spend_at_pause_usd": paused_at[1] if paused_at else None,
                                "stop_after_calls": stopped_at[0] if stopped_at else None,
                                "spend_at_stop_usd": stopped_at[1] if stopped_at else None},
           "window_checks": cases, "v126_complete_now": v126_complete(datetime.now(timezone.utc))[1],
           "guard_start_r2": guard_start, "collect_wiring_r2b": test_collect()}
    DRY.parent.mkdir(parents=True, exist_ok=True)
    DRY.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(rec, indent=1))
    return rec


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--collect", action="store_true")
    ap.add_argument("--approve-past-80", action="store_true")
    a = ap.parse_args()
    if a.dry_run:
        dry_run()
    else:
        collect(a.approve_past_80)


if __name__ == "__main__":
    main()
