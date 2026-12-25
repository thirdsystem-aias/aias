#!/usr/bin/env python3
"""Every printed number of the v0.85 paper, report and site entry, read from the scorer's files. Written on December 25, 2026, before any answer of the study existed.

Result(folder) reads v85_verdicts.json and v85_coded.csv, checks every label against the figures by the registered rule, and holds .val (printed values), .prov (source
and full value) and the switches that pick sentences. Nothing is scored again. Four descriptions are counted here from the scorer's table and codes, and they are listed in
ADDED. The registered sentences are read from the registration, so that no text can change them. People's scores are never read: this program opens no file outside the
folder, prereg/ and design/, and stops if a file of results holds a score of a person's survey. A folder with a MADE_UP file is made up, and what is built from it says so."""
import csv
import json
import os
import re
from collections import defaultdict
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AIAS_ROOT", HERE.parents[1]))
STUDY = ROOT / "osf/v85"
REG = STUDY / "prereg/PRE_REGISTRATION_v0_85.md"
MODELS = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-carbon": "Gemini 4 Carbon"}
KINDS = ("cars", "fast food", "car insurance", "hotels", "airlines", "spirits", "clothing brands", "clothing stores")
CALLS, BAR = 1704, .10
ADDED = {"n_first": "ideas on which the owner is the brand named most, alone or level", "n_nogain": "lines with a lift of zero or less", "n_known_low": "lines known to the AIs in 90% of answers or more with a lift under ten points",
         "most named": "the brand named most on each idea (appendix and report table)"}


def rnd(x, n=0):
    return str(Decimal(repr(round(float(x), 9))).quantize(Decimal(1).scaleb(-n), ROUND_HALF_UP))


def safe(x, n=0, bars=()):
    """Rounded, with more decimals where rounding would hide which side of a bar the value is on."""
    x = round(float(x), 9)
    for k in range(n, n + 5):
        s = rnd(x, k)
        if all((float(s) > b) == (x > b) and (float(s) < b) == (x < b) for b in bars):
            break
    return (s.lstrip("-") if float(s) == 0 else s).replace("-", "\u2212")


pts = lambda x, bars=(): safe(100 * x, 0, bars)      # noqa: E731
pct = lambda x: pts(x) + "%"      # noqa: E731


def words(xs):
    xs = list(xs)
    return "" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


PRINT = {"louis xiii": "Louis XIII", "h and m": "H&M", "j and b": "J&B", "klm": "KLM", "fubu": "FUBU", "mrbeast burger": "MrBeast Burger", "nobull": "NOBULL", "asos": "ASOS"}
SAME = {"other: macallan": "other: the macallan"}      # one brand outside the list under two spellings (Entry 4); the scorer's files stay as they are


def shown(b):
    """A brand as printed. A name outside the study's list gets a star."""
    return PRINT.get(b[7:], b[7:].title()) + "*" if b.startswith("other: ") else b


def counted(s, word="point"):
    return f"{s} {word}" if s == "1" else f"{s} {word}s"


def registered():
    """The fixed sentences of section 6, word for word."""
    t = REG.read_text(encoding="utf-8")
    s = t[t.index("## \u00a76 "):t.index("## \u00a77 ")]
    one = lambda p: re.search(p, s, re.S).group(1)      # noqa: E731
    out = {k: one(rf"\| {re.escape(n)} \| ([^|]+?) \|") for k, n in (("C", "CONFIRMED"), ("F", "FALSIFIED"), ("U", "UNDETERMINED"), ("X", "UNDETERMINED: too few answers"))}
    side = re.findall(r"^- (.+)$", s, re.M)
    assert len(side) == 9
    out.update(zip(("leader:LEADER AHEAD", "leader:OWNER AHEAD", "leader:CAN'T TELL", "checkable:CHECKABLE CLAIMS LEAD MORE", "checkable:MOODS LEAD MORE", "checkable:CAN'T TELL", "link:BETTER KNOWN LINES LEAD MORE", "link:LITTLE OR NO LINK", "link:CAN'T TELL"), side))
    out["PASS"], out["SMALL"] = one(r'After CONFIRMED always stands: "(.+?)"'), one(r'if the interval is above zero: "(.+?)"')
    out["KNOWN"], out["LIMIT"] = one(r'If nearly every line is known: "(.+?)"'), one(r'Every ending carries this line: "(.+?)"')
    out["DO:C"], out["DO:F"], out["DO:U"] = (one(p) for p in (r"\*Confirmed:\* (.+?) \*Falsified:", r"\*Falsified:\* (.+?) \*Undetermined:", r"\*Undetermined:\* (.+?) In each case"))
    out["DO:EACH"] = one(r"(In each case .+?)\n")
    return {k: " ".join(x.split()) for k, x in out.items()}


