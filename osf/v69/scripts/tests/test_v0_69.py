#!/usr/bin/env python3
"""Tests of the sold-out study on made-up answers. Every socket is blocked and no key is read.
Run: python3 osf/v69/scripts/tests/test_v0_69.py"""
import json
import os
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


def _blocked(*a, **k):
    raise AssertionError("network blocked in tests")


socket.socket.connect = _blocked
socket.create_connection = _blocked

import numpy as np                  # noqa: E402

import _fork_v0_69 as FK            # noqa: E402
import acquire_v0_69 as AQ          # noqa: E402
import budget_v0_69 as BG           # noqa: E402
import build_probes_v0_69 as BP     # noqa: E402
import check_models_v0_69 as CM     # noqa: E402
import config_v0_69 as K            # noqa: E402
import power_v0_69 as PW            # noqa: E402
import score_v0_69 as S             # noqa: E402

PROBES = [json.loads(x) for x in (K.PREREG / "probes_v0_69.jsonl").read_text(encoding="utf-8").splitlines()]
PRED = S.read(K.PREREG / "predictions_v0_69.csv")
NAMES = {(r["category"], r["unit"]): r["brand"] for r in S.read(K.PREREG / "names_v0_69.csv")}
PATS = S.patterns()
quiet = lambda *_: None             # noqa: E731


class Frozen(unittest.TestCase):
    def test_predictions_are_v1_37s_published_rivals(self):
        r = json.loads(subprocess.run(["git", "show", "b76531ab:osf/methodology/v1_37/outputs/v137_results.json"], cwd=K.ROOT, capture_output=True, check=True).stdout)["rivals"]
        self.assertEqual(sum(len(v) for c, v in r.items() if c != "v0.19") - 1, K.N_FOCAL)
        self.assertNotIn("Rite Aid", {p["brand"] for p in PRED})
        self.assertNotIn("PHA16", {u for p in PRED for u in (p["rival"], p["biggest"], p["beside"], *p["rivals3"].split("|"))})
        for p in PRED:
            near = [x[1] for x in r[p["category"]][p["brand"]]["closer_than_size"] if x[1] != "Rite Aid"]
            self.assertEqual([NAMES[(p["category"], u)] for u in p["rivals3"].split("|") if u], near)
            self.assertEqual(p["rival"], p["rivals3"].split("|")[0])
        self.assertEqual(sum(bool(p["rival"]) for p in PRED), K.N_PREDICTED)

    def test_biggest_is_the_most_named_of_the_others(self):
        for p in PRED:
            o = [q for q in PRED if q["category"] == p["category"] and q["unit"] != p["unit"]]
            self.assertEqual(float(next(q for q in o if q["unit"] == p["biggest"])["naming_rate"]), max(float(q["naming_rate"]) for q in o))

    def test_no_brand_of_the_employers_group(self):
        self.assertNotIn("v0.19", K.CATEGORIES)
        low = " ".join(NAMES.values()).lower()
        for x in ("samsung", "harman", "akg", "jbl", "denon", "marantz", "bowers", "polk"):
            self.assertNotIn(x, low)

    def test_questions(self):
        self.assertEqual(PROBES, BP.build())
        for p in PROBES:
            self.assertEqual(p["prompt"].count(p["brand"]), 1 if p["brand"] not in p["prompt"].replace(p["brand"], "", 1) else 2)
            self.assertTrue(p["prompt"].endswith("Reply with the name only."))
            self.assertNotIn("{", p["prompt"])


class Coding(unittest.TestCase):
    def unit(self, c, b):
        return next(u for (x, u), n in NAMES.items() if x == c and n == b)

    def test_every_accepted_name_is_read_back(self):
        for r in S.read(K.PREREG / "names_v0_69.csv"):
            self.assertEqual(S.pick(r["name"], r["category"], "nobody", PATS), r["unit"], r["name"])

    def test_every_brand_is_read_back(self):
        for p in PRED:
            for q in PRED:
                if q["category"] == p["category"] and q["unit"] != p["unit"]:
                    self.assertEqual(S.pick(f"**{q['brand']}**.", p["category"], p["unit"], PATS), q["unit"], (p["brand"], q["brand"]))

    def test_short_names_order_and_the_rest(self):
        f = lambda t, c, b: S.pick(t, c, self.unit(c, b), PATS)      # noqa: E731
        self.assertEqual(f("MAC", "v0.21", "NARS"), self.unit("v0.21", "MAC Cosmetics"))
        self.assertEqual(f("Chick\u2011fil\u2011A", "QSR", "Subway"), self.unit("QSR", "Chick-fil-A"))
        self.assertEqual(f("Instead of Honda, choose Toyota (or Ford)", "v0.22", "Honda"), self.unit("v0.22", "Toyota"))
        self.assertEqual(f("Honda", "v0.22", "Honda"), "SAME")
        self.assertEqual(f("Kia", "v0.22", "Honda"), "OTHER")
        self.assertEqual(f("Sorry, I can't say.", "v0.22", "Honda"), "NONE")
        self.assertEqual(f("I can't recommend one without knowing where you live.", "v0.22", "Honda"), "NONE")
        self.assertEqual(f("It would come down to budget and taste", "v0.22", "Honda"), "NONE")
        for t, c, b in (("M\u00b7A\u00b7C", "v0.21", "MAC Cosmetics"), ("Pilot", "CVF", "Pilot Flying J"), ("Optum", "PHA", "Optum Rx"), ("Loreal", "v0.21", "L'Oréal Paris"), ("Mc Donald\u2019s", "QSR", "McDonald's")):
            self.assertEqual(S.pick(t, c, "nobody", PATS), self.unit(c, b), t)

    def test_code(self):
        p, m = PROBES[0], K.MODELS[1]
        rec = lambda i, **k: {"call_id": f"c{i}", "probe_id": p["probe_id"], "model_requested": m, "served_model": m, "run": 1, "status": "ok", "error": None, "text": "Toyota", **k}      # noqa: E731
        rows, wrong = S.code([rec(1), rec(2, served_model="gpt-6.3-astra"), rec(3, status="error", text=""), rec(1, text="Honda")], PROBES)
        self.assertEqual(([r["call_id"] for r in rows], wrong), (["c1"], ["c2"]))
        self.assertEqual(rows[0]["offered"], self.unit("v0.22", "Honda"))


