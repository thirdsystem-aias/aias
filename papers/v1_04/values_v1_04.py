#!/usr/bin/env python3
"""Every printed number of the v1.04 paper, report and site entry, read from the scorer's files. Written on December 25, 2026, before any answer of the test existed.

Result(folder) reads v104_verdicts.json and v104_swaps.csv, checks the word and its two marks against the figures by the registered rule, and holds .val (printed values),
.prov (source and full value) and the ending .h: Y your list tells more, A the same but only a matter of which AI, L the leaderboard tells more, U can't tell, T can't tell
because too few categories have three cases, N no result. .little is the mark "by little". Nothing is scored again. A folder with a MADE_UP file is made up, and what is
built from it says so."""
import csv
import json
import re
from pathlib import Path

import kit_v1_04 as K

STUDY = K.ROOT / "osf/v104"
REG = STUDY / "prereg/PRE_REGISTRATION_v1_04.md"
FILES = ("v104_verdicts.json", "v104_swaps.csv")
FEWEST, LITTLE, EPS = 8, .05, 1e-9
WORDS = {"YOUR LIST TELLS MORE": "Y", "THE LEADERBOARD TELLS MORE": "L", "CAN'T TELL": "U", "NO RESULT": "N"}
ROWS = {"Y": "YOUR LIST TELLS MORE", "A": "YOUR LIST TELLS MORE, only a matter of which AI", "L": "THE LEADERBOARD TELLS MORE", "U": "CAN'T TELL"}


def registered():
    """The fixed sentences of section 7 and the statements of sections 9 to 11, word for word."""
    t = REG.read_text(encoding="utf-8")
    s7, s9, s11 = K.section(t, 7), K.section(t, 9), K.section(t, 11)
    dot = lambda s: s if s.endswith(".") else s + "."      # noqa: E731
    rows = {r[0]: r[1:] for r in K.rows(s7)}
    out = {}
    for k, w in ROWS.items():
        out[k], out[k + ":report"] = map(dot, rows[w])
    out["T"], out["T:report"] = out["U"], out["U:report"]
    out["NO SAY"] = K.bold(s7, "What no result can say.")
    out["EARLY"] = re.search(r"(v0\.80's promise on early use .+?\.)(?:\n|$)", s9).group(1)
    for k, l in (("COI", "Conflict of interest."), ("INTERESTS", "Financial interests."), ("AI", "Use of AI tools.")):
        out[k] = K.bold(s11, l)
    out["LOCK"] = K.locked_on(t)
    return out


def word(low, high, n):
    return "CAN'T TELL" if n < FEWEST or low is None else "YOUR LIST TELLS MORE" if low > EPS else "THE LEADERBOARD TELLS MORE" if high < -EPS else "CAN'T TELL"


