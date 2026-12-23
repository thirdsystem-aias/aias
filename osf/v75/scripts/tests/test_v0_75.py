#!/usr/bin/env python3
"""Tests of the question study on made-up answers. Every socket is blocked and no key is read.
Run: python3 osf/v75/scripts/tests/test_v0_75.py"""
import itertools
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import unicodedata as U
import unittest
import warnings
from collections import Counter
from datetime import datetime, timedelta, timezone
from functools import partial
from pathlib import Path
from types import SimpleNamespace as NS

warnings.simplefilter("ignore")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))


def _blocked(*a, **k):
    raise AssertionError("network blocked in tests")


socket.socket.connect = _blocked
socket.create_connection = _blocked

import numpy as np                     # noqa: E402

import _fork_v0_75 as FK              # noqa: E402
import acquire_v0_75 as AQ            # noqa: E402
import budget_v0_75 as BG             # noqa: E402
import build_questions_v0_75 as BQ    # noqa: E402
import check_models_v0_75 as CM       # noqa: E402
import config_v0_75 as K              # noqa: E402
import power_v0_75 as PW              # noqa: E402
import score_v0_75 as S               # noqa: E402

PROBES, BR, PATS = PW.QS, PW.BR, S.patterns()
NAMES = S.read(K.PREREG / "names_v0_75.csv")
EMPLOYER = re.search(r"Creative and Governance, at (\w+)", (K.PREREG / "PRE_REGISTRATION_v0_75.md").read_text(encoding="utf-8")).group(1)      # named in the Declarations only
WORLD = dict(zip(("typical", "little", "more", "other", "author_little", "author_more", "author_other", "matters", "decides", "uneven"), (w[1:] for w in PW.WORLDS)))
quiet = lambda *_: None                # noqa: E731
rng = np.random.default_rng
unit = lambda c, n: next(b["unit"] for b in BR if (b["category"], b["brand"]) == (c, n))      # noqa: E731


class Frozen(unittest.TestCase):
    def test_brands_and_questions_come_out_again(self):
        self.assertEqual([{k: str(v) for k, v in r.items()} for r in BQ.brands()], BR)
        self.assertEqual(BQ.questions(), PROBES)
        self.assertEqual((len(BR), sum(b["judged"] == "1" for b in BR)), (115, 113))
        self.assertEqual({b["brand"] for b in BR if b["judged"] == "0"}, {"Esurance", "Sentry Insurance"})

    def test_the_draw_is_balanced(self):
        for c in K.CATEGORIES:
            lv = [q["levels"] for q in PROBES if q["substrate"] == c and q["frame_id"] == "bank"]
            self.assertEqual((len(lv), len({tuple(x.values()) for x in lv})), (36, 36))
            for f, g in itertools.combinations(K.FACTORS, 2):
                n = Counter((x[f], x[g]) for x in lv)
                self.assertEqual((len(n), len(set(n.values()))), (len(K.GRID[f]) * len(K.GRID[g]), 1), (c, f, g))

    def test_the_six_are_the_ones_in_use(self):
        old = {p["prompt"] for p in map(json.loads, filter(str.strip, (K.ROOT / "osf/v45/prereg/probes_v0_45.jsonl").read_text(encoding="utf-8").splitlines())) if p["phase"] == "B"}
        for c in ("v0.20", "v0.21", "v0.23"):
            six = [q["prompt"] for q in PROBES if q["substrate"] == c and q["frame_id"] == "six"]
            self.assertEqual((len(six), set(six) <= old), (6, True))

    def test_no_brand_of_the_employers_group_and_no_brand_in_a_question(self):
        low = " ".join(b["brand"] for b in BR).lower()
        for x in (EMPLOYER.lower(), "harman", "akg", "jbl", "denon", "marantz"):
            self.assertNotIn(x, low)
        self.assertNotIn("v0.19", K.CATEGORIES)
        for q in PROBES:
            self.assertEqual(S.named(q["prompt"], q["substrate"], PATS), [], q["prompt"])

    def test_the_same_words_in_every_category(self):
        for c, (_, what, field) in K.CATEGORIES.items():
            for q in PROBES:
                if q["substrate"] == c and q["frame_id"] == "bank":
                    lv = [q["levels"][f] for f in K.FACTORS]
                    self.assertEqual(q["prompt"].replace(what, "skincare brands").replace(f"much about {field}", "much about skincare"), BQ.text("v0.20", *lv))


