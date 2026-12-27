#!/usr/bin/env python3
"""Every printed number of the v1.47 paper, report and site entry, read from the scorer's files. Written on December 25, 2026, before any answer of the test existed.

Result(folder) reads v147_verdicts.json and v147_brands.csv, checks every label against its figures by the registered rule, and holds .val (printed values), .prov
(source and full value) and .h, the ending: C confirmed, F falsified, U undetermined, T undetermined for too few categories, N no result. Nothing is scored again.
Three counts are made here from the scorer's table; they are in ADDED. A folder with a MADE_UP file is made up, and what is built from it says so."""
import csv
import json
import re
from pathlib import Path

import kit_v1_47 as K

STUDY = K.ROOT / "osf/methodology/v1_47"
REG = STUDY / "prereg/PRE_REGISTRATION_v1_47.md"
FILES = ("v147_verdicts.json", "v147_brands.csv")
BAR, COVER, WIDE, FEWEST = .10, .80, 20, 12
PRICES = ("low_price", "pay_more")
SPLIT, SPLIT_ALL, MODEL, MODEL_AVG = "same_kind, against average", "same_kind, against category", "model, against same_kind", "model, against average"
ADDED = {"n_better": "categories in which the figure for the same price missed by less than the brand's average", "n_brands": "judged brands with a price group", "q_low, q_more, c_low, c_more": "questions and categories of each price group that count"}
SIDE = {"low price alone": "Low price alone", "ready to pay more alone": "Ready to pay more alone", "all 24 questions of the others as they are": "All 24 questions of the others", "questions with no word on price": "Their questions with no word on price",
        **{f"without {m}": f"Without {n}" for m, n in K.MODELS.items()}, "only the questions of set openai": "Only GPT-6 Astra's questions", "only the questions of set google": "Only Gemini 4 Carbon's questions", "only the grid to fit on": "Figures from the grid alone"}


def registered():
    """The fixed sentences of section 7 and the statements of sections 9 and 10, word for word."""
    t = REG.read_text(encoding="utf-8")
    s7, s10 = K.section(t, 7), K.section(t, 10)
    end = {r[0]: r[1] for r in K.rows(s7)}
    out = {k: end[n] for k, n in (("C", "CONFIRMED"), ("F", "FALSIFIED"), ("U", "UNDETERMINED"), ("N", "NO RESULT"))}
    out["T"] = out["U"]
    for n in ("CONFIRMED", "FALSIFIED", "UNDETERMINED"):
        out["second:" + n] = re.search(rf"\*Second test {n}:\* (.+)", s7).group(1).strip()
    out["CLIENT C"] = re.search(r"\*Confirmed:\* (.+?) \*Falsified", s7).group(1)
    out["CLIENT NO"] = re.search(r"\*Falsified or undetermined:\* (.+?) No ending", s7).group(1)
    out["NO MIX"] = re.search(r"(No ending supports .+)", s7).group(1).strip()
    for k, l in (("COI", "Conflict of interest."), ("INTERESTS", "Financial interests."), ("EARLY", "No early use."), ("AI", "Use of AI tools.")):
        out[k] = K.bold(s10, l)
    out["LOCK"] = K.locked_on(t)
    return out


def rule(x, up, down):
    return "CONFIRMED" if x["low"] > up else "FALSIFIED" if x["high"] < down else "UNDETERMINED"


