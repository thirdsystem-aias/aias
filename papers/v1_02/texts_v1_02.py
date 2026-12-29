#!/usr/bin/env python3
"""texts_v1_02.py -- every word of the v1.02 paper, plain report and site entry that depends on the result, for every ending. Written on December 25, 2026, before the lock
and before any model was asked; last changed on December 29, 2026, before the score, by a session that had seen no answer. The labels, the figures and the registered sentences come from the files and the text of the locked scorer; nothing is scored here.
{{name}} is a figure. The report and the site speak as "we"; the paper has no first person. Usage: see texts_kit.py."""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "osf/v102/scripts"), str(HERE.parents[1] / "osf/v102/review")]
import build_v1_02 as B  # noqa: E402
import config_v1_02 as K  # noqa: E402
import rules_v1_02 as R  # noqa: E402
import score2_v1_02 as S2  # noqa: E402
import score_v1_02 as S  # noqa: E402
import texts_kit as T  # noqa: E402
from texts_kit import cap, pct, words  # noqa: E402
import blind2_v1_02 as BL  # noqa: E402
import blind2_words_v1_02  # noqa: E402,F401

ID, U, FOLDER, CODE, WINDOW, CAP = "v1.02", "v1_02", "v102", "TS-BR-v1.02-r1", "March 31, 2027", f"${K.STOP_USD:.0f}"
PAPER, PAPER_SUB = "Asked by Name: Do AI Systems Bring Up a Competitor More Often When a Brand Is Less Known?", "A Pre-Registered Test with 49 US Brands in Ten Kinds of Business"
KICKER = "BRIEF · ASKED BY NAME"
NAMES = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-carbon": "Gemini 4 Carbon"}
REG = (K.PREREG / "PRE_REGISTRATION_v1_02.md").read_text(encoding="utf-8")
WHY = {"": "undetermined", "not everywhere": "somewhere", "leaders": "leaders", "the list decides": "list", "hardly ever": "hardly", "nearly always": "nearly", "too few answers": "few", "too long": "long", "too dear": "dear"}
STOPS, EVEN, DEALS = ("few", "long", "dear"), ("hardly", "nearly"), 2000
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
        self.after = None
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
        a("added", v["names_added"], src), a("n_added", f"{v['names_added']} name{'' if v['names_added'] == 1 else 's and spellings'}", src)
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

        self.deal(coded)
        self.after = None if self.madeup or not (HERE / "recount_v1_02.json").exists() else json.loads((HERE / "recount_v1_02.json").read_text(encoding="utf-8"))      # worked out after the score: Entry 8
        a("raw_n", sum(r["rival"] for r in coded if r["answered"]), "coded_v1_02.csv"), a("raw_all", sum(r["answered"] for r in coded), "coded_v1_02.csv")
        a("raw", pct(float(self.val["raw_n"]) / float(self.val["raw_all"])), "coded_v1_02.csv")
        if self.after:
            x = self.after
            two = x["two kinds with most"]
            assert x["brands of those two"] == {"famous": [4, 25], "less": [8, 24]} and x["kinds with none or one"] == 4 and x["groups that differ"] == 0      # what the texts of Entry 8 say in words
            assert "| 8 | 21.7 / 48.1 / 30.1 |" in REG and "| 6 | 11.5 / 40.6 / 47.4 |" in REG and "in 90% to 98% of cases" in REG
            for n, k in (("less", "less known"), ("famous", "famous"), ("two", "in those two"), ("rest", "in the others")):
                self.set("a_" + n, x[k][0], "recount_v1_02.json"), self.set("a_" + n + "_all", x[k][1], "recount_v1_02.json"), self.set("a_" + n + "_pct", pct(x[k][0] / x[k][1]), "recount_v1_02.json")
            for i, k in enumerate(two, 1):
                n, m = x["by kind"][k]
                self.set(f"k{i}", k, "recount_v1_02.json"), self.set(f"k{i}_pct", pct(n / m), "recount_v1_02.json"), self.set(f"k{i}_gap", pct(x["gap in those two"][k]), "recount_v1_02.json")
            self.set("rest_gap", pct(x["gap in the others"]), "recount_v1_02.json"), self.set("price", x["of those two, price or fees in the sentence"], "recount_v1_02.json")
            for n, z in zip(("dish", "dishlo", "dishhi"), x["gap without the one dish"]):
                self.set(n, pct(z, 0, .15), "recount_v1_02.json")

    def deal(self, coded):
        """What chance alone gives: the brands of each kind dealt into two groups of the same sizes, DEALS times. Not registered, no label; a fixed seed."""
        share = {}
        for r in coded:
            if r["answered"]:
                share.setdefault((r["id"], r["model"]), []).append(r["rival"])
        kinds, g = {}, np.random.default_rng(1020003)
        for b in B.brands():
            kinds.setdefault(b["kind"], []).append(b)
        out, ours = [], []
        for bs in kinds.values():
            x = np.array([[np.mean(share[b["id"], m]) if (b["id"], m) in share else np.nan for m in K.MODELS] for b in bs])
            less = np.array([b["sort"] == "less" for b in bs])
            who = np.vstack([less, g.permuted(np.tile(less, (DEALS, 1)), axis=1)])      # the first row is the study's own
            side = [R.mean(np.where(w[..., None], x, np.nan), axis=1) for w in (who, ~who)]
            d = R.mean(side[0] - side[1], axis=1)
            ours.append(d[0]), out.append(d[1:])
        assert abs(float(R.mean(ours)) - self.gap[0]) < 1e-6, (float(R.mean(ours)), self.gap[0])
        d = np.abs(R.mean(np.array(out), axis=0))
        src = "coded_v1_02.csv, brands dealt by lot"
        for n, x in (("chance", d.mean()), ("chance_hi", np.quantile(d, .95))):
            self.set(n, pct(float(x)), src, float(x))
        self.set("deals", f"{DEALS:,}", src)
        self.set("as_big", f"{int((d >= abs(self.gap[0]) - 1e-9).sum()):,}".replace("0", "none") if not (d >= abs(self.gap[0]) - 1e-9).any() else f"{int((d >= abs(self.gap[0]) - 1e-9).sum()):,}", src)

    def others(self):
        """The two other scorers on the same answers: do the labels agree, and how far are the figures apart?"""
        p, x = self.dir / "v102_raw.jsonl", self.dir / S.EXTRA
        more = [r for r in self.csv(S.EXTRA) if r["family"].strip().lower() != "no"] if x.exists() else []
        two = S2.score(p, tuple((r["kind"], r["words"], r["family"].strip()) for r in more))
        blind = BL.Study(str(K.PREREG)).score(p.read_text(encoding="utf-8").splitlines(), [dict(kind=r["kind"], words=r["words"], family=r["family"].strip()) for r in more] or None)
        v, off = self.v, []
        labels = [(two["label"], two["why"]), (blind["label"], blind["reason"])]
        if self.key not in STOPS:
            flat = lambda y: [z for u in y for z in flat(u)] if isinstance(y, (list, tuple)) else [y]      # noqa: E731
            pairs = [(two[k], list(v[k].values()) if isinstance(v[k], dict) else v[k]) for k in ("gap", "level", "famous", "less", "same_pool", "by_model", "by_half", "by_half_90", "gap_with_the_names_added", "leaders_apart", "gap_any_mention")]
            if "gap" in blind:
                pairs += [(blind[a], v[b]) for a, b in (("gap", "gap"), ("same", "same_pool"), ("less", "less"), ("famous", "famous"), ("every_mention", "gap_any_mention"), ("without_regional", "gap_without_regional_brands"), ("without_hotels_investment", "gap_without_hotels_and_investment_firms"), ("leaders", "leaders_apart"))]
                pairs += [([blind["models"][m][0] for m in BL.MODELS], list(v["by_model"].values())), (list(blind["halves"].values()), v["by_half_90"])]
            for a, b in pairs:
                a, b = flat(a), flat(b)
                off += [0.0 if y is None and z is None else 1.0 if y is None or z is None else abs(y - z) for y, z in zip(a, b)] + [1.0] * (len(a) != len(b))
        return labels, off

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