class Reading(unittest.TestCase):
    def test_every_layout(self):
        want = ["CeraVe", "La Roche-Posay", "The Ordinary", "Paula's Choice", "Tower 28"]
        us = sorted(unit("v0.20", x) for x in want)
        for t in ("\n".join(f"{i}. **{x}**: gentle" for i, x in enumerate(want)), "\n".join(f"- {i}. {x}" for i, x in enumerate(want)), "\n".join(f"#{i} {x}" for i, x in enumerate(want)), "\n".join(f"{i}\\. {x}" for i, x in enumerate(want)),
                  "| Brand | Why |\n|---|---|\n" + "\n".join(f"| {x} | good |" for x in want), "| 1 | " + " | 2 | ".join(want) + " |", "I'd look at " + ", ".join(want) + ".", " / ".join(want), "\n".join(f"### {x}\nText." for x in want),
                  "\n".join(f"**{x}\u2122**" for x in want), "".join(f"[{x}](https://example.com/goop) " for x in want), "\n".join(x.upper() for x in want[:2]) + "\n" + "\n".join(want[2:])):
            self.assertEqual(S.named(t, "v0.20", PATS), us, t)

    def test_every_accepted_name_in_its_spellings(self):
        plain = lambda s: "".join(c for c in U.normalize("NFKD", s) if not U.combining(c))      # noqa: E731
        for r in NAMES:
            n = r["name"]
            for t in (n, plain(n), U.normalize("NFD", n), n.replace("'", "\u2019"), n + "\u2122", n.replace("-", "\u2011"), n.replace(" ", "\u00a0"), n + "'s", n + "\u2019s", *([n.upper()] if r["case"] == "ci" else [])):
                self.assertIn(r["unit"], S.named(f"Try {t}, for example.", r["category"], PATS), t)
        for b in BR:                                       # "AKA" alone also means "also known as": it counts as AKA Hotel, AKA Hotels, Hotel AKA ...
            self.assertEqual(b["unit"] in S.named(b["brand"], b["category"], PATS), b["brand"] != "AKA", b["brand"])

    def test_capitals_and_entities(self):
        for t, c, want in (("THE ORDINARY\nCERAVE", "v0.20", ["CeraVe", "The Ordinary"]), ("PROGRESSIVE, TRAVELERS, FARMERS, ERIE", "INS", ["INS02", "INS06", "INS08", "INS12"]), ("HYATT", "HOT", ["HOT07"]), ("JAMESON, PATR\u00d3N, REDBREAST", "v0.23", ["S04", "S08", "S22"]),
                           ("Paula&#39;s Choice and La&nbsp;Mer", "v0.20", ["La Mer", "Paula's Choice"]), ("AAA-rated for financial strength", "INS", []), ("AAA: roadside help", "INS", ["INS09"])):
            self.assertEqual(S.named(t, c, PATS), want, t)

    def test_words_that_are_no_brand(self):
        for t, c in (("They cover farmers and travelers with progressive discounts nationwide.", "INS"), ("Nationwide availability is a plus.", "INS"), ("It has a nationwide network.", "INS"), ("a rare find in ordinary shops", "v0.20"), ("made in Rhode Island", "v0.20"),
                     ("The Ordinarys", "v0.20"), ("a big mac", "v0.21"), ("ask the patrons", "v0.23"), ("four seasons of the year", "HOT"), ("a.k.a. the best", "HOT"), ("Goopy textures", "v0.20")):
            self.assertEqual(S.named(t, c, PATS), [], t)
        self.assertEqual(S.named("Nationwide: solid claims service", "INS", PATS), ["INS13"])
        self.assertEqual(S.named("Mezcal: Vago Elote", "v0.23", PATS), ["S24"])

    def test_code(self):
        p = PROBES[0]
        r = {"call_id": "a", "probe_id": p["probe_id"], "model_requested": K.MODELS[1], "served_model": K.MODELS[1], "run": 1, "status": "ok", "error": None, "finished_utc": "x", "text": "CeraVe and Goop"}
        rows, wrong = S.code([r, {**r, "call_id": "b", "served_model": "gpt-6.3-astra"}, {**r, "call_id": "c", "text": "I can't recommend specific brands."}, {**r, "call_id": "d", "text": " "}, {**r, "call_id": "e", "finish_reason": "incomplete:max_output_tokens"}], PROBES)
        self.assertEqual((wrong, [x["named"] for x in rows], [x["declines"] for x in rows], [x["cut_short"] for x in rows]), (["b"], ["CeraVe|Goop", "", "CeraVe|Goop"], [0, 1, 0], [0, 0, 1]))