def main_label(x):
    return "CONFIRMED" if round(x[0], 9) >= BAR and x[1] > 0 else "FALSIFIED" if x[2] < BAR else "UNDETERMINED"


def stop(why):
    raise SystemExit("REFUSED: " + why)


class Result:
    def __init__(self, folder, released=False):
        self.dir = Path(folder).resolve()
        self.madeup = (self.dir / "MADE_UP").exists()
        if self.madeup == bool(released):
            stop("made-up results are read without --released, and real ones only with it, once the result may be read")
        self.v = json.loads((self.dir / "v85_verdicts.json").read_text(encoding="utf-8"))
        self.rows = list(csv.DictReader((self.dir / "v85_coded.csv").open(encoding="utf-8", newline="")))
        self.ev = json.loads(((self.dir if self.madeup else HERE) / "events_v0_85.json").read_text(encoding="utf-8"))
        self.reg, self.val, self.prov = registered(), {}, {}
        for r in (self.v["lines"] or [{}])[:1] + (self.v["assets"] or [{}])[:1] + self.rows[:1]:
            if any(re.search("score|people|recogni", k, re.I) for k in r):
                stop("a table of results holds people's scores")
        self.why = self.v["why"]
        self.h = "X" if self.why else self.v["label"][0]
        self.check()
        self.answers()
        if self.h != "X":
            self.main(), self.beside(), self.assets(), self.lines(), self.joined()

    def set(self, k, value, printed, source):
        self.val[k] = str(printed)
        self.prov[k] = {"value": value, "printed": str(printed), "source": source}

    def check(self):
        """The labels against the figures, and the figures against the table of lines."""
        v, T = self.v, self.v["lines"]
        near = lambda a, b: abs(a - b) < 1e-9      # noqa: E731
        side = lambda x, up, down: up if x[1] > 0 else down if x[2] < 0 else "CAN'T TELL"      # noqa: E731
        k = v["known_to_people_and_lift"]
        own = "UNDETERMINED" if self.why else main_label(v["lift"])
        if (own, side(v["leader_less_owner"], "LEADER AHEAD", "OWNER AHEAD"), side(v["checkable_less_other"], "CHECKABLE CLAIMS LEAD MORE", "MOODS LEAD MORE"),
                "BETTER KNOWN LINES LEAD MORE" if k[1] > 0 else "LITTLE OR NO LINK" if k[2] < .30 else "CAN'T TELL") != (v["label"], v["leader"], v["checkable"], v["link"]):
            stop("a label isn't the one that the rule gives for its figure")
        mean = lambda xs: sum(xs) / len(xs)      # noqa: E731
        if len(T) != 77 or not (near(mean([t["lift"] for t in T]), v["lift"][0]) and near(mean([t["own_idea"] for t in T]), v["own_idea"]) and sum(t["lift"] >= .25 for t in T) == v["lines_with_a_lift_of_25_points"]):
            stop("the table of lines doesn't give the figures")

    def answers(self):
        for k in ("collected_on", "hours", "cost_usd"):
            self.set(k, self.ev[k], self.ev[k] if k == "collected_on" else rnd(self.ev[k], 0 if k == "hours" else 2), "events_v0_85.json")
        h = float(self.ev["hours"])
        self.val["hours"] = f"about {max(1, round(60 * h))} minutes" if h < .75 else "about one hour" if h < 1.25 else "about an hour and a half" if h < 1.75 else f"about {rnd(h)} hours"
        got = {m: sum(r["model"] == m and r["answered"] == "1" for r in self.rows) for m in MODELS}
        mn = {m: [r for r in self.rows if r["model"] == m and r["answered"] == "1" and r["arm"] in "MN"] for m in MODELS}
        none = {m: sum(not r["names"] for r in x) for m, x in mn.items()}
        if len(self.rows) != CALLS:
            stop(f"{len(self.rows)} rows in the codes")
        self.set("n_answers", got, f"{sum(got.values()):,}", "v85_coded.csv, answered")
        self.set("n_missing", CALLS - sum(got.values()), f"{CALLS - sum(got.values()):,}", "1,704 less the answers")
        self.set("got", got, words(f"{n} by {MODELS[m]}" for m, n in got.items()), "v85_coded.csv, answered")
        self.set("nobrand", none, sum(none.values()), "v85_coded.csv, arms M and N with no brand")
        self.set("nobrand_by", none, words(f"{n} by {MODELS[m]}" for m, n in none.items()), "v85_coded.csv")
        self.set("buyers", {m: len(x) for m, x in mn.items()}, f"{sum(map(len, mn.values())):,}", "v85_coded.csv, answered in arms M and N")
        self.missing = sum(got.values()) < CALLS
        if self.why:
            a = re.fullmatch(r"(\S+) answered (\d+) of (\d+)", self.why)
            b = re.fullmatch(r"(\S+) gave a brand in only (\d+) of (\d+) buyers' answers", self.why)
            m, x, n = (a or b or stop("the reason isn't one that the scorer writes")).groups()
            self.fault = "answers" if a else "brands"
            self.set("bad_model", m, MODELS[m], "why")
            self.set("bad_n", int(x), x, "why"), self.set("bad_of", int(n), n, "why"), self.set("bad_pct", int(x) / int(n), safe(100 * int(x) / int(n), 0, (90, 80)) + "%", "why")

    def ci(self, key, x, bars=(10,), lo=(0, 10), hi=(0, 10), source=""):
        self.set(key, x[0], pts(x[0], bars), source)
        self.set(key + "_ci", x[1:], f"{pts(x[1], lo)} to {pts(x[2], hi)}", source)

    def main(self):
        v = self.v
        self.set("own", v["own_idea"], pct(v["own_idea"]), "own_idea"), self.set("other", v["other_ideas"], pct(v["other_ideas"]), "other_ideas")
        self.ci("lift", v["lift"], source="lift")
        self.above, self.below = v["lift"][1] > 0, v["lift"][2] < 0
        self.set("median", v["lift_median"], counted(pts(v["lift_median"], (10,))), "lift_median")
        self.set("n25", v["lines_with_a_lift_of_25_points"], v["lines_with_a_lift_of_25_points"], "lines_with_a_lift_of_25_points")
        self.set("equal", v["lift_if_kinds_weigh_the_same"], pts(v["lift_if_kinds_weigh_the_same"]), "lift_if_kinds_weigh_the_same")
        self.ci("rest", v["lift_without_cars_and_fast_food"], source="lift_without_cars_and_fast_food")
        self.set("rest_label", v["label_without_cars_and_fast_food"], v["label_without_cars_and_fast_food"].lower(), "label_without_cars_and_fast_food")
        self.odd = [k for k, x in v["label_without_each_kind"].items() if x != v["label"]] + (["cars and fast food together"] if v["label_without_cars_and_fast_food"] != v["label"] else [])
        one, both = [k for k in self.odd if "together" not in k], "cars and fast food are left out together"
        odd = "" if not one else f"without {one[0]}" if len(one) == 1 else f"when one of these is left out: {words(one[:-1]) if len(one) == 2 else ', '.join(one[:-1])} or {one[-1]}"
        self.set("odd", self.odd, (odd + (". It also changes when " + both if odd else "when " + both)) if len(one) < len(self.odd) else odd, "label_without_each_kind")
        self.low = [m for m, x in v["lift_by_model"].items() if (x >= BAR) != (v["lift"][0] >= BAR)]
        self.set("low", self.low, ("By itself, " if len(self.low) < 2 else "Each by itself, ") + words(MODELS[m] for m in self.low), "lift_by_model")
        self.set("by_model", v["lift_by_model"], words(f"{pts(x, (10,))} with {MODELS[m]}" for m, x in v["lift_by_model"].items()), "lift_by_model")
        k = sorted(v["lift_by_kind"].items(), key=lambda x: (-x[1], x[0]))
        for n, i in (("top", 0), ("bottom", -1)):
            self.set(n, k[i], k[i][0], "lift_by_kind"), self.set(n + "_lift", k[i][1], pts(k[i][1]), "lift_by_kind")
        for c in "ab":
            self.set("idea_" + c, v["lift_by_idea"][c], pts(v["lift_by_idea"][c]), "lift_by_idea")
        self.few = self.h == "C" and v["lift_median"] < BAR

    def beside(self):
        v, T = self.v, self.v["lines"]
        self.ci("gap", v["leader_less_owner"], (0,), (0,), (0,), "leader_less_owner")
        no = [t for t in T if t["brand"] != t["leader"]]
        mean = lambda k: sum(t[k] for t in no) / len(no)      # noqa: E731
        self.set("n_no", len(no), v["lines_of_brands_that_do_not_lead"], "lines_of_brands_that_do_not_lead")
        self.set("no_own", mean("own_idea"), pct(mean("own_idea")), "lines, brands that don't lead"), self.set("no_leader", mean("leader_on_this_idea"), pct(mean("leader_on_this_idea")), "lines, brands that don't lead")
        self.set("gap_abs", abs(v["leader_less_owner"][0]), pts(abs(v["leader_less_owner"][0])), "leader_less_owner")
        self.set("leaders", v["leaders"], words(f"{shown(b)} ({k})" for k, b in v["leaders"].items()), "leaders")
        self.outside = [k for k, b in v["leaders"].items() if b.startswith("other: ")]
        self.set("yes", v["lift_by_checkable"]["1"], pts(v["lift_by_checkable"]["1"]), "lift_by_checkable"), self.set("mood", v["lift_by_checkable"]["0"], pts(v["lift_by_checkable"]["0"]), "lift_by_checkable")
        self.ci("diff", v["checkable_less_other"], (0,), (0,), (0,), "checkable_less_other")
        for k, x in (("link", v["known_to_people_and_lift"]), ("fame_link", v["known_to_people_and_known_to_ai"])):
            self.set(k, x[0], safe(x[0], 2, (0,)), "rank correlation, inside the categories"), self.set(k + "_ci", x[1:], f"{safe(x[1], 2, (0,))} to {safe(x[2], 2, (0, .3))}", "its interval")
        self.reverse = v["link"] == "LITTLE OR NO LINK" and v["known_to_people_and_lift"][2] < 0      # the registered words hide a link the other way

    def assets(self):
        v = self.v
        f = v["fame_by_type"]
        self.set("fame", f["line"][0], pct(f["line"][0]), "fame_by_type.line"), self.set("unique", f["line"][1], pct(f["line"][1]), "fame_by_type.line")
        self.set("known", v["lines_known"], v["lines_known"][0], "lines_known")
        self.known = v["nearly_every_line_known"]
        self.others = [(t, *x) for t, x in f.items() if t != "line"]
        n = sum(x[3] for x in self.others)
        self.set("fame_other", f, pct(sum(x[1] * x[3] for x in self.others) / n), "fame_by_type, the 13 other assets")
        self.set("made", v["made_up_lines_given_a_brand"], pct(v["made_up_lines_given_a_brand"]), "made_up_lines_given_a_brand"), self.set("made_lead", v["made_up_lines_given_to_the_leader"], pct(v["made_up_lines_given_to_the_leader"]), "made_up_lines_given_to_the_leader")

    def lines(self):
        """The brand named most on each idea, the models weighing the same, from the codes. Of level brands all are kept."""
        by = defaultdict(lambda: defaultdict(list))
        for r in self.rows:
            if r["arm"] == "M" and r["answered"] == "1":
                by[r["unit"]][r["model"]].append(r["names"])
        self.table = []
        for t in self.v["lines"]:
            ms, s = by[t["unit"]], defaultdict(float)
            for x in ms.values():
                for b in x:
                    if b:
                        s[SAME.get(b, b)] += 1 / len(x) / len(ms)
            if abs(s.get(t["brand"], 0.0) - t["own_idea"]) > 1e-9:
                stop(f"{t['unit']}: the codes don't give the owner's share")
            top = max(s.values(), default=0.0)
            best = sorted((b for b, x in s.items() if x > top - 1e-9), key=lambda b: (b != t["brand"], shown(b)))
            self.table.append({**t, "best": best, "best_share": top})
        T = self.table
        self.set("n_first", None, sum(t["brand"] in t["best"] for t in T), "codes; " + ADDED["n_first"])
        self.set("n_nogain", None, sum(round(t["lift"], 9) <= 0 for t in T), "lines; " + ADDED["n_nogain"])
        self.set("n_known_low", None, sum(t["fame"] >= .9 and round(t["lift"], 9) < BAR for t in T), "lines; " + ADDED["n_known_low"])

    def joined(self):
        """The check made after the result (posthoc_joins_v0_85.py), for the real answers only."""
        f = HERE / "posthoc_joins_v0_85.json"
        self.post = None if self.madeup or not f.exists() else json.loads(f.read_text(encoding="utf-8"))
        if self.post:
            a, b = self.post["as_scored"], self.post["all_joined"]
            if not self.post["labels_the_same"] or abs(a["lift"][0] - self.v["lift"][0]) > 1e-9:
                stop("the check made after the result doesn't belong to these figures, or a label changes")
            for k, x in (("post", b), ("post_few", self.post["two_hotels"])):
                self.set(k + "_lift", x["lift"][0], pts(x["lift"][0], (10,)), "posthoc_joins_v0_85.json"), self.set(k + "_ci", x["lift"][1:], f"{pts(x['lift'][1], (0, 10))} to {pts(x['lift'][2], (0, 10))}", "posthoc_joins_v0_85.json")
                self.set(k + "_hotels", x["lift_by_kind"]["hotels"], pts(x["lift_by_kind"]["hotels"]), "posthoc_joins_v0_85.json")
            self.set("hotels", a["lift_by_kind"]["hotels"], pts(a["lift_by_kind"]["hotels"]), "lift_by_kind")

    def most(self, t):
        b = t["best"]
        return "none" if not b else (words(shown(x) for x in b) if len(b) < 4 else f"{len(b)} brands") + f" ({pct(t['best_share'])})"


def fill(text, res):
    used = set()

    def one(m):
        used.add(m.group(1))
        return res.val[m.group(1)]
    out = re.sub(r"\{\{(\w+)\}\}", one, text)
    if "{{" in out:
        stop("a number is open: " + out[out.index("{{"):][:60])
    return out, used


def expand(text, blocks):
    """{{>name}} is a block of texts_v0_85.py. An empty block takes its paragraph with it."""
    for _ in range(2):
        text = re.sub(r"\{\{>(\w+)\}\}", lambda m: blocks[m.group(1)], text)
    return re.sub(r"\n{3,}", "\n\n", text)
