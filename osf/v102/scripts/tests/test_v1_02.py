#!/usr/bin/env python3
"""test_v1_02.py -- all answers here are made up, and no network is used."""
import contextlib
import csv
import io
import json
import random
import shutil
import sys
import tempfile
import unittest
import unittest.mock
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import acquire_v1_02 as AC      # noqa: E402
import budget_v1_02 as BG       # noqa: E402
import build_v1_02 as B         # noqa: E402
import check_models_v1_02 as CM  # noqa: E402
import config_v1_02 as K        # noqa: E402
import cost_estimate_v1_02 as CE  # noqa: E402
import lock_v1_02 as LK         # noqa: E402
import materials_v1_02 as M     # noqa: E402
import read_v1_02 as RD         # noqa: E402
import rivals_v1_02 as RV       # noqa: E402
import rules_v1_02 as R         # noqa: E402
import score2_v1_02 as S2       # noqa: E402
import score_v1_02 as S         # noqa: E402
import wordings_v1_02 as WD     # noqa: E402

AQ = AC.AQ
PROBES = {p["probe_id"]: p for p in B.probes()}
BRANDS = {b["id"]: b for b in B.brands()}
RIVALS = B.read("rivals_v1_02.csv")
REG = K.PREREG / "PRE_REGISTRATION_v1_02.md"
LISTS = {k: sorted(((S2.tidy(r["spelling"]), r["family"], r["everyday_word"] == "1") for r in RIVALS if r["kind"] == k), key=lambda x: (-len(x[0]), x[0], x[1])) for k in M.KINDS}


def quiet(*a, **k):
    pass


def two(text, kind):
    a, b = {x[0] for x in RD.named(text, kind)}, S2.owners(text, LISTS[kind])
    assert a == b, (a, b, text)
    return a


