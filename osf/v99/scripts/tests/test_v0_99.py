#!/usr/bin/env python3
"""Tests of "Do our questions match what people type?" on made-up answers. Every socket is blocked and no key is read. Until v0.80 is scored, made-up
answers of v0.80 stand in for the real ones, in a folder that is thrown away. Run: python3 osf/v99/scripts/tests/test_v0_99.py"""
import contextlib
import csv
import hashlib
import io
import json
import random
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
import warnings
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent.parent))
sys.path.insert(0, str(HERE.parents[2] / "checks"))


def _blocked(*a, **k):
    raise AssertionError("network blocked in tests")


socket.socket.connect = _blocked
socket.create_connection = _blocked

import _fork_v0_99 as FK              # noqa: E402
import acquire_v0_99 as AQ            # noqa: E402
import budget_v0_99 as BG             # noqa: E402
import build_v0_99 as B               # noqa: E402
import check_models_v0_99 as CM       # noqa: E402
import config_v0_99 as K              # noqa: E402
import cost_estimate_v0_99 as CE      # noqa: E402
import inputs_v0_99 as IN             # noqa: E402
import read_v0_99 as RD               # noqa: E402
import rules_v0_99 as R               # noqa: E402
import score_v0_99 as S               # noqa: E402
import second_scorer_v0_99 as S2      # noqa: E402
import blind_scorer_v0_99 as S3       # noqa: E402
import lock_v0_99 as LK               # noqa: E402

REAL = K.PREREG
Q = B.probes()
KNOWN = list(csv.DictReader((K.ROOT / "osf/v80/prereg/names_v0_80.csv").open(encoding="utf-8")))
FAME = {c: list(dict.fromkeys(r["brand"] for r in KNOWN if r["category"] == c))[:40] for c in K.NAMES}
quiet = lambda *_: None               # noqa: E731


def five(c, rng, names=None):
    """Five names; the front of the list comes more often."""
    w = [(-i / 9 + rng.gauss(0, 1), b) for i, b in enumerate(names or FAME[c])]
    return [b for _, b in sorted(w, reverse=True)[:5]]


def again(question, model):
    """The same question to the same model gets nearly the same answer on two days: here, the same one."""
    return random.Random(int(hashlib.sha256((question + model).encode()).hexdigest(), 16))


def v80(cost=0.0105, short=()):
    """Made-up files of v0.80 for its eight shared categories."""
    rows, raw = [], []
    for c in K.NAMES:
        for s in K.OLD_SETS:
            for n in range(1, 13):
                for m in K.MODELS:
                    q = f"{c}-{s}-{n:02d}"
                    if c in short and m == K.MODELS[0] and n > 6:
                        continue
                    b = five(c, again(q, m))
                    rows.append({"call_id": q + m, "category": c, "set": s, "question": q, "model": m, "brands": "|".join(b), "lines": "|".join(b), "cut_short": 0})
                    raw.append(json.dumps({"call_id": q + m, "probe_id": q, "model_requested": m, "status": "ok", "text": "x", "cost_usd": cost}))
    raw.append(json.dumps({"call_id": "s", "probe_id": "skincare-six-1", "model_requested": K.MODELS[0], "status": "ok", "text": "x", "cost_usd": 9}))
    return {"coded": IN.table(rows, list(rows[0])), "joins": "category,name,brand\n", "raw": "\n".join(raw), "known": (K.ROOT / "osf/v80/prereg/names_v0_80.csv").read_text(encoding="utf-8"), "commit": "made up"}


@contextlib.contextmanager
def study(files=None):
    """A copy of the study with v0.80's step done, thrown away afterwards."""
    with tempfile.TemporaryDirectory() as d:
        old = K.PREREG, K.DATA, AQ.RAW_PATH
        shutil.copytree(REAL, Path(d) / "prereg")
        K.PREREG, K.DATA = Path(d) / "prereg", Path(d) / "data"
        AQ.RAW_PATH = K.DATA / "v99_raw.jsonl"
        K.DATA.mkdir()
        for f, t in IN.build(files or v80(cost=0.0105 if len(K.CATEGORIES) == 8 else 0.015)).items():
            (K.PREREG / f).write_text(t, encoding="utf-8")
        (K.PREREG / "probes_v0_99.jsonl").write_text(B.text(), encoding="utf-8")
        RD._CACHE.clear()
        try:
            yield Path(d)
        finally:
            K.PREREG, K.DATA, AQ.RAW_PATH = old
            RD._CACHE.clear()


