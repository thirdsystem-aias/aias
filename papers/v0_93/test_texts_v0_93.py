#!/usr/bin/env python3
"""Tests of the v0.93 texts on made-up codes. No answer is read and no real coverage is counted.
Run: python3 papers/v0_93/test_texts_v0_93.py      (VOICE_CHECK=path/to/voice_check.py adds the program's voice check)"""
import json
import random
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import made_up_v0_93 as U  # noqa: E402
import texts_kit as T  # noqa: E402
import texts_v0_93 as M  # noqa: E402

DIR = tempfile.TemporaryDirectory()
BANNED = (r"\b(confirmed|falsified|undetermined)\b(?! or falsified)", r"good list|bad list|better list|worse list|poor coverage|only \d+%", r"\b(should buy|sells more than)\b")


class Texts(unittest.TestCase):
    def one(self, d):
        res = M.Result(d)
        P, R, W = T.look(self, M, res, [res.cannot], [])
        for t in (P.split("# 6. One of")[0], R, W):
            for rx in BANNED:
                self.assertIsNone(T.re.search(rx, t), (res.ending, rx))
            self.assertRegex(t, "no verdict|without a verdict|No figure|no figure")
            self.assertRegex(t, "seen (coverage )?on other answers|Coverage seen|had been seen|No figure|no figure")
            self.assertNotRegex(t, r"\b1(\d[1-9]|[1-9]0)%|\u2212\d+%")
        for x in res.good:                                      # every category with a figure is in every text
            for t in (P, R, W.replace("\u2019", "'")):
                self.assertIn(f"{M.pct(res.c[x]['cover'], (90,))}", t)
                self.assertIn(M.star(x), t)
        for x in res.bad:
            self.assertTrue(M.CAT[x] in P or res.ending == "NO FIGURE")
        return res

    def test_every_kind(self):
        seen = {}
        for n in U.CASES:
            seen[n] = self.one(U.write(DIR.name, n)).ending
        self.assertEqual({seen[k] for k in ("mixed", "all_high", "all_low", "nothing_missing", "other_names")}, {"ALL"})
        self.assertEqual((seen["two_without_a_figure"], seen["one_with_a_figure"], seen["no_figure"]), ("2 WITHOUT A FIGURE", "10 WITHOUT A FIGURE", "NO FIGURE"))

    def test_names_that_are_no_missing_brand(self):
        res = self.one(U.write(DIR.name, "other_names"))
        P, X, e = T.paper(M, res)[0], T.report(M, res), T.site(M, res)
        self.assertTrue(res.top5_odd and float(res.val["odd_gap"]) > 0)
        cells = {r[0]: r[-1] for r in X["tables"][0][1]}
        for c, n in U.CASES["other_names"][3].items():
            self.assertNotIn(n + " (", cells[M.star(c)])
            self.assertNotRegex(P, rf"named most:\*\* [^\n]*{n} \(")
        self.assertIn("listed, other name |", P)
        for t in (P, T.report_md(M, X, res, False), json.dumps(e, ensure_ascii=False).replace("\u2019", "'")):
            self.assertIn("only through a name that isn't a brand of its own", t)
        self.assertNotIn("only through a name", T.paper(M, M.Result(U.write(DIR.name, "mixed")))[0])

    def test_the_names_are_in_the_locked_files(self):
        import csv
        on, off = ({(r["category"], r["brand"]) for r in csv.DictReader((M.STUDY / f"prereg/{f}_v0_93.csv").open(encoding="utf-8"))} for f in ("listed", "others"))
        for c, d in M.SECOND.items():
            for a, b in d.items():
                self.assertTrue((c, a) in off and (c, b) in on, (a, b))
        for c, d in M.SHORT.items():
            for a, b in d.items():
                self.assertTrue((c, a) in off and (c, b) in off, (a, b))
        self.assertTrue(all((c, a) in off for c, d in M.NO_BRAND.items() for a in d))
        self.assertEqual([sum(map(len, d.values())) for d in (M.SECOND, M.SHORT, M.NO_BRAND)], [10, 5, 7])
        rows = csv.DictReader((M.STUDY / "prereg/others_v0_93.csv").open(encoding="utf-8"))
        self.assertEqual({r["category"] for r in rows if r["owner"]}, {"HOT"})

    def test_drawn(self):
        for s in range(12):
            g = random.Random(s)
            U.CASES["drawn"] = ({c: g.choice([.1, .3, .5, .7, .9, .95, .99]) for c in M.CAT}, {c: .05 for c in M.CAT if g.random() < .15}, g.choice([.2, 1, 2]))
            self.one(U.write(DIR.name, "drawn", s))
        U.CASES.pop("drawn")

    def test_the_figures_are_checked(self):
        d = U.write(DIR.name, "mixed")
        with self.assertRaises(SystemExit):
            M.Result(d, released=True)
        v = json.loads((d / "v93_counts.json").read_text())
        for k, x in (("cover", .99), ("unlisted_in_open_top_5", 5), ("enough_sorted", False)):
            w = json.loads(json.dumps(v))
            w["categories"]["GRO"][k] = x
            (d / "v93_counts.json").write_text(json.dumps(w))
            with self.assertRaises(SystemExit):
                M.Result(d)

    def test_names_of_ais(self):
        self.assertEqual([M.nice(x) for x in ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon", "gpt-4o", "gpt-4o-mini", "gemini-2.5-flash", "claude-opus-4-5")], ["Claude Fable 5.2", "GPT-6 Astra", "Gemini 4 Carbon", "GPT-4o", "GPT-4o Mini", "Gemini 2.5 Flash", "Claude Opus 4.5"])

    def test_ends_of_a_range(self):
        self.assertEqual(M.ci({"low": .97, "high": 1.02}), "97 to 100")
        self.assertEqual(M.pct(.9004, (90,)), "90.04%")

    def test_no_answer_is_opened(self):
        for f in ("texts_v0_93.py", "texts_kit.py", "made_up_v0_93.py"):
            self.assertNotRegex((Path(M.__file__).parent / f).read_text(encoding="utf-8"), r"\braw\(|\bcoded\(|_raw\.jsonl|listed_v0_93|others_v0_93")
        self.assertEqual({k: v for k, v in U.K.CATEGORIES.items()}, M.CAT)
        self.assertEqual((U.K.SEEN, U.K.MAX_UNKNOWN), (M.SEEN, M.MAX_UNKNOWN))


if __name__ == "__main__":
    unittest.main(warnings="ignore")
