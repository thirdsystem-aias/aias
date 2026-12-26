#!/usr/bin/env python3
"""texts_v0_96.py -- the words of v0.96 (how good are our own predictions?) for every ending, written on December 25, 2026, before any hit was counted.
Figures come from the scorer's files: past_v0_96.json (the main count), and once they exist past_january_v0_96.json (the count with January's corrections) and
next_v0_96.json (the 24 forecasts). The label is checked against its figure by the registered rule. The sentences of section 6 of the registration are read from it.
Usage: see texts_kit.py. The paper's frame is v0_96_paper_template.md."""
import csv
import sys

sys.dont_write_bytecode = True
import texts_kit as T  # noqa: E402

NN, CODE = "96", "TS-BR-v0.96-r2"
PAPER, PAPER_SUB = "How Good Are Our Own Predictions?", "First Part: a Count of 78 Written Expectations\\\\ (the 24 Forecasts Are Not Scored Yet)"
KICKER, KICKER_2 = "BRIEF · OUR OWN FORECASTS", "WHAT WE COUNTED AND WHAT IT MEANS"
SUBJECT = "Brief: did the expectations written in our registrations do better than always saying yes (AIAS v0.96)."
STUDY = T.ROOT / "osf/v96"
BAR = .10
PLAIN = {("v0.80", "H_NumberOne"): "The number one stays when somebody else writes the questions", ("v0.80", "H_One"): "The three AIs share a number one", ("v0.81", "H_Further"): "DeepSeek is further from three US models than they are from each other",
         ("v0.79", "H_Adds"): "Being known tells something that searches don't", ("v0.79", "H_Closer"): "Which goes closer with naming: being known or searches", ("v0.79", "H_Cheap"): "Dearer brands are named more, at equal fame",
         ("v0.79", "H_Liked"): "Better liked brands are named more, at equal fame", ("v0.79", "H_Old"): "Older brands are named more, at equal fame", ("v0.79", "H_Searched"): "More searched brands are named more, at equal fame",
         ("v0.79", "H_Known"): "Better known brands are named more", ("v0.85", "H_Idea_Leads_To_Brand"): "The idea of a brand's line brings up the brand", ("v0.86", "H_Hand_Back"): "AIs hold back when a purchase is personal",
         ("v0.89", "main question, three in four"): "A satisfied customer is told to stay in three of four answers", ("v0.89", "second question, fame"): "Customers of well-known brands are told to stay more", ("v0.90", "H_Light_Buyer"): "New or rare buyers hear the best known brands more",
         ("v0.90", "H_Known"): "The same, by how well people know the brand"}
KINDS = {"INSTRUMENT": "Our own measure", "THEORY": "Why or which brands", "SIZE": "How much or how many"}
SURE = {"ONE": "One label", "TWO": "Two labels", "CHANCE": "A label with a number"}
RESULT = {"YES": "Confirmed", "BETWEEN": "In between", "NO": "Falsified", "CAN'T TELL": "Can't tell"}
NAMES = {"CONFIRMED": "confirmed", "FALSIFIED": "falsified", "UNDETERMINED": "undetermined"}
low1 = lambda s: s[:1].lower() + s[1:]      # noqa: E731


def label_past(d, tests, studies):
    return "UNDETERMINED" if tests < 40 or studies < 15 else "CONFIRMED" if d[1] > 0 else "FALSIFIED" if d[2] < BAR else "UNDETERMINED"


def label_next(g, tests, studies):
    return "UNDETERMINED" if tests < 8 or studies < 5 else "CONFIRMED" if g[1] > 0 else "FALSIFIED" if g[2] < 0 else "UNDETERMINED"