def records(rule, bad=(), seed=1):
    rng = random.Random(seed)
    return [{"call_id": AQ.call_id(p["substrate"], p["phase"], p["probe_id"], m, "S0", 1), "probe_id": p["probe_id"], "model_requested": m, "served_model": m, "status": "ok", "text": rule(p, again(p["ref"], m) if p["frame_id"] == "ours" else rng)}
            for p in Q for m in K.MODELS if (m, p["substrate"]) not in bad]


def rows(recs):
    return S.coded({r["call_id"]: r for r in recs})


number = lambda b: "\n".join(f"{i}. {x}" for i, x in enumerate(b, 1))      # noqa: E731
alike = lambda p, g: number(five(p["substrate"], g))      # noqa: E731
fixed = lambda p, g: number(FAME[p["substrate"]][:5])      # noqa: E731
back = lambda p, g: number(five(p["substrate"], g, names=FAME[p["substrate"]][::-1]) if p["frame_id"] == "ours" else five(p["substrate"], g))      # noqa: E731
writer = lambda p, g: number(five(p["substrate"], g, names=FAME[p["substrate"]][::-1]) if p["frame_id"] in ("people", "bare") else five(p["substrate"], g))      # noqa: E731


class Design(unittest.TestCase):
    def test_comes_out_the_same(self):
        self.assertEqual((K.PREREG / "probes_v0_99.jsonl").read_text(encoding="utf-8"), B.text())

    def test_numbers(self):
        self.assertEqual((len(Q), K.N_CALLS), (K.N_PROBES, 3 * K.N_PROBES))
        n = Counter((p["substrate"], p["frame_id"]) for p in Q)
        for c in K.CATEGORIES:
            self.assertEqual([n[c, f] for f in ("people", "twins", "ours", "bare")], [48, 24, 24, 4])
        self.assertEqual({p["frame_id"] for p in Q}, {"people", "twins", "ours", "bare"})

    def test_the_draw(self):
        read, S_ = B.rows("searches_read_v0_99.csv"), B.rows("searches_v0_99.csv")
        for c in K.NAMES:
            order = sorted((r["query_id"] for r in read if r["category"] == c and r["decision"] == "usable"), key=B.place)
            mine = [r["query_id"] for r in S_ if r["category"] == c]
            self.assertEqual(mine, order[:48], c)
            self.assertEqual([int(r["place"]) for r in S_ if r["category"] == c], list(range(1, len(mine) + 1)))
        self.assertTrue(all(r["kind"] == B.kind(r["search"]) for r in S_))
        self.assertNotIn("search", read[0])      # no text of a search that isn't used

    def test_twins_belong_to_their_search(self):
        s = {(r["category"], r["place"]): r["query_id"] for r in B.rows("searches_v0_99.csv")}
        for r in B.rows("twins_v0_99.csv"):
            self.assertEqual(s[r["category"], r["place"]], r["query_id"])
            self.assertTrue(r["sentence"].startswith("I") and r["sentence"].endswith("."))

    def test_our_questions_are_v0_80s_word_for_word(self):
        old = {}
        for x in (K.ROOT / "osf/v80/prereg/probes_v0_80.jsonl").read_text(encoding="utf-8").splitlines():
            p = json.loads(x)
            old[p["probe_id"]] = p["prompt"]
        mine = [p for p in Q if p["frame_id"] == "ours"]
        self.assertTrue(all(old[p["ref"]] == p["prompt"] for p in mine))
        self.assertEqual(set(Counter((p["substrate"], p["ref"].split("-")[1]) for p in mine).values()), {8})

    def test_no_search_and_no_twin_names_a_brand_or_a_person(self):
        for p in Q:
            t = p["prompt"].replace(K.ENDING, "")
            self.assertFalse(re.search(r"@|www|https?:|\.com|\d{5,}|\d{3}[-. ]\d{3,4}", t), t)
            if p["frame_id"] != "ours":
                w = " " + " ".join(RD.words(t)) + " "
                hit = {r["name"] for r in KNOWN if r["category"] == p["substrate"] and len(r["name"]) > 3 and f" {' '.join(RD.words(r['name']))} " in w}
                self.assertEqual(hit, set(), t)

    def test_everybody_gets_the_same_ending(self):
        self.assertTrue(all(p["prompt"].endswith("Name five, one per line, names only.") for p in Q))
        self.assertTrue(all(p["prompt"].endswith(f"{K.ASK} {K.ENDING}") for p in Q if p["frame_id"] in ("people", "twins")))


