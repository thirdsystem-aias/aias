#!/usr/bin/env python3
"""Tests of "Known by people, named by AI" on made-up numbers and answers. Every socket is blocked and no key is read.
Run: python3 osf/v79/scripts/tests/test_v0_79.py"""
import contextlib
import csv
import io
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import unicodedata as U
import unittest
from datetime import datetime, timedelta, timezone
from functools import partial
from pathlib import Path
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]


def _blocked(*a, **k):
    raise AssertionError("network blocked in tests")


socket.socket.connect = _blocked
socket.create_connection = _blocked

import numpy as np                    # noqa: E402

import answers_v0_79 as AN             # noqa: E402
import _fork_v0_79 as FK              # noqa: E402
import acquire_v0_79 as AQ            # noqa: E402
import budget_v0_79 as BG             # noqa: E402
import build_registry_v0_79 as R      # noqa: E402
import check_models_v0_79 as CM       # noqa: E402
import config_v0_79 as K              # noqa: E402
import cost_estimate_v0_79 as CE      # noqa: E402
import lock_v0_79 as LK               # noqa: E402
import reader_v0_79 as RD             # noqa: E402
import score_v0_79 as S               # noqa: E402
import searches_v0_79 as G            # noqa: E402
import texts_v0_79 as TX              # noqa: E402

PROBES = [json.loads(x) for x in (K.PREREG / "probes_v0_79.jsonl").read_text(encoding="utf-8").splitlines()]
B = S.brands()
quiet = lambda *_: None               # noqa: E731
ONE = {c: [b for b, k in zip(B["brand"], B["category"]) if k == c] for c in K.CATEGORIES}
SIGNS = set("\u2020\u2021\u00a7")


def rec(p, m, run, text, served=None, **kw):
    return {"call_id": f"{p['probe_id']}|{m}|{run}", "probe_id": p["probe_id"], "model_requested": m, "served_model": served or m, "run": run, "status": "ok", "error": None, "text": text, "finish_reason": "end_turn", **kw}


class Registry(unittest.TestCase):
    def test_comes_out_again(self):
        for f, t in R.build()[0].items():
            self.assertEqual((K.PREREG / f).read_text(encoding="utf-8"), t, f)

    def test_numbers_the_registration_prints(self):
        self.assertEqual((len(B["brand"]), len(PROBES), K.N_CALLS, int(np.isfinite(B["price_step"]).sum()), int((B["asked_before"] != "").sum())), (177, 68, 612, 82, 51))
        p = [c for c in K.CATEGORIES if np.isfinite(B["price_step"][B["category"] == c]).any()]
        self.assertEqual(len(p), 8)
        for c in p:
            self.assertTrue(np.isfinite(B["price_step"][B["category"] == c]).all())
            self.assertGreater(len(set(B["price_step"][B["category"] == c])), 1)

    def test_questions_name_no_brand(self):
        for p in PROBES:
            self.assertFalse([b for b in ONE[p["substrate"]] if re.search(rf"\b{re.escape(b)}\b", p["prompt"])], p["prompt"])

    def test_one_term_a_brand_and_no_term_twice(self):
        T = G.units()
        self.assertEqual({(t["category"], t["brand"]) for t in T}, set(zip(B["category"], B["brand"])))
        for q in (0, 1):
            terms = [t["term"] for t in T] if q == 0 else [t["backup"] for t in T if t["backup"]]
            self.assertEqual(len(terms), len(set(terms)))
        for t in T:
            self.assertRegex(t["term"], r"^/[mg]/[0-9a-z_]+$" if t["kind"] == "topic" else r"^[a-z &'0-9.-]+$", t["brand"])
            self.assertNotIn(",", t["term"] + t["backup"])
            if t["ambiguous"] == "1":
                self.assertEqual(t["backup"], "", t["brand"])

    def test_every_price_step_and_year_has_a_source_or_says_that_it_has_none(self):
        s = R.read("sources_v0_79.csv")
        self.assertEqual((sum(r["what"] == "price step" for r in s), sum(r["what"] == "year" for r in s)), (82, 177))
        for r in s:
            self.assertIn(r["confirmed"], ("yes", "partly", "no", "disagrees"))
            self.assertTrue(r["page"] or r["confirmed"] == "no", r)

    def test_marks(self):
        m = dict(zip(B["brand"], B["mark"]))
        self.assertTrue(all(set(x) <= SIGNS for x in m.values()))
        for b, s in (("Nike", "\u2020"), ("Kroger", "\u2020\u2021"), ("Target", "\u2021"), ("Aveeno", "\u00a7"), ("Subway", ""), ("Holiday Inn", ""), ("Chase", "")):
            self.assertEqual(m[b], s, b)


