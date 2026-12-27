#!/usr/bin/env python3
"""Every printed number of the v0.94 paper, report and site entry, read from the scorer's files. Written on December 25, 2026, before any answer of the test existed.

Result(folder) reads v94_verdicts.json, v94_finds.csv and v94_favorites.csv, checks every word against its figures by the registered rule, and holds .val (printed values),
.prov (source and full value) and the endings. .h is the ending of the leads and .b that of the other side: R they repeat, D they don't repeat, U can't tell, T can't tell
because too few categories have three finds, N no result. Nothing is scored again. A folder with a MADE_UP file is made up, and what is built from it says so."""
import csv
import json
import re
from pathlib import Path

import kit_v0_94 as K

STUDY = K.ROOT / "osf/v94"
REG = STUDY / "prereg/PRE_REGISTRATION_v0_94.md"
FILES = ("v94_verdicts.json", "v94_finds.csv", "v94_favorites.csv")
BAR, FEWEST, EPS = .10, 8, 1e-9
WORDS = {"THEY REPEAT": "R", "THEY DON'T REPEAT": "D", "CAN'T TELL": "U", "NO RESULT": "N"}
ADDED = {"n_ahead, n_behind": "rows of v94_favorites.csv, brands that lead or trail by 20 points over all 48 questions and in each of the four sets"}


def registered():
    """The fixed sentences of section 7 and the statements of sections 9 to 11, word for word."""
    t = REG.read_text(encoding="utf-8")
    s7, s9, s11 = K.section(t, 7), K.section(t, 9), K.section(t, 11)
    a, b = s7.split("| Word on the other side |")
    dot = lambda s: s if s.endswith(".") else s + "."      # noqa: E731
    out = {}
    for side, x in (("h", a), ("b", b)):
        rows = {r[0]: r[1:] for r in K.rows(x)}
        for w, k in (("THEY REPEAT", "R"), ("THEY DON'T REPEAT", "D"), ("CAN'T TELL", "U")):
            brand, report = rows[w]
            out[f"{side}:{k}"], out[f"{side}:{k}:report"] = dot(brand), dot(rows["THEY DON'T REPEAT"][1] if report == "As above" else report)
        out[f"{side}:T"], out[f"{side}:T:report"] = out[f"{side}:U"], out[f"{side}:U:report"]
    out["NO SAY"] = K.bold(s7, "What no result can say.")
    out["EARLY"] = re.search(r"(v0\.80's promise on early use .+?\.)\n", s9).group(1)
    for k, l in (("COI", "Conflict of interest."), ("INTERESTS", "Financial interests."), ("AI", "Use of AI tools.")):
        out[k] = K.bold(s11, l)
    out["LOCK"] = K.locked_on(t)
    return out


def word(low, high, n):
    return "CAN'T TELL" if n < FEWEST or low is None else "THEY REPEAT" if low >= BAR - EPS else "THEY DON'T REPEAT" if high < BAR - EPS else "CAN'T TELL"


