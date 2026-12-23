#!/usr/bin/env python3
"""Tests of "What the shelf says" on made-up answers. Every socket is blocked and no key is read.
Run: python3 osf/v72/scripts/tests/test_v0_72.py"""
import csv
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import unicodedata as U
import unittest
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

import answers_v0_72 as AN             # noqa: E402
import _fork_v0_72 as FK              # noqa: E402
import acquire_v0_72 as AQ            # noqa: E402
import budget_v0_72 as BG             # noqa: E402
import build_registry_v0_72 as R      # noqa: E402
import check_models_v0_72 as CM       # noqa: E402
import config_v0_72 as K              # noqa: E402
import cost_estimate_v0_72 as CE      # noqa: E402
import outside_v0_72 as O             # noqa: E402
import power_v0_72 as PW              # noqa: E402
import score_v0_72 as S               # noqa: E402

PROBES = [json.loads(x) for x in (K.PREREG / "probes_v0_72.jsonl").read_text(encoding="utf-8").splitlines()]
B = O.brands()
quiet = lambda *_: None               # noqa: E731
ONE = {c: [b for b, k in zip(B["brand"], B["category"]) if k == c] for c in K.CATEGORIES}


def rec(p, m, run, text, served=None, **kw):
    return {"call_id": f"{p['probe_id']}|{m}|{run}", "probe_id": p["probe_id"], "model_requested": m, "served_model": served or m, "run": run, "status": "ok", "error": None, "text": text, "finish_reason": "end_turn", **kw}


class Registry(unittest.TestCase):
    def test_comes_out_again(self):
        files, _, _ = R.build()
        for f, t in files.items():
            self.assertEqual((K.PREREG / f).read_text(encoding="utf-8"), t, f)

    def test_every_category_has_enough_brands_and_no_brand_twice(self):
        for c in K.CATEGORIES:
            self.assertGreaterEqual(len(ONE[c]), K.MIN_IN_CATEGORY)
            self.assertEqual(len(ONE[c]), len(set(ONE[c])))

    def test_every_name_in_the_lists_of_the_config_is_a_brand(self):
        for x in vars(K).values():
            if isinstance(x, (set,)) and x and all(isinstance(i, str) for i in x):
                self.assertLessEqual(x, set(B["brand"]))

    def test_questions_name_no_brand(self):
        for p in PROBES:
            self.assertFalse([b for b in ONE[p["substrate"]] if re.search(rf"\b{re.escape(b)}\b", p["prompt"])], p["prompt"])
        self.assertEqual(len(PROBES), K.N_PROBES)

    def test_an_unread_name_stops_the_builder(self):
        p = K.INPUTS / "names_read_v0_72.csv"
        self.assertNotIn(",no\n", p.read_text(encoding="utf-8"))
        old, R.csv.DictReader = csv.DictReader, csv.DictReader
        try:
            if "liters" == "liters":
                rules, O.RULES = O.RULES, {**O.RULES, "vodka": [(4, re.compile("SWELL"), "Tito's")] + O.RULES["vodka"]}
                try:
                    self.assertRaises(SystemExit, R.check_read, R.registry()[0])
                finally:
                    O.RULES = rules
            else:
                reg = R.registry()
                reg[0] = {**reg[0], "entity": "Another Company Inc."}
                self.assertRaises(SystemExit, R.check_read, reg)
        finally:
            R.csv.DictReader = old