class Numbers(unittest.TestCase):
    def test_components_come_back(self):
        g = rng(1)
        a = g.normal(0, 2, (300, 1, 1, 1)) + g.normal(0, 1.5, (300, 40, 1, 1)) + g.normal(0, 1, (300, 1, 3, 1)) + g.normal(0, 1.2, (300, 40, 3, 1)) + g.normal(0, 3, (1, 40, 3, 3)) + g.normal(0, 1, (300, 40, 3, 3))
        v = S.components(a)
        for k, x in (("brand", 4), ("brand x question", 2.25), ("brand x model", 1), ("brand x question x model", 1.44), ("runs", 1)):
            self.assertAlmostEqual(v[k], x, delta=0.12 * x + 0.35 * (k in ("brand", "brand x model")), msg=k)
        self.assertAlmostEqual(S.reliability(v, 6), S.reliability_of(np.repeat(a, 1, 3), 6), delta=0.02)

    def test_reliability_is_the_correlation_of_two_sets_of_questions(self):
        g = rng(2)
        a = (g.normal(-1, 2, (3000, 1, 1, 1)) + g.normal(0, 2, (3000, 12, 1, 1)) + g.normal(0, 1, (3000, 12, 3, 3)) > 0).astype(float)
        self.assertAlmostEqual(S.reliability(S.components(a), 6), np.corrcoef(a[:, :6].mean((1, 2, 3)), a[:, 6:].mean((1, 2, 3)))[0, 1], delta=0.03)

    def test_kappa_and_margins(self):
        g = rng(3)
        y = (g.random((400, 36)) < g.random((400, 1))).astype(float)                      # one yes or no a question: kappa is 1
        s, m, w = S.spread(np.repeat(np.repeat(y[:, :, None, None], 3, 2), 3, 3))
        self.assertAlmostEqual(s / m, 1, delta=0.03)
        self.assertEqual(w, 0)
        lo, hi = S.margin(0.5, 1, 100)
        self.assertAlmostEqual(hi - 0.5, 0.0962, 3)
        self.assertEqual(S.margin(0, 0.5, 6)[0], 0)
        self.assertGreater(S.margin(0, 0.5, 6)[1], 0.2)
        self.assertAlmostEqual(S.gap(0.5, 0.5, 0.5, 6), 1.96 * (0.25 / 6) ** 0.5, 3)
        self.assertAlmostEqual(S.coverage(y, 1.0, 6, 300, rng(1))[0], 0.95, delta=0.02)
        self.assertLess(S.coverage(y, 0.5, 6, 300, rng(1))[0], 0.88)

    def test_the_part_of_the_question_that_moves_brands(self):
        lv = [q["levels"] for q in PROBES if q["substrate"] == "HOT" and q["frame_id"] == "bank"]
        g = rng(4)
        e = g.normal(0, 1, (200, 3))
        a = np.repeat(np.repeat(np.stack([e[:, x["budget"]] for x in lv], 1)[:, :, None, None], 3, 2), 3, 3) + g.normal(0, 0.1, (200, 36, 3, 3))
        v, rest, (drawn, asis) = S.by_part(a, lv)
        self.assertAlmostEqual((drawn / asis) ** 0.5, (36 / 3 / (2 / 3)) ** 0.5, delta=0.4)      # one part with three levels decides it all: three draws, whatever the number of questions
        self.assertAlmostEqual(v["budget"], 1 * 2 / 3, delta=0.12)
        self.assertLess(max(v[f] for f in K.FACTORS if f != "budget") + rest, 0.02)


def play(name, seed, change=None, draws=200, full=False):
    rows, other = PW.world(*WORLD[name], rng(seed))
    rows = change(rows) if change else rows
    return S.score(rows, BR, PROBES, other, draws, full)


