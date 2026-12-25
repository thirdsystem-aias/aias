#!/usr/bin/env python3
"""Tests of the v0.95 texts on made-up records: every place where zero can lie, for the sum, for each study left out and for the later repeat. No real average is worked out.
Run: python3 papers/v0_95/test_texts_v0_95.py      (VOICE_CHECK=path/to/voice_check.py adds the program's voice check)"""
import itertools
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import made_up_texts_v0_95 as U  # noqa: E402
import texts_kit as T  # noqa: E402
import texts_v0_95 as M  # noqa: E402

DIR = tempfile.TemporaryDirectory()
PLACES = [(U.A, U.A), (U.A, U.Z), (U.Z, U.Z), (U.N, U.Z), (U.N, U.N)]


class Texts(unittest.TestCase):
    def one(self, sets, v, rec=None):
        res = M.Result(U.save(Path(DIR.name) / "x", sets, v, rec))
        own = {r for _, r, _ in res.other} | ({M.row(rec["average_reading"], rec["next_reading"])} if rec else set())
        P, R, W = T.look(self, M, res, [res.says(), res.limit], [s for i, s in enumerate(res.lines) if i != res.k and i not in own])
        for name, t in (("paper", P.split("# 7. One of")[0]), ("report", R), ("site", W.replace("\u2019", "'"))):
            self.assertIsNone(re.search(r"\b([Cc]onfirmed|[Ff]alsified|[Uu]ndetermined|[Pp]roven|[Pp]roves|[Ff]inding)\b", t), (res.ending, name))
            self.assertRegex(t, "no verdict|without a verdict|Without a Verdict")
            for m in re.finditer("bigger brands more", t):      # registered: never without its range
                self.assertTrue(res.val["nlow"] in t[m.start():m.start() + 420] or "it would be" in t[max(0, m.start() - 400):m.start()] or "Another sentence fits" in t[max(0, m.start() - 200):m.start()], (res.ending, name))
            self.assertEqual("still to come" in t, rec is None, (res.ending, name))
            self.assertIn(res.val["avg"], t)
            self.assertEqual("ther sentence" in t or "another of our fixed sentences" in t or "hangs on single studies" in t, bool(res.other) or bool(rec and not rec["same_sentence"]) or name == "paper" and "ther sentence" in t and bool(res.other), (res.ending, name))
        self.assertEqual("fame alone would give such a link" in W, res.k in (0, 1))      # said only where there is a link
        X = T.report(M, res)
        self.assertEqual(len(dict(X["sections"])["What to do"]), 1)       # one thing to do, in the words of the registration
        if res.k is not None:
            for t in (R, W.replace("\u2019", "'")):
                self.assertIn(res.advice[res.k], t)
        return res

    def test_every_place(self):
        n = 0
        for (a, b), (c, d), k in itertools.product(PLACES, PLACES, range(7)):
            v = U.bend(U.BASE, a, b)
            res = self.one(U.SETS, U.bend(v, c, d, U.ONE_OUT[:k]) if k else v)
            self.assertEqual(len(res.other), k if M.row(a, b) != M.row(c, d) else 0)
            n += 1
        self.assertEqual(n, 175)

    def test_the_later_repeat(self):
        for (a, b), (c, d) in itertools.product(PLACES, PLACES):
            v = U.bend(U.BASE, a, b)
            self.one(U.SETS, v, U.recognition(v, c, d))

    def test_cases_and_draws(self):
        seen = {k: self.one(*f()).ending for k, f in U.CASES.items()}
        self.assertTrue(seen["only_figures"].startswith("ONLY FIGURES"))
        self.assertEqual({seen[k].split(" |")[0] for k in ("range_above_zero", "average_above_zero", "zero_is_inside", "average_below_zero")}, {"AVERAGE AND RANGE ABOVE ZERO", "AVERAGE ABOVE ZERO", "ZERO IS INSIDE", "AVERAGE BELOW ZERO"})
        for i in range(12):
            self.one(*U.drawn(100 + i, (0, .3, .5, .65)[i % 4], (0, .2, .1)[i % 3], .15))

    def test_refusals(self):
        d = U.save(Path(DIR.name) / "y", U.SETS, U.bend(U.BASE, U.A, U.A), None)
        with self.assertRaises(SystemExit):
            M.Result(d, released=True)
        for change in (lambda v: v.update(verdict="CONFIRMED"), lambda v: v["result"].update(next_reading=U.Z), lambda v: v["repeats"][U.ONE_OUT[2]].update(average_reading=U.Z)):
            v = json.loads(json.dumps(U.bend(U.BASE, U.A, U.A)))
            change(v)
            with self.assertRaises(SystemExit):
                M.Result(U.save(Path(DIR.name) / "y", U.SETS, v, None))

    def test_no_real_input(self):
        for f in ("texts_v0_95.py", "texts_kit.py"):
            self.assertNotRegex((Path(M.__file__).parent / f).read_text(encoding="utf-8"), "brands_v0_95.csv|printed_v0_95.csv")


if __name__ == "__main__":
    unittest.main(warnings="ignore")
