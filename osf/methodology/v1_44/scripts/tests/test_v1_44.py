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
SIX, UNITS, NAME = S.read(K.PREREG / "six_v1_44.csv"), S.registry(), S.brand_names()
quiet = lambda *_: None             # noqa: E731


def answers(seed=1, same=True, skip=lambda m, c, q, r: False):
    """Made-up codes of a whole collection. The jumps are v0.68's own (same=True) or none."""
    rng, rows = np.random.default_rng(seed), []
    X, units = S.six_set()
    for c, (o, n) in zip(K.CATEGORY, X + X[:2]):
        us = units[c]
        a, b = o.mean((1, 2))[:len(us)], (n if same else o).mean((1, 2))[:len(us)]
        for p in (p for p in PROBES if p["substrate"] == c):
            for m in K.OLD + K.NEW:
                for r in range(1, K.RUNS + 1):
                    if K.asked(m, c, r) and not skip(m, c, p["probe_id"], r):
                        hit = rng.random(len(us)) < (a if m in K.OLD else b)
                        rows.append({"category": c, "question": p["probe_id"], "model": m, "run": r, "named": "|".join(u for u, h in zip(us, hit) if h)})
    return rows


class Inputs(unittest.TestCase):
    def test_questions_come_out_again_and_the_text_is_v0_75s(self):
        self.assertEqual(BD.questions(), PROBES)
        src = {p["probe_id"]: p["prompt"] for p in map(json.loads, BD.show(K.V75, K.V75_FILES["probes"]).decode().splitlines())}
        self.assertTrue(all(src[p["probe_id"]] == p["prompt"] for p in PROBES))
        self.assertEqual(Counter(p["substrate"] for p in PROBES), {c: 24 for c in K.CATEGORY})

    def test_the_cut_is_balanced(self):
        for c in K.CATEGORY:
            q = [p["levels"] for p in PROBES if p["substrate"] == c]
            self.assertEqual(Counter(x["need"] for x in q), {i: 6 for i in range(4)})
            for part in BD.PARTS:
                self.assertEqual(sorted(Counter(x[part] for x in q).values()), [6, 9, 9])
                whole = [n for n in range(4) if len({x[part] for x in q if x["need"] == n}) == 3]
                self.assertEqual(len(whole), 3)
                for n in whole:
                    self.assertEqual(set(Counter(x[part] for x in q if x["need"] == n).values()), {2})

    def test_copies_and_v0_68s_answers(self):
        self.assertEqual((K.PREREG / "brands_v1_44.csv").read_bytes(), BD.show(K.V75, K.V75_FILES["brands"]))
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
            if f.name not in ("build_v1_44.py", "score_v1_44.py"):
                self.assertNotIn("v75/data", f.read_text(encoding="utf-8"), f.name)


