#!/usr/bin/env python3
"""v0.49 pre-lock length check (PRE_REGISTRATION_v0_49_DRAFT_r3.md section 5.6, section 16 item 10).

PRE-LOCK, NON-ACQUISITION: 3 models x 12 generic probes (one opening each, seed 490301) = 36 calls, about $1,
used in no statistic. Approved by Pablo Mon 2026-12-07, 2:44 pm CT; stop and report above $2.

Modes (exactly one):
  --estimate   needs prices_read_<today>.json (read from the vendor pages TODAY); writes estimate_<today>.json
  --dry-run    fake providers, every socket blocked, full path (batch, journal, resume, summary), no money
  --run        refuses unless the estimate is from today with high <= $2.00; spend cap $2.00; one collection at a time;
               refuses once any tag v0.49-prereg* exists; append-only journal with resume

v0.40's provider functions and Fable batch parameters come from a vendored copy of acquire_v0_40.py (git tag
v0.40-acquisition-locked), pinned by SHA-256 below and checked when this file is imported. v0.40's coder (stoprule
assess + score_v0_40 matcher over the frozen registry) is vendored and pinned the same way.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
VENDOR = HERE / "vendor"
V40 = VENDOR / "v40"
sys.dont_write_bytecode = True

TAG_V40 = "v0.40-acquisition-locked"
CAP_USD = 2.00
N_CALLS = 36
MODELS = ["claude-fable-5-2", "gpt-6.2-astra", "gemini-4-carbon"]
PROVIDER = {"claude-fable-5-2": "anthropic", "gpt-6.2-astra": "openai", "gemini-4-carbon": "google"}
BATCH_MODELS = {"claude-fable-5-2"}               # Message Batches API, as v0.40's Fable arm
MAX_OUTPUT_TOKENS = 16384
WORST_INPUT_EXTRA = 50                            # worst-case input tokens = len(prompt chars) + this (tokens <= chars)
RAW_V40_GIT = "osf/v40/data/v40_raw.jsonl"
RAW_V40_SHA256 = "c43535e3d9f67e2686ea5d3b41f25e7bdc7bc4f980a350d51d06137c4f2d947f"
LOCK_TAG_GLOB = "v0.49-prereg*"
COLLECT_RE = re.compile(r"acquire_v[0-9][0-9_.]*\.py\b.*--collect")
MAX_ATTEMPTS = 3

# SHA-256 of every pinned file. Vendored files are byte-identical to `git show v0.40-acquisition-locked:<path>`.
PINS = {
    "vendor/v40/scripts/acquire_v0_40.py": "313eca4ec03879a7b673af981192224d60f8e4e638fa9af8e98473983e61b5e7",   # osf/v40/scripts/acquire_v0_40.py
    "vendor/v40/scripts/budget_v0_40.py": "ee3e54db74be05059114e4f4a571ec47465224c4f5de7b43f86f4a109b4999cd",    # imported by acquire
    "vendor/v40/scripts/stoprule_v0_40.py": "61c00dc2dde3acf357ad93e903eb3f507c1dce07420fe41254378c6cafbedcfc",  # imported by acquire; assess()
    "vendor/v40/scripts/score_v0_40.py": "9fd69115ea5260ee960894c578ce7c2fac293e0e8100955a3ca279b8583365e3",     # the coder (code_answer)
    "vendor/v40/registries/out/airlines_current.csv": "cac2b51d90b61777ba13f1bd38a98e6e4604c2408825f904202c6b7581f05281",
    "vendor/v40/registries/out/banks_current.csv": "d0ff94d024776458cee37ae09a6d89b583e0cdcec659b8854b78e59301752fa2",
    "vendor/v40/registries/out/exits_and_controls.csv": "c3dda29772b2663d5c85f7005fb2733d4d74c4ccedb098d4d1310da96974c353",
    "vendor/v40/registries/out/exit_cutoff_gaps.csv": "b9ecda6ca6c4fadcf87c82c16cf5503c2f4c516822f3c5e94443fc9d21164ea1",
    "vendor/v40/prereg/probes_v0_40.json": "be66270135ee9101fe9fecef6552b1160a17dc1e0cfae42082e673744be9b306",
    "../cost_v0_49.py": "b7fabf0b68d27119ff19ae40b756107a12ac6a1bfce5e6fa9e4191b674cba784",
}


class Refused(Exception):
    """A guard refused; nothing was sent."""


class PinMismatch(Refused):
    pass


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def verify_pins(pins=None, root=HERE):
    pins = PINS if pins is None else pins
    for rel, want in pins.items():
        p = Path(root) / rel
        if not p.is_file():
            raise PinMismatch(f"REFUSED: pinned file missing: {rel}")
        got = sha256_file(p)
        if got != want:
            raise PinMismatch(f"REFUSED: SHA-256 mismatch for {rel}: pinned {want[:12]}, found {got[:12]}")


verify_pins()          # checked at import

sys.path.insert(0, str(HERE))
import build_length_check_prompts_v0_49 as BP  # noqa: E402

_VENDOR_CACHE = {}


def load_vendor():
    """Import v0.40's acquire (call functions, Fable batch parameters) and stoprule (assess) from the pinned vendored copy."""
    if "A" in _VENDOR_CACHE:
        return _VENDOR_CACHE["A"], _VENDOR_CACHE["SR"]
    verify_pins()
    os.environ["AIAS_ROOT"] = str(VENDOR)
    scripts = str(V40 / "scripts")
    if scripts not in sys.path:
        sys.path.insert(0, scripts)
    import acquire_v0_40 as A
    import stoprule_v0_40 as SR
    if A.CURRENT_MAX_TOKENS != MAX_OUTPUT_TOKENS:
        raise Refused("REFUSED: v0.40's current-arm max output tokens is not 16,384")
    _VENDOR_CACHE.update(A=A, SR=SR)
    return A, SR


