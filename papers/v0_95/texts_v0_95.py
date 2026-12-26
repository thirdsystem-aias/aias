#!/usr/bin/env python3
"""texts_v0_95.py -- the words of v0.95 (how closely does AI naming follow a brand's size?) for every place where zero can lie, written on December 25, 2026, before any
average was worked out. The study is a summary under a rule fixed beforehand and gives no verdict. The four sentences and the advice beside them are read from section 5 of
the registration. Figures come from the scorer's files: v95_verdicts.json, sets_v0_95.csv and, once the correction of v0.26 is public, recognition_repeat_v0_95.json.
Usage: see texts_kit.py. The paper's frame is v0_95_paper_template.md."""
import csv
import sys

sys.dont_write_bytecode = True
import texts_kit as T  # noqa: E402

NN, CODE = "95", "TS-BR-v0.95-r2"
PAPER, PAPER_SUB = "How Closely Does AI Naming Follow a Brand's Size?", "A Summary of Six of Our Own Studies, Without a Verdict"
KICKER, KICKER_2 = "BRIEF · BRAND SIZE IN AI ANSWERS", "WHAT WE PUT TOGETHER AND WHAT IT MEANS"
SUBJECT = "Brief: how closely the share of AI answers that name a brand follows its sales, over six studies (AIAS v0.95)."
STUDY = T.ROOT / "osf/v95"
ABOUT = {"v0.26": "Amazon ranks", "v0.40": "airlines and banks", "v0.44": "insurance, grocery, pharmacies", "v0.67": "cars and fast food", "v0.72": "spirits in Iowa", "v0.73": "public companies"}
ONE_OUT = ("without v0.26 (Amazon ranks)", "without v0.40", "without v0.44", "without v0.67", "without v0.72", "without v0.73")
f2 = lambda x: T.safe(x, 2, (0,))      # noqa: E731
to = lambda a, b: f"{f2(a)} to {f2(b)}"      # noqa: E731
md = lambda rows: "\n".join("| " + " | ".join(r) + " |" for r in rows)      # noqa: E731


def side(xs, lo, hi):
    return "ABOVE ZERO" if min(x[lo] for x in xs) > 0 else "BELOW ZERO" if max(x[hi] for x in xs) < 0 else "ZERO IS INSIDE"


def readings(x):
    p = (x["sets_alone"], x["sets_in_studies"])
    return ("NOT READ", "NOT READ") if p[0]["sets"] < 10 or p[1]["studies"] < 5 else (side(p, "low", "high"), side(p, "next_low", "next_high"))


def row(average, nxt):
    """Which line of the registered table fits. None if only the figures are printed."""
    return None if average in (None, "NOT READ") else 2 if average == "ZERO IS INSIDE" else 3 if average == "BELOW ZERO" else 0 if nxt == "ABOVE ZERO" else 1