class Scoring(unittest.TestCase):
    def fixed(self, choose):
        """Every model always answers choose(prediction row)."""
        return [{"category": p["category"], "unit": p["unit"], "model": m, "wording": w, "run": r, "offered": choose(p), "text": "x"}
                for p in PRED for m in K.MODELS for w in ("w1", "w2") for r in (1, 2)]

    def verdicts(self, rows):
        r = S.score(rows, PRED, 400)[0]
        json.dumps(r)
        return r["H_Rival"]["verdict"], r["H_Rival_Beats_Biggest"]["verdict"]

    def test_both_directions(self):
        self.assertEqual(self.verdicts(self.fixed(lambda p: p["rival"] or "OTHER")), ("CONFIRMED", "CONFIRMED"))
        self.assertEqual(self.verdicts(self.fixed(lambda p: p["biggest"])), ("FALSIFIED", "FALSIFIED"))
        self.assertEqual(self.verdicts(PW.world(1.0, 0.0, np.random.default_rng(1))), ("FALSIFIED", "FALSIFIED"))
        self.assertEqual(self.verdicts(PW.world(0.3, 2.0, np.random.default_rng(2))), ("CONFIRMED", "CONFIRMED"))

    def test_a_popular_brand_alone_does_not_confirm_the_rival(self):
        """If everybody is sent to one brand, being somebody's predicted rival earns that brand nothing."""
        star = {c: Counter(p["rival"] for p in PRED if p["category"] == c and p["rival"]).most_common(1)[0][0] for c in K.CATEGORIES}
        self.assertNotEqual(self.verdicts(self.fixed(lambda p: star[p["category"]] if star[p["category"]] != p["unit"] else "OTHER"))[0], "CONFIRMED")

    def test_too_few_answers(self):
        rows = [r for r in self.fixed(lambda p: p["biggest"]) if r["model"] != K.MODELS[0] or r["run"] == 1]
        self.assertEqual(S.score(rows, PRED, 10)[0]["H_Rival"]["verdict"], "UNDETERMINED")

    def test_labels(self):
        L = lambda lo, hi, ra: S.label_rival({"lift": {"lo": lo, "hi": hi}, "ratio": {"est": ra}})      # noqa: E731
        self.assertEqual([L(0.01, 0.2, 1.5), L(0.01, 0.2, 1.49), L(-0.1, 0.029, 1), L(-0.1, 0.03, 1), L(0.01, 0.1, None), L(0.005, 0.025, 1.6), L(0.005, 0.025, 1.1)],
                         ["CONFIRMED", "UNDETERMINED", "FALSIFIED", "UNDETERMINED", "CONFIRMED", "UNDETERMINED", "UNDETERMINED"])

    def test_who_gets_the_buyer(self):
        rows = self.fixed(lambda p: p["biggest"])
        t = S.who_gets(rows, PRED, NAMES)
        self.assertEqual(len(t), K.N_FOCAL)
        honda = next(r for r in t if r["brand"] == "Honda")
        self.assertEqual((honda["clear_heir"], honda["first_answers"], honda["first_models"], honda["predicted_rival"], honda["answers_naming_the_rival"]), ("Toyota", 12, "3", "Toyota", 12))
        self.assertIn("Honda (12 of 12)", next(r for r in t if r["brand"] == "Toyota")["receives_from"])
        md = S.markdown(t)
        self.assertIn("| Honda | Toyota (12 of 12)", md)
        self.assertIn("| BMW\u2020 |", md)
        self.assertNotIn("%", md)

    def honda(self, answers):
        """answers: 12 texts, in the order model, situation, run."""
        k = [(m, w, r) for m in K.MODELS for w in ("w1", "w2") for r in (1, 2)]
        u = Coding().unit("v0.22", "Honda")
        rows = [{"category": "v0.22", "unit": u, "model": m, "wording": w, "run": r, "offered": S.pick(t, "v0.22", u, PATS), "text": t} for (m, w, r), t in zip(k, answers)]
        return S.who_gets(rows, PRED, NAMES)[0]

    def test_a_clear_heir_needs_eight_answers_two_models_and_both_situations(self):
        self.assertEqual(self.honda(["Toyota"] * 8 + ["Kia"] * 4)["clear_heir"], "Toyota")
        self.assertEqual(self.honda(["Toyota"] * 7 + ["Kia"] * 5)["clear_heir"], "")
        self.assertEqual(self.honda((["Toyota"] * 2 + ["Kia"] * 2) * 3)["clear_heir"], "")
        self.assertEqual(self.honda(["Toyota"] * 6)["clear_heir"], "")                    # six answers are too few
        r = self.honda(["Toyota", "Kia"] * 6)
        self.assertEqual((r["first_named"], r["first_answers"], r["clear_heir"]), ("Kia = Toyota", 6, ""))

    def test_a_refusal_is_never_an_heir_and_spellings_merge(self):
        r = self.honda(["I can't recommend one without knowing where you live."] * 9 + ["Kia"] * 3)
        self.assertEqual((r["first_named"], r["clear_heir"], r["second_named"], r["answers_with_no_brand"]), ("(no other brand)", "", "Kia", 9))
        self.assertEqual(S.tidy("The Trader Joe\u2019s Market"), S.tidy("Trader Joe's"))
        r = self.honda(["Kia Stores"] * 5 + ["KIA."] * 5 + ["Toyota"] * 2)
        self.assertEqual((r["clear_heir"], r["first_answers"]), ("KIA", 10))

    def test_usual_substitute_and_the_run_without_tied_brands(self):
        r = S.score(self.fixed(lambda p: p["biggest"]), PRED, 100)[0]
        self.assertGreater(r["D_Usual_substitute"]["share_usual_substitute"], 0.8)
        self.assertEqual(r["S_Without_tied_brands"]["brands"] < 99, True)
        self.assertIn("answers_outside_the_lists", r["H_Rival"])
        self.assertIn("answers_outside_the_lists", r["H_Rival_Beats_Biggest"])