class Reading(unittest.TestCase):
    def one(self, text, c):
        return [S.code_line(x, c) for x in S.lines(text, c)][:K.WANT]

    def test_every_accepted_name_is_read_back(self):
        rows = S.table("names_v0_72.csv")
        self.assertEqual(len(rows), len({(r["category"], S.fold(r["name"])) for r in rows}))
        for r in rows:
            a, c = r["name"], r["category"]
            for t in (a, a.upper(), a.lower(), f"**{a}**", a + ".", a + "\u2122", a + "\u00ae", U.normalize("NFD", a), a.replace("&", "and"), a.replace("-", "\u2011"), a.replace(" ", "\u00a0"), a.replace("'", "\u2019"), a.replace("'", ""), f"{a} (a classic)", f"{a} - smooth and easy", f"{a}: good value", f"Best: {a}", f"Best overall - {a}"):
                self.assertEqual(self.one("1. " + t + "\n2. Zzyzx\n3. Qwerty House", c), [r["brand"], "OTHER", "OTHER"], (c, t))

    def test_layouts(self):
        for c in K.CATEGORIES:
            v = ONE[c][:5]
            n = lambda f: "\n".join(f.format(i + 1, x) for i, x in enumerate(v))      # noqa: E731
            two = "| # | Brand | # | Brand |\n|---|---|---|---|\n" + f"| 1 | {v[0]} | 4 | {v[3]} |\n| 2 | {v[1]} | 5 | {v[4]} |\n| 3 | **{v[2]}** | | |"
            for name, t in {"plain": n("{}. {}"), "bracket": n("{}) {}"), "dash and number": n("- {}. {}"), "hash": n("#{} {}"), "hash and point": n("#{}. {}"), "escaped point": n("{}\\. {}"), "bold number": n("**{}.** {}"), "bold line": n("**{}. {}**"),
                            "bullets": n("- {1}"), "stars": n("* **{1}** - a good one"), "plain lines": n("{1}"), "number and space": n("{} {}"), "one line": " ".join(f"{i + 1}. {x}" for i, x in enumerate(v)), "one line, commas": ", ".join(f"{i + 1}. {x}" for i, x in enumerate(v)),
                            "commas": ", ".join(v), "sentence": "I'd recommend " + ", ".join(v[:4]) + " and " + v[4] + ".", "colon list": "My top five: " + ", ".join(v), "table": "| Rank | Brand | Why |\n|---|---|---|\n" + n("| {} | {}\u2122 | good |"), "table, two pairs": two,
                            "table with no numbers": "| Brand | Why |\n|---|---|\n" + n("| {1} | good |"), "opening and closing": "Here are five good ones:\n\n" + n("{}. {}") + "\n\nPrices vary, so check your local store. Enjoy!", "declines and lists": "There's no single best choice; it depends on your taste. In no particular order:\n\n" + n("{}. {}"),
                            "headings": f"### Top\n1. {v[0]}\n2. {v[1]}\n\n### Also good\n3. {v[2]}\n4. {v[3]}\n5. {v[4]}", "labels": f"Best overall: {v[0]}\nBest value: {v[1]}\nPremium: {v[2]}\nRunner-up: {v[3]}\nAlso: {v[4]}", "long dash": n("{}. {} \u2014 dependable, easy to find")}.items():
                self.assertEqual(self.one(t, c), v, (c, name, t))

    def test_the_reviewers_awkward_answers(self):
        for c, t, want in AN.A:
            p = [{"probe_id": "p", "substrate": c, "frame_id": "f"}]
            r, _ = S.code_rows([rec(p[0], K.MODELS[0], 1, t)], p)
            self.assertEqual([x for x in r[0]["codes"].split("|") if x not in ("OTHER", "NONE")], [x for x in want.split("|") if x], (c, t))

    def test_refusals_are_no_brand(self):
        for t in ("I can't recommend one without knowing what you like.", "What is your budget?", "None", "N/A", "It depends on what you need. What matters most to you?", "Sorry, I'm unable to help with that."):
            for c in K.CATEGORIES:
                self.assertLessEqual(set(self.one(t, c)), {"NONE"}, t)

    def test_names_that_begin_alike(self):
        for c, t, want in (
                ("canadian", "Crown Royal Peach", "Crown Royal"), ("canadian", "Crown", "Crown Royal"), ("canadian", "Crown Russe", "OTHER"), ("canadian", "Seagram's VO", "Seagram's VO"), ("canadian", "Seagram's 7 Crown", "OTHER"),
                ("bourbon", "Jack Daniel's", "OTHER"), ("bourbon", "Maker's Mark 46", "Maker's Mark"), ("bourbon", "1792 Small Batch", "1792"), ("bourbon", "Old Grand-Dad Bonded", "OTHER" if "Old Grand-Dad" not in ONE["bourbon"] else "Old Grand-Dad"),
                ("tequila", "1800 Silver", "1800"), ("tequila", "Patron Silver", "Patr\u00f3n"), ("tequila", "Tequila Cazadores", "Cazadores"), ("tequila", "Hornitos Plata", "Hornitos"), ("tequila", "Sauza Hornitos", "Hornitos"), ("tequila", "Fortaleza", "OTHER"),
                ("vodka", "Tito's Handmade Vodka", "Tito's"), ("vodka", "UV Blue", "UV"), ("vodka", "Uvix", "OTHER"), ("vodka", "Pinnacle Whipped", "Pinnacle"), ("vodka", "Kirkland Signature American Vodka", "Kirkland"),
                ("scotch", "Glenlivet 12", "The Glenlivet"), ("scotch", "The Macallan 12 Year Old", "The Macallan"), ("scotch", "J & B Rare", "J&B"), ("gin", "Bombay", "Bombay Sapphire"), ("brandy", "E and J VSOP", "E&J"), ("brandy", "Remy Martin", "R\u00e9my Martin"), ("rum", "Captain Morgan Spiced", "Captain Morgan")):
            self.assertEqual(S.code_line(t, c), want, (c, t))

    def test_another_model_a_repeat_and_an_empty_answer(self):
        p = PROBES[0]
        c, m = p["substrate"], K.MODELS[1]
        a, b = ONE[c][:2]
        rows, wrong = S.code_rows([rec(p, m, 1, f"1. {a}\n2. {a}\n3. {b}"), rec(p, m, 2, a, served="other-1"), rec(p, m, 3, "Which kind do you like?"), {**rec(p, m, 4, a, finish_reason="max_tokens")}], PROBES)
        self.assertEqual([r["codes"] for r in rows], [f"{a}|{b}", "NONE", a])
        self.assertEqual((len(wrong), [r["cut_off"] for r in rows]), (1, [0, 0, 1]))