class Result(T.Base):
    def __init__(self, folder, released=False):
        super().__init__(folder, released)
        self.reg = (STUDY / "prereg/PRE_REGISTRATION_v0_95.md").read_text(encoding="utf-8")
        t = [x.strip("| ").split(" | ") for x in T.section(self.reg, "5. The test").splitlines() if x.startswith(("| above zero", "| zero is", "| below"))]
        self.lines = [r[2].strip('"') for r in t]
        self.advice = [r[3].rstrip(".") + "." for r in t]
        if len(t) != 4 or not self.advice[3].startswith("The same, and "):
            T.stop("the registered table isn't the one that these texts were written for")
        self.advice[3] = self.advice[2] + " " + T.cap(self.advice[3][len("The same, and "):])
        self.limit = T.re.search(r"^9\. (A correlation over brands .+)$", self.reg, T.re.M).group(1)
        v = self.v = self.json("v95_verdicts.json")
        if v["verdict"] is not None:
            T.stop("this study has no verdict")
        r = v["result"]
        for x in [r, *(v["repeats"][k] for k in ONE_OUT)]:
            if readings(x) != (x["average_reading"], x["next_reading"]):
                T.stop("a reading isn't the one that the rule gives for its figures")
        with (self.dir / "sets_v0_95.csv").open(encoding="utf-8", newline="") as fh:
            self.S = {x["set"]: x for x in csv.DictReader(fh)}
        self.main = [k for k, x in self.S.items() if x["part"] == "main" and x["counts"] == "True"]
        if len(self.main) != r["sets_alone"]["sets"]:
            T.stop("the table of sets doesn't hold the sets of the result")
        self.k = row(r["average_reading"], r["next_reading"])
        self.other = [] if self.k is None else [(k, row(v["repeats"][k]["average_reading"], v["repeats"][k]["next_reading"]), v["repeats"][k]["sets_in_studies"]) for k in ONE_OUT]
        self.other = [x for x in self.other if x[1] is not None and x[1] != self.k]
        self.rec = self.json("recognition_repeat_v0_95.json", False)
        self.ending = ("ONLY FIGURES" if self.k is None else ("AVERAGE AND RANGE ABOVE ZERO", "AVERAGE ABOVE ZERO", "ZERO IS INSIDE", "AVERAGE BELOW ZERO")[self.k]) + (f" | another sentence without {len(self.other)} studies" if self.other else "") + (" | recognition " + ("same" if self.rec["same_sentence"] else "other") if self.rec else "")
        self.values()

    def values(self):
        v = self.v
        n, a = v["result"]["sets_in_studies"], v["result"]["sets_alone"]
        for k, x, src in (("avg", n, "sets_in_studies"), ("alone", a, "sets_alone")):
            self.set(k, x["average"], f2(x["average"]), src), self.set(k + "_ci", [x["low"], x["high"]], to(x["low"], x["high"]), src)
        self.set("nlow", n["next_low"], f2(n["next_low"]), "sets_in_studies.next_low"), self.set("nhigh", n["next_high"], f2(n["next_high"]), "sets_in_studies.next_high")
        self.set("alone_next", None, to(a["next_low"], a["next_high"]), "sets_alone.next")
        self.set("sets", a["sets"], a["sets"], "sets"), self.set("studies", n["studies"], n["studies"], "studies")
        self.set("brands", None, sum(int(self.S[s]["brands"]) for s in self.main), "sets_v0_95.csv, brands")
        o, w = v["one_set_out"], v["other_choices"]
        self.set("out_lo", o["lowest"], f2(o["lowest"]), "one_set_out"), self.set("out_hi", o["highest"], f2(o["highest"]), "one_set_out"), self.set("out_lo_set", None, o["without"], "one_set_out"), self.set("out_hi_set", None, o["without_"], "one_set_out")
        self.set("ways", w["ways"], w["ways"], "other_choices"), self.set("ways_avg", w["average"], to(*w["average"]), "other_choices"), self.set("ways_n", w["readings"], len(w["readings"]), "other_choices, readings")
        rho = {s: float(self.S[s]["rho"]) for s in self.main}
        hi, lo = max(rho, key=rho.get), min(rho, key=rho.get)
        for k, s in (("hi", hi), ("lo", lo)):
            self.set(k, rho[s], f2(rho[s]), "sets_v0_95.csv"), self.set(k + "_set", s, s, "sets_v0_95.csv")
        self.set("pha", None, f2(rho["pharmacies"]) if "pharmacies" in rho else "none", "sets_v0_95.csv"), self.set("v26", None, f2(v["by_study"]["v0.26"]["average"]) if "average" in v["by_study"].get("v0.26", {}) else "none", "by_study, v0.26")
        self.neg = sum(x < 0 for x in rho.values())
        self.set("neg", self.neg, self.neg, "sets under zero")
        m = v["unseen_sets_at_zero_to_halve_the_average"]
        self.set("unseen", m, "300 or more" if m >= 300 else m, "unseen_sets_at_zero_to_halve_the_average")
        q = v["v0.67_against_the_others"]
        self.set("last_range", q["range"], to(*q["range"]), "v0.67_against_the_others")
        self.inside = [q["range"][0] <= q[s] <= q["range"][1] for s in ("car makes", "fast food")]
        self.set("cars", q["car makes"], f2(q["car makes"]), "v0.67"), self.set("food", q["fast food"], f2(q["fast food"]), "v0.67")
        c = v["ceiling"]
        self.set("ceiling", c["assumed"], f2(c["assumed"]), "ceiling"), self.set("of_ceiling", c["average_over_it"], T.safe(100 * c["average_over_it"]) + "%", "ceiling")
        xs = list(c["over_other_ceilings"].values())
        self.set("of_ceilings", xs, f"{T.safe(100 * min(xs))}% to {T.safe(100 * max(xs))}%", "ceiling"), self.set("ties", c["average_most_the_ties_allow"], f2(c["average_most_the_ties_allow"]), "ceiling")
        if self.rec:
            x = self.rec["sets_in_studies"]
            self.set("rec", x["average"], f2(x["average"]), "recognition repeat"), self.set("rec_ci", None, to(x["low"], x["high"]), "recognition repeat"), self.set("rec_next", None, to(x["next_low"], x["next_high"]), "recognition repeat")

    def sentence(self, k, x):
        return self.lines[k].replace("[low]", f2(x["next_low"])).replace("[high]", f2(x["next_high"]))

    def says(self):
        return "With so few sets or studies we print the figures alone." if self.k is None else self.sentence(self.k, self.v["result"]["sets_in_studies"])


