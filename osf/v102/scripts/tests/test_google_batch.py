#!/usr/bin/env python3
"""Tests of google_batch.py inside this study, against a made-up Google behind the real library. Every socket is blocked, no key is read, and the
made-up Google fails any question sent at the full price. The same file in every study that uses the route."""
import contextlib
import importlib
import inspect
import io
import json
import random
import re
import socket
import sys
import tempfile
import threading
import unittest
import unittest.mock
import warnings
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent.parent))


def _blocked(*a, **k):
    raise AssertionError("network blocked in tests")


socket.socket.connect = _blocked
socket.create_connection = _blocked
warnings.simplefilter("ignore")

import httpx                          # noqa: E402
from google import genai              # noqa: E402
from google.genai import types        # noqa: E402
import google_batch as GB             # noqa: E402

V = next(HERE.parent.parent.glob("config_v*.py")).stem.split("_", 1)[1]
K, AC, BG = (importlib.import_module(f"{n}_{V}") for n in ("config", "acquire", "budget"))
AQ = AC.AQ
quiet = lambda *_: None               # noqa: E731
SPECS = [s for st in AC.GOOGLE_STAGES for s in AC.questions(st) if s["model"]["provider"] == "google"]
EACH = BG.worst_case("gemini-4-carbon", "S0", "batch")


class Crash(BaseException):
    """The program dies here."""


class Clock:
    def __init__(self):
        self.t = datetime(2027, 1, 5, 15, 0, tzinfo=timezone.utc)

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += timedelta(seconds=s)


def answer(text="Vans", think=400, model="gemini-4-carbon", usage=True, reason="STOP"):
    r = {"candidates": [{"content": {"role": "model", "parts": [{"text": text}]}, "finishReason": reason, "index": 0}], "modelVersion": model, "responseId": "r"}
    return {**r, "usageMetadata": {"promptTokenCount": 50, "candidatesTokenCount": 5, "thoughtsTokenCount": think, "totalTokenCount": 55 + think}} if usage else r


class Google:
    """Jobs, a list in pages, late replies and faults. `say(key, call)` gives an answer, {"error": ...}, or None for a hole."""

    def __init__(self, clock, say=lambda key, n: answer(), hours=2.0, create=(), mix=True, copies=0, strangers=0, keys=True, ends="BATCH_STATE_SUCCEEDED", stuck=False, list_after=0, get=()):
        self.clock, self.say, self.hours, self.create, self.mix = clock, say, hours, list(create), mix
        self.copies, self.strangers, self.keys, self.ends, self.stuck, self.list_after, self.get = copies, strangers, keys, ends, stuck, list_after, list(get)
        self.J, self.made, self.watch, self.lists = {}, [], None, 0

    def client(self):
        return genai.Client(api_key="none", http_options=types.HttpOptions(retry_options=types.HttpRetryOptions(attempts=1), httpx_client=httpx.Client(transport=httpx.MockTransport(self.handle))))

    def handle(self, q):
        p = q.url.path
        if p.endswith(":generateContent"):
            raise AssertionError("a question at the full price")
        if p.endswith(":batchGenerateContent"):
            return self.new(json.loads(q.content)["batch"])
        if p.endswith(":cancel"):
            j = self.J[p.split("/")[-1].split(":")[0]]
            if not self.stuck:
                j["cancelled"] = True
            return httpx.Response(200, json={})
        if p.endswith("/batches"):
            self.lists += 1
            js = [j for j in self.J.values() if self.lists > self.list_after]
            i = int(q.url.params.get("pageToken") or 0)
            return httpx.Response(200, json={"operations": [self.show(j, False) for j in js[i:i + 2]], **({"nextPageToken": str(i + 2)} if i + 2 < len(js) else {})})
        f = self.get.pop(0) if self.get else None
        if f:
            raise f
        return httpx.Response(200, json=self.show(self.J[p.split("/")[-1]], True))

    def new(self, b):
        do = self.create.pop(0) if self.create else "ok"
        if isinstance(do, int) and do < 500:
            return httpx.Response(do, json={"error": {"code": do, "message": "no", "status": "X"}})
        if do == "lost before":
            raise httpx.ConnectError("no road")
        if do == "crash before":
            raise Crash
        if self.watch:
            self.watch(len(b["inputConfig"]["requests"]["requests"]))
        for _ in range(2 if do == "twice" else 1):
            n = f"b{len(self.J):03d}"
            self.J[n] = {"id": n, "name": b["displayName"], "at": self.clock(), "cancelled": False, "q": b["inputConfig"]["requests"]["requests"], "out": None}
        self.made += [r["metadata"]["key"] for r in b["inputConfig"]["requests"]["requests"]]
        if do == "lost after":
            raise httpx.ReadTimeout("no reply")
        if do == "crash after":
            raise Crash
        if do in (503, "twice"):
            return httpx.Response(503, json={"error": {"code": 503, "message": "busy", "status": "UNAVAILABLE"}})
        return httpx.Response(200, json=self.show(self.J[n], False))

    def results(self, j):
        if j["out"] is None:
            out = []
            for i, r in enumerate(j["q"]):
                k = r["metadata"]["key"]
                x = self.say(k, i)
                if x is None or (j["cancelled"] and i % 2):
                    continue
                m = {"metadata": {"key": k}} if self.keys else {}
                out += [{**m, **({"error": x["error"]} if "error" in x else {"response": x})}]
            out += [{**o, "response": answer("SECOND")} for o in out[:self.copies] if "response" in o] + [{"metadata": {"key": f"other-{i}"}, "response": answer("STRANGER")} for i in range(self.strangers)]
            if self.mix and not self.copies:
                random.Random(5).shuffle(out)
            j["out"] = out
        return j["out"]

    def show(self, j, full):
        done = self.clock() - j["at"] >= timedelta(hours=self.hours)
        s = "BATCH_STATE_CANCELLED" if j["cancelled"] else self.ends if done else "BATCH_STATE_RUNNING"
        m = {"displayName": j["name"], "state": s, "createTime": j["at"].isoformat().replace("+00:00", "Z"), "model": "models/gemini-4-carbon"}
        if full and (s in ("BATCH_STATE_SUCCEEDED", "BATCH_STATE_CANCELLED")):
            m.update(endTime=self.clock().isoformat().replace("+00:00", "Z"), output={"inlinedResponses": {"inlinedResponses": self.results(j)}})
        return {"name": f"batches/{j['id']}", "metadata": m, "done": s != "BATCH_STATE_RUNNING"}


