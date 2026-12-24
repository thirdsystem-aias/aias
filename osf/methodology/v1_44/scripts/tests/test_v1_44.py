#!/usr/bin/env python3
"""Tests of v1.44 on made-up answers. Every socket is blocked and no key is read.
Run: python3 osf/methodology/v1_44/scripts/tests/test_v1_44.py"""
import csv
import json
import re
import socket
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from datetime import datetime, timedelta, timezone
from functools import partial
from pathlib import Path
from types import SimpleNamespace as NS
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))


def _blocked(*a, **k):
    raise AssertionError("network blocked in tests")


socket.socket.connect = _blocked
socket.create_connection = _blocked

import numpy as np                  # noqa: E402

import _fork_v1_44 as FK            # noqa: E402
import acquire_v1_44 as AQ          # noqa: E402
import budget_v1_44 as BG           # noqa: E402
import build_v1_44 as BD            # noqa: E402
import check_models_v1_44 as CM     # noqa: E402
import config_v1_44 as K            # noqa: E402
import power_v1_44 as PW            # noqa: E402
import reader_v1_44 as RD           # noqa: E402
import score_v1_44 as S             # noqa: E402
import stats_v1_44 as T             # noqa: E402

PROBES = [json.loads(x) for x in (K.PREREG / "probes_v1_44.jsonl").read_text(encoding="utf-8").splitlines()]
BANK = [p for p in PROBES if p["frame_id"] == "bank"]
SIX, UNITS, NAME = S.read(K.PREREG / "six_v1_44.csv"), S.registry(), S.brand_names()
quiet = lambda *_: None             # noqa: E731


def runs(p, m):
    """The runs in which model m is asked question p."""
    return [r for ph, _, r in K.BLOCKS if ph == p["phase"] and K.asked(m, p, r)]


def answers(seed=1, same=True, skip=lambda m, c, q, r: False, day_same=True):
    """Made-up codes of a whole collection. The jumps on the 24 are v0.68's own (same=True) or none; those on the six are v0.68's (day_same=True) or none."""
    rng, rows = np.random.default_rng(seed), []
    X, units = S.six_set()
    for c, (o, n) in zip(K.CATEGORY, X + X[:2]):
        us = units[c]
        a, b = o.mean((1, 2))[:len(us)], n.mean((1, 2))[:len(us)]
        for p in (p for p in PROBES if p["substrate"] == c):
            for m in K.OLD + K.NEW:
                for r in runs(p, m):
                    if skip(m, c, p["probe_id"], r):
                        continue
                    if p["frame_id"] == "six":       # each brand keeps its rate by question, so that the day looks like December
                        i, s = [int(p["probe_id"][-1]) - 1], ([k[0] for k in K.OLD_SEATS] + ["gpt-4o-mini"] + K.NEW).index(m)
                        rate = (o if m in K.OLD or not day_same else n)[:, i[0], [0, 1, 2, 1, 0, 1, 2][s]]
                    else:
                        rate = a if m in K.OLD or not same else b
                    hit = rng.random(len(us)) < rate[:len(us)]
                    rows.append({"category": c, "question": p["probe_id"], "model": m, "run": r, "named": "|".join(u for u, h in zip(us, hit) if h)})
    return rows


