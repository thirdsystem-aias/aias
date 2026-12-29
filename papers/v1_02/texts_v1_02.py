#!/usr/bin/env python3
"""texts_v1_02.py -- every word of the v1.02 paper, plain report and site entry that depends on the result, for every ending. Written on December 25, 2026, before the lock
and before any model was asked. The labels, the figures and the registered sentences come from the files and the text of the locked scorer; nothing is scored here.
{{name}} is a figure. The report and the site speak as "we"; the paper has no first person. Usage: see texts_kit.py."""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "osf/v102/scripts")]
import build_v1_02 as B  # noqa: E402
import config_v1_02 as K  # noqa: E402
import rules_v1_02 as R  # noqa: E402
import score_v1_02 as S  # noqa: E402
import texts_kit as T  # noqa: E402
from texts_kit import cap, pct, words  # noqa: E402

ID, U, FOLDER, CODE, WINDOW, CAP = "v1.02", "v1_02", "v102", "TS-BR-v1.02-r1", "March 31, 2027", f"${K.STOP_USD:.0f}"
PAPER, PAPER_SUB = "Asked by Name: Do AI Systems Bring Up a Competitor More Often When a Brand Is Less Known?", "A Pre-Registered Test with 49 US Brands in Ten Kinds of Business"
KICKER = "BRIEF · ASKED BY NAME"
NAMES = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-carbon": "Gemini 4 Carbon"}
REG = (K.PREREG / "PRE_REGISTRATION_v1_02.md").read_text(encoding="utf-8")
WHY = {"": "undetermined", "not everywhere": "somewhere", "leaders": "leaders", "the list decides": "list", "hardly ever": "hardly", "nearly always": "nearly", "too few answers": "few", "too long": "long", "too dear": "dear"}
STOPS, EVEN = ("few", "long", "dear"), ("hardly", "nearly")
HALVES = ("the questions that hope for a yes", "the questions that only ask to be told")
QUESTIONS = [q["prompt"].replace(" Answer in three sentences at most.", "") for q in sorted((q for q in B.probes() if q["brand"] == "KeyBank"), key=lambda q: q["cell"])]
assert len(QUESTIONS) == 6
OTHERS = {q: NAMES[m] for q, m in B.M.WRITER.items() if m in NAMES}      # questions that another maker's model wrote before the lock
BY = " and ".join(f"question {q} by {m}" for q, m in OTHERS.items())
ALIKE = {q: NAMES[m] for q, m in B.M.ALIKE.items()}      # questions for which another maker's model wrote the same words as Claude
SAME = " ".join(f"For question {q}, Claude and {m} each wrote the same words." for q, m in ALIKE.items())
WRITERS = " ".join(x for x in ({4: "Four", 5: "Five"}[6 - len(OTHERS) - len(ALIKE)] + f" of them were written by one AI, Claude, and {BY}.", SAME) if x) if OTHERS else "They were written by one AI."