class Result(T.Base):
    def __init__(self, folder, released=False):
        super().__init__(folder, released)
        self.reg = (STUDY / "prereg/PRE_REGISTRATION_v0_96.md").read_text(encoding="utf-8")
        rows = [x.strip("| ").split(" | ") for x in T.section(self.reg, "6. What each result").splitlines() if x.startswith("| `H_")]
        self.fixed = {(a.split("`")[1], a.split()[-1].upper()): b for a, b in rows}
        assert len(self.fixed) == 6
        self.limit = next(x for x in T.section(self.reg, "6. What each result").splitlines() if x.startswith("Whatever comes out: "))[len("Whatever comes out: "):]
        self.other_way = T.re.search(r"Beating \"yes\" would show that we know our own tests\. It wouldn't show that the theory is right\.", self.reg).group(0)
        p = self.p = self.json("past_v0_96.json")
        m = p["H_Beats_Yes"]
        if label_past(m["difference"], m["tests"], m["studies"]) != m["label"]:
            T.stop("the label isn't the one that the rule gives for its figure")
        if abs(m["forecast_right"][0] - m["yes_right"][0] - m["difference"][0]) > 1e-6:
            T.stop("the lead isn't the difference of the two shares")
        self.h = m["label"][0]
        self.small = self.h == "C" and m["difference"][2] < BAR
        self.below = self.h == "F" and m["difference"][2] < 0
        self.lead("lead", m["difference"], "H_Beats_Yes")
        self.set("right", m["forecast_right"], T.safe(100 * m["forecast_right"][0]) + "%", "H_Beats_Yes.forecast_right")
        self.set("yes", m["yes_right"], T.safe(100 * m["yes_right"][0]) + "%", "H_Beats_Yes.yes_right")
        self.set("tests", m["tests"], m["tests"], "H_Beats_Yes.tests"), self.set("studies", m["studies"], m["studies"], "H_Beats_Yes.studies")
        self.set("label", m["label"], NAMES[m["label"]], "H_Beats_Yes.label")
        b = p["beside"]
        for k, name in (("a", "the first reading alone"), ("b", "the second reading alone")):
            if label_past(b[name]["difference"], b[name]["tests"], b[name]["studies"]) != b[name]["label"]:
                T.stop("a reading's label isn't the one that the rule gives")
            self.lead("lead_" + k, b[name]["difference"], name), self.set("label_" + k, b[name]["label"], NAMES[b[name]["label"]], name)
        self.other = [(k, n) for k, n in (("a", "first"), ("b", "second")) if b[{"a": "the first reading alone", "b": "the second reading alone"}[k]]["label"] != m["label"]]
        self.lead("new", b["new answers only"]["difference"], "new answers only"), self.lead("thirty", b["forecasts that aren't a plain yes"], "forecasts that aren't a plain yes")
        self.set("near", b["right or one step off"], T.safe(100 * b["right or one step off"][0]) + "%", "right or one step off")
        self.january(), self.nxt()
        self.ending = m["label"] + (" small" if self.small else " below" if self.below else "") + (" other reading" if self.other else "") + " | next " + (self.n["H_Next"]["label"] if self.n else "open") + (" | january" if self.j else "")

    def lead(self, key, d, source):
        f = lambda x: T.safe(100 * x, 0, (0, 10))      # noqa: E731
        ok = d[1] == d[1]
        self.set(key, d[0], f(d[0]), source), self.set(key + "_ci", d[1:], f"{f(d[1])} to {f(d[2])}" if ok else "no interval, one study only", source)

    def january(self):
        self.j = self.json("past_january_v0_96.json", False)
        if self.j:
            m = self.j["H_Beats_Yes"]
            self.lead("jan", m["difference"], "past_january, H_Beats_Yes"), self.set("jan_label", m["label"], NAMES[m["label"]], "past_january, H_Beats_Yes")

    def nxt(self):
        self.n = self.json("next_v0_96.json", False)
        rows = list(csv.DictReader((STUDY / "prereg/forecasts_v0_96.csv").open(encoding="utf-8")))
        self.F = {}
        for r in rows:
            x = self.F.setdefault((r["study"], r["test"]), {"counts": r["counts"] == "test", "chances": [], "figure": r["figure_80_percent_range"], "came": None})
            x["chances"].append((r["label"].capitalize(), int(float(r["chance"]))))
        if len(self.F) != 24 or sum(x["counts"] for x in self.F.values()) != 16:
            T.stop("there should be 24 forecasts, 16 of them on tests")
        if not self.n:
            if not self.madeup:
                for k, x in SINCE.items():
                    self.F[k]["came"] = x
            return
        m = self.n["H_Next"]
        if label_next(m["gain"], m["tests"], m["studies"]) != m["label"]:
            T.stop("the label of the forecasts isn't the one that the rule gives")
        for k, x in self.n["beside"].items():
            s, test = k.split(" ", 1)
            self.F[(s, test)]["came"] = x["came"].capitalize()
        f = lambda x: T.safe(x, 2, (0,))      # noqa: E731
        for k, x in (("gain", m["gain"]), ("gain_yes", self.n["gain over always yes"]), ("gain_even", self.n["gain over equal chances"]), ("gain_two", self.n["second set, no label"]["H_Next"]["gain"]), ("duel", self.n["first set less second set"])):
            self.set(k, x[0], f(x[0]), "next: " + k), self.set(k + "_ci", x[1:], f"{f(x[1])} to {f(x[2])}" if x[1] == x[1] else "no interval", "next: " + k)
        self.set("n_tests", m["tests"], m["tests"], "next"), self.set("n_studies", m["studies"], m["studies"], "next"), self.set("next_label", m["label"], NAMES[m["label"]], "next")

    def says(self):
        return self.fixed[("H_Beats_Yes", self.p["H_Beats_Yes"]["label"])]

    def says_short(self):
        """The registered sentence for a page. What it says about a small lead has a sentence of its own there, printed only when the lead is small."""
        return self.says().split(". If the whole interval")[0]

    def says_next(self):
        return self.fixed[("H_Next", self.n["H_Next"]["label"])]


