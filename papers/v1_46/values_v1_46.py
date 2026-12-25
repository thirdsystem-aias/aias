#!/usr/bin/env python3
"""Every printed number of the v1.46 paper, report and site entry, read from the scorer's file. Written on December 25, 2026, before the study was scored.

Result(folder) reads v146_verdict.json, checks the word and its interval against the figures by category, and holds .val (printed values), .prov (source and full value) and the
switches that pick sentences. Nothing is scored again. What is worked out here from the scorer's figures is listed in ADDED. The registered sentences are read from the
registration. A folder with a MADE_UP file is made up, and what is built from it says so."""
import re
from math import exp, log
from pathlib import Path

import kit_v1_46 as T
from kit_v1_46 import safe, stop

FILE = "v146_verdict.json"
BAR, LOSS, MIN_CATEGORIES = .90, .03, 6
NAMES = {"GRO": "Grocery", "QSR": "Fast food", "APR": "Clothing and department stores", "PHA": "Pharmacies", "CVF": "Convenience and fuel", "FAS": "Luxury fashion", "v0.19": "High-end headphones", "v0.22": "Cars"}
WAYS = {"share": "Share of answers", "first": "First name", "weight": "Weight by position", "mentions": "Share of mentions", "peranswer": "Share within each answer", "rank": "Rank in the answer", "odds": "Odds against the category"}
MODELS = ["Claude Fable 5.2", "GPT-6 Astra", "Gemini 4 Argon", "Gemini 4 Carbon"]
SIDES = {**{f"without {c}": "without " + n[0].lower() + n[1:] for c, n in NAMES.items()}, "without headphones and cars": "without headphones and cars together", "brands from 0%": "with every brand on the lists", "brands from 10%": "with brands from 10%"}
ADDED = {"n_apart": "categories in which the two sets differ by two standard errors or more in the number of listed brands an answer (section 6 of the registration)",
         "winner": "the way of counting that the rule of section 3 would pick in the six services", "elsewhere": "the variations whose figure lies on the other side of 0.90 than that of the test",
         "n_bar": "categories in which the share of mentions moves at least 10% less", "named": "the variation with every brand named at least once, as section 4 of the registration describes it: posthoc/named_v1_46.json",
         "n_less": "categories in which the share of mentions moves less"}


def registered():
    """The fixed sentences of section 7, word for word."""
    t = T.REG.read_text(encoding="utf-8")
    s, out = T.section(t, "## 7. "), {}
    for k, name in (("C", "CONFIRMED"), ("F", "FALSIFIED"), ("U", "UNDETERMINED")):
        m = re.search(rf"^\| {name} \| ([^|]+?) \|$", s, re.M) or stop("section 7 has no row " + name)
        out[k] = T.no_pointer(m.group(1).rstrip(".") + ".")
    out["ALONE"] = T.one(r"(So the share of mentions can't stand alone in a report, .+?\.) ", s)
    out["EXAMPLE"] = T.one(r"\*\*What the share of mentions hides from a manager\.\*\* (.+?)\n", s)
    rows = re.findall(r"^\| (AI now .+?) \| (.+?) \| (.+?) \|$", s, re.M)
    if len(rows) != 2:
        stop("section 7 has no longer its two examples")
    out["HIDES"] = rows
    out["DECLARED"] = T.declared(t, ["Conflict of interest", "Ties with the makers of the models", "Financial interests"])
    return {**out, **T.group(t)}


def word(r):
    """The registered rule."""
    if r["categories"] < MIN_CATEGORIES:
        return "UNDETERMINED"
    if r["ratio"] <= BAR and r["high"] < 1 and r["separates"]["share"] - r["separates"]["mentions"] <= LOSS + 1e-12:
        return "CONFIRMED"
    return "FALSIFIED" if r["low"] > BAR else "UNDETERMINED"


fig = lambda x: safe(x, 2, (BAR, 1))      # noqa: E731
pts = lambda x: safe(100 * x, 0, (100 * LOSS, 0))      # noqa: E731