# ---------------------------------------------------------------- shared words
FIGURES = "The average is {{avg}}, and it could be {{avg_ci}}. For a category we haven't looked at, the range is {{nlow}} to {{nhigh}}, and it should hold about nine new categories in ten."
LATER = "One repeat is still to come: v0.26 with recognition in place of naming, once a correction of that study is public (planned for January 2027)."
V26 = "v0.26 tested whether AI recognizes a brand, and its published figure was about zero. We used how often AI names the brand, as registered, and that may raise the average. "      # after the sum (log, Entry 4)
INTERESTS = T.INTERESTS.format("this study", "A company of the group sells headphones, one of the 21 sets of brands. The group has also invested in or works with makers of the AI models measured here. ", "Third System sells brand diagnostics. A close link with size could help sell them, and so could a loose one.")
AI_MORE = "Another session of the same model wrote this paper, the report and the site text for every place where zero can lie, before the average was worked out, and a program put in the figures and chose the sentences."


def other(res):
    """Registered: if another sentence fits without one study, it's said in the same paragraph as the result."""
    if not res.other:
        return ""
    by = {}
    for k, r, x in res.other:
        by.setdefault(res.sentence(r, x) if r == 0 else res.lines[r], []).append(k.replace("without ", "").replace(" (Amazon ranks)", ""))
    return "The sentence hangs on single studies. " + " ".join(f"Without {T.words(ks, 'or')} it would be: \"{s}\"" for s, ks in by.items())


def without(res):
    """The studies without which another sentence would fit, by number."""
    return T.words([k.replace("without ", "").replace(" (Amazon ranks)", "") for k, _, _ in res.other], "or")


def later(res):
    if not res.rec:
        return LATER
    return "With recognition in place of naming for v0.26, the average is {{rec}} ({{rec_ci}}), and the range for a new category is {{rec_next}}. " + ("The same sentence fits." if res.rec["same_sentence"] else "Another sentence fits then" + (": \"" + res.sentence(row(res.rec["average_reading"], res.rec["next_reading"]), res.rec["sets_in_studies"]) + "\"" if row(res.rec["average_reading"], res.rec["next_reading"]) is not None else "."))