class Statistics(unittest.TestCase):
    def test_known_values(self):
        rng = np.random.default_rng(0)
        o, n = rng.random((10, 4, 3)), rng.random((10, 4, 3))
        X = [(o, n)] * 3
        self.assertAlmostEqual(T.corr(T.means(X), T.means(X)), 1)
        self.assertAlmostEqual(T.size(T.means(X), [2 * m for m in T.means(X)]), 2)
        self.assertAlmostEqual(T.corr(T.means(X), T.means([(n, o)] * 3)), -1)
        self.assertAlmostEqual(T.gain(X, X), 1)                      # the brand's own jump leaves no miss

    def test_reliability_is_the_correlation_of_two_sets_of_questions(self):
        rng = np.random.default_rng(3)
        own = rng.normal(0, 1, (4000, 1))
        D, E = own + rng.normal(0, 2, (4000, 6)), own + rng.normal(0, 2, (4000, 6))
        self.assertAlmostEqual(T.reliability(D, 6)[2], np.corrcoef(D.mean(1), E.mean(1))[0, 1], delta=0.03)

    def test_a_change_of_scale_alone_is_not_confirmed(self):
        """The check with the curve is what stops it: the correlation alone would pass."""
        name = "Fame only, the other way round"
        X, Y = PW.world(np.random.default_rng(4), **PW.W[name])
        r = T.test(X, Y, PW.NAMES)["H_Same_Jump"]
        self.assertGreater(r["value"], K.TRAVELS)
        self.assertEqual(r["verdict"], "UNDETERMINED")

    def test_no_random_number_in_a_verdict(self):
        X, Y = PW.world(np.random.default_rng(5))
        a = T.test(X, Y, PW.NAMES)
        np.random.seed(9)
        self.assertEqual(json.dumps(a), json.dumps(T.test(X, Y, PW.NAMES)))
        for f in ("stats_v1_44.py", "score_v1_44.py"):
            self.assertNotIn("random.", (HERE.parent / f).read_text(encoding="utf-8").replace("# random.", ""))

    def test_labels(self):
        ok, bad = {"size": 0.5, "x": 0.5}, {"size": 0.5, "x": 0.49}
        v = lambda x, lo, hi: {"value": x, "lo": lo, "hi": hi}      # noqa: E731
        got = [T.label_same(*a) for a in ((v(.5, .31, .7), ok, 60), (v(.5, .31, .7), bad, 60), (v(.5, .30, .7), ok, 60), (v(.29, 0, .49), ok, 60), (v(.29, 0, .5), ok, 60), (v(.4, 0, .45), ok, 60), (v(.9, .8, 1), ok, 39), (v(np.nan, 0, 1), ok, 60))]
        self.assertEqual(got, ["CONFIRMED", "UNDETERMINED", "UNDETERMINED", "FALSIFIED", "UNDETERMINED", "UNDETERMINED", "UNDETERMINED", "UNDETERMINED"])
        self.assertEqual([T.label_bridge(v(*x), 60) for x in ((.7, .51, .8), (.7, .5, .8), (.6, .4, .69), (.6, .4, .7))], ["CONFIRMED", "UNDETERMINED", "FALSIFIED", "UNDETERMINED"])
        self.assertEqual([T.label_gain(v(*x), 60) for x in ((.2, .01, .4), (.2, 0, .4), (.09, -.1, .19), (.09, -.1, .2), (.15, .1, .19))], ["CONFIRMED", "UNDETERMINED", "FALSIFIED", "UNDETERMINED", "UNDETERMINED"])


class Scoring(unittest.TestCase):
    def test_both_directions(self):
        r, t = S.score(answers(), SIX)
        self.assertEqual([r[h]["verdict"] for h in S.HYPOTHESES], ["CONFIRMED"] * 3)
        self.assertEqual((len(t), sum(x["tie"] for x in t)), (72, 10))
        r, _ = S.score(answers(same=False), SIX)
        self.assertEqual([r[h]["verdict"] for h in S.HYPOTHESES], ["FALSIFIED"] * 3)
        json.dumps(r)

    def test_missing_answers(self):
        r, _ = S.score(answers(skip=lambda m, c, q, k: m == "gpt-4o"), SIX)
        self.assertEqual(r["older_seats"][1], "gpt-4o-mini")
        self.assertNotIn("S_With_GPT_4o_mini_in_OpenAIs_seat", r)
        r, _ = S.score(answers(skip=lambda m, c, q, k: m == "gpt-6-astra" and k == 2), SIX)
        self.assertEqual({r[h]["verdict"] for h in S.HYPOTHESES}, {"UNDETERMINED"})
        few = {p["probe_id"] for p in PROBES if p["substrate"] == "v0.21"}
        r, _ = S.score(answers(skip=lambda m, c, q, k: m == "gemini-4-carbon" and q in sorted(few)[:4]), SIX)
        self.assertEqual((r["questions_that_count"]["makeup"], r["H_Same_Jump"]["verdict"]), (20, "CONFIRMED"))
        r, _ = S.score(answers(skip=lambda m, c, q, k: m == "gemini-4-carbon" and q in sorted(few)[:5]), SIX)
        self.assertEqual(r["H_Same_Jump"]["verdict"], "UNDETERMINED")
        r, _ = S.score(answers(skip=lambda m, c, q, k: c in K.KEPT), SIX)      # the two kept categories don't touch a verdict
        self.assertEqual(r["H_Same_Jump"]["verdict"], "CONFIRMED")

    def test_later(self):
        rows = answers()
        v75 = [{**r, "run": k} for r in answers(seed=2) if r["model"] in K.NEW for k in (1, 2, 3)]
        full = [{"category": p["substrate"], "question": p["probe_id"], "model": m, "run": 1, "named": UNITS[p["substrate"]][0]} for p in PROBES if p["substrate"] in K.KEPT for m in K.NEW]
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
            m = NS(content=[NS(type="text", text=self.write(p["messages"][0]["content"], p["model"]))], usage=NS(input_tokens=80, output_tokens=self.out(p["model"])), model=p["model"], stop_reason="end_turn")
            yield NS(custom_id=r["custom_id"], result=NS(type="succeeded", message=m))