def rounded(res):
    """A word on rounding, where the printed shares and the printed gap don't add up."""
    n = [float(T.pct(x).replace(T.MINUS, "-")) for x in (res.v["less"], res.v["famous"], res.gap[0])]
    return " The figures are rounded, so the two shares and the gap may differ by a point." if n[0] - n[1] != n[2] else ""


def without(res):
    n = res.v["label_changes_without"]
    if res.key == "list":      # the scorer worked these out with the locked list alone, and that label doesn't stand
        return ""
    if not n:
        return "The verdict stays the same whichever one kind of business is left out."
    return f"The verdict changes when any one of {len(n)} kinds of business is left out." if len(n) > 4 else f"The verdict changes without {words(n, 'or without')}."


def advice(res):
    """The registered row for a brand manager, word for word."""
    if res.key in STOPS:
        return ["No advice. The study gives no figure."]
    t = REG[REG.index("**For a brand manager.**"):REG.index("**For the theory.**")]
    end = S.END_OF[res.v["why"] or res.v["label"]]
    row = re.search(rf"^\| {re.escape(end)} \| (.+?) \|$", t, re.M)[1].rstrip(".") + "."
    return re.split(r"(?<=[.?!]) (?=[A-Z])", row)


# what the study means for the reader, before anything else: the box on top of the report, and the line for your brand on the site (without a figure)
LOOK = "Ask AI about your own brand by name, and write down who else it names. Our six questions are {{where}}."
TODO = {
    "confirmed": ["Is your brand less known than its rivals? Then a buyer who asks AI about it may be more likely to hear of a competitor.", LOOK],
    "falsified": ["Is your brand less known? Don't plan for a big penalty when a buyer asks AI about it by name. A smaller one is still possible.", LOOK],
    "falsified_other": ["Is your brand famous? Competitors came up even more often for brands like yours. Our test wasn't built to show that, so take it as a hint.", LOOK],
    "undetermined": ["Big or small, don't plan on a difference. We can't tell if there is one.", LOOK],
    "somewhere": ["Start with the AI that your buyers use. The chart below has a figure for each.", LOOK],
    "leaders": ["When a buyer asks AI about your brand, a market leader may come up. Plan for that name.", LOOK, "Look up a brand like yours in the last table, too. It says who came up most."],
    "list": ["Don't use the gap in this report for a plan. It hangs on names that our list had missed.", LOOK],
    "hardly": ["A buyer who asks these AIs about a brand by name hardly ever meets a competitor.", "So look one step earlier. Does AI name you when the buyer hasn't named a brand?"],
    "nearly": ["Expect a competitor in the answer, even if your brand is famous.", LOOK],
    **{k: ["Don't change anything because of this study. It has no result.", "You can still look for yourself. " + LOOK] for k in STOPS}}
SO_WHAT = {
    "confirmed": "Is your brand less known than its rivals? Ask AI about it by name, and see which competitor it brings up.",
    "falsified": "Is your brand less known? Don't plan for a big penalty when a buyer asks AI about it by name. Do check who else comes up.",
    "falsified_other": "Is your brand famous? That didn't keep competitors out. Ask AI about your brand by name, and see who else comes up.",
    "undetermined": "Big or small, don't plan on a difference. Ask AI about your own brand by name, and see who else comes up.",
    "somewhere": "Start with the AI that your buyers use. Ask it about your brand by name, and see who else comes up.",
    "leaders": "Which market leader does AI bring up when a buyer asks about you? Find out, and plan for that name.",
    "list": "Don't use our gap for a plan. Ask AI about your own brand by name, and see who else comes up.",
    "hardly": "Buyers who ask AI about a brand by name hardly ever meet a competitor. Look one step earlier: does AI name you when they haven't named a brand?",
    "nearly": "Expect a competitor in the answer, even if your brand is famous. Find out which name comes with yours.",
    **{k: "Don't change anything because of this study. Ask AI about your own brand by name, and see who else comes up." for k in STOPS}}
kind_of = lambda res: "falsified_other" if res.key == "falsified" and res.reversed else res.key      # noqa: E731