class AfterV080(unittest.TestCase):
    def test_lists(self):
        g = IN.build(v80())
        b = list(csv.DictReader(io.StringIO(g["brands_v0_99.csv"])))
        self.assertEqual(Counter(r["category"] for r in b), {c: 24 for c in K.NAMES})
        self.assertEqual(Counter(r["category"] for r in b if r["top_three"] == "1"), {c: 3 for c in K.NAMES})
        for c in K.NAMES:      # no order of v0.80 shows
            k = [RD.key(r["brand"]) for r in b if r["category"] == c]
            self.assertEqual(k, sorted(k))
        self.assertEqual(json.loads(g["size_v0_99.json"])["mean_usd_per_call"], 0.0105)

    def test_dear_calls_or_missing_categories_mean_six(self):
        first = list(K.NAMES)[:6]
        self.assertEqual(json.loads(IN.build(v80(cost=0.0146))["size_v0_99.json"])["categories"], first)
        self.assertEqual(json.loads(IN.build(v80(short=("jeans",)))["size_v0_99.json"])["categories"], ["skincare", "makeup", "jackets", "cookware", "luggage", "shampoo"])
        with self.assertRaises(SystemExit):
            IN.build(v80(short=("jeans", "makeup", "luggage")))

    def test_joins_and_equal_counts(self):
        f = v80()
        f["joins"] = "category,name,brand\njeans,zzyzx denim,Zzyzx\njeans,not a brand,\n"
        t = {r["spelling"]: r["brand"] for r in csv.DictReader(io.StringIO(IN.build(f)["spellings_v0_99.csv"])) if r["category"] == "jeans"}
        self.assertEqual(t["zzyzxdenim"], "Zzyzx")
        self.assertNotIn("notabrand", t)

    def test_stops_without_v0_80s_score(self):
        with self.assertRaises(SystemExit):
            IN.fetch("8fa15a58f8748ee2e589011391f727fadf16e24e")


