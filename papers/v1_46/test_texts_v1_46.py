#!/usr/bin/env python3
"""Tests of the v1.46 texts on made-up results: every ending and every warning. No real answer is read. Run: python3 papers/v1_46/test_texts_v1_46.py
With --stress DIR it writes the folders with the longest texts, to try the layout of the PDFs. VOICE_CHECK names the program's own voice check; without it that part is left out."""
import copy
import importlib.util
import itertools
import json
import os
import re
import sys
import tempfile
import unittest
from math import exp, log
from pathlib import Path

import numpy as np
from scipy.stats import t as student

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "reports"), str(ROOT / "scripts")]
import brief_v1_46_content as C  # noqa: E402
import fill_paper_v1_46 as P  # noqa: E402
import kit_v1_46 as T  # noqa: E402
import made_up_texts_v1_46 as M  # noqa: E402
import site_v1_46 as W  # noqa: E402
import texts_v1_46 as X  # noqa: E402
import values_v1_46 as V  # noqa: E402

VOICE = Path(os.environ.get("VOICE_CHECK", "none"))
DIR = tempfile.TemporaryDirectory()
BASE = Path(DIR.name) / "base"
V0 = M.write(DIR.name, "confirmed")
BASE.mkdir()
(BASE / "MADE_UP").write_text("made up\n")
# figure, its lower and upper end (the interval is even in logs), pairs lost in points
MAIN = {"C": (.7, .1, 0), "C just": (.8999, .05, 2.9), "F small": (.95, .03, 0), "F none": (.98, .05, 5), "F more": (1.2, .08, 0), "U open": (.85, .25, 0), "U open, pairs": (.85, .25, 4), "U short": (.93, .06, 0), "U short, over 1": (1.05, .3, 4), "U pairs": (.6, .1, 3.5)}
WITHIN = {"better": .8, "level": 1.02, "level, lower": .98, "worse": 1.3}


def spread(mean, half, n):
    z = np.linspace(-1, 1, n)
    z = (z - z.mean()) / z.std(ddof=1)
    return mean + z * half * n ** .5 / student.ppf(.975, n - 1)


def verdict(main, within, warn, apart, way="mentions", n=8):
    v = copy.deepcopy(V0)
    ratio, half, lost = MAIN[main]
    names = list(v["by_category"])
    for c in names[n:]:
        v["by_category"][c] = None
    names = names[:n]
    for i, (c, x) in enumerate(zip(names, spread(log(ratio), half, n))):
        r = v["by_category"][c]
        r["move"]["mentions"] = r["move"]["share"] * exp(x)
        r["listed_brands_an_answer"], r["their_standard_error"] = [6.0, 3.0 if i < apart * n / 2 else 5.9], [.3, .3]
    s = {"share": .70, "mentions": .70 - lost / 100}
    fig = lambda q: {"ratio": q, "low": q * exp(-half), "high": q * exp(half), "separates": s}      # noqa: E731
    v["main"] = {"categories": n, **fig(ratio), "word": {"C": "CONFIRMED", "F": "FALSIFIED", "U": "UNDETERMINED"}[main[0]]}
    for i, k in enumerate(v["beside"]):
        v["beside"][k] = {"categories": n, **fig(ratio if i >= warn else (.95 if ratio <= .9 else .85)), "word": "x"}
    if warn == 11:
        v["beside"]["without headphones and cars"] = {"categories": 1, "word": "UNDETERMINED"}
    q = ratio * WITHIN[within]
    v["share_within_each_answer"] = {"categories": n, **{k: x for k, x in fig(q).items() if k != "separates"}, "separates": {"share": .70, "peranswer": .60 if warn else .69}}
    v["all_seven_in_the_services"] = {k: {"move_against_plain_share": .5 if k == way and k != "share" else 1.0 if k == "share" or way != "share" else 1.2, "separates": .7} for k in V.WAYS}
    return v