def ledger(d, raw):
    extra = [d / "other.jsonl"] if "other_path" in inspect.signature(BG.Ledger.__init__).parameters else []
    more = {"reading": False} if extra else {}
    k = {"writing": d / "none.jsonl"} if "writing" in inspect.signature(BG.Ledger.__init__).parameters else {}
    return BG.Ledger(raw, *extra, d / "state.json", **more, **k)


class Run:
    """One start of the program. The files stay in `d`, so the next Run goes on from them."""

    def __init__(self, d, google, clock, **k):
        self.d, self.g, self.clock, self.raw = Path(d), google, clock, Path(d) / "raw.jsonl"
        self.led = ledger(self.d, self.raw)
        self.write = AC.writer(self.raw, quiet) if hasattr(AC, "writer") else AQ.make_writer(self.raw, quiet)
        self.route = AC.google_route(self.led, self.raw, self.d / "jobs.jsonl", client=google.client(), sleep=clock.sleep, clock=clock, log=quiet, **k)
        google.watch = lambda n: unittest.TestCase().assertGreaterEqual(self.led.committed() + 1e-9, self.led.spent() + n * EACH)      # the money is set aside before the job is there

    def go(self, specs):
        try:
            self.route.ready()
            done = set(AC.good(self.raw))
            return self.route.run([s for s in specs if s["call_id"] not in done], self.led, self.write)
        finally:
            self.route.close()

    def rows(self):
        return [json.loads(x) for x in self.raw.read_text().splitlines()] if self.raw.exists() else []