# ---------------------------------------------------------------- words shared by the paper, the report and the site
OTHER = "The label hangs on the reading. The {0} reading alone gives {{{{lead_{1}}}}} points ({{{{lead_{1}_ci}}}}), which would be {{{{label_{1}}}}}."
OTHER_2 = "The label hangs on the reading. The first reading alone gives {{lead_a}} points ({{lead_a_ci}}), which would be {{label_a}}. The second alone gives {{lead_b}} ({{lead_b_ci}}), which would be {{label_b}}."
SAME = "Each reading alone gives the same label: {{lead_a}} points ({{lead_a_ci}}) for the first and {{lead_b}} ({{lead_b_ci}}) for the second."


def other(res):
    return "" if not res.other else OTHER_2 if len(res.other) == 2 else OTHER.format(res.other[0][1], res.other[0][0])


SMALL = "The whole interval is under ten points, so the lead is small."
BELOW = "The whole interval is below zero, so our expectations came true less often than a plain yes would have."
JAN = "With the corrections that were public in January 2027 the lead is {{jan}} points ({{jan_ci}}), which would be {{jan_label}}. The label is the first one."
JAN_OPEN = "The count is made once more in January 2027, with the public corrections as they stand then. Both counts are printed, and the label is the first one."

# ---------------------------------------------------------------- the paper
A_PAST = {"C": "They did better: the lead is {{lead}} points, with a 95% interval of {{lead_ci}}, and the test is confirmed.",
          "F": "The lead is {{lead}} points, with a 95% interval of {{lead_ci}}. A lead of ten points or more is ruled out, and the test is falsified.",
          "U": "The lead is {{lead}} points, with a 95% interval of {{lead_ci}}, and the result is undetermined."}
A_NEXT = {"open": "This is only the first part of the study, the one that looks back. The second part is still open. It holds 24 forecasts with chances, 16 of them on tests, in seven studies that had no result when we wrote them.",
          "done": "The second part scores forecasts with chances, written before the results existed. On {{n_tests}} tests in {{n_studies}} studies their gain over the usual shares is {{gain}} ({{gain_ci}}), and that test is {{next_label}}."}
MAIN = "Our expectations came true in {{right}} of the {{tests}} tests, with one half counted where we had named two labels and one of them came. A plain yes came true in {{yes}}. The lead is {{lead}} points, with a 95% interval of {{lead_ci}} over {{studies}} studies. The registered rule calls this {{label}}."
D1 = {"C": "What we wrote carried knowledge of what would come. That is a statement about this team and its tests. Whoever writes an expectation also sets the bar of the test, and an author who knows that a test is weak can write \"marginal\" and be right.",
      "F": "A reader should give the expectations in our registrations little weight. The rule on the hypothesis, the bar and the sample does not depend on them, so no published label changes.",
      "U": "The count leaves the question open. It supports neither trust nor distrust in the expectations of our registrations, and a reader should wait for the result of each test."}
