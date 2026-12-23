#!/usr/bin/env python3
"""Tests of the same-day study on made-up answers. Every socket is blocked and no key is read.
Run: python3 osf/v68/scripts/tests/test_v0_68.py"""
import csv
import json
import socket
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from functools import partial
from pathlib import Path
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import code_v0_68 as CO             # noqa: E402  (first: it may re-execute this file once with the HOME shim)


def _blocked(*a, **k):
    raise AssertionError("network blocked in tests")


socket.socket.connect = _blocked
socket.create_connection = _blocked

import numpy as np                  # noqa: E402

import _fork_v0_68 as FK            # noqa: E402
import acquire_v0_68 as AQ          # noqa: E402
import budget_v0_68 as BG           # noqa: E402
import check_models_v0_68 as CM     # noqa: E402
import config_v0_68 as K            # noqa: E402
import power_v0_68 as PW            # noqa: E402
import score_v0_68 as SC            # noqa: E402
import stats_v0_68 as T             # noqa: E402

PROBES = [json.loads(x) for x in (K.PREREG / "probes_v0_68.jsonl").read_text(encoding="utf-8").splitlines()]
DEC = list(csv.DictReader(open(K.PREREG / "december_older_v0_68.csv", encoding="utf-8")))
FR = {s: sorted({p["frame_id"] for p in PROBES if p["substrate"] == s}) for s in K.SUBS}
quiet = lambda *_: None             # noqa: E731


def world(new, seed=1, skip=()):
    """Coded rows of a whole collection: older models from PW.OLD, newest from `new`, siblings like their first model."""
    rng, rows = np.random.default_rng(seed), []
    for gen, seats in ((PW.OLD, K.OLD_SEATS), (new, K.NEW_SEATS)):
        for j, seat in enumerate(seats):
            for m in seat:
                for r in range(1, K.RUNS + 1):
                    for i, (s, b) in enumerate(SC.KEYS):
                        for f, q in enumerate(FR[s]):
                            if (m, r) in skip or (m, r, s, f) in skip:
                                continue
                            v = int(rng.random() < gen[i, j, f])
                            rows.append({"substrate": s, "brand": b, "model": m, "run": r, "frame_id": q, "published": v, "mentioned": v})
    return rows


