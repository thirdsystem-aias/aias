#!/usr/bin/env python3
"""Every printed number of the v1.45 paper, report and site entry, read from the scorer's file. Written on December 25, 2026, before v0.80, whose answers are the test, had one.

Result(folder) reads v145_verdicts.json, checks the verdict and its interval against the figures by category, and holds .val (printed values), .prov (source and full value)
and the switches that pick sentences. Nothing is scored again. What is worked out here from the scorer's figures is listed in ADDED. The registered sentences are read from
the registration. A folder with a MADE_UP file is made up, and what is built from it says so. If v0.80 has no result the folder holds no scorer's file but NO_RESULT."""
import re
from datetime import datetime
from pathlib import Path

import kit_v1_45 as T
from kit_v1_45 import pct, safe, stop

FILE = "v145_verdicts.json"
TEST, SAME, HALF = "H_Writers", "same number of questions", "half the questions"
NAMES = {"skincare": "Skincare", "makeup": "Makeup", "shampoo": "Shampoo", "toothpaste": "Toothpaste", "mattresses": "Mattresses", "cookware": "Cookware", "luggage": "Luggage", "running": "Running shoes",
         "jeans": "Jeans", "jackets": "Outdoor jackets", "coffee": "Packaged coffee", "dogfood": "Dog food", "hotels": "Hotel chains", "airlines": "Airlines", "insurance": "Car insurance", "chocolate": "Chocolate"}
MODELS = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-carbon": "Gemini 4 Carbon"}
SETS = {"grid": "the grid", "claude": "the Claude set", "openai": "the OpenAI set", "google": "the Google set"}
MIN_CATEGORIES = 14
SIDES = {**{f"without the set {s}": f"without {n}" for s, n in SETS.items()}, **{f"without {m}": f"without {n}" for m, n in MODELS.items()}, "without the brands with a tie": "without the brands marked for a tie",
         "brands named in 5% or more": "with brands from 5%", "brands named in 20% or more": "with brands from 20%"}
ADDED = {"miss24": "the miss of 24 questions by one writer in points: the root of one writer's squared miss less the credit for doubling, both from the scorer's figures by category",
         "against": "whether the misses in points, all categories pooled, lean the other way from the verdict", "elsewhere": "the variations whose interval lies on another side of zero than that of the test",
         "n_for": "categories in which the number of the test is above zero"}


def registered():
    """The fixed sentences of section 5, word for word."""
    t = T.REG.read_text(encoding="utf-8")
    s, out = T.section(t, "## 5. "), {}
    for k, name in (("C", "CONFIRMED"), ("F", "FALSIFIED"), ("U", "UNDETERMINED"), ("N", "No result of v0.80")):
        m = re.search(rf"^\| {re.escape(name)} \| ([^|]+?) \| ([^|]+?) \|$", s, re.M) or stop("section 5 has no row " + name)
        out[k], out["DO:" + k] = m.group(1).rstrip(".") + ".", m.group(2).rstrip(".") + "."
    out["LIMIT"] = T.one(r"\*\*What no outcome shows\.\*\* (.+?)\n", s)
    out["OTHER"] = T.one(r"\*\*Other explanations\.\*\* (.+?)\n", s)
    out["DECLARED"] = T.declared(t, ["Conflict of interest", "Ties with the makers of the models", "Financial interests"])
    return {**out, **T.group(t)}


def side(lo, hi):
    return "above" if lo > 0 else "below" if hi < 0 else "zero"