NEXT_OPEN = "None of the seven studies had a public result when this text was written, and the forecasts are printed as they were locked. They are scored once, when all seven have a result, or on May 31, 2027 with those that have one. A test that never ran is not counted. If our chances were exactly right, the test would say so in 44% of made-up worlds, so one round will probably end undetermined."
NEXT_SINCE = "None of the seven studies had a result when the forecasts were locked, and they are printed as they were locked. v0.85 has its result since the same day, and the table shows it. The forecasts are scored once, when all seven have a result, or on May 31, 2027 with those that have one. A test that never ran is not counted. If our chances were exactly right, the test would say so in 44% of made-up worlds, so one round will probably end undetermined."
SINCE = {("v0.85", "H_Idea_Leads_To_Brand"): "Confirmed, 24 points", ("v0.85", "owner or leader"): "Owner ahead", ("v0.85", "can be checked or not"): "Can't tell", ("v0.85", "known to people"): "Can't tell"}      # after the count (log, Entry 5): osf/v85/data/v85_verdicts.json
SINCE_TEXT = "The forecasts were locked at 10:55 US Central on December 25, 2026. The calls of v0.85 had begun at 10:04. By the logs of both studies nobody had opened an answer when the forecasts were locked, and v0.85 was scored at 11:32. Its test came out confirmed, to which we had given 64%, and the lift of 24 points lies at the upper end of the range we expected. Of its three side lines, one ended in the way to which we had given the smallest chance (15%). This is no score."
NEXT_DONE = ("Of the 16 forecasts on tests, {{n_tests}} could be scored, in {{n_studies}} studies. The gain over the usual shares is {{gain}}, with a 95% interval of {{gain_ci}}, and the registered rule calls this {{next_label}}. In the registration's words: \"@@.\" "
             "@few@Without a label: the gain over always saying \"confirmed\" is {{gain_yes}} ({{gain_yes_ci}}), and over giving every ending the same chance {{gain_even}} ({{gain_even_ci}}). The second set of forecasts gains {{gain_two}} over the usual shares ({{gain_two_ci}}). The score of the first set less that of the second is {{duel}} ({{duel_ci}}). Above zero the second set was the better one. The log of the study says how many figures fell inside their ranges.")
def few(res):
    """The fixed sentence on an undetermined result speaks of seven studies."""
    return "" if res.n["H_Next"]["studies"] == 7 else "The other studies of the seven have no test that could be scored. "


AI_MORE = "Another session of the same model wrote this paper, the report and the site text for every ending, before the count, and a program put in the figures and chose the sentences."
INTERESTS = T.INTERESTS.format("the studies counted here", "", "Third System sells brand diagnostics, and a result that says that we forecast well would help it.")


def beside(res):
    b, out = res.p["beside"], []
    for k, name in (("the first reading alone", "First reading alone"), ("the second reading alone", "Second reading alone"), ("new answers only", "New answers only"), ("both readings and the program give the same label", "Program agrees too"),
                    ("the program's coding alone", "Program alone"), ("without CAN'T TELL results", "Without tests that came out as can't tell"), ("forecasts that aren't a plain yes", "Only where we said something else than yes"), ("against always BETWEEN", "Against always saying in between")):
        x = b[k]
        d, n = (x["difference"], str(x["tests"])) if isinstance(x, dict) else (x, str(x[3] if len(x) > 3 else res.p["H_Beats_Yes"]["tests"]))
        f = lambda v: T.safe(100 * v, 0, (0, 10))      # noqa: E731
        out.append((name, n, f(d[0]) if d[0] == d[0] else "none", f"{f(d[1])} to {f(d[2])}" if d[1] == d[1] else "no interval"))
    return out