# ---------------------------------------------------------------- the paper
D1 = ["The average and the range for a new category both lie above zero, by both ways of pooling. A brand manager can expect size to count, and the brands that are named more or less than their size are the ones to look at.",
      "The average lies above zero, and in at least one way of pooling the range for a new category includes zero. What holds on average need not hold in the category of a reader, who should measure it before planning on it.",
      "Zero lies inside the interval of the average in at least one way of pooling. Put together, the studies give no ground for using size as a guide to AI answers. That is no evidence that size plays no part.",
      "The average lies below zero, by both ways of pooling. That runs against most of the single studies we had read, so a fault of ours is the first thing to look for."]


def name(k):
    return T.cap(k.replace("without v0.26 (Amazon ranks)", "without v0.26"))


def slopes(res):
    out = []
    for k, x in (*res.v["explain"].items(), ("one over the root of the brands less three (small sets)", res.v["small_sets"])):
        out.append((T.cap(k), "none" if x is None else f2(x["difference_in_z"]), "none" if x is None else to(x["low"], x["high"])))
    return out


def blocks(res):
    v = res.v
    which = lambda x: {None: "figures only", 0: "average and range above zero", 1: "average above zero", 2: "zero is inside", 3: "average below zero"}[row(x["average_reading"], x["next_reading"])]      # noqa: E731
    rep = [("**All sets**", v["result"])] + [(name(k), x) for k, x in v["repeats"].items()]
    R = [(k, f2(x["sets_in_studies"]["average"]), to(x["sets_in_studies"]["low"], x["sets_in_studies"]["high"]), to(x["sets_in_studies"]["next_low"], x["sets_in_studies"]["next_high"]), which(x)) if x["sets_in_studies"] else (k, "none", "", "", "figures only") for k, x in rep]
    B = []
    for g, x in v["by_study"].items():
        B.append((f"{g}, {ABOUT[g]}", *((T.words(f"{s} {f2(r)}" for s, r in x["rho"].items()), "", "") if "rho" in x else (f2(x["average"]), to(x["low"], x["high"]), str(x["sets"])))))
    sets = sorted(res.main, key=lambda s: (res.S[s]["study"], -float(res.S[s]["rho"])))
    return {"says": res.says(), "other": other(res), "later": later(res), "a_other": f"Without {without(res)} another sentence of the registration would fit." if res.other else "", "SETS": md([(T.cap(s), res.S[s]["study"], res.S[s]["brands"], res.S[s]["ever_named"], res.S[s]["measure"], f2(float(res.S[s]["rho"]))) for s in sets]), "REPEATS": md(R), "STUDIES": md(B), "SLOPES": md(slopes(res)),
            "neg": "In {{neg}} of the {{sets}} sets the figure is below zero, so smaller brands are named more there." if res.neg > 1 else "In one set the figure is below zero, so smaller brands are named more there." if res.neg else "No set has a figure below zero.",
            "last": "Both of its sets lie inside" if all(res.inside) else "Neither of its sets lies inside" if not any(res.inside) else ("Its car makes lie inside, and its fast-food chains outside" if res.inside[0] else "Its fast-food chains lie inside, and its car makes outside"),
            "choices": "The same reading fits in all of them." if res.val["ways_n"] == "1" else "More than one reading comes up among them.", "d1": "With so few sets or studies only the figures are printed." if res.k is None else D1[res.k], "limit": res.limit,
            "GROUP": T.group_text(res.reg, "9. One of a group"), "DECLARATIONS": T.declarations(res.reg, "11. Declarations", AI_MORE), "REFERENCES": T.re.sub(r"(https://\S+)", r"<\1>", "\n\n".join(x for x in T.section(res.reg, "12. References").split("**Change log.**")[0].strip().splitlines() if x))}