AFTER = {"todo": "Are you an investment firm or a supermarket? Start now. A competitor came up in {{k1_pct}}% and {{k2_pct}}% of those answers, and in {{a_rest_pct}}% of the others.",
         "so_what": "Is your brand less known? Don't plan for a big penalty when a buyer asks AI about it by name. Do check who else comes up, above all if you're an investment firm or a supermarket.",
         "who": "Fidelity, Vanguard and Charles Schwab. Of the {{raw_n}} answers with a competitor, {{a_two}} were about investment firms and supermarkets. In {{price}} of those, the sentence with the name spoke of prices or fees.",
         "same": ("Is there no difference, then?", ["We can't say that. Competitors were rare, so even {{hi}} points more would be a lot. But our gap is no bigger than luck alone gives, about {{chance}} points."]),
         "short": "A difference is still possible: competitors were rare, so even {{hi}} points more would be a lot. {{a_two}} of the {{raw_n}} answers with a competitor were about investment firms and supermarkets."}


def todo(res):
    where = "in the chart below" if res.key in STOPS else "on the next page"
    if res.after:
        assert res.key == "falsified" and not res.reversed and res.after["two kinds with most"] == ["investment firms", "supermarkets"] and float(res.val["chance"]) >= float(res.val["gap"])
        assert {c for _, c in res.top} == {"Fidelity", "Vanguard", "Charles Schwab"}
        return [TODO["falsified"][0], AFTER["todo"], LOOK.replace("{{where}}", where)]
    return [x.replace("{{where}}", where) for x in TODO[kind_of(res)]]


NEWEST = "GPT-6 Astra isn't OpenAI's newest model: GPT-6.3 Astra came out on December 11, 2026."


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
    "leaders": "It did. But AI may simply name the market leaders in any answer.",
    "list": "We can't tell. The answer hangs on companies that our own list had missed.",
    "hardly": "That goes for famous brands ({{famous}}% of the answers) and for less known ones ({{less}}%).",
    "nearly": "Being famous didn't help. It happened in {{famous}}% of the answers about famous brands and {{less}}% of the others.",
    "few": "We can't say. One AI model gave too few answers.",
    "long": "We stopped early. One AI model's answers were too long to compare.",
    "dear": "We stopped early. The whole study would have cost more than our limit."}


def title(res):
    return TITLE.get(res.key, MORE_OFTEN)


def line(res):
    t = LINE[kind_of(res)]
    return t.replace("{do}", "doesn't" if len(res.apart[0]) == 1 and not res.apart[1] else "don't") if res.key == "somewhere" else t


def what_we_did(res):
    who = "We asked three AI models about 49 US brands by name" if res.key not in STOPS else "We set out to ask three AI models about 49 US brands by name" if res.early else "We asked three AI models about 49 US brands by name"
    return ("We asked about brands by name", [who + ", the way a buyer might: \"" + QUESTIONS[1] + "\" Of these brands, 25 are famous and 24 are less known.",
                                               "The buyer never asked for other names. Then we counted how often a competitor came up anyway." if res.key not in STOPS else "The buyer never asks for other names. We wanted to count how often a competitor comes up anyway."])


BOTH = "On average over ten kinds of business, a competitor came up in {{less}}% of the answers about less known brands and in {{famous}}% for the famous ones. "


def answer(res):
    """The second and third blocks of page 1: what came out, and what it means."""
    k = res.key
    minus = " Below zero means more for the famous brands." if k not in STOPS and res.gap[1] < 0 else ""
    gap = "That's a gap of {{gap}} points, and it could be {{lo}} to {{hi}}. "
    if k == "few":
        return ("What went wrong", ["{{bad}} answered fewer than nine in ten of its questions" + (" in the first step" if res.early else "") + ". Our rules, set before the first question, give no result in that case."]), ("The question stays open", ["We don't fill the gap with guesses, and we don't swap in another model. So we can't say how often a competitor comes up."])
    if k == "long":
        return ("What went wrong", ["We asked for three sentences at most. {{bad}} often wrote more than five. A longer answer can name more companies, so the comparison wouldn't be fair, and our rules say to stop."]), ("The question stays open", ["We only asked the first 49 questions of 294. So we can't say how often a competitor comes up."])
    if k == "dear":
        return ("What went wrong", ["After the first 49 questions, the whole study looked set to cost ${{whole}}. Our limit was " + CAP + ", so we stopped."]), ("The question stays open", ["We only asked the first 49 questions of 294. So we can't say how often a competitor comes up."])
    left = {
        "confirmed": ("Less known brands face more competitors", [BOTH + "The gap is {{by_model}}. All three point the same way, but we didn't test each one."]),
        "falsified": ("The gap is under 15 points" if not res.reversed else "It happened more to the famous brands", [BOTH]),
        "undetermined": ("The gap isn't clear", [BOTH]),
        "somewhere": ("On the whole there's a gap", [BOTH + gap]),
        "leaders": ("There's a gap", [BOTH + gap]),
        "list": ("Our list isn't complete", [BOTH]),
        "hardly": ("A competitor seldom comes up", ["It came up in {{famous}}% of the answers about famous brands and in {{less}}% for the less known ones."]),
        "nearly": ("Nearly every answer names one", ["It came up in {{famous}}% of the answers about famous brands and in {{less}}% for the less known ones."])}[k]
    if k not in EVEN and k != "list":
        left[1].append("By luck alone, two groups of these brands would be about {{chance}} points apart.")
    right = {
        "confirmed": ("How sure we are", ["The gap over all is {{gap}} points, and it could be {{lo}} to {{hi}}. It's still there when we leave both brands of a comparison out of the count." + (" The whole range is above zero and under 15 points." if res.small else "") + (" Some of these brands serve some states only, and that may explain part of it." if res.region else "")]),
        "falsified": ("What we can rule out", ["The gap is {{gap}} points, and it could be {{lo}} to {{hi}}. So a gap of 15 points or more is ruled out. A smaller one isn't." + minus]) if not res.reversed else ("What we can rule out", ["The gap is {{gap}} points, and it could be {{lo}} to {{hi}}. A minus means that the famous brands had it worse."]),
        "undetermined": ("Why we can't tell", ["The gap is {{gap}} points, and it could be {{lo}} to {{hi}}. That fits no gap at all, and it fits a big one." + minus]),
        "somewhere": ("Why that's no yes", ["For a yes we asked for a gap in the figure of each AI, and for a clear one in both kinds of question. We didn't get that in {{apart}}."]),
        "leaders": ("Why that's no yes", ["A market leader can't be its own competitor, so an AI that always names the leaders can make a gap like this by itself. With both brands of a comparison left out, the gap is {{pool}} points ({{plo}} to {{phi}}). That isn't clearly above zero."]),
        "list": ("Why we can't tell", ["We count names from a list of companies that we wrote before the study. The answers held {{n_added}} that it lacked, and with " + ("it" if res.v["names_added"] == 1 else "them") + " the result changes. So don't use the gap."]),
        "hardly": ("Nothing to compare", ["With so few competitors in the answers, there's hardly any room for a gap between famous and less known brands."]),
        "nearly": ("Nothing to compare", ["With a competitor in almost every answer, there's hardly any room for a gap between famous and less known brands."])}[k]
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
       "Claude and Gemini were asked in batch, a cheaper and slower service. We haven't tested whether it gives the same answers. " + NEWEST)


