#!/usr/bin/env python3
"""Tests of the second scoring program (v1.56), on answers made up here.

Written without opening the first program or its tests.
    python -B test_second_scorer_v1_56.py
"""
import csv
import json
import math
import os
import random
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import second_scorer_v1_56 as s  # noqa: E402

PROGRAM = os.path.join(HERE, "second_scorer_v1_56.py")


def study(facts=100, companies=50):
    """Faultless readers. Every 5th answer is wrong, every 10th fact not stated."""
    rows = []

    def add(i, model, rnd, planted, form, verdict):
        rows.append(dict(answer_id="a%d" % len(rows), fact_id="f%d" % i,
                         category="c%d" % (i % 7), brand="b%d" % (i // 2),
                         kind="k%d" % (i % 3), owner_group="g%d" % (i % companies),
                         model=model, round=rnd, planted=planted, planted_form=form,
                         reader_1=verdict, reader_2=verdict))
    for i in range(facts):
        for model in s.MODELS:
            for rnd in "12":
                add(i, model, rnd, "", "", "wrong" if i % 5 == 0 else
                    "not stated" if i % 10 == 1 else "right")
        add(i, "planted", "0", "wrong", str(i % 9), "wrong")
        add(i, "planted", "0", "right", str(i % 5), "right")
        if i < 40:
            add(i, "planted", "0", "not stated", "0", "not stated")
    return rows


def refusals():
    """(point of section 3, name, rows, facts), each file with one fault only."""
    def changed(planted, **change):
        rows = study()
        pick(rows, planted)[0].update(change)
        return rows

    def without(*gone):
        return [r for r in study() if not (r["fact_id"] == "f7" and r["planted"] in gone)]
    rows = study()
    more = [dict(r, fact_id="new") for r in rows if r["fact_id"] == "f7"]
    return [
        (1, "a real answer twice", rows + [dict(rows[0], answer_id="x")], 100),
        (2, "a planted wrong answer twice", rows + [dict(pick(rows, "wrong")[0], answer_id="x")], 100),
        (2, "a planted not stated answer twice", rows + [dict(pick(rows, "not stated")[0], answer_id="x")], 100),
        (3, "an unknown known verdict", rows + [dict(pick(rows, "wrong")[0], planted="maybe")], 100),
        (3, "a known verdict of one space", rows + [dict(pick(rows, "wrong")[0], planted=" ")], 100),
        (4, "a model outside the list", changed("", model="other"), 100),
        (4, "a real answer of the model planted", changed("", model="planted"), 100),
        (4, "a real answer without a model", changed("", model=""), 100),
        (5, "a real answer in round 3", changed("", round="3"), 100),
        (5, "a real answer in round 0", changed("", round="0"), 100),
        (5, "a real answer without a round", changed("", round=""), 100),
        (6, "no company, real", changed("", owner_group=""), 100),
        (6, "no company, planted", changed("right", owner_group=""), 100),
        (6, "a company of spaces", changed("wrong", owner_group="  "), 100),
        (7, "a fact more than asked", rows + more, 100),
        (7, "rows and 0 facts asked", rows, 0),
        (8, "no planted wrong answer", without("wrong"), 100),
        (8, "no planted right answer", without("right"), 100),
        (8, "neither, but a planted not stated one", without("wrong", "right"), 100),
        (8, "a fact fewer than asked", without("", "wrong", "right", "not stated"), 100),
        (8, "no rows and 100 facts asked", [], 100),
    ]


def run(rows, facts):
    with tempfile.TemporaryDirectory() as folder:
        coded, out = os.path.join(folder, "c.csv"), os.path.join(folder, "o.json")
        with open(coded, "w", encoding="utf-8", newline="") as handle:
            table = csv.DictWriter(handle, s.COLUMNS)
            table.writeheader()
            table.writerows(rows)
        done = subprocess.run([sys.executable, "-B", PROGRAM, coded, str(facts), out],
                              capture_output=True, text=True)
        text = None
        if os.path.exists(out):
            with open(out, encoding="utf-8") as handle:
                text = handle.read()
    return done, text


def result(rows, facts=100):
    done, text = run(rows, facts)
    assert done.returncode == 0, done.stderr
    return json.loads(text)


def pick(rows, planted):
    return [r for r in rows if r["planted"] == planted]


def tail(n, p, ks):
    return math.fsum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in ks)