# ---------------------------------------------------------------- the report
def report(res):
    says = res.says()
    found = [f"**{says}** " + FIGURES + (" " + other(res) if res.other else ""),
             "**How to read it.** 1 means that AI names the brands of a category in the order of their sales. 0 means no link, and below zero the smaller brands are named more.",
             "**Categories differ.** The closest link is in {{hi_set}} ({{hi}}). At the other end stands {{lo_set}} ({{lo}}). " + ("The figure is below zero in {{neg}} of the {{sets}} sets." if res.neg > 1 else "The figure is below zero in one of the {{sets}} sets." if res.neg else "No set is below zero."),
             "**Leave one set out** and the average runs from {{out_lo}} (without {{out_lo_set}}) to {{out_hi}} (without {{out_hi_set}}).",
             "**One study with another measure.** " + V26 + LATER.replace("One repeat is still to come", "One repeat of this sum is still to come") if not res.rec else "**With recognition.** " + later(res)]
    do = ["\u2022 **" + res.advice[res.k] + "**"] if res.k is not None else ["\u2022 **Don't plan on this summary.** With so few sets or studies it gives figures and no reading."]
    limits = ["\u2022 **Why.** Big brands are also better known and written about more. An AI that knew only how famous brands are would give a high figure, and none of the six studies measured fame.", f"\u2022 {res.limit}",
              "\u2022 This isn't a test. We'd read most of the published figures before we wrote the rule. What we fixed beforehand is how to put them together, so that nobody can pick the rule by its result.",
              "\u2022 All six studies are our own, with one way of asking and mostly the same three AI makers.", "\u2022 Size is measured in eight ways, from miles flown to liters sold in one state."]
    half = sorted(res.main, key=lambda s: (-float(res.S[s]["rho"]), s))
    rows = [(T.cap(s), res.S[s]["study"], f"{res.S[s]['ever_named']} of {res.S[s]['brands']}", f2(float(res.S[s]["rho"]))) for s in half]
    n = (len(rows) + 1) // 2
    head, w = ("Set of brands", "Study", "Ever named", "Link"), (.44, .16, .24, .16)
    return {"title": "How closely does AI naming follow a brand's size?",
            "stand": "Does AI simply name the big brands? Six of our studies set AI answers beside sales, and each speaks for its own categories. We put their {{sets}} sets of brands together under one rule.[1] It's a summary of studies we already knew, and it gives no verdict.[2]",
            "numbers": [("{{avg}}", "Average link between naming and size, from \u22121 to 1", "It could be {{avg_ci}}"), ("{{nlow}}", "Low end of the range for a new category", "It should hold about nine new categories in ten"), ("{{nhigh}}", "High end of the range for a new category", "The same range")],
            "sections": [("What came out", found), ("What to do", do), ("What it can't show", limits)], "splits": (1, 2), "chart": True, "table_title": "Every set of brands",
            "lead": "**The link in each category, from the closest to the loosest.** 1 means that AI names brands in the order of their size. <i>Ever named</i> is how many of the brands came up in any answer. One set is a small sample, and luck moves its figure, so a high or a low place here is no result for that category.".replace("<i>", "").replace("</i>", ""),
            "tables": [(head, rows[:n], w), (head, rows[n:], w)],
            "notes": ["{{brands}} entries from v0.26, v0.40, v0.44, v0.67, v0.72 and v0.73, May to December 2026. The link is a rank correlation within a category. The average and its range take into account that studies and categories differ.",
                      "One of twelve studies that make no new AI calls. The register lists all twelve: https://osf.io/ec6wh, folder registers/free_studies_2026-12-25. The rules are at github.com/thirdsystem-aias/aias, tag v0.95-prereg-r1. We wrote this text for every possible result before the sum was done, and a program filled in the numbers. What was added later is in the study's log, Entry 4."],
            "disc": {"conflicts_of_interest": INTERESTS, "held_out_brands": "Rum and Canadian whisky are out because AI named only two and three of their brands. Two studies of ours whose publication is held aren't used. The registration lists what we looked at and why it's in or out.",
                     "ai_use": "Anthropic's Claude (Claude Opus 5.6) wrote the rule, the code and this brief. Claude models gave part of the answers in all six studies. " + T.AUTHOR_LINE, "independence": "Self-funded. Third System is independent of the School of Visual Arts."}}