class Case(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.d, self.clock = Path(t.name), Clock()
        p = unittest.mock.patch.object(AQ, "DEADLINE", None)
        p.start()
        self.addCleanup(p.stop)

    def once(self, google, rows, specs):
        """Every question has one answer, every attempt was sent once, and the file holds each line once."""
        ok = [r["call_id"] for r in rows if r["status"] == "ok"]
        self.assertEqual(sorted(ok), sorted(s["call_id"] for s in specs))
        self.assertEqual(len(google.made), len(set(google.made)))
        ids = [(r["batch_id"], r["custom_id"]) for r in rows]
        self.assertEqual(len(ids), len(set(ids)))


class SameAsLive(Case):
    def test_question_and_answer(self):
        """The live call of the locked collector and the batch: same contents, same settings; the same answer is read the same way."""
        sent, says = [], [answer("Vans"), answer("Va", reason="MAX_TOKENS"), answer(""), {"promptFeedback": {"blockReason": "OTHER"}, "modelVersion": "gemini-4-carbon"}, answer("x", usage=False)]
        for say in says:
            def handle(q):
                sent.append(json.loads(q.content))
                return httpx.Response(200, json=say)
            c = genai.Client(api_key="none", http_options=types.HttpOptions(httpx_client=httpx.Client(transport=httpx.MockTransport(handle))))
            with unittest.mock.patch.object(genai, "Client", return_value=c), unittest.mock.patch.dict("os.environ", {"GOOGLE_API_KEY": "none"}):
                now = AQ.call_google_current("gemini-4-carbon", SPECS[0]["prompt"], False)
            g = Google(self.clock, say=lambda k, n: say)
            c = g.client()
            c.batches.create(model="gemini-4-carbon", src=[GB.question(AQ, SPECS[0], "k")], config={"display_name": "n"})
            self.clock.sleep(99999)
            self.assertEqual(GB.read(c.batches.get(name="batches/b000").dest.inlined_responses[0].response), now)
            self.assertEqual({k: x for k, x in g.J["b000"]["q"][0]["request"].items() if k != "model"}, sent[-1])
            self.assertEqual(sent[-1]["generationConfig"], {"maxOutputTokens": 16384})

    def test_no_way_to_the_full_price(self):
        src = (HERE.parent.parent / "google_batch.py").read_text()
        self.assertFalse(re.search(r"generate_content|send_call|run_sync|\"standard\"|flex", src))
        self.assertTrue(all(s["model"]["mode"] == "batch" for s in SPECS))
        with self.assertRaises(RuntimeError):
            GB.live(lambda *a: "done")(SPECS[:1], None, None)
        self.assertAlmostEqual(BG.prices("gemini-4-carbon", "batch")[0] * 2, BG.prices("gemini-4-carbon", "standard")[0])
        self.assertAlmostEqual(BG.prices("gemini-4-carbon", "batch")[1] * 2, BG.prices("gemini-4-carbon", "standard")[1])

    def test_the_library_sends_once(self):
        with unittest.mock.patch.dict("os.environ", {"GOOGLE_API_KEY": "none"}):
            c = GB.make_client()
        n = []

        def handle(q):
            n.append(1)
            return httpx.Response(503, json={"error": {"code": 503, "message": "x", "status": "UNAVAILABLE"}})
        c._api_client._httpx_client = httpx.Client(transport=httpx.MockTransport(handle))
        with self.assertRaises(Exception):
            c.batches.create(model="gemini-4-carbon", src=[GB.question(AQ, SPECS[0], "k")], config={"display_name": "n"})
        self.assertEqual(len(n), 1)

    def test_model_listed_for_batch(self):
        for acts, code in ((["generateContent", "batchGenerateContent"], 0), (["generateContent"], 1), ([], 1)):
            c = genai.Client(api_key="none", http_options=types.HttpOptions(httpx_client=httpx.Client(transport=httpx.MockTransport(lambda q: httpx.Response(200, json={"name": "models/m", "supportedGenerationMethods": acts})))))
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(GB.served("m", c), code)

    def test_the_model_check_with_a_client_of_its_own(self):
        """As on the day: no client is handed in, and the library's own one must not be closed before the request goes out."""
        real, sent = GB.make_client, []

        def handle(q):
            sent.append(str(q.url))
            return httpx.Response(200, json={"name": "models/m", "supportedGenerationMethods": ["batchGenerateContent"]})

        def fresh():
            c = real()
            c._api_client._httpx_client = httpx.Client(transport=httpx.MockTransport(handle))
            return c
        with unittest.mock.patch.dict("os.environ", {"GOOGLE_API_KEY": "none"}), unittest.mock.patch.object(GB, "make_client", fresh), contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(GB.served("m"), 0)
        self.assertEqual(len(sent), 1)
        self.assertIn("OK, listed for batch", out.getvalue())


class Whole(Case):
    def test_all_questions(self):
        g = Google(self.clock)
        r = Run(self.d, g, self.clock)
        self.assertEqual(r.go(SPECS), "done")
        rows = r.rows()
        self.once(g, rows, SPECS)
        self.assertEqual([x["call_id"] for x in rows], [s["call_id"] for s in SPECS])      # the locked order, although the answers came back mixed
        for x in rows[:3]:
            self.assertEqual((x["served_model"], x["finish_reason"], x["mode"], x["usage_parts"][0]["mode"], x["job_state"]), ("gemini-4-carbon", "FinishReason.STOP", "batch", "batch", "JOB_STATE_SUCCEEDED"))
            self.assertAlmostEqual(x["cost_usd"], (50 * 2 + 405 * 10) / 1e6)
            self.assertTrue(x["batch_id"] and x["custom_id"] and AQ.served_ok(x))
        self.assertAlmostEqual(r.led.actual, sum(x["cost_usd"] for x in rows))
        self.assertEqual(r.led.reserved, {})
        again = Run(self.d, g, self.clock)
        self.assertAlmostEqual(again.led.actual, r.led.actual)
        self.assertEqual((again.go(SPECS), len(g.J)), ("done", len({x["batch_id"] for x in rows})))      # nothing is sent twice
        if AC.GOOGLE_UNIT:
            jobs = {}
            for s, x in zip(SPECS, rows):
                jobs.setdefault(AC.GOOGLE_UNIT(s), set()).add(x["batch_id"])
            self.assertTrue(all(len(v) == 1 for v in jobs.values()))      # all versions of a unit went in one job
        if "-v" in sys.argv:
            print(f"\n{K.PREREG_TAG}: {len(SPECS)} questions, jobs of {[len(j['q']) for j in g.J.values()]}")

    def test_beside_the_other_makers(self):
        """The study's own loop: GPT live, Claude and Google in batch, one ledger."""
        g, by = Google(self.clock, hours=0), []
        r = Run(self.d, g, self.clock)
        r.route.poll, lock = 0, threading.Lock()

        def other(specs, led, write):
            for s in specs:
                while True:
                    st, t = led.reserve(BG.worst_case(s["model"]["model_id"], "S0", s["model"]["mode"]))
                    if st != "wait":
                        break
                if st != "ok":
                    return st
                out = {"text": "Vans", "served_model": s["model"]["model_id"], "finish_reason": "stop", "tokens_in": 50, "tokens_out": 90, "tokens_thought": 0}
                rec = AQ._record(s, out, "ok", None, 1, False, AQ._now(), AQ._now(), [AQ._part(out, s["model"]["mode"], "S0")])
                write(rec)
                led.settle(t, rec["cost_usd"])
                with lock:
                    by.append(s["model"]["provider"])
            return "done"
        for st in AC.GOOGLE_STAGES:
            self.assertEqual(AC.run(AC.questions(st), r.led, r.raw, {"batch": GB.by_maker(other, r.route.run), "standard": GB.live(other)}, log=quiet), "done")
        self.assertEqual({s["call_id"] for st in AC.GOOGLE_STAGES for s in AC.questions(st)}, set(AC.good(r.raw)))
        self.assertEqual(set(by), {"anthropic", "openai"})
        r.route.close()


class Lost(Case):
    N = SPECS[:30]

    def test_reply_lost_but_the_job_is_there(self):
        for fault in ("lost after", 503):
            with self.subTest(fault), tempfile.TemporaryDirectory() as d:
                g = Google(self.clock, create=[fault], list_after=2)      # and the list is slow to show it
                g.lists = 0
                r = Run(d, g, self.clock)
                self.assertEqual((r.go(self.N), len(g.J)), ("done", 1))
                self.once(g, r.rows(), self.N)

    def test_two_jobs_of_one_name(self):
        g = Google(self.clock, create=["twice"])
        r = Run(self.d, g, self.clock)
        self.assertEqual(r.go(self.N), "done")
        self.once(g, r.rows(), self.N)
        self.assertEqual([j["cancelled"] for j in g.J.values()], [False, True])      # the first counts
        self.assertGreater(r.led.actual, 30 * EACH)      # the copy stays booked at its worst case
        self.assertAlmostEqual(Run(self.d, g, self.clock).led.actual, r.led.actual)

    def test_nobody_knows(self):
        """No reply and no job in the list: nothing more is sent until a person has settled it."""
        g = Google(self.clock, create=["lost before"])
        r = Run(self.d, g, self.clock)
        self.assertEqual((r.go(self.N), len(g.J)), ("stop", 0))
        self.assertGreaterEqual(r.led.committed(), 30 * EACH)
        r = Run(self.d, g, self.clock)
        with self.assertRaises(SystemExit):
            r.go(self.N)
        self.assertEqual(len(g.J), 0)
        r = Run(self.d, g, self.clock)
        name = next(iter(r.route.jobs()))
        with self.assertRaises(SystemExit):
            r.route.settle(name, 0, " ")
        r.route.settle(name, 0, "a test, today")
        r.route.close()
        self.assertEqual(r.led.committed(), 0)
        r = Run(self.d, g, self.clock)
        self.assertEqual(r.go(self.N), "done")
        self.once(g, r.rows(), self.N)

    def test_settling_finds_a_job_after_all(self):
        g = Google(self.clock, create=["lost after"], list_after=10 ** 6)
        self.assertEqual(Run(self.d, g, self.clock).go(self.N), "stop")
        g.list_after = 0
        r = Run(self.d, g, self.clock)
        with self.assertRaises(SystemExit):
            r.route.settle(next(iter(r.route.jobs())), 0, "a test, today")
        r.route.close()
        r = Run(self.d, g, self.clock)
        self.assertEqual((r.go(self.N), len(g.J)), ("done", 1))
        self.once(g, r.rows(), self.N)

    def test_crash_while_sending(self):
        g = Google(self.clock, create=["crash after"])
        with self.assertRaises(Crash):
            Run(self.d, g, self.clock).go(self.N)
        r = Run(self.d, g, self.clock)
        self.assertGreaterEqual(r.led.committed(), 30 * EACH)      # money of the open job, before anything else is sent
        self.assertEqual((r.go(self.N), len(g.J)), ("done", 1))
        self.once(g, r.rows(), self.N)
        self.assertEqual(r.led.reserved, {})

    def test_crash_at_every_line(self):
        """The program dies after line k, or while it waits, or before the journal says that the job is written."""
        for k in (0, 1, 7, 29, "wait", "journal"):
            with self.subTest(k), tempfile.TemporaryDirectory() as d:
                g = Google(self.clock, say=lambda key, n: answer(" ") if n == 3 and key.endswith("a1") else {"error": {"code": 14, "message": "busy"}} if n == 5 and key.endswith("a1") else answer(), get=[Crash()] if k == "wait" else [], mix=False)
                r = Run(d, g, self.clock)
                w, n = r.write, []

                def write(rec):
                    if len(n) == k:
                        raise Crash
                    n.append(1)
                    w(rec)
                r.write = write
                note = r.route._note
                if k == "journal":
                    r.route._note = lambda e, *a, **q: (_ for _ in ()).throw(Crash()) if e == "recorded" else note(e, *a, **q)
                with self.assertRaises(Crash):
                    r.go(self.N)
                r = Run(d, g, self.clock)
                self.assertEqual(r.go(self.N), "done")
                self.once(g, r.rows(), self.N)
                self.assertEqual((len(r.rows()), len(g.J)), (32, 2))      # one empty answer and one fault, asked again once
                self.assertAlmostEqual(r.led.actual, sum(x["cost_usd"] for x in r.rows()))

    def test_a_job_that_shows_up_after_it_was_settled(self):
        """Google's list didn't show it, a person settled it at 0, and the questions went out again. The old job is billed all the same: booked, cancelled, never read."""
        g = Google(self.clock, create=["lost after"], list_after=10 ** 6)
        self.assertEqual(Run(self.d, g, self.clock).go(self.N), "stop")
        r = Run(self.d, g, self.clock)
        r.route.settle(next(iter(r.route.jobs())), 0, "a test, today")
        r.route.close()
        r = Run(self.d, g, self.clock)
        self.assertEqual((r.go(self.N), len(g.J)), ("done", 2))      # still hidden
        g.list_after = 0
        r = Run(self.d, g, self.clock)
        self.assertEqual((r.go(self.N), len(g.J)), ("done", 2))
        self.once(g, r.rows(), self.N)
        self.assertGreater(r.led.actual, 30 * EACH)
        self.assertEqual([e["job"] for e in GB.events(self.d / "jobs.jsonl") if e["event"] == "copy"], ["batches/b000"])
        again = Run(self.d, g, self.clock)
        self.assertEqual(again.go(self.N), "done")
        self.assertAlmostEqual(again.led.actual, r.led.actual)      # booked once

    def test_not_settled_while_the_list_is_closed(self):
        g = Google(self.clock, create=["lost after"], list_after=10 ** 6)
        self.assertEqual(Run(self.d, g, self.clock).go(self.N), "stop")
        r = Run(self.d, g, self.clock)
        with unittest.mock.patch.object(type(r.route.client.batches), "list", side_effect=httpx.ConnectError("x")), self.assertRaises(SystemExit) as e:
            r.route.settle(next(iter(r.route.jobs())), 0, "a test, today")
        self.assertIn("can't be read", str(e.exception))
        r.route.close()

    def test_crash_between_a_copy_and_its_original(self):
        g = Google(self.clock, create=["twice"])
        r = Run(self.d, g, self.clock)
        note = r.route._note
        r.route._note = lambda e, *a, **q: (_ for _ in ()).throw(Crash()) if e == "created" else note(e, *a, **q)
        with self.assertRaises(Crash):
            r.go(self.N)
        r = Run(self.d, g, self.clock)
        self.assertEqual(r.go(self.N), "done")
        self.once(g, r.rows(), self.N)
        self.assertAlmostEqual(r.led.actual, 30 * EACH + sum(x["cost_usd"] for x in r.rows()))      # the copy is booked once

    def test_a_torn_line_in_the_journal(self):
        g = Google(self.clock)
        (self.d / "jobs.jsonl").write_text('{"event": "sending", "name": "v0-x", "requ')
        r = Run(self.d, g, self.clock)
        self.assertEqual(r.go(self.N), "done")
        self.assertEqual(Run(self.d, g, self.clock).go(self.N), "done")
        self.assertEqual(len(g.J), 1)

    def test_two_programs(self):
        g = Google(self.clock)
        r = Run(self.d, g, self.clock)
        with self.assertRaises(SystemExit):
            Run(self.d, g, self.clock)
        r.route.close()


class Faults(Case):
    N = SPECS[:40]

    def test_no_unit_is_cut(self):
        """At any room under the limit, and beside others who take money at the same moment, a job ends where a unit ends."""
        from types import SimpleNamespace
        pend = [(SimpleNamespace(u=i // 24), 1, 0) for i in range(24 * 6)]
        for room in range(1, 150, 7):
            for grab in (0, 2, 9):
                with self.subTest(room=room, grab=grab), tempfile.TemporaryDirectory() as d:
                    r = Run(d, Google(self.clock), self.clock)
                    r.route.unit, r.led.cap, r.route.sent_one, r.led.pause_at = (lambda s: s.u), (room + .5) * EACH, True, 1e9
                    fit = r.led.fit

                    def busy(each, n):
                        if grab:
                            r.led.reserved["other"] = grab * EACH
                        return fit(each, n)
                    r.led.fit = busy
                    st, k, token = r.route._size(pend, EACH)
                    self.assertTrue(st in ("wait", "stop") if room - grab < 24 else st == "ok" and k % 24 == 0 and k, (st, k))
                    self.assertEqual({t for t in r.led.reserved if t != "other"}, {token} - {None})
                    r.route.close()

    def test_answers_that_come_a_little_later(self):
        """Google says done and shows half of the answers; the others are there minutes later. Nothing is asked twice."""
        g = Google(self.clock)
        full, looks = g.results, []

        def half(j):
            looks.append(1)
            return full(j)[:len(j["q"]) // 2] if len(looks) < 3 else full(j)
        g.results = half
        r = Run(self.d, g, self.clock)
        self.assertEqual((r.go(self.N), len(g.J)), ("done", 1))
        self.once(g, r.rows(), self.N)

    def test_slow_but_in_time(self):
        """A job of 40 hours isn't thrown away: Google lets it run for 48."""
        g = Google(self.clock, hours=40)
        r = Run(self.d, g, self.clock)
        self.assertEqual((r.go(self.N), [j["cancelled"] for j in g.J.values()]), ("done", [False]))
        self.once(g, r.rows(), self.N)

    def test_late(self):
        g = Google(self.clock, hours=1000)
        r, t = Run(self.d, g, self.clock), self.clock()
        self.assertEqual(r.go(self.N), "stop")
        self.assertIn("CANCELLED", r.led.halt_reason)
        self.assertTrue(timedelta(hours=44) <= self.clock() - t < timedelta(hours=44.1))
        self.assertEqual((len(r.rows()), len(g.J)), (20, 1))      # what Google handed back counts; the others aren't in the file
        self.assertEqual({x["call_id"] for x in r.rows()} & set(GB.events(self.d / "jobs.jsonl")[-1]["not_answered"]), set())
        self.assertAlmostEqual(r.led.actual, sum(x["cost_usd"] for x in r.rows()) + 20 * EACH)
        r = Run(self.d, g, self.clock)
        self.assertAlmostEqual(r.led.actual, sum(x["cost_usd"] for x in r.rows()) + 20 * EACH)
        with self.assertRaises(SystemExit):
            r.go(self.N)
        r = Run(self.d, g, self.clock)
        r.route.settle(next(iter(r.route.jobs())), 0.25, "a test, today")
        r.route.close()
        g.hours = 1
        r = Run(self.d, g, self.clock)
        self.assertAlmostEqual(r.led.actual, 0.25)
        self.assertEqual(r.go(self.N), "done")
        self.once(g, r.rows(), self.N)

    def test_late_and_stuck(self):
        g = Google(self.clock, hours=47, stuck=True)
        r = Run(self.d, g, self.clock)
        self.assertEqual((r.go(self.N), r.rows()), ("stop", []))
        self.clock.sleep(6 * 3600)
        r = Run(self.d, g, self.clock)      # it finished later
        self.assertEqual((r.go(self.N), len(g.J)), ("done", 1))
        self.once(g, r.rows(), self.N)

    def test_failed_and_expired(self):
        for ends in ("BATCH_STATE_FAILED", "BATCH_STATE_EXPIRED"):
            with self.subTest(ends), tempfile.TemporaryDirectory() as d:
                g = Google(self.clock, ends=ends)
                r = Run(d, g, self.clock)
                self.assertEqual((r.go(self.N), len(g.J), r.rows()), ("stop", 1, []))
                self.assertAlmostEqual(r.led.actual, 40 * EACH)
                with self.assertRaises(SystemExit):
                    Run(d, g, self.clock).go(self.N)

    def test_holes_copies_strangers_and_errors(self):
        def say(key, n):
            first = key.endswith("a1")
            return None if n == 1 and first else {"error": {"code": 14, "message": "busy"}} if n == 2 and first else {"error": {"code": 3, "message": "bad"}} if n == 4 and first else answer(" ") if n == 6 and first else answer(usage=n != 9)
        g = Google(self.clock, say=say, copies=3, strangers=2)
        r = Run(self.d, g, self.clock)
        self.assertEqual((r.go(self.N), len(g.J)), ("done", 2))
        rows = r.rows()
        self.assertEqual(sorted(x["call_id"] for x in rows if x["status"] == "ok"), sorted(s["call_id"] for i, s in enumerate(self.N) if i != 4))      # a refused question isn't asked again
        self.assertNotIn("SECOND", {x["text"] for x in rows})
        self.assertNotIn("STRANGER", {x["text"] for x in rows})
        self.assertEqual({(x["call_id"], x["attempts"]) for x in rows if x["attempts"] == 2}, {(self.N[i]["call_id"], 2) for i in (1, 2, 6)})
        self.assertGreater(r.led.actual, sum(x["cost_usd"] for x in rows) + 2 * EACH)      # the hole and the answer without a price are booked
        self.assertAlmostEqual(Run(self.d, g, self.clock).led.actual, r.led.actual)

    def test_attempts_end(self):
        g = Google(self.clock, say=lambda k, n: {"error": {"code": 8, "message": "busy"}} if n == 0 else answer(" ") if n == 1 else answer(), mix=False)
        r = Run(self.d, g, self.clock)
        self.assertEqual(r.go(self.N[:2]), "done")
        self.assertEqual([x["status"] for x in r.rows()], ["error", "empty", "error", "empty", "error"])      # three attempts after faults, one repeat of an empty answer

    def test_a_job_that_comes_back_empty(self):
        """Found by chance faults: a job of one question whose answer is missing. It is asked again, and the hole is booked."""
        for n in (1, 7):
            with self.subTest(n), tempfile.TemporaryDirectory() as d:
                g = Google(self.clock, say=lambda k, i: None if k.endswith("a1") else answer())
                r = Run(d, g, self.clock)
                self.assertEqual((r.go(self.N[:n]), len(g.J)), ("done", 2))
                self.once(g, r.rows(), self.N[:n])
                self.assertGreater(r.led.actual, n * EACH)

    def test_no_keys(self):
        """If Google didn't send the keys back, an answer can't be matched. Nothing is guessed, nothing is lost."""
        g = Google(self.clock, keys=False)
        r = Run(self.d, g, self.clock)
        self.assertEqual((r.go(self.N), r.rows()), ("stop", []))
        g.keys, g.J["b000"]["out"] = True, None
        r = Run(self.d, g, self.clock)
        self.assertEqual((r.go(self.N), len(g.J)), ("done", 1))
        self.once(g, r.rows(), self.N)

    def test_another_model(self):
        r = Run(self.d, Google(self.clock, say=lambda k, n: answer(model="gemini-5-x")), self.clock)
        self.assertEqual(r.go(self.N), "stop")
        self.assertIn("not the requested model", r.led.halt_reason)
        self.assertEqual(len(r.rows()), 40)

    def test_refused_jobs(self):
        for faults, want, jobs in (([400], "stop", 0), ([429, 429], "done", 1), ([429] * 3, "stop", 0)):
            with self.subTest(faults), tempfile.TemporaryDirectory() as d:
                g = Google(self.clock, create=faults)
                r = Run(d, g, self.clock)
                self.assertEqual((r.go(self.N), len(g.J), r.led.reserved), (want, jobs, {}))
                self.assertEqual(Run(d, g, self.clock).go(self.N), "done")
                self.assertEqual(len(g.J), 1)

    def test_google_unreachable_for_a_while(self):
        g = Google(self.clock, get=[httpx.ConnectError("x"), httpx.ReadTimeout("x")] * 20)
        r = Run(self.d, g, self.clock)
        self.assertEqual(r.go(self.N), "done")
        self.once(g, r.rows(), self.N)


class Money(Case):
    def test_never_past_the_stop(self):
        """Every answer as dear as it can be: the pause comes first, and with the word to go on nothing passes the stop."""
        for approve in (False, True):
            with self.subTest(approve), tempfile.TemporaryDirectory() as d:
                g = Google(self.clock, say=lambda k, n: answer(think=16379))
                r = Run(d, g, self.clock)
                if approve:
                    r.led.approve("past_80", "a test")
                st = r.go(SPECS * 1)
                self.assertIn(st, ("pause", "stop", "done"))
                self.assertLessEqual(r.led.spent(), r.led.cap)
                if len(SPECS) * EACH > r.led.cap:
                    self.assertNotEqual(st, "done")

    def test_the_deadline(self):
        g = Google(self.clock)
        r = Run(self.d, g, self.clock)
        with unittest.mock.patch.object(AQ, "DEADLINE", datetime(2020, 1, 1, tzinfo=timezone.utc)):
            self.assertEqual((r.go(SPECS[:5]), len(g.J)), ("stop", 0))
        GB_j = self.d / "j.jsonl"
        GB_j.write_text(json.dumps({"event": "sending", "utc": "2027-01-05T15:00:00+00:00"}) + "\n")
        with unittest.mock.patch.object(AQ, "collection_deadline", return_value=datetime(2027, 3, 1, tzinfo=timezone.utc)):
            self.assertEqual(GB.deadline(AQ, self.d / "none", [GB_j]), datetime(2027, 1, 8, 15, tzinfo=timezone.utc))


class Chaos(Case):
    def test_many_bad_days(self):
        """Sixty runs with random faults and crashes: each question ends with one answer, no attempt is sent twice, and the ledger never says less than the made-up bill."""
        N = SPECS[:45]
        for seed in range(60):
            rng = random.Random(seed)
            with tempfile.TemporaryDirectory() as d:
                def say(key, n):
                    x = random.Random(f"{seed}|{len(g.J)}|{key[-7:]}").random()
                    return answer() if key.endswith("a3") or x > .12 else None if x < .03 else {"error": {"code": 14, "message": "b"}} if x < .08 else answer(usage=False)
                g = Google(self.clock, say=say, hours=rng.choice((0.1, 3, 20)), copies=rng.choice((0, 2)), strangers=rng.choice((0, 1)),
                           create=[rng.choice(("ok", "ok", "lost after", "lost before", "crash before", "crash after", "twice", 503, 429)) for _ in range(6)], get=[Crash() if rng.random() < .3 else None for _ in range(12)])
                said = []
                for _ in range(60):
                    r = Run(d, g, self.clock)
                    r.led.approve("past_80", "a test")
                    r.led.cap = 1000
                    w = r.write
                    r.write = lambda rec: (_ for _ in ()).throw(Crash()) if rng.random() < .01 else w(rec)
                    for n, j in r.route.jobs().items():
                        if j["state"] == "sending" and not any(x["name"] == n for x in g.J.values()):
                            r.route.settle(n, 0, "a test")
                    try:
                        st = r.go(N)
                    except Crash:
                        said.append("crash")
                        continue
                    said.append((st, r.led.halt_reason, len(set(AC.good(r.raw)))))
                    if st == "done" and set(AC.good(r.raw)) >= {s["call_id"] for s in N}:
                        break
                self.assertEqual(said[-1][0], "done", (seed, said))
                self.once(g, r.rows(), N)
                bill = sum(BG.record_cost({"model_requested": "gemini-4-carbon", "started_utc": "2027-01-05", "usage_parts": [{"mode": "batch", "input_tokens": 50, "output_tokens": 5, "thinking_tokens": 400}]}) for j in g.J.values() if not j["cancelled"] for o in (j["out"] or []) if "response" in o)
                self.assertGreaterEqual(r.led.actual + 1e-9, bill, seed)


if __name__ == "__main__":
    unittest.main(warnings="ignore")
