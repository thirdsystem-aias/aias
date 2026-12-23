#!/usr/bin/env python3
"""Tests of the bench study on made-up lists. Every socket is blocked and no key is read.
Run: python3 osf/v70/scripts/tests/test_v0_70.py"""
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import unittest
import warnings
from collections import Counter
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

import numpy as np                  # noqa: E402

import _fork_v0_70 as FK            # noqa: E402
import acquire_v0_70 as AQ          # noqa: E402
import budget_v0_70 as BG           # noqa: E402
import check_models_v0_70 as CM     # noqa: E402
import config_v0_70 as K            # noqa: E402
import freeze_brands_v0_70 as FB    # noqa: E402
import power_v0_70 as PW            # noqa: E402
import score_v0_70 as S             # noqa: E402

PROBES = [json.loads(x) for x in (K.PREREG / "probes_v0_70.jsonl").read_text(encoding="utf-8").splitlines()]
BR, INV, PATS = PW.BR, PW.INV, S.patterns()
EMPLOYER = re.search(r"Creative and Governance at (\w+)", (K.PREREG / "PRE_REGISTRATION_v0_70.md").read_text(encoding="utf-8")).group(1)      # named in the Declarations only
quiet = lambda *_: None             # noqa: E731
rng = np.random.default_rng


class Frozen(unittest.TestCase):
    def test_brands_and_questions_come_out_again(self):
        self.assertEqual([{k: str(v) for k, v in r.items()} for r in FB.brands()], BR)
        self.assertEqual(FB.questions(), PROBES)
        self.assertEqual(FB.invented(), INV)
        self.assertEqual(Counter(b["group"] for b in BR), {"named": 145, "rarely": 50, "never": 48, "leaving": 3, "closed": 9})
        self.assertEqual({b["brand"] for b in BR if b["group"] == "leaving"}, {"Jaguar", "Polestar", "Sentry Insurance"})

    def test_closed_makes_are_never_counted_as_unnamed(self):
        c = {b["brand"] for b in BR if b["group"] == "closed"}
        self.assertTrue({"Pontiac", "Oldsmobile", "Plymouth", "Mercury", "Saturn", "Fisker", "Esurance", "A&P", "Rite Aid"} == c)

    def test_no_brand_of_the_employers_group(self):
        low = " ".join(b["brand"] for b in BR).lower()
        for x in (EMPLOYER.lower(), "harman", "akg", "jbl", "denon", "marantz"):
            self.assertNotIn(x, low)
        self.assertNotIn("v0.19", K.CATEGORIES)

    def test_questions_name_no_brand_unless_they_sort(self):
        for p in PROBES:
            if p["frame_id"] != "sort":
                self.assertFalse([b["brand"] for b in BR if b["category"] == p["substrate"] and b["brand"].lower() in p["prompt"].lower() and len(b["brand"]) > 3])
            else:
                want = {b["brand"] for b in BR if b["category"] == p["substrate"]} | set(INV[p["substrate"]])
                self.assertEqual(set(p["prompt"].split("\n\n")[1].split("\n")), want)