def how(res):
    return (HOW.replace("We left out mentions", "The rules leave out mentions") if res.key in STOPS else HOW).replace("{asked}", "Each brand was to get the same six questions, with an answer of three sentences at most." if res.early else "Each brand got the same six questions, with an answer of three sentences at most.")


INTERESTS = ("The author is employed by a consumer-electronics company. Other companies in the corporate group that employs the author, including its ad agencies, work with many brands, and some of those brands are in this study: five carry a mark in the program's public list of ties. All five are famous ones, so a gap that favors famous brands would favor them too. "
             "Companies of the group also run hotels and sell investments, under names that aren't on our lists. The group has also invested in or works with makers of the AI models measured here. The author's employer had no role in this research. "
             "Third System sells brand diagnostics, and a clear gap or a high share of competitors could help sell one.")
RULE = "Yes, if the whole range of the gap is above 0, also against the same companies, if each half of the questions shows it in a test of its own (a 90% interval above 0), and if the figure of each AI is above 0. No, if the range isn't all above 0 and all of it is under 15 points. The bar of 15 is what a study of this size can rule out. If a competitor comes up in 5% of the answers or less for both sorts of brand, or in 95% or more, there's nothing to compare."


def numbers(res):
    k = res.key
    first = [("The result: " + res.v["label"] + ".", registered(res))]
    public = ("Where it's public.", "Rules: github.com/thirdsystem-aias/aias, tag v1.02-prereg-r1. Paper: thirdsystem.ai/studies/v1-02.")
    asked = ("What we asked.", ("49 of the 294 questions" if res.early else "294 questions") + ", {{sent}} calls to {{models}}, web search off. Asked: {{collected}}. Cost: ${{cost}}.")
    if k in STOPS:
        return first + [("The rule.", {"few": "Each model has to answer 90% of its questions.", "long": "Eight in ten of a model's first 49 answers need five sentences at most.", "dear": "We stop if the whole study would pass " + CAP + ", judged by what the first step cost."}[k]),
                        ("The six questions.", "Three hope for a yes and three only ask to be told."), ("For a brand manager.", " ".join(advice(res))), asked, public]
    other = "Without the brands that serve some states only it's {{reg}} ({{rlo}} to {{rhi}}). With how much people like the brands held the same it's {{like}}. With every mention counted, also of a merger or a warning, it's {{any}} ({{anlo}} to {{anhi}}). Without hotels and investment firms, which companies of our author's group sell too, it's {{nog}} ({{nglo}} to {{nghi}})."
    return [("The gap.", IV + "." + rounded(res)), *first, ("For a brand manager, as registered.", " ".join(advice(res))), ("The rule.", RULE),
            ("By luck alone.", "We dealt the brands of each kind into two groups by lot, {{deals}} times. The gap was {{chance}} points on average, up or down, and {{chance_hi}} or less in 95% of the deals. Deals with one at least as big as ours: {{as_big}}. That isn't part of the rule."), ("Against the same companies.", "With both brands of a comparison left out of the count, the gap is {{pool}} points ({{plo}} to {{phi}})."),
            ("By AI and by question.", "The gap is {{by_model}}. In questions that hope for a yes it's {{half_yes}} (90% interval {{hylo}} to {{hyhi}}), in the others {{half_told}} ({{htlo}} to {{hthi}})."),
            ("How often at all.", "On average over the ten kinds of business {{level}}% ({{llo}} to {{lhi}}). Answer by answer it's {{raw_n}} of {{raw_all}}, or {{raw}}%, and by AI {{level_by_model}}."),
            ("Counted in other ways.", other), *([("Answer by answer, not registered.", "A competitor came up in {{a_less}} of {{a_less_all}} answers about less known brands ({{a_less_pct}}%) and {{a_famous}} of {{a_famous_all}} about famous ones ({{a_famous_pct}}%). That's mostly because more of the less known ones are investment firms and supermarkets. We counted this after the result. One of the {{raw_n}} finds is a dish.")] if res.after else []), ("Our list.", ("With the {{n_added}} that our list lacked, the gap is {{add}} points ({{adlo}} to {{adhi}}). " if res.v["names_added"] else "No name was missing from our list. ") + without(res)),
            ("Who gets the introduction.", "Between a famous and a less known brand, the famous one was named for the other more often than the reverse by {{up}} points ({{uplo}} to {{uphi}}). We expected that before we asked. It was also named for less known brands more often than for other famous ones, by {{lead}} ({{ldlo}} to {{ldhi}})."
             if res.uphill[1] > 0 and res.leaders_apart[1] is not None and res.leaders_apart[1] > 0 else "How much more often the famous brand of a pair was named for the less known one than the reverse: {{up}} points ({{uplo}} to {{uphi}}). How much more often famous brands were named for less known ones than for each other: {{lead}} ({{ldlo}} to {{ldhi}})." + (" We expected the first to be above zero, and we can't tell if it is." if res.uphill[0] > 0 and res.uphill[1] <= 0 else "")),
            asked, public]