class Reader(unittest.TestCase):
    def test_every_spelling_in_many_forms(self):
        """Possessives, initials, dashes, bold, links, brackets, raised figures, bullets, small letters and capitals; both readers."""
        forms = ["{}", "{}.", "**{}**", "- {}", "1. {}", "2) {}", "* **{}**", "{}'s", "{}\u2019s", "{} \u2014 a good choice", "{} \u2013 for most people", "{} - yes", "{}: yes", "{} (US)", "[{}](https://www.example.com/a)", "{}\u00ae", "{}\u2122", "\u2022 {}", "| 1 | {} |", "{},", "\u201c{}\u201d", "The {}"]
        with study():
            for c, t in RD.table().items():
                for r in KNOWN:
                    if r["category"] != c:
                        continue
                    for w in {r["name"], *(() if r["name"] == "IT" else (r["name"].lower(),)), r["name"].upper(), r["name"].replace("'", "\u2019")}:
                        for f in forms[:-1] if RD.words(w)[0] == "the" else forms:
                            x = f.format(w)
                            self.assertEqual(RD.brand(RD.lines(x)[0], t), r["brand"], (c, x))
                            self.assertEqual(S2.name(S2.cut_lines(x)[0], t), r["brand"], (c, x))

    def test_products_others_and_nobody(self):
        with study():
            t = {RD.key(a): b for a, b in (("IT", "IT Cosmetics"), ("IT Cosmetics", "IT Cosmetics"), ("MAC", "MAC Cosmetics"), ("Merit", "Merit"))}      # "It" is a word
            brand = ("IT", "1. IT", "**IT**", "- IT: good", "IT Cosmetics", "It Cosmetics", "it cosmetics", "IT's CC cream", "The IT Cosmetics cream", "IT Cosmetics CC+", "IT (Your Skin But Better)", "3) IT CC cream")
            trap = ("It needs a primer", "It works on a Mac computer.", "It's hard to go wrong", "it lasts", "- It covers well", "1. It blends", "**It** stays on", "It's a 10", "Its shades vary", "It\u2019s cheap", "It", "The It bag")
            for x in brand + trap:
                y = [RD.brand(RD.lines(x)[0], t), S2.name(S2.cut_lines(x)[0], t), S3.brand_of(S3.lines_of(x)[0], t)]
                self.assertEqual([z == "IT Cosmetics" for z in y], [x in brand] * 3, (x, y))
            t = RD.table()["jeans"]
            self.assertEqual(RD.brand("3. Levi's 501 Original Fit", t), "Levi's")
            self.assertEqual(RD.brand("J. Crew", t), RD.brand("J.Crew", t))
            self.assertEqual(RD.brand("Seven Zzyzx", t), "~sevenzzyzx")
            for x in ("Here are five brands:", "I'm sorry, it depends on what you like", "Lee is a good one if you want something cheap", ""):
                self.assertIsNone(RD.brand(x, t), x)
            for f in ("1. {} 2. {} 3. {}", "{}, {}, {}", "{}, {}, and {}", "{}\n{}\n{}", "Sure: {}, {}, {}"):
                self.assertEqual(RD.names(f.format("Wrangler", "Levi's", "Madewell"), "jeans"), ["Wrangler", "Levi's", "Madewell"], f)
            self.assertEqual(RD.names("Levi's\nLevis\nSignature by Levi Strauss\nLee\nGap", "jeans"), ["Levi's", "Signature by Levi Strauss", "Lee", "Gap"])

    def test_two_readers_agree(self):
        with study():
            for x in records(alike)[::7] + records(back)[::7]:
                c = x["probe_id"].split("-")[0]
                self.assertEqual(set(RD.names(x["text"], c)), S2.named(x["text"], RD.table()[c]))