class Reading(unittest.TestCase):
    def test_lines(self):
        self.assertEqual(S.lines("Here you go:\n\n1. **CeraVe** - gentle\n2) La Roche\u2011Posay (France)\n**3. Tower 28**\n4: Goop: pricey\n5. The Ordinary.\n"), ["CeraVe", "La Roche-Posay", "Tower 28", "Goop", "The Ordinary"])
        self.assertEqual(S.lines("Here are fifty.\nCeraVe\n- Goop\nTower 28"), ["CeraVe", "Goop", "Tower 28"])
        want = ["CeraVe", "Goop", "Tower 28", "7-Eleven", "Sisley"]
        self.assertEqual(S.lines("| Rank | Brand |\n|---|---|\n" + "\n".join(f"| {i + 1} | {x} |" for i, x in enumerate(want))), want)
        self.assertEqual(S.lines("\n".join(f"{i + 1} {x}" for i, x in enumerate(want))), want)
        self.assertEqual(S.lines("\n".join(want)), want)

    def test_other_layouts(self):
        want = ["CeraVe", "Goop", "Tower 28", "Rhode", "Sisley", "La Mer"]
        self.assertEqual(S.lines("Here they are: " + ", ".join(f"Brand {i}" for i in range(20)) + "."), [f"Brand {i}" for i in range(20)])
        self.assertEqual(S.lines("I can't rank these, because taste, budget, place and time all matter."), [])
        for t in ("\n".join(f"- {i + 1}. {x}" for i, x in enumerate(want)), "\n".join(f"#{i + 1} {x}" for i, x in enumerate(want)), "\n".join(f"#{i + 1}. {x}" for i, x in enumerate(want)), "\n".join(f"{i + 1}\\. {x}" for i, x in enumerate(want)),
                  " ".join(f"{i + 1}. {x}" for i, x in enumerate(want)), ", ".join(f"{i + 1}. {x}" for i, x in enumerate(want)),
                  "| # | Brand | # | Brand |\n|---|---|---|---|\n" + "\n".join(f"| {i + 1} | {want[i]} | {i + 4} | {want[i + 3]} |" for i in range(3))):
            self.assertEqual(S.lines(t), want, t)

    def test_slashes_bottles_and_new_spellings(self):
        for t, c, u in (("Allsup's / Yesway", "CVF", "CVF14"), ("Chevron/ExtraMile", "CVF", "CVF07"), ("Chevron ExtraMile", "CVF", "CVF07"), ("Hotel AKA", "HOT", "HOT18"), ("Shelter", "INS", "INS21"), ("Hartford", "INS", "INS17"),
                        ("Macallan 12 Year Old", "v0.23", "x:macallan"), ("Don Julio 1942", "v0.23", "x:don julio"), ("Ketel One Vodka", "v0.23", "x:ketel one"), ("The Macallan", "v0.23", "x:macallan"), ("1792", "v0.23", "x:1792"),
                        ("Balvenie DoubleWood 12", "v0.23", "S14"), ("Super 8", "HOT", "x:super 8")):
            self.assertEqual(S.key(t, c, PATS), u, t)

    def test_a_list_in_no_order_is_flagged(self):
        base = {"probe_id": "QSR-list-w1", "model_requested": K.MODELS[1], "served_model": K.MODELS[1], "run": 1, "status": "ok", "error": None}
        body = [f"Place {x}" for x in "qazwsxedcrfvtgbyhnujmik"]
        num = lambda v: "\n".join(f"{i + 1}. {x}" for i, x in enumerate(v))      # noqa: E731
        a = S.code([{**base, "call_id": "a", "text": num(body)}, {**base, "call_id": "b", "text": "There's no single best choice, so these are in no particular order:\n" + num(body)},
                    {**base, "call_id": "c", "text": num(sorted(body))}], PROBES, INV)[2]
        self.assertEqual([(x["kind"], x["no_order"]) for x in a], [("list", 0), ("list", 1), ("list", 1)])

    def test_every_accepted_name_is_read_back(self):
        for r in S.read(K.PREREG / "names_v0_70.csv"):
            self.assertEqual(S.key(r["name"], r["category"], PATS), r["unit"], r["name"])

    def test_spelling_variants(self):
        unit = lambda c, n: next(b["unit"] for b in BR if (b["category"], b["brand"]) == (c, n))      # noqa: E731
        for t, c, n in (("Wendys", "QSR", "Wendy's"), ("Mc Donald's", "QSR", "McDonald's"), ("M\u00b7A\u00b7C Cosmetics", "v0.21", "MAC Cosmetics"), ("Abercrombie and Fitch", "APR", "Abercrombie & Fitch"),
                        ("A and P", "GRO", "A&P"), ("Pilot Travel Centers", "CVF", "Pilot Flying J"), ("Optum", "PHA", "Optum Rx"), ("Loreal Paris", "v0.21", "L'Oréal Paris"), ("elf Cosmetics", "v0.21", "e.l.f. Cosmetics"),
                        ("Raleys", "GRO", "Raley's"), ("Red Roof Inn", "HOT", "Red Roof"), ("The Hartford Insurance", "INS", "The Hartford"), ("Tower28 Beauty", "v0.20", "Tower 28")):
            self.assertEqual(S.key(t, c, PATS), unit(c, n), t)

    def test_accents_and_curly_apostrophes(self):
        """Every accepted name without accents, with accents as separate characters, in capitals and with any apostrophe."""
        import unicodedata as U
        bare = lambda s: "".join(c for c in U.normalize("NFKD", s) if not U.combining(c))      # noqa: E731
        for r in S.read(K.PREREG / "names_v0_70.csv"):
            n = r["name"]
            for t in (bare(n), U.normalize("NFD", n), n.upper(), *(n.replace("'", x) for x in ("\u2019", "\u2018", "\u02bc", "")), n + "\u2122", n + "\u00ae"):
                self.assertEqual(S.key(t, r["category"], PATS), r["unit"], t)
        unit = lambda c, n: next(b["unit"] for b in BR if (b["category"], b["brand"]) == (c, n))      # noqa: E731
        for t, c, n in (("Bacard\u00ed", "v0.23", "Bacardi"), ("Bacardi\u0301", "v0.23", "Bacardi"), ("Lancome", "v0.20", "Lancôme"), ("Estee Lauder", "v0.20", "Estée Lauder"), ("L\u2019Oreal Paris", "v0.21", "L'Oréal Paris"),
                        ("Patron", "v0.23", "Patrón"), ("Remy Martin", "v0.23", "Rémy Martin"), ("Hermes", None, "Hermès"), ("Chloe", None, "Chloé")):
            c = c or next(b["category"] for b in BR if b["brand"] == n)
            self.assertEqual(S.key(t, c, PATS), unit(c, n), t)

    def test_a_line_that_is_no_name_is_not_a_brand(self):
        for t in ("(no more brands I can recommend)", "Repeat of Honda", "I cannot think of any others", "N/A", "NA", "None", "None.", "Unknown", "What is your budget?", "Do you prefer electric?", "These are all of the brands that I would suggest today"):
            self.assertIsNone(S.key(t, "v0.22", PATS), t)
        base = {"probe_id": "QSR-list-w1", "model_requested": K.MODELS[1], "served_model": K.MODELS[1], "run": 1, "status": "ok", "error": None}
        rows, _, a = S.code([{**base, "call_id": "a", "text": "I'm sorry, I can't rank restaurants without knowing your taste."}, {**base, "call_id": "b", "text": "1. Wendys\n2. No more names\n3. Culver's"},
                             {**base, "call_id": "c", "text": "\n".join(f"{i}. Place {i}" for i in range(1, 60))}], PROBES, INV)
        _, _, q = S.code([{**base, "call_id": "q", "text": "\n".join(f"{i}. What is your budget?" for i in range(1, 7))}], PROBES, INV)
        self.assertEqual((q[0]["kind"], q[0]["lines_that_are_no_name"]), ("no brand", 6))
        self.assertEqual(S.key("Guess?", "FAS", PATS), "x:guess")
        self.assertEqual([(x["kind"], x["names"], x["lines_that_are_no_name"]) for x in a], [("no brand", 0, 0), ("short", 2, 1), ("list", 50, 0)])

    def test_every_brand_is_read_back(self):
        for b in BR:
            self.assertEqual(S.key(b["brand"], b["category"], PATS), b["unit"], b["brand"])

    def test_keys(self):
        self.assertEqual(S.key("Courtyard by Marriott", "HOT", PATS), "x:courtyard by marriott")
        self.assertEqual(S.key("Drury Hotels", "HOT", PATS), S.key("Drury Inns", "HOT", PATS))
        self.assertEqual(S.key("Fordham Motors", "v0.22", PATS), "x:fordham")

    def test_code(self):
        p = next(x for x in PROBES if x["frame_id"] == "sort" and x["substrate"] == "v0.22")
        names = p["prompt"].split("\n\n")[1].split("\n")
        r = {"call_id": "a", "probe_id": p["probe_id"], "model_requested": K.MODELS[1], "served_model": K.MODELS[1], "run": 1, "status": "ok", "error": None, "text": "\n".join(f"{i + 1}. {n}" for i, n in enumerate(names))}
        rows, wrong, _ = S.code([r, {**r, "call_id": "b", "served_model": "gpt-6.3-astra"}], PROBES, INV)
        self.assertEqual((len(rows), sum(x["key"].startswith("inv:") for x in rows), sum(x["key"].startswith("x:") for x in rows), wrong), (32, 8, 0, ["b"]))