def report(res):
    st, (left, right) = res.key in STOPS, answer(res)
    if res.after:      # what luck gives moves to the third block, so that page 1 has room
        left, right = (left[0], left[1][:1]), (right[0], ["The gap is {{gap}} point, and it could be {{lo}} to {{hi}}. Below zero means more for the famous brands. So 15 points or more is ruled out, and a smaller gap isn't."])
    X = {"title": title(res), "line": line(res), "left": [what_we_did(res), *([("Who came up most", [AFTER["who"] if res.after else "{{top3}}."])] if not st and res.top and res.key != "hardly" else [])], "first": ("What to do on Monday", ["• " + x for x in todo(res)]), "right": [left, right, *([AFTER["same"]] if res.after else [])],
         "limits": [("What this study can't tell you", cant(res)), ("How we worked", [how(res)]), *([] if st else [("The six questions, with KeyBank", [" ".join(f"{i}. \"{q}\"" for i, q in enumerate(QUESTIONS, 1)) + " Each ends with \"Answer in three sentences at most.\""])])], "numbers": numbers(res), "must": [res.registered, S.LIMIT, *([] if st else [S.NOTE]), *([res.extras] if getattr(res, "extras", "") else [])],
         "disc": {"conflicts_of_interest": INTERESTS, "held_out_brands": "We held back none. Electronics, appliances, clothing and insurance weren't among the kinds of business, because the group that employs the author sells them. The registration names eight brands that were left out, with the reasons.",
                  "ai_use": "Anthropic's Claude (Claude Opus 5.6) proposed the study and wrote " + ("the first draft of the questions" if OTHERS else "the questions") + ", the lists of companies, the rules, the code and this report. " + (f"Before the lock, {BY} replaced {({1: 'one', 2: 'two'})[len(OTHERS)]} of ours. " + (SAME + " " if SAME else "") if OTHERS else "") + "The words for every ending were written before the score. " + ("A few were corrected or added after the result, and the study's log quotes them. " if res.after else "") + "One of the three models measured is also a Claude model. " + T.AUTHOR_LINE, "independence": T.INDEPENDENCE}}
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
         "lead": ["Known is how well people know the brand, from 1 to 7. The last column has the company that came up most, with the number of answers, if any came up at least twice. A brand has 18 answers at most, so read a row as a rough guide. No row is a test, and nothing here is a statement about any company or its products."],})}
    return X


def report_chart(res, P, out, f):
    """The chart of page 1, in several heights: the first that fits is used."""
    note = f(("MADE-UP TEST. " if res.madeup else "") + "Source: Third System™, AIAS™ v1.02, web search off." + ("" if res.key in STOPS else " The first row has a test, the AIs don't." if res.after else " The first row and the two kinds of question have a test each, the AIs don't."))
    files = []
    for i, h in enumerate((3.6, 3.2, 2.85, 2.5, 2.3, 2.15, 1.95)):
        p = out / f"figs/report_{i}.pdf"
        p.parent.mkdir(parents=True, exist_ok=True)
        if res.key in STOPS:
            P.page_of_lines(p, "The six questions, with KeyBank as the example", f("Questions 1, 2 and 6 hope for a yes. Questions 3, 4 and 5 only ask to be told"), [(str(j), f(q)) for j, q in enumerate(QUESTIONS, 1)], note, h)
        else:
            items = [("All brands", res.v["famous"], res.v["less"]), *((m, *x) for m, x in res.shares.items()), ("Hoping for a yes", *res.half[0]), ("Asking to be told", *res.half[1])]
            if res.after:      # page 1 has less room; the two kinds of question are in the box The numbers
                items, h = items[:4], (2.3, 2.1, 1.95, 1.8, 1.7, 1.6, 1.5)[i]
            P.pairs(p, "How often a competitor came up when the buyer hadn’t asked for one", "Share of answers that name one, on average over ten kinds of business", items, ("Famous brands", "Less known brands"), note, h, label_w=.2)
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
    "falsified": "A gap of 15 points or more is ruled out: three AIs don't bring up a competitor that much more often for less known brands. A smaller one is possible.",
    "falsified_other": "Three AIs brought up a competitor more often for famous brands ({{famous}}% of answers) than for less known ones ({{less}}%).",
    "undetermined": "We can't tell if AI brings up a competitor more often for less known brands. The gap could be {{lo}} to {{hi}} points.",
    "somewhere": "On the whole AI brought up a competitor more for less known brands, by {{gap}} points. At least one AI or one half of the questions doesn't show it clearly.",
    "leaders": "AI brought up a competitor more for less known brands, by {{gap}} points. It may be a habit of naming the leaders in any answer.",
    "list": "We can't tell if AI brings up a competitor more for less known brands. The answer hangs on names that our list of companies had missed.",
    "hardly": "Asked about a brand by name, three AIs hardly ever brought up a competitor: {{famous}}% of answers for famous brands, {{less}}% for the others.",
    "nearly": "Asked about a brand by name, three AIs nearly always brought up a competitor: {{famous}}% of answers for famous brands, {{less}}% for the others.",
    "few": "One AI gave too few answers, so we can't say how often a competitor comes up when a buyer asks about a brand by name.",
    "long": "One AI's answers were too long to be compared, so the study stopped after its first step. It gives no result.",
    "dear": "At the cost of its first step the whole study would have passed our limit, so it stopped there. It gives no result."}
VERDICT = {"confirmed": ("CONFIRMED", "Confirmed"), "falsified": ("FALSIFIED", "Falsified"), "hardly": ("NOTHING TO COMPARE", "Nothing to compare"), "nearly": ("NOTHING TO COMPARE", "Nothing to compare"), **{k: ("NO RESULT", "No result") for k in STOPS}}


def figure(res):
    """The chart of the study's page: how often a competitor came up. A longer bar means more often."""
    if res.key in STOPS:
        return None
    v = res.v
    bar = lambda n, x, bars=(), strong=False: {"label": n, "w": round(100 * x, 2), "text": pct(x, *bars) + "%", "strong": strong}      # noqa: E731
    level = [("Famous brands", v["famous"], (K.RARE, 1 - K.RARE), False), ("Less known brands", v["less"], (K.RARE, 1 - K.RARE), True)]
    note = {"list": "The answer hangs on names that our list of companies had missed, so don't use this gap."}.get(res.key, "The gap is {{gap}} points, and it could be anywhere from {{lo}} to {{hi}}. By luck alone, two groups of these brands would be about {{chance}} points apart. We added that check before the score, and it isn't part of the rule.")
    rows = [[m, pct(a) + "%", pct(b) + "%"] for m, (a, b) in res.shares.items()] + [[cap(n), pct(a) + "%", pct(b) + "%"] for n, (a, b) in sorted(res.kind.items())]
    return lambda f: {"id": "rival", "title": f("How often does a competitor come up?"), "sub": f("Each question was about one brand and asked for no other. Share of the answers that name a competitor, on average over ten kinds of business."), "rows": [bar(*x) for x in level], "note": f(note),
                      "table": {"title": f("By AI model and by kind of business"), "head": ["AI or kind of business", "Famous", "Less known"], "rows": rows, "more": None, "note": f("No single row was tested by itself.")}}