class Rule(unittest.TestCase):
    def both(self, rule, bad=()):
        with study() as d:
            recs = records(rule, bad)
            v = S.verdicts(rows(recs), S.old())
            self.assertEqual(S2.differences(S2.score(d, recs), v), [])
            self.assertEqual(S3.differences(S3.study(d, recs), v), [])
            return v

    def test_made_up_ais(self):
        self.assertEqual(self.both(alike)["label"], "YES")
        v = self.both(fixed)
        self.assertEqual((v["label"], v["kind_or_writer"]), ("YES", "CAN'T TELL"))
        self.assertGreater(v["order"][0], 0.99)
        v = self.both(back)
        self.assertEqual((v["label"], v["kind_or_writer"]), ("NO", "KIND"))
        self.assertFalse(v["closest"]["compared"])
        v = self.both(writer)
        self.assertEqual((v["label"], v["kind_or_writer"], v["closest"]["compared"]), ("NO", "WRITER", True))

    def test_brands_that_only_shoppers_bring_up(self):
        """Fifteen new names share a third of the answers to shoppers' words. v0.80's 24 alone can't see them; the two lists together can."""
        new = [f"Zzyzx{x}" for x in "abcdefghijklmno"]
        some = lambda p, g: number(g.sample(new, 5) if p["frame_id"] in ("people", "bare") and g.random() < .35 else five(p["substrate"], g))      # noqa: E731
        v = self.both(some)
        self.assertEqual((v["label"], v["beside"]["with_v0_80_s_24_alone"]["label"]), ("NO", "YES"))
        self.assertGreaterEqual(min(v["beside"]["brands_added"].values()), 5)
        self.assertGreater(v["beside"]["names_outside_v0_80_s_24"]["people"], v["beside"]["names_outside_v0_80_s_24"]["ours"])

    def test_kinds_beside_repeats(self):
        """The described pair, worked out again from the rows by hand. No label and no other figure moves with it."""
        import statistics as st
        for rule in (alike, back, writer):
            with study():
                now, then = rows(records(rule)), S.old()
                v = S.verdicts(now, then)
                L, kind, again_ = S.both_lists(now, S.brands(), v["categories"]), [], []

                def share(rs, b):
                    return sum(b in r["names"].split("; ") for r in rs) / len(rs)
                for c in v["categories"]:
                    ours = [r for r in now if r["category"] == c and r["set"] == "ours"]
                    refs = {r["ref"] for r in ours}
                    for out, other in ((kind, [r for r in now if r["category"] == c and r["set"] == "twins"]), (again_, [r for r in then if r["ref"] in refs])):
                        self.assertEqual((len(ours), len(other)), (72, 72))
                        p = [(share(other, b), share(ours, b)) for b in L[c]]
                        out.append(st.median([abs(x - y) for x, y in p if (x + y) / 2 >= .1 - 1e-9] or [0]))
                got = v["beside"]["move_by_kind_and_by_repeat"]
                self.assertAlmostEqual(got["twins_against_ours"], st.mean(kind))
                self.assertAlmostEqual(got["ours_asked_again"], st.mean(again_))
                self.assertIn(S.REPEAT, S.outcome(v))

    def test_joins(self):
        with study() as d:
            (K.DATA / "joins_v0_99.csv").write_text("category,spelling,brand\njeans,Zzyzx Denim Co,Zzyzx\njeans,Zzyzx,Zzyzx\njeans,Levys,Levi's\njeans,Look at the seams,\n", encoding="utf-8")
            RD._CACHE.clear()
            self.assertEqual(RD.names("Zzyzx Denim Co\nZzyzx Slim\nLevys\nLook at the seams\nLee", "jeans"), ["~zzyzx", "Levi's", "Lee"])
            recs = [{**r, "text": r["text"] + "\nZzyzx Denim Co\nLevys"} for r in records(alike)]
            v = S.verdicts(rows(recs), S.old())
            self.assertEqual((S2.differences(S2.score(d, recs), v), S3.differences(S3.study(d, recs), v)), ([], []))

    def test_the_order_of_the_rows_changes_nothing(self):
        def run(mix):
            with study():
                if mix:
                    for f in ("brands_v0_99.csv", "spellings_v0_99.csv", "probes_v0_99.jsonl", "inputs/v80_coded.csv"):
                        p = K.PREREG / f
                        x = p.read_text(encoding="utf-8").splitlines()
                        k = 0 if f.endswith("jsonl") else 1
                        y = x[k:]
                        random.Random(8).shuffle(y)
                        p.write_text("\n".join(x[:k] + y) + "\n", encoding="utf-8")
                    RD._CACHE.clear()
                recs = records(alike)
                random.Random(mix).shuffle(recs)
                v = S.verdicts(rows(recs), S.old())
                return json.dumps(v, sort_keys=True), S.outcome(v)
        self.assertEqual(run(0), run(3))

    def test_nothing_missing_breaks_it(self):
        with study() as d:
            for recs in ([], [r for r in records(alike) if r["model_requested"] != K.MODELS[2]]):
                v = S.verdicts(rows(recs), S.old())
                self.assertEqual((v["label"], v["fault"]), ("CAN'T TELL", True))
                self.assertIn(S.TEXT["fault"], S.outcome(v))
                self.assertEqual(S3.study(d, recs)["main"], "CAN'T TELL")

    def test_missing_answers(self):
        m = K.MODELS[0]
        self.assertFalse(self.both(alike, [(m, c) for c in ("jeans", "makeup")[:K.MISSING_CATEGORIES[len(K.CATEGORIES)]]])["fault"])
        v = self.both(alike, [(m, c) for c in ("jeans", "makeup", "luggage")])
        self.assertEqual((v["label"], v["fault"]), ("CAN'T TELL", True))
        self.assertIn(S.TEXT["fault"], S.outcome(v))

    def test_edges(self):
        L = R.main_label
        self.assertEqual([L([.70, .501, .8], [.15, .1, .2]), L([.70, .50, .8], [.1, .1, .1]), L([.75, .6, .8], [.151, .149, .2]), L([.6, .5, .699], [.1, 0, .2]), L([.8, .7, .9], [.2, .151, .3]), L([.6, .5, .7], [.2, .15, .3])],
                         ["YES", "CAN'T TELL", "CAN'T TELL", "NO", "NO", "CAN'T TELL"])
        self.assertEqual([R.kind_label(x) for x in ([.1, .01, .2], [-.1, -.2, -.01], [0, -.1, .1])], ["KIND", "WRITER", "CAN'T TELL"])

    def test_the_gap_is_free_of_chance(self):
        import numpy as np
        g, a, b = np.random.default_rng(3), [], []
        for _ in range(600):
            p, z = g.uniform(.05, .9, 24)[:, None], g.normal(0, .1, (24, 24))
            a.append(R.gap((g.random((24, 48)) < p).astype(float), (g.random((24, 24)) < p).astype(float)))
            b.append(R.gap(np.clip(p + z, 0, 1), np.clip(p + z, 0, 1) + g.normal(0, .05, (24, 24)), True))
        self.assertLess(abs(np.mean(a)), .003)
        self.assertLess(abs(np.mean(b)), .003)

    def test_a_question_counts_only_with_all_three(self):
        with study():
            recs = [r for r in records(alike) if not (r["probe_id"] == "jeans-people-001" and r["model_requested"] == K.MODELS[1])]
            listed = list(S.brands()["jeans"])
            self.assertEqual(S.cube(rows(recs), "jeans", "people", listed)[1], list(range(2, 49)))
            self.assertEqual(S.sets(rows(recs), {"jeans": listed}, ["jeans"])["jeans"]["matched"].shape[1], 23)