class Inputs(unittest.TestCase):
    def test_questions_come_out_again_and_the_text_is_v0_75s(self):
        self.assertEqual(BD.questions(), PROBES)
        src = {p["probe_id"]: p["prompt"] for p in map(json.loads, BD.show(K.V75, K.V75_FILES["probes"]).decode().splitlines())}
        self.assertTrue(all(src[p["probe_id"]] == p["prompt"] for p in BANK))
        self.assertEqual(Counter(p["substrate"] for p in BANK), {c: 24 for c in K.CATEGORY})
        six = {f"{K.V68_SUB[p['substrate']]}-six-{p['probe_id']}": p["prompt"] for p in map(json.loads, BD.show(*K.V68_PROBES).decode().splitlines()) if p["substrate"] in K.V68_SUB}
        self.assertEqual({p["probe_id"]: p["prompt"] for p in PROBES if p["frame_id"] == "six"}, six)
        self.assertEqual({r["question"] for r in SIX}, set(six))

    def test_the_cut_is_balanced(self):
        for c in K.CATEGORY:
            q = [p["levels"] for p in BANK if p["substrate"] == c]
            self.assertEqual(Counter(x["need"] for x in q), {i: 6 for i in range(4)})
            for part in BD.PARTS:
                self.assertEqual(sorted(Counter(x[part] for x in q).values()), [6, 9, 9])
                whole = [n for n in range(4) if len({x[part] for x in q if x["need"] == n}) == 3]
                self.assertEqual(len(whole), 3)
                for n in whole:
                    self.assertEqual(set(Counter(x[part] for x in q if x["need"] == n).values()), {2})

    def test_copies_and_v0_68s_answers(self):
        self.assertEqual((K.PREREG / "brands_v1_44.csv").read_bytes(), BD.brands())
        diff = [(a, b) for a, b in zip(BD.show(K.V75, K.V75_FILES["brands"]).decode().splitlines(), BD.brands().decode().splitlines()) if a != b]
        self.assertEqual([(a.split(",")[1], a.split(",")[5], b.split(",")[5]) for a, b in diff], [("Cetaphil", "0", "1"), ("L'Oréal Paris", "0", "1")])
        self.assertEqual({b["brand"] for b in S.read(K.PREREG / "brands_v1_44.csv") if b["agency_tie"] == "1"}, K.AGENCY)
        self.assertEqual((K.PREREG / "names_v1_44.csv").read_bytes(), BD.names())
        self.assertEqual(json.loads((K.PREREG / "reader_check_v1_44.json").read_text()), BD.parity())
        self.assertEqual([{**r, "run": str(r["run"])} for r in BD.six()], SIX)
        self.assertEqual(set(Counter((r["category"], r["model"]) for r in SIX).values()), {72})

    def test_no_brand_in_a_question_and_every_tie_has_a_brand(self):
        pats = RD.patterns()
        self.assertEqual([p["probe_id"] for p in PROBES if RD.named(p["prompt"], p["substrate"], pats)], [])
        self.assertEqual((K.AGENCY | K.SUPPLY | K.PAST) - set(NAME.values()), set())

    def test_nars_and_rhode_in_any_case(self):
        p = RD.patterns()
        self.assertEqual(RD.named("5. **Nars** - iconic", "v0.21", p), ["NARS"])
        self.assertEqual(RD.named("- **rhode** \u2014 Hailey Bieber's brand", "v0.20", p), ["Rhode"])
        self.assertEqual(RD.named("sold in Rhode Island and in rhode island", "v0.20", p), [])

    def test_answers_still_being_collected_are_out_of_reach(self):
        with self.assertRaises(SystemExit):
            BD.show("v0.75", "osf/v75/data/x")
        for f in HERE.parent.glob("*.py"):
            if f.name not in ("build_v1_44.py", "score_v1_44.py"):      # the first refuses that folder, the second opens it only once v0.75 has verdicts
                self.assertNotIn("v75/data", f.read_text(encoding="utf-8"), f.name)