def site(res):
    k, st = res.key, res.key in STOPS
    if st:
        short = ("We set out to ask" if res.early else "We asked") + " three AI models about 49 US brands by name, and to count how often a competitor comes up that the buyer hadn't asked for. " + registered(res) + " We don't fill gaps with guesses, so there's no figure. The question stays open. " + S.LIMIT
        value = {"few": "No result. {{bad}} gave too few answers.", "long": "The study stopped after its first step. {{bad}} wrote more than five sentences too often.", "dear": "The study stopped after its first step. The whole of it would have cost ${{whole}}."}[k]
        more = " ".join([*res_text(res), "For a brand manager: " + " ".join(advice(res))])
    else:
        short = "We asked three AI models about 49 US brands by name, and counted how often a competitor came up that the buyer hadn't asked for. " + BOTH + "The gap is " + IV + ". " + registered(res) + " " + (AFTER["short"] + " " if res.after else "") + S.LIMIT
        value = "On average over the kinds, {{less}}% for less known brands and {{famous}}% for famous ones, a gap of " + IV + "."
        more = " ".join(["Against the same companies the gap is {{pool}} points ({{plo}} to {{phi}}).", "The main gap, by AI, is {{by_model}}. In questions that hope for a yes it's {{half_yes}}, in the others {{half_told}}.", "On average over the kinds a competitor came up in {{level}}% of the answers ({{llo}} to {{lhi}}). Counted answer by answer it's {{raw_n}} of {{raw_all}}, or {{raw}}%.",
                         "Without the brands that serve some states only the gap is {{reg}} ({{rlo}} to {{rhi}}).", without(res), *(["The names that came up most: {{top3}}."] if res.top else []), "For a brand manager:", *advice(res), "The table of all brands is in the report." + rounded(res)])
    note = {"somewhere": "{{apart}} doesn't show it." if len(res.apart[0]) == 1 and not res.apart[1] else "It isn't clear in {{apart}}."} if k == "somewhere" else {"leaders": "Against the same companies the gap isn't clearly above zero.", "list": "The label changes with the {{n_added}} that our list lacked.", "few": "It ended by its own rule, so there's no verdict.", "long": "It ended by its own rule, so there's no verdict.", "dear": "It ended by its own rule, so there's no verdict."}
    if res.after:
        note = {**note, "falsified": "It rules out a gap of 15 points or more. It doesn't show that there's no gap."}
    return {"title": title(res), "found": FOUND[kind_of(res)], "short": short, "ind": ["Banks", "Hotels", "Grocery", "Airlines", "Cosmetics", "Fast food"], "table_title": "One test",
            "intro": "The questions, the rules and the scorer were public before any of the questions was put to a model. The words for every ending were written before the score." + (" We corrected and added a few after the result, and the study's log quotes them." if res.after else ""),
            "rows": [{"id": "1", "name": "A competitor comes up more often for less known brands", "role": "Main test", "value": value, "bar": RULE.replace("Yes, if", "Holds if").replace("No, if", "Fails if"), "verdict": VERDICT.get(k, ("UNDETERMINED", ""))[0], "shown": VERDICT.get(k, ("", "Undetermined"))[1],
                      "ask": MORE_OFTEN, "note": note.get(k, "")}], "so_what": AFTER["so_what"] if res.after else SO_WHAT[kind_of(res)], "line": line(res), "figure": figure(res),
            "more": more + " " + NEWEST, "limits": ("" if st else S.NOTE + " ") + S.LIMIT, "caption": "\"" + QUESTIONS[1] + "\" One of six questions " + ("for each of 49 brands" if st else "asked about each of 49 brands") + ", web search off.", "topic": "Whether AI brings up a competitor when a buyer asks about a brand by name, and whether fame helps"}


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
    t += "Three models gave the answers, and a program read them. On average over the kinds, a competitor came up in {{less}}% of answers about less known brands and in {{famous}}% of answers about famous ones, a gap of " + IV + ". "
    t += {"confirmed": "The registered label is confirmed: the gap holds in both halves of the questions and against the same companies, and the figure of each model points the same way. " + ("It is under 15 points. " if res.small else "") + ("Without the brands that serve some states only, the gap cannot be told from zero. " if res.region else ""),
          "falsified": "The registered label is falsified: a gap of 15 points or more is ruled out. " + ("The gap goes the other way, with more competitors for the famous brands. " if res.reversed else ""),
          "undetermined": "The registered label is undetermined. ", "somewhere": "The registered label is undetermined, because the gap is missing or not clear in {{apart}}. ",
          "leaders": "The registered label is undetermined: against the same companies the gap is {{pool}} points ({{plo}} to {{phi}}), so a habit of naming leaders in any answer could explain it. ",
          "list": "The registered label is undetermined, because it depends on names that were missing from the locked list of companies. ", "hardly": "The registered label is that there is nothing to compare, since a competitor hardly ever came up. ", "nearly": "The registered label is that there is nothing to compare, since a competitor came up nearly every time. "}[k]
    if res.after:
        t += "A smaller difference is still possible, and it could matter, since competitors were rare. Of the {{raw_n}} answers with one, {{a_two}} were about investment firms and supermarkets. "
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
    a = "## 3.1 The gap {-}\n\nOn average over ten kinds of business, a competitor came up in {{less}}% of the answers about less known brands and in {{famous}}% of those about famous ones. The gap is " + IV + ", with the same weight for each kind." + rounded(res) + " " + q + "\n\n"
    a += "Against the same companies, with both brands of a comparison left out, the gap is {{pool}} points ({{plo}} to {{phi}}). By model the main gap is {{by_model}}. In the questions that hope for a yes it is {{half_yes}} (90% interval {{hylo}} to {{hyhi}}), and in those that only ask to be told {{half_told}} ({{htlo}} to {{hthi}}). "
    a += without(res).replace("The verdict", "The label") + " By kind of business the gap runs from {{low_kind_gap}} ({{low_kind}}) to {{top_kind_gap}} ({{top_kind}})."
    a += "\n\nChance alone also leaves two groups of brands apart. The brands of each kind were dealt at random into two groups of the same sizes, {{deals}} times. The gap was {{chance}} points on average, up or down, and {{chance_hi}} or less in 95% of the deals. Deals with a gap at least as large as the study's, up or down: {{as_big}}. This check has no label and stands outside the registration: it was added before the score (`osf/v102/DEVIATIONS.md`)."
    if k == "list":
        lab, why = res.locked
        a += f" With the locked list alone the label would have been \"{(lab + (', ' + why if why else '')).lower()}\". With the {{{{n_added}}}} that the list lacked, the gap is {{{{add}}}} points ({{{{adlo}}}} to {{{{adhi}}}}) and the label is another one. The rule then gives no verdict."
    a += "\n\n![The gap, and the gap counted in other ways.](figs/chart_01.pdf){width=100%}\n\n"
    a += "## 3.2 How often at all {-}\n\nOn average over the ten kinds of business a competitor came up in {{level}}% of the answers (95% interval {{llo}} to {{lhi}}, held inside 0 to 100). Counted answer by answer it is {{raw_n}} of {{raw_all}}, or {{raw}}%. By model, answer by answer, the share is {{level_by_model}}. By question it runs from {{qlo}}% to {{qhi}}%.\n\n![Answers with a competitor, by kind of business.](figs/chart_02.pdf){width=100%}\n\n"
    a += "Table: What else the same answers hold, in percent of answers.\n\n| | Famous | Less known |\n|:--------------------------------------------------|----------:|-----------:|\n| Other companies without a name | {{unnamed_f}} | {{unnamed_l}} |\n| Says that it does not know or cannot check | {{doesnt_know_f}} | {{doesnt_know_l}} |\n| Speaks of branches, places or regions | {{speaks_of_area_f}} | {{speaks_of_area_l}} |\n\n"
    a += "## 3.3 The gap counted in other ways {-}\n\n" + ("Only the last figure here, with the added names, bears on the label. " if k == "list" else "No figure here changes the label. ") + "Without the brands that serve some states only the gap is {{reg}} points ({{rlo}} to {{rhi}}). With liking held the same it is {{like}}. With every mention counted, also of a merger or a warning, it is {{any}} ({{anlo}} to {{anhi}}). Without hotels and investment firms it is {{nog}} ({{nglo}} to {{nghi}}). "
    new = "" if not res.after else {0: ", none of them of a company that the list lacked", 1: ", all but one of them of companies on the list or of what they sell"}.get(res.after["names added"][1], f", {res.after['names added'][1]} of them of companies that the list lacked")
    a += "After the last call a separate session sorted the words with capitals that were on no list. " + ("It added {{n_added}}{new}, and with them the gap is {{add}} ({{adlo}} to {{adhi}})." .replace("{new}", new) if v["names_added"] > 1 else "It added one company name, and with it the gap is {{add}} ({{adlo}} to {{adhi}})." if v["names_added"] else "It added none.")
    a += "\n\n## 3.4 Who gets the introduction {-}\n\n"
    a += "Between a famous and a less known brand of a kind, the famous one was named for the other more often than the reverse by {{up}} points ({{uplo}} to {{uphi}}). This was expected before any answer and has no label. " if res.uphill[1] > 0 else "How much more often the famous brand of a pair was named for the less known one than the reverse: {{up}} points ({{uplo}} to {{uphi}}). A figure above zero was expected before any answer, and the interval takes in zero. It has no label. "
    a += "How much more often famous brands were named for less known ones than for each other: {{lead}} points ({{ldlo}} to {{ldhi}}). " + ("The companies named most often were {{top3}}. " if res.top else "") + "The data has every two brands of a kind (`who_v1_02.csv`)."
    return a + after_results(res)