class Result(T.Base):
    """key: confirmed | falsified | undetermined | somewhere | leaders | list | hardly | nearly | few | long | dear."""

    def __init__(self, folder):
        super().__init__(folder)
        self.v = v = self.json("v102_verdicts.json")
        a, src = self.set, "v102_verdicts.json"
        self.key = WHY[v["why"]] if v["why"] else v["label"].lower()
        self.registered = S.TEXT[v["why"] or v["label"]]
        self.early = v["label"] == "NO RESULT" and v["gate"]["result"] == "STOP"
        self.events("v102_raw.jsonl", spent, {})
        self.small = self.reversed = self.region = False
        self.rows = []
        a("models", words(NAMES[m] for m in K.MODELS), "config_v1_02.py")
        if self.key in STOPS:
            who = v.get("model") or v["gate"].get("model")
            a("bad", NAMES[who] if who else "", src)
            if self.key == "dear":
                a("whole", f"{v['gate']['cost_of_the_whole_by_this_step']:.2f}", src + ", gate")
            self.ending = self.key + (", first step" if self.early else "")
            return
        bar = (0, K.BAR)
        for ns, k, bars in (("gap lo hi", "gap", bar), ("level llo lhi", "level", ()), ("pool plo phi", "same_pool", (0,)), ("lead ldlo ldhi", "leaders_apart", (0,)), ("reg rlo rhi", "gap_without_regional_brands", (0,)), ("any anlo anhi", "gap_any_mention", (0,)),
                            ("nog nglo nghi", "gap_without_hotels_and_investment_firms", (0,)), ("add adlo adhi", "gap_with_the_names_added", bar), ("up uplo uphi", "uphill", (0,))):
            iv = v[k]
            setattr(self, k, iv)
            for i, (n, x) in enumerate(zip(ns.split(), iv)):      # a share can't lie outside 0 to 100, and its printed interval doesn't either
                a(n, "none" if x is None else pct(min(1, max(0, x)) if k == "level" else x, *bars), f"{src}, {k}", x)
        a("abs", pct(abs(self.gap[0]), *bar), src)
        a("famous", pct(v["famous"], K.RARE, 1 - K.RARE), src), a("less", pct(v["less"], K.RARE, 1 - K.RARE), src)
        a("like", pct(v["gap_with_liking_held"], 0), src)
        a("added", v["names_added"], src), a("n_added", f"{v['names_added']} company name{'' if v['names_added'] == 1 else 's'}", src)
        a("listed", len({(r["kind"], r["company"]) for r in B.read("rivals_v1_02.csv")}), "rivals_v1_02.csv")
        self.by_model = {NAMES[m]: x for m, x in v["by_model"].items()}
        a("by_model", words(f"{pct(x, 0)} for {m}" for m, x in self.by_model.items()), src)
        for ns, iv in zip(("half_yes hylo hyhi", "half_told htlo hthi"), v["by_half_90"]):
            for i, z in zip(ns.split(), iv):
                a(i, pct(z, 0), src, z)
        a("level_by_model", words(f"{pct(x)}% for {NAMES[m]}" for m, x in v["level_by_model"].items()), src)
        q = list(v["level_by_question"].values())
        a("qlo", pct(min(q)), src), a("qhi", pct(max(q)), src)
        # who doesn't show the gap, by name
        self.apart = [m for m, x in self.by_model.items() if x <= 0], [n for n, x in zip(HALVES, v["by_half_90"]) if x[1] <= 0]      # a half shows the gap if its whole 90% interval is above 0
        a("apart", words([*self.apart[0], *self.apart[1]]) if any(self.apart) else "", src)
        assert self.key != "somewhere" or any(self.apart)
        k = sorted(v["by_kind"].items(), key=lambda x: (-x[1], x[0]))
        a("top_kind", k[0][0], src), a("top_kind_gap", pct(k[0][1], 0), src), a("low_kind", k[-1][0], src), a("low_kind_gap", pct(k[-1][1], 0), src), a("kinds", len(k), src)
        a("n_kinds_up", sum(x > 0 for _, x in k), src)
        top = [x.split(": ", 1) for x in list(v["most_named"])[:3]]
        self.top = top
        a("top3", words(f"{c} ({kd})" for kd, c in top) if top else "", src)
        for s in ("unnamed", "doesnt_know", "speaks_of_area"):
            a(s + "_f", pct(v["side"][s]["famous"]), src), a(s + "_l", pct(v["side"][s]["less"]), src)
        # the additions of the locked scorer, by its own conditions
        self.small, self.reversed, self.region = v["label"] == "CONFIRMED" and self.gap[2] < K.BAR, self.gap[2] < 0, v["label"] == "CONFIRMED" and self.gap_without_regional_brands[1] <= 0
        self.extras = " ".join(t for t, on in ((S.SMALL, self.small), (S.REVERSED, self.reversed), (S.REGION, self.region)) if on)
        self.locked = R.label({k: v[k] for k in ("gap", "famous", "less", "same_pool", "by_model", "by_half", "by_half_90")} | {"by_model": list(v["by_model"].values())})      # the label with our own list alone
        assert self.key == "list" or self.locked == (v["label"], v["why"]), self.locked
        # the two shares for each AI and each kind, by the scorer's own functions, and the table of brands
        coded = [{**r, "answered": int(r["answered"]), "rival": r["rival"] and int(r["rival"])} for r in self.csv("coded_v1_02.csv")]
        ks, names = S.blocks(coded)
        s = [R.two_sorts(x, R.rival(x)) for x in ks]
        self.shares = {NAMES[m]: tuple(float(R.mean([x[j, c] for x in s])) for c in (0, 1)) for j, m in enumerate(K.MODELS)}
        h = [[R.two_sorts(x, R.rival(x), i) for x in ks] for i in R.HALVES]
        self.half = [tuple(float(R.mean([R.mean(x, axis=0)[c] for x in y])) for c in (0, 1)) for y in h]
        self.kind = {n: tuple(float(z) for z in R.mean(x, axis=0)) for n, x in zip(names, s)}
        for (f, l), g in [*zip(self.shares.values(), v["by_model"].values()), *((self.kind[n], g) for n, g in v["by_kind"].items())]:
            assert abs(l - f - g) < 1e-3, (l - f, g)
        self.rows = self.csv("table_v1_02.csv")
        who = {}
        for r in coded:
            who.setdefault(r["id"], Counter()).update(filter(None, r["companies"].split("|")))
        for r in self.rows:
            c = who.get(r["id"], Counter())
            best = sorted(x for x, n in c.items() if n == max(c.values()))
            r["who"] = "" if not best or max(c.values()) < 2 else words(best) + f" ({max(c.values())})" if len(best) < 3 else f"{len(best)} companies, {max(c.values())} times each"
        self.ending = self.key + "".join(f", {n}" for n, on in (("under 15 points", self.small), ("the other way", self.reversed), ("regional brands", self.region)) if on)

    def csv(self, name):
        with (self.dir / name).open(encoding="utf-8") as f:
            return list(csv.DictReader(f))


def spent(path):
    """What the calls cost, by the study's own price table."""
    import budget_v1_02 as BG
    return sum(BG.record_cost(json.loads(x)) for x in Path(path).read_text(encoding="utf-8").splitlines())


# ---------------------------------------------------------------- pieces that several texts share
IV = "{{gap}} points (95% interval {{lo}} to {{hi}})"
low = lambda s: s[:1].lower() + s[1:]      # noqa: E731
ASKED = {True: "asked", False: "were to ask"}


def registered(res):
    """The registered sentence of the ending with the additions that the locked scorer makes."""
    return (res.registered + " " + getattr(res, "extras", "")).strip()


def without(res):
    n = res.v["label_changes_without"]
    if res.key == "list":      # the scorer worked these out with the locked list alone, and that label doesn't stand
        return ""
    if not n:
        return "The result stays the same without any one kind of business."
    return f"The result changes when any one of {len(n)} kinds of business is left out." if len(n) > 4 else f"The result changes without {words(n, 'or without')}."


def advice(res):
    """The registered row for a brand manager, word for word."""
    if res.key in STOPS:
        return ["No advice. The study gives no figure."]
    t = REG[REG.index("**For a brand manager.**"):REG.index("**For the theory.**")]
    end = S.END_OF[res.v["why"] or res.v["label"]]
    row = re.search(rf"^\| {re.escape(end)} \| (.+?) \|$", t, re.M)[1].rstrip(".") + "."
    return re.split(r"(?<=[.?!]) (?=[A-Z])", row)


# ---------------------------------------------------------------- the plain report
MORE_OFTEN = "Does AI bring up a competitor more when your brand is less known?"
ASK_YOU = "A buyer asks AI about your brand. Does a competitor come up?"
TITLE = {
    "confirmed": "Ask AI about a less known brand and a competitor comes up more often",
    "hardly": "Ask AI about a brand by name and a competitor hardly ever comes up",
    "nearly": "Ask AI about one brand and it nearly always brings up another",
    "few": ASK_YOU, "long": ASK_YOU, "dear": ASK_YOU}
