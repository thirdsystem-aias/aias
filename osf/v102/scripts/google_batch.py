#!/usr/bin/env python3
"""google_batch.py -- Gemini's questions through Google's batch service, at half the list price. The same file, byte for byte, in every study that uses it.
The question, the settings (vendor defaults, the output limit), the repeats, the raw line and the ledger are those of the live call in the study's
collector (`AQ` below). Only the way to Google differs.

What Google says (aistudio.google.com/docs/batch-api, ai.google.dev/api/batch-api, read December 25, 2026): half the standard price; answers aimed at
within 24 hours; a job that waited or ran for more than 48 hours expires without results; sending the same job twice makes two jobs; every question can
carry `metadata`, which comes back with its answer; results are kept for six weeks. The answers to questions sent
inside the job come in the order of the questions. It doesn't say if a cancelled job hands back what was ready, or what a cancelled or failed job costs.

Rules, fixed before the first call:
1. ONCE. A job gets a name that is used once. The name and its questions are written to the journal, and to the disk, before anything is sent. If the
   program dies or Google's reply is lost, the next step looks the name up in Google's list and takes that job over. If the name isn't there, nothing
   more is sent until a person has looked at Google's page and written down what the job cost (--google-settle). The library's own repeats are off.
   A job of one of our names that shows up later is cancelled, booked at its worst case and never read; the list is read at each start and at the end.
2. MONEY. The worst case of every question of a job is set aside before the job is sent. What can't be priced stays booked at its worst case.
3. LATE. A job that is still open 44 hours after it was sent is cancelled, before Google lets it expire at 48. The answers that Google hands back count.
   The study stops there, and goes on only after --google-settle, with a dated entry.
4. PRICE. Nothing here can ask Google at the full price. A question that finds no answer in batch stays without one.
5. MATCHING. An answer belongs to a question by the key in `metadata`, never by its place. The first answer to a key counts. Others are counted in the
   money and never read. If a job's answers come back without keys, it is left as it is, and the study stops.
6. ORDER. Jobs are cut from the locked order and go one after the other. With `unit`, a job holds whole units (a product with all its versions),
   and if there's no room for a whole one, none is sent.

  python google_batch.py --served MODEL      free: does Google list the model for batch? Asks no question."""
import fcntl
import hashlib
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

LATE_HOURS = 44
GRACE_HOURS = 1            # for a cancelled job to close
POLL = 60                  # seconds
LOOKS = (0, 60, 300, 600)  # seconds before each look for a name in Google's list
REREAD = (60, 300)         # seconds before each further look at a finished job that has fewer answers than questions
LEAVE = 5.0                # USD kept free for the other makers' calls while they run
SMALLEST = 60              # no smaller job than this while others still hold money, unless that is all there is
MAX_JOB = 500
REFUSALS = 3               # times a job may be refused for lack of quota, five minutes apart
WHOLE = ("JOB_STATE_SUCCEEDED", "JOB_STATE_PARTIALLY_SUCCEEDED")
ENDED = WHOLE + ("JOB_STATE_FAILED", "JOB_STATE_CANCELLED", "JOB_STATE_EXPIRED")
PASSING = {4, 8, 10, 13, 14, 408, 429, 500, 502, 503, 504}      # errors of a single question that are tried again (codes of Google's RPC and of HTTP)


def make_client():
    """The library sends each request once: a repeat it made by itself could create a second job."""
    from google import genai
    from google.genai import types
    return genai.Client(api_key=os.environ["GOOGLE_API_KEY"], http_options=types.HttpOptions(timeout=120_000, retry_options=types.HttpRetryOptions(attempts=1)))


def question(AQ, spec, key):
    """One question of a job: the same contents and settings as the live call (a test compares the two)."""
    from google.genai import types
    if spec["system"] or spec["condition"] != "S0":
        raise ValueError("only plain questions without search")
    return types.InlinedRequest(contents=spec["prompt"], metadata={"key": key}, config=types.GenerateContentConfig(max_output_tokens=AQ.CURRENT_MAX_TOKENS))


def read(r):
    """Google's answer -> what the live call of the collector returns (a test compares the two)."""
    try:
        fr = str(r.candidates[0].finish_reason)
    except Exception:
        fr = None
    u = r.usage_metadata
    return {"text": r.text or "", "served_model": getattr(r, "model_version", None), "finish_reason": fr, "tokens_in": getattr(u, "prompt_token_count", None),
            "tokens_out": getattr(u, "candidates_token_count", None), "tokens_thought": getattr(u, "thoughts_token_count", None), "tokens_tool_prompt": getattr(u, "tool_use_prompt_token_count", None),
            "billed_searches": 0, "paused_continued": False, "search": None}