def groups(res):
    out = []
    for title, key, names in (("Kind", "by kind", KINDS), ("Month", "by time", None), ("How sure", "by how sure", SURE)):
        for k, x in sorted(res.p[key].items(), key=lambda q: ("May to July", "November", "December").index(q[0]) if title == "Month" else 0):
            if not x["with_a_forecast"]:
                continue
            n = x["with_a_forecast"]
            out.append((f"{title}: {T.cap((names or {}).get(k, k)) if title == 'Month' else low1((names or {}).get(k, k))}", str(x["tests"]), T.safe(100 * x["YES"] / x["tests"]) + "%", str(n), T.safe(100 * x["forecast_right"] / n) + "%", T.safe(100 * x["yes_right"] / n) + "%"))
    return out


def said(res):
    s, out = {}, []
    for k, x in res.p["said and came"].items():                 # "A or B" and "B or A" are one expectation: the order never counted
        k = " or ".join(sorted(k.split(" or "), key=list(RESULT).index))
        s[k] = {c: s.get(k, {}).get(c, 0) + x.get(c, 0) for c in RESULT}
    name = lambda k: T.words([RESULT[x] if i == 0 else low1(RESULT[x]) for i, x in enumerate(k.split(" or "))], "or")      # noqa: E731
    for k in sorted(s, key=lambda k: (-sum(s[k].values()), k)):
        out.append((name(k), *(str(s[k].get(c, 0)) for c in RESULT)))
    return out


def forecasts(res, plain):
    out = []
    for (s, t), x in res.F.items():
        if plain and not x["counts"]:
            continue
        ch = ", ".join(f"{a} {b}" for a, b in x["chances"])
        out.append((s, PLAIN[(s, t)] if plain else t.replace("_", " ") if x["counts"] else t, ch, x["came"] or ("not scored" if res.n else "open")) if plain else
                   (s, t.replace("_", "\\_"), ch, x["figure"].replace(" 80% range", ""), x["came"] or ("not scored" if res.n else "open")))
    return out


def cant(res):
    """Added after the count: one row beside the main figure would meet another line of the rule, and the reader is told."""
    x, m = res.p["beside"]["without CAN'T TELL results"], res.p["H_Beats_Yes"]
    if x["label"] == m["label"]:
        return ""
    f = lambda v: T.safe(100 * v, 0, (0, 10))      # noqa: E731
    return f"One row needs a word. Without the {m['tests'] - x['tests']} tests that came out as can't tell, the lead is {f(x['difference'][0])} points ({f(x['difference'][1])} to {f(x['difference'][2])}). On the main set that would be called {NAMES[x['label']]}. The registration gives this row no label, and the result stays {NAMES[m['label']]}."


md = lambda rows: "\n".join("| " + " | ".join(r) + " |" for r in rows)      # noqa: E731


def blocks(res):
    h = res.h
    reads = other(res) or SAME
    return {"a_past": A_PAST[h] + (" " + SMALL if res.small else "") + (" " + BELOW if res.below else "") + (" " + other(res) if res.other else ""), "a_next": A_NEXT["done" if res.n else "open"], "main": MAIN, "fixed": f"In the words fixed before the count: \"{res.says()}.\"" + (" " + SMALL if res.small else "") + (" " + BELOW if res.below else ""),
            "readings": reads, "cant": cant(res), "january": JAN if res.j else JAN_OPEN, "BESIDE": md(beside(res)), "GROUPS": md(groups(res)), "SAID": md(said(res)), "FORECASTS": md(forecasts(res, False)),
            "next": NEXT_DONE.replace("@@", res.says_next()).replace("@few@", few(res)) if res.n else NEXT_OPEN if res.madeup else NEXT_SINCE, "since": "" if res.n or res.madeup else SINCE_TEXT, "d1": D1[h], "other_way": res.other_way, "limit": T.cap(res.limit), "GROUP": T.group_text(res.reg, "8. One of a group"), "DECLARATIONS": T.declarations(res.reg, "9. Declarations", AI_MORE)}