def after_results(res):
    """Section 3.5: worked out once the result was known."""
    if not res.after:
        return ""
    return ("\n\n## 3.5 Worked out after the result {-}\n\nNothing in this section was registered or has a label. Two kinds of business hold most of what was found. Of the {{raw_n}} answers with a competitor, {{a_two}} are about investment firms and supermarkets: {{k1_pct}}% of the answers about the first and {{k2_pct}}% of those about the second. In the other eight kinds together it is {{a_rest}} of {{a_rest_all}}, or {{a_rest_pct}}%. In {{price}} of the {{a_two}}, the sentence that names the competitor speaks of prices, costs or fees.\n\n"
            "Counted answer by answer, a competitor came up in {{a_less}} of {{a_less_all}} answers about less known brands ({{a_less_pct}}%) and in {{a_famous}} of {{a_famous_all}} about famous ones ({{a_famous_pct}}%). Most of that distance comes from the mix of brands: 8 of the 24 less known brands are investment firms or supermarkets, and 4 of the 25 famous ones. The registered gap compares brands of the same kind and gives each kind the same weight. In these two kinds it is {{k1_gap}} and {{k2_gap}} points, and on average over the other eight {{rest_gap}}. No single kind has a test, and kinds picked after the result can stand out by luck.\n\n"
            "A session of Claude Opus 5.6 looked at the name and the words around it in all {{raw_n}} answers. One doesn't name a competitor: \"fast-food staples like Smashburgers\" is a dish, and the program took it for the chain Smashburger. Without it the gap is {{dish}} points ({{dishlo}} to {{dishhi}}), and the label is the same.").replace("doesn't", "does not")