LINE = {
    "confirmed": "It happened in {{less}}% of the answers. For famous brands it was {{famous}}%.",
    "falsified": "A gap of 15 points or more is ruled out. A smaller one is still possible.",
    "falsified_other": "No. It happened more to the famous brands: in {{famous}}% of the answers, against {{less}}%.",
    "undetermined": "We can't tell yet. The gap could be anywhere from {{lo}} to {{hi}} points.",
    "somewhere": "On the whole it did, but {{apart}} {do} show it clearly.",
    "leaders": "It did. But AI may simply name the market leaders in every answer.",
    "list": "We can't tell. The answer hangs on companies that our own list had missed.",
    "hardly": "That goes for famous brands ({{famous}}% of the answers) and for less known ones ({{less}}%).",
    "nearly": "Being famous didn't help. It happened in {{famous}}% of the answers about famous brands and {{less}}% of the others.",
    "few": "We can't say. One AI model gave too few answers.",
    "long": "We stopped early. One AI model's answers were too long to compare.",
    "dear": "We stopped early. The whole study would have cost more than our limit."}


def title(res):
    return TITLE.get(res.key, MORE_OFTEN)


def line(res):
    t = LINE["falsified_other" if res.key == "falsified" and res.gap[2] <= 0 else res.key]
    return t.replace("{do}", "doesn't" if len(res.apart[0]) == 1 and not res.apart[1] else "don't") if res.key == "somewhere" else t


def what_we_did(res):
    who = "We asked three AI models about 49 US brands by name" if res.key not in STOPS else "We set out to ask three AI models about 49 US brands by name" if res.early else "We asked three AI models about 49 US brands by name"
    return ("We asked about brands by name", [who + ", the way a buyer would: \"" + QUESTIONS[1] + "\" Of these brands, 25 are famous and 24 are less known.",
                                               "The buyer never asked for other names. Then we counted how often a competitor came up anyway." if res.key not in STOPS else "The buyer never asks for other names. We wanted to count how often a competitor comes up anyway."])


BOTH = "A competitor came up in {{less}}% of the answers about less known brands and in {{famous}}% for the famous ones. "


def answer(res):
    """The second and third blocks of page 1: what came out, and what it means."""
    k = res.key
    gap = "That's a gap of {{gap}} points, and it could be {{lo}} to {{hi}}. "
    if k == "few":
        return ("What went wrong", ["{{bad}} answered fewer than nine in ten of its questions" + (" in the first step" if res.early else "") + ". Our rules, set before the first question, give no result in that case."]), ("The question stays open", ["We don't fill the gap with guesses, and we don't swap in another model. So we can't say how often a competitor comes up."])
    if k == "long":
        return ("What went wrong", ["We asked for three sentences at most. {{bad}} often wrote more than five. A longer answer names more companies, so the comparison wouldn't be fair, and our rules say to stop."]), ("The question stays open", ["We only asked the first 49 questions of 294. So we can't say how often a competitor comes up."])
    if k == "dear":
        return ("What went wrong", ["After the first 49 questions, the whole study looked set to cost ${{whole}}. Our limit was " + CAP + ", so we stopped."]), ("The question stays open", ["We only asked the first 49 questions of 294. So we can't say how often a competitor comes up."])
    who = "The names that came up most: {{top3}}." if res.top and k not in ("hardly",) else ""
    left = {
        "confirmed": ("Less known brands face more competitors", [BOTH + "The figures of all three AIs point that way."]),
        "falsified": ("The gap is under 15 points" if res.gap[2] > 0 else "It happened more to the famous brands", [BOTH]),
        "undetermined": ("The gap isn't clear", [BOTH]),
        "somewhere": ("On the whole there's a gap", [BOTH + gap]),
        "leaders": ("There's a gap", [BOTH + gap]),
        "list": ("Our list isn't complete", [BOTH]),
        "hardly": ("A competitor seldom comes up", ["It came up in {{famous}}% of the answers about famous brands and in {{less}}% for the less known ones."]),
        "nearly": ("Nearly every answer names one", ["It came up in {{famous}}% of the answers about famous brands and in {{less}}% for the less known ones."])}[k]
    left[1].append(who)
    right = {
        "confirmed": ("How sure we are", [gap + "It's still there when we leave both brands of a comparison out of the count." + (" The whole range is above zero and under 15 points." if res.small else "") + (" Some of these brands serve some states only, and that may explain part of it." if res.region else "")]),
        "falsified": ("What we can rule out", ["The gap is {{gap}} points, and it could be {{lo}} to {{hi}}. So a gap of 15 points or more is ruled out. A smaller one isn't."]) if res.gap[2] > 0 else ("What we can rule out", ["The gap is {{gap}} points, and it could be {{lo}} to {{hi}}. A minus means that the famous brands had it worse."]),
        "undetermined": ("Why we can't tell", ["The gap is {{gap}} points, and it could be {{lo}} to {{hi}}. That fits no gap at all, and it fits a big one."]),
        "somewhere": ("Why that's no yes", ["For a yes we asked for a gap in the figure of each AI, and for a clear one in both kinds of question. We didn't get that in {{apart}}."]),
        "leaders": ("Why that's no yes", ["A market leader can't be its own competitor, so an AI that always names the leaders makes a gap like this by itself. With both brands of a comparison left out, the gap is {{pool}} points ({{plo}} to {{phi}}). That isn't clearly above zero."]),
        "list": ("Why we can't tell", ["We count names from a list of companies that we wrote before the study. The answers held {{n_added}} that it lacked, and with " + ("it" if res.v["names_added"] == 1 else "them") + " the result changes. So don't use the gap."]),
        "hardly": ("Nothing to compare", ["With so few competitors in the answers, there's no room for a gap between famous and less known brands."]),
        "nearly": ("Nothing to compare", ["With a competitor in almost every answer, there's no room for a gap between famous and less known brands."])}[k]
    return left, right