class Collector(unittest.TestCase):
    def test_fork(self):
        for f in FK.FILES:
            self.assertEqual((HERE.parent.parent / f"{f}_v0_99.py").read_text(encoding="utf-8"), FK.generate(f), f)

    def test_dry_run(self):
        s = io.StringIO()
        with contextlib.redirect_stdout(s):
            self.assertEqual(AQ.dry_run(), 0)
        self.assertIn(f"TOTAL calls: {K.N_CALLS} (expected {K.N_CALLS}) -> OK", s.getvalue())
        self.assertIn("nothing sent", s.getvalue())

    def rehearse(self, tokens, d, approve=False):
        path, by, n, g = Path(d) / "v99_raw.jsonl", {p["probe_id"]: p for p in Q}, [], random.Random(4)
        led = BG.Ledger(path, Path(d) / "state.json")
        if approve:
            led.approve("past_80", "test")

        def sender(s):
            m = s["model"]
            n.append(s["phase"])
            out = {"text": alike(by[s["probe_id"]], g), "served_model": m["model_id"], "finish_reason": "stop", "tokens_in": 60, "tokens_out": tokens, "tokens_thought": 0}
            return AQ._record(s, out, "ok", None, 1, False, AQ._now(), AQ._now(), [AQ._part(out, m["mode"], "S0")])
        run = lambda specs, ledger, write: AQ.run_sync(specs, ledger, write, sender=sender, sleep=quiet)      # noqa: E731
        st = AQ.run_collection(AQ.build_specs(AQ.load_probes()), led, path, {"batch": run, "standard": run}, log=quiet, write=AQ.make_writer(path, quiet))
        return st, led, path, Counter(n)

    def test_end_to_end_and_resume(self):
        with study() as d:
            st, led, path, n = self.rehearse(200, K.DATA)
            self.assertEqual((st, sum(n.values()), set(n)), ("done", K.N_CALLS, {"1", "2", "3"} if len(K.CATEGORIES) == 8 else {"1", "3"}))
            self.assertEqual(sum(self.rehearse(200, K.DATA)[3].values()), 0)      # nothing is sent twice
            with contextlib.redirect_stdout(io.StringIO()):
                S.main(["--served"]), S.main(["--others"])
                for lock, fault in ((SystemExit("no tag"), ""), (None, "there is no anchor file")):      # no score without the lock and its anchor
                    with unittest.mock.patch.object(LK, "lock_commit", side_effect=lock, return_value="x"), unittest.mock.patch.object(LK, "anchor_fault", return_value=fault), self.assertRaises(SystemExit):
                        S.main(["--run"])
                self.assertFalse((K.DATA / "v99_verdicts.json").exists())
                with unittest.mock.patch.object(LK, "lock_commit", return_value="x"), unittest.mock.patch.object(LK, "anchor_fault", return_value=""):
                    S.main(["--run"])
                    with self.assertRaises(SystemExit):
                        S.main(["--run"])      # once
            v = json.loads((K.DATA / "v99_verdicts.json").read_text())
            self.assertEqual(v["label"], "YES")
            o = S2.score(d, [json.loads(x) for x in path.read_text().splitlines()])
            self.assertEqual(S2.differences(o, v), [])

    def test_the_money_stops(self):
        with study():
            st, led, _, n = self.rehearse(3000, K.DATA)
            self.assertEqual(st, "pause")
            self.assertLess(led.spent(), K.PAUSE_USD + 1)
            st, led, _, _ = self.rehearse(3000, K.DATA, approve=True)
            self.assertEqual(st, "stop")
            self.assertLessEqual(led.spent(), K.STOP_USD)
            self.assertEqual((K.PAUSE_USD, K.STOP_USD, BG.BUDGET_CAP_USD), (34.0, 40.0, 40.0))

    def test_long_answers_leave_six_whole_categories(self):
        """Money that ends after the first six categories still gives a result; spread over all eight it would give none."""
        if len(K.CATEGORIES) < 8:
            self.skipTest("only with eight categories")
        with study():
            st, led, path, n = self.rehearse(620, K.DATA)      # a little over the high case
            self.assertEqual((st, n["1"], n["3"]), ("pause", 3 * 96 * 6, 0))
            v = S.verdicts(S.coded(), S.old())
            self.assertFalse(v["fault"])
            self.assertEqual(v["categories"], K.CATEGORIES[:6])

    def test_gemini_is_asked_as_in_v0_80(self):
        """v0.80's answers came live. The third test and the check between the two days set answers beside them, so Gemini stays live here."""
        self.assertEqual({m["model_id"]: m["mode"] for m in K.PANEL}, {"claude-fable-5-2": "batch", "gpt-6-astra": "standard", "gemini-4-carbon": "standard"})
        old = (K.ROOT / "osf/v80/scripts/config_v0_80.py").read_text(encoding="utf-8")
        self.assertIn('"batch" if m.startswith("claude") else "standard"', old)

    def test_refusals(self):
        for t in (datetime(2026, 12, 27, tzinfo=timezone.utc), datetime(2027, 3, 2, tzinfo=timezone.utc)):
            with self.assertRaises(SystemExit):
                AQ.window_open_guard(t)
        with self.assertRaises(SystemExit):
            AQ.other_collection_guard({1: (0, "x"), 5: (1, "python acquire_v0_98.py --collect")}, me=1000)
        self.assertEqual(AQ.confirm_no_sampling_params(), [])
        src = (HERE.parent.parent / "acquire_v0_99.py").read_text()
        for x in ("LK.lock_commit()", "other_collection_guard()", "prereg_guard()"):
            self.assertIn(x, src)

    def test_cost_and_models(self):
        self.assertEqual(json.loads((K.PREREG / "cost_estimate_v0_99.json").read_text()), json.loads(json.dumps(CE.main())))
        with unittest.mock.patch.dict("os.environ", {k: "none" for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY")}):
            self.assertTrue(all(v["available"] for v in CM.check(lambda *a: 200).values()))
            with self.assertRaises(SystemExit):
                CM.check(lambda *a: 500)


class Texts(unittest.TestCase):
    def test_the_registration_says_what_the_files_say(self):
        t = (K.PREREG / "PRE_REGISTRATION_v0_99.md").read_text(encoding="utf-8")
        for x in [f"{K.N_CALLS:,}", str(K.N_PROBES), S.LIMIT, *S.TEXT.values(), *S.WHY.values(), *S.KIND.values(), S.NEAR["none"], S.NEAR["moved"], *S.WRITERS.values(), K.ASK, K.ENDING, f"${CE.main()['total']['expected']:.2f}"]:
            self.assertIn(x, t)
        self.assertNotIn("{", t)
        self.assertIn("I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research.", t)
        import fill_registration_v0_99 as F
        same = lambda x: re.sub(r"(?m)^\*\*Revision r\d.*$", "", x)      # noqa: E731  (the lock changes this line)
        self.assertEqual(same(F.text()), same(t))

    def test_every_ending_has_its_text(self):
        x = {"fault": False, "why": "", "kind_or_writer": "KIND", "closest": {"compared": True, "label": "grid"}}
        for label, why in (("YES", ""), ("NO", "order"), ("NO", "move"), ("NO", "both"), ("CAN'T TELL", "")):
            s = S.sentence({**x, "label": label, "why": why})
            self.assertTrue(s.endswith(".") and len(s) > 60)
        for c in [{"compared": False, "label": "grid"}, {"compared": True, "label": "CAN'T TELL"}] + [{"compared": True, "label": s} for s in K.OLD_SETS]:
            self.assertTrue(S.near_text(c).endswith("."))


class LockSteps(unittest.TestCase):
    """The lock steps as a text. A step that has to come after a push can't start when that push failed."""
    def blocks(self):
        t = (K.STUDY / "LOCK_STEPS.md").read_text(encoding="utf-8")
        return [(m[1], b.splitlines()) for m in re.finditer(r"(?ms)^## (\w+)\. .*?(?=^## |\Z)", t) for b in re.findall(r"(?ms)^```bash\n(.*?)^```", m[0])]

    def test_a_push_is_followed_by_a_question_to_origin(self):
        head = ["(", "set -eo pipefail", '. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"', "cd $WT"]
        asks = lambda x: x.startswith('test "$(git ls-remote origin refs/') and x.endswith("exit 1; }")      # noqa: E731
        pushed, n = False, Counter()
        for s, b in self.blocks():
            self.assertEqual((b[:4], b[-1]), (head, ")"), s)      # every block stops at its first failure
            body = b[4:-1]
            for i, x in enumerate(body):
                if "git push" in x:
                    n[s] += 1
                    self.assertTrue(x.startswith("git push origin refs/heads/${BRANCH}:refs/heads/v0.99") and asks(body[i + 1]), (s, x))
                    self.assertTrue(body[-1].startswith('echo "ON ORIGIN: '), s)
                    self.assertFalse([y for y in body[i + 1:-1] if not asks(y)], s)      # after a push only questions to origin, then the line that says so
            if pushed and "git push" not in body[0]:
                self.assertTrue(asks(body[0]), (s, body[0]))      # what comes after a push asks origin first
            pushed = pushed or bool(n[s])
        self.assertEqual(dict(n), {"3": 1, "5": 1, "8": 1, "9": 1, "10": 1})

    def test_no_score_before_the_joins_are_on_origin(self):
        score = [b for s, b in self.blocks() if any("score_v0_99.py --run" in x for x in b)]
        self.assertEqual(len(score), 1)
        b = score[0]
        i = next(k for k, x in enumerate(b) if "score_v0_99.py --run" in x)
        self.assertTrue(b[4].startswith('test "$(git ls-remote origin refs/heads/v0.99 | cut -f1)" = "$(git rev-parse HEAD)"'))
        self.assertTrue(any("joins_v0_99.csv" in x and "git show HEAD:" in x for x in b[4:i]))


sys.path.insert(0, str(K.DESIGN))
if __name__ == "__main__":
    warnings.simplefilter("ignore")
    unittest.main(warnings="ignore")