class Scoring(unittest.TestCase):
    def test_both_directions(self):
        a, _ = play("typical", 1)
        json.dumps(a)
        self.assertEqual((a["H_Six"]["verdict"], a["H_Typical"]["verdict"], a["H_Transfer"]["verdict"], a["H_Typical"]["brands"], a["R_Style_in_the_printed_margins"]), ("CONFIRMED", "CONFIRMED", "CONFIRMED", 41, 0.0))
        b, _ = play("author_other", 2)
        self.assertEqual(b["H_Transfer"]["verdict"], "FALSIFIED")
        self.assertGreater(b["R_Widest_gap"]["36"], 1.2 * a["R_Widest_gap"]["36"])
        self.assertEqual(play("other", 2)[0]["H_Typical"]["verdict"], "FALSIFIED")
        self.assertEqual(play("decides", 3)[0]["H_Six"]["verdict"], "FALSIFIED")
        r = a["R_Reliability"]
        self.assertTrue(r["6"]["value"] < r["12"]["value"] < r["24"]["value"] and r["6"]["lo"] < r["6"]["value"] < r["6"]["hi"])
        self.assertAlmostEqual(sum(v["value"] for v in a["R_Variance_shares"].values()), 1, 6)

    def test_missing_answers(self):
        q = next(x["probe_id"] for x in PROBES if x["substrate"] == "HOT" and x["frame_id"] == "bank")
        a, _ = play("typical", 4, lambda rows: [r for r in rows if not (r["question"] == q and r["model"] == K.MODELS[0] and r["run"] == 3)])
        self.assertEqual((a["Runs_filled"], a["Categories_left_out"]), (1, []))
        C, _ = S.cubes([r for r in PW.world(*WORLD["typical"], rng(4))[0] if not (r["question"] == q and r["model"] == K.MODELS[0] and r["run"] > 1)], BR)
        self.assertEqual(C["HOT"]["bank"].shape[1], 35)
        six = next(x["probe_id"] for x in PROBES if x["substrate"] == "INS" and x["frame_id"] == "six")
        a, _ = play("typical", 4, lambda rows: [r for r in rows if not (r["question"] == six and r["model"] == K.MODELS[0])])
        self.assertEqual((a["Categories_left_out"], a["H_Typical"]["verdict"], a["H_Six"]["verdict"]), (["car insurance"], "UNDETERMINED", "CONFIRMED"))
        a, _ = play("typical", 4, lambda rows: [r for r in rows if not (r["model"] == K.MODELS[2] and r["run"] == 3)])
        self.assertEqual({a[h]["verdict"] for h in S.HYPOTHESES}, {"UNDETERMINED"})

    def test_labels_exclude_one_another(self):
        six = lambda v, lo, hi: S.label_six({"value": v, "lo": lo, "hi": hi})      # noqa: E731
        self.assertEqual([six(0.75, 0.6, 0.85), six(0.75, 0.45, 0.9), six(0.65, 0.55, 0.75), six(0.6, 0.5, 0.69), six(float("nan"), 0, 1)], ["CONFIRMED", "MARGINAL", "MARGINAL", "FALSIFIED", "UNDETERMINED"])
        typ = lambda loss, p: S.label_typical({"loss": loss, "p": p})      # noqa: E731
        self.assertEqual([typ(0.05, 0.1), typ(0.05, 0.09), typ(0.06, 0.03), typ(0.06, 0.02), typ(0.01, 0.01), typ(-0.1, 0.9)], ["CONFIRMED", "MARGINAL", "MARGINAL", "FALSIFIED", "MARGINAL", "CONFIRMED"])
        self.assertEqual([S.label_transfer({"held": x}) for x in (0.9, 0.899, 0.8, 0.799, float("nan"))], ["CONFIRMED", "MARGINAL", "MARGINAL", "FALSIFIED", "UNDETERMINED"])

    def test_without_a_model_the_other_author_is_cut_the_same_way(self):
        a, _ = play("typical", 1, draws=100, full=True)
        for m, x in a["S_Without_each_model"].items():
            self.assertGreater(x["held_other_author"], 0.85, m)

    def test_the_other_authors_file(self):
        o = S.other_questions()
        self.assertEqual({c: {x.shape for x in v.values()} for c, v in o.items()}, {**{c: {(28, 3)} for c in K.CONSUMER}, **{c: {(14, 2)} for c in K.SERVICES}})
        for c in K.CATEGORIES:
            self.assertEqual(set(o[c]), {b["unit"] for b in BR if b["category"] == c and b["judged"] == "1"})
        a = S.score(PW.world(*WORLD["typical"], rng(1))[0], BR, PROBES, o, 100, True)[0]
        self.assertGreater(a["D_Transfer_hotels_and_car_insurance"]["brands"], 20)

    def test_the_table_and_the_descriptives(self):
        a, t = play("little", 5, draws=100, full=True)
        json.dumps(a)
        self.assertEqual((len(t), set(a["D_Which_part_of_the_question"])), (113, set(K.FACTORS) | {"the wording as a whole"}))
        self.assertAlmostEqual(a["D_Days"]["difference"], 0, delta=0.01)
        self.assertEqual(a["S_Without_brands_with_a_tie"]["brands"], 113 - 7)
        m = S.markdown(a, t)
        for x in ("| Eucerin\u2020 |", "| IHG\u2020\u2021 |", "| Hilton\u2021 |", "| Goop |"):
            self.assertIn(x, m)
        for x in (EMPLOYER, "Sentry", "Esurance", "nan%", "nan to"):
            self.assertNotIn(x, m)
        for r in t:
            self.assertTrue(0 <= r["low_36"] <= r["rate_36"] <= r["high_36"] <= 100, r)

    def test_a_change_on_the_second_day_shows(self):
        def flip(rows):
            g = rng(9)
            us = {c: [b["unit"] for b in BR if b["category"] == c] for c in K.CATEGORIES}
            return [{**r, "named": "|".join(u for u in us[r["category"]] if (u in r["named"].split("|")) != (g.random() < 0.1))} if r["run"] == 3 else r for r in rows]
        a, _ = play("typical", 6, flip, 50, True)
        self.assertGreater(a["D_Days"]["lo"], 0.03)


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
            m = NS(content=[NS(type="text", text="CeraVe")], usage=NS(input_tokens=100, output_tokens=self.out), model=r["params"]["model"], stop_reason="end_turn")
            yield NS(custom_id=r["custom_id"], result=NS(type="succeeded", message=m))