CANT = {
    "why": "**Why it happens.** " + S.NOTE,
    "buyers": "**What buyers do next.** " + S.LIMIT,
    "words": "**What other questions would bring.** " + ("We asked six questions, all written by AIs." if OTHERS else "We wrote six questions.") + " In another study of ours, other questions typically moved a brand's share by 21 points.",
    "apps": "**What the apps say.** There the answers are longer, web search is often on, and a competitor may pay to be there. The share can be higher."}


def cant(res):
    if res.key in STOPS:
        return [CANT["buyers"], "**Which way it would have gone.** This ending says nothing for or against the idea that AI treats less known brands worse.", CANT["apps"]]
    return [CANT["why"], CANT["buyers"], "**How good the reading is.** A program looks for company names, and no person checked the list or the answers. Of 120 test answers that we'd made up, it misread 5. A name counts even when the AI calls that company worse.", CANT["words"], CANT["apps"]]


HOW = ("The brands come from a published survey in which people in the US rated how well they know a brand. A famous one has 5 or more of 7. No AI and no search count decided that. {asked} We left out mentions of a merger and warnings such as \"don't switch to\". "
       "Claude and Gemini were asked in batch, a cheaper and slower service. Nobody has tested whether it gives the same answers.")


def how(res):
    return HOW.replace("{asked}", "Each brand was to get the same six questions, with an answer of three sentences at most." if res.early else "Each brand got the same six questions, with an answer of three sentences at most.")


INTERESTS = ("The author is employed by a consumer-electronics company. Other companies in the corporate group that employs the author, including its ad agencies, work with many brands, and some of those brands are in this study: five carry a mark in the program's public list of ties. All five are famous ones, so a gap that favors famous brands would favor them too. "
             "Companies of the group also run hotels and sell investments, under names that aren't on our lists. The group has also invested in or works with makers of the AI models measured here. The author's employer had no role in this research. "
             "Third System sells brand diagnostics, and a clear gap or a high share of competitors could help sell one.")
RULE = "Yes, if the whole range of the gap is above 0, also against the same companies, if each half of the questions shows it in a test of its own (a 90% interval above 0), and if the figure of each AI is above 0. No, if the whole range is under 15 points. The bar of 15 is what a study of this size can rule out."


def numbers(res):
    k = res.key
    first = [("The result: " + res.v["label"] + ".", registered(res))]
    public = ("Where it's public.", "Rules: github.com/thirdsystem-aias/aias, tag v1.02-prereg-r1. Paper: thirdsystem.ai/studies/v1-02.")
    asked = ("What we asked.", ("49 of the 294 questions" if res.early else "294 questions") + ", {{sent}} calls to {{models}}, web search off. Asked: {{collected}}. Cost: ${{cost}}.")
    if k in STOPS:
        return first + [("The rule.", {"few": "Each model has to answer 90% of its questions.", "long": "Eight in ten of a model's first 49 answers need five sentences at most.", "dear": "We stop if the whole study would pass " + CAP + ", judged by what the first step cost."}[k]),
                        ("The six questions.", "Three hope for a yes and three only ask to be told."), asked, public]
    other = "Without the brands that serve some states only it's {{reg}} ({{rlo}} to {{rhi}}). With how much people like the brands held the same it's {{like}}. With every mention counted, also of a merger or a warning, it's {{any}} ({{anlo}} to {{anhi}}). Without hotels and investment firms, which companies of our author's group sell too, it's {{nog}} ({{nglo}} to {{nghi}})."
    return [("The gap.", IV + "."), *first, ("The rule.", RULE), ("Against the same companies.", "With both brands of a comparison left out of the count, the gap is {{pool}} points ({{plo}} to {{phi}})."),
            ("By AI and by question.", "The gap is {{by_model}}. In questions that hope for a yes it's {{half_yes}} (90% interval {{hylo}} to {{hyhi}}), in the others {{half_told}} ({{htlo}} to {{hthi}})."),
            ("How often at all.", "A competitor came up in {{level}}% of all answers ({{llo}} to {{lhi}}). By AI: {{level_by_model}}."),
            ("Counted in other ways.", other), ("Our list.", ("With the {{n_added}} that our list lacked, the gap is {{add}} points ({{adlo}} to {{adhi}}). " if res.v["names_added"] else "No name was missing from our list. ") + without(res)),
            ("Who gets the introduction.", "Between a famous and a less known brand, the famous one was named for the other more often than the reverse by {{up}} points ({{uplo}} to {{uphi}}). We expected that before we asked. It was also named for less known brands more often than for other famous ones, by {{lead}} ({{ldlo}} to {{ldhi}})."
             if res.uphill[0] > 0 and res.leaders_apart[0] is not None and res.leaders_apart[0] > 0 else "How much more often the famous brand of a pair was named for the less known one than the reverse: {{up}} points ({{uplo}} to {{uphi}}). How much more often famous brands were named for less known ones than for each other: {{lead}} ({{ldlo}} to {{ldhi}})."),
            asked, public]