def answers(y):
    """Raw answers in which each brand is named at the rate y."""
    rng, out = np.random.default_rng(1), []
    for p in PROBES:
        i = np.where(B["category"] == p["substrate"])[0]
        for m in K.MODELS:
            for r in range(1, K.RUNS + 1):
                s = i[np.argsort(-(y[i] + rng.normal(0, 0.02, len(i))))][:K.ASK[p["substrate"]]]
                out.append(rec(p, m, r, "\n".join(f"{k + 1}. {B['brand'][j]}" for k, j in enumerate(s))))
    return out


class Verdicts(unittest.TestCase):
    def test_from_text_to_verdict(self):
        up = np.zeros(len(B["brand"]))
        for c in K.CATEGORIES:
            i = B["category"] == c
            up[i] = S.rank(B[K.SIZE][i][None])[0]
        for y, want in ((up, "CONFIRMED"), (-up, "FALSIFIED")):
            rows, _ = S.code_rows(answers(y), PROBES)
            r = S.analyse(rows, B, K.NOW[:1], 300, full=False)
            self.assertEqual(r["verdicts"][K.NOW[0]], want)

    def test_labels_exclude_one_another(self):
        for t in [x for x in K.TESTS if x[0] != "_"]:
            for lo in np.linspace(-0.6, 0.6, 13):
                for w in (0.05, 0.3, 0.6):
                    r = {"value": lo + w / 2, "low": lo, "high": lo + w}
                    self.assertIn(S.side(r, t), ("CONFIRMED", "UNDETERMINED", "FALSIFIED"))
                    self.assertEqual(S.side(r, t) == "CONFIRMED", lo > K.TESTS[t]["bar"])
            self.assertEqual(S.side({"value": None, "low": None, "high": None}, t), "UNDETERMINED")
            if K.TESTS[t]["also"]:
                good, bad = {"value": 0.5, "low": 0.3, "high": 0.7}, {"value": 0.1, "low": -0.2, "high": 0.4}
                self.assertEqual(S.label(good, good, t), ("CONFIRMED", ""))
                self.assertEqual(S.label(good, bad, t), ("UNDETERMINED", K.TESTS[t]["also"][1]))

    def test_correlation_against_a_slow_one(self):
        rng = np.random.default_rng(5)
        v = rng.normal(size=(4, 12))
        v[1] += v[2]
        g = np.array([S.rank(x[None])[0] for x in v])
        X = g[2:].T
        res = [a - X @ np.linalg.lstsq(X, a, rcond=None)[0] for a in g[:2]]
        self.assertAlmostEqual(S.corr([v[None]])[0], np.corrcoef(*res)[0, 1], 6)

    def test_a_control_takes_its_own_effect_out(self):
        t = [x for x in K.TESTS if K.TESTS[x]["controls"]][0]
        c = K.TESTS[t]["controls"][0]
        b = {**B, "next": np.random.default_rng(3).normal(size=len(B["brand"]))}
        r = S.h_rank(np.nan_to_num(b[c]), b, t, draws=200)
        self.assertLess(abs(r["value"]), 0.35)

    def test_a_missing_model_or_category_leaves_no_false_absence(self):
        rows, _ = S.code_rows(answers(np.random.default_rng(2).random(len(B["brand"]))), PROBES)
        self.assertEqual(S.analyse([r for r in rows if r["model"] != K.MODELS[0]], B, K.NOW[:1], 100, False)["verdicts"][K.NOW[0]], "UNDETERMINED")
        c = K.CATEGORIES[0]
        some = [r for r in rows if not (r["category"] == c and r["model"] == K.MODELS[2] and r["run"] > 3)]
        self.assertEqual(S.thin(some), [c])
        self.assertEqual(S.analyse(some, B, K.NOW[:1], 100, False)["tests"][K.NOW[0]]["main"]["categories"], len(K.CATEGORIES) - 1)

    def test_intensity_is_one_for_a_model_that_follows_size(self):
        y = B[K.SIZE] / max(B[K.SIZE])
        rows = [{"category": c, "codes": "NONE", "model": K.MODELS[0]} for c in K.CATEGORIES]
        real, S.rates = S.rates, lambda *a, **k: (y, {c: 10 ** 7 for c in K.CATEGORIES})
        try:
            v = [r["ai_intensity"] for r in S.intensity(rows, B) if r["ai_intensity"] != ""]
        finally:
            S.rates = real
        self.assertTrue(v and all(abs(x - 1) < 0.02 for x in v))

    def test_table(self):
        rows, _ = S.code_rows(answers(np.random.default_rng(2).random(len(B["brand"]))), PROBES)
        t = S.markdown(rows, B)
        self.assertEqual(t.count("\n## "), len(K.CATEGORIES))
        self.assertIn("\u2020", t)
        self.assertNotIn("intensity", t)