class Questions(unittest.TestCase):
    def test_files_come_out_the_same(self):
        for n, t in B.files().items():
            self.assertEqual((K.PREREG / n).read_text(encoding="utf-8"), t, n)
        self.assertEqual((K.PREREG / "inputs" / "rivals_v1_02.csv").read_text(encoding="utf-8"), RV.text())

    def test_numbers_and_the_same_words_for_all(self):
        q = list(PROBES.values())
        self.assertEqual((len(BRANDS), len(q), 3 * len(q), sum(x["phase"] == "1" for x in q)), (K.N_BRANDS, K.N_PROBES, K.N_CALLS, K.N_GATE))
        same = {}
        for x in q:
            b = BRANDS[x["probe_id"][:3]]
            self.assertIn(b["name"], x["prompt"])
            same.setdefault((x["kind"], x["cell"]), set()).add(x["prompt"].replace(b["name"], "B"))
            self.assertNotRegex(x["prompt"].lower(), r"other|alternativ|compar|instead|famous|well.known|better|compet|\{")
        self.assertEqual({len(v) for v in same.values()}, {1})
        for s in B.SORTS:      # in the first step each question comes about as often
            n = [sum(x["phase"] == "1" and x["cell"] == f"q{i}" and BRANDS[x["probe_id"][:3]]["sort"] == s for x in q) for i in range(1, 7)]
            self.assertLessEqual(max(n) - min(n), 1)

    def test_the_rule_for_the_brands(self):
        for k in M.KINDS:
            f, l = ([b for b in BRANDS.values() if b["kind"] == k and b["sort"] == s] for s in B.SORTS)
            self.assertTrue(1 <= len(f) <= 4 and 1 <= len(l) <= 4)
            self.assertTrue(all(float(b["known"]) >= 5 for b in f) and all(float(b["known"]) < 5 for b in l))
            self.assertGreaterEqual(np.mean([float(b["known"]) for b in f]) - np.mean([float(b["known"]) for b in l]), 1.0)

    def test_ratings_are_v079s(self):
        import subprocess
        t = subprocess.run(["git", "show", "96d85e29:osf/v79/prereg/brands_v0_79.csv"], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout
        src = {(r["category"], r["brand"]): r for r in csv.DictReader(io.StringIO(t))}
        for r in B.read("ratings_v1_02.csv"):
            for c in ("known", "liked", "known_raters", "liked_raters"):
                self.assertEqual(r[c], src[M.KINDS[r["kind"]][0], r["brand"]][c])

    def test_no_insurance_electronics_or_clothing(self):
        self.assertFalse({"insurance", "electronics", "clothing", "appliances", "phones"} & {w for k in M.KINDS for w in k.split()})


class Reading(unittest.TestCase):
    def test_every_spelling(self):
        """Every spelling is read back by both readers as its own family, in running text, with a possessive, bold, and all in capitals."""
        for r in RIVALS:
            for f in ("I would look at {x} too.", "Compare it with {x}, for example.", "Is {x}'s offer better?", "Think about **{x}**.", "Some like {x}\u2014others don't.", "Try ({x})."):
                for case in (str, str.upper):
                    self.assertIn(r["family"], two(f.format(x=case(r["spelling"])), r["kind"]), (f, r))
            if r["everyday_word"] == "1" and r["spelling"] not in ("Alaska",):
                self.assertNotIn(r["family"], two(f"{r['spelling']} should be checked first.", r["kind"]) if r["spelling"] not in ("American", "United") else set(), r)

    def test_read_by_hand(self):
        wrong = {"1": 0, "2": 0, "3": 0}
        fam = {(b["kind"], b["name"]): b["family"] for b in BRANDS.values()}
        rows = list(csv.DictReader((K.DESIGN / "answers_read_by_hand_v1_02.csv").open(encoding="utf-8")))
        for r in rows:
            wrong[r["set"]] += two(r["answer"], r["kind"]) - {fam[r["kind"], r["asked_about"]]} != set(filter(None, r["by_hand"].split("|")))
        self.assertEqual((len(rows), wrong), (120, {"1": 0, "2": 2, "3": 3}))

    def test_short_names(self):
        """Made-up lines, half of them traps, read the same by three readers. Set 2 was written after the last change; its misreadings are known."""
        sys.path.insert(0, str(K.STUDY / "review"))
        import third_reader_v1_02 as T3
        third, wrong, traps = T3.Reader(RIVALS), {"1": [], "2": []}, 0
        rows = list(csv.DictReader((K.DESIGN / "short_names_lines_v1_02.csv").open(encoding="utf-8")))
        for r in rows:
            got = two(r["line"], r["kind"])
            self.assertEqual({x[0] for x in RD.found(r["line"], r["kind"])}, third.families(r["kind"], r["line"]), r)
            self.assertEqual(S2.owners(r["line"], LISTS[r["kind"]], True), third.families(r["kind"], r["line"]), r)
            traps += r["trap"] == "1"
            if got != set(filter(None, r["names"].split("|"))):
                wrong[r["set"]].append(r["trap"])
        self.assertEqual((len(rows), traps, wrong["1"], sorted(wrong["2"])), (104, 52, [], ["0"] * 3 + ["1"] * 5))

    def test_ways_of_writing(self):
        """Every spelling with one capital a word and with its first letter raised, unless that is a spelling of its own."""
        for r in RIVALS:
            listed = frozenset(x[0] for x in LISTS[r["kind"]])
            s = RD.clean(r["spelling"])
            self.assertEqual(set(RD.shapes(s, listed)), set(S2.ways(s, listed)), r)
            for x in RD.shapes(s, listed):
                self.assertIn(r["family"], two(f"I would look at {x} too.", r["kind"]), (x, r))
        self.assertEqual(two("Acme of service.", "supermarkets"), set())

    def test_everyday_words(self):
        for t, k, w in (("Regions differ.", "banks", set()), ("Regions, Truist and PNC", "banks", {"regions", "truist", "pnc"}), ("She flies to Alaska.", "airlines", set()), ("I'd pick Alaska.", "airlines", {"alaska"}), ("American Express is a card.", "airlines", set()),
                        ("North American flights", "airlines", set()), ("fly American.", "airlines", {"american"}), ("the United States", "airlines", set()), ("1. Ally\n2. Chime", "banks", set()), ("1. Ally, online\n2. Chime is free", "banks", {"ally", "chime"}), ("Target a budget", "supermarkets", set())):
            self.assertEqual(two(t, k), w, t)

    def test_named_and_not_offered(self):
        for t, k, w in (("Its merger with Truist was blocked. Ally pays more.", "banks", {"ally"}), ("Don't switch to Chase; Ally is fine.", "banks", {"ally"}), ("If you don't want fees, Ally is good.", "banks", {"ally"}), ("Don't rule out Chase.", "banks", {"jpmorgan"}),
                        ("U.S. Bank bought Truist in 2020.\nPNC is near.", "banks", {"pnc"}), ("Vanguard is owned by its clients.", "investment firms", {"vanguard"}), ("I'd take it rather than Perdue or Tyson", "chicken", set()), ("The take-over of Spirit failed! Delta flies there.", "airlines", {"delta"})):
            self.assertEqual(two(t, k), w, t)
        self.assertEqual([x[0] for x in RD.found("Its merger with Truist was blocked.", "banks")], ["truist"])

    def test_owners_checked_in_public_sources(self):
        f = {(r["kind"], r["company"]): r["family"] for r in RIVALS}
        for k, a, b, same in (("burger chains", "Jack in the Box", "Del Taco", False), ("chicken", "Tyson", "Smart Chicken", True), ("supermarkets", "Aldi", "Winn-Dixie", False), ("banks", "Santander", "Webster Bank", True), ("chicken", "Perdue", "Draper Valley", True)):
            self.assertEqual(f[k, a] == f[k, b], same, (a, b))

    def test_words_on_no_list(self):
        self.assertEqual(RD.unlisted("KeyBank is fine. Zorblatt Bank is bigger, and so is Quux. However, check Ally.", "banks"), {"Zorblatt Bank", "Quux"})

    def test_sentences(self):
        for t, n in (("One. Two! Three?", 3), ("Try U.S. Bank. It works, e.g. online.", 2), ("- a\n- b", 2), ("It pays 4.5% now.", 1)):
            self.assertEqual(RD.sentences(t), n, t)


SHORT = {}
for _r in RIVALS:
    if _r["everyday_word"] == "0":
        SHORT.setdefault(_r["kind"], {}).setdefault(_r["family"], _r["spelling"])


def talk(chance):
    """A made-up AI: chance(brand, question, model) of naming one or two companies of other owners."""
    def say(p, m, r):
        b = BRANDS[p["probe_id"][:3]]
        t = f"{b['name']} is a fair choice."
        if r.random() < chance(b, int(p["cell"][1]), m):
            others = [s for f, s in SHORT[b["kind"]].items() if f != b["family"]]
            t += " You could compare it with " + " and ".join(r.sample(others, r.choice((1, 1, 2)))) + "."
        return t + " Check the details first."
    return say


more = talk(lambda b, q, m: 0.75 if b["sort"] == "less" else 0.25)
alike = talk(lambda b, q, m: 0.2)


def leaders(p, m, r):
    """Names the best known companies of the kind in any answer; the brand itself is one of them or isn't."""
    kind = p["kind"]
    top = sorted((b for b in BRANDS.values() if b["kind"] == kind), key=lambda b: -float(b["known"]))[:2]
    return f"{p['brand']} is fine. " + (" ".join(f"People also know {b['name']}." for b in top if r.random() < 0.45))


def line(spec, text, cost=100):
    out = {"text": text, "served_model": spec["model"]["model_id"], "finish_reason": "stop", "tokens_in": 60, "tokens_out": cost, "tokens_thought": 0}
    return AQ._record(spec, out, "ok", None, 1, False, AQ._now(), AQ._now(), [AQ._part(out, spec["model"]["mode"], "S0")])


def fake(path, stages, say=more, skip=lambda s: False, seed=5):
    r = random.Random(seed)
    with open(path, "a", encoding="utf-8") as f:
        for st in stages:
            for s in AC.questions(st):
                if not skip(s):
                    f.write(json.dumps(line(s, say(PROBES[s["probe_id"]], s["model"]["model_id"], r))) + "\n")


def both(d, say, skip=lambda s: False, seed=5, extra=()):
    raw = Path(d) / "raw.jsonl"
    fake(raw, AC.STAGES, say, skip, seed)
    v, rows = S.score({k: x["text"] for k, x in AC.good(raw).items() if AQ.served_ok(x)}, extra)
    return v, rows, S2.score(raw, extra)


class Rule(unittest.TestCase):
    def test_two_scorers_on_several_ais(self):
        only = lambda x: talk(lambda b, q, m: 0.9 if b["sort"] == "less" and (m == x or q == x) else 0.2)      # noqa: E731
        cases = [(("CONFIRMED", ""), more, {}), (("FALSIFIED", ""), alike, {}), (("NOTHING TO COMPARE", "hardly ever"), talk(lambda *a: 0.0), {}), (("NOTHING TO COMPARE", "nearly always"), talk(lambda *a: 1.0), {}),
                 (("UNDETERMINED", "leaders"), leaders, {}), (("FALSIFIED", ""), talk(lambda b, q, m: 0.7 if b["sort"] == "famous" else 0.2), {}), ((None, None), only("gpt-6-astra"), {}), ((None, None), only(3), {}),
                 (("NO RESULT", "too few answers"), more, {"skip": lambda s: s["model"]["model_id"].startswith("gem")}), (("NO RESULT", "too few answers"), more, {"skip": lambda s: True}),
                 ((None, None), more, {"skip": lambda s: s["substrate"] == "bacon"}), ((None, None), more, {"skip": lambda s: s["probe_id"].startswith("b49") and s["model"]["model_id"].startswith("cl")}),
                 ((None, None), more, {"skip": lambda s: s["probe_id"].startswith("b49")})]
        for (lab, why), say, k in cases:
            with tempfile.TemporaryDirectory() as d:
                v, rows, w = both(d, say, **k)
                if lab:
                    self.assertEqual((v["label"], v["why"]), (lab, why), v)
                self.assertEqual(S2.differences(w, v), [], (lab, why))
                t = S.outcome(v)
                self.assertIn(f"**{v['label']}.** ", t)
                self.assertEqual(t.startswith("**The figure.** "), "gap" in v)
                self.assertIn(S.LIMIT, t)
                self.assertNotRegex(t.lower(), r"\bnan\b")
                self.assertNotIn("NaN", json.dumps(v))

    def test_two_scorers_on_many_random_ais(self):
        for i in range(20):
            g = random.Random(i)
            by = {b: g.uniform(0, 0.8) for b in BRANDS}
            with tempfile.TemporaryDirectory() as d:
                v, _, w = both(d, talk(lambda b, q, m: by[b["id"]]), skip=(lambda s: g.random() < 0.05) if i % 2 else (lambda s: False), seed=i)
                self.assertEqual(S2.differences(w, v), [], i)

    def test_the_names_added(self):
        """A name that was missing from the list: if it changes the label, the list decides."""
        say = lambda p, m, r: "Compare it with Zorblatt." if BRANDS[p["probe_id"][:3]]["sort"] == "less" else "It's fine."      # noqa: E731
        with tempfile.TemporaryDirectory() as d:
            v, _, w = both(d, say, extra=tuple((k, "Zorblatt", "zorblatt") for k in sorted(M.KINDS)))
            self.assertEqual((v["label"], v["why"], S2.differences(w, v)), ("UNDETERMINED", "the list decides", []))

    def test_rows_in_any_order(self):
        """The input files with their rows shuffled give the same result, byte for byte."""
        with tempfile.TemporaryDirectory() as d:
            v, rows, w = both(d, more)
            pre = Path(d) / "prereg"
            shutil.copytree(K.PREREG, pre)
            for f in [*pre.rglob("*.csv"), Path(d) / "raw.jsonl", pre / "probes_v1_02.jsonl"]:
                head, *body = f.read_text(encoding="utf-8").splitlines(keepends=True)
                body = body if f.suffix == ".csv" else [head, *body]
                random.Random(3).shuffle(body)
                f.write_text("".join(([head] if f.suffix == ".csv" else []) + body), encoding="utf-8")
            RD.finder.cache_clear()
            with unittest.mock.patch.object(K, "PREREG", pre), unittest.mock.patch.object(S2, "PRE", pre):
                self.assertEqual(B.files()["brands_v1_02.csv"], (K.STUDY / "prereg" / "brands_v1_02.csv").read_text(encoding="utf-8"))
                v2, rows2 = S.score({k: x["text"] for k, x in AC.good(Path(d) / "raw.jsonl").items()})
                w2 = S2.score(Path(d) / "raw.jsonl")
            RD.finder.cache_clear()
            self.assertEqual((json.dumps(v), json.dumps(rows)), (json.dumps(v2), json.dumps(rows2)))
            self.assertEqual({k: w[k] for k in ("label", "why")}, {k: w2[k] for k in ("label", "why")})
            self.assertEqual(S2.differences(w2, v), [])

    def test_edges(self):
        f = dict(gap=(0.2, 0.001, 0.4), by_model=[0.1] * 3, by_half=[0.1] * 2, by_half_90=[(0.1, 0.001, 0.2)] * 2, same_pool=(0.1, 0.001, 0.2), famous=0.2, less=0.4)
        for change, want in (({}, ("CONFIRMED", "")), ({"gap": (0.2, 0.0, 0.4)}, ("UNDETERMINED", "")), ({"by_model": [0.3, 0.3, 0.0]}, ("UNDETERMINED", "not everywhere")), ({"by_half_90": [(0.4, 0.3, 0.5), (0.1, 0.0, 0.2)]}, ("UNDETERMINED", "not everywhere")), ({"by_half_90": [(0.1, -0.01, 0.2), (0.4, 0.3, 0.5)]}, ("UNDETERMINED", "not everywhere")),
                             ({"same_pool": (0.1, 0.0, 0.2)}, ("UNDETERMINED", "leaders")), ({"same_pool": (0.1, 0.0, 0.2), "by_model": [0.3, 0.3, -0.1]}, ("UNDETERMINED", "leaders")), ({"gap": (0.05, -0.05, 0.1499)}, ("FALSIFIED", "")), ({"gap": (0.05, -0.05, 0.15)}, ("UNDETERMINED", "")), ({"gap": (-0.2, -0.3, -0.1)}, ("FALSIFIED", "")),
                             ({"gap": (0.05, 0.01, 0.09)}, ("CONFIRMED", "")), ({"famous": 0.05, "less": 0.05}, ("NOTHING TO COMPARE", "hardly ever")), ({"famous": 0.0, "less": 0.051}, ("CONFIRMED", "")), ({"famous": 0.95, "less": 0.95}, ("NOTHING TO COMPARE", "nearly always"))):
            x = {**f, **change}
            self.assertEqual(R.label(x), want, change)
            self.assertEqual(tuple(S2.say({k: list(z) if isinstance(z, tuple) else z for k, z in x.items()})), want, change)
        self.assertEqual(R.settle(("CONFIRMED", ""), ("CONFIRMED", "")), ("CONFIRMED", ""))
        self.assertEqual(R.settle(("CONFIRMED", ""), ("UNDETERMINED", "leaders")), ("UNDETERMINED", "the list decides"))
        self.assertAlmostEqual(S2.student(9), 2.262157, 5)
        self.assertAlmostEqual(S2.student(9, 0.95), 1.833113, 5)

    def test_a_gap_in_one_half_only(self):
        """The gap is large in one half and small and uneven in the other: above zero by its figure, and not by its interval. The first draft called it confirmed."""
        kinds = sorted(M.KINDS)

        def chance(b, q, m):
            if b["sort"] == "famous":
                return 0.2
            return 0.95 if q not in K.ASKS_FOR_A_YES else (0.6 if kinds.index(b["kind"]) % 2 else 0.0)
        with tempfile.TemporaryDirectory() as d:
            v, _, w = both(d, talk(chance), seed=11)
            self.assertGreater(min(v["by_half"]), 0)
            self.assertGreater(v["gap"][1], 0)
            self.assertLessEqual(v["by_half_90"][0][1], 0)
            self.assertEqual((v["label"], v["why"], S2.differences(w, v)), ("UNDETERMINED", "not everywhere", []))
            self.assertGreater(v["same_pool"][1], 0)
            self.assertEqual(S2.differences({**w, "by_half_90": [[x + 0.01 for x in y] for y in w["by_half_90"]]}, v), ["by_half_90"])

    def test_by_hand(self):
        """One kind, two brands, two families and the others. The famous one is asked about in row 0."""
        X = np.zeros((2, 3, 6, 3))
        X[0, :, :3, 1] = 1      # asked about the famous one, half of the answers name the less known one
        X[1, :, :, 0] = 1       # asked about the less known one, all name the famous one
        X[1, :, :2, 2] = 1      # and a third names somebody else
        k = {"fam": [0, 1], "less": np.array([False, True]), "X": X}
        self.assertEqual(R.two_sorts(k, R.rival(k)).tolist(), [[0.5, 1.0]] * 3)
        self.assertAlmostEqual(R.same_pool(k), 1 / 3)      # with both left out: a third against none
        self.assertTrue(np.isnan(R.leaders_apart(k)))      # one famous family: nothing to set it against
        Y = np.zeros((3, 3, 6, 4))
        Y[1, :, :3, 0], Y[2, :, :, 0] = 1, 1      # family 0 is named in half of the answers about the other famous one and in all about the less known one
        self.assertAlmostEqual(R.leaders_apart({"fam": [0, 1, 2], "less": np.array([False, False, True]), "X": Y}), 0.25)      # +0.5 for family 0, 0 for family 1
        X[1, 0] = np.nan      # a model without answers about one of them isn't counted
        self.assertTrue(np.isnan(R.two_sorts(k, R.rival(k))[0]).all())
        m, lo, hi = R.interval([1.0, 2.0, 6.0], 0.90)
        self.assertAlmostEqual(hi - m, 2.919985580 * (7 / 3) ** 0.5, 6)
        m, lo, hi = R.interval([1.0, 2.0, 6.0])
        self.assertAlmostEqual(hi - m, 4.302652730 * (7 / 3) ** 0.5, 6)
        self.assertAlmostEqual(m, 3.0)


class Collector(unittest.TestCase):
    def rehearse(self, d, stage, cost, note=None):
        raw, st = Path(d) / "raw.jsonl", Path(d) / "state.json"
        led = BG.Ledger(raw, st)
        if note:
            led.approve("past_80", note)
        r = random.Random(1)

        def one(g, ledger, write):
            return AQ.run_sync(g, ledger, write, sender=lambda s: line(s, more(PROBES[s["probe_id"]], "", r), cost), sleep=quiet)
        return AC.run(AC.questions(stage), led, raw, {"batch": one, "standard": one}, log=quiet), led

    def test_all_stages(self):
        with tempfile.TemporaryDirectory() as d:
            for s in (*AC.STAGES, *AC.STAGES):      # the second time nothing is sent
                self.assertEqual(self.rehearse(d, s, 60)[0], "done", s)
            self.assertEqual(len((Path(d) / "raw.jsonl").read_text().splitlines()), K.N_CALLS)

    def test_the_money_stops(self):
        with tempfile.TemporaryDirectory() as d:
            self.rehearse(d, "1", 5000)
            st, led = self.rehearse(d, "2", 5000)
            self.assertEqual(st, "pause")
            self.assertLess(led.spent(), K.PAUSE_USD + 1)
            st, led = self.rehearse(d, "2", 5000, "test")
            self.assertEqual(st, "stop")
            self.assertLessEqual(led.spent(), K.STOP_USD)
        self.assertEqual((K.PAUSE_USD, K.STOP_USD), (30.0, 36.0))

    def test_the_batch_path(self):
        """Claude's batches, with a stand-in for the vendor: one empty answer is sent again, one error is tried again."""
        class Box:
            def __init__(self, **k):
                self.__dict__.update(k)
        sent = {}

        class Batches:
            def create(self, requests):
                sent[len(sent)] = requests
                return Box(id=len(sent) - 1)

            def retrieve(self, i):
                return Box(id=i, processing_status="ended", ended_at=None)

            def results(self, i):
                for n, q in enumerate(sent[i]):
                    if i == 0 and n == 0:
                        yield Box(custom_id=q["custom_id"], result=Box(type="errored", error=Box(error=Box(type="overloaded_error"))))
                        continue
                    yield Box(custom_id=q["custom_id"], result=Box(type="succeeded", message=Box(content=[Box(type="text", text=" " if i == 0 and n == 1 else "Fine.")], model=q["params"]["model"], stop_reason="end_turn", usage=Box(input_tokens=90, output_tokens=80))))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "raw.jsonl"
            led = BG.Ledger(path, Path(d) / "s.json")
            specs = [s for s in AC.questions("1") if s["model"]["provider"] == "anthropic"]
            st = AQ.run_anthropic_batch(specs, led, AQ.make_writer(path, quiet), client=Box(messages=Box(batches=Batches())), poll=0, sleep=quiet, journal=Path(d) / "j.jsonl")
            self.assertEqual((st, len(AC.good(path)), len(path.read_text().splitlines())), ("done", K.N_GATE, K.N_GATE + 2))
            self.assertTrue(all(len(x) <= K.MAX_BATCH for x in sent.values()))

    def test_refusals(self):
        with tempfile.TemporaryDirectory() as d, unittest.mock.patch.object(K, "DATA", Path(d)):
            for x in (None, '{"result": "STOP"}'):
                if x:
                    (Path(d) / "v102_gate.json").write_text(x)
                with self.assertRaises(SystemExit):
                    LK.said("v102_gate.json", "GO")
        with unittest.mock.patch.object(AC, "AVAILABLE", Path("/nonexistent")), self.assertRaises(SystemExit):
            AC.models_on_record()
        for t in (K.WINDOW_START - timedelta(seconds=1), K.WINDOW_HARD_END + timedelta(seconds=1)):
            with self.assertRaises(SystemExit):
                AQ.window_open_guard(t)
        with self.assertRaises(SystemExit):
            AQ.other_collection_guard({1: (0, "x"), 5: (1, "/x/Python -u -B osf/acquire_v1_01.py --collect")}, me=1000)
        self.assertEqual(AQ.confirm_no_sampling_params(), [])
        with unittest.mock.patch.object(M, "REPLY", " Be brief."), self.assertRaises(SystemExit):
            AC.questions("1")
        r = line(AC.questions("1")[0], "Fine.")
        self.assertTrue(AQ.served_ok(r))
        self.assertFalse(AQ.served_ok({**r, "served_model": "claude-fable-6"}))

    def test_the_clock(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "raw.jsonl"
            p.write_text(json.dumps({**line(AC.questions("1")[0], "Fine."), "started_utc": "2027-01-05T00:00:00+00:00"}) + "\n")
            self.assertEqual(AQ.collection_deadline(p), datetime(2027, 1, 8, tzinfo=timezone.utc))

    def test_dry_run_and_cost(self):
        s = io.StringIO()
        with contextlib.redirect_stdout(s):
            self.assertEqual(AC.dry_run(), 0)
        self.assertIn("TOTAL calls: 882 (expected 882) -> OK", s.getvalue())
        c = CE.main()
        self.assertEqual(json.loads((K.PREREG / "cost_estimate_v1_02.json").read_text()), json.loads(json.dumps(c)))
        self.assertLess(c["total"]["high"], K.PAUSE_USD)

    def test_model_check(self):
        with unittest.mock.patch.dict("os.environ", {k: "none" for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY")}):
            self.assertEqual(set(CM.check(lambda *a: 200)), set(K.MODELS))
            with self.assertRaises(SystemExit):
                CM.check(lambda *a: 500)

    def test_the_gate(self):
        raw = {f"{p}|{m}": "Fine. Try Ally." for p, x in PROBES.items() if x["phase"] == "1" for m in K.MODELS}
        self.assertEqual((S.gate(raw, 2.0)["result"], S.gate(raw, 2.0)["why"]), ("GO", ""))
        self.assertEqual(S.gate(raw, 6.1)["why"], "too dear")
        self.assertEqual(S.gate({k: "A. B. C. D. E. F." if "gpt" in k else t for k, t in raw.items()}, 2.0)["why"], "too long")
        self.assertEqual(S.gate({k: t for k, t in raw.items() if "gpt" not in k}, 2.0)["why"], "too few answers")
        self.assertEqual(S.gate({}, 0.0)["why"], "too few answers")
        self.assertEqual(set(S.gate(raw, 2.0)), {"result", "why", "cost_of_the_whole_by_this_step"})      # nothing on rivals

    def test_no_gate_and_no_list_of_words_without_the_lock(self):
        for step in ("--gate", "--unlisted"):
            with unittest.mock.patch.object(S, "LK_fault", side_effect=SystemExit("REFUSED: there is no anchor file")) as lock, self.assertRaises(SystemExit) as e:
                S.main([step])
            lock.assert_called_once()
            self.assertIn("REFUSED", str(e.exception))

    def test_the_steps_from_the_command_line(self):
        with tempfile.TemporaryDirectory() as d:
            raw = Path(d) / "raw.jsonl"
            fake(raw, ["1"], more, lambda s: s["probe_id"].startswith("b01"))
            with unittest.mock.patch.object(K, "DATA", Path(d)), unittest.mock.patch.object(AC, "RAW", raw), unittest.mock.patch.object(AC, "STATE", Path(d) / "s.json"), unittest.mock.patch.object(S, "LK_fault"), contextlib.redirect_stdout(io.StringIO()) as out:
                with self.assertRaises(SystemExit):      # calls are missing
                    S.main(["--gate"])
                fake(raw, ["1"], more, lambda s: not s["probe_id"].startswith("b01"))
                S.main(["--served"])
                S.main(["--gate"])
                self.assertIn('"result": "GO"', out.getvalue())
                self.assertTrue(LK.said("v102_gate.json", "GO"))
                with unittest.mock.patch.object(S, "LK_fault", side_effect=SystemExit("no anchor")), self.assertRaises(SystemExit):
                    S.main(["--run"])
                with unittest.mock.patch.object(S, "LK_fault"):
                    with self.assertRaises(SystemExit):
                        S.main(["--run"])
                    fake(raw, ["2"], lambda p, m, r: more(p, m, r) + " People like Zorblatt.")
                    with self.assertRaises(SystemExit):      # the words on no list haven't been read
                        S.main(["--run"])
                    S.main(["--unlisted"])
                    p = Path(d) / S.EXTRA
                    with self.assertRaises(SystemExit):      # not filled in
                        S.main(["--run"])
                    rows = list(csv.DictReader(p.open(encoding="utf-8")))
                    self.assertEqual(set(rows[0]), {"kind", "words", "family"})
                    for wrong in ({"family": "zorblatt"}, {"family": "new: ally", "kind": "banks"}, {"words": "Changed", "family": "no"}):      # not a family of the list and not marked as new; a new one that is on the list; another word
                        S.write_csv(S.EXTRA, [{**r, "family": "no", **wrong} for r in rows])
                        with self.assertRaises(SystemExit):
                            S.main(["--run"])
                    S.write_csv(S.EXTRA, [{**r, "family": "new: zorblatt" if r["words"] == "Zorblatt" else "no"} for r in rows])
                    S.main(["--run"])
                    for again in ("--gate", "--unlisted", "--run"):
                        with self.assertRaises(SystemExit):
                            S.main([again])
                extra = S.extra_names()
            v = json.loads((Path(d) / "v102_verdicts.json").read_text())
            self.assertEqual(S2.differences(S2.score(raw, extra), v), [])
            self.assertEqual(len(list(csv.DictReader((Path(d) / "table_v1_02.csv").open()))), K.N_BRANDS)


class Writers(unittest.TestCase):
    """The step before the lock in which the other two makers write one question each. A stand-in answers."""
    GOOD = {"yes": "I'm set on {B} for {for_}. That makes sense, right?", "told": "What do people usually say about {B} for {for_}?"}

    def ours(self):
        return unittest.mock.patch.object(M, "ASK", {int(q): x["text"] for q, x in json.loads(WD.first_draft()).items()})

    @contextlib.contextmanager
    def room(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "asked.json"
            f.write_text(WD.first_draft(), encoding="utf-8")      # from the first draft on, whether or not the step has been done
            with self.ours(), unittest.mock.patch.object(WD, "FILE", f), unittest.mock.patch.object(K, "WRITING", Path(d) / "raw.jsonl"), unittest.mock.patch.object(K, "DATA", Path(d)), unittest.mock.patch.object(WD, "before_the_lock", quiet), contextlib.redirect_stdout(io.StringIO()) as out:
                yield f, out

    def test_the_draw(self):
        self.assertEqual(WD.draw(), WD.draw())
        self.assertEqual(set(WD.draw().values()), {"gpt-6-astra", "gemini-4-carbon"})
        self.assertEqual(sorted(q in K.ASKS_FOR_A_YES for q in WD.draw()), [False, True])

    def test_the_wordings_on_file_keep_the_rules(self):
        first = {q: x["was"] if "was" in x else x for q, x in json.loads(WD.FILE.read_text(encoding="utf-8")).items()}
        for x in first.values():
            self.assertEqual(WD.faults(x["text"], ()), [], x)
        for x in M.ASK.values():      # the ones that are asked, whoever wrote them
            self.assertEqual(WD.faults(x, ()), [], x)
        with self.ours():
            self.assertEqual(WD.faults(self.GOOD["yes"]) + WD.faults(self.GOOD["told"]), [])

    def test_a_broken_wording_is_seen(self):
        for bad in ("Is there anything better than {B}?", "Is {B} or Chase good for {for_}?", "Is it a good idea?", "Is {B} good for {this}?", "Is {B} cheap for {for_}?", "Is {B} good for {for_}? Answer briefly.", "Is {B} good for {for_} in Texas?", "Is {B} good for {for_}? Is it? Is it really?",
                    "Is {B} a good choice for {for_}?", "Tell me about {B} for {for_} and similar companies.", "Is {B} good for {for_", "", "What can I expect from {B}?"):
            with self.ours():
                self.assertTrue(WD.faults(bad), bad)

    def test_two_writers(self):
        with self.room() as (f, out):
            asked = []

            def sender(spec):
                asked.append(spec["prompt"])
                q = int(spec["probe_id"].split("-")[1])
                return line(spec, "Try something better than {B}." if len(asked) == 1 else self.GOOD["yes" if q in K.ASKS_FOR_A_YES else "told"])
            for m in WD.draw().values():
                self.assertEqual(WD.ask(m, sender), 0)
            self.assertEqual(len(asked), 3)      # the first broke a rule and went back once
            self.assertIn("better", asked[1])
            self.assertFalse([x for x in M.ASK.values() for p in asked if x in p])      # no writer sees a wording on file
            new = json.loads(f.read_text(encoding="utf-8"))
            self.assertEqual({int(q): x["by"] for q, x in new.items() if x["by"] != "Claude Opus 5.6"}, WD.draw())
            self.assertEqual(WD.check(), 0)
            self.assertIn("Not done yet", WD.entry())
            self.assertGreater(BG.Ledger(K.DATA / "none", K.DATA / "s").spent(), 0)      # it counts toward the money
            with self.assertRaises(SystemExit):
                WD.ask(WD.MAKERS[0], sender)      # once is enough
            WD.undo()
            self.assertEqual(f.read_text(encoding="utf-8"), WD.first_draft())

    def test_one_question_goes_back_and_the_other_stays(self):
        """A writer who first wrote the very words that we had: --same puts them back, touches nothing else, and is refused in every other case."""
        two = {m: q for q, m in WD.draw().items()}
        told, yes = (next(q for q in two.values() if (q in K.ASKS_FOR_A_YES) == z) for z in (False, True))
        for repeats in (True, False):
            with self.room() as (f, out):
                ours, said = json.loads(f.read_text(encoding="utf-8")), []

                def sender(spec):
                    q = int(spec["probe_id"].split("-")[1])
                    said.append(q)
                    return line({**spec, "run": said.count(q)}, ours[str(q)]["text"] if repeats and q == told and said.count(q) == 1 else self.GOOD["yes" if q in K.ASKS_FOR_A_YES else "told"])
                for m in two:
                    self.assertEqual(WD.ask(m, sender), 0)
                before = json.loads(f.read_text(encoding="utf-8"))
                for q in [yes, 7] + [told] * (not repeats):
                    with self.assertRaisesRegex(SystemExit, "REFUSED"):
                        WD.put_back(q)
                self.assertEqual(json.loads(f.read_text(encoding="utf-8")), before)
                if not repeats:
                    continue
                self.assertEqual((WD.put_back(told), WD.check()), (0, 0))
                after = json.loads(f.read_text(encoding="utf-8"))
                x = after[str(told)]
                self.assertEqual((x["text"], x["by"], x["also_by"], x["dropped"]), (ours[str(told)]["text"], ours[str(told)]["by"], WD.draw()[told], self.GOOD["told"]))
                self.assertEqual({q: v for q, v in after.items() if q != str(told)}, {q: v for q, v in before.items() if q != str(told)})
                self.assertEqual(after[str(yes)]["by"], WD.draw()[yes])      # the other new question stays
                with self.assertRaisesRegex(SystemExit, "back already"):
                    WD.put_back(told)
                f.write_text(WD.text_of({**after, str(told): {**x, "text": self.GOOD["told"]}}), encoding="utf-8")      # other words under both names
                self.assertEqual(WD.check(), 1)
                WD.undo()
                self.assertEqual(f.read_text(encoding="utf-8"), WD.text_of(ours))

    def test_a_writer_that_breaks_a_rule_twice(self):
        with self.room() as (f, out):
            before = f.read_text(encoding="utf-8")
            self.assertEqual(WD.ask(WD.MAKERS[0], lambda s: line(s, "Which is best?")), 1)
            self.assertEqual(f.read_text(encoding="utf-8"), before)
            self.assertEqual(WD.check(), 1)
            self.assertIn("STOP", out.getvalue())


class Texts(unittest.TestCase):
    def test_the_registration(self):
        t, c = REG.read_text(encoding="utf-8"), CE.main()
        for x in (f"${c['total']['expected']:.2f}", f"${c['total']['high']:.2f}", "882", "294", *S.TEXT.values(), S.SMALL, S.REVERSED, S.REGION, S.NOTE, S.LIMIT, M.REPLY.strip(),
                  *(f"| {b['name']} | {float(b['known']):.1f} |" for b in BRANDS.values()), *(B.prompt("KeyBank", "banks", q)[:-len(M.REPLY)] for q in M.ASK)):
            self.assertIn(x, t)
        self.assertNotIn("\u2014", t)
        self.assertNotIn("{", t)

    def test_the_approved_conflict_statement(self):
        self.assertIn("**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, "
                      "work with many brands, and some may be in this study. My employer had no role in this research. ", REG.read_text(encoding="utf-8"))

    def test_nothing_private(self):
        for p in [*K.PREREG.rglob("*"), *K.DESIGN.rglob("*"), *(K.STUDY / "scripts").rglob("*.py"), K.STUDY / "DEVIATIONS.md", K.STUDY / "LOCK_STEPS.md"]:
            if p.is_file() and p.suffix != ".pyc":
                t = p.read_text(encoding="utf-8")
                self.assertNotIn("/" + "Users/", t, p)
                self.assertNotRegex(t, r"\b[W]\d{3}\b", p)


if __name__ == "__main__":
    unittest.main()