# ---------------------------------------------------------------- the report
TITLE = {"C": "When we wrote down what we expected, we beat a plain yes", "C small": "When we wrote down what we expected, we beat a plain yes, by under ten points", "F": "What we expected beat a plain yes by under ten points, if at all", "F below": "What we expected came true less often than a plain yes", "U": "Do our own predictions tell you anything? We can't tell"}
STAND = {"C": "This is the first of two parts, and it only looks back. Before many studies we wrote down what we thought would come out. We counted {{tests}} of those expectations against the rule of always saying yes.[1] They did better. All the results were known to us when we set the rules, so this is a count and no blind test.[2]",
         "F": "This is the first of two parts, and it only looks back. Before many studies we wrote down what we thought would come out. We counted {{tests}} of those expectations against the rule of always saying yes.[1] A lead of ten points or more is ruled out. All the results were known to us when we set the rules, so this is a count and no blind test.[2]",
         "U": "This is the first of two parts, and it only looks back. Before many studies we wrote down what we thought would come out. We counted {{tests}} of those expectations against the rule of always saying yes.[1] The count can't tell which did better. All the results were known to us when we set the rules, so this is a count and no blind test.[2]"}
STAND["C small"] = STAND["C"].replace("They did better.", "They did better, by under ten points.")
STAND["F below"] = STAND["F"].replace("A lead of ten points or more is ruled out.", "They did worse.")
DO = {"C": ["\u2022 What we say we expect tells you something about the test. It tells you nothing about your brand or your sales."],
      "F": ["\u2022 Give little weight to what we say we expect. The results stand as they were published, because their rules don't use our expectations."],
      "U": ["\u2022 We can't tell you whether what we say we expect is worth reading."]}
DO_FIRST = "\u2022 **Wait for a study's result before you act on it.**"
NO_NUMBER = "\u2022 Only one of our 78 expectations gave a number, so nobody can check how sure we should have been. The new forecasts all have one."


def report(res):
    h = res.h
    k = "C small" if res.small else "F below" if res.below else h
    found = [f"**{res.says_short()}.** Our expectation came true in {{{{right}}}} of the tests and a plain yes in {{{{yes}}}}. The lead is {{{{lead}}}} points. It could be {{{{lead_ci}}}}."
             + (" " + SMALL if res.small else "") + (" " + BELOW if res.below else "") + (" " + other(res) if res.other else ""),
             "**Where the count is decided.** On 33 of the 78 tests we said something else than yes, or named two results. There the lead is {{thirty}} points ({{thirty_ci}}).",
             "**Right or one step off:** {{near}}. We count four results: confirmed, in between, falsified and can't tell. Being one step off gets no credit in the main figure.",
             JAN if res.j else "**Once more in January.** We'll repeat the count when our public corrections are out, and print both. The label is the first one."]
    nx = ([f"**Our chances against the usual shares.** {res.says_next()}. We could score {{{{n_tests}}}} tests in {{{{n_studies}}}} studies. The gain over the usual shares is {{{{gain}}}} ({{{{gain_ci}}}}), where zero means no better. That test is {{{{next_label}}}}. " + few(res).strip()] if res.n else
          ["**Now with numbers.** On December 25, 2026 we wrote chances for 16 tests in seven studies that had no result. They're on the next page. We'll score them once, when all seven are in or on May 31, 2027.", "**It may not settle much.** Even if our chances were exactly right, a round this small would show it 44 times in 100."])
    return {"title": TITLE[k], "stand": STAND[k],
            "numbers": [("{{lead}}", "Points of lead over always saying yes. Below zero is worse", "It could be {{lead_ci}}"), ("{{right}}", "Tests where our expectation came true", "Of {{tests}} tests in {{studies}} studies"), ("{{yes}}", "Tests where a plain yes came true", "The same {{tests}} tests")],
            "sections": [("What we found", found), ("The forecasts", nx), ("What to do", [DO_FIRST] + DO[h]), ("What it can't show", [f"\u2022 {T.cap(res.limit)}", f"\u2022 {res.other_way} We set the bar of each test ourselves, so we also know which tests are weak.",
                         NO_NUMBER, "\u2022 The same AI model wrote most of the expectations and both readings of them. The passages are public, so anybody can code them again.", "\u2022 The list holds the tests on our public methodology page. Studies that aren't public aren't in it."])],
            "splits": (2, 1, 3), "chart": True, "table_title": "What we expect next" if not res.n else "What we expected and what came",
            "lead": "**Our chances for 16 tests, in percent, written on December 25, 2026.** " + ("The last column has what came. A test that never ran isn't scored." if res.n else "None of them had a public result then." + ("" if res.madeup else " v0.85 has one since the same day, and it counts when all are scored.")) + " Eight more forecasts, on gates and side lines, are in the paper. Nothing here is a forecast of a brand's sales.",
            "tables": [(("Study", "What the test is about", "Our chances, %", "What came"), forecasts(res, True), (.08, .42, .37, .13))],
            "notes": ["78 tests in 30 studies, May to December 2026, on which two separate readings found the same expectation. An expectation that named two results gets half a point if one came. The range is a 95% interval that leaves out one study at a time.",
                      "One of twelve studies that make no new AI calls. The register lists all twelve: https://osf.io/ec6wh, folder registers/free_studies_2026-12-25. The rules are at github.com/thirdsystem-aias/aias, tag v0.96-prereg-r1. We wrote this text for every possible result before the count, and a program filled in the numbers. Later corrections are in the study's log, Entries 4 and 5."],
            "disc": {"conflicts_of_interest": INTERESTS, "held_out_brands": "This study counts tests and names no brand. Studies of ours that aren't public aren't in the list.",
                     "ai_use": "Anthropic's Claude (Claude Opus 5.6) wrote the rule, both readings, the forecasts, the code and this brief. Claude models also gave part of the answers in the studies counted here. " + T.AUTHOR_LINE,
                     "independence": "Self-funded. Third System is independent of the School of Visual Arts."}}