class Statistics(unittest.TestCase):
    def test_known_values(self):
        rng = np.random.default_rng(0)
        o, n = rng.random((10, 4, 3)), rng.random((10, 4, 3))
        X = [(o, n)] * 3
        self.assertAlmostEqual(T.corr(T.means(X), T.means(X)), 1)
        self.assertAlmostEqual(T.size(T.means(X), [2 * m for m in T.means(X)]), 2)
        self.assertAlmostEqual(T.corr(T.means(X), T.means([(n, o)] * 3)), -1)
        self.assertAlmostEqual(T.gain_of(T.means(X), T.means(X)), 1)                      # the brand's own jump leaves no miss

    def test_reliability_is_the_correlation_of_two_sets_of_questions(self):
        rng = np.random.default_rng(3)
        own = rng.normal(0, 1, (4000, 1))
        D, E = own + rng.normal(0, 2, (4000, 6)), own + rng.normal(0, 2, (4000, 6))
        self.assertAlmostEqual(T.reliability(D, 6)[2], np.corrcoef(D.mean(1), E.mean(1))[0, 1], delta=0.03)

    def test_a_change_of_scale_alone_is_not_confirmed(self):
        """The check with the curve is what stops it: the correlation alone would pass."""
        name = "Fame only, the other way round"
        X, Y, J = PW.world(np.random.default_rng(4), **PW.W[name])
        r = T.test(X, Y, PW.NAMES, J)["H_Same_Jump"]
        self.assertGreater(r["value"], K.TRAVELS)
        self.assertEqual(r["verdict"], "UNDETERMINED")

    def test_pulls_are_the_slopes(self):
        """The formula of the overlap needs how much each statistic moves with one brand's mean jump: compared with a small push."""
        rng = np.random.default_rng(8)
        a, b = [rng.normal(0, 1, 9) for _ in range(3)], [rng.normal(0, 1, 9) for _ in range(3)]
        f, p, h = lambda: np.array([np.arctanh(T.corr(a, b)), T.gain_of(a, b)]), T.pulls(a, b), 1e-6      # noqa: E731
        z = f()
        for side, s in enumerate((a, b)):
            for i in range(27):
                s[i // 9][i % 9] += h
                d = (f() - z) / h
                s[i // 9][i % 9] -= h
                self.assertAlmostEqual(d[0], p["same"][side][i], places=4)
                self.assertAlmostEqual(d[1], p["gain"][side][i], places=4)

    def test_equal_jumps_are_a_tie_whatever_the_rounding(self):
        a, b = [np.array([0.1, 0.3, 0.5, -0.2])] * 3, [np.array([0.1, 0.4, 0.2, -0.3])] * 3
        c = [x + np.array([2e-17, 0, 0, 0]) + 1e-16 * np.array([1, 0, 0, 0]) for x in b]
        for u, v in zip(T.pulls(a, b)["gain"], T.pulls(a, c)["gain"]):
            self.assertTrue(np.allclose(u, v, atol=1e-12))

    def test_the_overlap_is_taken_out_once(self):
        X, Y, J = PW.world(np.random.default_rng(5))
        e = T.with_intervals(X, Y)
        for k in ("same", "gain"):
            self.assertLess(e[k]["hi"] - e[k]["lo"], e[k]["hi_sum"] - e[k]["lo_sum"])
        self.assertEqual((e["bridge"]["lo"], e["bridge"]["hi"]), (e["bridge"]["lo_sum"], e["bridge"]["hi_sum"]))

    def test_no_random_number_in_a_verdict(self):
        X, Y, J = PW.world(np.random.default_rng(5))
        a = T.test(X, Y, PW.NAMES, J)
        np.random.seed(9)
        self.assertEqual(json.dumps(a), json.dumps(T.test(X, Y, PW.NAMES, J)))
        for f in ("stats_v1_44.py", "score_v1_44.py"):
            self.assertNotIn("random.", (HERE.parent / f).read_text(encoding="utf-8").replace("# random.", ""))

    def test_labels(self):
        ok, bad = {"size": 0.5, "x": 0.5}, {"size": 0.5, "x": 0.49}
        v = lambda x, lo, hi: {"value": x, "lo": lo, "hi": hi}      # noqa: E731
        got = [T.label_same(*a, 0.9) for a in ((v(.5, .31, .7), ok, 60), (v(.5, .31, .7), bad, 60), (v(.5, .30, .7), ok, 60), (v(.29, 0, .49), ok, 60), (v(.29, 0, .5), ok, 60), (v(.4, 0, .45), ok, 60), (v(.9, .8, 1), ok, 39), (v(np.nan, 0, 1), ok, 60))]
        self.assertEqual(got, ["CONFIRMED", "UNDETERMINED", "UNDETERMINED", "FALSIFIED", "UNDETERMINED", "UNDETERMINED", "UNDETERMINED", "UNDETERMINED"])
        low = (v(.1, -.1, .4), ok, 60)
        self.assertEqual([T.label_same(*low, d) for d in (0.70, 0.69, np.nan)], ["FALSIFIED", "UNDETERMINED", "UNDETERMINED"])
        self.assertEqual([T.note_same(*low, d) for d in (0.70, 0.69)], [None, "the date can't be ruled out"])
        fame = {"size": 0.6, T.CURVE: 0.2}
        self.assertEqual(T.label_same(v(.7, .5, .8), fame, 60, .9), "UNDETERMINED")
        self.assertIn("older rate alone may explain", T.note_same(v(.7, .5, .8), fame, 60, .9))
        self.assertIsNone(T.note_same(v(.7, .5, .8), {**fame, "size": 0.4}, 60, .9))
        self.assertEqual([T.label_bridge(v(*x), 60) for x in ((.7, .51, .8), (.7, .5, .8), (.6, .4, .69), (.6, .4, .7))], ["CONFIRMED", "UNDETERMINED", "FALSIFIED", "UNDETERMINED"])
        self.assertEqual([T.label_gain(v(*x), 60) for x in ((.2, .01, .4), (.2, 0, .4), (.09, -.1, .19), (.09, -.1, .2), (.15, .1, .19))], ["CONFIRMED", "UNDETERMINED", "FALSIFIED", "UNDETERMINED", "UNDETERMINED"])


class Scoring(unittest.TestCase):
    def test_both_directions(self):
        r, t = S.score(answers(), SIX)
        self.assertEqual([r[h]["verdict"] for h in S.HYPOTHESES], ["CONFIRMED"] * 3)
        self.assertEqual((len(t), sum(x["tie"] for x in t)), (72, 11))
        self.assertEqual([x["tie"] for x in t if x["brand"] in ("Cetaphil", "L'Oréal Paris")], [1, 1])
        self.assertTrue(all(bool(x["tie_note"]) == bool(x["tie"]) for x in t))      # every mark says what stands behind it, and when
        full, less = r["H_Same_Jump"]["brands"], r["S_Without_brands_with_a_tie"]["brands"]
        self.assertEqual(full - less, sum(x["tie"] and x["in_the_tests"] for x in t))
        self.assertGreater(r["H_Same_Jump"]["six_in_december_with_six_on_the_day"], K.SAME_DAY)
        r, _ = S.score(answers(same=False), SIX)
        self.assertEqual([r[h]["verdict"] for h in ("H_Same_Jump", "H_Old_Bridge_Helps")], ["FALSIFIED"] * 2)
        self.assertNotEqual(r["H_Bridge_24"]["verdict"], "CONFIRMED")
        json.dumps(r)
        r, _ = S.score(answers(same=False, day_same=False), SIX)      # the jumps are gone on the six too: the date may have done it
        self.assertEqual((r["H_Same_Jump"]["verdict"], r["H_Same_Jump"]["note"]), ("UNDETERMINED", "the date can't be ruled out"))
        r, _ = S.score(answers(same=False, skip=lambda m, c, q, k: m == "gpt-6-astra" and "-six-" in q), SIX)      # no six on the day: no FALSIFIED
        self.assertEqual(r["H_Same_Jump"]["verdict"], "UNDETERMINED")

    def test_missing_answers(self):
        r, _ = S.score(answers(skip=lambda m, c, q, k: m == "gpt-4o"), SIX)
        self.assertEqual(r["older_seats"][1], "gpt-4o-mini")
        self.assertNotIn("S_With_GPT_4o_mini_in_OpenAIs_seat", r)
        r, _ = S.score(answers(skip=lambda m, c, q, k: m == "gpt-6-astra" and "bank" in q and q[-1] == "0"), SIX)
        self.assertEqual({r[h]["verdict"] for h in S.HYPOTHESES}, {"UNDETERMINED"})
        r, _ = S.score(answers(skip=lambda m, c, q, k: k >= 3), SIX)      # a stop after the third block empties no seat
        self.assertEqual((r["older_seats"], r["H_Same_Jump"]["verdict"]), (["claude-opus-4-5", "gpt-4o", "gemini-2.5-flash-lite"], "CONFIRMED"))
        few = {p["probe_id"] for p in BANK if p["substrate"] == "v0.21"}
        r, _ = S.score(answers(skip=lambda m, c, q, k: m == "gemini-4-carbon" and q in sorted(few)[:4]), SIX)
        self.assertEqual((r["questions_that_count"]["makeup"], r["H_Same_Jump"]["verdict"]), (20, "CONFIRMED"))
        r, _ = S.score(answers(skip=lambda m, c, q, k: m == "gemini-4-carbon" and q in sorted(few)[:5]), SIX)
        self.assertEqual(r["H_Same_Jump"]["verdict"], "UNDETERMINED")
        r, _ = S.score(answers(skip=lambda m, c, q, k: c in K.KEPT), SIX)      # the two kept categories don't touch a verdict
        self.assertEqual(r["H_Same_Jump"]["verdict"], "CONFIRMED")

    def test_later(self):
        rows = answers()
        v75 = [{**r, "run": k} for r in answers(seed=2) if r["model"] in K.NEW for k in (1, 2, 3)]
        full = [{"category": p["substrate"], "question": p["probe_id"], "model": m, "run": 1, "named": UNITS[p["substrate"]][0]} for p in BANK if p["substrate"] in K.KEPT for m in K.NEW]
        r = S.later(rows, v75 + full)
        self.assertGreater(r["jumps_same_day_with_jumps_using_v0_75"], 0.8)
        self.assertEqual(r["hotels"]["questions"], 24)


class FakeBatches:
    """Message Batches client; `write(prompt, model)` gives the text of an answer."""
    def __init__(self, out_tokens, write):
        self.messages, self.batches, self.out, self.sent, self.write = self, self, out_tokens, {}, write

    def create(self, requests):
        bid = f"b{len(self.sent)}-{id(self)}"
        self.sent[bid] = requests
        return NS(id=bid)

    def retrieve(self, bid):
        return NS(id=bid, processing_status="ended", ended_at=None)

    def results(self, bid):
        for r in self.sent[bid]:
            p = r["params"]
            m = NS(content=[NS(type="text", text=self.write(p["messages"][0]["content"], p["model"]))], usage=NS(input_tokens=80, output_tokens=self.out(p["model"], p["messages"][0]["content"])), model=p["model"], stop_reason="end_turn")
            yield NS(custom_id=r["custom_id"], result=NS(type="succeeded", message=m))


COST = json.loads((K.PREREG / "cost_estimate_v1_44.json").read_text())
CAT = {p["prompt"]: p["substrate"] for p in PROBES}
TOK = {r["model"]: r["tokens_out_v0_68"] for r in COST["rows"]}
length = lambda q: lambda m, prompt: TOK[m]["spirits" if CAT[prompt] == "v0.23" else "others"][q]      # 0: v0.68's mean, 1: its 90th percentile


class Collection(unittest.TestCase):
    def test_fork_regenerates_and_calls_are_v0_68s(self):
        for n, t in FK.generate().items():
            self.assertEqual((HERE.parent / n).read_text(encoding="utf-8"), t, n)
        mine, src = (HERE.parent / "acquire_v1_44.py").read_text(encoding="utf-8"), FK.src(FK.V68 + "acquire_v0_68.py")

        def fn(t, name):
            i = t.index(f"\ndef {name}(")
            return t[i:t.find("\n\n\n", i)]
        for name in ("call_anthropic_current", "call_openai_current", "call_google_current", "_call_with_retry", "_record", "send_call",
                     "anthropic_params", "parse_anthropic_blocks", "_batch_message_out", "_finish_batch", "prereg_guard", "run_sync", "served_ok", "run_collection", "done_ids"):
            self.assertEqual(fn(src, name), fn(mine, name), name)

    def go(self, d, tokens, fail=lambda s: False, write=lambda prompt, model: "CeraVe."):
        path = Path(d) / "raw.jsonl"
        cl, led = FakeBatches(tokens, write), BG.Ledger(path, Path(d) / "state.json")

        def fake(spec):
            m = spec["model"]["model_id"]
            if fail(spec):
                return AQ._record(spec, None, "error", "transient: stub", 3, False, AQ._now(), AQ._now(), [])
            out = {"text": write(spec["prompt"], m), "served_model": m, "tokens_in": 80, "tokens_out": tokens(m, spec["prompt"])}
            return AQ._record(spec, out, "ok", None, 1, False, AQ._now(), AQ._now(), [AQ._part(out, "standard", "S0")])
        runners = {"batch": partial(AQ.run_anthropic_batch, client=cl, poll=0, sleep=quiet, journal=Path(d) / "j.jsonl"), "standard": partial(AQ.run_sync, sender=fake, sleep=quiet)}
        return AQ.run_collection(AQ.build_specs(PROBES), led, path, runners, log=quiet), led, path

    def test_which_model_is_asked_what(self):
        specs = AQ.build_specs(PROBES)
        self.assertEqual(len(specs), K.N_CALLS)
        n = Counter((s["model"]["model_id"], s["substrate"]) for s in specs)
        for m in K.OLD:
            self.assertEqual([n[(m, c)] for c in K.CATEGORY], [90] * 3 + [24] * 2)
        for m in K.NEW:
            self.assertEqual([n[(m, c)] for c in K.CATEGORY], [36] * 3 + [0] * 2)
        for side, m in (("old", K.OLD[0]), ("new", K.NEW[0])):
            self.assertEqual((len(runs(BANK[0], m)), len(runs(PROBES[-1], m))), (K.RUNS_24[side], K.RUNS_SIX[side]))
        last = {b: {s["model"]["model_id"] for s in specs if s["block"] == b} for b in range(5)}
        self.assertEqual([(bool(last[b] & set(K.OLD)), bool(last[b] & set(K.NEW))) for b in range(5)], [(True, True), (True, False), (True, False), (False, True), (True, False)])
        self.assertEqual({s["substrate"] for s in specs if s["block"] == 2}, set(K.KEPT))

    def test_rehearsal_from_made_up_text_to_verdicts(self):
        """Made-up answers in several layouts go through the collector, the reader and the scorer."""
        rng = np.random.default_rng(6)
        X, _ = S.six_set()
        rate = {c: (o.mean((1, 2)), n.mean((1, 2))) for c, (o, n) in zip(K.TESTED, X)}
        lay = ["1. **{}**: good value.\n", "- {}\u2122 is worth a look\n", "| {} | $$ |\n", "You could also try {}, which many like. "]

        def write(prompt, model):
            c = CAT[prompt]
            p = rate[c][int(model in K.NEW)] if c in rate else np.full(len(UNITS[c]), 0.3)
            names = [NAME[(c, u)] for u, h in zip(UNITS[c], rng.random(len(UNITS[c])) < p) if h]
            t = lay[rng.integers(4)]
            return "Here are some options.\n" + "".join(t.format(x) for x in names)
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, length(0), write=write)
            self.assertEqual(st, "done")
            self.assertAlmostEqual(led.spent(), COST["total"]["expected"], delta=0.35)
            raw = [json.loads(x) for x in path.read_text().splitlines()]
        rows, wrong = S.code(raw, PROBES)
        self.assertEqual((len(rows), wrong), (K.N_CALLS, []))
        text = {r["call_id"]: r["text"] for r in raw}
        bad = [r["call_id"] for r in rows if any((NAME[(r["category"], u)] in text[r["call_id"]]) and u not in r["named"].split("|") and u != "HOT18" for u in UNITS[r["category"]])]      # AKA alone is a word; it counts as "AKA Hotel" only
        self.assertEqual(bad, [])
        r, t = S.score(rows, SIX)
        self.assertEqual([r[h]["verdict"] for h in S.HYPOTHESES], ["CONFIRMED"] * 3)

    def test_resume_sends_nothing_twice(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, lambda m, q: 300, fail=lambda s: s["model"]["model_id"] == "gpt-4o" and s["run"] == 2)
            self.assertEqual((st, len(AQ.done_ids(path))), ("done", K.N_CALLS - 90))
            n = len(path.read_text().splitlines())
            st, led, path = self.go(d, lambda m, q: 300)
            self.assertEqual((st, len(AQ.done_ids(path)), len(path.read_text().splitlines()) - n), ("done", K.N_CALLS, 90))

    def test_high_cost_pauses_and_a_runaway_never_passes_the_stop(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, lambda m, q: 6000)
            self.assertIn(st, ("pause", "stop"))
            self.assertLessEqual(led.spent(), K.STOP_USD)
            led = BG.Ledger(path, Path(d) / "state.json")
            led.approve("past_80", "test")
            st, led, path = self.go(d, lambda m, q: 6000)
            self.assertEqual(st, "stop")
            self.assertLessEqual(led.spent(), K.STOP_USD)
        self.assertLess(K.STOP_USD, 25)

    def test_the_high_case_fits_the_stop(self):
        """Every answer as long as v0.68's 90th percentile: it pauses at $20, and with the author's word it finishes under $24."""
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, length(1))
            self.assertEqual(st, "pause")
            led.approve("past_80", "test")
            st, led, path = self.go(d, length(1))
            self.assertEqual((st, len(AQ.done_ids(path))), ("done", K.N_CALLS))
            self.assertLess(led.spent(), K.STOP_USD)
            self.assertAlmostEqual(led.spent(), COST["total"]["high"], delta=0.35)

    def test_a_stop_cuts_repeats_only(self):
        """Every answer 12% longer than in the high case: past the stop. The first three blocks are complete, so every test can be scored."""
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, lambda m, q: int(1.12 * length(1)(m, q)))
            led.approve("past_80", "test")
            st, led, path = self.go(d, lambda m, q: int(1.12 * length(1)(m, q)))
            self.assertEqual(st, "stop")
            self.assertLessEqual(led.spent(), K.STOP_USD)
            got = Counter(tuple(c.split("|")[i] for i in (1, 5)) for c in AQ.done_ids(path))
            self.assertEqual((got[("B", "1")], got[("B", "2")], got[("K", "1")]), (90 * 7, 90 * 4, 48 * 4))
            self.assertLess(got[("B", "4")], 90 * 4)

    def test_model_check_and_the_seat_rule(self):
        import os
        for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY"):
            os.environ.setdefault(k, "stub")
        gone = lambda *g: (lambda url, h: 404 if url.rsplit("/", 1)[1] in g else 200)      # noqa: E731
        ok = lambda g: K.blocking([m for m, v in CM.check(g).items() if v["available"]])      # noqa: E731
        self.assertEqual(ok(gone()), [])
        self.assertEqual(ok(gone("gpt-4o")), [])
        self.assertEqual(ok(gone("gpt-4o", "gpt-4o-mini")), ["gpt-4o or gpt-4o-mini"])
        self.assertEqual(ok(gone("gemini-2.5-flash-lite")), ["gemini-2.5-flash-lite"])
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.json"
            for t in (None, "2026-12-20T00:00:00+00:00"):
                p.write_text(json.dumps({"models": CM.check(gone()), "served_check_utc": t}))
                with self.assertRaises(SystemExit):
                    AQ.availability_guard(p)
            p.write_text(json.dumps({"models": CM.check(gone()), "served_check_utc": AQ._now()}))
            self.assertEqual(len(AQ.availability_guard(p)), 7)

    def test_nothing_runs_without_the_lock_and_the_window(self):
        with mock.patch.object(AQ, "other_collection_guard", lambda: None):
            with self.assertRaises(SystemExit):
                AQ.window_open_guard(datetime(2026, 12, 27, tzinfo=timezone.utc))
            with self.assertRaises(SystemExit):
                AQ.window_open_guard(datetime(2027, 1, 11, 6, tzinfo=timezone.utc))
        self.assertLess(K.WINDOW_HARD_END + timedelta(hours=24), datetime(2027, 1, 14, tzinfo=timezone.utc))
        self.assertEqual(AQ.WINDOW_HOURS, 24)
        self.assertTrue(AQ.PAID_COLLECTION.search("python acquire_v1_44.py --collect"))


