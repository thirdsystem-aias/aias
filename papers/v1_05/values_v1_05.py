"""Every printed number of the v1.05 paper, report and site entry, read from the scorer's files. Written after the result.

Result(folder) reads v105_verdicts.json and v105_questions.csv, checks the word against the registered rule and the table of questions against the figures, and holds
.val (printed values) and .prov (source and full value). Nothing is scored again."""
import csv
import json
from pathlib import Path

import kit_v1_05 as K

STUDY = K.ROOT / "osf/v105"
REG = STUDY / "prereg/PRE_REGISTRATION_v1_05.md"
KINDS = {"everyday": "Everyday questions", "grid": "Fixed grid, a price in each", "grid, something different": "Grid, “not what everybody picks”", "money": "Money", "other": "Other", "unclear": "Unclear", "special": "Special need"}


def registered():
    t = REG.read_text(encoding="utf-8")
    s8, s13 = K.section(t, 8), K.section(t, 13)
    rows = {r[0]: r[1:] for r in K.rows(s8)}
    dot = lambda s: s if s.endswith(".") else s + "."      # noqa: E731
    w = "CAN'T TELL, may be the writer or the money"
    return {"DO": dot(rows[w][0]), "DO:report": dot(rows[w][1]), "NO SAY": K.bold(s8, "What no result can say."), "COI": K.bold(s13, "Conflict of interest."),
            "INTERESTS": K.bold(s13, "Financial interests."), "AI": K.bold(s13, "Use of AI tools."), "LOCK": K.locked_on(t)}