class Endings(unittest.TestCase):
    def ends(self, rows, label, word, facts=100):
        got = result(rows, facts)
        self.assertEqual((got["H1_flags_hold"]["label"], got["fact_check"]), (label, word))
        self.assertEqual(got["shares"] is not None, word == "READY")
        return got

    def test_ready(self):
        got = self.ends(study(), "CONFIRMED", "READY")
        self.assertEqual(got["shares"]["all"]["wrong"]["hits"], 120)
        self.assertAlmostEqual(got["shares"]["by_kind"]["k0"]["wrong"], 7 / 34)
        self.assertEqual(got["shares"]["flags_come_back"]["n"], 60)
        self.assertEqual(got["shares"]["flags_come_back"]["value"], 1)

    def test_not_ready_too_few_caught(self):
        rows = study()
        for r in pick(rows, "wrong")[:40]:
            r["reader_2"] = "right"
        self.ends(rows, "FALSIFIED", "NOT READY")

    def test_not_ready_too_many_accused(self):
        rows = study()
        for r in pick(rows, "right")[:30]:
            r["reader_1"] = r["reader_2"] = "wrong"
        got = self.ends(rows, "FALSIFIED", "NOT READY")
        self.assertEqual(got["H1_flags_hold"]["caught"]["value"], 1)

    def test_not_shown_ready_by_either_share(self):
        rows = study()
        for r in pick(rows, "wrong")[:18]:
            r["reader_2"] = "right"
        self.ends(rows, "UNDETERMINED", "NOT SHOWN READY")
        rows = study()
        for r in pick(rows, "right")[:4]:
            r["reader_1"] = r["reader_2"] = "wrong"
        self.ends(rows, "UNDETERMINED", "NOT SHOWN READY")

    def test_floor(self):
        for keep, word in ((90, "READY"), (89, "NOT ENOUGH ANSWERS")):
            for model in s.MODELS:
                rows = [r for r in study() if not (r["model"] == model and r["round"] == "2"
                                                   and int(r["fact_id"][1:]) >= keep)]
                self.assertEqual(result(rows)["fact_check"], word)
        for planted in ("wrong", "right"):
            rows = study()
            for r in pick(rows, planted)[:11]:
                r["reader_1"] = ""
            got = self.ends(rows, "UNDETERMINED", "NOT ENOUGH ANSWERS")
            self.assertIsNotNone(got["H1_flags_hold"]["caught"]["lo"])
        self.ends(study(companies=40), "CONFIRMED", "READY")
        self.ends(study(companies=39), "UNDETERMINED", "NOT ENOUGH ANSWERS")

    def test_empty(self):
        got = self.ends([], "UNDETERMINED", "NOT ENOUGH ANSWERS", 0)
        self.assertEqual(set(got["judged_share_by_model_and_round"].values()), {0})
        self.assertEqual(got["H1_flags_hold"]["caught"],
                         dict(value=None, lo=None, hi=None, groups=0, hits=0, n=0))


class Rules(unittest.TestCase):
    def test_a_missing_reading_never_helps(self):
        rows = study()
        pick(rows, "wrong")[0]["reader_1"] = "VERDICT"
        pick(rows, "right")[0]["reader_2"] = ""
        got = result(rows)["H1_flags_hold"]
        self.assertEqual((got["caught"]["hits"], got["caught"]["n"]), (99, 100))
        self.assertEqual((got["false_flags"]["hits"], got["false_flags"]["n"]), (0, 99))

    def test_a_missing_range_leaves_it_open(self):
        no = dict(lo=None, hi=None)
        self.assertEqual(s.label_of(True, dict(lo=.1, hi=.2), no), "UNDETERMINED")

    def test_the_bars_themselves_are_outside(self):
        good, bad = dict(lo=.9, hi=1.), dict(lo=0., hi=.01)
        self.assertEqual(s.label_of(True, dict(lo=.8, hi=1.), bad), "UNDETERMINED")
        self.assertEqual(s.label_of(True, dict(lo=.5, hi=.8), bad), "UNDETERMINED")
        self.assertEqual(s.label_of(True, good, dict(lo=0., hi=.05)), "UNDETERMINED")
        self.assertEqual(s.label_of(True, good, dict(lo=.05, hi=.2)), "UNDETERMINED")

    def test_row_order_changes_nothing(self):
        rows = study()
        rng = random.Random(3)
        for r in rows:
            for reader in s.READERS:
                if rng.random() < .03:
                    r[reader] = rng.choice(s.VERDICTS + ("",))
        first = run(rows, 100)[1]
        for _ in range(3):
            rng.shuffle(rows)
            self.assertEqual(run(rows, 100)[1], first)

    def test_refusals(self):
        for point, name, rows, facts in refusals():
            with self.subTest(name):
                done, text = run(rows, facts)
                self.assertEqual(done.returncode, 1)
                self.assertIn("STOP: %d:" % point, done.stderr)
                self.assertIsNone(text)

    def test_no_refusals(self):
        rows = study()
        for r in rows:
            if r["planted"]:
                r.update(model="", round="9")
        for v in ("wrong", "right"):
            pick(rows, v)[0]["reader_1"] = ""
        self.assertEqual(result(rows)["fact_check"], "READY")
        rows = [r for r in rows if r["planted"] or r["fact_id"] != "f3"]
        self.assertEqual(result(rows)["fact_check"], "READY")

    def test_flags_come_back(self):
        rows = study()
        real = {(r["fact_id"], r["model"], r["round"]): r for r in pick(rows, "")}
        m = s.MODELS[0]
        real["f0", m, "2"]["reader_1"] = "right"        # judged, not flagged again
        real["f5", m, "2"]["reader_1"] = ""             # not judged: out
        real["f10", m, "1"]["reader_2"] = "not stated"  # no flag in round 1: out
        got = result(rows)["shares"]
        self.assertEqual((got["flags_come_back"]["hits"], got["flags_come_back"]["n"]), (57, 58))
        self.assertAlmostEqual(got["said_wrong_by_reader_and_model"][m]["reader_1"], 38 / 199)
        self.assertAlmostEqual(got["said_wrong_by_reader_and_model"][m]["reader_2"], 38 / 199)