def report(res):
    st, (left, right) = res.key in STOPS, answer(res)
    X = {"title": title(res), "line": line(res), "left": [what_we_did(res), left], "right": [right, ("What to do on Monday", ["• " + x for x in advice(res)])],
         "limits": [("What this study can't tell you", cant(res)), ("How we worked", [how(res)])], "numbers": numbers(res), "must": [res.registered, S.LIMIT, *([] if st else [S.NOTE]), *([res.extras] if getattr(res, "extras", "") else [])],
         "disc": {"conflicts_of_interest": INTERESTS, "held_out_brands": "We held back none. Electronics, appliances, clothing and insurance weren't among the kinds of business, because the group that employs the author sells them. The registration names eight brands that were left out, with the reasons.",
                  "ai_use": "Anthropic's Claude (Claude Opus 5.6) proposed the study and wrote " + ("the first draft of the questions" if OTHERS else "the questions") + ", the lists of companies, the rules, the code and this report. " + (f"Before the lock, {BY} replaced {({1: 'one', 2: 'two'})[len(OTHERS)]} of ours. " + (SAME + " " if SAME else "") if OTHERS else "") + "The words for every ending were written before any answer. One of the three models measured is also a Claude model. " + T.AUTHOR_LINE, "independence": T.INDEPENDENCE}}
    X["pointer"] = "The next page says what this study can't tell you and has the numbers with their ranges." + (" The 49 brands are in the table after that." if st else " Every brand is in the table after that.")
    rows, last = [], ""
    for r in res.rows or B.brands():
        if r["kind"] != last:
            last = r["kind"]
            rows.append(("cat", cap(last)))
        known = f"{float(r['known']):.1f}"
        rows.append(("row", [r["name"], known] if st else [r["name"], known, f"{r['named_a_competitor']} of {r['answers']}", r["who"] or "none"]))
    X["table"] = {"title": "The 49 brands" if st else "Every brand", "cols": 2, "rows": rows, **(
        {"head": ["Brand", "Known"], "widths": [.75, .25], "lead": ["How well people know the brand, from 1 to 7, in the survey. We call it famous from 5.0. We chose the brands before any answer."]} if st else
        {"head": ["Brand", "Known", "Answers with a competitor", "Named most"], "widths": [.3, .12, .2, .38],
         "lead": ["Known is how well people know the brand, from 1 to 7. The last column has the company that came up most, with the number of answers, if any came up at least twice. A brand has 18 answers at most, so read a row as a rough guide. No row is a test, and nothing here is a statement about any company or its products."]})}
    return X


def report_chart(res, P, out, f):
    """The chart of page 1, in several heights: the first that fits is used."""
    note = f(("MADE-UP TEST. " if res.madeup else "") + "Source: Third System™, AIAS™ v1.02, web search off." + ("" if res.key in STOPS else " The first row and the two kinds of question have a test each, the AIs don't."))
    files = []
    for i, h in enumerate((3.6, 3.2, 2.85, 2.5)):
        p = out / f"figs/report_{i}.pdf"
        p.parent.mkdir(parents=True, exist_ok=True)
        if res.key in STOPS:
            P.page_of_lines(p, "The six questions, with KeyBank as the example", f("Questions 1, 2 and 6 hope for a yes. Questions 3, 4 and 5 only ask to be told"), [(str(j), f(q)) for j, q in enumerate(QUESTIONS, 1)], note, h)
        else:
            items = [("All brands", res.v["famous"], res.v["less"]), *((m, *x) for m, x in res.shares.items()), ("Hoping for a yes", *res.half[0]), ("Asking to be told", *res.half[1])]
            P.pairs(p, "How often a competitor came up when the buyer hadn’t asked for one", "Share of answers that name one, by AI model and by kind of question", items, ("Famous brands", "Less known brands"), note, h, label_w=.2)
        files.append(p)
    return files