class Result(K.Base):
    def __init__(self, folder, released=False):
        self.dir, self.val, self.prov = Path(folder).resolve(), {}, {}
        self.madeup = (self.dir / "MADE_UP").exists()
        if self.madeup == bool(released):
            K.stop("made-up results are read without --released, and real ones only with it, once the result may be read")
        self.v = v = json.loads((self.dir / FILES[0]).read_text(encoding="utf-8"))
        self.reg = registered()
        self.h = WORDS[v["word"]]
        if self.h == "N":
            self.b = "N"
            self.set("n_usable", v["usable_categories_of_v0.80"], v["usable_categories_of_v0.80"], "usable_categories_of_v0.80")
            if v["usable_categories_of_v0.80"] >= 14:
                K.stop("no result with 14 usable categories or more")
            return
        self.finds, self.names = (list(csv.DictReader((self.dir / f).open(encoding="utf-8", newline=""))) for f in FILES[1:])
        self.back = v["behind"]
        self.check()
        self.b = "T" if self.back["categories"] < FEWEST else WORDS[self.back["word"]]
        self.h = "T" if v["categories"] < FEWEST else self.h
        self.figures()

    def check(self):
        v, b, o = self.v, self.back, self.v["own_order"]
        if (word(v["low"], v["high"], v["categories"]), word(b["low"], b["high"], b["categories"])) != (v["word"], b["word"]):
            K.stop("a word isn't the one that the rule gives for its figure")
        if o["may_be_called_favorites"] != (v["word"] == "THEY REPEAT" and o["low"] > .5 + EPS):
            K.stop("the rule for the word favorite isn't kept")
        for side, by, mean, n in (("ahead", v["by_category"], v["lead_left"], v["categories"]), ("behind", b["by_category"], b["gap_left"], b["categories"])):
            f = {}
            for r in self.finds:
                if r["side"] == side:
                    f.setdefault(r["category"], []).append(float(r["points_left"]) / 100)
            f = {c: sum(x) / len(x) for c, x in f.items() if len(x) >= 3}
            if len(by) != n or set(f) != set(by) or any(abs(f[c] - by[c]) > 1e-5 for c in by) or by and abs(sum(by.values()) / len(by) - mean) > EPS:
                K.stop("the table of finds doesn't give the figures")

    def ci(self, k, value, low, high, bars, source, unit=""):
        self.set(k, value, K.pts(value, bars) + unit, source)
        self.set(k + "_ci", [low, high], "one category only" if low is None else f"{K.pts(low, bars)}{unit} to {K.pts(high, bars)}{unit}", source)

    def pc(self, k, x, source):
        self.set(k, x, "none" if x is None else K.pts(x) + "%", source)

    def figures(self):
        v, b, s, o = self.v, self.back, self.v["beside"] or {}, self.v["own_order"]
        self.set("n_cat", v["categories"], v["categories"], "categories"), self.set("n_cat_b", b["categories"], b["categories"], "behind.categories")
        self.set("n_out", v["categories_left_out"], len(v["categories_left_out"]), "categories_left_out")
        self.set("finds", s.get("finds", 0), s.get("finds", 0), "beside.finds"), self.set("finds_b", b["finds"], b["finds"], "behind.finds")
        self.set("brands", s.get("different_brands_found", 0), s.get("different_brands_found", 0), "beside.different_brands_found")
        # alphabetical, so that no list reads as a ranking
        self.ahead, self.behind = (sorted((r for r in self.names if r["side"] == x), key=lambda r: (K.CATEGORIES[r["category"]], r["brand"].lower(), r["ai"])) for x in ("ahead", "behind"))
        self.set("n_ahead", None, len(self.ahead), ADDED["n_ahead, n_behind"]), self.set("n_behind", None, len(self.behind), ADDED["n_ahead, n_behind"])
        self.ci("lead", v["lead_left"], v["low"], v["high"], (0, 10), "lead_left"), self.ci("own", o["share"], o["low"], o["high"], (50,), "own_order", "%")
        other = Path(__file__).with_name("other_reading_v0_94.json")
        if other.exists():      # the second reading of step 6 (Entry 3), worked out by osf/v94/review/two_readings.py after the score
            x = json.loads(other.read_text(encoding="utf-8"))["level brands share the best place"]
            self.ci("own2", *x, (50,), "other_reading_v0_94.json", "%")
        if self.h != "T":
            self.pc("tip", s["still_10_points_ahead"], "beside.still_10_points_ahead"), self.pc("tip_any", s["still_ahead_at_all"], "beside.still_ahead_at_all")
            for k in ("average_lead_when_found", "against_the_average_of_the_two_others"):
                self.set(k, s[k], K.pts(s[k]), "beside." + k)
            c = s["tested_without_the_makers_own_questions"]
            self.set("clean_n", c["finds"], c["finds"], "beside"), self.set("clean", c["lead_left"], "none" if c["lead_left"] is None else K.pts(c["lead_left"]), "beside")
        if self.b != "T":
            self.ci("gap", b["gap_left"], b["low"], b["high"], (0, 10), "behind.gap_left")
            self.pc("back", b["still_10_points_behind"], "behind.still_10_points_behind"), self.pc("back_any", b["still_behind_at_all"], "behind.still_behind_at_all")
        self.rare = self.h == "T" and 2 * v["categories"] <= 14 - len(v["categories_left_out"])      # v0.80 has 14 usable categories or more
        self.favorite = o["may_be_called_favorites"]

    def by_ai(self):
        """[(AI, finds, lead left, higher in its own order, different brands, share of names to the five most named)]"""
        s = self.v["beside"]
        f = lambda x, u="", n=0: "none" if x is None else K.pts(x, (), n) + u      # noqa: E731
        return [(K.MODELS[m], x["finds"], f(x["lead_left"]), f(x["higher_in_its_own_order"], "%"), "none" if s["how_narrow"][m]["different_brands_average"] is None else K.safe(s["how_narrow"][m]["different_brands_average"]),
                 f(s["how_narrow"][m]["share_of_names_to_its_five_most_named"], "%")) for m, x in s["by_ai"].items()]

    def categories(self):
        """[(name, finds and lead left, finds and gap left)]"""
        n = lambda c, side: sum(r["category"] == c and r["side"] == side for r in self.finds)      # noqa: E731
        f = lambda c, by: K.pts(by[c], (10,)) if c in by else "none"      # noqa: E731
        return [(name, *(("left out",) * 4 if c in self.v["categories_left_out"] else (n(c, "ahead"), f(c, self.v["by_category"]), n(c, "behind"), f(c, self.back["by_category"])))) for c, name in sorted(K.CATEGORIES.items(), key=lambda x: x[1])]

    def expected(self):
        return [(K.MODELS[r["ai"]], r["brand"], K.CATEGORIES[r["category"]], r["lead_in_v0.75"], "category left out" if r["lead_in_v0.80"] is None else K.safe(r["lead_in_v0.80"])) for r in sorted(self.v["expected_from_v0.75"], key=lambda r: (K.MODELS[r["ai"]], K.CATEGORIES[r["category"]], r["brand"].lower()))]