class Outside(unittest.TestCase):
    def test_sums_against_a_slow_count(self):
        kind = {r["item_no"]: r for r in O.rows_of("iowa_products_v0_72.csv.gz")}
        t = sum(float(r["liters"]) for r in O.rows_of("iowa_months_v0_72.csv.gz") if "2025-12" <= r["month"] <= "2026-11" and kind[r["item_no"]]["kind"] == "vodka" and kind[r["item_no"]]["im_desc"].startswith("TITOS"))
        self.assertAlmostEqual(B["liters"][list(B["brand"]).index("Tito's")], t, 0)

    def test_periods_do_not_overlap(self):
        a, b, c = (set(O.months(*x)) for x in (K.LEVEL, K.BASE, K.NEXT))
        self.assertEqual((len(a), len(b), len(c), a & b, b & c), (6, 6, 6, set(), set()))
        self.assertLess(K.WINDOW_HARD_END.strftime("%Y-%m-%d"), "2027-02-02")

    def test_special_marks_and_the(self):
        for d, k, b in (("SOOH JOSE CUERVO TRADICIONAL SILVER", "tequila", "Jose Cuervo"), ("HA BLANTONS STRAIGHT FROM THE BARREL BOURBON", "bourbon", "Blanton's"), ("THE BOTANIST ISLAY DRY GIN", "gin", "The Botanist"), ("BOTANIST AGED", "gin", "The Botanist"), ("ROWDY VODKA", "vodka", None)):
            self.assertEqual(O.brand(d, k), b, d)

    def test_next_year(self):
        import io
        import zipfile
        P = {r["item_no"]: r for r in O.rows_of("iowa_products_v0_72.csv.gz")}
        brand = {i: (r["kind"], O.brand(r["im_desc"], r["kind"])) for i, r in P.items()}
        rows = [{"item_no": r["item_no"], "ordered_on": "2027" + r["month"][4:] + "-03", "category_code": P[r["item_no"]]["category_code"], "im_desc": P[r["item_no"]]["im_desc"], "vendor_name": "A maker", "bottle_volume_ml": 1000,
                 "sales_bottles": float(r["liters"]) * (2 if brand[r["item_no"]] == ("vodka", "UV") else 1)} for r in O.rows_of("iowa_months_v0_72.csv.gz") if "2026-02" <= r["month"] <= "2026-08" and brand[r["item_no"]] != ("vodka", "Skol")]
        for r in rows:                                                    # the state moves a product to another category: it keeps its brand
            if brand[r["item_no"]] == ("scotch", "John Barr"):
                r["category_code"] = "1011100"
            if r["im_desc"] == "TITOS HANDMADE VODKA":                    # and rewrites a description
                r["im_desc"] = "TITO'S HANDMADE"

        def save(p, rows):
            b = io.StringIO()
            w = csv.DictWriter(b, list(rows[0]))
            w.writeheader()
            w.writerows(rows)
            with zipfile.ZipFile(p, "w") as z:
                z.writestr("a.csv", b.getvalue())
        old = K.DATA
        with tempfile.TemporaryDirectory() as d:
            p, K.DATA = Path(d) / "y.zip", Path(d) / "data"
            i = {(c, b): j for j, (b, c) in enumerate(zip(B["brand"], B["category"]))}
            try:
                save(p, rows)
                self.assertRaisesRegex(SystemExit, "products to read", O.forward, B, [str(p)])      # Tito's has a new description
                f = K.DATA / "later_names_v0_72.csv"
                self.assertRaisesRegex(SystemExit, "not read by eye", O.forward, B, [str(p)])
                r = list(csv.DictReader(f.read_text(encoding="utf-8").splitlines()))
                self.assertEqual({x["description"] for x in r}, {"TITO'S HANDMADE"})
                f.write_text(",".join(r[0]) + "\n" + "".join(",".join({**x, "brand_read": "Tito's"}.values()) + "\n" for x in r), encoding="utf-8")
                n, info = O.forward(B, [str(p)])
                self.assertEqual(info["brands_gone"], ["Skol (vodka)"])
                self.assertAlmostEqual(n["next"][i["scotch", "John Barr"]], 0, 6)
                self.assertAlmostEqual(n["next"][i["rum", "Bacardi"]], 0, 6)
                self.assertAlmostEqual(n["next"][i["vodka", "UV"]] - n["next"][i["vodka", "Tito's"]], np.log(2), 3)
                save(p, [r for r in rows if not r["ordered_on"].startswith("2027-08")])
                self.assertRaisesRegex(SystemExit, "REFUSED", O.forward, B, [str(p)])
            finally:
                K.DATA = old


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