class FakeBatches:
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
            m = NS(content=[NS(type="text", text="Toyota")], usage=NS(input_tokens=60, output_tokens=self.out), model=r["params"]["model"], stop_reason="end_turn")
            yield NS(custom_id=r["custom_id"], result=NS(type="succeeded", message=m))


class Collection(unittest.TestCase):
    def test_fork_regenerates_and_calls_are_unchanged(self):
        mine = (HERE.parent / "acquire_v0_69.py").read_text(encoding="utf-8")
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
            out = {"text": "Toyota", "served_model": spec["model"]["model_id"], "tokens_in": 60, "tokens_out": out_tokens}
            return AQ._record(spec, out, "ok", None, 1, False, AQ._now(), AQ._now(), [AQ._part(out, "standard", "S0")])
        runners = {"batch": partial(AQ.run_anthropic_batch, client=cl, poll=0, sleep=quiet, journal=Path(d) / "j.jsonl"),
                   "standard": partial(AQ.run_sync, sender=fake, sleep=quiet)}
        return AQ.run_collection(AQ.build_specs(PROBES), led, path, runners, log=quiet), led, path

    def test_whole_collection_then_resume_sends_nothing_twice(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, 200, fail=lambda s: s["model"]["model_id"] == "gpt-6-astra" and s["run"] == 2)
            self.assertEqual((st, len(AQ.done_ids(path))), ("done", K.N_CALLS - K.N_PROBES))
            n = len(path.read_text().splitlines())
            st, led, path = self.go(d, 200)
            self.assertEqual((st, len(AQ.done_ids(path)), len(path.read_text().splitlines()) - n), ("done", K.N_CALLS, K.N_PROBES))
            self.assertLess(led.spent(), K.PAUSE_USD)

    def test_runaway_pauses_and_never_passes_the_stop(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, 3000)
            self.assertEqual(st, "pause")
            self.assertTrue(K.PAUSE_USD <= led.spent() <= K.STOP_USD)
            again = BG.Ledger(path, Path(d) / "state.json")
            again.approve("past_80", "test")
            self.assertEqual(again.reserve(K.STOP_USD - again.spent() + 0.01)[0], "stop")

    def test_limits_and_the_model_rule(self):
        self.assertEqual((BG.Ledger("x", "y").pause_at, BG.Ledger("x", "y").cap), (18.0, 20.0))
        for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY"):
            os.environ.setdefault(k, "stub")
        self.assertEqual(K.blocking([m for m, v in CM.check(lambda u, h: 200).items() if v["available"]]), [])
        self.assertEqual(K.blocking([m for m, v in CM.check(lambda u, h: 404 if "carbon" in u else 200).items() if v["available"]]), ["gemini-4-carbon"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