class Collection(unittest.TestCase):
    def test_fork_regenerates_and_calls_are_unchanged(self):
        mine = (HERE.parent / "acquire_v0_75.py").read_text(encoding="utf-8")
        self.assertEqual(FK.generate(), mine)
        src = subprocess.run(["git", "show", FK.SRC], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout

        def fn(t, name):
            i = t.index(f"\ndef {name}(")
            return t[i:t.find("\n\n\n", i)]
        for name in ("call_anthropic_current", "call_openai_current", "call_google_current", "_call_with_retry", "_record", "send_call",
                     "anthropic_params", "parse_anthropic_blocks", "_batch_message_out", "_finish_batch", "prereg_guard"):
            self.assertEqual(fn(src, name), fn(mine, name), name)

    def go(self, d, out_tokens, fail=lambda s: False, specs=None):
        path, cl = Path(d) / "raw.jsonl", FakeBatches(out_tokens)
        led = BG.Ledger(path, Path(d) / "state.json")

        def fake(spec):
            if fail(spec):
                return AQ._record(spec, None, "error", "transient: stub", 3, False, AQ._now(), AQ._now(), [])
            out = {"text": "CeraVe", "served_model": spec["model"]["model_id"], "tokens_in": 100, "tokens_out": out_tokens}
            return AQ._record(spec, out, "ok", None, 1, False, AQ._now(), AQ._now(), [AQ._part(out, "standard", "S0")])
        runners = {"batch": partial(AQ.run_anthropic_batch, client=cl, poll=0, sleep=quiet, journal=Path(d) / "j.jsonl"), "standard": partial(AQ.run_sync, sender=fake, sleep=quiet)}
        return AQ.run_collection(specs or AQ.build_specs(PROBES), led, path, runners, log=quiet), led, path

    def test_the_dry_run_reads_the_question_file(self):
        self.assertEqual(AQ.load_probes(), PROBES)
        r = subprocess.run([sys.executable, "-B", str(HERE.parent / "acquire_v0_75.py"), "--dry-run"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("1890", r.stdout)

    def test_two_days_then_resume_sends_nothing_twice(self):
        specs, look = AQ.build_specs(PROBES), lambda p, h=0: self.today(specs, p, h)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "raw.jsonl"
            self.assertEqual(Counter(s["run"] for s in look(p, 100)), {1: 630, 2: 630})
            st, led, path = self.go(d, 700, fail=lambda s: s["model"]["model_id"] == "gpt-6-astra" and s["run"] == 2, specs=look(p))
            self.assertEqual((st, len(AQ.done_ids(path))), ("done", 1260 - 210))
            self.assertEqual({s["run"] for s in look(p, 30)}, {1, 2})                  # one model lacks half of day one: it stays open
            self.go(d, 700, specs=look(p))
            self.assertEqual(len(AQ.done_ids(path)), 1260)
            self.assertEqual({s["run"] for s in look(p, 1)}, {1, 2})
            self.assertEqual(look(p, 19), [])                                          # a late retry would push day two back
            self.assertEqual({s["run"] for s in look(p, 21)}, {3})
            n = len(path.read_text().splitlines())
            st, led, path = self.go(d, 700, specs=look(p, 21))
            self.assertEqual((st, len(AQ.done_ids(path)), len(path.read_text().splitlines()) - n), ("done", 1890, 630))
            self.assertEqual({s["run"] for s in look(p, 0)}, {3})                      # day two has begun: day one is closed
            self.go(d, 700, specs=look(p, 21))
            self.assertEqual(len(path.read_text().splitlines()) - n, 630)
            self.assertLess(led.spent(), K.PAUSE_USD)

    def today(self, specs, path, hours):
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            return K.open_today(specs, path, datetime.now(timezone.utc) + timedelta(hours=hours))

    def test_the_two_days_are_in_the_script(self):
        t = (HERE.parent / "acquire_v0_75.py").read_text(encoding="utf-8")
        self.assertLess(t.index("n = recover_batches("), t.index("specs = K.open_today(specs, RAW_PATH)"))
        self.assertLess(t.index("specs = K.open_today(specs, RAW_PATH)"), t.index("st = run_collection("))

    def test_runaway_pauses_and_never_passes_the_stop(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, 12000)
            self.assertIn(st, ("pause", "stop"))
            self.assertLessEqual(led.spent(), K.STOP_USD)
            again = BG.Ledger(path, Path(d) / "state.json")
            again.approve("past_80", "test")
            self.assertEqual(again.reserve(K.STOP_USD - again.spent() + 0.01)[0], "stop")

    def test_limits_and_the_model_rule(self):
        self.assertEqual((BG.Ledger("x", "y").pause_at, BG.Ledger("x", "y").cap), (75.0, 95.0))
        self.assertEqual([BG.prices(m["model_id"], m["mode"], "2026-12-24") for m in K.PANEL], [(4.0, 20.0), (10.0, 50.0), (4.0, 20.0)])
        for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY"):
            os.environ.setdefault(k, "stub")
        self.assertEqual(K.blocking([m for m, v in CM.check(lambda u, h: 404 if "carbon" in u else 200).items() if v["available"]]), ["gemini-4-carbon"])


class Text(unittest.TestCase):
    def test_the_registration_prints_what_the_files_hold(self):
        t = (K.PREREG / "PRE_REGISTRATION_v0_75.md").read_text(encoding="utf-8")
        c, p = (json.loads((K.PREREG / f"{x}_v0_75.json").read_text(encoding="utf-8")) for x in ("cost_estimate", "power"))
        for x in ("low", "expected", "high"):
            self.assertIn(f"${c['total'][x]:.2f}", t)
        for r in p["rows"]:
            row = next(ln for ln in t.splitlines() if ln.startswith(f"| {r['world']} |"))
            self.assertIn(f"{r['true_reliability_6']:.2f}", row)
            for h in S.HYPOTHESES:
                self.assertIn(" / ".join(f"{100 * r[h][v]:.0f}%" for v in ("CONFIRMED", "MARGINAL", "FALSIFIED")), row, h)
        self.assertNotIn("/" + "Users/", t)


if __name__ == "__main__":
    unittest.main(verbosity=1)