class Text(unittest.TestCase):
    def test_the_registration_prints_what_the_files_hold(self):
        t = (K.PREREG / "PRE_REGISTRATION_v1_44.md").read_text(encoding="utf-8")
        J = lambda n: json.loads((K.PREREG / n).read_text(encoding="utf-8"))      # noqa: E731
        z = lambda x: f"{x:.2f}".replace("-0.00", "0.00")      # noqa: E731
        W = J("power_v1_44.json")
        cell = lambda x: f"{x['CONFIRMED']:.0%} / {x['UNDETERMINED']:.0%} / {x['FALSIFIED']:.0%}"      # noqa: E731
        for name in W["tables"]["main"]:
            a, b, g = (W["rows"][name][h] for h in S.HYPOTHESES)
            self.assertIn(f"| {name} | {z(a['mean'])} | {cell(a)} | {a['CONFIRMED_without_the_checks']:.0%} | {z(b['mean'])} | {cell(b)} | {g['mean']:.0%} | {cell(g)} |", t)
        for table in ("simple", "date", "shared"):
            for name in W["tables"][table]:
                a = W["rows"][name][S.HYPOTHESES[0]]
                self.assertIn(f"| {name} | {z(a['mean'])} | {cell(a)} |", t)
        c = J("cost_estimate_v1_44.json")
        for r in c["rows"]:
            self.assertIn(f"${r['usd']['low']:.2f} | ${r['usd']['expected']:.2f} | ${r['usd']['high']:.2f} |", t)
        self.assertIn(f"${c['total']['low']:.2f} low, ${c['total']['expected']:.2f} expected, ${c['total']['high']:.2f} high", t)
        L = J("archive_look_v1_44.json")
        for x in (*L["reliability_of_jumps"].values(), L["jumps_from_three_questions_against_the_other_three"]["median_of_ten_splits"], *L["reliability_of_jumps_from_six_by_category"].values()):
            self.assertIn(f"{x:.2f}", t)
        v = subprocess.run(["git", "show", "v0.68-prereg-r1:osf/v68/prereg/PRE_REGISTRATION_v0_68.md"], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout
        coi = re.search(r"\*\*Conflict of interest\.\*\* (.*?)\n", v).group(1)
        self.assertIn(coi, t)
        w = subprocess.run(["git", "show", "v0.75-prereg-r1:osf/v75/prereg/PRE_REGISTRATION_v0_75.md"], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout
        for start in ("*Skincare and makeup.*", "*Premium spirits.*", "Samsung Electronics had no role in the design, conduct, analysis, or"):
            self.assertIn(re.search(re.escape(start) + r".*", w).group(0), t)
        for ref, text in (("f2f076fa149f1771435e8850cd985a403a152c67:osf/methodology/v1_39/prereg/PRE_REGISTRATION_v1_39.md", "Cheil Worldwide, a Samsung affiliate, sells AI-visibility services."), ("v0.75-prereg-r1:osf/v75/prereg/PRE_REGISTRATION_v0_75.md", "Hotel Shilla runs hotels outside the registry.")):
            self.assertIn(text, subprocess.run(["git", "show", ref], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout)
            self.assertIn(text, t)


if __name__ == "__main__":
    unittest.main(verbosity=1)
