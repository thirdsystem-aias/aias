#!/usr/bin/env python3
"""Tests of the v0.85 texts on made-up results: every ending, every side reading and every warning. No real answer is read. Run: python3 papers/v0_85/test_texts_v0_85.py
With --stress DIR it writes the folders with the longest texts, to try the layout of the PDFs."""
import copy
import importlib.util
import itertools
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "reports"), str(ROOT / "scripts")]
import brief_v0_85_content as C  # noqa: E402
import fill_paper_v0_85 as P  # noqa: E402
import made_up_v0_85 as M  # noqa: E402
import site_v0_85 as W  # noqa: E402
import values_v0_85 as V  # noqa: E402

LIFTS = {"C": [.17, .12, .22], "F small": [.04, .02, .06], "F none": [.01, -.02, .04], "F below": [-.03, -.05, -.01], "U over": [.12, -.03, .27], "U between": [.08, .02, .14], "U wide": [.05, -.04, .14]}
LEADER = {"LEADER AHEAD": [.1, .05, .15], "OWNER AHEAD": [-.1, -.15, -.05], "CAN'T TELL": [.01, -.05, .07]}
CHECK = {"CHECKABLE CLAIMS LEAD MORE": [.1, .05, .15], "MOODS LEAD MORE": [-.1, -.15, -.05], "CAN'T TELL": [.01, -.05, .07]}
LINK = {"BETTER KNOWN LINES LEAD MORE": [.4, .2, .6], "LITTLE OR NO LINK": [.02, -.2, .25], "reverse": [-.4, -.6, -.2], "CAN'T TELL": [.2, -.1, .45]}
VOICE = Path(os.environ.get("VOICE_CHECK", "none"))      # the program's own voice check, if its path is given; without it that part is left out
DIR = tempfile.TemporaryDirectory()
BASE = Path(DIR.name) / "base"
rows, V0 = M.case("confirmed", 7)
BASE.mkdir()
M.S.write(BASE / "v85_coded.csv", rows)
(BASE / "MADE_UP").write_text("made up\n")
(BASE / "events_v0_85.json").write_text(json.dumps({"collected_on": "1 January 2027 to 2 January 2027 (UTC)", "hours": 2.4, "cost_usd": 18.7}))


def verdict(lift, leader, check, link, warn):
    v = copy.deepcopy(V0)
    x = LIFTS[lift]
    by = x[0] - v["lift"][0]
    for i, t in enumerate(v["lines"]):
        t["lift"] += by + (0 if not warn else .3 * (1 if i % 5 == 0 else -.25) if i < 75 else 0)      # 75 lines: the added parts sum to zero
    L = sorted(t["lift"] for t in v["lines"])
    v.update(lift=list(x), lift_median=L[38], lines_with_a_lift_of_25_points=sum(t >= .25 for t in L), label={"C": "CONFIRMED", "F": "FALSIFIED", "U": "UNDETERMINED"}[lift[0]], leader=leader, leader_less_owner=LEADER[leader], checkable=check, checkable_less_other=CHECK[check],
             link="LITTLE OR NO LINK" if link == "reverse" else link, known_to_people_and_lift=LINK[link])
    other = "FALSIFIED" if v["label"] != "FALSIFIED" else "UNDETERMINED"
    v["label_without_each_kind"] = {k: other if warn and i < 6 else v["label"] for i, k in enumerate(V.KINDS)}
    v["label_without_cars_and_fast_food"] = other if warn else v["label"]
    v["lift_by_model"] = {m: x[0] if not warn or i else (.02 if x[0] >= .1 else .13) for i, m in enumerate(V.MODELS)}
    v["nearly_every_line_known"] = bool(warn)
    v["leaders"] = {k: "other: some rival" if warn and i == 2 else b for i, (k, b) in enumerate(v["leaders"].items())}
    return v


def result(v):
    (BASE / "v85_verdicts.json").write_text(json.dumps(v))
    return V.Result(BASE)


def texts(res):
    X = C.text(res)
    f = lambda s: V.fill(s, res)[0]      # noqa: E731
    rep = "\n".join(map(f, [X["title"], X["stand"], *X["found"], *X["beside"], *X["do"], *X["limits"], *X["notes"], *X["disc"].values()]))
    e = W.entries(res)
    return P.paper(res)[0], rep, W.page(e, res).replace("\u2019", "'")


def fixed(res):
    v, r = res.v, res.reg
    out = [r[res.h], r["LIMIT"]] + ([r["PASS"]] if res.h == "C" else []) + ([r["SMALL"]] if res.h == "F" and res.above else [])
    return out + ([r[k + ":" + v[k]] for k in ("leader", "checkable", "link")] + ([r["KNOWN"]] if res.known else []) if res.h != "X" else [])