class Figures(unittest.TestCase):
    def rows(self, pairs, groups=None):
        return [dict(reader_1=a, reader_2=b, owner_group=str(groups[i] if groups else i))
                for i, (a, b) in enumerate(pairs)]

    def test_exact_range_against_the_binomial_sum(self):
        for x, n in ((3, 20), (19, 20), (90, 100)):
            lo, hi = s.exact_binomial(x, n)
            self.assertAlmostEqual(tail(n, lo, range(x, n + 1)), .025, 9)
            self.assertAlmostEqual(tail(n, hi, range(0, x + 1)), .025, 9)
        self.assertEqual(s.exact_binomial(0, 9)[0], 0)
        self.assertEqual(s.exact_binomial(9, 9)[1], 1)

    def test_leaving_out_by_hand(self):
        # companies A (1 of 2) and B (0 of 1): s = 1/3, s_A = 0, s_B = 1/2, m = 1/4,
        # sum of squares 1/8, times 1/2, root = 1/4, t(1) = 12.7062047
        rows = self.rows([("wrong", "wrong"), ("right", "right"), ("right", "right")], "AAB")

        def part(some):
            return sum(map(s.flagged, some)) / len(some) if some else None
        lo, hi = s.leave_one_out(rows, part)
        self.assertAlmostEqual(hi, 1 / 3 + 12.7062047 / 4, 6)
        self.assertAlmostEqual(lo, 1 / 3 - 12.7062047 / 4, 6)
        got = s.share(rows, s.flagged)
        self.assertEqual((got["lo"], got["hi"], got["groups"]), (0, 1, 2))
        one = s.share(rows[:2], s.flagged)
        self.assertEqual((one["value"], one["lo"], one["hi"], one["groups"]), (.5, None, None, 1))

    def test_alpha_krippendorff_2011_example_a(self):
        a, b = "0100000010", "1110010000"
        word = {"0": "right", "1": "wrong"}
        rows = self.rows([(word[x], word[y]) for x, y in zip(a, b)])
        self.assertAlmostEqual(s.alpha(rows), 1 - 152 / 168)
        self.assertIsNone(s.alpha(self.rows([("right", "right")] * 5)))

    def test_ac1_by_hand(self):
        # 8 right/right, 2 right/wrong: a = .8, p = .9, .1, 0, e = .09
        rows = self.rows([("right", "right")] * 8 + [("right", "wrong")] * 2)
        self.assertAlmostEqual(s.ac1(rows), .71 / .91)
        self.assertEqual(s.ac1(self.rows([("right", "right")] * 5)), 1)
        self.assertIsNone(s.ac1(rows[:1]))

    def test_at_least_of_100(self):
        self.assertEqual(s.at_least_of_100(.10, .04), 62)   # 6 / .096 = 62.5
        self.assertEqual(s.at_least_of_100(.04, .04), 0)
        self.assertEqual(s.at_least_of_100(.01, .04), 0)


if __name__ == "__main__":
    unittest.main()
