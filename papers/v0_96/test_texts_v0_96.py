#!/usr/bin/env python3
"""Tests of the v0.96 texts on made-up results: every ending of the count, of each reading, of January's count and of the forecasts. No real hit is counted.
Run: python3 papers/v0_96/test_texts_v0_96.py      (VOICE_CHECK=path/to/voice_check.py adds the program's voice check)"""
import itertools
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import made_up_v0_96 as U  # noqa: E402
import texts_kit as T  # noqa: E402
import texts_v0_96 as M  # noqa: E402

DIR = tempfile.TemporaryDirectory()
MAINS = {"C": U.YES, "C small": U.SMALL, "F": U.NO, "F below": U.WORSE, "U": U.OPEN}
NEXT = {"open": None, "likely": U.nxt("likely", 1), "unlikely": U.nxt("unlikely", 1), "few": U.nxt("drawn", 1, ("v0.80", "v0.86")), "one": U.nxt("drawn", 1, ("v0.81",)), "no room": U.nxt("no room", 3)}


def result(past, jan=None, nxt=None):
    d = Path(DIR.name)
    for f, x in (("past_v0_96.json", past), ("past_january_v0_96.json", jan), ("next_v0_96.json", nxt)):
        (d / f).unlink(missing_ok=True)
        if x is not None:
            (d / f).write_text(json.dumps(x))
    (d / "MADE_UP").write_text("made up\n")
    return M.Result(d)


class Texts(unittest.TestCase):
    def one(self, res):
        want = [res.says_short(), T.cap(res.limit)] + ([res.says_next()] if res.n else [])
        return T.look(self, M, res, want, [x for x in res.fixed.values() if x not in (*want, res.says())], (r"we (can|could) forecast sales", r"proves|proven"))

    def test_every_ending(self):
        n = 0
        for (k, m), a, b, j, x in itertools.product(MAINS.items(), (None, U.YES, U.NO, U.OPEN), (None, U.YES, U.NO, U.OPEN), (None, U.YES, U.NO), NEXT):
            if (a or b) and (j or x != "open") and n % 5:      # the readings with every main figure; the later files with a part of them
                n += 1
                continue
            p = U.bend(U.BASE, m=m, a=a or m, b=b or m)
            res = result(p, U.bend(U.BASE, m=j) if j else None, NEXT[x])
            P, R, W = self.one(res)
            for t in (P, R, W):
                self.assertEqual("The label hangs on the reading" in t, bool(res.other), res.ending)      # registered: said beside the label
                self.assertEqual("so the lead is small" in t, k == "C small")
                self.assertEqual("The whole interval is below zero" in t, k == "F below")
                self.assertEqual("With the corrections that were public" in t, bool(j))
                self.assertRegex(t, "no blind test")
            self.assertIn(res.says(), P)                              # the paper has the registered sentence whole
            f = M.site(res)["found"]
            self.assertEqual("reading" in f, bool(res.other), res.ending)
            self.assertEqual("did worse" in f, k == "F below")
            self.assertIn("Wait for a study's result before you act on it", R)
            n += 1
        self.assertGreater(n, 1000)

    def test_drawn_results(self):
        for s in range(40):
            self.one(result(U.past(*[(0, 0), (.5, .5), (1, 1), (0, 1), (1, 0)][s % 5], s), None, U.nxt("drawn", s) if s % 2 else None))

    def test_the_label_is_checked(self):
        p = U.bend(U.BASE, m=U.OPEN)
        for k, v in (("label", "CONFIRMED"), ("tests", 39), ("forecast_right", [.9, .8, 1])):
            q = json.loads(json.dumps(p))
            q["H_Beats_Yes"][k] = v
            if k == "tests":
                q["H_Beats_Yes"].update(label="FALSIFIED")
            with self.assertRaises(SystemExit):
                result(q)

    def test_released(self):
        result(U.BASE)
        with self.assertRaises(SystemExit):
            M.Result(DIR.name, released=True)
        with self.assertRaises(SystemExit):
            T.paper(M, result(U.bend(U.BASE, m=U.YES)), final=True)          # the date is open

    def test_near_a_bar(self):
        res = result(U.bend(U.BASE, m=(.05, .001, .0996)))
        self.assertEqual(res.val["lead_ci"], "0.1 to 9.96")
        self.assertTrue(res.small)

    def test_no_real_outcome(self):
        self.assertTrue(all(r["outcome"] == "" for x in (U.A, U.B, U.C) for r in x))
        for f in ("texts_v0_96.py", "texts_kit.py"):
            self.assertNotRegex((Path(M.__file__).parent / f).read_text(encoding="utf-8"), "coding_a|coding_c|tests_v0_96|corrections_v0_96")

    def test_plain_names(self):
        self.assertEqual({k for k, x in result(U.BASE).F.items() if x["counts"]}, set(M.PLAIN))


if __name__ == "__main__":
    unittest.main(warnings="ignore")