class Result(T.Values):
    def __init__(self, folder, released=False):
        super().__init__()
        self.dir, self.reg = Path(folder).resolve(), registered()
        self.madeup, self.v = T.read(folder, FILE, released)
        none = (self.dir / "NO_RESULT").exists()
        if none == (self.v is not None):
            stop("either the scorer's file or a NO_RESULT file, and never both")
        for k in ("GROUP_N", "GROUP_FOLDER"):
            self.set(k, "text", self.reg[k], "registration, section on the group")
        self.rows, self.elsewhere, self.no_figure, self.against = [], [], [], False
        if none:
            self.h = "N"
            return
        v, self.n = self.v, self.v["categories"]
        self.set("n", self.n, self.n, "categories"), self.set("n_of", self.n, "all 16" if self.n == 16 else f"{self.n} of the 16", "categories"), self.set("brands", v["brands"], v["brands"], "brands")
        self.set("first_call", v["times"]["first_call_utc"], self.day(v["times"]["first_call_utc"]), "times"), self.set("anchored", v["times"]["anchored_utc"], self.day(v["times"]["anchored_utc"]), "times")
        self.set("commit80", v["v0_80_commit"], v["v0_80_commit"][:8], "v0_80_commit")
        self.h = v[TEST]["label"][0] if self.n >= MIN_CATEGORIES else "X"
        self.check()
        if self.n:
            self.by_category()
        if self.h != "X":
            self.main(), self.beside()

    @staticmethod
    def day(s):
        t = datetime.fromisoformat(s)
        return f"{t.day} {t:%B %Y} (UTC)"

    def check(self):
        """The verdict against its interval, and the interval against the categories."""
        import numpy as np
        from scipy.stats import t as student
        x = self.v[TEST]
        if self.n < MIN_CATEGORIES:
            if x["label"] != "UNDETERMINED":
                stop("a verdict with too few categories")
            return
        lab = {"above": "CONFIRMED", "below": "FALSIFIED", "zero": "UNDETERMINED"}[side(x["low"], x["high"])]
        g = np.array(list(x["by_category"].values()), float)
        h = student.ppf(.975, len(g) - 1) * g.std(ddof=1) / len(g) ** .5
        if lab != x["label"] or len(g) != self.n or max(abs(g.mean() - x["value"]), abs(g.mean() - h - x["low"]), abs(g.mean() + h - x["high"])) > 1e-9:
            stop("the verdict isn't the one that the rule gives for its figures")

    def ci(self, key, x, source):
        self.set(key, x["value"], pct(x["value"], (0,)), source), self.set(key + "_ci", [x["low"], x["high"]], f"{pct(x['low'], (0,))} to {pct(x['high'], (0,))}", source)

    def by_category(self):
        for c, d in self.v["by_category"].items():
            left = max(d["one"] ** 2 - d["twice"] ** 2, 0) ** .5
            self.rows.append({"key": c, "name": NAMES[c], "brands": d["brands"], "one": d["one"], "mix12": d["mix12"], "mix6": d["mix6"], "one24": left, "gain": self.v[TEST]["by_category"][c], "same": self.v[SAME]["by_category"][c]})
        self.rows.sort(key=lambda r: (-r["gain"], r["name"]))

    def main(self):
        v = self.v
        self.ci("gain", v[TEST], TEST), self.ci("same", v[SAME], SAME), self.ci("half", v[HALF], HALF)
        p = {**v["points"], "one24": (sum(r["one24"] ** 2 for r in self.rows) / len(self.rows)) ** .5}
        for n in (0, 1, 2):                                       # enough decimals to see which of the two is smaller
            s = {k: safe(x, n) for k, x in p.items()}
            if len(set(s[k] for k in ("one", "mix12", "one24"))) == 3:
                break
        for k in p:
            self.set(k, p[k], s[k], "points" if k != "one24" else ADDED["miss24"])
        self.level = s["one24"] == s["mix12"]
        self.against = (self.h == "C" and p["mix12"] >= p["one24"]) or (self.h == "F" and p["mix12"] <= p["one24"])
        self.set("n_for", None, T.of(sum(r["gain"] > 0 for r in self.rows), self.n), ADDED["n_for"])
        a, b = self.rows[0], self.rows[-1]
        for k, r in (("top", a), ("bottom", b)):
            self.set(k, r["key"], r["name"].lower(), TEST + ", by category"), self.set(k + "_gain", r["gain"], pct(r["gain"], (0,)), TEST + ", by category")
        x = v["closest single writer, picked after the fact, points"]
        self.set("closest", x, safe(x), "closest single writer")
        self.set("style", v["style"], safe(v["style"], 3), "style"), self.set("kappa", v["kappa"], safe(v["kappa"], 2), "kappa")
        pair = {k: x for k, x in v["style by pair of sets"].items()}
        own = pair.pop("grid and claude")
        self.set("style_own", own, safe(own, 3), "style by pair of sets, grid and claude")
        self.set("style_rest", sorted(pair.values()), f"{safe(min(pair.values()), 3)} to {safe(max(pair.values()), 3)}", "style by pair of sets, the five others")
        g = v["smallest gap, these answers"]
        for n, w in (("12", "1"), ("12", "3"), ("24", "1")):
            self.set(f"gap_{n}_{w}", g[n][w], safe(g[n][w]), "smallest gap, these answers")

    def beside(self):
        want = side(self.v[TEST]["low"], self.v[TEST]["high"])
        self.sides = [(SIDES[k], x) for k, x in self.v["beside"].items()]
        self.no_figure = [n for n, x in self.sides if x[TEST].get("low") is None]                # these lie on no side of zero, so they are named apart
        self.elsewhere = [n for n, x in self.sides if n not in self.no_figure and side(x[TEST]["low"], x[TEST]["high"]) != want]
        self.set("no_figure", self.no_figure, "; ".join(self.no_figure), "beside")
        self.set("elsewhere", self.elsewhere, "; ".join(self.elsewhere), ADDED["elsewhere"]), self.set("n_else", len(self.elsewhere), len(self.elsewhere), ADDED["elsewhere"]), self.set("n_sides", len(self.sides) - len(self.no_figure), T.count(len(self.sides) - len(self.no_figure)), "beside, those with a figure")
        t = self.v["beside"]["without the brands with a tie"][TEST]
        x = self.v["beside"]["without the set claude"][SAME]
        self.set("no_claude", x["value"], pct(x["value"], (0,)), "without the set claude, same number of questions"), self.set("no_claude_ci", [x["low"], x["high"]], f"{pct(x['low'], (0,))} to {pct(x['high'], (0,))}", "without the set claude, same number of questions")
        for k, w in (("up", "above"), ("down", "below")):
            xs = [n for n, x in self.sides if n not in self.no_figure and side(x[TEST]["low"], x[TEST]["high"]) == w]
            self.set(k, xs, T.words(xs), "beside, side of zero"), self.set("n_" + k, len(xs), T.cap(T.count(len(xs))), "beside, side of zero")
        self.set("tie", t["value"], "not available" if t.get("low") is None else f"{pct(t['value'], (0,))} ({pct(t['low'], (0,))} to {pct(t['high'], (0,))})", "without the brands with a tie")