# ---------------------------------------------------------------- the chart
def chart(res):
    r = res.v["result"]["sets_in_studies"]
    rows = []
    for g in ABOUT:
        xs = [float(res.S[s]["rho"]) for s in res.main if res.S[s]["study"] == g]
        if xs:
            rows.append({"name": f"{T.cap(ABOUT[g])} ({g})", "dots": xs, "text": f"{len(xs)} sets, {to(min(xs), max(xs))}"})
    rows += [{"name": "Average", "at": r["average"], "interval": [r["low"], r["high"]], "bold": True, "text": f"{f2(r['average'])} ({to(r['low'], r['high'])})"}, {"name": "Range for a new category", "interval": [r["next_low"], r["next_high"]], "text": to(r["next_low"], r["next_high"])}]
    lo = min([-.4, r["next_low"] - .05] + [min(x["dots"]) - .05 for x in rows if x.get("dots")])
    return {"title": "How closely AI naming follows a brand's size", "sub": "Rank correlation of naming with size, by study, with the average and the range for a new category", "note": "Each dot is one set of brands. A summary without a verdict.", "question": "How closely does AI naming follow a brand's size?",
            "rows": rows, "span": (max(-1, lo), 1), "lines": [(0, "no link")], "ticks": [x for x in (-1, -.5, 0, .5, 1) if x >= max(-1, lo)], "tick": lambda x: T.safe(x, 1) if x % 1 else T.safe(x), "file": "v95_verdicts.json, sets_v0_95.csv", "report_height": 2.7}


# ---------------------------------------------------------------- the site
def site(res):
    r = res.v["result"]["sets_in_studies"]
    short = ("Does AI simply name the big brands? Six of our studies set AI answers beside sales, and their figures differ a lot by category. Anybody could pick the one that suits the story, so we put {{sets}} sets of brands together under one rule. "
             + res.says() + " The average link is {{avg}} ({{avg_ci}}), where 1 is the order of sales and 0 is none, and the range for a category we haven't looked at is {{nlow}} to {{nhigh}}, which should hold about nine new categories in ten. " + (res.advice[res.k] + " " if res.k is not None else "") + (f"Without {without(res)} another of our fixed sentences would fit. " if res.other else "")
             + "This is a summary of studies we'd read, it gives no verdict, and it can't say why: " + ("big brands are also more famous, and fame alone would give such a link. " if res.k in (0, 1) else "none of the six studies measured how famous a brand is. ") + "It's one of twelve studies that use answers we already had.")
    more = " ".join(x for x in (other(res), V26.strip(), later(res), "Leaving out one set moves the average between {{out_lo}} and {{out_hi}}.", res.limit, f"This is one of twelve studies that make no new calls. The register lists them all: {T.REGISTER}.") if x)
    return {"title": "How closely does AI naming follow a brand's size?", "topic": "The link between AI naming and brand size, put together from six of our studies", "found": "Six studies put together: the link of AI naming with brand size averages {{avg}}. The range for a new category is {{nlow}} to {{nhigh}}. No verdict.",
            "ind": ["Airlines", "Banks", "Cars", "Fast food", "Car insurance", "Grocery", "Pharmacies", "Clothing and department stores", "Spirits", "Skincare", "Cosmetics", "Headphones", "Kitchen knives"], "short": short, "table_title": "One summary", "columns": ["Figure", "Result"],
            "caption": "Six of our own studies, May to December 2026. The link is a rank correlation within a category: 1 is the order of size, 0 is no link.",
            "intro": "The data were public, and we'd read most of the published figures. The rule for putting them together was public before the sum was done, and so was the reason for giving no verdict. The text for every possible result was written before it too.",
            "rows": [{"id": "1", "name": "The average link between AI naming and brand size.", "role": "Summary", "value": "{{avg}} (95% interval {{avg_ci}}); a new category {{nlow}} to {{nhigh}}", "bar": "There's no bar and no verdict.", "verdict": "NO VERDICT", "ask": "How closely does the share of AI answers that name a brand follow its sales?", "note": ""}], "more": more}


if __name__ == "__main__":
    T.run(sys.modules["__main__"])