# ---------------------------------------------------------------- the chart
def chart(res):
    p, f = res.p, lambda d: [100 * v for v in d]
    rows = [{"name": "All {tests} tests".format(**res.val), "d": p["H_Beats_Yes"]["difference"], "bold": True}]
    for k, name in (("the first reading alone", "First reading alone"), ("the second reading alone", "Second reading alone"), ("new answers only", "New answers only"), ("without CAN'T TELL results", "Without \u201ccan\u2019t tell\u201d results"), ("forecasts that aren't a plain yes", "Where we didn\u2019t just say yes")):
        x = p["beside"][k]
        rows.append({"name": name, "d": x["difference"] if isinstance(x, dict) else x})
    out = []
    for r in rows:
        d, ok = f(r["d"][:3]), r["d"][1] == r["d"][1]
        s = lambda v: T.safe(v, 0, (0, 10))      # noqa: E731
        out.append({"name": r["name"], "at": d[0], "interval": d[1:] if ok else None, "bold": r.get("bold"), "text": f"{s(d[0])} ({s(d[1])} to {s(d[2])})" if ok else s(d[0])})
    lo, hi = min([-20] + [r["interval"][0] - 3 for r in out if r["interval"]]), max([30] + [r["interval"][1] + 3 for r in out if r["interval"]])
    step = 10 if hi - lo < 90 else 20 if hi - lo < 180 else 50
    ticks = [x for x in range(-500, 501, step) if lo <= x <= hi]
    return {"title": "Our expectations against always saying yes", "sub": "Lead of our expectation, in points, with 95% intervals", "note": "Only the first row carries the label. The others stand beside it.", "question": "How many points better did our expectations do than always saying yes?",
            "rows": out, "span": (lo, hi), "lines": [(0, "level"), (10, "ten points")], "ticks": ticks, "tick": lambda x: T.safe(x), "file": "past_v0_96.json", "report_height": 2.5}


# ---------------------------------------------------------------- the site
FOUND = {"C": "What we wrote down before {{tests}} tests did better than always saying yes, by {{lead}} points ({{lead_ci}}). It's no forecast of brands or sales.",
         "F": "What we wrote down before {{tests}} tests beat always saying yes by under ten points, if at all: {{lead}} ({{lead_ci}}). Give it little weight.",
         "U": "First of two parts: {{tests}} written expectations against always saying yes, a lead of {{lead}} points ({{lead_ci}}). The count can\u2019t tell which is better."}
