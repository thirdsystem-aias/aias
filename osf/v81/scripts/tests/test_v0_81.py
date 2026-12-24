#!/usr/bin/env python3
"""Tests of v0.81 on made-up answers. Every socket is blocked and no key is read. Run: python3 osf/v81/scripts/tests/test_v0_81.py"""
import contextlib
import io
import json
import os
import re
import socket
import sys
import tempfile
import threading
import time
import unittest
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))


def _blocked(*a, **k):
    raise AssertionError("network blocked in tests")


socket.socket.connect = _blocked
socket.create_connection = _blocked
os.environ.pop("DEEPSEEK_API_KEY", None)

import numpy as np                    # noqa: E402

import _fork_v0_81 as F               # noqa: E402
import config_v0_81 as K              # noqa: E402
import cost_estimate_v0_81 as E       # noqa: E402
import likeness_v0_81 as L            # noqa: E402
import score_v0_81 as S               # noqa: E402
import acquire_v0_81 as Q             # noqa: E402

PS = Q.probes()


def reply(text="A\nB", model="deepseek-flash", fin="stop", out=100):
    return {"text": text, "served_model": model, "fingerprint": "f", "finish_reason": fin, "tokens_in": 60, "tokens_out": out, "tokens_thought": out - 10}


def quiet(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        return f(*a, **k)


class SameQuestions(unittest.TestCase):
    def test_v080_is_untouched(self):
        S.same_reader()
        self.assertEqual((HERE.parent / "lock_v0_81.py").read_text(encoding="utf-8"), F.generate())

    def test_calls(self):
        X = Q.specs()
        self.assertEqual((len(PS), len(X), len({s["call_id"] for s in X})), (816, 1632, 1632))
        for run in K.RUNS:
            self.assertEqual(sorted(s["prompt"] for s in X if s["run"] == run), sorted(p["prompt"] for p in PS))
        self.assertTrue(all(p["system"] is None for p in PS))
        self.assertEqual([s["run"] for s in X], [1] * 816 + [2] * 816)


class Sending(unittest.TestCase):
    def ledger(self, d, cap=10.0, pause=5.0):
        return Q.B.Ledger(Path(d) / "raw", Path(d) / "state", cap=cap, pause_at=pause, judge_reserve=0.0)

    def go(self, asker, cap=10.0, pause=5.0, todo=None, **k):
        out = []
        with tempfile.TemporaryDirectory() as d:
            le = self.ledger(d, cap, pause)
            st = Q.run(todo or Q.specs()[:200], le, out.append, sender=lambda s: Q.send(s, asker), **k)
        return st, out, le

    def test_all_answered_once(self):
        st, out, le = self.go(lambda p: reply())
        self.assertEqual((st, len(out), len({r["call_id"] for r in out})), ("done", 200, 200))
        self.assertAlmostEqual(le.spent(), sum(r["cost_usd"] for r in out), 6)

    def test_never_past_the_stop(self):
        st, out, le = self.go(lambda p: (time.sleep(0.001), reply(out=16384))[1], cap=0.5, pause=9)
        self.assertEqual(st, "stop")
        self.assertLessEqual(le.spent(), 0.5)
        self.assertGreater(len(out), 5)

    def test_pause(self):
        st, out, le = self.go(lambda p: reply(out=16384), pause=0.2)
        self.assertEqual(st, "pause")
        self.assertLess(le.spent(), 0.2 + 17 * 0.021)

    def test_another_model_stops_at_the_first_call(self):
        st, out, le = self.go(lambda p: reply(model="deepseek-v5"))
        self.assertEqual((st, len(out)), ("stop", 1))
        for n in ("deepseek-flash", "DeepSeek-V4.1-Flash", "DeepSeek-V4.1-Flash-1214"):
            self.assertTrue(Q.served_ok(n))
        for n in ("deepseek-v4-pro", "deepseek-v4.1-flash-1220", "deepseek-v4-flash", "", None):
            self.assertFalse(Q.served_ok(n))

    def test_no_money_or_wrong_key_stops(self):
        def broke(p):
            raise RuntimeError("HTTP 402")
        self.assertEqual([self.go(broke)[i] if i == 0 else len(self.go(broke)[1]) for i in (0, 1)], ["stop", 1])

    def test_empty_is_asked_once_more_and_both_are_paid(self):
        n = []
        r = Q.send(Q.specs()[0], lambda p: (n.append(1), reply(text=""))[1])
        self.assertEqual((len(n), r["status"], len(r["usage_parts"])), (2, "empty", 2))
        self.assertAlmostEqual(r["cost_usd"], 2 * (60 * K.PRICE[r["usage_parts"][0]["mode"]][0] + 100 * K.PRICE[r["usage_parts"][0]["mode"]][1]) / 1e6)
        self.assertEqual(Q.send(Q.specs()[0], lambda p: reply(fin="aborted"))["status"], "error")

    def test_window_and_peak(self):
        t = lambda *a: datetime(*a, tzinfo=timezone.utc)      # noqa: E731
        for bad in (t(2026, 12, 26, 23), t(2027, 1, 1, 6)):
            with self.assertRaises(SystemExit):
                Q.window(bad)
        self.assertEqual(Q.window(t(2026, 12, 27, 5)), t(2026, 12, 30, 5))
        self.assertEqual(Q.window(t(2026, 12, 31, 5)), K.WINDOW_HARD_END)
        self.assertEqual([K.peak(x) for x in (t(2026, 12, 27, 2), t(2026, 12, 28, 0, 59), t(2026, 12, 28, 1), t(2026, 12, 28, 4), t(2026, 12, 28, 9, 59), t(2026, 12, 28, 10))], [False, False, True, False, True, False])

    def test_many_at_once(self):
        now, most, lock = [0], [0], threading.Lock()

        def slow(p):
            with lock:
                now[0] += 1
                most[0] = max(most[0], now[0])
            time.sleep(0.01)
            with lock:
                now[0] -= 1
            return reply()
        self.go(slow)
        self.assertTrue(4 < most[0] <= K.WORKERS)

    def test_locked_before_v080_was_asked(self):
        raw = '{"started_utc": "2026-12-26T06:05:10+00:00"}\n{"started_utc": "2026-12-26T07:00:00+00:00"}\n'
        self.assertEqual(Q.locked_first('{"written_utc": "2026-12-25T20:00:00+00:00"}', raw), datetime(2026, 12, 26, 6, 5, 10, tzinfo=timezone.utc))
        with self.assertRaises(SystemExit):
            Q.locked_first('{"written_utc": "2026-12-26T06:30:00+00:00"}', raw)

    def test_no_key_no_calls(self):
        Q.A.other_collection_guard, keep = lambda: None, Q.A.other_collection_guard
        try:
            with self.assertRaises(SystemExit) as e:
                Q.collect(None)
        finally:
            Q.A.other_collection_guard = keep
        self.assertIn("DEEPSEEK_API_KEY", str(e.exception))

    def test_the_request_itself(self):
        """The real call through a stand-in for the network: what is sent, and what is kept."""
        import httpx
        import openai
        sent, real = [], openai.OpenAI

        def answer(q):
            sent.append((str(q.url), json.loads(q.content)))
            if len(sent) == 2:
                return httpx.Response(402, json={"error": {"message": "Insufficient Balance for made-up-key"}})
            return httpx.Response(200, content=b"\n\n" + json.dumps({"id": "x", "object": "chat.completion", "created": 1, "model": "deepseek-flash", "system_fingerprint": "fp", "choices": [{"index": 0, "finish_reason": "stop",
                                  "message": {"role": "assistant", "content": "Lee\nGap", "reasoning_content": "hm"}}], "usage": {"prompt_tokens": 60, "completion_tokens": 700, "total_tokens": 760, "completion_tokens_details": {"reasoning_tokens": 690}}}).encode(), headers={"content-type": "application/json"})
        openai.OpenAI = lambda **k: real(http_client=httpx.Client(transport=httpx.MockTransport(answer)), **k)
        os.environ["DEEPSEEK_API_KEY"] = "made-up-key"
        try:
            s = Q.specs()[0]
            r, bad = Q.send(s), Q.send(s)
        finally:
            openai.OpenAI = real
            del os.environ["DEEPSEEK_API_KEY"]
        self.assertEqual(sent[0], ("https://api.deepseek.com/chat/completions", {"model": "deepseek-flash", "messages": [{"role": "user", "content": s["prompt"]}], "max_tokens": 16384}))
        self.assertEqual((r["status"], r["text"], r["thinking_tokens"], r["output_tokens"], r["fingerprint"]), ("ok", "Lee\nGap", 690, 700, "fp"))
        self.assertEqual((bad["status"], bad["error"], len(sent)), ("error", "RuntimeError: HTTP 402", 2))
        self.assertTrue(Q.FATAL.search(bad["error"]))
        self.assertNotIn("made-up-key", json.dumps([r, bad]))

    def test_guards_see_each_other(self):
        cmd = "python osf/v81/scripts/acquire_v0_81.py " + "--collect"
        with self.assertRaises(SystemExit):
            Q.A.other_collection_guard({1: (0, "init"), 5: (1, cmd), 9: (1, "me")}, 9)

    def test_the_key_never_leaves(self):
        for f in HERE.parent.glob("*.py"):
            t = f.read_text(encoding="utf-8")
            self.assertNotRegex(t, r"sk-[A-Za-z0-9]{8}")
            for ln in t.splitlines():
                if "KEY_NAME]" in ln:
                    self.assertNotRegex(ln, r"print|write|json")

    def test_cost(self):
        self.assertEqual(json.loads((K.PREREG / "cost_estimate_v0_81.json").read_text(encoding="utf-8"))["usd"], E.estimate())
        self.assertLess(E.estimate()["high"], K.PAUSE_USD)


class Likeness(unittest.TestCase):
    def draw(self, g, p, k=5, n=48):
        s = np.log(p)[:, None] + g.gumbel(0, 1, (len(p), n))
        return ((-s).argsort(0).argsort(0) < k).astype(float)

    def test_equal_ais_are_alike_and_strangers_are_not(self):
        g = np.random.default_rng(1)
        p = g.exponential(1, 30)
        v = [L.alike(self.draw(g, p), self.draw(g, p)) for _ in range(300)]
        self.assertAlmostEqual(np.mean(v), 1, delta=0.01)
        a = np.r_[self.draw(g, p[:15]), np.zeros((15, 48))]
        b = np.r_[np.zeros((15, 48)), self.draw(g, p[15:])]
        self.assertEqual(L.alike(a, b), 0)

    def test_by_hand(self):
        g = np.random.default_rng(2)
        a, b = self.draw(g, g.random(8), n=6), self.draw(g, g.random(8), n=6)
        x = np.mean([a[:, i] @ b[:, j] for i in range(6) for j in range(6) if i != j])
        self.assertAlmostEqual(L.cross(a, b), x)

    def test_even(self):
        self.assertEqual(L.even([list("abcde"), list("abc"), list("xy"), list("abcd")]), [["a", "b"], ["a", "b"], ["x", "y"], ["a", "b"]])
        self.assertIsNone(L.even([["a"], [], ["b"], ["c"]]))

    def table(self, us, ds):
        s = np.full((4, 4), us)
        s[3, :], s[:, 3] = ds, ds
        np.fill_diagonal(s, np.nan)
        return s

    def test_labels(self):
        g = np.random.default_rng(3)
        T = lambda d: [self.table(.95, .95 - d + e) for e in g.normal(0, .01, 16)]      # noqa: E731
        self.assertEqual([L.verdict(T(d), .9)["label"] for d in (.10, 0, -.05)], ["CONFIRMED", "FALSIFIED", "FALSIFIED"])
        self.assertEqual(L.verdict(T(.10), .4)["label"], "UNDETERMINED")             # DeepSeek contradicts itself
        self.assertEqual(L.verdict(T(.10), .9, False)["label"], "UNDETERMINED")      # too few categories
        for d in np.linspace(-.1, .2, 61):                                             # never both, never none
            v = L.verdict(T(d), .9)
            self.assertFalse(v["low"] > 0 and v["gap"] >= L.MARGIN and v["high"] < L.MARGIN)
        s = self.table(.9, .8)
        s[0, 1] = s[1, 0] = 1.2
        s[0, 2] = s[2, 0] = s[1, 2] = s[2, 1] = .6                                    # one of the three is further away than DeepSeek
        self.assertEqual((L.gap(s) > -.01, L.verdict([s + g.normal(0, 1e-3) for _ in range(16)], .9)["label"]), (True, "FALSIFIED"))

    def test_top_five(self):
        y = np.zeros((8, 10, 2))
        for i in range(6):
            y[i, :10 - i, 0] = 1
            y[i + 2, :10 - i, 1] = 1
        self.assertAlmostEqual(L.top_five_shared(y[:, :, 0], y[:, :, 1]), 0.6)


class WholeRun(unittest.TestCase):
    def raw(self, own=0.0, seed=5, chance=0.3, blank=()):
        g, out = np.random.default_rng(seed), []
        pool = {c: list(dict.fromkeys(S.N.KNOWN[c].values()))[:24] + ["Zyxor"] for c in K.CATEGORIES}
        fame = {c: np.sort(g.gumbel(0, 1, 25))[::-1] for c in K.CATEGORIES}
        taste = {(c, m): g.normal(0, own if m == K.MODEL else 0.2, 25) for c in K.CATEGORIES for m in K.AIS}
        for p in PS:
            c = p["substrate"]
            q = g.normal(0, .7, 25)
            for m in K.AIS:
                for run in (K.RUNS if m == K.MODEL else (1,)):
                    s = fame[c] + taste[(c, m)] + q + g.gumbel(0, chance, 25)
                    nm = [pool[c][i] for i in np.argsort(-s)[:5]]
                    no = m == K.MODEL and c in blank
                    out.append({"call_id": f"{c}|B|{p['probe_id']}|{m}|S0|{run}", "probe_id": p["probe_id"], "model_requested": m, "served_model": m, "status": "ok", "error": None, "finish_reason": "stop",
                                "text": "I can't name brands." if no else "\n".join(nm) if p["frame_id"] != "six" else "I like " + ", ".join(nm) + "."})
        return out

    def run_it(self, **k):
        rows, wrong = S.code(self.raw(**k))
        self.assertEqual(wrong, [])
        return rows, *S.score(rows, S.S80.read(K.PREREG / "owners_v0_81.csv"))

    def test_different_and_not(self):
        rows, v, odd, table = self.run_it(own=2.5)
        self.assertEqual((len(rows), len(v["categories"]), v["H_Further"]["label"], v["with_the_second_answers"]["label"]), (816 * 5, 16, "CONFIRMED", "CONFIRMED"))
        self.assertGreater(len(odd), 5)
        json.dumps(v)
        rows, v, odd, table = self.run_it(own=0.2)
        self.assertEqual(v["H_Further"]["label"], "FALSIFIED")
        self.assertEqual({len(x["by_category"]) for x in v["top_five_shared"].values()}, {16})
        self.assertIn("Zyxor", {S.S80.show(r["brand"]) for r in table})                # a name that no list holds is counted

    def test_a_spelling_that_nobody_joined(self):
        """DeepSeek writes the leading brand of every category in a way of its own. The main test is misled; the best case for spelling isn't."""
        rows = S.code(self.raw(own=0.2))[0]
        for c in K.CATEGORIES:
            n = Counter(b for r in rows if r["category"] == c and r["ai"] == K.MODEL and r["set"] in K.SETS for b in r["brands"].split("|"))
            top = [b for b, _ in n.most_common(2)]
            for r in rows:
                if r["category"] == c and r["ai"] == K.MODEL:
                    r["brands"] = "|".join("~odd" + b.lower().lstrip("~") if b in top else b for b in r["brands"].split("|"))
        v = S.score(rows)[0]
        self.assertEqual((v["H_Further"]["label"], v["best_case_for_spelling"]["label"]), ("CONFIRMED", "FALSIFIED"))
        self.assertIn("best_case_for_spelling", v["confirmed_but_turns_on"])
        u = v["unlisted_names_of_one_ai_alone_pct"]
        self.assertGreater(u[K.MODEL], 10 + max(u[m] for m in K.US_MODELS))

    def test_the_same_rule_for_a_us_model(self):
        R = self.raw(own=2.5)
        to = {K.MODEL: "gpt-6-astra", "gpt-6-astra": K.MODEL}
        two = [{**r, "model_requested": to.get(r["model_requested"], r["model_requested"]), "served_model": to.get(r["served_model"], r["served_model"]),
                "call_id": "|".join(to.get(x, x) for x in r["call_id"].split("|"))} for r in R if r["call_id"].endswith("|1")]
        v = S.score(S.code(two + [{**r, "call_id": r["call_id"][:-1] + "2"} for r in two if r["model_requested"] == K.MODEL])[0])[0]
        self.assertEqual({m: x["label"] for m, x in v["the_same_rule_for_each_us_model"].items() if x["label"] == "CONFIRMED"}, {"gpt-6-astra": "CONFIRMED"})
        self.assertNotEqual(v["H_Further"]["label"], "CONFIRMED")

    def test_a_silent_deepseek(self):
        v = self.run_it(own=2.5, blank=("jeans", "coffee", "luggage"))[1]
        self.assertEqual((set(v["left_out"]), v["H_Further"]["label"]), ({"jeans", "coffee", "luggage"}, "UNDETERMINED"))
        self.assertEqual(v["length"][K.MODEL]["answers_without_a_name"], 3 * 48)

    def test_another_model_is_left_out(self):
        R = self.raw()
        for r in R[:400]:
            r["served_model"] = "deepseek-v5" if r["model_requested"] == K.MODEL else r["served_model"]
        self.assertEqual(len(S.code(R)[1]), sum(r["served_model"] == "deepseek-v5" for r in R))

    def test_the_list_for_joining_says_nothing_about_who(self):
        rows = S.code(self.raw())[0]
        t = S.to_join(rows)
        self.assertIn("\nzyxor\n", t)
        self.assertNotRegex(t, r"(?i)deepseek|claude|gpt|gemini|\d{2}%|->|v0\.80")
        j = S.S80.joined(rows, {("shampoo", "~zyxor"): "Dove"})
        self.assertFalse(any("~zyxor" in r["brands"] for r in j if r["category"] == "shampoo"))

    def test_the_reader_does_not_see_the_model(self):
        R = self.raw()[:500]
        a = [r["brands"] for r in S.code(R)[0]]
        swap = [{**r, "model_requested": "gpt-6-astra", "served_model": "gpt-6-astra"} for r in R]
        self.assertEqual(a, [r["brands"] for r in S.code(swap)[0]])

    def test_owner_table(self):
        T = S.S80.read(K.PREREG / "owners_v0_81.csv")
        for r in T:
            self.assertIn(r["category"], K.CATEGORIES)
            self.assertIn(r["brand"], set(S.N.KNOWN[r["category"]].values()), r["brand"])
            self.assertRegex(r["source"], r"^https://")
            self.assertIn(r["kind"], ("mainland China", "Hong Kong", "largest shareholder"))
        self.assertEqual(len({(r["category"], r["brand"]) for r in T}), len(T))
        rows = [{"category": "jackets", "set": "grid", "question": "q", "ai": K.MODEL, "run": "1", "brands": "Arc'teryx|Patagonia", "lines": "", "words": 2}]
        o = S.owners(rows, T, ["jackets"])[K.MODEL]
        self.assertEqual((o["names"], o["by_kind"], o["share_pct"]), (2, {"mainland China": 1}, 50.0))

    def test_second_way(self):
        """The gap of one category worked out again from the coded rows, without the study's functions."""
        rows = S.code(self.raw(own=1.0))[0]
        got = {}
        for r in rows:
            if r["category"] == "coffee" and r["set"] in K.SETS and r["run"] == "1":
                got.setdefault(r["question"], {})[r["ai"]] = r["brands"].split("|")
        qs = sorted(got)

        def x(a, b):
            return sum(len(set(got[p][a]) & set(got[q][b])) for p in qs for q in qs if p != q) / (len(qs) * (len(qs) - 1))

        def like(a, b):
            return x(a, b) / (x(a, a) * x(b, b)) ** .5
        a, b, c, d = K.AIS
        want = (like(a, b) + like(a, c) + like(b, c)) / 3 - (like(d, a) + like(d, b) + like(d, c)) / 3
        self.assertAlmostEqual(L.gap(L.pairs(S.cube(rows, "coffee")[1])), want, 9)


class Texts(unittest.TestCase):
    def test_numbers_in_the_registration(self):
        t = (K.PREREG / "PRE_REGISTRATION_v0_81.md").read_text(encoding="utf-8")
        for x in ("1,632", "816", "$5", "$10", str(L.MARGIN), "0.50", str(K.SEED_ORDER), K.FROM_V80["osf/v80/prereg/probes_v0_80.jsonl"]):
            self.assertIn(x, t)
        self.assertIsNone(re.search(r"/Users/|\u2014", t))


if __name__ == "__main__":
    unittest.main()