class Result(K.Base):
    def __init__(self, folder, released=False):
        self.dir, self.val, self.prov = Path(folder).resolve(), {}, {}
        self.madeup = (self.dir / "MADE_UP").exists()
        if self.madeup == bool(released):
            K.stop("made-up results are read without --released, and real ones only with it, once the result may be read")
        self.v = v = json.loads((self.dir / FILES[0]).read_text(encoding="utf-8"))
        self.reg, self.h, self.little = registered(), WORDS[v["word"]], bool(v.get("by_little"))
        if self.h == "N":
            n = v["usable_categories_of_v0.80"]
            self.set("n_usable", n, n, "usable_categories_of_v0.80")
            if n >= 14:
                K.stop("no result with 14 usable categories or more")
            return
        self.swaps = list(csv.DictReader((self.dir / FILES[1]).read_text(encoding="utf-8").splitlines()))
        self.b = v["beside"] or {}
        self.check()
        self.h = "T" if v["categories"] < FEWEST else "A" if v["only_which_ai"] else self.h
        self.figures()

    def check(self):
        v, yes = self.v, self.v["word"] == "YOUR LIST TELLS MORE"
        if word(v["low"], v["high"], v["categories"]) != v["word"]:
            K.stop("the word isn't the one that the rule gives for its figure")
        second = (self.b.get("against_each_ais_own_leaderboard_points") or {}).get("low")
        if v["only_which_ai"] != (yes and (second is None or second <= EPS)) or v["by_little"] != (yes and v["points"] < LITTLE - EPS):
            K.stop("a mark isn't the one that the rule gives")
        f = {}
        for r in self.swaps:
            f.setdefault(r["category"], []).append(float(r["points"]) / 100)
        f = {c: sum(x) / len(x) for c, x in f.items() if len(x) >= 3}
        by = v["by_category"]
        if len(by) != v["categories"] or set(f) != set(by) or any(abs(f[c] - by[c]) > 1e-5 for c in by) or by and abs(sum(by.values()) / len(by) - v["points"]) > EPS:
            K.stop("the table of swaps doesn't give the figures")

    def ci(self, k, x, bars, source, unit=""):
        self.set(k, x["mean"], "none" if x["mean"] is None else K.pts(x["mean"], bars) + unit, source)
        self.set(k + "_ci", [x["low"], x["high"]], "too few categories for an interval" if x["low"] is None else f"{K.pts(x['low'], bars)}{unit} to {K.pts(x['high'], bars)}{unit}", source)

    def figures(self):
        v, b = self.v, self.b
        self.set("n_cat", v["categories"], v["categories"], "categories"), self.set("n_out", v["categories_left_out"], len(v["categories_left_out"]), "categories_left_out")
        self.set("few", v["categories"], "No category" if not v["categories"] else "Only one category" if v["categories"] == 1 else f"Only {v['categories']} categories", "categories")
        self.set("cases", b.get("cases", 0), b.get("cases", 0), "beside.cases"), self.set("cases_two", b.get("cases_with_two_different_lists", 0), b.get("cases_with_two_different_lists", 0), "beside.cases_with_two_different_lists")
        if self.h == "T":
            return
        self.ci("pts", {"mean": v["points"], "low": v["low"], "high": v["high"]}, (0, 5), "points")
        for k, name, bars, u in (("differ", "lists_differ", (), "%"), ("won", "swaps_won", (50,), "%"), ("second", "against_each_ais_own_leaderboard_points", (0,), ""), ("own5", "own_list_in_the_first_five_there", (), "%"),
                                 ("board5", "leaderboard_in_the_first_five_there", (), "%"), ("five", "lists_of_five_points", (0,), "")):
            self.ci(k, b[name], bars, "beside." + name, u)
        minus = lambda x: None if x is None else -x      # noqa: E731
        self.ci("down", {"mean": minus(v["points"]), "low": minus(v["high"]), "high": minus(v["low"])}, (0, 5), "points, seen from the leaders' side")
        for k in ("pts", "down", "second", "five"):
            self.set(k + "_u", self.val[k], "point" if self.val[k].lstrip("\u2212") == "1" else "points", "the unit of " + k)
        self.set("n_ahead", b["categories_where_the_own_list_is_ahead"], b["categories_where_the_own_list_is_ahead"], "beside.categories_where_the_own_list_is_ahead")
        self.hangs = sorted(K.CATEGORIES[c].lower() for c in b["word_without_one_category"])
        self.set("hangs", self.hangs, K.words(self.hangs), "beside.word_without_one_category")
        by = v["by_category"]
        for k, c in (("top", max(by, key=by.get)), ("bottom", min(by, key=by.get))):
            self.set(k, c, K.CATEGORIES[c].lower(), "by_category"), self.set(k + "_pts", by[c], K.pts(by[c], (0,)), "by_category"), self.set(k + "_u", by[c], "point" if K.pts(by[c], (0,)).lstrip("\u2212") == "1" else "points", "the unit of " + k)

    def categories(self):
        """[(name, cases with two different lists over the six splits, points)] in alphabetical order"""
        n, by = {}, self.v["by_category"]
        for r in self.swaps:
            n[r["category"]] = n.get(r["category"], 0) + 1
        return [(name, "left out", "left out") if c in self.v["categories_left_out"] else (name, n.get(c, 0), K.pts(by[c], (0,)) if c in by else "none") for c, name in sorted(K.CATEGORIES.items(), key=lambda x: x[1])]