FOUND["C small"] = FOUND["C"].replace("It's no forecast of brands or sales.", "That's a small lead.")
FOUND["F below"] = "What we wrote down before {{tests}} tests did worse than always saying yes: {{lead}} points ({{lead_ci}}). Give it little weight."
HANGS = "The label hangs on the reading."                      # registered: said beside the label in every text
SHORT = ("This first part of the study only looks back. Before many of our studies we wrote down what we thought would come out. We'd never counted how often we were right, and now we have, for {{tests}} tests in {{studies}} studies, against somebody who always says yes. "
         "Our expectation came true in {{right}} of them and a plain yes in {{yes}}. ")
SHORT_H = {"C": "That lead of {{lead}} points could be {{lead_ci}}, so what we wrote carried knowledge. ", "F": "The lead of {{lead}} points could be {{lead_ci}}, all of it under ten, so give our expectations little weight. ", "U": "The lead of {{lead}} points could be {{lead_ci}}, so the count can't tell. "}
SHORT_H["C small"] = "That lead of {{lead}} points could be {{lead_ci}}, so what we wrote carried knowledge, and the lead is small. "
SHORT_H["F below"] = "The lead of {{lead}} points could be {{lead_ci}}, all of it below zero, so we did worse than a plain yes. Give our expectations little weight. "
SHORT_END = "We knew all the results when we set the rules, so this is no blind test. "
SHORT_NEXT = {False: "The second part is open: we've put chances on 16 tests that had no result yet, and we'll score them once. ", True: "We'd also put chances on tests before their results, and scored {{n_tests}}: against the usual shares the result is {{next_label}}. "}
LAST = "Knowing our own tests isn't knowing any brand's future, and none of this is a forecast of sales. This is one of twelve studies that use answers we already had."


def found(res, k):
    t = FOUND[k]
    if not res.other:
        return t
    cut = t.rindex(". ", 0, len(t) - 1) + 1                    # the last sentence makes room
    return t[:cut] + " " + (HANGS if res.h != "U" else "We can't tell, and one reading alone could.")


def site(res):
    h = res.h
    k = "C small" if res.small else "F below" if res.below else h
    rows = [{"id": "1", "name": "What we expected came true more often than a plain yes.", "role": "Main test", "value": "A lead of {{lead}} points (95% interval {{lead_ci}})", "bar": "Holds if the whole interval is above zero. Fails if the whole interval is under ten points. If both fit, the first counts.", "verdict": res.p["H_Beats_Yes"]["label"],
             "ask": "Did our written expectations do better than always saying yes?", "note": ""}]
    if res.n:
        rows.append({"id": "2", "name": "Our chances told more than the usual shares.", "role": "Second test", "value": "A gain of {{gain}} (95% interval {{gain_ci}})", "bar": "Holds if the whole interval is above zero. Fails if it is below zero.", "verdict": res.n["H_Next"]["label"], "ask": "Were our chances better than the shares of our past results?", "note": ""})
    more = " ".join(x for x in (res.says_short() + ".", SMALL if res.small else "", BELOW if res.below else "", other(res), JAN if res.j else JAN_OPEN, res.says_next() + "." if res.n else "The forecasts are open: they're scored once, when all seven studies are in or on May 31, 2027." + ("" if res.madeup else " One of the seven, v0.85, has its result since the day the forecasts were locked: its test is confirmed, and we'd given that 64%."), res.other_way, T.cap(res.limit),
                                f"This is one of twelve studies that make no new calls. The register lists them all: {T.REGISTER}.") if x)
    return {"title": TITLE[k], "topic": "Whether the expectations written in our registrations did better than always saying yes", "found": found(res, k), "caption": "Expectations written in our registrations from May to December 2026. One that named two results gets half a point if one of them came.", "ind": [],
            "short": SHORT + SHORT_H[k] + ("One of the two readings would give another label. " if len(res.other) == 1 else "Each of the two readings alone would give another label. " if res.other else "") + SHORT_END + SHORT_NEXT[bool(res.n)] + LAST,
            "table_title": "Two tests" if res.n else "One test, and one still open", "columns": ["Test", "Result and verdict"],
            "intro": "The rule for reading our old texts was fixed before they were read, and the rule for the label before anything was counted. The text for every possible result was written before the count too, and corrections made after it are in the study's log (Entry 4).", "rows": rows, "more": more}


if __name__ == "__main__":
    T.run(sys.modules["__main__"])