class Result(T.Values):
    def __init__(self, folder, released=False):
        super().__init__()
        self.dir, self.reg = Path(folder).resolve(), registered()
        self.madeup, self.v = T.read(folder, FILE, released)
        if self.v is None:
            stop("the folder holds no scorer's file")
        for k in ("GROUP_N", "GROUP_FOLDER"):
            self.set(k, "text", self.reg[k], "registration, section on the group")
        m = self.m = self.v["main"]
        self.n = m["categories"]
        self.set("n", self.n, self.n, "main.categories"), self.set("n_of", self.n, "all eight" if self.n == 8 else T.count(self.n) + " of the eight", "main.categories")
        self.h = m["word"][0] if self.n >= MIN_CATEGORIES else "X"
        self.elsewhere, self.no_figure = [], []
        self.by_category()
        self.check()
        if self.h != "X":
            self.main(), self.beside(), self.named(), self.ways()

    def by_category(self):
        self.rows = []
        for c, r in self.v["by_category"].items():
            if r:
                a, b = r["listed_brands_an_answer"]
                e = (r["their_standard_error"][0] ** 2 + r["their_standard_error"][1] ** 2) ** .5
                self.rows.append({"key": c, "name": NAMES[c], "brands": r["brands"], "share": r["move"]["share"], "mentions": r["move"]["mentions"], "ratio": r["move"]["mentions"] / r["move"]["share"], "a": a, "b": b, "apart": abs(a - b) >= 2 * e - 1e-12})
        self.rows.sort(key=lambda r: (r["ratio"], r["name"]))

    def check(self):
        """The word against its figures, and the figures against the categories."""
        import numpy as np
        from scipy.stats import t as student
        if len(self.rows) != self.n or word(self.m) != self.m["word"]:
            stop("the word isn't the one that the rule gives for its figures")
        if self.n > 1:
            x = np.log([r["ratio"] for r in self.rows])
            h = student.ppf(.975, len(x) - 1) * x.std(ddof=1) / len(x) ** .5
            if max(abs(log(self.m[k]) - y) for k, y in (("ratio", x.mean()), ("low", x.mean() - h), ("high", x.mean() + h))) > 1e-9:
                stop("the figure isn't the average over the categories")

    def main(self):
        m = self.m
        self.set("ratio", m["ratio"], fig(m["ratio"]), "main.ratio"), self.set("ci", [m["low"], m["high"]], f"{fig(m['low'])} to {fig(m['high'])}", "main.low, main.high")
        big = fig(m["ratio"]) if len(fig(m["ratio"])) < 6 else safe(m["ratio"], 3)                    # the big number of the brief has room for five signs
        self.set("ratio_big", m["ratio"], big, "main.ratio"), self.set("ratio_note", m["ratio"], f"It could be {self.val['ci']}. Our bar was 0.90" if big == fig(m["ratio"]) else f"More exactly {fig(m['ratio'])}. Our bar was 0.90", "main.ratio")
        s = m["separates"]
        self.set("sep_share", s["share"], safe(100 * s["share"]) + "%", "main.separates"), self.set("sep_mentions", s["mentions"], safe(100 * s["mentions"]) + "%", "main.separates")
        loss = self.loss = s["share"] - s["mentions"]
        self.set("loss", loss, safe(100 * abs(loss), 1, (3, 0)), "main.separates, plain share less share of mentions")
        self.fewer = loss > LOSS + 1e-12
        self.set("n_less", None, T.of(sum(r["ratio"] < 1 for r in self.rows), self.n), ADDED["n_less"])
        self.set("n_bar", None, T.of(sum(r["ratio"] <= BAR for r in self.rows), self.n), ADDED["n_bar"])
        a, b = self.rows[0], self.rows[-1]
        for k, r in (("top", a), ("bottom", b)):
            self.set(k, r["key"], r["name"].lower(), "by_category"), self.set(k + "_ratio", r["ratio"], fig(r["ratio"]), "by_category")
        self.n_apart = sum(r["apart"] for r in self.rows)
        self.set("n_apart", self.n_apart, T.of(self.n_apart, self.n), ADDED["n_apart"])
        for k in ("share", "mentions"):
            x = exp(sum(log(r[k]) for r in self.rows) / self.n)
            self.set("move_" + k, x, safe(x, 2), "by_category, move, geometric mean")

    def beside(self):
        self.sides = [(SIDES[k], x) for k, x in self.v["beside"].items()]
        self.no_figure = [n for n, x in self.sides if "ratio" not in x]                          # these lie on no side of the bar, so they are named apart
        self.elsewhere = [n for n, x in self.sides if "ratio" in x and (x["ratio"] <= BAR) != (self.m["ratio"] <= BAR)]
        self.set("no_figure", self.no_figure, "; ".join(self.no_figure), "beside")
        self.set("elsewhere", self.elsewhere, "; ".join(self.elsewhere), ADDED["elsewhere"]), self.set("n_else", len(self.elsewhere), T.count(len(self.elsewhere)), ADDED["elsewhere"]), self.set("n_sides", len(self.sides) - len(self.no_figure), T.count(len(self.sides) - len(self.no_figure)), "beside, those with a figure")
        t = self.v["beside"]["without headphones and cars"]
        self.set("tied", t.get("ratio"), "not available" if "ratio" not in t else f"{fig(t['ratio'])} ({fig(t['low'])} to {fig(t['high'])})", "beside, without headphones and cars")

    def named(self):
        """The scorer's row "brands from 0%" holds every brand of the lists, also those that no answer named. The registration speaks of brands named at least once. Worked out after the score."""
        f = T.REG.parents[1] / "posthoc/named_v1_46.json"
        self.has_named = not self.madeup and f.exists()
        if self.has_named:
            import json
            x = json.loads(f.read_text(encoding="utf-8"))
            self.set("named", x["ratio"], f"{fig(x['ratio'])} ({fig(x['low'])} to {fig(x['high'])})", ADDED["named"]), self.set("never", x["never_named"], x["never_named"], ADDED["named"]), self.set("listed", x["listed"], x["listed"], ADDED["named"])

    def ways(self):
        """The way that ran level in the choice, and all seven in the services by the rule of section 3."""
        p = self.v["share_within_each_answer"]
        self.set("within", p["ratio"], fig(p["ratio"]), "share_within_each_answer"), self.set("within_ci", [p["low"], p["high"]], f"{fig(p['low'])} to {fig(p['high'])}", "share_within_each_answer")
        self.set("within_sep", p["separates"]["peranswer"], safe(100 * p["separates"]["peranswer"]) + "%", "share_within_each_answer")
        a, b = p["ratio"], self.m["ratio"]
        self.within = "level" if max(a, b) <= min(a, b) * 1.05 else "better" if a < b else "worse"
        self.within_lower = a < b
        self.within_fewer = p["separates"]["share"] - p["separates"]["peranswer"] > LOSS + 1e-12
        s = self.seven = self.v["all_seven_in_the_services"]
        self.winner = None
        if s:
            ok = [k for k in WAYS if s[k]["separates"] >= s["share"]["separates"] - LOSS - 1e-12]
            best = min(s[k]["move_against_plain_share"] for k in ok)
            self.winner = max([k for k in ok if s[k]["move_against_plain_share"] <= best * 1.05], key=lambda k: s[k]["separates"])
            self.set("winner", self.winner, WAYS[self.winner][0].lower() + WAYS[self.winner][1:], ADDED["winner"])