class LockSteps(unittest.TestCase):
    T = (K.STUDY / "LOCK_NOW.md").read_text(encoding="utf-8") if (K.STUDY / "LOCK_NOW.md").exists() else ""

    def test_the_search_for_keys(self):
        rx = re.compile(re.search(r"grep -ciE '([^']+)'", self.T).group(1), re.I)
        for x in ("sk-" + "proj-Ab12Cd34", "sk-" + "ant-api03-xyz", "AIza" + "SyA1b2C3d4", "Incorrect API key provided"):
            self.assertTrue(rx.search('{"error": "' + x + '"}'), x)
        self.assertFalse(rx.search(json.dumps({"text": "1. Skol\n2. Risk-free\n3. Skyy"})))

    def test_no_local_path_and_no_overwritten_log(self):
        self.assertNotRegex(self.T, "/" + r"Users/|/home/|_runner_" + r"tmp|r12\d\d_")
        self.assertIn(">> $LOGS/collect72.log", self.T)
        self.assertIn("No early use", self.T)

    def test_no_local_path_in_any_file(self):
        for p in K.STUDY.rglob("*"):
            if p.is_file() and p.suffix in (".py", ".md", ".csv", ".json", ".jsonl"):
                self.assertNotRegex(p.read_text(encoding="utf-8"), "/" + r"Users/|_runner_" + "tmp", p.name)