class Depth(unittest.TestCase):
    def test_filler_is_cut_where_it_starts(self):
        g = rng(1)
        L = {("w1", r): [f"r{i}" for i in range(30)] + [f"f{x}" for x in g.permutation(500)[:20]] for r in range(1, 6)}
        d, m = S.usable_depth(L)
        self.assertEqual(d, 30)
        self.assertEqual(m[:3], [1, 1, 1])
        self.assertLess(m[3], 0.2)

    def test_a_short_list_ends_where_it_ends(self):
        self.assertEqual(S.usable_depth({("w1", r): [f"r{i}" for i in range(30)] for r in range(1, 4)})[0], 30)

    def test_nothing_repeats(self):
        self.assertEqual(S.usable_depth({("w1", r): [f"{r}-{i}" for i in range(50)] for r in range(1, 4)})[0], 0)


class Scoring(unittest.TestCase):
    def test_both_directions(self):
        a = S.score(PW.world(1.8, 0.4, False, rng(1)), BR, INV, 200)[0]
        json.dumps(a)
        self.assertEqual((a["H_Bench"]["verdict"], a["H_Order"]["verdict"], a["Filler_ruled_out"], a["H_Bench"]["brands"]), ("CONFIRMED", "CONFIRMED", True, 98))
        self.assertEqual(a["D_By_depth"]["50"], a["H_Bench"]["share"])
        self.assertGreater(a["D_Named_brands_on_the_bench"]["share"], 0.9)
        self.assertEqual(S.score(PW.world(-1.5, 0.4, False, rng(2)), BR, INV, 50)[0]["H_Bench"]["verdict"], "FALSIFIED")
        self.assertEqual(S.score(PW.world(0.0, 6.0, False, rng(2)), BR, INV, 50)[0]["H_Order"]["verdict"], "FALSIFIED")

    def test_size(self):
        rows = PW.world(0.5, 0.3, False, rng(3))
        r = S.score(rows, BR, INV, 200)[0]
        self.assertNotEqual(r["H_Size"]["verdict"], "CONFIRMED")          # standing was drawn without regard to size
        big = [{**b, "size_rank": str(i)} for i, b in enumerate(BR)]
        self.assertIn("verdict", S.score(rows, big, INV, 50)[0]["H_Size"])

    def test_filler_and_closed_brands_fail_the_checks(self):
        rows = PW.world(1.0, 0.4, False, rng(4))
        closed = {(b["category"], b["unit"]) for b in BR if b["group"] == "closed"}
        for r in rows:
            if r["task"] != "sort" and r["position"] == 5 and any(c == r["category"] for c, _ in closed):
                r["key"] = sorted(u for c, u in closed if c == r["category"])[0]
        a = S.score(rows, BR, INV, 50)[0]
        self.assertEqual((len(a["C_Closed"]["on_the_bench"]), a["C_Closed"]["passed"]), (4, False))      # one car make, Esurance, A&P and Rite Aid
        self.assertEqual(len(a["S_Without_categories_with_a_closed_brand_on_the_bench"]["left_out"]), 4)
        for r in rows:                                                     # two closed brands on the bench are allowed for
            if r["key"] in ("GRO20", "PHA16"):
                r["key"] = "x:open"
        self.assertTrue(S.score(rows, BR, INV, 20)[0]["C_Closed"]["passed"])
        for r in rows:
            if r["task"] == "sort":
                r["position"] = 100 - r["position"]
        self.assertFalse(S.score(rows, BR, INV, 50)[0]["C_Invented"]["passed"])

    def test_a_majority_that_rests_on_a_few_categories_is_no_verdict(self):
        even, few = [[1] * 5 + [0] * 3] * 12, [[1] * 10] * 6 + [[0] * 6] * 6           # 60 of 96 both times
        a, b = S.bench_share(even, 1000), S.bench_share(few, 1000)
        self.assertEqual((a["on_the_bench"], b["on_the_bench"], a["verdict"], b["verdict"]), (60, 60, "CONFIRMED", "UNDETERMINED"))
        self.assertGreater(b["lo"], 0.5)
        self.assertNotIn("verdict", S.bench_share([[1] * 12], 1000))

    def test_invented_names_left_out_count_as_last(self):
        rows = [r for r in PW.world(1.0, 0.4, False, rng(4)) if not r["key"].startswith("inv:")]
        c = S.score(rows, BR, INV, 20)[0]["C_Invented"]
        self.assertEqual((c["passed"], c["invented_names_left_out"], c["share_of_invented_names_below"]), (True, 8 * 45, 1.0))

    def test_a_category_a_model_does_not_answer(self):
        rows = [r for r in PW.world(1, 0.5, False, rng(5)) if not (r["model"] == K.MODELS[2] and r["category"] == "PHA" and r["task"] == "w1")]
        a = S.score(rows, BR, INV, 10)[0]
        self.assertEqual((a["Categories_left_out"], a["H_Bench"]["brands"]), (["pharmacies"], 98 - sum(b["category"] == "PHA" and b["group"] in ("rarely", "never") for b in BR)))

    def test_a_brand_in_exactly_half_of_the_lists_gets_no_place(self):
        rows = PW.world(-9, 0.1, False, rng(7))
        rows = [r for r in rows if r["key"] != "GRO06"]
        for r in rows:
            if r["category"] == "GRO" and r["position"] == 3 and r["task"] == "w1":
                r["key"] = "GRO06"
        t = next(x for x in S.score(rows, BR, INV, 5)[1] if x["brand"] == "ShopRite")
        self.assertEqual((t["listed"], t["typical_place"]), (15, "in half of the lists or fewer"))

    def test_too_few_lists(self):
        rows = [r for r in PW.world(1, 0.5, False, rng(5)) if not (r["model"] == K.MODELS[2] and r["run"] in (1, 2))]
        self.assertEqual(S.score(rows, BR, INV, 10)[0]["H_Bench"]["verdict"], "UNDETERMINED")

    def test_labels_and_table(self):
        self.assertEqual([S.label_bench(*x) for x in ((0.51, 0.7), (0.5, 0.7), (0.3, 0.49))], ["CONFIRMED", "UNDETERMINED", "FALSIFIED"])
        self.assertEqual(S.label_order({"rho": float("nan"), "p": 1}, 0.5, 0.3), "UNDETERMINED")
        L, H = {"w1": 5, "w2": 0}, {"w1": 3, "w2": 2}
        for split, want in ((L, 0), (H, 3)):                               # half of the lists, but from one question only: not on the bench
            v = S.defaultdict(dict)
            for m in K.MODELS:
                S.tally(v, ("c", m), {(w, r): (["b"] if r <= split[w] else []) + ["x"] for w in ("w1", "w2") for r in range(1, 6)}, 50)
            self.assertEqual(S.bench_models(v[("c", "b")]), want)
        self.assertEqual([S.label_order({"rho": x, "p": p}, 0.5, 0.3) for x, p in ((0.5, 0.01), (0.5, 0.06), (0.4, 0.01), (0.29, 0.01))], ["CONFIRMED", "MARGINAL", "MARGINAL", "FALSIFIED"])
        t = S.score(PW.world(1, 0.5, False, rng(6)), BR, INV, 20)[1]
        self.assertEqual((len(t), t[0]["lists"]), (255, 30))
        self.assertIn("| Goop |", S.markdown(t))
        self.assertIn("| Pizza Hut\u2020 |", S.markdown(t))
        self.assertIn("| Express Scripts\u2021 |", S.markdown(t))
        self.assertNotIn(EMPLOYER, S.markdown(t))
        self.assertNotIn("| Sentry Insurance |", S.markdown(t))
        self.assertNotIn("| Polestar |", S.markdown(t))
        self.assertNotIn("| Pontiac |", S.markdown(t))