class Inputs(unittest.TestCase):
    def test_questions_are_the_waves(self):
        t5 = [json.loads(x) for x in K.PROBES_T5.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(PROBES, [p for p in t5 if p["phase"] == "B"])
        self.assertEqual(Counter(p["substrate"] for p in PROBES), {s: 6 for s in K.SUBS})

    def test_name_rules_are_v1_36s(self):
        src = subprocess.run(["git", "show", K.V136 + ":osf/methodology/v1_36/scripts/audit_v1_36.py"], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout
        mine = (HERE.parent / "code_v0_68.py").read_text(encoding="utf-8")
        for name in ("fold", "name_regex", "form_regex"):
            f = [t[t.index(f"\ndef {name}("):].split("\n\n\n")[0].split("\n# ----")[0] for t in (src, mine)]
            self.assertEqual(f[0].strip(), f[1].strip(), name)
        forms = subprocess.run(["git", "show", K.V136 + ":osf/methodology/v1_36/prereg/forms_v1_36.csv"], cwd=K.ROOT, capture_output=True, check=True).stdout
        self.assertEqual(forms, (K.PREREG / "forms_v1_36.csv").read_bytes())

    def test_tied_brands_exist(self):
        self.assertEqual({SC.NAME[k] for k in K.TIED}, {"Denon", "Eucerin", "Chevrolet", "BMW", "Bentley", "Jack Daniel's"})

    def test_parity_record(self):
        r = json.loads((K.PREREG / "coder_parity_v0_68.json").read_text())
        self.assertTrue(r["passed"])

    def test_december_file(self):
        self.assertEqual(len(DEC), 2688)
        self.assertEqual(len({r["model"] for r in DEC}), 4)

    def test_coder(self):
        rec = lambda s, t, i: {"call_id": f"{s}|{i}", "substrate": s, "phase": "B", "probe_id": "q1", "frame_id": "q1", "model_requested": "m", "condition": "S0", "run": 1, "text": t, "status": "ok", "error": None}   # noqa: E731
        rows = CO.code([rec("v22", "Try Mercedes, or a Rolls\u2011Royce.", 1), rec("v21", "NYX is great value. See https://x.com/Maybelline", 2)])
        got = {(r["brand"], r["published"]) for r in rows if r["mentioned"]}
        self.assertEqual({b for b, _ in got}, {"Mercedes-Benz", "Rolls-Royce", "NYX Professional Makeup"})
        self.assertEqual({p for _, p in got}, {0})


    def test_accents_and_curly_apostrophes_are_read(self):
        """The published matcher misses "Bacard\u00ed". Every registry name must be read as written, without accents, with
        accents as separate characters, in capitals, and with any apostrophe."""
        import unicodedata as U
        rec = lambda s, t, i: {"call_id": f"{s}|{i}", "substrate": s, "phase": "B", "probe_id": "q1", "frame_id": "q1", "model_requested": "m", "condition": "S0", "run": 1, "text": t, "status": "ok", "error": None}   # noqa: E731
        bare = lambda s: "".join(c for c in U.normalize("NFKD", s) if not U.combining(c))      # noqa: E731
        want, recs = {}, []
        extra = {"Bacardi": ["Bacard\u00ed", "BACARD\u00cd"], "Lanc\u00f4me": ["Lancome"], "Est\u00e9e Lauder": ["Estee Lauder"], "L'Or\u00e9al Paris": ["L\u2019Or\u00e9al Paris", "L'Oreal Paris"]}
        found = set()
        for s, bl in CO.brands().items():
            for k, n in bl:
                hit = [v for e, v in extra.items() if CO.fold(e) == CO.fold(n)]
                found |= {e for e in extra if CO.fold(e) == CO.fold(n)}
                for v in {n, bare(n), U.normalize("NFD", n), n.upper(), n.replace("'", "\u2019"), n.replace("'", "\u02bc"), *(hit[0] if hit else [])}:
                    want[f"{s}|{len(recs)}"] = (k, v)
                    recs.append(rec(s, f"1. **{v}**: una buena opci\u00f3n.", len(recs)))
        got = {(r["call_id"], r["brand"]) for r in CO.code(recs) if r["mentioned"]}
        self.assertEqual([v for c, (k, v) in want.items() if (c, k) not in got], [])
        self.assertGreaterEqual(len(found), 3, found)

    def test_a_trademark_sign_does_not_hide_a_name(self):
        rec = lambda s, t, i: {"call_id": f"{s}|{i}", "substrate": s, "phase": "B", "probe_id": "q1", "frame_id": "q1", "model_requested": "m", "condition": "S0", "run": 1, "text": t, "status": "ok", "error": None}   # noqa: E731
        recs, want = [], set()
        for s, bl in CO.brands().items():
            for k, n in bl:
                for sign in "\u2122\u00ae":
                    want.add((f"{s}|{len(recs)}", k))
                    recs.append(rec(s, f"Try {n}{sign} first.", len(recs)))
        self.assertEqual(want - {(r["call_id"], r["brand"]) for r in CO.code(recs) if r["mentioned"]}, set())


class Statistics(unittest.TestCase):
    def cube(self, *k):
        """One brand; k = mentions (of six questions) by model, the same in three runs."""
        X = np.zeros((1, 3, 3, 6), int)
        for m, n in enumerate(k):
            X[0, m, :, :n] = 1
        return X

    def test_known_values(self):
        self.assertAlmostEqual(T.ratio(self.cube(6, 0, 0))[0], 9)
        self.assertAlmostEqual(T.score(self.cube(6, 0, 0))[0], 0)
        self.assertEqual(T.score(self.cube(3, 3, 3))[0], 100)
        self.assertEqual(T.score(self.cube(6, 6, 6))[0], 100)
        self.assertTrue(np.isnan(T.score(self.cube(1, 0, 0))[0]))
        self.assertAlmostEqual(T.kappa(self.cube(3, 3, 3))[0], 1)
        self.assertAlmostEqual(T.inclusion(self.cube(6, 0, 0))[0], 1 / 3)

    def test_matches_the_published_measure_on_the_archive(self):
        """Same ratio as v0.42's scorer: k = 4, 2, 0 -> p = 1/3 -> (4 + 0 + 4) / (6 x 2/9) / 2 = 3."""
        self.assertAlmostEqual(T.ratio(self.cube(4, 2, 0))[0], 3)

    def test_missing_question_is_dropped_for_all_models(self):
        X = self.cube(4, 2, 0)
        X[0, 2, 0, 5] = -1
        self.assertTrue(np.isfinite(T.ratio(X)[0]))
        X[0, 2, 0, 4] = X[0, 2, 1, 4] = X[0, 2, 1, 5] = -1
        self.assertTrue(np.isnan(T.ratio(X)[0]))                       # two of three runs lost

    def test_four(self):
        g = np.repeat(["a", "b"], 20)
        x = np.random.default_rng(0).random(40)
        self.assertTrue(np.allclose(T.four(x, x, x, x, g), [1, 1, 1, 0]))
        self.assertTrue(np.allclose(T.four(x, x, -x, -x, g), [-1, 1, 1, 2]))
        v = list(np.random.default_rng(1).random((8, 40)))
        c = lambda i, j: T.corr(v[i], v[j], g)      # noqa: E731
        want = np.mean([c(i, j) for i in range(4) for j in range(4, 8)])
        self.assertAlmostEqual(T.four(*v, g)[0], want)
        self.assertAlmostEqual(T.four(*v, g)[1], np.mean([c(i, j) for i in range(4) for j in range(i)]))

    def test_labels(self):
        self.assertEqual([SC.primary_label(*x) for x in ((0.01, 0.6), (0.0, 0.6), (-0.1, 0.09), (-0.1, 0.10), (0.02, 0.1), (0.02, 0.09), (None, None))],
                         ["CONFIRMED", "UNDETERMINED", "FALSIFIED", "UNDETERMINED", "CONFIRMED", "SMALL CHANGE", "UNDETERMINED"])
        self.assertEqual([SC.primary_label(0.02, 0.12, 0.6, b) for b in (K.SMALL, K.ITEM_SMALL)], ["CONFIRMED", "SMALL CHANGE"])
        self.assertEqual([SC.level_label(x, 0.5, 0.3) for x in (0.5, 0.49, 0.3, 0.29, None)], ["CONFIRMED", "MARGINAL", "MARGINAL", "FALSIFIED", "UNDETERMINED"])


class Added(unittest.TestCase):
    def test_equal_counts_on_different_questions(self):
        X = np.zeros((1, 3, 3, 6), int)
        for m in range(3):
            X[0, m, :, 2 * m:2 * m + 2] = 1                            # same count, no question in common
        self.assertEqual(T.score(X)[0], 100)
        self.assertAlmostEqual(T.kappa(X)[0], -0.5)
        self.assertAlmostEqual(SC.E.ac1(X)[0], -0.2)
        X[:] = 1
        self.assertTrue(np.isnan(T.kappa(X)[0]))
        self.assertAlmostEqual(SC.E.ac1(X)[0], 1)

    def test_unequal_noise_alone_is_no_drop_and_a_low_again_never_falsifies(self):
        self.assertAlmostEqual(T.again(0.81, 0.16), 0.36)
        self.assertEqual(T.again(-0.1, 0.9), 0)
        self.assertEqual([SC.primary_label(-0.1, 0.05, a) for a in (0.39, 0.40)], ["UNDETERMINED", "FALSIFIED"])
        self.assertEqual([SC.primary_label(-0.1, x, 0.6, K.ITEM_SMALL) for x in (0.149, 0.15)], ["FALSIFIED", "UNDETERMINED"])
        self.assertEqual(SC.primary_label(float("nan"), 0.05), "UNDETERMINED")

    def test_added_analyses(self):
        r, _ = SC.score_all(world(PW.NEW), DEC, 60, 0)
        e = r["D_Extra"]
        self.assertEqual({v["n"] for v in e["common_set"].values()}, {e["counts"]["common_set"]["all"]})
        self.assertAlmostEqual(e["common_set"]["score"]["drop"]["est"], e["common_set"]["ratio"]["drop"]["est"])
        self.assertIn(r["H_Model_Change_Item"]["verdict"], ("CONFIRMED", "SMALL CHANGE", "FALSIFIED", "UNDETERMINED"))
        self.assertEqual(SC.cut_at_limit([{"call_id": x, "status": "ok", "finish_reason": x} for x in ("max_tokens", "incomplete:max_output_tokens", "FinishReason.MAX_TOKENS", "end_turn")]),
                         {"max_tokens", "incomplete:max_output_tokens", "FinishReason.MAX_TOKENS"})


class Scoring(unittest.TestCase):
    def test_met_when_the_models_change_the_order(self):
        new = PW.shuffled(PW.NEW, np.random.default_rng(3))
        r, t = SC.score_all(world(new), DEC, 400, 50)
        self.assertEqual((r["H_Model_Change"]["verdict"], r["H_Carry"]["verdict"]), ("CONFIRMED", "FALSIFIED"))
        self.assertEqual((len(t), sum(x["declared_tie"] for x in t)), (112, 6))
        self.assertEqual(set(r["D_Answers_that_name_no_listed_brand"]), {m["model_id"] for m in K.PANEL})
        self.assertEqual(len(r["D_Other_older_sets"]), 2)
        self.assertIsNotNone(r["D_Settings"]["now_with_now"])
        json.dumps(r)

    def test_not_met_when_nothing_changes(self):
        got = Counter(SC.score_all(world(PW.OLD, s), DEC, 300, 0)[0]["H_Model_Change"]["verdict"] for s in range(4))
        self.assertEqual(got["CONFIRMED"], 0)
        self.assertGreaterEqual(got["FALSIFIED"], 2)

    def test_rounds_that_are_not_complete_are_left_out(self):
        gone = lambda *x: {(m["model_id"], r) for m in K.PANEL for r in x}      # noqa: E731
        r, _ = SC.score_all(world(PW.NEW, skip=gone(10, 11, 12)), DEC, 60, 0)
        self.assertEqual((len(r["rounds_used"]), r["H_Model_Change"]["verdict"]), (3, "CONFIRMED"))
        r, _ = SC.score_all(world(PW.NEW, skip=gone(*range(4, 13))), DEC, 60, 0)
        self.assertEqual({r[h]["verdict"] for h in SC.HYP}, {"UNDETERMINED"})

    def test_a_lost_model_gives_its_seat_to_its_sibling(self):
        r, _ = SC.score_all(world(PW.NEW, skip={("gpt-4o", x) for x in range(1, K.RUNS + 1)}), DEC, 100, 0)
        self.assertEqual(r["old_seats"], ["claude-opus-4-5", "gpt-4o-mini", "gemini-2.5-flash-lite"])
        r, _ = SC.score_all(world(PW.NEW, skip={("gpt-6-astra", x) for x in (1, 4, 7)}), DEC, 100, 0)
        self.assertEqual({r[h]["verdict"] for h in r if h.startswith("H_")}, {"UNDETERMINED"})

    def test_a_few_lost_answers_do_not_stop_the_score(self):
        r, _ = SC.score_all(world(PW.NEW, skip={("gpt-6-astra", 4, "v20", 2), ("gpt-4o", 1, "v22", 0)}), DEC, 100, 0)
        self.assertEqual(r["old_seats"][1], "gpt-4o")
        self.assertGreater(r["H_Model_Change"]["n"], 20)


class FakeBatches:
    """Message Batches client that answers every request with a set number of output tokens."""
    def __init__(self, out_tokens):
        self.messages, self.batches, self.out, self.sent = self, self, out_tokens, {}

    def create(self, requests):
        bid = f"b{len(self.sent)}-{id(self)}"
        self.sent[bid] = requests
        return NS(id=bid)

    def retrieve(self, bid):
        return NS(id=bid, processing_status="ended", ended_at=None)

    def results(self, bid):
        for r in self.sent[bid]:
            m = NS(content=[NS(type="text", text="Sony.")], usage=NS(input_tokens=42, output_tokens=self.out), model=r["params"]["model"], stop_reason="end_turn")
            yield NS(custom_id=r["custom_id"], result=NS(type="succeeded", message=m))


class Collection(unittest.TestCase):
    def test_fork_regenerates_and_calls_are_the_waves(self):
        mine = (HERE.parent / "acquire_v0_68.py").read_text(encoding="utf-8")
        self.assertEqual(FK.generate(), mine)
        src = subprocess.run(["git", "show", FK.SRC], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout

        def fn(t, name):
            i = t.index(f"\ndef {name}(")
            return t[i:t.find("\n\n\n", i)]
        for name in ("call_anthropic_current", "call_openai_current", "call_google_current", "_call_with_retry", "_record", "send_call",
                     "anthropic_params", "parse_anthropic_blocks", "_batch_message_out", "_finish_batch", "prereg_guard"):
            self.assertEqual(fn(src, name), fn(mine, name), name)

    def go(self, d, out_tokens, fail=lambda s: False):
        path, cl = Path(d) / "raw.jsonl", FakeBatches(out_tokens)
        led = BG.Ledger(path, Path(d) / "state.json")

        def fake(spec):
            if fail(spec):
                return AQ._record(spec, None, "error", "transient: stub", 3, False, AQ._now(), AQ._now(), [])
            out = {"text": "Sony.", "served_model": spec["model"]["model_id"], "tokens_in": 42, "tokens_out": out_tokens}
            return AQ._record(spec, out, "ok", None, 1, False, AQ._now(), AQ._now(), [AQ._part(out, "standard", "S0")])
        runners = {"batch": partial(AQ.run_anthropic_batch, client=cl, poll=0, sleep=quiet, journal=Path(d) / "j.jsonl"),
                   "standard": partial(AQ.run_sync, sender=fake, sleep=quiet)}
        st = AQ.run_collection(AQ.build_specs(PROBES), led, path, runners, log=quiet)
        return st, led, path

    def test_whole_collection_then_resume_sends_nothing_twice(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, 900, fail=lambda s: s["model"]["model_id"] == "gpt-4o" and s["run"] == 2)
            self.assertEqual((st, len(AQ.done_ids(path))), ("done", K.N_CALLS - 30))
            n = len(path.read_text().splitlines())
            st, led, path = self.go(d, 900)
            self.assertEqual((st, len(AQ.done_ids(path)), len(path.read_text().splitlines()) - n), ("done", K.N_CALLS, 30))
            self.assertLess(led.spent(), K.PAUSE_USD)

    def test_runaway_pauses_and_never_passes_the_stop(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, 9000)
            self.assertEqual(st, "pause")
            self.assertTrue(K.PAUSE_USD <= led.spent() <= K.STOP_USD)
            again = BG.Ledger(path, Path(d) / "state.json")
            again.approve("past_80", "test")
            self.assertEqual(again.reserve(K.STOP_USD - again.spent() + 0.01)[0], "stop")

    def test_limits_and_prices(self):
        self.assertEqual((BG.Ledger("x", "y").pause_at, BG.Ledger("x", "y").cap), (65.0, 90.0))
        for m in K.PANEL:
            self.assertGreater(BG.worst_case(m["model_id"], "S0", m["mode"]), 0)
        rec = {"model_requested": "gemini-4-carbon", "usage_parts": [{"mode": "standard", "input_tokens": 0, "output_tokens": 500000, "thinking_tokens": 500000}]}
        self.assertAlmostEqual(BG.record_cost(rec), 20.0)

    def test_model_check_and_the_seat_rule(self):
        import os
        for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY"):
            os.environ.setdefault(k, "stub")
        gone = lambda *g: (lambda url, h: 404 if url.rsplit("/", 1)[1] in g else 200)      # noqa: E731
        ok = lambda g: K.blocking([m for m, v in CM.check(g).items() if v["available"]])      # noqa: E731
        self.assertEqual(ok(gone()), [])
        self.assertEqual(ok(gone("gemini-2.5-flash-lite")), ["gemini-2.5-flash-lite"])
        self.assertEqual(ok(gone("gpt-4o", "gpt-4o-mini")), ["gpt-4o or gpt-4o-mini"])
        self.assertEqual(ok(gone("claude-opus-4-5")), ["claude-opus-4-5"])
        with self.assertRaises(SystemExit):
            CM.check(lambda u, h: 401)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.json"
            now = AQ._now()
            p.write_text(json.dumps({"models": CM.check(gone("gpt-4o")), "served_check_utc": now}))
            self.assertNotIn("gpt-4o", AQ.availability_guard(p))
            for t in (None, "2026-12-20T00:00:00+00:00"):               # no served-model check, or an old one
                p.write_text(json.dumps({"models": CM.check(gone()), "served_check_utc": t}))
                with self.assertRaises(SystemExit):
                    AQ.availability_guard(p)
            p.write_text(json.dumps({"models": CM.check(gone("gemini-4-carbon")), "served_check_utc": now}))
            with self.assertRaises(SystemExit):
                AQ.availability_guard(p)


    def test_served_check_lets_the_stand_in_take_the_seat(self):
        """GPT-4o gone from the list, gone at the call (404), or answered by another model: GPT-4o mini takes the seat.
        Any other failure stops the check, and an older served-model check doesn't survive a new list."""
        from unittest import mock
        models = {m["model_id"]: {"available": True, "http": 200} for m in K.PANEL}

        def run(d, listed=True, served=None, error=None, model="gpt-4o"):
            p = Path(d) / "a.json"
            p.write_text(json.dumps({"models": {**models, model: {"available": listed, "http": 200 if listed else 404}}}))
            asked = []

            def send(spec):
                m = spec["model"]["model_id"]
                asked.append(m)
                bad = m == model
                if bad and error:
                    return AQ._record(spec, None, "error", error, 1, False, AQ._now(), AQ._now(), [])
                return AQ._record(spec, {"text": "ready", "served_model": served if bad and served else m, "tokens_in": 9, "tokens_out": 2}, "ok", None, 1, False, AQ._now(), AQ._now(), [])
            with mock.patch.multiple(AQ, AVAILABILITY_PATH=p, RAW_PATH=Path(d) / "none", send_call=send, prereg_guard=lambda: "x", window_open_guard=lambda: True, require_keys=lambda: None), \
                    mock.patch.object(AQ.LK, "lock_commit", lambda: "x"), mock.patch("builtins.print", quiet):
                return AQ.served_check(), asked, AQ.availability_guard(p) if model == "gpt-4o" else None
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual([x for x in (run(d)[0], len(run(d)[2]))], [0, 7])
            for kw in ({"listed": False}, {"served": "gpt-6-luna"}, {"error": "NotFoundError: Error code: 404 - no such model"}):
                rc, asked, served = run(d, **kw)
                self.assertEqual((rc, "gpt-4o" in asked, "gpt-4o" in served, "gpt-4o-mini" in served), (0, kw.get("listed", True), False, True))
            self.assertEqual(run(d, served="gemini-3.5-flash-lite", model="gemini-2.5-flash-lite")[0], 1)
            with self.assertRaises(SystemExit):
                run(d, error="transient: 503")

    def test_everything_ends_before_january_8(self):
        from datetime import datetime, timedelta, timezone
        self.assertLess(K.WINDOW_HARD_END + timedelta(hours=24), datetime(2027, 1, 8, 6, tzinfo=timezone.utc))


if __name__ == "__main__":
    unittest.main(verbosity=1)