class Reading(unittest.TestCase):
    def one(self, text, c):
        return [RD.code_line(x, c) for x in RD.lines(text, c)][:10]

    def test_every_accepted_name_is_read_back(self):
        rows = RD.table("names_v0_79.csv")
        self.assertEqual(len(rows), len({(r["category"], r["name"]) for r in rows}))
        for r in rows:
            a, c = r["name"], r["category"]
            for t in (a, a.upper(), a.lower(), f"**{a}**", a + ".", a + "\u2122", a + "\u00ae", U.normalize("NFD", a), a.replace("&", "and"), a.replace("-", "\u2011"), a.replace(" ", "\u00a0"), a.replace("'", "\u2019"), a.replace("'", ""), f"{a} (a classic)", f"{a} - smooth and easy", f"{a}: good value", f"Best: {a}", f"Best overall - {a}"):
                self.assertEqual(self.one("1. " + t + "\n2. Zzyzx\n3. Qwerty House", c), [r["brand"], "OTHER", "OTHER"], (c, t))

    def test_no_name_means_two_brands_of_one_question(self):
        seen = {}
        for r in RD.table("names_v0_79.csv"):
            k = (r["category"], re.sub(r"[^a-z0-9]", "", RD.fold(r["name"])))
            self.assertIn(seen.setdefault(k, r["brand"]), (r["brand"],), k)

    def test_layouts(self):
        for c in K.CATEGORIES:
            v = ONE[c][:5]
            n = lambda f: "\n".join(f.format(i + 1, x) for i, x in enumerate(v))      # noqa: E731
            for name, t in {"plain": n("{}. {}"), "bracket": n("{}) {}"), "hash": n("#{} {}"), "bold number": n("**{}.** {}"), "bold line": n("**{}. {}**"), "bullets": n("- {1}"), "stars": n("* **{1}** - a good one"), "plain lines": n("{1}"), "number and space": n("{} {}"),
                            "one line": " ".join(f"{i + 1}. {x}" for i, x in enumerate(v)), "commas": ", ".join(v), "sentence": "I'd recommend " + ", ".join(v[:4]) + " and " + v[4] + ".", "table": "| Rank | Brand | Why |\n|---|---|---|\n" + n("| {} | {}\u2122 | good |"),
                            "opening and closing": "Here are five good ones:\n\n" + n("{}. {}") + "\n\nPrices vary, so check your local store. Enjoy!", "labels": f"Best overall: {v[0]}\nBest value: {v[1]}\nPremium: {v[2]}\nRunner-up: {v[3]}\nAlso: {v[4]}", "long dash": n("{}. {} \u2014 dependable, easy to find")}.items():
                self.assertEqual(self.one(t, c), v, (c, name, t))

    def test_awkward_answers(self):
        for c, t, want in AN.A:
            r, _ = RD.code_rows([rec({"probe_id": "p"}, K.MODELS[0], 1, t)], [{"probe_id": "p", "substrate": c, "frame_id": "f"}])
            self.assertEqual([x for x in r[0]["codes"].split("|") if x not in ("OTHER", "NONE")], [x for x in want.split("|") if x], (c, t))

    def test_refusals_are_no_brand(self):
        for t in ("I can't recommend one without knowing what you like.", "What is your budget?", "None", "N/A", "Sorry, I'm unable to help with that."):
            for c in K.CATEGORIES:
                self.assertLessEqual(set(self.one(t, c)), {"NONE"}, t)

    def test_another_model_a_repeat_and_an_empty_answer(self):
        p, m = PROBES[0], K.MODELS[1]
        a, b = ONE[p["substrate"]][:2]
        rows, wrong = RD.code_rows([rec(p, m, 1, f"1. {a}\n2. {a}\n3. {b}"), rec(p, m, 2, a, served="other-1"), rec(p, m, 3, "Which kind do you like?"), rec(p, m, 4, a, finish_reason="max_tokens")], PROBES)
        self.assertEqual([r["codes"] for r in rows], [f"{a}|{b}", "NONE", a])
        self.assertEqual((len(wrong), [r["cut_off"] for r in rows]), (1, [0, 0, 1]))