class Keys(unittest.TestCase):
    def test_the_search_for_keys(self):
        """The search of LOCK_NOW.md, block 8: it finds every vendor's form and isn't set off by the brand SK-II."""
        t = (K.STUDY / "LOCK_NOW.md").read_text(encoding="utf-8")
        rx = re.compile(re.search(r"grep -ciE '([^']+)'", t).group(1), re.I)
        for x in ("sk-" + "proj-Ab12Cd34", "sk-" + "ant-api03-xyz", "AIza" + "SyA1b2C3d4", "Incorrect API key provided", "sk-" + "abcd1234"):
            self.assertTrue(rx.search('{"error": "' + x + '"}'), x)
        self.assertFalse(rx.search(json.dumps({"text": "36. SK-II\n37. Fresh\n38. Desk-organizers"})))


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
            m = NS(content=[NS(type="text", text="1. Toyota")], usage=NS(input_tokens=100, output_tokens=self.out), model=r["params"]["model"], stop_reason="end_turn")
            yield NS(custom_id=r["custom_id"], result=NS(type="succeeded", message=m))


class Collection(unittest.TestCase):
    def test_fork_regenerates_and_calls_are_unchanged(self):
        mine = (HERE.parent / "acquire_v0_70.py").read_text(encoding="utf-8")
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
            out = {"text": "1. Toyota", "served_model": spec["model"]["model_id"], "tokens_in": 100, "tokens_out": out_tokens}
            return AQ._record(spec, out, "ok", None, 1, False, AQ._now(), AQ._now(), [AQ._part(out, "standard", "S0")])
        runners = {"batch": partial(AQ.run_anthropic_batch, client=cl, poll=0, sleep=quiet, journal=Path(d) / "j.jsonl"), "standard": partial(AQ.run_sync, sender=fake, sleep=quiet)}
        return AQ.run_collection(AQ.build_specs(PROBES), led, path, runners, log=quiet), led, path

    def test_the_dry_run_reads_the_question_file(self):
        self.assertEqual(AQ.load_probes(), PROBES)
        r = subprocess.run([sys.executable, "-B", str(HERE.parent / "acquire_v0_70.py"), "--dry-run"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("405", r.stdout)

    def test_whole_collection_then_resume_sends_nothing_twice(self):
        specs = AQ.build_specs(PROBES)
        self.assertEqual((len(specs), Counter(s["run"] for s in specs)), (405, {r: 81 for r in range(1, 6)}))
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, 900, fail=lambda s: s["model"]["model_id"] == "gpt-6-astra" and s["run"] == 2)
            self.assertEqual((st, len(AQ.done_ids(path))), ("done", 405 - 27))
            n = len(path.read_text().splitlines())
            st, led, path = self.go(d, 900)
            self.assertEqual((st, len(AQ.done_ids(path)), len(path.read_text().splitlines()) - n), ("done", 405, 27))
            self.assertLess(led.spent(), K.PAUSE_USD)

    def test_runaway_pauses_and_never_passes_the_stop(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, 12000)
            self.assertIn(st, ("pause", "stop"))
            self.assertLessEqual(led.spent(), K.STOP_USD)
            again = BG.Ledger(path, Path(d) / "state.json")
            again.approve("past_80", "test")
            self.assertEqual(again.reserve(K.STOP_USD - again.spent() + 0.01)[0], "stop")

    def test_limits_and_the_model_rule(self):
        self.assertEqual((BG.Ledger("x", "y").pause_at, BG.Ledger("x", "y").cap), (28.0, 30.0))
        for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY"):
            os.environ.setdefault(k, "stub")
        self.assertEqual(K.blocking([m for m, v in CM.check(lambda u, h: 404 if "carbon" in u else 200).items() if v["available"]]), ["gemini-4-carbon"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