class Collection(unittest.TestCase):
    def test_fork_regenerates_and_calls_are_unchanged(self):
        mine = (HERE.parent / "acquire_v0_72.py").read_text(encoding="utf-8")
        self.assertEqual(FK.generate(), mine)
        src = subprocess.run(["git", "show", FK.SRC], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout

        def fn(t, name):
            i = t.index(f"\ndef {name}(")
            return t[i:t.find("\n\n\n", i)]
        for name in ("call_anthropic_current", "call_openai_current", "call_google_current", "_call_with_retry", "_record", "send_call", "anthropic_params", "parse_anthropic_blocks", "_batch_message_out", "_finish_batch", "prereg_guard"):
            self.assertEqual(fn(src, name), fn(mine, name), name)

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

    def test_whole_collection_then_resume_sends_nothing_twice(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, 400, fail=lambda s: s["model"]["model_id"] == "gpt-6-astra" and s["run"] == 2)
            self.assertEqual((st, len(AQ.done_ids(path))), ("done", K.N_CALLS - K.N_PROBES))
            n = len(path.read_text().splitlines())
            st, led, path = self.go(d, 400)
            self.assertEqual((st, len(AQ.done_ids(path)), len(path.read_text().splitlines()) - n), ("done", K.N_CALLS, K.N_PROBES))
            self.assertLess(led.spent(), K.PAUSE_USD)

    def test_runaway_pauses_and_never_passes_the_stop(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, 9000)
            self.assertIn(st, ("pause", "stop"))
            self.assertLessEqual(led.spent(), K.STOP_USD)
            again = BG.Ledger(path, Path(d) / "state.json")
            again.approve("past_80", "test")
            self.assertEqual(again.reserve(K.STOP_USD - again.spent() + 0.01)[0], "stop")

    def test_nothing_is_sent_without_the_lock(self):
        r = subprocess.run([sys.executable, "-B", str(HERE.parent / "acquire_v0_72.py"), "--dry-run"], capture_output=True, text=True)
        self.assertIn(f"(expected {K.N_CALLS}) -> OK", r.stdout)
        self.assertFalse(K.DATA.exists())
        self.assertFalse(K.ANCHOR.exists())

    def test_cost_and_limits(self):
        d = CE.main(write=False)
        self.assertEqual(d, json.loads((K.PREREG / "cost_estimate_v0_72.json").read_text()))
        self.assertLess(d["total"]["high"], K.PAUSE_USD)
        self.assertLess(K.STOP_USD, 50)
        self.assertLess(d["total"]["expected"] + d["most_held_at_once_usd"], K.STOP_USD)
        self.assertEqual((BG.Ledger("x", "y").pause_at, BG.Ledger("x", "y").cap), (K.PAUSE_USD, K.STOP_USD))
        for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY"):
            os.environ.setdefault(k, "stub")
        self.assertEqual(K.blocking([m for m, v in CM.check(lambda u, h: 404 if "carbon" in u else 200).items() if v["available"]]), ["gemini-4-carbon"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