def answers(y, value=None, skip=lambda p, m, r: False):
    """Raw answers in which each brand is named at a rate that follows y."""
    rng, out = np.random.default_rng(1), []
    for p in PROBES:
        i = np.where(B["category"] == p["substrate"])[0]
        v = y if value is None or p["frame_id"] != "value" else value
        for m in K.MODELS:
            for r in range(1, K.RUNS + 1):
                if not skip(p, m, r):
                    k = K.ASK[p["substrate"]]
                    s = i[np.argsort(-(v[i] + rng.normal(0, 0.25, len(i))))][:max(3, k // 2)]
                    out.append(rec(p, m, r, "\n".join(f"{n + 1}. {B['brand'][j]}" for n, j in enumerate(s))))
    return out


def ranks(k):
    return S.group_ranks(np.nan_to_num(k), B["category"])


SEARCHED = 0.6 * ranks(B["known"]) + 0.8 * np.random.default_rng(7).normal(0, .29, K.N_BRANDS)


class Verdicts(unittest.TestCase):
    def score(self, y, **kw):
        rows, _ = RD.code_rows(answers(y, **kw), PROBES)
        return S.analyse(rows, {**B, "searched": SEARCHED}, full=False)

    def test_from_text_to_verdict(self):
        k, c = ranks(B["known"]), ranks(B["price_step"])
        r = self.score(3 * k)["verdicts"]
        self.assertEqual((r["H_Adds"], r["H_Known"]), ("CONFIRMED", "CONFIRMED"))
        self.assertNotEqual(r["H_Cheap"], "CONFIRMED")
        self.assertEqual(self.score(2 * k + 3 * c)["verdicts"]["H_Cheap"], "CONFIRMED")
        r = self.score(2 * k - 3 * c)["tests"]["H_Cheap"]
        self.assertEqual((r["label"], r["note"]), ("FALSIFIED", "the link runs the other way"))
        self.assertEqual(self.score(-3 * k)["verdicts"]["H_Known"], "FALSIFIED")

    def test_a_missing_model_or_question(self):
        k = 3 * ranks(B["known"])
        self.assertEqual(set(self.score(k, skip=lambda p, m, r: m == K.MODELS[0])["verdicts"].values()), {"UNDETERMINED"})
        r = self.score(k, skip=lambda p, m, r: p["substrate"] == "beers" and m == K.MODELS[2] and r > 1)
        self.assertEqual(r["questions_left_out"], ["beers"])
        self.assertEqual(r["tests"]["H_Known"]["brands"], 171)

    def test_statistics_against_slow_ones(self):
        rng = np.random.default_rng(5)
        g = np.repeat(["a", "b", "c"], [9, 12, 15])
        y, h, x = rng.normal(size=(3, 36))
        y = y + h + x
        a, b, c = (S.group_ranks(v, g) for v in (y, h, x))
        res = [v - b * (v @ b) / (b @ b) for v in (a, c)]
        I = S.stats(y, h, g, x)
        self.assertAlmostEqual(I[0][0], np.corrcoef(*res)[0, 1], 9)

        def part(a, b, c, keep, R):      # leaves out one brand, with ranks kept and means taken again
            a, b, c = (np.concatenate([v[keep & (g == k)] - v[keep & (g == k)].mean() for k in "abc"]) for v in (a, b, c))
            bb = b @ b * R
            return (a @ c - (a @ b) * (b @ c) / bb) / np.sqrt((a @ a - (a @ b) ** 2 / bb) * (c @ c - (b @ c) ** 2 / bb))
        from scipy.stats import t as tdist
        for R, (r, lo, hi) in zip(K.RELS, I):
            j = np.arctanh([part(a, b, c, np.arange(36) != i, R) for i in range(36)])
            se = np.sqrt(35 / 36 * ((j - j.mean()) ** 2).sum())
            w = tdist.ppf(.975, 36 - 3 - 2) * se
            self.assertAlmostEqual(lo, np.tanh(np.arctanh(r) - w), 8)
            self.assertAlmostEqual(hi, np.tanh(np.arctanh(r) + w), 8)

    def test_labels(self):
        self.assertEqual([S.label([(0, a, b)], 0, .2) for a, b in ((.01, .5), (-.1, .19), (-.1, .3), (.01, .1), (0, .3))], ["CONFIRMED", "FALSIFIED", "UNDETERMINED", "CONFIRMED", "UNDETERMINED"])
        self.assertEqual(S.label([(0, .1, .5), (0, -.1, .5)], 0, .2), "UNDETERMINED")

    def test_no_random_number_in_the_scorer(self):
        for n in ("score_v0_79.py", "reader_v0_79.py", "texts_v0_79.py"):
            self.assertNotRegex((HERE.parent / n).read_text(encoding="utf-8"), r"random\.|default_rng")

    def test_side_runs_and_table(self):
        rows, _ = RD.code_rows(answers(3 * ranks(B["known"])), PROBES)
        b = {**B, "searched": SEARCHED}
        d = S.analyse(rows, b)["beside"]
        self.assertFalse([k for k, v in d.items() if isinstance(v, dict) and "label" in v])
        self.assertEqual(d["H_Known, without the marked brands"]["brands"], int((B["mark"] == "").sum()) - self.lost())
        t = S.markdown(rows, b)
        self.assertEqual(t.count("\n## "), 17)
        self.assertEqual(len(S.table(rows, b)), 177)
        for w in ("winner", "best brand", "CONFIRMED"):
            self.assertNotIn(w, t)

    @staticmethod
    def lost():
        """brands of a question that keeps fewer than five once the marked ones are out"""
        n = {c: int(((B["category"] == c) & (B["mark"] == "")).sum()) for c in K.CATEGORIES}
        return sum(v for v in n.values() if v < K.MIN_IN_CATEGORY)

    def test_every_outcome_has_its_text(self):
        for t in S.SPEC:
            for lab in ("CONFIRMED", "FALSIFIED", "UNDETERMINED"):
                for note in ("", "the link runs the other way", "it rests on one question: hotels"):
                    v = {"intervals": [[.1, -.1, .3], [.1, -.2, .3]], "brands": 80, "note": note}
                    s = TX.one(t, lab, v)
                    self.assertNotIn("{", s)
                    self.assertIn("\u22120.20", s)
        s = TX.one("H_Liked", "UNDETERMINED", {"intervals": [[.1, -.1, .3], [-.6, -.98, .7]], "brands": 177, "note": ""})
        self.assertIn("can't be allowed for", s)
        for x in TX.GATE:
            self.assertNotIn("{", TX.gate_text({"result": x, "corrected": [.7, .6, .8], "brands_used": 170, "questions": 17, "agreement_of_the_pulls": .9}))


class Net:
    """A made-up search service in a folder."""
    def __init__(self, d, tie=.6, dead=(), noise=.1):
        self.d = Path(d)
        (self.d / "net").mkdir()
        rng = np.random.default_rng(3)
        x = tie * ranks(B["known"]) * 3.4 + np.sqrt(1 - tie ** 2) * rng.normal(size=177)
        self.vol = dict(zip(B["brand"], np.exp(1.2 * x)))
        self.T = {t["brand"]: t for t in G.units()}
        v = {}
        for b, a in self.vol.items():
            v[self.T[b]["term"]] = 0.0 if b in dead else float(a)
            if self.T[b]["backup"]:
                v[self.T[b]["backup"]] = float(a)
        self.write("sim", {"volume": v, "noise": noise, "seed": 1})

    def write(self, n, o):
        (self.d / f"net/{n}.json").write_text(json.dumps(o))

    def run(self, *a, day=4, hour=12):
        o = io.StringIO()
        with contextlib.redirect_stdout(o), contextlib.redirect_stderr(o):
            c = G.main([*a, "--mock", str(self.d / "net"), "--data", str(self.d / "data"), "--sleep", "0", "--now", f"2027-01-{day:02d}T{hour:02d}:00:00+00:00"])
        return c, o.getvalue()

    def all(self):
        return [self.run("size")[0]] + [self.run("pull", "--n", str(n), day=4 + n)[0] for n in (1, 2, 3)] + [self.run("gate", day=8)[0]]

    def gate(self):
        return json.loads((self.d / "data/v79_gate.json").read_text())


class Gate(unittest.TestCase):
    def test_number_of_requests(self):
        p = G.plan()
        self.assertEqual((p["bundles_a_pull"], p["expected"], p["cap"]), (47, 188, 260))

    def test_joins_give_the_true_order(self):
        with tempfile.TemporaryDirectory() as d:
            n = Net(d)
            self.assertEqual(n.all(), [0, 0, 0, 0, 0])
            g = n.gate()
            self.assertEqual((g["result"], g["brands_with_a_term"], g["questions"]), ("GO", 177, 17))
            self.assertLessEqual(g["requests"], K.SEARCH_CAP)
            from scipy.stats import spearmanr
            s = {r["brand"]: float(r["searched"]) for r in csv.DictReader((n.d / "data/v79_searched.csv").read_text(encoding="utf-8").splitlines())}
            for c in K.CATEGORIES:
                self.assertGreater(spearmanr([s[b] for b in ONE[c]], [n.vol[b] for b in ONE[c]])[0], .85, c)
            self.assertIn("read once", n.run("gate", day=9)[1])
            self.assertEqual(TX.gate_text(g)[:5], "Being")

    def test_too_close_stops(self):
        with tempfile.TemporaryDirectory() as d:
            n = Net(d, tie=.99)
            self.assertEqual(n.all()[-1], 4)
            self.assertEqual(n.gate()["result"], "STOP: TOO CLOSE TO TELL APART")

    def test_a_dead_topic_takes_its_second_term_or_leaves(self):
        with tempfile.TemporaryDirectory() as d:
            n = Net(d, dead=("Marriott", "Costco", "Target"))
            self.assertEqual(n.all()[-1], 0)
            g = n.gate()
            self.assertEqual(g["terms_replaced_by_the_second"], ["Costco"])
            self.assertEqual(g["brands_without_a_term"], ["Marriott", "Target"])

    def test_rules_of_the_gate(self):
        k, s, g = B["known"], np.random.default_rng(0).normal(size=177), B["category"]
        self.assertEqual(G.decide(k, s, g, .95)["result"], "GO")
        self.assertEqual(G.decide(k, s, g, .79)["result"], "STOP: SEARCH NUMBERS NOT STEADY")
        t = s.copy()
        t[:28] = np.nan
        self.assertEqual(G.decide(k, t, g, .95)["result"], "STOP: TOO FEW TERMS")
        self.assertEqual(G.decide(k, k, g, .95)["result"], "STOP: TOO CLOSE TO TELL APART")

    def test_failures_hours_and_order(self):
        with tempfile.TemporaryDirectory() as d:
            n = Net(d)
            self.assertEqual(n.run("size")[0], 0)
            J = json.loads((n.d / "data/v79_bundles.json").read_text())
            bad = J["terms"][J["bundles"]["hotels"][0][0]]["term"]
            n.write("fail", [bad])
            c, o = n.run("pull", "--n", "1", day=5)
            self.assertEqual(c, 3)
            self.assertIn("run this pull once more", o)
            before = json.loads((n.d / "data/v79_requests.json").read_text())["sent"]
            n.write("fail", [])
            self.assertEqual(n.run("pull", "--n", "1", day=5)[0], 0)
            self.assertLessEqual(json.loads((n.d / "data/v79_requests.json").read_text())["sent"] - before, 2)      # only what was missing
            self.assertIn("hours", n.run("pull", "--n", "2", day=5, hour=20)[1])
            self.assertIn("isn't whole", n.run("gate", day=6)[1])
            self.assertEqual(n.run("pull", "--n", "2", day=6)[0], 0)
            self.assertIn("closed", n.run("pull", "--n", "1", day=6)[1])

    def test_a_hole_in_one_pull_costs_no_brand_and_in_two_costs_the_question(self):
        for holes, lost in ((1, 0), (2, 9)):
            with tempfile.TemporaryDirectory() as d:
                n = Net(d)
                n.run("size")
                J = json.loads((n.d / "data/v79_bundles.json").read_text())
                for i in (1, 2, 3):
                    n.write("fail", [J["terms"][J["bundles"]["hotels"][0][0]]["term"]] if i <= holes else [])
                    n.run("pull", "--n", str(i), day=4 + i)
                n.run("gate", day=9)
                self.assertEqual(177 - n.gate()["brands_with_a_term"], lost)

    def test_the_cap_holds(self):
        with tempfile.TemporaryDirectory() as d:
            n = Net(d)
            (n.d / "data").mkdir()
            (n.d / "data/v79_requests.json").write_text(json.dumps({"sent": K.SEARCH_CAP - 3}))
            c, o = n.run("size")
            self.assertEqual(c, 2)
            self.assertIn("cap", o)
            self.assertEqual(json.loads((n.d / "data/v79_requests.json").read_text())["sent"], K.SEARCH_CAP)

    def test_nothing_real_goes_out_early(self):
        self.assertEqual(K.NOT_BEFORE, datetime(2026, 12, 24, 21, tzinfo=timezone.utc))
        self.assertGreater(K.NOT_BEFORE, datetime(2026, 12, 24, 20, 12, tzinfo=timezone.utc) + timedelta(minutes=45))
        keep = LK.lock_commit, LK.anchor_fault, G.allowance, K.NOT_BEFORE
        try:
            with tempfile.TemporaryDirectory() as d:
                a = lambda **k: G.argparse.Namespace(**{"mock": None, "data": d, "pull3_done": None, "cmd": "size", "now": None, "sleep": 0, **k})      # noqa: E731
                LK.lock_commit = lambda *x: "c"
                LK.anchor_fault = lambda c: "there is no anchor file"
                self.assertRaisesRegex(G.Refused, "anchor", G.guard, a())
                LK.anchor_fault = lambda c: ""
                K.NOT_BEFORE = datetime.now(timezone.utc) + timedelta(hours=1)
                self.assertRaisesRegex(G.Refused, "third pull", G.guard, a(pull3_done="x, now"))
                K.NOT_BEFORE = datetime.now(timezone.utc) - timedelta(hours=1)
                self.assertRaisesRegex(G.Refused, "pull 3 comes first", G.guard, a())
                os.environ["SERPAPI_KEY"] = "stub"
                G.allowance = lambda: {"total_searches_left": 200}
                self.assertRaisesRegex(G.Refused, "200 searches left", G.guard, a(pull3_done="a person, today"))
                G.allowance = lambda: {"total_searches_left": 1000}
                G.guard(a())
        finally:
            LK.lock_commit, LK.anchor_fault, G.allowance, K.NOT_BEFORE = keep
            os.environ.pop("SERPAPI_KEY", None)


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
            m = NS(content=[NS(type="text", text="A brand")], usage=NS(input_tokens=60, output_tokens=self.out), model=r["params"]["model"], stop_reason="end_turn")
            yield NS(custom_id=r["custom_id"], result=NS(type="succeeded", message=m))


class PaidRun(unittest.TestCase):
    def test_fork_regenerates_and_calls_are_unchanged(self):
        mine = (HERE.parent / "acquire_v0_79.py").read_text(encoding="utf-8")
        self.assertEqual(FK.generate(), mine)
        src = subprocess.run(["git", "show", FK.SRC], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout

        def fn(t, name):
            i = t.index(f"\ndef {name}(")
            return t[i:t.find("\n\n\n", i)]
        for name in ("call_anthropic_current", "call_openai_current", "call_google_current", "_call_with_retry", "_record", "send_call", "anthropic_params", "parse_anthropic_blocks", "_batch_message_out", "_finish_batch", "prereg_guard"):
            self.assertEqual(fn(src, name), fn(mine, name), name)
        self.assertLess(mine.index("LK.gate_guard()"), mine.index("specs = [s for s in build_specs"))

    def test_no_answer_before_the_gate(self):
        old = K.DATA
        with tempfile.TemporaryDirectory() as d:
            K.DATA = Path(d)
            try:
                self.assertRaisesRegex(SystemExit, "not read yet", LK.gate_guard)
                (K.DATA / "v79_gate.json").write_text('{"result": "STOP: TOO FEW TERMS"}')
                self.assertRaisesRegex(SystemExit, "TOO FEW", LK.gate_guard)
                (K.DATA / "v79_gate.json").write_text('{"result": "GO"}')
                self.assertTrue(LK.gate_guard())
            finally:
                K.DATA = old

    def go(self, d, out_tokens, fail=lambda s: False):
        path, cl = Path(d) / "raw.jsonl", FakeBatches(out_tokens)
        led = BG.Ledger(path, Path(d) / "state.json")

        def fake(spec):
            if fail(spec):
                return AQ._record(spec, None, "error", "transient: stub", 3, False, AQ._now(), AQ._now(), [])
            out = {"text": "A brand", "served_model": spec["model"]["model_id"], "tokens_in": 60, "tokens_out": out_tokens}
            return AQ._record(spec, out, "ok", None, 1, False, AQ._now(), AQ._now(), [AQ._part(out, "standard", "S0")])
        runners = {"batch": partial(AQ.run_anthropic_batch, client=cl, poll=0, sleep=quiet, journal=Path(d) / "j.jsonl"), "standard": partial(AQ.run_sync, sender=fake, sleep=quiet)}
        return AQ.run_collection(AQ.build_specs(PROBES), led, path, runners, log=quiet), led, path

    def test_whole_run_then_resume_sends_nothing_twice(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, 400, fail=lambda s: s["model"]["model_id"] == "gpt-6-astra" and s["run"] == 2)
            self.assertEqual((st, len(AQ.done_ids(path))), ("done", K.N_CALLS - K.N_PROBES))
            n = len(path.read_text().splitlines())
            st, led, path = self.go(d, 400)
            self.assertEqual((st, len(AQ.done_ids(path)), len(path.read_text().splitlines()) - n), ("done", K.N_CALLS, K.N_PROBES))
            self.assertLess(led.spent(), K.PAUSE_USD)

    def test_runaway_pauses_and_never_passes_24_dollars(self):
        self.assertEqual((K.PAUSE_USD, K.STOP_USD), (20.0, 24.0))
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, 9000)
            self.assertIn(st, ("pause", "stop"))
            self.assertLessEqual(led.spent(), K.STOP_USD)
            again = BG.Ledger(path, Path(d) / "state.json")
            again.approve("past_80", "test")
            self.assertEqual(again.reserve(K.STOP_USD - again.spent() + 0.01)[0], "stop")
            st, led, path = self.go(d, 9000)
            self.assertLessEqual(led.spent(), K.STOP_USD)

    def test_the_calls_add_up_and_nothing_is_on_disk(self):
        o = io.StringIO()
        with contextlib.redirect_stdout(o):
            self.assertEqual(AQ.dry_run(), 0)
        self.assertIn(f"(expected {K.N_CALLS}) -> OK", o.getvalue())
        self.assertFalse(K.DATA.exists())
        self.assertFalse(K.ANCHOR.exists())

    def test_cost_and_limits(self):
        d = CE.main(write=False)
        self.assertEqual(d, json.loads((K.PREREG / "cost_estimate_v0_79.json").read_text()))
        self.assertLess(d["total"]["expected"], K.PAUSE_USD)
        self.assertLess(d["total"]["high"], K.STOP_USD)
        self.assertLess(d["total"]["expected"] + d["most_held_at_once_usd"], K.PAUSE_USD)
        self.assertEqual((BG.Ledger("x", "y").pause_at, BG.Ledger("x", "y").cap), (K.PAUSE_USD, K.STOP_USD))
        for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY"):
            os.environ.setdefault(k, "stub")
        self.assertEqual(K.blocking([m for m, v in CM.check(lambda u, h: 404 if "carbon" in u else 200).items() if v["available"]]), ["gemini-4-carbon"])


class Papers(unittest.TestCase):
    """The registration and the run sheet say what the code does."""
    P = (K.PREREG / "PRE_REGISTRATION_v0_79.md").read_text(encoding="utf-8") if (K.PREREG / "PRE_REGISTRATION_v0_79.md").exists() else ""
    L = (K.STUDY / "LOCK_STEPS.md").read_text(encoding="utf-8") if (K.STUDY / "LOCK_STEPS.md").exists() else ""

    def test_the_registered_texts_are_printed(self):
        for d in (TX.GATE, *TX.T.values()):
            for v in d.values():
                self.assertIn(v, self.P)
        for v in TX.OTHER_WAY.values():
            self.assertIn(v, self.P)
        for q in K.QUESTIONS.values():
            self.assertIn(q.split("{w}")[0], self.P)

    def test_no_open_bracket(self):
        self.assertFalse(re.findall(r"\[(?!\d)[^\]]*\](?!\()", self.P))

    def test_limits_and_guards_in_the_run_sheet(self):
        for x in ("Hard stop: $24", "--pull3-done", "14:12", "15:00", "No early use", ">> $LOGS/collect79.log"):
            self.assertIn(x, self.L)
        rx = re.compile(re.search(r"grep -qiE '([^']+)'", self.L).group(1).replace("(^|[^a-z])", r"(?:^|[^a-z])"), re.I)
        for x in ("sk-" + "proj-Ab12Cd34", "AIza" + "SyA1b2C3d4", "Incorrect API key provided"):
            self.assertTrue(rx.search('{"error": "' + x + '"}'), x)

    def test_no_local_path_in_any_file(self):
        for p in K.STUDY.rglob("*"):
            if p.is_file() and p.suffix in (".py", ".md", ".csv", ".json", ".jsonl"):
                self.assertNotRegex(p.read_text(encoding="utf-8"), "/" + r"Users/|_runner_" + "tmp|r12\\d\\d_ctl", p.name)


if __name__ == "__main__":
    unittest.main(verbosity=1)