def events(path):
    out = []
    if Path(path).exists():
        for x in Path(path).read_text(encoding="utf-8").splitlines():
            try:
                out.append(json.loads(x))
            except json.JSONDecodeError:      # a line cut off by a crash: its step hadn't begun
                continue
    return out


def deadline(AQ, raw, journals):
    """The collector's end of sending, counted from the first question of all, also when no answer to it is written yet."""
    end = AQ.collection_deadline(raw)
    first = [datetime.fromisoformat(e["utc"]) for j in journals for e in events(j) if e.get("utc")]
    return min([end] + [t + timedelta(hours=AQ.WINDOW_HOURS) for t in first])


def by_maker(claude, google):
    """The runner of the mode `batch`: each maker's own service."""
    def go(specs, ledger, write):
        return {"anthropic": claude, "google": google}[specs[0]["model"]["provider"]](specs, ledger, write)
    return go


def live(send):
    """The runner of the mode `standard`: never Google in a study that asks it in batch."""
    def go(specs, ledger, write):
        if any(s["model"]["provider"] == "google" for s in specs):
            raise RuntimeError("Google at the full price: refused")
        return send(specs, ledger, write)
    return go


class Route:
    def __init__(self, AQ, study, raw, journal, ledger, known, client=None, unit=None, late_hours=LATE_HOURS, poll=POLL, sleep=time.sleep, clock=None, log=print):
        self.AQ, self.study, self.raw, self.journal, self.ledger = AQ, study, Path(raw), Path(journal), ledger
        self.known = {s["call_id"]: s for s in known if s["model"]["provider"] == "google"}
        self._client, self.unit, self.poll, self.sleep, self.log = client, unit, poll, sleep, log
        self.late = timedelta(hours=late_hours)
        self.clock = clock or (lambda: datetime.now(timezone.utc))
        self.tokens, self.sent_one = {}, False
        self.journal.parent.mkdir(parents=True, exist_ok=True)
        self._lock = open(self.journal, "a")
        try:
            fcntl.flock(self._lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            sys.exit("REFUSED: another program holds the journal of Google's jobs")
        for n, j in self.jobs().items():      # money first: what an earlier run left open or couldn't price
            ledger.settle(None, j["booked"])
            if j["state"] in ("sending", "open"):
                self.tokens[n] = self._hold(j["reserve"])

    def close(self):
        self._lock.close()

    @property
    def client(self):
        self._client = self._client or make_client()
        return self._client

    # ---- the journal
    def _note(self, event, name, **k):
        torn = self.journal.stat().st_size and not self.journal.read_bytes().endswith(b"\n")
        with open(self.journal, "a", encoding="utf-8") as f:
            f.write(("\n" if torn else "") + json.dumps({"event": event, "name": name, "utc": self.clock().isoformat(), **k}, ensure_ascii=False) + "\n")
            f.flush()
            os.fsync(f.fileno())

    def jobs(self):
        """name -> its questions and where it stands: sending (nobody knows), open, closed, refused, or held (a person has to settle it)."""
        J = {}
        for e in events(self.journal):
            n, k = e["name"], e["event"]
            if k == "sending":
                J[n] = {"state": "sending", "sent": e["utc"], "requests": e["requests"], "reserve": e["reserve_usd"], "each": e["each_usd"], "job": None, "booked": 0.0, "lines_usd": 0.0, "copies": []}
            elif k == "created":
                J[n].update(state="open", job=e["job"])
            elif k == "refused":
                J[n].update(state="refused")
            elif k == "copy":
                J[n]["booked"] += e["booked_usd"]
                J[n]["copies"].append(e["job"])
            elif k == "recorded":
                J[n].update(state="closed" if e["google_said"] in WHOLE else "held", lines_usd=e["lines_usd"], booked=J[n]["booked"] + e["booked_usd"], why=e["google_said"])
            elif k == "settled":
                J[n].update(state="closed", booked=max(0.0, e["bill_usd"] - J[n]["lines_usd"]))
        return J

    def _hold(self, usd):
        L = self.ledger
        with L.lock:
            L._next += 1
            L.reserved[L._next] = usd
            return L._next

    def _stop(self, why):
        self.ledger.halt("stop", "Google's batch: " + why)
        self.log("STOP, Google's batch: " + why)
        return "stop"

    # ---- before anything is sent
    def ready(self):
        """Takes over a job whose reply was lost; refuses to go on beside one that a person has to settle."""
        for n, j in self.jobs().items():
            if j["state"] == "sending" and not self._find(n, j):
                sys.exit(f"REFUSED: nobody knows if job {n} reached Google. Look at Google's page, then --google-settle {n} USD 'WHO, WHEN' (0 if it isn't there)")
            if j["state"] == "held":
                sys.exit(f"REFUSED: job {n} ended as {j['why']}. Write a dated entry, then --google-settle {n} USD 'WHO, WHEN' with what Google billed for it")
        self.strays()
        return True

    def _copy(self, name, j, b):
        """A second job of one of our names: booked at its worst case, cancelled, never read."""
        self._note("copy", name, job=b.name, booked_usd=j["reserve"])
        self.ledger.settle(None, j["reserve"])
        if not b.state or b.state.name not in ENDED:
            self._cancel(b.name)
        self.log(f"{b.name}: a second job of the name {name}; booked at ${j['reserve']:.2f}, cancelled and never read")

    def strays(self):
        """Jobs of our names that showed up in Google's list after we had stopped looking for them."""
        J = self.jobs()
        if not J:
            return
        try:
            found = [b for b in self.client.batches.list(config={"page_size": 100}) if b.display_name in J]
        except Exception as e:
            self.log(f"Google's list can't be read: {type(e).__name__}; look at Google's page for jobs named {self.study}-")
            return
        for b in found:
            j = J[b.display_name]
            if j["state"] != "sending" and b.name != j["job"] and b.name not in j["copies"]:
                self._copy(b.display_name, j, b)

    def settle(self, name, usd, who):
        """A person's word on a job that Google didn't finish or that nobody can find: what it cost in all. It also allows the study to go on."""
        j, usd = self.jobs().get(name), float(usd)
        if not j or not who.strip() or not 0 <= usd < 1000:
            sys.exit("REFUSED: name of a job, its bill in USD, and WHO, WHEN")
        if j["state"] == "sending" and self._find(name, j):
            sys.exit(f"Job {name} is at Google after all, and is taken over. Start the collection again; there's nothing to settle")
        if j["state"] == "sending" and not self.list_read:
            sys.exit("REFUSED: Google's list can't be read now, so nobody can say that the job isn't there. Try again later")
        if j["state"] not in ("sending", "held"):
            sys.exit(f"REFUSED: job {name} is {j['state']}")
        self._note("settled", name, bill_usd=usd, note=who)
        self.ledger.settle(self.tokens.pop(name, None), self.jobs()[name]["booked"] - j["booked"])
        self.log(f"job {name}: settled at ${usd:.2f} by {who}")

    def _find(self, name, j):
        """Looks for the name in Google's list. The earliest job of that name is ours; copies are cancelled, booked and never read."""
        self.list_read = False
        for wait in LOOKS:
            if wait:
                self.sleep(wait)
            try:
                hits = [b for b in self.client.batches.list(config={"page_size": 100}) if b.display_name == name and b.name not in j["copies"]]
                self.list_read = True
            except Exception as e:
                self.log(f"Google's list can't be read: {type(e).__name__}")
                continue
            if hits:
                hits.sort(key=lambda b: (str(b.create_time), b.name))
                for b in hits[1:]:
                    self._copy(name, j, b)
                self._note("created", name, job=hits[0].name, found_by_name=True)
                return hits[0].name
        return None

    def _cancel(self, job):
        try:
            self.client.batches.cancel(name=job)
        except Exception as e:
            self.log(f"{job}: cancelling failed: {type(e).__name__}")

    # ---- sending
    def _size(self, pending, each):
        """How many of the first questions go into the next job, and the money for them. -> (status, number, token)"""
        L, n = self.ledger, min(len(pending), MAX_JOB)
        others = bool(L.reserved)
        k = int((L.cap - L.committed() - (LEAVE if others or not self.sent_one else 0)) // each)
        if others and not L.halted and k < min(n, SMALLEST):
            return "wait", 0, None
        k = min(n, k) if k > 0 else n
        if not self.unit:
            return L.fit(each, k)
        u = [self.unit(s) for s, _, _ in pending] + [None]
        whole = lambda k: next((i for i in range(k, 0, -1) if u[i] != u[i - 1]), 0)      # noqa: E731
        k = whole(k) or k
        while True:
            st, got, token = L.fit(each, k)
            if st != "ok" or whole(got) == got:
                return st, got, token
            L.settle(token, 0.0)      # the room ends inside a unit: only the whole ones before it
            k = whole(got)
            if not k:
                return ("wait", 0, None) if L.reserved else (self._stop("less room under the limit than one whole unit needs"), 0, None)

    def _send(self, chunk, each, token):
        """-> (name, job) | ("refused", HTTP code) | ("unknown", name)"""
        now = self.clock().isoformat()
        name = f"{self.study}-" + hashlib.sha256(json.dumps([now, os.urandom(8).hex()] + [(s["call_id"], a) for s, a, _ in chunk]).encode()).hexdigest()[:24]
        req = [{"key": f"{name}-{i:04d}-a{a}", "call_id": s["call_id"], "attempt": a, "empty_resends": e, "place": i} for i, (s, a, e) in enumerate(chunk)]
        src = [question(self.AQ, s, r["key"]) for (s, _, _), r in zip(chunk, req)]      # a fault in a question shows before the journal and the job
        self._note("sending", name, requests=req, reserve_usd=each * len(chunk), each_usd=each)
        self.tokens[name] = token
        from google.genai import errors
        try:
            job = self.client.batches.create(model=chunk[0][0]["model"]["model_id"], src=src, config={"display_name": name}).name
            if not job:
                raise ValueError("no name in Google's reply")
            self._note("created", name, job=job)
        except Exception as e:
            if isinstance(e, errors.ClientError) and e.code not in (408, 409):      # Google read the request and refused it: there is no job
                self._note("refused", name, error=f"{type(e).__name__}: {e}"[:500])
                self.ledger.settle(self.tokens.pop(name), 0.0)
                return "refused", e.code
            self.log(f"{name}: no clear reply ({type(e).__name__}); looking for it")      # the job may exist
            job = self._find(name, self.jobs()[name])
        return (name, job) if job else ("unknown", name)

    # ---- waiting and reading
    def _wait(self, job, sent):
        """Until the job ends -> the job, or None if it is still open an hour after it was cancelled."""
        said, end, cancelled = None, datetime.fromisoformat(sent) + self.late, False
        while True:
            try:
                b = self.client.batches.get(name=job)
                s = b.state.name if b.state else None
                if s != said:
                    self.log(f"{job}: {s}")
                    said = s
                if s in ENDED:
                    return b
            except Exception as e:
                self.log(f"{job}: can't be read ({type(e).__name__}); trying again")
            if self.clock() >= end:
                if cancelled:
                    return None
                self.log(f"{job}: LATE, still open {self.late.total_seconds() / 3600:.0f} hours after it was sent; cancelling")
                self._cancel(job)
                cancelled, end = True, self.clock() + timedelta(hours=GRACE_HOURS)
            self.sleep(self.poll)

    def _finish(self, name, write):
        """Waits for a job and writes its lines. -> ("ok" | "stop", questions to ask again)"""
        AQ, j = self.AQ, self.jobs()[name]
        b = self._wait(j["job"], j["sent"])
        if b is None:
            return self._stop(f"job {name} is late and didn't close when cancelled; the next start reads it"), []
        state, whole, each = b.state.name, b.state.name in WHOLE, j["each"]
        for wait in REREAD if whole else ():      # done, but not all answers there yet: look again before anything is asked twice
            if b.dest and (b.dest.file_name or len(b.dest.inlined_responses or []) >= len(j["requests"])):
                break
            self.sleep(wait)
            try:
                b = self.client.batches.get(name=j["job"])
            except Exception as e:
                self.log(f"{j['job']}: can't be read ({type(e).__name__})")
        got, booked, keys = {}, 0.0, {r["key"] for r in j["requests"]}
        lines = (b.dest.inlined_responses if b.dest else None) or []
        if (b.dest and b.dest.file_name) or (lines and not any((x.metadata or {}).get("key") for x in lines)):
            return self._stop(f"job {name} is done, and its answers don't carry our keys; nothing was written, and Google keeps them for six weeks"), []
        for x in lines:
            k = (x.metadata or {}).get("key")
            if k in keys and k not in got:
                got[k] = x
            elif x.response:      # an answer that nobody asked for, or a second one: paid, never read
                out = read(x.response)
                booked += each if out["tokens_in"] is None else AQ.BG.record_cost({"model_requested": self.known[j["requests"][0]["call_id"]]["model"]["model_id"], "started_utc": j["sent"], "usage_parts": [AQ._part(out, "batch", "S0")]})
        old = {r.get("custom_id"): r for r in events(self.raw) if r.get("batch_id") == j["job"]}      # written before a crash
        stamp = (j["sent"], b.end_time.isoformat() if b.end_time else self.clock().isoformat())
        retry, spent, missing, wrong = [], 0.0, [], 0
        for r in j["requests"]:
            s, att, ne, x = self.known[r["call_id"]], r["attempt"], r["empty_resends"], got.get(r["key"])
            more = {"batch_id": j["job"], "custom_id": r["key"], "batch_place": r["place"], "job_state": state}
            if x is not None and x.response:
                out = read(x.response)
                rec = AQ._record(s, out, "ok" if out["text"].strip() else "empty", None, att, ne > 0, *stamp, [AQ._part(out, "batch", "S0")], {**more, "response_id": x.response.response_id})
                booked += each if out["tokens_in"] is None else 0.0
            elif whole:
                code, why = (x.error.code, f"{x.error.code}: {x.error.message}") if x is not None and x.error else (13, "no answer came back for this question")
                rec = AQ._record(s, None, "error", f"batch: {why}"[:500], att, ne > 0, *stamp, [], {**more, "error_code": code})
                booked += each if x is None else 0.0
            else:      # a late or failed job: the question counts as not asked, and the journal says so
                missing.append(r["call_id"])
                booked += each
                continue
            if r["key"] not in old:
                write(rec)
                spent += rec["cost_usd"]
            if rec["status"] == "empty" and ne < AQ.EMPTY_RESENDS:
                retry.append((s, att + 1, ne + 1))
            elif rec["status"] == "error" and rec["error_code"] in PASSING and att < AQ.MAX_ATTEMPTS:
                retry.append((s, att + 1, ne))
            wrong = 0 if rec["status"] != "ok" or AQ.served_ok(rec) else wrong + 1
            if wrong == 5:
                self._stop("five served IDs in a row are not the requested model")
        usd = spent + sum(AQ.BG.record_cost(r) for r in old.values())
        self._note("recorded", name, google_said=state, answers=len(got), lines_usd=usd, booked_usd=booked, not_answered=missing, ended=str(b.end_time))
        self.ledger.settle(self.tokens.pop(name, None), spent + booked)
        self.log(f"{name}: {state}; {len(got)} of {len(keys)} came back; ${usd:.2f}" + (f", and ${booked:.2f} booked for what has no price" if booked else ""))
        if not whole:
            return self._stop(f"job {name} ended as {state}; {len(missing)} questions have no answer"), []
        return ("stop" if self.ledger.halted == "stop" else "ok"), retry

    def finish_open(self, write):
        """Every job that an earlier run left open. -> (status, call_ids of its questions, questions to ask again)"""
        ids, again = set(), []
        for n, j in self.jobs().items():
            if j["state"] == "open":
                self.log(f"taking over job {n}, sent {j['sent']}")
                st, retry = self._finish(n, write)
                if st != "ok":
                    return st, ids, again
                ids |= {r["call_id"] for r in j["requests"]}
                again += retry
        return "ok", ids, again

    def run(self, specs, ledger, write):
        """The study's runner for Google. -> 'done' | 'pause' | 'stop'"""
        st, had, again = self.finish_open(write)
        if st != "ok":
            return st
        want = {s["call_id"] for s in specs}
        pending = [q for q in again if q[0]["call_id"] in want] + [(s, 1, 0) for s in specs if s["call_id"] not in had]
        self.sent_one, refused = False, 0
        while pending:
            if self.AQ.past_deadline(ledger):
                return "stop"
            each = self.AQ.BG.worst_case(pending[0][0]["model"]["model_id"], "S0", "batch")
            st, k, token = self._size(pending, each)
            if st == "wait":
                self.sleep(5)
                continue
            if st != "ok":
                return st
            a, b = self._send(pending[:k], each, token)
            if a == "refused":
                refused += 1
                if b != 429 or refused >= REFUSALS:
                    return self._stop(f"Google refused a job (HTTP {b}); nothing was asked")
                self.sleep(300)
                continue
            if a == "unknown":
                return self._stop(f"nobody knows if job {b} reached Google; look at Google's page before the next start")
            self.sent_one, refused = True, 0
            st, retry = self._finish(a, write)
            if st != "ok":
                return st
            pending = retry + pending[k:]
        self.strays()
        return "done"


def served(model, client=None):
    client = client or make_client()      # under a name: a client that nobody holds closes itself before it sends
    m = client.models.get(model=model)
    ok = "batchGenerateContent" in (m.supported_actions or [])
    print(f"{m.name}: " + ("OK, listed for batch" if ok else "STOP: not listed for batch; it lists " + ", ".join(m.supported_actions or ["nothing"])))
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "--served":
        sys.exit(__doc__)
    os.environ.setdefault("GOOGLE_API_KEY", os.environ.get("GEMINI_API_KEY", ""))
    sys.exit(served(sys.argv[2]))