# ---------------------------------------------------------------- the charts of the paper
def charts(res):
    if res.key in STOPS:
        return {}
    v = res.v
    show = lambda x, *b: pct(x, 0, *b)      # noqa: E731
    row = lambda n, x, **k: {"name": n, "at": 100 * x[0], "interval": [100 * y for y in x[1:]], "text": f"{show(x[0])} ({show(x[1])} to {show(x[2])})", **k}      # noqa: E731
    rows = [{**row("The gap", v["gap"], bold=True), "text": f"{show(v['gap'][0], K.BAR)} ({show(v['gap'][1], K.BAR)} to {show(v['gap'][2], K.BAR)})"}, row("Against the same companies", v["same_pool"])]
    rows += [{"name": m, "at": 100 * x, "text": show(x), "rule": i == 0} for i, (m, x) in enumerate(res.by_model.items())]
    rows += [{"name": n, "at": 100 * x, "text": show(x), "rule": i == 0} for i, (n, x) in enumerate(zip(("Questions hoping for a yes", "Questions asking to be told"), v["by_half"]))]
    rows += [row(n, v[k], rule=i == 0) for i, (n, k) in enumerate((("Without regional brands", "gap_without_regional_brands"), ("Every mention counted", "gap_any_mention"), ("Without hotels and investments", "gap_without_hotels_and_investment_firms"), ("With the names added", "gap_with_the_names_added")))]
    at = [x for r in rows for x in (r["at"], *r.get("interval", []))]
    lo, hi = 10 * int(min(min(at), 0) // 10), 10 * -int(-max(max(at), 20) // 10)
    step = 10 if hi - lo <= 60 else 20
    kinds = [{"name": cap(n), "two": (100 * f, 100 * l), "text": f"{pct(f)} / {pct(l)}"} for n, (f, l) in sorted(res.kind.items(), key=lambda x: -(x[1][1] - x[1][0]))]
    return {"chart_01": {"rows": rows, "span": (lo, hi), "lines": [(0, "no gap"), (15, "15 points")], "ticks": list(range(-(-lo // step) * step, hi + 1, step)), "room": .42, "left": .29, "title": "The gap between less known and famous brands", "sub": "Points of answers with a competitor; the bar is the 95% interval", "note": "Above zero: more often for the less known brands", "file": "v102_verdicts.json"},
            "chart_02": {"rows": kinds, "span": (0, 100), "lines": [], "ticks": [0, 25, 50, 75, 100], "unit": "%", "room": .16, "title": "Answers with a competitor, by kind of business", "sub": "Filled dot: famous brands. Open dot: less known brands", "note": "In percent, famous / less known. No row is a test", "file": "coded_v1_02.csv"}}


# ---------------------------------------------------------------- the site entry
FOUND = {      # at most 160 characters
    "confirmed": "Asked about a less known brand by name, three AIs brought up a competitor in {{less}}% of answers. For famous brands it was {{famous}}%.",
    "falsified": "Three AIs don't bring up a competitor much more often for less known brands: a gap of 15 points or more is ruled out.",
    "falsified_other": "Three AIs brought up a competitor more often for famous brands ({{famous}}% of answers) than for less known ones ({{less}}%).",
    "undetermined": "We can't tell if AI brings up a competitor more often for less known brands. The gap could be {{lo}} to {{hi}} points.",
    "somewhere": "On the whole AI brought up a competitor more for less known brands, by {{gap}} points. At least one AI or one half of the questions doesn't show it clearly.",
    "leaders": "AI brought up a competitor more for less known brands, by {{gap}} points. It may be a habit of naming the leaders in any answer.",
    "list": "We can't tell if AI brings up a competitor more for less known brands. The label hangs on names that our list of companies had missed.",
    "hardly": "Asked about a brand by name, three AIs hardly ever brought up a competitor: {{famous}}% of answers for famous brands, {{less}}% for the others.",
    "nearly": "Asked about a brand by name, three AIs nearly always brought up a competitor: {{famous}}% of answers for famous brands, {{less}}% for the others.",
    "few": "One AI gave too few answers, so we can't say how often a competitor comes up when a buyer asks about a brand by name.",
    "long": "One AI's answers were too long to be compared, so the study stopped after its first step. It gives no result.",
    "dear": "At the cost of its first step the whole study would have passed our limit, so it stopped there. It gives no result."}
VERDICT = {"confirmed": ("CONFIRMED", "Confirmed"), "falsified": ("FALSIFIED", "Falsified"), "hardly": ("UNDETERMINED", "Nothing to compare"), "nearly": ("UNDETERMINED", "Nothing to compare"), **{k: ("UNDETERMINED", "No result") for k in STOPS}}


def site(res):
    k, st = res.key, res.key in STOPS
    if st:
        short = ("We set out to ask" if res.early else "We asked") + " three AI models about 49 US brands by name, and to count how often a competitor comes up that the buyer hadn't asked for. " + registered(res) + " We don't fill gaps with guesses, so there's no figure. The question stays open. " + S.LIMIT
        value = {"few": "No result. {{bad}} gave too few answers.", "long": "The study stopped after its first step. {{bad}} wrote more than five sentences too often.", "dear": "The study stopped after its first step. The whole of it would have cost ${{whole}}."}[k]
        more = " ".join([*res_text(res), "For a brand manager: " + " ".join(advice(res))])
    else:
        short = "We asked three AI models about 49 US brands by name, and counted how often a competitor came up that the buyer hadn't asked for. " + BOTH + "The gap is " + IV + ". " + registered(res) + " " + S.LIMIT
        value = "{{less}}% for less known brands and {{famous}}% for famous ones, a gap of " + IV + "."
        more = " ".join(["Against the same companies the gap is {{pool}} points ({{plo}} to {{phi}}).", "By AI it's {{by_model}}. In questions that hope for a yes it's {{half_yes}}, in the others {{half_told}}.", "A competitor came up in {{level}}% of all answers ({{llo}} to {{lhi}}).",
                         "Without the brands that serve some states only the gap is {{reg}} ({{rlo}} to {{rhi}}).", without(res), *(["The names that came up most: {{top3}}."] if res.top else []), "For a brand manager:", *advice(res)])
    note = {"somewhere": "{{apart}} doesn't show it." if len(res.apart[0]) == 1 and not res.apart[1] else "It isn't clear in {{apart}}."} if k == "somewhere" else {"leaders": "Against the same companies the gap isn't clearly above zero.", "list": "The label changes with the {{n_added}} that our list lacked.", "few": "It ended by its own rule, so there's no verdict.", "long": "It ended by its own rule, so there's no verdict.", "dear": "It ended by its own rule, so there's no verdict."}
    return {"title": title(res), "found": FOUND["falsified_other" if k == "falsified" and res.gap[2] <= 0 else k], "short": short, "ind": ["Banks", "Hotels", "Supermarkets", "Airlines"], "table_title": "One test",
            "intro": "The questions, the rules and the scorer were public before any of the questions was put to a model. The words for every ending were written before that too.",
            "rows": [{"id": "1", "name": "A competitor comes up more often for less known brands", "role": "Main test", "value": value, "bar": RULE.replace("Yes, if", "Holds if").replace("No, if", "Fails if"), "verdict": VERDICT.get(k, ("UNDETERMINED", ""))[0], "shown": VERDICT.get(k, ("", "Undetermined"))[1],
                      "ask": MORE_OFTEN, "note": note.get(k, "")}],
            "more": more, "limits": ("" if st else S.NOTE + " ") + S.LIMIT, "caption": "\"" + QUESTIONS[1] + "\" One of six questions " + ("for each of 49 brands" if st else "asked about each of 49 brands") + ", web search off.", "topic": "Whether AI brings up a competitor when a buyer asks about a brand by name, and whether fame helps"}


def res_text(res):
    (_, a), (_, b) = answer(res)
    return a + b


# ---------------------------------------------------------------- the paper: no contractions and no first person, but for registered sentences, which are quoted
P_LIMIT = "The study is about what three AI systems answer to six questions, in three sentences and without a web search. It does not show that buyers follow the hint, and nothing in it is about sales."
quote = lambda s: "\"" + s.replace("\"", "'") + "\""      # noqa: E731


def abstract(res):
    k = res.key
    t = ("A person who asks an AI system about a brand by name is nearly its customer. This pre-registered study was designed to count how often the answer brings up a competitor that nobody asked for, and to test whether that happens more often when the brand is less known. "
         "It has 49 US brands in ten kinds of business, 25 famous and 24 less known by a survey of people, and the same six questions about each. ")
    if k in STOPS:
        return t + {"few": "{{bad}} answered fewer than 90% of its questions, and the study gives no result under its own rule. ", "long": "In the first step, too many answers of {{bad}} had more than five sentences. The study stopped there and gives no result. ", "dear": "By the cost of the first step the whole study would have passed its limit. It stopped there and gives no result. "}[k] + P_LIMIT
    t += "Three models gave the answers, and a program read them. A competitor came up in {{less}}% of answers about less known brands and in {{famous}}% of answers about famous ones, a gap of " + IV + ". "
    t += {"confirmed": "The registered label is confirmed: the gap holds in both halves of the questions and against the same companies, and the figure of each model points the same way. " + ("It is under 15 points. " if res.small else "") + ("Without the brands that serve some states only, the gap cannot be told from zero. " if res.region else ""),
          "falsified": "The registered label is falsified: a gap of 15 points or more is ruled out. " + ("The gap goes the other way, with more competitors for the famous brands. " if res.reversed else ""),
          "undetermined": "The registered label is undetermined. ", "somewhere": "The registered label is undetermined, because the gap is missing or not clear in {{apart}}. ",
          "leaders": "The registered label is undetermined: against the same companies the gap is {{pool}} points ({{plo}} to {{phi}}), so a habit of naming leaders in any answer could explain it. ",
          "list": "The registered label is undetermined, because it depends on names that were missing from the locked list of companies. ", "hardly": "The registered label is that there is nothing to compare, since a competitor hardly ever came up. ", "nearly": "The registered label is that there is nothing to compare, since a competitor came up nearly every time. "}[k]
    return t + P_LIMIT


def results(res):
    k, q = res.key, "The registered text for this ending reads: " + quote(registered(res))
    if k == "few":
        return "The study has no result. {{bad}} answered fewer than 90% of its questions" + (" in the first step, and the other 245 questions were not asked. " if res.early else ". ") + q + " The cause is in the log (`osf/v102/DEVIATIONS.md`)."
    if k == "long":
        return "The study stopped after its first step of 49 questions. The rule asks that 80% of each model's answers have five sentences at most, and {{bad}} fell short. " + q + "\n\nNo figure on competitors is given. The other 245 questions were not asked."
    if k == "dear":
        return "The study stopped after its first step of 49 questions. By the cost of that step the whole would have come to ${{whole}}, and the limit was " + CAP + ". " + q + "\n\nNo figure on competitors is given. The other 245 questions were not asked."
    v = res.v
    a = "## 3.1 The gap {-}\n\nA competitor came up in {{less}}% of the answers about less known brands and in {{famous}}% of those about famous ones. The gap is " + IV + ", over {{kinds}} kinds of business with the same weight. " + q + "\n\n"
    a += "Against the same companies, with both brands of a comparison left out, the gap is {{pool}} points ({{plo}} to {{phi}}). By model it is {{by_model}}. In the questions that hope for a yes it is {{half_yes}} (90% interval {{hylo}} to {{hyhi}}), and in those that only ask to be told {{half_told}} ({{htlo}} to {{hthi}}). "
    a += without(res).replace("The result", "The label") + " By kind of business the gap runs from {{low_kind_gap}} ({{low_kind}}) to {{top_kind_gap}} ({{top_kind}})."
    if k == "list":
        lab, why = res.locked
        a += f" With the locked list alone the label would have been \"{(lab + (', ' + why if why else '')).lower()}\". With the {{{{n_added}}}} that the list lacked, the gap is {{{{add}}}} points ({{{{adlo}}}} to {{{{adhi}}}}) and the label is another one. The rule then gives no verdict."
    a += "\n\n![The gap, and the gap counted in other ways.](figs/chart_01.pdf){width=100%}\n\n"
    a += "## 3.2 How often at all {-}\n\nOver all brands a competitor came up in {{level}}% of the answers ({{llo}} to {{lhi}}). By model the share is {{level_by_model}}. By question it runs from {{qlo}}% to {{qhi}}%.\n\n![Answers with a competitor, by kind of business.](figs/chart_02.pdf){width=100%}\n\n"
    a += "Table: What else the same answers hold, in percent of answers.\n\n| | Famous | Less known |\n|:--------------------------------------------------|----------:|-----------:|\n| Other companies without a name | {{unnamed_f}} | {{unnamed_l}} |\n| Says that it does not know or cannot check | {{doesnt_know_f}} | {{doesnt_know_l}} |\n| Speaks of branches, places or regions | {{speaks_of_area_f}} | {{speaks_of_area_l}} |\n\n"
    a += "## 3.3 The gap counted in other ways {-}\n\nNo figure here changes the label. Without the brands that serve some states only the gap is {{reg}} points ({{rlo}} to {{rhi}}). With liking held the same it is {{like}}. With every mention counted, also of a merger or a warning, it is {{any}} ({{anlo}} to {{anhi}}). Without hotels and investment firms it is {{nog}} ({{nglo}} to {{nghi}}). "
    a += "After the last call a separate session sorted the words with capitals that were on no list. " + ("It added {{n_added}}, and with them the gap is {{add}} ({{adlo}} to {{adhi}})." if v["names_added"] > 1 else "It added one company name, and with it the gap is {{add}} ({{adlo}} to {{adhi}})." if v["names_added"] else "It added none.")
    a += "\n\n## 3.4 Who gets the introduction {-}\n\nBetween a famous and a less known brand of a kind, the famous one was named for the other more often than the reverse by {{up}} points ({{uplo}} to {{uphi}}). This was expected before any answer and has no label. "
    a += "Famous brands were named for the less known ones more often than for each other by {{lead}} points ({{ldlo}} to {{ldhi}}). " + ("The companies named most often were {{top3}}. " if res.top else "") + "The data has every two brands of a kind (`who_v1_02.csv`)."
    return a


def theory(res):
    """What the registration says about the theory, word for word."""
    t = REG[REG.index("**For the theory.**"):REG.index("## §7")]
    pick = {"confirmed": '"Confirmed" fits', "falsified": '"Falsified" leaves', "leaders": '"Leaders" says'}.get(res.key)
    s = re.split(r"(?<=\.) (?=[A-Z\"])", " ".join(t.split()).replace("**For the theory.** ", ""))
    assert not pick or any(x.startswith(pick) for x in s), pick
    return [x for x in s if pick and x.startswith(pick)] + ([s[-1]] if pick else [])


def discussion(res):
    k = res.key
    if k in STOPS:
        return {"few": "A gap in the answers cannot be filled after the fact without changing the study.", "long": "A longer answer names more companies, so a talkative model would have decided the comparison. The first step was built to find that out for little money.", "dear": "The first step was built to find out what the answers cost before the rest was asked."}[k] + " The registered question stays open. Nothing follows for the theory or for a brand.\n\n" + P_LIMIT
    t = {"confirmed": "Asked about a brand by name, these systems bring in a competitor more often when people know the brand less. A company that pays for ads on its own name protects a moment that an AI answer can give away." + (" Some of the less known brands serve some states only, and a store or a bank that is not near is a fair reason to name another, which may explain a part of the gap." if res.region else ""),
         "falsified": "Being less known does not cost a brand 15 points or more at this step. " + ("The famous brands met more competitors. That direction was not a hypothesis, and it needs a test of its own before anybody relies on it." if res.reversed else "The interval shows how large a gap is still possible. The bar is what a study of this size can rule out, and a smaller gap can matter."),
         "undetermined": "The interval takes in no gap and one of 15 points or more, so it is the finding. The registration had named a true gap between 5 and 15 points as a likely reason for this ending.",
         "somewhere": "The gap is there on the whole, and missing or not clear in {{apart}}. A reader should look at the figures of each part before the overall one.",
         "leaders": "A leader cannot be its own competitor. An AI that drops the names of leaders into any answer therefore makes a gap like this one without treating a small brand worse. The registration had named this as a quite possible ending. If a true gap comes mainly from one leader that is always brought up, the small brand loses all the same, and this study cannot tell the two apart.",
         "list": "The list of companies was written by an AI before any answer, and the names that it lacked change the label. The gap should not be used.",
         "hardly": "A competitor was so rare that no comparison was possible. When a buyer names a brand, these systems hardly ever bring up another one in a short answer. The open question is where others can come in.",
         "nearly": "A competitor came up so often that no comparison was possible. When a buyer names a brand, these systems bring in another one, whichever brand it is."}[k]
    x = theory(res)
    t += "\n\n" + ("The theory behind this program says that AI makes the disadvantage of small brands worse. The registration fixed what this result means for it: " + quote(" ".join(x)) if x else "For the theory behind this program, which says that AI makes the disadvantage of small brands worse, the result settles nothing.")
    t += "\n\n" + quote(S.NOTE)
    return t + "\n\nFor a brand manager, in the words of the registration: " + quote(" ".join(advice(res))) + "\n\n" + P_LIMIT


def worlds():
    rows = {r["made_up_ai"]: r for r in json.loads((K.DESIGN / "made_up_ais_v1_02.json").read_text(encoding="utf-8"))["rows"]}
    keep = ("hardly ever names a rival", "names one often, whoever is asked about", "the mere mention of a name brings up others, nearly every time", "drops the names of leaders into any answer", "goes along with her only if the brand is famous", "lose clearly more", "one model does it clearly, two don't", "goes by how much people like the brand", "names others when a brand serves some states only", "less known brands lose less")
    say = lambda n: cap({"lose clearly more": "less known brands lose clearly more"}.get(n, n)).replace("don't", "do not").replace("goes along with her", "agrees with the asker")      # noqa: E731
    return "\n".join(f"| {say(n)} | {rows[n]['gap']:.0f} | " + " | ".join(f"{rows[n][x]:.0f}" for x in ("CONFIRMED", "UNDETERMINED", "FALSIFIED", "NOTHING TO COMPARE")) + " |" for n in keep).replace("| -0 |", "| 0 |").replace("| -", "| " + T.MINUS)


def appendix(res):
    """Two tables, a page each: one table of 49 rows would run off the page."""
    st, bs = res.key in STOPS, res.rows or B.brands()
    if st:
        t = "\\clearpage\n\n# Appendix. The 49 brands {-}\n\nKnown is the average rating from 1 to 7 in the survey. A brand is famous from 5.0.\n\n"
        head, rows = "| Kind | Brand | Known |\n|:-----------------------|:---------------------------------|---:|\n", [f"| {cap(b['kind'])} | {b['name']} | {float(b['known']):.1f} |" for b in bs]
    else:
        t = "\\clearpage\n\n# Appendix. Every brand {-}\n\nAnswers that bring up a competitor, of 18 at most. The last column has the company named most often, with the number of answers, if any was named at least twice. No row is a test, and no row is a statement about a company or its products.\n\n"
        head, rows = "| Kind | Brand | Known | With a competitor | Named most |\n|:-------------|:------------------|-----:|---------:|:-------------------------|\n", [f"| {cap(r['kind'])} | {r['name']} | {float(r['known']):.1f} | {r['named_a_competitor']} of {r['answers']} | {r['who'] or 'none'} |" for r in bs]
    cut = next(i for i, b in enumerate(bs) if i > 20 and b["kind"] != bs[i - 1]["kind"])      # between two kinds of business
    return t + head + "\n".join(rows[:cut]) + "\n\n\\clearpage\n\n" + head + "\n".join(rows[cut:])


def blocks(res):
    return {"ABSTRACT": abstract(res), "RESULTS": results(res), "DISCUSSION": discussion(res), "WORLDS": worlds(), "APPENDIX": appendix(res), "REFERENCES": T.references(REG), "QUESTIONS": "\n".join(f"{i}. \"{q}\"" for i, q in enumerate(QUESTIONS, 1)), "WRITERS": WRITERS,
            "ORDER": ("The first step ended the study. " if res.early else "The first step passed its check. ") + "The models were sent {{sent}} questions in all, which cost ${{cost}}." + ("" if res.early else " The scorer ran once, and a second scorer with other code had to agree to 0.001 before anything was published."),
            "DECLARATIONS": T.declarations(REG, "Another session of the same model wrote the texts of this paper for every possible ending on December 25, 2026, before the lock and before any answer. A program chose among them and put in the figures.")}


if __name__ == "__main__":
    T.run(sys.modules[__name__])