class Result(K.Base):
    def __init__(self, folder, released=False):
        self.dir, self.val, self.prov = Path(folder).resolve(), {}, {}
        self.madeup = (self.dir / "MADE_UP").exists()
        if self.madeup == bool(released):
            K.stop("made-up results are read without --released, and real ones only with it, once the result may be read")
        self.v = v = json.loads((self.dir / FILES[0]).read_text(encoding="utf-8"))
        f = self.dir / FILES[1]
        self.table = list(csv.DictReader(f.open(encoding="utf-8", newline=""))) if f.exists() else []
        self.reg = registered()
        self.h = "N" if v.get("result") == "NO RESULT" else "T" if v["categories"] < FEWEST else v["H_Same_Price"][0]
        self.set("n_usable", v["usable_categories"], len(v["usable_categories"]), "usable_categories")
        self.set("first_call", v["first_call_utc"], K.day(v["first_call_utc"]) + " (UTC)", "first_call_utc")
        self.set("n_cat", v.get("categories"), v.get("categories", 0), "categories")
        if self.h == "N":
            if len(v["usable_categories"]) >= 14:
                K.stop("no result with 14 usable categories or more")
            return
        if self.h == "T":
            if {v["H_Same_Price"], v["H_Model_Adds"], v["H_Margin"]} != {"UNDETERMINED"}:
                K.stop("a label with too few categories")
            return
        self.check()
        self.main()
        self.beside()

    def check(self):
        v, c = self.v, self.v["cut_against"]
        a, k = c[SPLIT], c[SPLIT_ALL]
        first = "CONFIRMED" if a["low"] > BAR and k["low"] > 0 else "FALSIFIED" if a["high"] < BAR or k["high"] < 0 else "UNDETERMINED"
        if (first, rule(c[MODEL], 0, 0), rule(v["inside_margin"], COVER, COVER)) != (v["H_Same_Price"], v["H_Model_Adds"], v["H_Margin"]):
            K.stop("a label isn't the one that the rule gives for its figure")
        by = v["by_category"]
        if len(by) != v["categories"]:
            K.stop("the categories don't add up")
        for x, col in (("same_kind", "same_kind"), ("average", "brand_average"), ("category", "category_average"), ("model", "model")):
            if abs(sum(r[x] for r in by.values()) / len(by) - v["miss_points"][x]) > .06:
                K.stop("the table of categories doesn't give the misses")
            for cat, r in by.items():
                g = [[abs(float(t[col]) - float(t["seen"])) for t in self.table if t["category"] == cat and t["group"] == p] for p in PRICES]
                g = [sum(z) / len(z) for z in g if z]
                if not g or abs(sum(g) / len(g) - r[x]) > .16:
                    K.stop(f"{cat}: the table of brands doesn't give the miss")

    def share(self, k, x, bars, source):
        """a figure with its interval, in %"""
        self.set(k, x["value"], K.pts(x["value"], bars) + "%", source)
        self.set(k + "_ci", [x["low"], x["high"]], f"{K.pts(x['low'], bars)}% to {K.pts(x['high'], bars)}%", source)

    def main(self):
        v, c = self.v, self.v["cut_against"]
        for k in ("same_kind", "average", "category", "model"):
            self.set("miss_" + k, v["miss_points"][k], K.safe(v["miss_points"][k], 1), "miss_points")
            self.set("whole_" + k, v["miss_points"][k], K.safe(v["miss_points"][k]), "miss_points")
        self.share("cut", c[SPLIT], (0, 10), "cut_against"), self.share("cut_all", c[SPLIT_ALL], (0,), "cut_against")
        self.share("cut_model", c[MODEL], (0,), "cut_against"), self.share("cut_model_avg", c[MODEL_AVG], (0,), "cut_against")
        self.set("cut_more", c[SPLIT]["value"], K.pts(abs(c[SPLIT]["value"])) + "%", "cut_against, without its sign")
        self.share("inside", v["inside_margin"], (80,), "inside_margin")
        self.set("needed", v["needed_for_90_points"], K.safe(v["needed_for_90_points"], 0, (WIDE,)), "needed_for_90_points")
        self.set("half", v["median_half_width_points"], K.safe(v["median_half_width_points"]), "median_half_width_points")
        self.rough = v["needed_for_90_points"] > WIDE
        t = [r for r in self.table if r["group"] in PRICES]
        by = v["by_category"]
        self.set("n_better", None, sum(r["same_kind"] < r["average"] for r in by.values()), "by_category; " + ADDED["n_better"])
        self.set("n_brands", None, len({(r["category"], r["brand"]) for r in t}), "v147_brands.csv; " + ADDED["n_brands"])
        self.groups = {(r["category"], r["group"]): int(r["questions"]) for r in t}
        for k, p in (("low", "low_price"), ("more", "pay_more")):
            q = [n for (_, g), n in self.groups.items() if g == p]
            self.set("q_" + k, None, sum(q), "v147_brands.csv, questions"), self.set("c_" + k, None, len(q), "v147_brands.csv, categories")

    def beside(self):
        """The registered figures without a label, in the scorer's words and order of the table"""
        self.side = []
        for k, name in SIDE.items():
            s = self.v["beside"].get(k)
            m = (s or {}).get("miss_points") or {}
            x = (s or {}).get("cut_against", {}).get(SPLIT)
            self.side.append((name, s["categories"] if s else 0, *(K.safe(m[w], 1) if w in m else "none" for w in ("same_kind", "average", "model")), f"{K.pts(x['value'], (0,))} ({K.pts(x['low'], (0,))} to {K.pts(x['high'], (0,))})" if x else "not worked out"))
        n = self.v["beside"]["questions with no word on price"]
        self.neither = bool(n.get("miss_points"))
        if self.neither:
            self.set("none_same", n["miss_points"]["same_kind"], K.safe(n["miss_points"]["same_kind"], 1), "beside, no word on price"), self.set("none_average", n["miss_points"]["average"], K.safe(n["miss_points"]["average"], 1), "beside, no word on price")

    def categories(self):
        """[(name, low price questions, pay more questions, brands, misses of the four)]"""
        out = []
        for c, r in self.v["by_category"].items():
            n = len({t["brand"] for t in self.table if t["category"] == c and t["group"] in PRICES})
            out.append((K.CATEGORIES[c], *(str(self.groups.get((c, p), 0) or "none") for p in PRICES), str(n), *(K.safe(r[w], 1) for w in ("same_kind", "average", "category", "model"))))
        return sorted(out)