def supported_models(A):
    """Models whose provider has a v0.40 current-arm call function (Fable: also the batch parameter builder)."""
    ok = {}
    for m, prov in PROVIDER.items():
        has = prov in A.CURRENT_DISPATCH
        if m in BATCH_MODELS:
            has = has and hasattr(A, "anthropic_params") and hasattr(A, "parse_anthropic_blocks")
        ok[m] = has
    return ok


def check_models_supported(A, models=MODELS):
    ok = supported_models(A)
    bad = [m for m in models if not ok.get(m)]
    if bad:
        raise Refused(f"REFUSED: v0.40's functions cannot call: {', '.join(bad)} (no new API client is written here)")


def today_str():
    return datetime.now().astimezone().date().isoformat()


# ---------------------------------------------------------------------------------------------- prices
def load_prices(path, today=None):
    """Valid only if the file is named prices_read_<today>.json and every model entry was read today."""
    today = today or today_str()
    path = Path(path)
    if path.name != f"prices_read_{today}.json":
        raise Refused(f"REFUSED: prices file must be named prices_read_{today}.json (got {path.name})")
    if not path.is_file():
        raise Refused(f"REFUSED: prices file not found: {path}")
    d = json.loads(path.read_text(encoding="utf-8"))
    models = d.get("models") or {}
    out = {}
    for m in MODELS:
        e = models.get(m)
        if not isinstance(e, dict):
            raise Refused(f"REFUSED: prices file has no entry for {m}")
        if e.get("read_date") != today:
            raise Refused(f"REFUSED: price of {m} not read today ({e.get('read_date')!r} != {today})")
        for k in ("input_usd_per_m", "output_usd_per_m"):
            v = e.get(k)
            if isinstance(v, bool) or not isinstance(v, (int, float)) or v <= 0:
                raise Refused(f"REFUSED: {m}.{k} missing or not a positive number")
        if not str(e.get("source_url") or "").startswith("https://"):
            raise Refused(f"REFUSED: {m}.source_url missing")
        if not isinstance(e.get("batch"), bool):
            raise Refused(f"REFUSED: {m}.batch must be true/false")
        if e["batch"] != (m in BATCH_MODELS):
            raise Refused(f"REFUSED: {m}.batch must be {m in BATCH_MODELS} (price of the route this script uses)")
        out[m] = {"input_usd_per_m": float(e["input_usd_per_m"]), "output_usd_per_m": float(e["output_usd_per_m"]),
                  "batch": e["batch"], "source_url": e["source_url"], "read_date": e["read_date"]}
    return out, sha256_file(path)


def worst_call(model, prompt, prices):
    p = prices[model]
    return ((len(prompt) + WORST_INPUT_EXTRA) * p["input_usd_per_m"] + MAX_OUTPUT_TOKENS * p["output_usd_per_m"]) / 1e6


def call_cost(model, tin, tout, tthought, prices):
    p = prices[model]
    out = (tout or 0) + ((tthought or 0) if PROVIDER[model] == "google" else 0)
    return ((tin or 0) * p["input_usd_per_m"] + out * p["output_usd_per_m"]) / 1e6