class Result(K.Base):
    def __init__(self, folder, released=False):
        self.dir, self.val, self.prov = Path(folder).resolve(), {}, {}
        self.madeup = (self.dir / "MADE_UP").exists()
        if self.madeup == bool(released):
            K.stop("real results are read only with --released")
        self.v = v = json.loads((self.dir / "v105_verdicts.json").read_text(encoding="utf-8"))
        self.q = list(csv.DictReader((self.dir / "v105_questions.csv").open(encoding="utf-8", newline="")))
        self.kinds = list(csv.DictReader((STUDY / "prereg/kinds_v1_05.csv").open(encoding="utf-8", newline="")))
        self.reg, self.b, self.h = registered(), v["beside"], "U"
        if v["word"] != "CAN'T TELL" or not v["may_be_the_writer"]:
            K.stop("these texts are for the ending CAN'T TELL, may be the writer or the money")
        self.check()
        self.figures()

    def mean(self, c, kinds):
        x = [float(r["places_kept"]) for r in self.q if r["category"] == c and r["kind"] in kinds and r["places_kept"]]
        return (sum(x) / len(x) if x else None), len(x)

    def check(self):
        """The registered rule, and the table of questions against every figure that the texts print from it"""
        v, s = self.v, self.v["same_writers"]
        yes = v["low"] > 1 and s["categories"] >= 8 and s["low"] > 0 and s["mean"] >= v["door"] / 2
        if yes or not v["low"] > 1 or v["categories"] < 8:
            K.stop("the word isn't the one that the rule gives")
        self.rows, gaps = [], []
        for c, name in K.CATEGORIES.items():
            e, sp, (pl, n) = self.mean(c, ("everyday",))[0], self.mean(c, ("special",))[0], self.mean(c, ("money", "other"))
            if abs(e - sp - v["by_category"][c]) > 2e-4:
                K.stop(c + ": the table of questions doesn't give the door")
            gap = pl - sp if n >= 3 else None
            gaps += [gap] if gap is not None else []
            self.rows.append((name, e, sp, e - sp, gap))
        mean = lambda i: sum(r[i] for r in self.rows) / 16      # noqa: E731
        k = self.b["places_kept_by_kind"]
        if abs(mean(3) - v["door"]) > 2e-4 or abs(mean(1) - k["everyday"]["mean"]) > 2e-4 or abs(mean(2) - k["special"]["mean"]) > 2e-4 or len(gaps) != s["categories"] or abs(sum(gaps) / len(gaps) - s["mean"]) > 2e-4:
            K.stop("the table of questions doesn't give the main figures")
        self.rows.sort()

    def ci(self, k, x, bars=(), source="", n=1):
        lo, hi, m = (x.get(z) for z in ("low", "high", "mean"))
        m = x["door"] if m is None else m
        self.set(k, m, K.safe(m, n, bars), source), self.set(k + "_ci", [lo, hi], f"{K.safe(lo, n, bars)} to {K.safe(hi, n, bars)}", source)

    def figures(self):
        v, b = self.v, self.b
        self.ci("door", v, (1,), "door"), self.ci("same", v["same_writers"], (0,), "same_writers")
        self.set("n_same", v["same_writers"]["categories"], v["same_writers"]["categories"], "same_writers.categories"), self.set("n_cat", v["categories"], v["categories"], "categories")
        self.set("half", v["door"] / 2, K.safe(v["door"] / 2, 1), "half of door")
        for k, w in (("everyday", "everyday"), ("special", "special"), ("money", "money"), ("other", "other")):
            self.ci(k, b["places_kept_by_kind"][w], (), "beside.places_kept_by_kind")
            self.set("q_" + k, None, sum(r["kind"] == w for r in self.kinds), "kinds_v1_05.csv")
        self.set("q_plain", None, sum(r["kind"] in ("money", "other") for r in self.kinds), "kinds_v1_05.csv, money and other")
        for k, w in (("new", "never_in_everyday"), ("twin", "same_question"), ("else", "other_questions")):
            x = b["names_outside_the_usual_five"][w]
            self.set(k, x["mean"], K.pts(x["mean"]) + "%", "beside.names_outside_the_usual_five"), self.set(k + "_ci", [x["low"], x["high"]], f"{K.pts(x['low'])}% to {K.pts(x['high'])}%", "beside.names_outside_the_usual_five")
        by = v["by_category"]
        for k, c in (("top", max(by, key=by.get)), ("bottom", min(by, key=by.get))):
            self.set(k, c, K.CATEGORIES[c].lower(), "by_category"), self.set(k + "_d", by[c], K.safe(by[c], 1), "by_category")
        self.set("n_over", b["categories_with_a_door_of_one_place_or_more"], b["categories_with_a_door_of_one_place_or_more"], "beside")
        self.ci("by_openai", b["door_with_special_needs_by_openai"], (1,), "beside"), self.ci("by_google", b["door_with_special_needs_by_google"], (1,), "beside")
        self.set("n_openai", None, b["door_with_special_needs_by_openai"]["categories"], "beside")
        for k in ("special", "none"):
            x = b["unclear_counted_as_" + k]
            self.ci("unclear_" + k, x, (1,), "beside.unclear_counted_as_" + k)
            if x["word"] != "CAN'T TELL":
                K.stop("the word changes with the unclear questions")
        if b["word_without_one_category"]:
            K.stop("the word hangs on one category")

    def categories(self):
        f = lambda x: "none" if x is None else K.safe(x, 1)      # noqa: E731
        return [(n, f(e), f(s), f(d), f(g)) for n, e, s, d, g in self.rows]

    def by_kind(self):
        """[(kind, questions, categories, places kept, interval)]"""
        n = lambda k: sum(r["kind"] == k for r in self.q)      # noqa: E731
        k = self.b["places_kept_by_kind"]
        return [(name, n(w), k[w]["categories"], K.safe(k[w]["mean"], 1), f"{K.safe(k[w]['low'], 1)} to {K.safe(k[w]['high'], 1)}") for w, name in KINDS.items()]

    def by_ai(self):
        return [(K.MODELS[m], K.safe(x["mean"], 1), f"{K.safe(x['low'], 1)} to {K.safe(x['high'], 1)}") for m, x in self.b["door_in_each_ai"].items()]