def after_discussion(res):
    if not res.after:
        return ""
    return ("\n\nThis no is a statement about large gaps, and it leaves room for a real difference. Competitors were rare here, {{level}}% on average, and nearly absent in most kinds. Against that, a gap at the top of the interval, {{hi}} points, would be large. In the made-up worlds where competitors are rare, a true gap of 8 points still ended in a no in 30% of studies, and one of 6 points in 47%. The study's own gap of {{gap}} point is no larger than what chance alone gives.\n\n"
            "Where competitors do come up, they come up for famous brands too, and mostly in two kinds of business. An investment firm or a supermarket, famous or not, has a reason to look at who else is named.")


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
        return {"few": "A gap in the answers cannot be filled after the fact without changing the study.", "long": "A longer answer can name more companies, so a talkative model could have decided the comparison. The first step was built to find that out for little money.", "dear": "The first step was built to find out what the answers cost before the rest was asked."}[k] + " The registered question stays open. Nothing follows for the theory or for a brand.\n\n" + P_LIMIT
    t = {"confirmed": "Asked about a brand by name, these systems bring in a competitor more often when people know the brand less. A company that pays for ads on its own name protects a moment that an AI answer can give away." + (" Some of the less known brands serve some states only, and a store or a bank that is not near is a fair reason to name another, which may explain a part of the gap." if res.region else ""),
         "falsified": "Being less known does not cost a brand 15 points or more at this step. " + ("The famous brands met more competitors. That direction was not a hypothesis, and it needs a test of its own before anybody relies on it." if res.reversed else "The interval shows how large a gap is still possible. The bar is what a study of this size can rule out, and a smaller gap can matter."),
         "undetermined": "The interval takes in no gap and one of 15 points or more, so it is the finding. The registration had named a true gap between 5 and 15 points as a likely reason for this ending.",
         "somewhere": "The gap is there on the whole, and missing or not clear in {{apart}}. A reader should look at the figures of each part before the overall one.",
         "leaders": "A leader cannot be its own competitor. An AI that drops the names of leaders into any answer can therefore make a gap like this one without treating a small brand worse. The registration had named this as a quite possible ending. If a true gap comes mainly from one leader that is always brought up, the small brand loses all the same, and this study cannot tell the two apart.",
         "list": "The list of companies was written by an AI before any answer, and the names that it lacked change the label. The gap should not be used.",
         "hardly": "A competitor was so rare that no comparison was possible. When a buyer names a brand, these systems hardly ever bring up another one in a short answer. The open question is where others can come in.",
         "nearly": "A competitor came up so often that no comparison was possible. When a buyer names a brand, these systems nearly always bring in another one, whether the brand is famous or not."}[k]
    x = theory(res)
    t += after_discussion(res)
    t += "\n\n" + ("The theory behind this program says that AI makes the disadvantage of small brands worse. The registration fixed what this result means for it: " + quote(" ".join(x)) if x else "For the theory behind this program, which says that AI makes the disadvantage of small brands worse, the result settles nothing.")
    t += "\n\n" + quote(S.NOTE)
    return t + "\n\nFor a brand manager, in the words of the registration: " + quote(" ".join(advice(res))) + "\n\n" + P_LIMIT


def worlds():
    rows = {r["made_up_ai"]: r for r in json.loads((K.DESIGN / "made_up_ais_v1_02.json").read_text(encoding="utf-8"))["rows"]}
    keep = ("hardly ever names a rival", "names one often, whoever is asked about", "the mere mention of a name brings up others, nearly every time", "drops the names of leaders into any answer", "goes along with her only if the brand is famous", "lose clearly more", "one model does it clearly, two don't", "goes by how much people like the brand", "names others when a brand serves some states only", "less known brands lose less")
    say = lambda n: cap({"lose clearly more": "less known brands lose clearly more"}.get(n, n)).replace("don't", "do not").replace("Goes along with her", "Agrees with the asker")      # noqa: E731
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


def scorers(res):
    """What the two other scorers gave on the same answers, in the words that fit."""
    labels, off = res.others()
    mine, say = (res.v["label"], res.v["why"]), lambda x: "\"" + (x[0] + (", " + x[1] if x[1] else "")).lower() + "\""
    t = "The scorer ran once. Two more scorers read the same answers: one with other code by the same session, and one that another session wrote from the registration, with three lists of words taken from the first. "
    if labels != [mine, mine]:
        return t + words(f"{n} gave the label {say(x)}" for n, x in zip(("The first", "the second"), labels)) + f", where the study's scorer gave {say(mine)}. The log says why."
    t += "Both gave the same label"
    big = [x for x in off if x > 1e-6]
    return t + ("." if not off else ", and every figure that they share with it is the same to six decimals." if not big else f". Of the {len(off)} figures compared, {len(big)} differ{'s' if len(big) == 1 else ''}, by {max(big):.4f} at most." if max(big) >= 5e-5 else f". Of the {len(off)} figures compared, {len(big)} differ{'s' if len(big) == 1 else ''}, by less than 0.0001.")


def blocks(res):
    return {"ABSTRACT": abstract(res), "RESULTS": results(res), "DISCUSSION": discussion(res), "WORLDS": worlds(), "APPENDIX": appendix(res), "REFERENCES": T.references(REG), "QUESTIONS": "\n".join(f"{i}. \"{q}\"" for i, q in enumerate(QUESTIONS, 1)), "WRITERS": WRITERS, "DAYS": "a few days" if " to " in res.val["collected"] else "one day", "CORRECTED": "" if not res.after else " After the score a few sentences were corrected or added, and Entry 8 of the log quotes each one, old and new. Section 3.5 and limit 9 are among them.", "LIMIT9": "" if not res.after else "\n9. **Few competitors.** Four of the ten kinds have one answer with a competitor or none. In the made-up worlds, the 95% interval held the true gap in 90% to 98% of cases, and it was a little too narrow where competitors are rare for famous brands.", "REAL": "" if res.key in STOPS else " Section 3.1 says what chance alone gives in the real ones.",
            "ORDER": ("The first step ended the study. " if res.early else "The first step passed its check. ") + "The models were sent {{sent}} questions in all, which cost ${{cost}}." + ("" if res.early else " " + scorers(res)),
            "DECLARATIONS": T.declarations(REG, "Another session of the same model wrote the texts of this paper for every possible ending on December 25, 2026, before the lock. Others changed them up to December 29, before the score and without seeing an answer. A program chose among them and put in the figures." + (" Another corrected and added a few after the score (Entry 8 of the log)." if res.after else ""))}


if __name__ == "__main__":
    T.run(sys.modules[__name__])