class Texts(unittest.TestCase):
    def look(self, res, name):
        want = fixed(res)
        for kind, t in zip(("paper", "report", "site"), texts(res)):
            self.assertNotRegex(t, r"\{\{|\}\}|\bnan\b|None", (name, kind))
            for s in want:
                self.assertIn(s, t, (name, kind))
            for k, s in res.reg.items():                          # and no sentence of another ending
                if not k.startswith("DO:") and s not in want:
                    self.assertNotIn(s, t, (name, kind, k))
            self.assertRegex(t, "only knows what each brand sells|knows what a brand sells", (name, kind))      # what a yes may mean, whatever the ending
            if kind != "paper":
                self.assertNotRegex(t, "Samsung|Harman|Cheil", (name, kind))
            if VOICE.exists():
                bad = [x for x in self.voice(t) if "Not just big burritos" not in x]      # one brand's own line
                self.assertEqual(bad, [], (name, kind))

    def voice(self, t):
        if not hasattr(Texts, "vc"):
            s = importlib.util.spec_from_file_location("vc", VOICE)
            Texts.vc = importlib.util.module_from_spec(s)
            s.loader.exec_module(Texts.vc)
        return [ln for ln in t.splitlines() if Texts.vc.DASH.search(ln) or any(re.search(p, ln, re.I) for p, n in Texts.vc.CONTRASTS if "check" not in n) or any(re.search(rf"\b{w}\b", ln, re.I) for w in Texts.vc.FLAGGED)]

    def test_every_combination(self):
        n = 0
        for c in itertools.product(LIFTS, LEADER, CHECK, LINK, (0, 1)):
            self.look(result(verdict(*c)), c)
            n += 1
        self.assertEqual(n, 504)

    def test_made_up_answers_of_every_ending(self):
        seen = set()
        for i, name in enumerate(M.CASES):
            v = M.write(DIR.name, name, 850500 + i)
            res = V.Result(Path(DIR.name) / name)
            self.look(res, name)
            seen.add(res.h)
            md = (Path(DIR.name) / name / "outcome_v0_85.md").read_text()      # the scorer's own page has the same sentences
            for s in (res.reg[res.h], res.reg["LIMIT"]):
                self.assertIn(s, md)
            self.assertEqual(v["why"] == "", res.h != "X")
        self.assertEqual(seen, set("CFUX"))

    def test_fixed_sentences_are_those_of_the_scorer(self):
        r, S = V.registered(), M.S
        self.assertEqual([r["C"], r["F"], r["U"], r["X"], r["PASS"], r["SMALL"], r["LIMIT"]], [*S.TEXT.values(), S.PASS, S.SMALL, S.LIMIT])
        self.assertEqual([r[k] for k in r if ":" in k and not k.startswith("DO")], list(S.SIDE.values()))

    def test_no_score_of_people(self):
        """The programs never name the survey's table, and made-up scores that no figure could give don't turn up."""
        for f in (HERE / "values_v0_85.py", HERE / "texts_v0_85.py", HERE / "fill_paper_v0_85.py", ROOT / "scripts/site_v0_85.py", ROOT / "scripts/build_charts_v0_85.py", ROOT / "reports/brief_v0_85_content.py", ROOT / "reports/build_brief_v0_85.py"):
            self.assertNotRegex(f.read_text(encoding="utf-8"), r"SCORES|score_of|slogans_people|/private|_score\b", f.name)
        odd = {x["unit"]: 777000 + 7 * i for i, x in enumerate(M.LINES)}
        v = M.S.verdicts(rows, odd)
        res = result(v)
        self.assertNotIn("7770", json.dumps(v) + "".join(texts(res)) + P.table(res))
        v["lines"][0]["bat_score"] = 1
        with self.assertRaises(SystemExit):
            result(v)

    def test_we_and_counts(self):
        """Third System speaks as we, and no count is firmer than the answers behind it."""
        for i, c in enumerate(itertools.product(LIFTS, (0, 1))):
            res = result(verdict(c[0], "CAN'T TELL", "CAN'T TELL", "CAN'T TELL", c[1]))
            paper, report, site = texts(res)
            for t in (report, re.sub("\u201c.*?\u201d", "", site)):
                self.assertNotRegex(t, r"\b(I|I'm|I'd|my|me|mine)\b", c)
            self.assertNotRegex(paper + report + site, r"(on|from|in) 12 answers(?! at most)|of the 77 ideas|each answered the 568", c)
            for t in (paper, report, site):
                self.assertIn("Entry 3", t)
                self.assertNotRegex(t, r"changes without \w[\w ]*,", c)      # "without cars, hotels and spirits" would mean all of them at once

    def test_what_is_left_out(self):
        v = verdict("C", "CAN'T TELL", "CAN'T TELL", "CAN'T TELL", 0)
        for one, both, want in ((["cars"], 0, "without cars"), (["cars", "hotels"], 0, "when one of these is left out: cars or hotels"), (["cars", "hotels", "spirits"], 1, "when one of these is left out: cars, hotels or spirits. It also changes when cars and fast food are left out together"),
                                ([], 1, "when cars and fast food are left out together")):
            x = {**v, "label_without_each_kind": {k: "UNDETERMINED" if k in one else "CONFIRMED" for k in V.KINDS}, "label_without_cars_and_fast_food": "UNDETERMINED" if both else "CONFIRMED"}
            self.assertEqual(result(x).val["odd"], want)
        x = {**v, "lift_by_model": dict(zip(V.MODELS, (.05, .06, .4)))}
        self.assertIn("Each by itself, Claude Fable 5.2 and GPT-6 Astra would be on the other side", texts(result(x))[0])
        self.assertNotIn("gain of \u2212", "".join(texts(result(verdict("F below", "CAN'T TELL", "CAN'T TELL", "CAN'T TELL", 0)))))

    def test_no_sentence_beyond_its_result(self):
        """Sentences that were true for most results only."""
        for c in itertools.product(LIFTS, (0, 1)):
            for low in (0, 1):
                v = verdict(c[0], "CAN'T TELL", "CAN'T TELL", "CAN'T TELL", c[1])
                for t in v["lines"]:
                    t["fame"] = 1.0 if (t["lift"] < .1) == bool(low) else .5
                res = result(v)
                paper, report, site = texts(res)
                n = sum(t["lift"] < .1 and t["fame"] >= .9 for t in v["lines"])
                self.assertEqual("still give its brand less than ten points" in paper, res.h == "F" and n > 0)
                self.assertEqual("None of these lines has a lift under ten" in paper, n == 0 and int(res.val["known"]) > 0)
                self.assertEqual("a different job" in report, n > 0)
                self.assertEqual("some brands" in report, res.h == "C" and res.v["lift_median"] < .1)
                if res.few:
                    self.assertLess(sum(t["lift"] >= .1 for t in v["lines"]), 39)
                self.assertNotRegex(paper + report + site, "minority of lines|narrow this a little|up little more|the test failed")

    def test_names_as_their_owners_write_them(self):
        """Entry 4: names outside the list, one point, and all the brands that share a first place."""
        self.assertEqual([V.shown("other: " + x) for x in ("h and m", "louis xiii", "the macallan", "uniqlo")] + [V.shown("KFC")], ["H&M*", "Louis XIII*", "The Macallan*", "Uniqlo*", "KFC"])
        self.assertEqual([V.counted(x) for x in ("1", "0", "\u22121", "24")], ["1 point", "0 points", "\u22121 points", "24 points"])
        res = result(verdict("C", "OWNER AHEAD", "CAN'T TELL", "CAN'T TELL", 0))
        self.assertEqual(res.most({"best": ["Lexus", "Honda", "other: h and m"], "best_share": 1 / 3}), "Lexus, Honda and H&M* (33%)")
        v = verdict("C", "OWNER AHEAD", "CAN'T TELL", "CAN'T TELL", 0)
        v["lift_median"] = .0139
        for t in texts(result(v)):
            self.assertNotRegex(t, r"middle (line|one) [a-z ]+ 1 points| level \(|Xiii|H And M")
            self.assertIn("Entry 4", t)
            self.assertNotIn("made after the result", t)      # that check exists for the real answers only

    def test_refusals(self):
        v = verdict("C", "OWNER AHEAD", "CAN'T TELL", "CAN'T TELL", 0)
        result(v)
        with self.assertRaises(SystemExit):
            V.Result(BASE, released=True)
        for k, x in (("label", "UNDETERMINED"), ("leader", "LEADER AHEAD"), ("link", "LITTLE OR NO LINK"), ("lines_with_a_lift_of_25_points", 76)):
            with self.assertRaises(SystemExit):
                result({**v, k: x})
        with self.assertRaises(SystemExit):
            P.paper(result(v), final=True)      # the date is open

    def test_rounding_keeps_the_side_of_the_bar(self):
        self.assertEqual([V.pts(x, (10,)) for x in (.0996, .10, .1002, .104, -.004)], ["9.96", "10", "10.02", "10.4", "0"])
        self.assertEqual([V.pts(x, (0, 10)) for x in (-.003, .003, .125)], ["\u22120.3", "0.3", "13"])


def stress(out):
    for i, c in enumerate((("C", "LEADER AHEAD", "CHECKABLE CLAIMS LEAD MORE", "reverse", 1), ("F below", "LEADER AHEAD", "CHECKABLE CLAIMS LEAD MORE", "reverse", 1), ("F small", "CAN'T TELL", "CHECKABLE CLAIMS LEAD MORE", "reverse", 1), ("U between", "OWNER AHEAD", "CHECKABLE CLAIMS LEAD MORE", "reverse", 1))):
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