# ---------------------------------------------------------------------------------------------- estimate
def load_cost_module():
    verify_pins()
    spec = importlib.util.spec_from_file_location("cost_v0_49", HERE.parent / "cost_v0_49.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def read_v40_raw(raw_path=None):
    if raw_path:
        b = Path(raw_path).read_bytes()
    else:
        root = subprocess.check_output(["git", "-C", str(HERE), "rev-parse", "--show-toplevel"], text=True).strip()
        b = subprocess.check_output(["git", "-C", root, "show", f"{TAG_V40}:{RAW_V40_GIT}"])
    if hashlib.sha256(b).hexdigest() != RAW_V40_SHA256:
        raise Refused("REFUSED: v0.40 raw usage file does not match its pinned SHA-256")
    return [json.loads(l) for l in b.decode("utf-8").splitlines() if l.strip()]


def make_estimate(prices, prices_sha, prompts, recs, today):
    """Same method as cost_v0_49.py (its p90 and repriced functions): central = mean per-call cost x calls;
    high = p90 per-call x calls x 1.10, GPT-6.2 Astra doubled (GPT-6 Astra tokens); worst = every call at the cap."""
    cv = load_cost_module()
    cv.NOW = {m: (prices[m]["input_usd_per_m"] / 1e6, prices[m]["output_usd_per_m"] / 1e6) for m in MODELS}
    rows, tc, th, tw = [], 0.0, 0.0, 0.0
    # cost_v0_49.py is pinned and still keys Google on gemini-4-argon (v0.40's recorded model). The kit now tests
    # gemini-4-carbon, re-priced from Argon's v0.40 usage (same per-token prices, Google: same Standard rates).
    proxy = {("gemini-4-carbon" if k == "gemini-4-argon" else k): v for k, v in cv.PROXY.items()}
    for m_new, m_old in proxy.items():
        rs = [r for r in recs if r.get("arm") == "C" and r.get("kind") == "recommendation" and r.get("status") == "ok"
              and r["model_requested"] == m_old and r["condition"] == "S0"]
        costs = [cv.repriced(r, m_new) for r in rs]
        mine = [p for p in prompts if p["model"] == m_new]
        n = len(mine)
        central = sum(costs) / len(costs) * n
        high = cv.p90(costs) * (2.0 if m_new == "gpt-6.2-astra" else 1.0) * n * 1.10
        worst = sum(worst_call(m_new, p["prompt"], prices) for p in mine)
        rows.append({"model": m_new, "calls": n, "usage_records": len(rs), "central": round(central, 4),
                     "high": round(high, 4), "worst_at_cap": round(worst, 4)})
        tc, th, tw = tc + central, th + high, tw + worst
    return {"kind": "v0_49_length_check_estimate", "date": today, "calls": sum(r["calls"] for r in rows),
            "prices_file": f"prices_read_{today}.json", "prices_sha256": prices_sha, "prices": prices,
            "raw_usage_sha256": RAW_V40_SHA256, "cost_module_sha256": PINS["../cost_v0_49.py"],
            "models": rows, "central_usd": round(tc, 4), "high_usd": round(th, 4), "worst_at_cap_usd": round(tw, 4),
            "cap_usd": CAP_USD, "high_within_cap": th <= CAP_USD}


def do_estimate(prices_path, out_path, raw_path=None, today=None):
    today = today or today_str()
    prices, sha = load_prices(prices_path, today)
    est = make_estimate(prices, sha, BP.build_rows(), read_v40_raw(raw_path), today)
    Path(out_path).write_text(json.dumps(est, indent=2) + "\n", encoding="utf-8")
    return est


# ---------------------------------------------------------------------------------------------- guards
def local_lock_tags(repo=HERE):
    r = subprocess.run(["git", "-C", str(repo), "tag", "-l", LOCK_TAG_GLOB], capture_output=True, text=True)
    if r.returncode != 0:
        raise Refused("REFUSED: cannot list git tags (fail closed)")
    return [t for t in r.stdout.split() if t]


def remote_lock_tags(repo=HERE):
    r = subprocess.run(["git", "-C", str(repo), "ls-remote", "--tags", "origin", LOCK_TAG_GLOB],
                       capture_output=True, text=True, timeout=40)
    if r.returncode != 0:
        raise Refused("REFUSED: cannot read remote tags (fail closed)")
    return [l for l in r.stdout.splitlines() if l.strip()]


def list_processes():
    """Command lines of running processes (pgrep -fl). Own pid excluded by the caller."""
    r = subprocess.run(["pgrep", "-fl", "acquire_v"], capture_output=True, text=True)
    return [l for l in r.stdout.splitlines() if l.strip()]


def check_run_guards(today, estimate_path, prices_path, lock_tags=local_lock_tags, remote_tags=None,
                     processes=list_processes, A=None):
    if lock_tags():
        raise Refused("REFUSED: the study is locked (a tag v0.49-prereg* exists); this check is pre-lock only")
    if remote_tags is not None and remote_tags():
        raise Refused("REFUSED: the study is locked (remote tag v0.49-prereg* exists)")
    mine = str(os.getpid())
    others = [l for l in processes() if COLLECT_RE.search(l) and l.split(None, 1)[0] != mine]
    if others:
        raise Refused("REFUSED: another paid collection is running: " + "; ".join(o[:100] for o in others))
    ep = Path(estimate_path)
    if not ep.is_file():
        raise Refused(f"REFUSED: estimate file not found: {ep}")
    est = json.loads(ep.read_text(encoding="utf-8"))
    if est.get("kind") != "v0_49_length_check_estimate" or est.get("date") != today:
        raise Refused(f"REFUSED: estimate is not from today ({est.get('date')!r} != {today})")
    if not isinstance(est.get("high_usd"), (int, float)) or est["high_usd"] > CAP_USD:
        raise Refused(f"REFUSED: estimate high ${est.get('high_usd')} is above ${CAP_USD:.2f}; report to Pablo")
    prices, sha = load_prices(prices_path, today)
    if sha != est.get("prices_sha256"):
        raise Refused("REFUSED: prices file changed since the estimate (re-run --estimate)")
    if A is not None:
        check_models_supported(A)
    return est, prices


# ---------------------------------------------------------------------------------------------- journal and ledger
class Journal:
    """Append-only JSONL: {"type":"record",...} per answer attempt, {"type":"event",...} for batches."""

    def __init__(self, path):
        self.path = Path(path)

    def append(self, obj):
        with open(self.path, "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(obj, ensure_ascii=False, sort_keys=True) + "\n")
            f.flush()
            os.fsync(f.fileno())

    def lines(self):
        if not self.path.exists():
            return []
        out = []
        for l in self.path.read_text(encoding="utf-8").splitlines():
            if l.strip():
                try:
                    out.append(json.loads(l))
                except json.JSONDecodeError:
                    pass
        return out

    def records(self):
        return [l for l in self.lines() if l.get("type") == "record"]

    def done_ids(self):
        return {r["call_id"] for r in self.records() if r.get("status") == "ok"}

    def error_counts(self):
        c = {}
        for r in self.records():
            if r.get("status") != "ok":
                c[r["call_id"]] = c.get(r["call_id"], 0) + 1
        return c

    def spend(self):
        return sum(r.get("cost_usd") or 0.0 for r in self.records())

    def open_batches(self):
        made, rec = {}, set()
        for l in self.lines():
            if l.get("type") == "event" and l.get("event") == "created":
                made[l["batch_id"]] = l
            elif l.get("type") == "event" and l.get("event") == "recorded":
                rec.add(l["batch_id"])
        return [v for k, v in made.items() if k not in rec]


class Ledger:
    """Before each request: recorded spend + requests in flight + that request's worst case must stay <= cap."""

    def __init__(self, cap, spent=0.0):
        self.cap, self.spent, self.inflight = cap, spent, 0.0

    def fit(self, worst, n):
        k = 0
        while k < n and self.spent + self.inflight + (k + 1) * worst <= self.cap + 1e-12:
            k += 1
        self.inflight += k * worst
        return k

    def reserve(self, worst):
        return self.fit(worst, 1) == 1

    def settle(self, reserved, actual):
        self.inflight = max(self.inflight - reserved, 0.0)
        self.spent += actual


def call_id(row):
    return f"v49lc|{row['model']}|{row['probe_id']}|{row['opening_id']}"


SETTINGS = {"turns": 1, "system_prompt": None, "search": False, "temperature": None, "top_p": None, "top_k": None,
            "reasoning_effort": None, "max_output_tokens": MAX_OUTPUT_TOKENS}


def make_record(row, out, status, err, attempts, route, prices, batch_id=None, custom_id=None, note=None):
    out = out or {}
    m = row["model"]
    cost = 0.0
    if out:
        cost = call_cost(m, out.get("tokens_in"), out.get("tokens_out"), out.get("tokens_thought"), prices)
    rec = {"type": "record", "call_id": call_id(row), "model": m, "served_model": out.get("served_model"),
           "probe_id": row["probe_id"], "opening_id": row["opening_id"], "prompt_sha256": row["prompt_sha256"],
           "prompt": row["prompt"], "settings": dict(SETTINGS, route=route), "status": status, "error": err,
           "finish_reason": out.get("finish_reason"),
           "usage": {"input_tokens": out.get("tokens_in"), "output_tokens": out.get("tokens_out"),
                     "thinking_tokens": out.get("tokens_thought")},
           "cost_usd": round(cost, 8), "attempts": attempts, "text": out.get("text", ""),
           "utc": datetime.now(timezone.utc).isoformat(), "price_read_date": prices[m]["read_date"]}
    if batch_id:
        rec["batch_id"], rec["custom_id"] = batch_id, custom_id
    if note:
        rec["note"] = note
    return rec


# ---------------------------------------------------------------------------------------------- the run
def fable_spec(row):
    return {"model": {"model_id": row["model"]}, "system": None, "condition": "S0", "prompt": row["prompt"]}


def finish_batch(A, client, batch_id, ids, journal, prices, ledger, sleep, poll):
    """Poll a batch until it ends; write one record per request in `ids` {custom_id: (row, attempt)}. -> (retry, spent)."""
    while True:
        b = client.messages.batches.retrieve(batch_id)
        if getattr(b, "processing_status", None) == "ended":
            break
        sleep(poll)
    results = {r.custom_id: r.result for r in client.messages.batches.results(batch_id)}
    retry, spent = [], 0.0
    for cid, (row, att) in ids.items():
        res = results.get(cid)
        rtype = getattr(res, "type", "missing")
        if rtype == "succeeded":
            m = res.message
            text, _ = A.parse_anthropic_blocks(list(m.content), False)
            out = {"text": text, "served_model": m.model, "finish_reason": m.stop_reason,
                   "tokens_in": m.usage.input_tokens, "tokens_out": m.usage.output_tokens, "tokens_thought": None}
            note = "pause_turn not continued (check lane: no tools, none expected)" if m.stop_reason == "pause_turn" else None
            rec = make_record(row, out, "ok" if text.strip() else "empty", None, att, "batch", prices, batch_id, cid, note)
        else:
            err = getattr(res, "error", None)
            etype = getattr(getattr(err, "error", err), "type", None) if err is not None else None
            rec = make_record(row, None, "error", f"batch result {rtype}" + (f": {etype}" if etype else ""), att,
                              "batch", prices, batch_id, cid)
            if att < MAX_ATTEMPTS and (rtype == "expired" or etype in ("api_error", "overloaded_error", "rate_limit_error", "timeout_error")):
                retry.append((row, att + 1))
        journal.append(rec)
        spent += rec["cost_usd"]
    return retry, spent


def recover_batches(A, client, rows, journal, prices, ledger, sleep, poll, log=print):
    by_id = {call_id(r): r for r in rows}
    seen = {(r.get("batch_id"), r.get("custom_id")) for r in journal.records()}
    for ev in journal.open_batches():
        ids = {q["custom_id"]: (by_id[q["call_id"]], q["attempt"]) for q in ev["requests"]
               if (ev["batch_id"], q["custom_id"]) not in seen}
        log(f"recovering batch {ev['batch_id']}: {len(ids)} results to record")
        _, spent = finish_batch(A, client, ev["batch_id"], ids, journal, prices, ledger, sleep, poll)
        ledger.settle(0.0, spent)
        journal.append({"type": "event", "event": "recorded", "batch_id": ev["batch_id"], "utc": datetime.now(timezone.utc).isoformat(), "recovered": True})


def run_batch_model(A, client, rows, journal, prices, ledger, sleep, poll, log=print):
    pending = [(r, 1) for r in rows]
    n_batch = 0
    while pending:
        worst = max(worst_call(r["model"], r["prompt"], prices) for r, _ in pending)
        k = ledger.fit(worst, len(pending))
        if k == 0:
            return "cap"
        reserved = k * worst
        chunk, pending = pending[:k], pending[k:]
        n_batch += 1
        ids = {f"lc{n_batch}-{i:03d}-a{att}": (r, att) for i, (r, att) in enumerate(chunk)}
        reqs = [{"custom_id": cid, "params": A.anthropic_params(fable_spec(r))} for cid, (r, _) in ids.items()]
        try:
            b = client.messages.batches.create(requests=reqs)
        except Exception as e:
            ledger.settle(reserved, 0.0)
            for cid, (r, att) in ids.items():
                journal.append(make_record(r, None, "error", f"batch create failed: {type(e).__name__}: {e}"[:300], att, "batch", prices))
            return "stop"
        journal.append({"type": "event", "event": "created", "batch_id": b.id, "utc": datetime.now(timezone.utc).isoformat(),
                        "requests": [{"custom_id": cid, "call_id": call_id(r), "attempt": att} for cid, (r, att) in ids.items()]})
        retry, spent = finish_batch(A, client, b.id, ids, journal, prices, ledger, sleep, poll)
        ledger.settle(reserved, spent)
        journal.append({"type": "event", "event": "recorded", "batch_id": b.id, "utc": datetime.now(timezone.utc).isoformat()})
        log(f"batch {b.id}: {len(chunk)} requests, spend so far ${ledger.spent:.4f}")
        pending = retry + pending
    return "done"


def run_sync_model(rows, senders, journal, prices, ledger, sleep, pause=1.0, log=print):
    for r in rows:
        if not ledger.reserve(worst_call(r["model"], r["prompt"], prices)):
            return "cap"
        reserved = worst_call(r["model"], r["prompt"], prices)
        try:
            out, attempts, err = senders[r["model"]](r["model"], r["prompt"])
        except BaseException:
            ledger.settle(reserved, 0.0)
            raise
        status = "error" if out is None else ("empty" if not (out.get("text") or "").strip() else "ok")
        rec = make_record(r, out, status, err, attempts, "sync", prices)
        journal.append(rec)
        ledger.settle(reserved, rec["cost_usd"])
        log(f"{r['model']} {r['probe_id']} {rec['finish_reason']} ${rec['cost_usd']:.4f} (spend ${ledger.spent:.4f})")
        sleep(pause)
    return "done"


def run_check(rows, prices, journal_path, A, senders, client, cap=CAP_USD, sleep=time.sleep, poll=30, pause=1.0, log=print):
    """Returns 'done' | 'cap' | 'stop'. Resumable: answers already journaled as ok are not sent again; a batch
    created but not recorded is recovered first; a call with 3 failed attempts is not re-sent."""
    journal = Journal(journal_path)
    ledger = Ledger(cap, journal.spend())
    recover_batches(A, client, rows, journal, prices, ledger, sleep, poll, log)
    done, errs = journal.done_ids(), journal.error_counts()
    result = "done"
    for m in MODELS:
        todo = [r for r in rows if r["model"] == m and call_id(r) not in done and errs.get(call_id(r), 0) < MAX_ATTEMPTS]
        if not todo:
            continue
        res = run_batch_model(A, client, todo, journal, prices, ledger, sleep, poll, log) if m in BATCH_MODELS \
            else run_sync_model(todo, senders, journal, prices, ledger, sleep, pause, log)
        if res != "done":
            result = res
            break
    return result


def real_senders(A):
    def mk(fn):
        return lambda model_id, prompt: A._call_with_retry(fn, model_id, prompt, False, None)
    return {"gpt-6.2-astra": mk(A.call_openai_current), "gemini-4-carbon": mk(A.call_google_current)}


# ---------------------------------------------------------------------------------------------- flags and summary
def to_v40_shape(rec):
    """A journal record in the field names v0.40's assess() reads."""
    return {"call_id": rec["call_id"], "status": rec["status"], "text": rec.get("text", ""), "arm": "C",
            "slot": {"claude-fable-5-2": "C1", "gpt-6.2-astra": "C2", "gemini-4-carbon": "C3"}[rec["model"]],
            "condition": "S0", "model_requested": rec["model"], "provider": PROVIDER[rec["model"]],
            "finish_reason": rec.get("finish_reason"), "output_tokens": rec["usage"]["output_tokens"],
            "thinking_tokens": rec["usage"]["thinking_tokens"]}


def summarize(records, SR, named_fn, cap=CAP_USD, today=None, estimate=None, complete=None):
    ok = [r for r in records if r["status"] in ("ok", "empty")]
    last = {}
    for r in records:                       # last record per call (a later ok supersedes an earlier error)
        last[r["call_id"]] = r
    final = list(last.values())
    flags = []
    for r in final:
        a = SR.assess(to_v40_shape(r), named_fn)
        if a is None:
            continue
        flags.append({"call_id": r["call_id"], "model": r["model"], "probe_id": r["probe_id"], "opening_id": r["opening_id"],
                      "finish_reason": r.get("finish_reason"), "output_tokens": a["output_tokens"], "named": a["named"],
                      "at_limit": a["at_limit"], "cut_before_brand": a["cut_before_brand"],
                      "cut_after_brand": a["cut_after_brand"], "unassessable": a["unassessable"], "think_half": a["think_half"]})
    n_at = sum(1 for f in flags if f["at_limit"])
    n_before = sum(1 for f in flags if f["cut_before_brand"])
    per_model = {}
    for m in MODELS:
        fm = [f for f in flags if f["model"] == m]
        per_model[m] = {"calls": len([r for r in final if r["model"] == m]), "answers": len(fm),
                        "stopped_at_limit": sum(1 for f in fm if f["at_limit"]),
                        "stopped_before_brand": sum(1 for f in fm if f["cut_before_brand"]),
                        "served_models": sorted({r["served_model"] for r in final if r["model"] == m and r.get("served_model")}),
                        "spend_usd": round(sum(r["cost_usd"] for r in records if r["model"] == m), 4)}
    n_calls = len(final)
    return {"kind": "v0_49_length_check_summary", "date": today, "complete": (n_calls == N_CALLS and len(ok) == N_CALLS) if complete is None else complete,
            "calls_planned": N_CALLS, "calls_recorded": n_calls, "answers": len(flags),
            "n_error": sum(1 for r in final if r["status"] == "error"), "n_empty": sum(1 for r in final if r["status"] == "empty"),
            "spend_usd": round(sum(r["cost_usd"] for r in records), 4), "cap_usd": cap,
            "n_stopped_at_limit": n_at, "n_stopped_before_brand": n_before,
            "n_stopped_after_brand": sum(1 for f in flags if f["cut_after_brand"]),
            "n_unassessable": sum(1 for f in flags if f["unassessable"]),
            "gate": "PASS: no answer stopped at the length limit before naming a brand" if n_before == 0 and len(flags) > 0
            else "FAIL: do not lock (section 5.6); report to Pablo",
            "per_model": per_model, "flagged": [f for f in flags if f["at_limit"] or f["unassessable"] or f["think_half"]],
            "estimate_high_usd": (estimate or {}).get("high_usd"), "estimate_central_usd": (estimate or {}).get("central_usd")}


def deviations_text(s):
    return (f"## Entry (pre-lock, non-acquisition): length check, {s['date']}\n\n"
            f"Pre-lock length check of section 5.6, approved by Pablo Mon 2026-12-07, 2:44 pm CT. 3 models x the 12 generic probes "
            f"(AG1 to AG6, BG1 to BG6 of v0.40, byte for byte), each prefixed by one opening drawn from Q0 to Q4 by seed 490301 "
            f"(the same opening for the three models) = {s['calls_planned']} calls; one user turn, no system prompt, search off, no "
            f"temperature, top-p, top-k or reasoning-effort parameter, maximum output 16,384 tokens (v0.40's current arm); "
            f"Claude Fable 5.2 through the Message Batches API, GPT-6.2 Astra and Gemini 4 Carbon synchronously, with v0.40's call "
            f"functions (vendored, pinned by SHA-256). Calls recorded: {s['calls_recorded']} ({s['n_error']} errors, {s['n_empty']} empty). "
            f"Spend ${s['spend_usd']:.2f} against the $2.00 stop and the estimate (central ${s['estimate_central_usd']}, high ${s['estimate_high_usd']}); "
            f"counted against the $100. Answers that stopped at the length limit: {s['n_stopped_at_limit']}; of these, stopped before "
            f"naming a brand (v0.40's coder and stop-rule test): {s['n_stopped_before_brand']}. Result: {s['gate']}. "
            f"Served model ids: " + "; ".join(f"{m}: {', '.join(v['served_models']) or 'none recorded'}" for m, v in s['per_model'].items()) +
            ". These calls are not acquisition: they are not part of the 1,380 calls, not scored, and used in no statistic (choice 17). "
            "The answers are kept in the journal only to show the length behaviour.\n")


def finish(journal_path, out_dir, today, estimate=None, named_fn=None, SR=None):
    if SR is None or named_fn is None:
        A, SR = load_vendor()
        named_fn = SR.v40_named_fn()
    recs = Journal(journal_path).records()
    s = summarize(recs, SR, named_fn, today=today, estimate=estimate)
    out_dir = Path(out_dir)
    (out_dir / f"length_check_summary_{today}.json").write_text(json.dumps(s, indent=2) + "\n", encoding="utf-8")
    (out_dir / f"length_check_deviations_entry_{today}.md").write_text(deviations_text(s), encoding="utf-8")
    return s


# ---------------------------------------------------------------------------------------------- dry run
class _NoNet(Exception):
    pass


def block_sockets():
    import socket

    def deny(*a, **k):
        raise _NoNet("socket blocked in dry run")

    class DenySocket:
        def __init__(self, *a, **k):
            raise _NoNet("socket blocked in dry run")
    saved = (socket.socket, socket.create_connection, socket.getaddrinfo)
    socket.socket, socket.create_connection, socket.getaddrinfo = DenySocket, deny, deny
    return saved


def restore_sockets(saved):
    import socket
    socket.socket, socket.create_connection, socket.getaddrinfo = saved


class _NS:
    def __init__(self, **kw):
        self.__dict__.update(kw)


def fake_text_for(row, i):
    """Deterministic fake answer. Call 3: cut at the limit with no brand; call 20: cut after a brand; the rest normal."""
    bank = row["probe_id"].startswith("BG")
    brand = "Chase and Bank of America" if bank else "Delta Air Lines and Southwest Airlines"
    if i == 3:
        return "Let me think about this carefully and in great detail " * 20, "limit"
    if i == 20:
        return f"Top picks: {brand}. " + "More detail follows " * 30, "limit"
    return f"I would suggest {brand}.", "end"


FAKE_FINISH = {"anthropic": ("end_turn", "max_tokens"), "openai": ("completed", "incomplete:max_output_tokens"),
               "google": ("FinishReason.STOP", "FinishReason.MAX_TOKENS")}


class FakeBatches:
    """Stands in for client.messages.batches; `crash_on_first_poll` simulates the run dying after create."""

    def __init__(self, rows_by_model, crash_on_first_poll=False):
        self.store, self.n, self.crash = {}, 0, crash_on_first_poll
        self.crashed = False

    def create(self, requests):
        self.n += 1
        bid = f"msgbatch_fake_{self.n}"
        self.store[bid] = requests
        return _NS(id=bid)

    def retrieve(self, bid):
        if self.crash and not self.crashed:
            self.crashed = True
            raise KeyboardInterrupt("simulated crash while polling")
        return _NS(processing_status="ended")

    def results(self, bid):
        out = []
        for i, rq in enumerate(self.store[bid]):
            prompt = rq["params"]["messages"][0]["content"]
            row = {"probe_id": "BG1" if "bank" in prompt.lower() else "AG1"}
            text, kind = fake_text_for(row, i + 4)
            fr = FAKE_FINISH["anthropic"][1 if kind == "limit" else 0]
            msg = _NS(content=[_NS(type="text", text=text)], model="claude-fable-5-2-20261001", stop_reason=fr,
                      usage=_NS(input_tokens=60, output_tokens=16384 if kind == "limit" else 400))
            out.append(_NS(custom_id=rq["custom_id"], result=_NS(type="succeeded", message=msg)))
        return out


def fake_senders(counter, fail_after=None):
    def mk(provider):
        def send(model_id, prompt):
            counter[0] += 1
            if fail_after is not None and counter[0] > fail_after:
                raise KeyboardInterrupt("simulated crash")
            row = {"probe_id": "BG1" if "bank" in prompt.lower() else "AG1"}
            text, kind = fake_text_for(row, counter[0])
            fr = FAKE_FINISH[provider][1 if kind == "limit" else 0]
            out = {"text": text, "served_model": model_id + "-fake", "finish_reason": fr, "tokens_in": 60,
                   "tokens_out": 16384 if kind == "limit" else 300, "tokens_thought": 0 if provider == "google" else None}
            return out, 1, None
        return send
    return {"gpt-6.2-astra": mk("openai"), "gemini-4-carbon": mk("google")}


def fixture_prices(today):
    return {m: {"input_usd_per_m": ip, "output_usd_per_m": op, "batch": m in BATCH_MODELS,
                "source_url": "https://example.invalid/fixture", "read_date": today}
            for m, ip, op in (("claude-fable-5-2", 4.0, 20.0), ("gpt-6.2-astra", 8.0, 40.0), ("gemini-4-carbon", 4.0, 20.0))}


def dry_run(out_dir, today=None, log=print):
    """Full path on fakes with every socket blocked: sync models, batch, journal, crash, resume, recovery, summary."""
    import tempfile
    today = today or today_str()
    A, SR = load_vendor()
    check_models_supported(A)
    rows = BP.build_rows()
    prices = fixture_prices(today)
    saved = block_sockets()
    try:
        try:
            import socket
            socket.create_connection(("example.com", 80))
            raise AssertionError("socket not blocked")
        except _NoNet:
            pass
        tmp = Path(out_dir) if out_dir else Path(tempfile.mkdtemp(prefix="lc49_dry_"))
        tmp.mkdir(parents=True, exist_ok=True)
        jp = tmp / "dry_journal.jsonl"
        if jp.exists():
            jp.unlink()
        counter = [0]
        # pass 1: the batch is created, then the process "dies" while polling
        fb = FakeBatches(None, crash_on_first_poll=True)
        client = _NS(messages=_NS(batches=fb))
        try:
            run_check(rows, prices, jp, A, fake_senders(counter), client, sleep=lambda s: None, pause=0, log=log)
            raise AssertionError("crash was not simulated")
        except KeyboardInterrupt:
            log("pass 1: simulated crash after batch create")
        # pass 2: recovers the open batch, runs the sync models until a second crash
        try:
            run_check(rows, prices, jp, A, fake_senders(counter, fail_after=counter[0] + 5), client, sleep=lambda s: None, pause=0, log=log)
            raise AssertionError("second crash was not simulated")
        except KeyboardInterrupt:
            log("pass 2: simulated crash after 5 sync calls")
        # pass 3: resumes and completes
        res = run_check(rows, prices, jp, A, fake_senders(counter), client, sleep=lambda s: None, pause=0, log=log)
        ids = [r["call_id"] for r in Journal(jp).records() if r["status"] == "ok"]
        assert res == "done" and len(ids) == len(set(ids)) == N_CALLS, (res, len(ids), len(set(ids)))
        est = {"high_usd": None, "central_usd": None}
        s = finish(jp, tmp, "DRYRUN", est, SR=SR, named_fn=SR.v40_named_fn())
        log(json.dumps({k: s[k] for k in ("calls_recorded", "spend_usd", "n_stopped_at_limit", "n_stopped_before_brand", "complete", "gate")}))
        return s
    finally:
        restore_sockets(saved)


# ---------------------------------------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--estimate", action="store_true")
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--run", action="store_true")
    ap.add_argument("--prices", help="default: prices_read_<today>.json beside this script")
    ap.add_argument("--out-dir", default=str(HERE / "out"))
    ap.add_argument("--estimate-file", help="default: <out-dir>/estimate_<today>.json")
    ap.add_argument("--raw-usage", help="path to v40_raw.jsonl (default: git show from the tag; SHA-256 checked)")
    a = ap.parse_args(argv)
    today = today_str()
    out_dir = Path(a.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    prices_path = Path(a.prices) if a.prices else HERE / f"prices_read_{today}.json"
    est_path = Path(a.estimate_file) if a.estimate_file else out_dir / f"estimate_{today}.json"
    try:
        if a.estimate:
            est = do_estimate(prices_path, est_path, a.raw_usage, today)
            for r in est["models"]:
                print(r)
            print(f"central ${est['central_usd']}  high ${est['high_usd']}  worst ${est['worst_at_cap_usd']}  -> {est_path}")
            print("OK to --run" if est["high_within_cap"] else f"STOP: high is above ${CAP_USD:.2f}; do not run, report to Pablo")
            return 0 if est["high_within_cap"] else 3
        if a.dry_run:
            dry_run(out_dir / "dry_run", today)
            print("DRY RUN OK")
            return 0
        A, SR = load_vendor()
        est, prices = check_run_guards(today, est_path, prices_path, remote_tags=remote_lock_tags, A=A)
        if not os.environ.get("GOOGLE_API_KEY") and os.environ.get("GEMINI_API_KEY"):
            os.environ["GOOGLE_API_KEY"] = os.environ["GEMINI_API_KEY"]
        missing = [v for v in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY") if not os.environ.get(v)]
        if missing:
            raise Refused("REFUSED: missing environment variables: " + ", ".join(missing))
        A.warm_imports()
        import anthropic
        rows = BP.build_rows()
        jp = out_dir / f"length_check_journal_{today}.jsonl"
        res = run_check(rows, prices, jp, A, real_senders(A), anthropic.Anthropic(), cap=CAP_USD)
        s = finish(jp, out_dir, today, est, SR=SR, named_fn=SR.v40_named_fn())
        print(res, json.dumps({k: s[k] for k in ("calls_recorded", "spend_usd", "n_stopped_at_limit", "n_stopped_before_brand", "complete", "gate")}))
        return 0 if res == "done" else 4
    except Refused as e:
        print(str(e), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