def result(v):
    (BASE / V.FILE).write_text(json.dumps(v))
    return V.Result(BASE)


def texts(res):
    D = C.text(res)
    f = lambda s: T.fill(s, res)[0]      # noqa: E731
    rep = "\n".join(map(f, [D["title"], D["stand"], *(p for _, ps in D["sections"] for p in ps), *D["notes"], *D["disc"].values(), *("; ".join(n) for n in D["numbers"])])) + "\n" + f(D["lead"])
    return P.paper(res)[0], rep, W.page(W.entries(res), res).replace("\u2019", "'")


class Texts(unittest.TestCase):
    def look(self, res, name):
        key = "U" if res.h == "X" else res.h
        for kind, t in zip(("paper", "report", "site"), texts(res)):
            self.assertNotRegex(t, r"\{\{|\}\}|\{0\}|\bnan\b|None(?!\. We count)|\(section \d|\(line \d", (name, kind))
            for k in "CF":                                             # the registered sentence of this ending, and of no other
                (self.assertIn if k == key else self.assertNotIn)(res.reg[k], t, (name, kind, k))
            self.assertEqual("We keep the plain share." in t, key == "U", (name, kind))      # part of the sentence for a no as well, without the full stop
            self.assertEqual("print it for that use alone" in t, key == "C", (name, kind))
            self.assertIn(res.reg["ALONE"], t, (name, kind))
            self.assertIn(f"one of {res.reg['GROUP_N']} studies" if kind != "paper" else f"one of a group of {res.reg['GROUP_N']} studies", t, (name, kind))
            self.assertIn(res.reg["GROUP_FOLDER"], t, (name, kind))
            self.assertIn("The author takes responsibility for the publication.", t, (name, kind))
            if res.h == "C":
                self.assertRegex(t, "nothing on who wrote the questions", (name, kind))
                self.assertRegex(t, "never without the share of answers and the number of listed brands an answer beside it", (name, kind))
            self.assertNotRegex(t, r"(?i)(?<!whether the count )(correct|adjust|control|fix|cur|remov|repair)\w* (it )?(for )?(who|the writer)", (name, kind))      # it says nothing on writers
            for ln in t.splitlines():                                  # no figure of the share of mentions without the plain share in the same paragraph
                if "made-up" not in ln and not ln.startswith("| Share of mentions |") and re.search(r"(?i)share of mentions\b.*\d", ln.replace("10%", "the bar")) and not re.search(r"(?i)plain share|shares? of answers|% of answers", ln):
                    self.fail((name, kind, ln))
            if kind != "paper":
                self.assertNotRegex(t, T.EMPLOYER, (name, kind))
                self.assertNotRegex(t, r"\b(I|I'm|my|me|mine)\b", (name, kind))
                self.assertIn("owns one of the 16 headphone brands", t)
            if VOICE.exists():
                self.assertEqual(self.voice(t), [], (name, kind))

    def voice(self, t):
        if not hasattr(Texts, "vc"):
            s = importlib.util.spec_from_file_location("vc", VOICE)
            Texts.vc = importlib.util.module_from_spec(s)
            s.loader.exec_module(Texts.vc)
        return [ln for ln in t.splitlines() if Texts.vc.DASH.search(ln) or any(re.search(p, ln, re.I) for p, n in Texts.vc.CONTRASTS if "check" not in n) or any(re.search(rf"\b{w}\b", ln, re.I) for w in Texts.vc.FLAGGED)]

    def test_every_combination(self):
        n = 0
        for c in itertools.product(MAIN, WITHIN, (0, 2, 11), (0, 1, 2), ("mentions", "share", "odds"), (6, 8)):
            res = result(verdict(*c))
            self.assertEqual((res.h, res.within, res.winner), (c[0][0], c[1].split(",")[0], c[4]), c)
            self.look(res, c)
            paper, report, site = texts(res)
            if res.h == "U":
                self.assertEqual(X.why(res), c[0].split()[1].strip(","), c)
            for t in (paper, report, site):                               # one at a time, and never as if all were left out at once
                self.assertEqual(f"in {T.count(len(res.elsewhere))} of the" in t, bool(res.elsewhere), c)
            self.assertEqual("There's a small gain" in report, c[0] == "F small", c)
            self.assertEqual("It even moves more" in report, c[0] == "F more", c)
            self.assertEqual("More than the three points" in report or "more than the three points" in report, MAIN[c[0]][2] > 3, c)
            for t in (paper, report, site):
                self.assertEqual("does move a little less" in t, c[0] == "U short", c)
            self.assertEqual("slightly less than the share of mentions" in paper, c[1] == "level, lower", c)
            self.assertEqual("It moved a touch less" in report, c[1] == "level, lower", c)
            self.assertEqual("No figure can be worked out" in paper, c[2] == 11, c)      # and never counted as lying on the other side of the bar
            self.assertIn(res.val["within"], site, c)
            n += 1
        self.assertEqual(n, 2160)

    def test_made_up_answers_of_every_ending(self):
        seen = set()
        for name in M.CASES:
            M.write(DIR.name, name)
            res = V.Result(Path(DIR.name) / name)
            self.look(res, name)
            seen.add(res.h + (X.why(res) if res.h == "U" else ""))
            if res.h == "X":
                for t in texts(res):
                    self.assertNotRegex(t, r"0\.\d+ \(0\.\d+ to|plain share is 0\.|moved 0\.|moves 0\.", name)
        self.assertEqual(seen, {"C", "F", "X", "Uopen", "Ushort", "Upairs"})

    def test_the_rule_is_that_of_the_scorer(self):
        for r in np.arange(.5, 1.3, .05):
            for h in (.02, .1, .3):
                for lost in (0, .03, .031):
                    for n in (5, 6, 8):
                        x = {"categories": n, "ratio": r, "low": r * exp(-h), "high": r * exp(h), "separates": {"share": .7, "mentions": .7 - lost}}
                        self.assertEqual(V.word(x), M.S.word(r, x["low"], x["high"], x["separates"]["share"] - x["separates"]["mentions"], n))

    def test_declarations_are_those_of_the_registration(self):
        reg = T.flat(T.REG.read_text(encoding="utf-8"))
        paper = texts(result(verdict("C", "level", 0, 1)))[0]
        for p in V.registered()["DECLARED"].split("\n\n"):
            self.assertIn(p, reg)
            self.assertIn(p, paper)
        self.assertIn("My employer had no role in this research.", paper)
        self.assertIn("Denon", paper)

    def test_refusals(self):
        v = verdict("C", "level", 0, 1)
        result(v)
        with self.assertRaises(SystemExit):
            V.Result(BASE, released=True)
        for k, x in (("word", "UNDETERMINED"), ("ratio", .71)):
            with self.assertRaises(SystemExit):
                result({**v, "main": {**v["main"], k: x}})
        with self.assertRaises(SystemExit):
            P.paper(result(v), final=True)                             # the date is open

    def test_rounding_keeps_the_side_of_the_bars(self):
        self.assertEqual([V.fig(x) for x in (.8999, .9, .9004, .9996, 1, 1.004, .744)], ["0.8999", "0.90", "0.9004", "0.9996", "1.00", "1.004", "0.74"])


def stress(out):
    for i, c in enumerate((("C just", "better", 11, 1, "odds"), ("F small", "better", 11, 1, "odds"), ("U open, pairs", "better", 11, 1, "odds"), ("F more", "worse", 2, 0, "share", 6))):
        d = Path(out) / f"stress_{i + 1}"
        d.mkdir(parents=True, exist_ok=True)
        result(verdict(*c))
        for f in BASE.iterdir():
            (d / f.name).write_bytes(f.read_bytes())


if __name__ == "__main__":
    if sys.argv[1:2] == ["--stress"]:
        stress(sys.argv[2])
    else:
        unittest.main(warnings="ignore")