TOK = {r["model"]: r["output_tokens"] for r in json.loads((K.PREREG / "cost_estimate_v1_44.json").read_text())["rows"]}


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
            out = {"text": write(spec["prompt"], m), "served_model": m, "tokens_in": 80, "tokens_out": tokens(m)}
            return AQ._record(spec, out, "ok", None, 1, False, AQ._now(), AQ._now(), [AQ._part(out, "standard", "S0")])
        runners = {"batch": partial(AQ.run_anthropic_batch, client=cl, poll=0, sleep=quiet, journal=Path(d) / "j.jsonl"), "standard": partial(AQ.run_sync, sender=fake, sleep=quiet)}
        return AQ.run_collection(AQ.build_specs(PROBES), led, path, runners, log=quiet), led, path

    def test_which_model_is_asked_what(self):
        specs = AQ.build_specs(PROBES)
        self.assertEqual(len(specs), K.N_CALLS)
        n = Counter((s["model"]["model_id"], s["substrate"]) for s in specs)
        for m in K.OLD:
            self.assertEqual([n[(m, c)] for c in K.CATEGORY], [72] * 5)
        for m in K.NEW:
            self.assertEqual([n[(m, c)] for c in K.CATEGORY], [48] * 3 + [0] * 2)

    def test_rehearsal_from_made_up_text_to_verdicts(self):
        """Made-up answers in several layouts go through the collector, the reader and the scorer."""
        rng = np.random.default_rng(6)
        X, _ = S.six_set()
        rate = {c: (o.mean((1, 2)), n.mean((1, 2))) for c, (o, n) in zip(K.TESTED, X)}
        cat = {p["prompt"]: p["substrate"] for p in PROBES}
        lay = ["1. **{}**: good value.\n", "- {}\u2122 is worth a look\n", "| {} | $$ |\n", "You could also try {}, which many like. "]

        def write(prompt, model):
            c = cat[prompt]
            p = rate[c][int(model in K.NEW)] if c in rate else np.full(len(UNITS[c]), 0.3)
            names = [NAME[(c, u)] for u, h in zip(UNITS[c], rng.random(len(UNITS[c])) < p) if h]
            t = lay[rng.integers(4)]
            return "Here are some options.\n" + "".join(t.format(x) for x in names)
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, lambda m: TOK[m]["expected"], write=write)
            self.assertEqual(st, "done")
            self.assertLess(led.spent(), K.PAUSE_USD)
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
            st, led, path = self.go(d, lambda m: 300, fail=lambda s: s["model"]["model_id"] == "gpt-4o" and s["run"] == 2)
            self.assertEqual((st, len(AQ.done_ids(path))), ("done", K.N_CALLS - 120))
            n = len(path.read_text().splitlines())
            st, led, path = self.go(d, lambda m: 300)
            self.assertEqual((st, len(AQ.done_ids(path)), len(path.read_text().splitlines()) - n), ("done", K.N_CALLS, 120))

    def test_high_cost_pauses_and_a_runaway_never_passes_the_stop(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, lambda m: 6000)
            self.assertIn(st, ("pause", "stop"))
            self.assertLessEqual(led.spent(), K.STOP_USD)
            led = BG.Ledger(path, Path(d) / "state.json")
            led.approve("past_80", "test")
            st, led, path = self.go(d, lambda m: 6000)
            self.assertEqual(st, "stop")
            self.assertLessEqual(led.spent(), K.STOP_USD)
        self.assertLess(K.STOP_USD, 25)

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
        for name, r in J("power_v1_44.json")["rows"].items():
            a, b, g = (r[h] for h in S.HYPOTHESES)
            cell = lambda x: f"{x['CONFIRMED']:.0%} / {x['UNDETERMINED']:.0%} / {x['FALSIFIED']:.0%}"      # noqa: E731
            self.assertIn(f"| {name} | {z(a['mean'])} | {cell(a)} | {a['CONFIRMED_without_the_checks']:.0%} | {z(b['mean'])} | {cell(b)} | {g['mean']:.0%} | {cell(g)} |", t)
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


if __name__ == "__main__":
    unittest.main(verbosity=1)
