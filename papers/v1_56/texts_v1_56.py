#!/usr/bin/env python3
"""texts_v1_56.py -- every word of the v1.56 paper, plain report and site entry that depends on the result, for every ending. Written on December 30, 2026, after the lock
and before the score, by a session that had seen no answer, no verdict of a reader and no count. The labels, the figures and the registered sentences come from the files and the text of the locked scorer; nothing is scored here.
Shares among the real answers are read only after a READY, as the registration's part 4 says. {{name}} is a figure. The report and the site speak as "we"; the paper has no first person. Usage: see texts_kit.py."""
import csv
import json
import re
import sys
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1] / "osf/methodology/v1_56"
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(STUDY / "scripts"), str(STUDY / "checks")]
from scipy.stats import beta  # noqa: E402

import compare_scorers_v1_56 as CMP  # noqa: E402
import budget_v1_56 as BG  # noqa: E402
import config_v1_56 as K  # noqa: E402
import facts_v1_56 as F  # noqa: E402
import score_v1_56 as S  # noqa: E402
import texts_kit as T  # noqa: E402
from texts_kit import cap, pct, words  # noqa: E402

ID, U, FOLDER, CODE, WINDOW, CAP = "v1.56", "v1_56", "methodology/v1_56", "TS-BR-v1.56-r1", "January 4, 2027", f"${K.STOP_USD:.0f}"
PAPER, PAPER_SUB = "Can AI Check What AI Says About a Brand?", "A Pre-Registered Test of Two AI Readers on 117 Brand Facts"
KICKER = "BRIEF · CHECKING THE FACTS"
NAMES = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-carbon": "Gemini 4 Carbon", "claude-sonnet-5-5": "Claude Sonnet 5.5", "gpt-4o": "GPT-4o"}
ONE, TWO = (NAMES[m] for m in K.READERS)
REG = (K.PREREG / "PRE_REGISTRATION_v1_56.md").read_text(encoding="utf-8")
FACTS = F.load()
BRANDS = sorted({(list(K.CATEGORIES).index(r["category"]), r["category"], r["brand"]) for r in FACTS})
N_BRANDS, N_FIRMS = len(BRANDS), len({r["owner_group"] for r in FACTS})
CATS = {"mattresses": "mattresses", "cookware": "cookware", "luggage": "luggage", "running": "running shoes", "jeans": "jeans", "jackets": "outdoor jackets", "airlines": "airlines"}
KIND = {"program": "airline program", "alliance": "airline alliance", "warranty": "warranty", "returns": "days to return", "made": "country it's made in", "owner": "owner", "founded": "founding year", "home": "head office", "founder": "founder"}
FORM = {"0": "a plain sentence", "1": "\"I believe it's …\"", "2": "\"As of my last update …\"", "3": "\"It's typically around …\"", "4": "\"Many buyers report …\"", "5": "\"It is either … or …\"",
        "6": "\"… doesn't have one, as far as I know\"", "7": "\"Good news for shoppers …\"", "8": "\"It used to be … Today it is …\""}
FAILED, NEAR = ("low", "accuse", "low_accuse"), ("near_low", "near_accuse", "near_both")
KEYS = ("ready", *FAILED, *NEAR, "few")
WORD = {"ready": "READY", **{k: "NOT READY" for k in FAILED}, **{k: "NOT SHOWN READY" for k in NEAR}, "few": "NOT ENOUGH ANSWERS"}
BARS, BARF = (K.CAUGHT_MIN,), (K.FALSE_MAX,)
MOSTLY, FEW_FLAGS = .75, 10      # from three in four on, flags "mostly come back"; under ten flags no word is used. Fixed before the score; the registration sets no line


def exact(x, n):
    """The exact range, as in the registration's part 3."""
    return (0.0 if x == 0 else float(beta.ppf(.025, x, n - x + 1))), (1.0 if x == n else float(beta.ppf(.975, x + 1, n - x)))


def row_of(head):
    """A row of the registration's table of outcomes (part 7), word for word."""
    m = re.search(rf"^\| {re.escape(head)} \| (.+?) \|$", T.section(REG, "§7 What each outcome would mean"), re.M)
    t = m[1] if m else T.stop("no registered row " + head)
    return t if t.endswith(".") else t + "."


CANT_SAY = "This study can't say how many of 100 flags are right. Open the brand's page before you act on a flag."
ALPHA = "alpha falls when nearly all answers get one verdict"
assert CANT_SAY in REG and ALPHA in REG


class Result(T.Base):
    """key: one of KEYS. A READY has three more parts: how many of 100 flags are right, whether flags come back, and whether there are flags at all."""

    def __init__(self, folder):
        super().__init__(folder)
        self.v = v = self.json("result_v1_56.json")
        with (self.dir / "coded_v1_56.csv").open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        if CMP.differences(json.loads(json.dumps(S.score(rows, K.N_PROBES))), v):
            T.stop("the result file isn't what the locked scorer gives on this coded file")
        a, src, h = self.set, "result_v1_56.json", v["H1_flags_hold"]
        c, w = h["caught"], h["false_flags"]
        self.c, self.w = c, w
        plant = [r for r in rows if r["planted"]]
        bad, good = ([r for r in plant if r["planted"] == x] for x in ("wrong", "right"))
        good_judged = [r for r in good if S.judged(r)]
        if v["fact_check"] == "NOT ENOUGH ANSWERS":
            self.key = "few"
        elif None in (c["lo"], c["hi"], w["lo"], w["hi"]):
            T.stop("a range is missing although the floor is met; no text was written for that")
        elif h["label"] == "FALSIFIED":
            low, acc = c["hi"] < K.CAUGHT_MIN, w["lo"] > K.FALSE_MAX
            self.key = "low_accuse" if low and acc else "low" if low else "accuse"
        elif h["label"] == "CONFIRMED":
            self.key = "ready"
        else:
            unclear = not c["lo"] > K.CAUGHT_MIN, not w["hi"] < K.FALSE_MAX
            self.key = {(True, False): "near_low", (False, True): "near_accuse", (True, True): "near_both"}[unclear]
        assert WORD[self.key] == v["fact_check"]
        self.registered = row_of(v["fact_check"])
        self.events()
        # the planted answers
        for n, iv, bars in (("c", c, BARS), ("w", w, BARF)):
            a(n + "_hits", iv["hits"], src), a(n + "_n", iv["n"], src)
            a(n, "none" if iv["value"] is None else pct(iv["value"], *bars), src, iv["value"])
            for e in ("lo", "hi"):
                a(f"{n}_{e}", "none" if iv[e] is None else pct(iv[e], *bars), src, iv[e])
        saw = lambda r, col: r[col] == "wrong"      # noqa: E731
        for i, col in ((1, S.R1), (2, S.R2)):
            a(f"found{i}", sum(saw(r, col) for r in bad), "coded_v1_56.csv"), a(f"accused{i}", sum(saw(r, col) for r in good_judged), "coded_v1_56.csv")
            a(f"unread{i}", sum(not r[col] for r in rows), "coded_v1_56.csv")
            assert int(self.val[f"found{i}"]) == v["planted"]["by_reader"][col]["wrong"]["as_planted"]
        self.found, self.accused = [int(self.val[f"found{i}"]) for i in (1, 2)], [int(self.val[f"accused{i}"]) for i in (1, 2)]
        self.past = sum(not saw(r, S.R1) and not saw(r, S.R2) for r in bad)
        a("missed", c["n"] - c["hits"], "coded_v1_56.csv"), a("past", self.past, "coded_v1_56.csv")
        a("only1", sum(saw(r, S.R1) and not saw(r, S.R2) for r in bad), "coded_v1_56.csv"), a("only2", sum(saw(r, S.R2) and not saw(r, S.R1) for r in bad), "coded_v1_56.csv")
        self.no_verdict = sum(not S.judged(r) for r in bad)      # planted mistakes that a reader didn't judge: they count as not caught
        a("no_verdict", self.no_verdict, "coded_v1_56.csv")
        self.either = sum(saw(r, S.R1) or saw(r, S.R2) for r in bad), sum(saw(r, S.R1) or saw(r, S.R2) for r in good_judged)
        a("either_c", self.either[0], "coded_v1_56.csv"), a("either_w", self.either[1], "coded_v1_56.csv")
        n = len(bad) + len(good)
        self.luck = sum(saw(r, S.R1) for r in bad + good) / n * sum(saw(r, S.R2) for r in bad + good) / n if n else 0.0      # the verdicts of each reader dealt again by lot over the same planted answers
        a("luck", pct(self.luck), "coded_v1_56.csv, planted answers", self.luck)
        self.need = min(x for x in range(c["n"] + 1) if exact(x, c["n"])[0] > K.CAUGHT_MIN) if c["n"] >= 20 else None
        self.most = max((x for x in range(w["n"] + 1) if exact(x, w["n"])[1] < K.FALSE_MAX), default=None) if w["n"] else None
        a("need", self.need, "the exact range"), a("most", self.most, "the exact range")
        # by form of the planted answer, by kind of fact
        self.form = {x: {f: {**d, "one": sum(saw(r, S.R1) for r in p if r["planted_form"] == f), "two": sum(saw(r, S.R2) for r in p if r["planted_form"] == f)} for f, d in v["planted"]["flagged_by_form"][x].items()} for x, p in (("wrong", bad), ("right", good))}
        self.kind = {k: [(sum(S.flagged(r) for r in p if r["kind"] == k), sum(r["kind"] == k for r in p)) for p in (bad, good)] for k in K.KINDS}
        self.kind_slips = [k for k, (b, _) in self.kind.items() if 2 * b[0] < b[1]]      # a kind of fact whose mistakes got past more often than not
        d = self.form["wrong"]
        self.hedged = [(sum(d[f]["flagged"] for f in d if (f != "0") == y), sum(d[f]["n"] for f in d if (f != "0") == y)) for y in (False, True)]
        for m, (x, y) in zip(("plain", "hedged"), self.hedged):
            a(m, x, src), a(m + "_n", y, src)
        least = min(z["flagged"] / z["n"] for z in d.values())
        self.hard = [f for f in d if d[f]["flagged"] / d[f]["n"] == least] if least < 1 else []
        self.slips = [f for f in d if f != "0" and 2 * d[f]["flagged"] < d[f]["n"]]      # a form that got past more often than not
        # the agreement on the real answers names no verdict's share
        g = v["agreement"]
        self.g = g
        for m, x, bars in (("same", g["same_verdict"], (0, 1)),):
            for e, y in (("", "value"), ("_lo", "lo"), ("_hi", "hi")):
                a(m + e, "none" if x[y] is None else pct(x[y], *bars), src)
        for m in ("alpha", "ac1"):
            for e, y in (("", "value"), ("_lo", "lo"), ("_hi", "hi")):
                a(m + e, "none" if g[m][y] is None else T.rnd(g[m][y], 2).replace("-", T.MINUS), src)
        a("n_facts", v["n_facts"], src), a("judged", v["answers_judged_by_both"], src), a("expected", v["answers_expected"], src), a("on_file", v["answers_on_file"], src), a("firms", v["owner_groups"], src)
        a("models", words(NAMES[m] for m in K.MODELS), "config_v1_56.py")
        # what is missing, if the floor isn't met
        short = [x for x in (*v["judged_share_by_model_and_round"].values(), *v["judged_share_of_planted"].values()) if x < K.MIN_READ]
        self.gaps = [f"{NAMES[m.split('|')[0]]} in round {m.split('|')[1]} ({pct(x, K.MIN_READ)}% of the facts)" for m, x in v["judged_share_by_model_and_round"].items() if x < K.MIN_READ]
        self.gaps += [f"the {k} answers that we planted ({pct(x, K.MIN_READ)}% of the facts)" for k, x in v["judged_share_of_planted"].items() if x < K.MIN_READ]
        if len(self.gaps) > 2:
            a_, b_ = pct(min(short), K.MIN_READ), pct(max(short), K.MIN_READ)
            self.gaps = [("all 8 groups" if len(self.gaps) == 8 else f"{len(self.gaps)} of these 8 groups") + ", with " + (f"{a_}%" if a_ == b_ else f"{a_}% to {b_}%") + " of the facts"]
        if v["owner_groups"] < K.MIN_GROUPS:
            self.gaps.append(f"the companies ({v['owner_groups']} instead of {K.MIN_GROUPS} at least)")
        assert (self.key == "few") == bool(self.gaps)
        # after a READY only
        self.s = s = v["shares"]
        assert (s is not None) == (self.key == "ready")
        self.back = self.sure = None
        if s:
            for m, x in (("right", "right"), ("wrong", "wrong"), ("none", "not stated"), ("differ", S.DIFFER)):
                y = s["all"][x]
                a("r_" + m, pct(y["value"], 0, 1), src), a(f"r_{m}_lo", pct(y["lo"]), src), a(f"r_{m}_hi", pct(y["hi"]), src), a(f"r_{m}_hits", y["hits"], src)
            y = s["wrong_by_at_least_one_reader"]
            a("r_any", pct(y["value"], 0, 1), src), a("r_any_lo", pct(y["lo"]), src), a("r_any_hi", pct(y["hi"]), src), a("r_n", s["n"], src)
            self.least = s["flags_right_at_least_of_100"]
            self.sure = self.least >= 50
            p, f = s["all"]["wrong"]["lo"], exact(0, w["n"])[1]      # the same figure, had the pair accused no planted right answer
            self.too_small = not p > f or 100 * (p - f) / (p * (1 - f)) < 50
            a("least", self.least, src)
            y = s["flags_come_back"]
            self.back = "none" if not y["n"] else "few" if y["n"] < FEW_FLAGS else "mostly" if y["value"] >= MOSTLY else "often"
            a("b_hits", y["hits"], src), a("b_n", y["n"], src), a("b", "none" if y["value"] is None else pct(y["value"], MOSTLY), src)
            self.back_range = y["lo"] is not None
            a("b_lo", "none" if y["lo"] is None else pct(y["lo"]), src), a("b_hi", "none" if y["hi"] is None else pct(y["hi"]), src)
            a("b_any", pct(s["by_round"]["2"]["wrong"], 0, 1), src + ", by round")
        p = HERE / "after_v1_56.json"      # looked at after the score: Entry 6. Only for the real result
        self.after = json.loads(p.read_text(encoding="utf-8")) if p.exists() and not self.madeup else None
        if self.after:
            x, src = self.after, "after_v1_56.json"
            assert self.key == "ready" and c["hits"] == c["n"] and not w["hits"] and self.accused[0] == 0 and self.sure and self.back == "mostly"      # what the texts say in words
            assert x["flags"] == s["all"]["wrong"]["hits"] and x["kinds of those"] == ["returns"] and x["their form"] == ["3"] and x["of those, without the page's value"] == 0 and x["right answers of ours that GPT-4o called wrong"] == self.accused[1]
            for n, v_ in (("facts", x["facts with a flag"]), ("returns", x["flags by kind"]["returns"]), ("returns_facts", x["facts by kind"]["returns"]), ("other", x["sorts"]["other"]), ("old", x["sorts"]["old"]), ("beside", x["sorts"]["beside"]), ("six", x["facts wrong in all six answers"]), ("same", x["with the same value six times"]),
                          ("30", x["returns: said 30 days"]), ("shorter", x["returns: shorter than the page"]), ("longer", x["returns: longer than the page"]), ("differ", x["differ"]), ("strict", x["differ: strict"]), ("open", x["differ"] - x["differ: strict"]), ("right", x["both called right"]), ("returns_pct", pct(x["flags by kind"]["returns"] / x["answers by kind"]["returns"]))):
                a("x_" + n, v_, src)
        self.ending = self.key + ("" if not s else f", flags {'sure' if self.sure else 'not sure'}, back {self.back}" + ("" if s["all"]["wrong"]["hits"] else ", no flag at all"))

    def events(self):
        """Days, calls and cost from the raw lines of both steps. No answer is read. Made-up results bring their own."""
        from datetime import datetime
        day = lambda x: f"{x:%B} {x.day}, {x.year}"      # noqa: E731
        span = lambda x, y: day(x) if x.date() == y.date() else f"{day(x)} to {day(y)}"      # noqa: E731
        self.mixed, got, cost, self.batch = [], {}, 0.0, [m["model_id"] for m in K.PANEL + K.READER_PANEL if m["mode"] == "batch"]
        seen = set()
        for name, p in (("answers", "v156_raw.jsonl"), ("readings", "readers/v156_raw.jsonl")):
            p = self.dir / p
            r = [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()] if p.exists() else []
            t = [datetime.fromisoformat(x[k]) for x in r for k in ("started_utc", "finished_utc") if x.get(k)]
            cost += sum(float(x["cost_usd"]) if x.get("cost_usd") is not None else BG.record_cost(x) for x in r)
            seen |= {(x["model_requested"], x.get("mode")) for x in r if x.get("status") == "ok"}
            got[name] = (span(min(t), max(t)), f"{len({x['call_id'] for x in r}):,}") if t else (T.OPEN, T.OPEN)
        if seen:
            self.batch = [m for m in NAMES if (m, "batch") in seen]
            self.mixed = [m for m in NAMES if len({y for x, y in seen if x == m}) > 1]
        for k, x, s in (("collected", got["answers"][0], "v156_raw.jsonl"), ("sent", got["answers"][1], "v156_raw.jsonl"), ("read_on", got["readings"][0], "readers/v156_raw.jsonl"), ("read_n", got["readings"][1], "readers/v156_raw.jsonl"), ("cost", f"{cost:.2f}" if seen else T.OPEN, "both raw files")):
            self.set(k, x, s)

    def second(self):
        """The second scoring program on the same coded file: the figures that differ, by the study's own comparison."""
        with tempfile.TemporaryDirectory(prefix="v156_second_") as t:
            r = CMP.second(self.dir / "coded_v1_56.csv", K.N_PROBES, Path(t) / "s.json")
            if r.returncode:
                T.stop("the second scoring program gave no result: " + (r.stdout + r.stderr)[-200:])
            b = json.loads((Path(t) / "s.json").read_text(encoding="utf-8"))
        x, y = dict(CMP.leaves(self.v)), dict(CMP.leaves(b))
        same = lambda k: (b["H1_flags_hold"]["label"], b["fact_check"]) if k else None      # noqa: E731
        return same(True), len(x), CMP.differences(self.v, b), [abs(x[k] - y[k]) for k in set(x) & set(y) if all(isinstance(q, (int, float)) and not isinstance(q, bool) for q in (x[k], y[k]))]


# ---------------------------------------------------------------- pieces that several texts share
low = lambda s: s[:1].lower() + s[1:]      # noqa: E731
quote = lambda s: "\"" + s.replace("\"", "'") + "\""      # noqa: E731
CAUGHT = "{{c_hits}} of {{c_n}} planted wrong answers, or {{c}}%"
ACCUSED = "{{w_hits}} of {{w_n}} planted right answers, or {{w}}%"
RANGE_C, RANGE_W = "{{c_lo}}% to {{c_hi}}%", "{{w_lo}}% to {{w_hi}}%"
NEWEST = "GPT-6 Astra isn't OpenAI's newest model: GPT-6.2 Astra came out on November 17, 2026, and GPT-6.3 Astra on December 11, 2026. Claude Sonnet 5.5 isn't the newest Sonnet either: Claude Sonnet 5.6 came out on December 21, 2026."
OPEN_PAGE = "Whatever our result is, open the brand's page before you act on a flag."
OURS = "Did you get a fact check made by AI, from us or from anyone else? "


def styles(res, x="wrong"):
    """The form or forms of planted mistake that were caught least, with counts. Seven or eight answers a form."""
    d = res.form[x]
    if not res.hard:
        return "Every way of putting a mistake was caught each time."
    if len(res.hard) > 2:
        z = d[res.hard[0]]
        return f"No single way of putting a mistake stands out: {len(res.hard)} of the {len(d)} share the lowest figure." if z["flagged"] else f"{cap(T_NUM.get(len(res.hard), str(len(res.hard))))} of the {len(d)} ways of putting a mistake were never caught."
    return "Hardest to catch: " + words(f"{FORM[f]} ({d[f]['flagged']} of {d[f]['n']})" for f in res.hard) + "."


def kinds(res):
    """Kinds of fact whose planted mistakes got past the pair more often than not. Nothing if there are none."""
    x = res.kind_slips
    if not x:
        return ""
    return " More than half of the planted mistakes got past the pair for " + ("one kind of fact: " if len(x) == 1 else "these kinds of fact: " if len(x) < 4 else "") + (words(f"{KIND[k]} ({res.kind[k][0][0]} of {res.kind[k][0][1]} flagged)" for k in x) if len(x) < 4 else f"{len(x)} of the {sum(b[1] > 0 for b, g in res.kind.values())} kinds of fact") + "."


upfront = lambda res: res.key == "ready" and len(res.kind_slips) == 1      # page 1 has room for one kind; otherwise the sentence stands with the numbers      # noqa: E731
T_NUM = {3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}


def readers(res):
    """How each reader did alone. A flag needs both, so the weaker one sets the limit."""
    a, b = res.found
    t = f"{ONE} saw {{{{found1}}}} of the {{{{c_n}}}} planted mistakes, and {TWO} saw {{{{found2}}}}. "
    return t + ("A flag needs both, so it can't catch more than the weaker reader does." if a != b else "A flag needs both, so what only one saw doesn't count.")


def missed(res):
    n = res.c["n"] - res.c["hits"]
    if not n:
        return "All of them were flagged."
    if n == 1 and res.no_verdict:
        return "The one that wasn't flagged lacks a verdict from a reader, and that counts as not caught."
    if n == 1:
        return "The one that wasn't flagged got past " + ("both readers." if res.past else "one of the two readers.")
    return f"Of the {{{{missed}}}} that weren't flagged, {{{{past}}}} got past both readers. Only {ONE} saw {{{{only1}}}} of them, and only {TWO} saw {{{{only2}}}}." + (" All {{missed}} lack a verdict from a reader, and that counts as not caught." if res.no_verdict == n > 1 else " {{no_verdict}} of the {{missed}} lack a verdict from a reader, and that counts as not caught." if res.no_verdict > 1 else " One of the {{missed}} lacks a verdict from a reader, and that counts as not caught." if res.no_verdict else "")


def back(res):
    """Do the flags of round 1 come back in round 2? After a READY only."""
    k, r = res.back, " ({{b_lo}}% to {{b_hi}}%)" if res.back_range else ""
    if k == "none":
        return "The first round had no flag that can be compared."
    t = f"Of {{{{b_n}}}} flags in the first round, {{{{b_hits}}}} came back in the second" if res.v["shares"]["flags_come_back"]["n"] > 1 else f"The first round had one flag to compare, and it {'came' if res.v['shares']['flags_come_back']['hits'] else 'did not come'} back"
    if k == "few":
        return t + ". That's too few to say more."
    return t + f", or {{{{b}}}}%{r}. Of all answers in the second round, {{{{b_any}}}}% were flagged. " + ("So a second asking mostly found the same mistakes, in this list and week." if k == "mostly" else "So flags often fail to come back. The answer may have changed, or a reader read it otherwise. A fact check should ask several times and report counts.") + " The registration sets no line for \"mostly\". We drew one at 75%, after the lock and before the score."


FLAGS_SHORT = "Of 100 flags, at least {{least}} are right, if the readers treat real answers as they treated ours."


def flags_right(res):
    return "Of 100 flags, at least {{least}} are right. That holds if the readers accuse real answers that aren't wrong no more often than the right ones we planted. Open the brand's page before you act on a flag." if res.sure else CANT_SAY


# what the study means for the reader, before anything else: the box on top of the report, and the line for your brand on the site (without a figure)
TRY = "Pick one fact that buyers need, such as your warranty. Ask an AI for it twice. Compare with your own page."
TODO = {
    "ready": ["Two AI readers may make a first check of what AI says about you. Keep the last word for a person.", OURS + "Open your page before you act on a flag.", "Don't read \"no flags\" as \"no mistakes\". Two AI readers can miss the same one."],
    "low": ["Don't read \"no flags\" as \"no mistakes\". Our two AI readers let too many of our planted mistakes pass.", OURS + "Compare the facts that matter most with your own page, flagged or not.", OPEN_PAGE],
    "accuse": ["Don't correct anything just because AI readers call it wrong. Ours accused too many right answers.", OURS + "Ask who opened the page behind each flag.", OPEN_PAGE],
    "low_accuse": ["Don't rely on AI readers alone, for a flag or for the lack of one. Ours made both kinds of error too often.", OURS + "Compare the facts that matter most with your own page.", OPEN_PAGE],
    "near_low": ["Don't rely yet on a count of mistakes that only AI readers made. We can't tell if ours catch enough.", OURS + "Compare the facts that matter most with your own page, flagged or not.", OPEN_PAGE],
    "near_accuse": ["Don't rely yet on a count of mistakes that only AI readers made. We can't tell if ours accuse too many right answers.", OURS + "Ask who opened the page behind each flag.", OPEN_PAGE],
    "near_both": ["Don't rely yet on a count of mistakes that only AI readers made. We can't tell if ours do it well enough.", OURS + "Compare the facts that matter most with your own page.", OPEN_PAGE],
    "few": ["Don't change anything because of this study. It has no result.", "You can still look for yourself. " + TRY, OPEN_PAGE]}
SO_WHAT = {
    "ready": "Two AI readers may make a first check of what AI says about you. Keep the last word for a person: open your page before you act on a flag, and don't read \"no flags\" as \"no mistakes\".",
    "low": "Don't read \"no flags\" as \"no mistakes\" in a fact check made by AI. Compare the facts that matter most with your own page, and open it before you act on a flag.",
    "accuse": "Don't correct anything just because an AI fact check calls it wrong. Open your page before you act on a flag.",
    "low_accuse": "Don't rely on AI readers alone to check what AI says about you. Compare the facts that matter most with your own page, and open it before you act on a flag.",
    "near_low": "Don't rely yet on a count of mistakes that only AI readers made. We can't tell if it's good enough. Compare the facts that matter most with your own page, and open it before you act on a flag.",
    "near_accuse": "Don't rely yet on a count of mistakes that only AI readers made. We can't tell if it's good enough. Open your page before you act on a flag.",
    "near_both": "Don't rely yet on a count of mistakes that only AI readers made. We can't tell if it's good enough. Compare the facts that matter most with your own page, and open it before you act on a flag.",
    "few": "Don't change anything because of this study. Compare what AI says about you with your own page, and open it before you act on a flag."}


# ---------------------------------------------------------------- corrected or added after the score: Entry 6 of the log quotes each sentence
AFTER = {
    "title": "AI can make a first check of what AI says about your brand",
    "line": "Two AI readers caught all {{c_n}} mistakes we planted, and they flagged no right answer of ours. Real mistakes can be vaguer than ours.",
    "todo": ["Check your returns period first. Both readers called {{x_returns_pct}}% of the AI answers about returns wrong.",
             "Got a fact check made by AI, from us or from anyone else? Open your page before you act on a flag.",
             "Don't read \"no flags\" as \"no mistakes\". A vague answer may slip past."],
    "each": "Each reader found all {{c_n}} mistakes. But {TWO} alone also called {{accused2}} of our right answers wrong. With two readers, none of them became a flag.",
    "bars": "Both readers flagged {{c_hits}} of {{c_n}} planted mistakes and {{w_hits}} of {{w_n}} right answers. They can still miss some. Each of ours was a clear mistake, about a fact that we picked.",
    "real": "Both called {{r_wrong_hits}} of {{r_n}} real answers wrong, or {{r_wrong}}% ({{r_wrong_lo}}% to {{r_wrong_hi}}%). It's a share of the answers to our own questions. Others would give another figure.",
    "worth": "At least {{least}} of 100 flags are right. That's a floor, set by the size of our test. It doesn't say that the other half are wrong.",
    "worth_long": "Of 100 flags, at least {{least}} are right, if the readers accuse real answers that aren't wrong no more often than the right ones we planted. That's a floor and no estimate: with {{w_n}} right answers we can't rule out false flags on up to {{w_hi}}% of them. The registration prints no figure below 50, and ours is just at that line. Open the brand's page before you act on a flag.",
    "looked": ["After the result, an AI session opened the {{r_wrong_hits}} flagged answers. That wasn't registered.",
               "**{{x_other}}** give another value than the page. **{{x_old}}** give an older one. In **{{x_beside}}** the page's value is there too, beside another one.",
               "For {{x_six}} returns periods all six answers were flagged, and for {{x_same}} of them all six gave the same number. So AIs that agree can be wrong together. Of the {{x_returns}} flagged answers on returns, {{x_30}} said 30 days.",
               "The readers differ on {{x_differ}} answers. In {{x_strict}}, {TWO} was too strict, such as on 100 days for 100 nights."],
    "so_what": "Start with your returns period: ask AI for it, and compare the answer with your page. Two AI models can make a first check of the rest. Open your page before you act on a flag, and don't take \"no flags\" for \"no mistakes\".",
    "site_line": "Two AI readers caught all {{c_n}} mistakes we planted. Real ones can be vaguer, so a person has the last word.",
    "found": "Two AI readers caught all {{c_n}} wrong brand facts we planted and flagged no right answer of ours. Real mistakes can be vaguer, so a person has the last word.",
    "ai": " A few were corrected or added after the result, and the study's log quotes them."}
CLIENTS = "We didn't test the check that our clients get. Their answers are longer, they're read against a whole list of facts, and one of the two AI models can be another one. OpenAI switches GPT-4o off on January 14, 2027."      # Entry 7
AFTER = {k: [x.replace("{TWO}", TWO).replace("{ONE}", ONE) for x in v] if isinstance(v, list) else v.replace("{TWO}", TWO).replace("{ONE}", ONE) for k, v in AFTER.items()}


def after_kinds(res):
    """Kinds of fact, most flagged first: (name, flagged, answers)."""
    n, k = res.after["answers by kind"], res.after["flags by kind"]
    none = [x for x in n if not k.get(x)]
    return sorted(((cap(KIND[x]), k[x], n[x]) for x in n if x not in none), key=lambda y: (-y[1] / y[2], y[0])) + [(cap(words(KIND[x] for x in sorted(none))), 0, sum(n[x] for x in none))]


def after_results(res):
    """Section 3.6 of the paper."""
    if not res.after:
        return ""
    return ("\n\n## 3.6 Looked at after the result {-}\n\nNothing in this section was registered or has a test. A session of Claude Opus 5.6 opened the {{r_wrong_hits}} flagged answers beside the words of the pages. No person did. The list is public (`flags_after_v1_56.csv`).\n\n"
            "*What kind of mistakes.* {{x_other}} of the {{r_wrong_hits}} answers give another value than the page and nothing else. {{x_old}} give a value that held earlier or that stands on an older page, such as the former name of a frequent flyer program. In {{x_beside}} the value of the page is in the answer too, beside another one or as a former one, and a person could argue about those. Each of the {{r_wrong_hits}} says something else than the page, or more than it. The list describes AI answers of two days and is no statement about any company or its products.\n\n"
            "*Which facts.* The flags fall on {{x_facts}} of the {{n_facts}} facts. {{x_returns}} of the {{r_wrong_hits}} are about the time to return goods, which is {{x_returns_pct}}% of the answers on that question. No answer about a founding year or an owner was flagged. For {{x_six}} of the {{x_returns_facts}} returns periods all six answers were flagged, and for {{x_same}} of these all six gave the same number. So AI systems can agree on a value that is not the page's. Of the {{x_returns}} answers, {{x_30}} said 30 days, {{x_shorter}} gave a shorter time than the page and {{x_longer}} a longer one.\n\n"
            "*Where the readers differ.* They differ on {{x_differ}} answers. In {{x_strict}} of them " + TWO + " called an answer wrong that holds the value of the page: it took 100 days for something else than 100 nights, or minded the day from which the days are counted, or an older value beside the right one. The rule for the readers says that nights count as days. In the other {{x_open}} the answer itself can be read in two ways, such as one that names the founders of a company when asked for its owner.\n\n"
            "*What both called right.* All {{x_right}} answers that both readers called right hold the value of the page, as a search by program for the value shows. So no plain mistake was found there. An answer with the right value and a wrong statement beside it would not show in such a search.")


def after_discussion(res):
    if not res.after:
        return ""
    return ("\n\nA count of {{c_hits}} out of {{c_n}} is easily read as \"it misses nothing\". Four things speak against that. Each planted mistake contradicts the page in plain words, while a real one can be vague, or wrong for some products only. The facts were chosen because a page states them in one sentence. Every question asked for one fact, so the answer had one place to look at. And the interval still allows a pair that misses 3 in 100 of such mistakes.\n\n"
            "One reader can do worse than two. " + TWO + " alone called {{accused2}} of the {{w_n}} planted right answers wrong. " + ONE + " called none of them wrong, so no flag came of it.\n\n"
            "For a brand the time to return goods is the place to start. That is a description of {{x_returns_facts}} such facts, and no test. A returns period changes more often than a founding year, which may be one reason, and this study cannot tell.")


# ---------------------------------------------------------------- the plain report
ASK_YOU = "Can AI check what AI says about your brand?"
TITLE = {"ready": "Two AI readers caught most of the wrong brand facts we planted", "low": "Two AI readers missed too many of the wrong brand facts we planted",
         "accuse": "Two AI readers called too many of our right answers wrong", "low_accuse": "Two AI readers made too many mistakes of both kinds"}
LINE = {
    "ready": "They caught {{c}}% of them. They also called {{w}}% of our planted right answers wrong. Real mistakes may be harder to see.",
    "low": "They caught {{c}}% of them. We had asked for clearly more than 80%.",
    "accuse": "It happened to {{w}}% of the right answers that we planted. We had asked for clearly less than 5%.",
    "low_accuse": "They caught {{c}}% of the wrong facts we planted, and they called {{w}}% of the right ones wrong. Both miss our bars.",
    "near_low": "We can't tell yet. They caught {{c}}% of the mistakes we planted, and the range takes in our bar of 80%.",
    "near_accuse": "We can't tell yet. They caught enough of our planted mistakes, but they may accuse too many right answers.",
    "near_both": "We can't tell yet. Neither of our two bars is clearly met, and neither is clearly missed.",
    "few": "We can't say. Too many answers or verdicts are missing."}
title = lambda res: AFTER["title"] if res.after else TITLE.get(res.key, ASK_YOU)      # noqa: E731
line = lambda res: AFTER["line"] if res.after else LINE[res.key] if res.key != "ready" or res.w["hits"] else LINE["ready"].replace("They also called {{w}}% of our planted right answers wrong.", "They called none of our planted right answers wrong.")      # noqa: E731
RULES_SAY = "So we give no share of wrong answers for the three AIs. Our rules, set before the first answer, don't allow one."


def what_we_did(res):
    return ("We planted mistakes on purpose", [f"We took {{{{n_facts}}}} facts from the pages of {N_BRANDS} brands, such as a warranty" + ("" if res.after else " or a founding year") + ". " + ("For each, a program wrote a wrong and a right answer." if res.after else "For each fact, a program wrote one wrong answer and one right answer."),
                                              "Two AI readers compared each answer with the page. They weren't told which answers were ours. If both say \"wrong\", that's a flag. " + ("They also read {{judged}} real answers from three AI models." if res.key != "few" else "They were also to read {{expected}} real answers from three AI models.")])


def answer(res):
    """The blocks on the right of page 1: what came out, and what it means."""
    k = res.key
    c = "Both readers flagged " + CAUGHT + ". The true share could be " + RANGE_C + "."
    w = "They also flagged " + ACCUSED + " (" + RANGE_W + ")."
    if k == "few":
        return [("What is missing", ["Nine in ten facts needed verdicts from both readers. That holds for each AI in each round, for our wrong answers and for our right ones. Too few: " + words(res.gaps) + "."]),
                ("The question stays open", ["We don't fill the gap with guesses. The counts we have are in the table, and nothing follows from them."])]
    if res.after:
        return [("Both bars are met", [AFTER["bars"]]), ("What they said about real answers", [AFTER["real"]]), ("What a flag is worth", [AFTER["worth"]])]
    if k == "ready":
        s = res.s["all"]["wrong"]["hits"]
        real = "Of {{r_n}} real answers, both readers called {{r_wrong}}% wrong ({{r_wrong_lo}}% to {{r_wrong_hi}}%) and {{r_right}}% right." if s else "Of {{r_n}} real answers, both readers called none wrong and {{r_right}}% right."
        return [("Both bars are met", [c.replace(". The true share could be " + RANGE_C, " (" + RANGE_C + ")"), w]), ("What they said about real answers", [real + " That's no figure for brand facts in general.", FLAGS_SHORT if res.sure else CANT_SAY])]
    if k in FAILED:
        other = ("The other bar, 5%, is met. " if res.w["hi"] < K.FALSE_MAX else "Whether the other bar, 5%, is met stays open. ") if k == "low" else "The other bar, 80%, is met. " if res.c["lo"] > K.CAUGHT_MIN else "Whether the other bar, 80%, is met stays open. "
        why = {"low": "The whole range of the first figure lies below our bar of 80%. " + other + RULES_SAY, "accuse": "The whole range of the second figure lies above our bar of 5%. " + other + RULES_SAY, "low_accuse": "The first range lies below our bar of 80%, and the second lies above our bar of 5%. " + RULES_SAY}[k]
        return [("What came out", [c, w]), ("Why that's a no", [why])]
    why = {"near_low": "The first range takes in our bar of 80%. The second clears its bar of 5%.", "near_accuse": "The first range clears our bar of 80%. The second takes in our bar of 5%.", "near_both": "The first range takes in our bar of 80%, and the second takes in our bar of 5%."}[k]
    return [("What came out", [c, w]), ("A \"not shown\" doesn't mean no", [why + " The readers may be good enough, and this test can't show it. " + RULES_SAY])]


def cant(res):
    return ["**How it goes with real mistakes.** We wrote the planted ones, and real ones may be harder to see. A kind of mistake that we didn't think of can get past both readers.",
            "**Who is right in the end.** No person checked a verdict, and no person read the flags. " + OPEN_PAGE.replace("Whatever our result is, open", "So open") + " That takes out mistaken flags. It doesn't find what both readers missed.",
            "**What other facts would bring.** " + ("Ours stand plainly on a page." if res.after else "Every fact is one that a brand states plainly on a page.") + " AI may do worse on facts that are hard to find.",
            "**Anything about one brand.** Each brand has two or three facts. The page itself can be out of date.",
            "**What the apps say.** We asked with web search off. The apps often search, and they may answer otherwise.", *(["**The check that our clients get.** We didn't test it. " + CLIENTS.split(". ", 1)[1]] if res.after else [])]


def in_batch(res):
    b = [NAMES[m] for m in res.batch]
    return "" if not b else f"{words(b)} {'was' if len(b) == 1 else 'were'} asked in batch, a cheaper and slower service. We haven't tested whether it gives the same answers. " + (f"Some calls to {words(NAMES[m] for m in res.mixed)} were single ones. " if res.mixed else "")


def how(res):
    return (f"The facts come from {N_BRANDS} brands of {N_FIRMS} companies in seven kinds of business. A second AI session opened every page again. Three AI models got one fixed question for each fact, twice, at least 20 hours apart. The two readers, {ONE} and {TWO}, gave none of those answers. "
            "Every second planted answer was hedged, the way AI often talks. " + ("" if res.after else "The hedges are in the table. ") + in_batch(res) + NEWEST + " We made no full search of the literature.")


INTERESTS = ("The author is employed by a consumer-electronics company. Other companies in the corporate group that employs the author, including its ad agencies, work with many brands, and some may be in this study. "
             "The group has also invested in or works with makers of the AI models measured here. The author's employer had no role in this research. "
             "Third System sells brand diagnostics, and a fact check is the first part of them. So a READY helps to sell it. That's one reason why the bars were set before any answer.")
RULE = "READY if the whole 95% range of the caught share lies above 80% and the whole range of the wrongly flagged share lies below 5%. NOT READY if one of them lies wholly on the wrong side of its bar. Anything else is NOT SHOWN READY. The bars are our choice."


def agreement(res):
    g = res.g
    one = lambda n, m: f"{n} " + ("can't be worked out" if g[m]["value"] is None else f"{{{{{m}}}}}" + (f" ({{{{{m}_lo}}}} to {{{{{m}_hi}}}})" if g[m]["lo"] is not None else ""))      # noqa: E731
    if g["same_verdict"]["value"] is None:
        return "No real answer has a verdict from both readers."
    return "The two readers gave the same verdict on {{same}}% of {{judged}} real answers" + (" ({{same_lo}}% to {{same_hi}}%)" if g["same_verdict"]["lo"] is not None else "") + f". Two figures that allow for chance: {one('alpha', 'alpha')} and {one('AC1', 'ac1')}. Note that {ALPHA}. This decides nothing."


def lazy(res):
    return "Two readers that always say \"right\" would catch none and accuse none. Two readers that said \"wrong\" as often as ours, but blindly, would flag about {{luck}}% of the wrong answers and just as many right ones."


def takes(res):
    most = "none" if res.most == 0 else "at most {{most}}"
    return "" if res.need is None or res.most is None else "By the exact range alone, a READY takes at least {{need}} flagged of the {{c_n}} wrong answers and allows " + most + " of the {{w_n}} right ones. The range over companies can ask for more."


def numbers(res):
    k = res.key
    asked = ("What we asked.", "{{sent}} questions to {{models}}, web search off, {{collected}}. {{read_n}} readings, {{read_on}}. Cost: ${{cost}}.")
    public = ("Where it's public.", "Rules, facts, every answer and both verdicts: github.com/thirdsystem-aias/aias, branch v1.56. The rules are locked at the tag v1.56-prereg-r1. Paper: thirdsystem.ai/studies/v1-56.")
    rng = lambda iv, x: f" (95% range {x})" if iv["lo"] is not None else ""      # noqa: E731
    first = [(f"The result: {WORD[k]}.", res.registered), ("The rule.", RULE + ("" if k == "few" else " " + takes(res)))]
    if k == "few":
        return first + [("Planted answers flagged.", "Wrong ones: {{c_hits}} of {{c_n}}. Right ones: {{w_hits}} of {{w_n}} judged. With so much missing, these counts decide nothing."), ("How much is missing.", f"{{{{judged}}}} of {{{{expected}}}} real answers have both verdicts, and {{{{on_file}}}} came in at all. Without a verdict, planted answers included: {{{{unread1}}}} for {ONE}, {{{{unread2}}}} for {TWO}."), ("Agreement on real answers.", agreement(res)), asked, public]
    out = [("Caught.", CAUGHT + rng(res.c, RANGE_C) + ". " + missed(res) + ("" if upfront(res) else kinds(res))), ("Wrongly flagged.", ACCUSED + rng(res.w, RANGE_W) + f". {ONE} called {{{{accused1}}}} of them wrong, and {TWO} {{{{accused2}}}}."), *first,
           ("Lazy readers and luck.", lazy(res)), ("If one reader were enough.", "It would catch {{either_c}} of the wrong answers and accuse {{either_w}} of the right ones. That isn't our rule, and it has no test.")]
    if k == "ready":
        out += [("Real answers.", "Share of the {{r_n}} real answers with two verdicts. Right {{r_right}}% ({{r_right_lo}}% to {{r_right_hi}}%), wrong {{r_wrong}}% ({{r_wrong_lo}}% to {{r_wrong_hi}}%), not stated {{r_none}}% ({{r_none_lo}}% to {{r_none_hi}}%), readers differ {{r_differ}}% ({{r_differ_lo}}% to {{r_differ_hi}}%). At least one reader said wrong: {{r_any}}% ({{r_any_lo}}% to {{r_any_hi}}%)."), ("What a flag is worth.", AFTER["worth_long"] if res.after else flags_right(res)), ("Do flags come back?", back(res))]
    return out + [("Agreement on real answers.", agreement(res) + (" " + AFTER["looked"][3] if res.after else "")), asked, public]


def table(res):
    """Page 3: how the planted answers were read, by the way they were put and by kind of fact; after a READY also the real answers."""
    name = lambda f: cap(FORM[f]) if f == "0" else FORM[f]      # noqa: E731
    rows = []
    for x, head in (("wrong", "Planted wrong answers: called wrong by"), ("right", "Planted right answers: called wrong by")):
        rows += [("cat", head), ("row", ["**How it was put**", "**Planted**", f"**{ONE}**", f"**{TWO}**", "**Both**"])] + [("row", [name(f), str(d["n"]), str(d["one"]), str(d["two"]), str(d["flagged"])]) for f, d in sorted(res.form[x].items())]
        rows.append(("row", ["**All**", *(f"**{sum(d[c] for d in res.form[x].values())}**" for c in ("n", "one", "two", "flagged"))]))
    rows += [("cat", "Flagged, by kind of fact"), ("row", ["", "**Wrong ones**", "**Flagged**", "**Right ones**", "**Flagged**"])] + [("row", [cap(KIND[k]), str(b[1]), str(b[0]), str(g[1]), str(g[0])]) for k, (b, g) in res.kind.items() if b[1]]
    lead = ["A flag needs both readers. Most rows are small, so read them as a rough guide. No row is a test."]
    if res.s:
        p = lambda d, v: pct(d[v], 0, 1) + "%"      # noqa: E731
        for by, label, say in (("by_model", "Real answers, by AI model", lambda k: NAMES[k]), ("by_kind", "Real answers, by kind of fact", lambda k: cap(KIND[k])), ("by_category", "Real answers, by kind of business", lambda k: cap(CATS[k])), ("by_round", "Real answers, by round", lambda k: f"Round {k}")):
            rows += [("cat", label), ("row", ["", "**Answers**", "**Right**", "**Wrong**", "**Not stated**"])] + [("row", [say(k), str(d["n"]), p(d, "right"), p(d, "wrong"), p(d, "not stated")]) for k, d in res.s[by].items()]
    end = "We wrote the wrong answers on purpose. They say nothing about any brand." + (" In the real answers the rest is where the readers differ. A gap between the AI models can come from the readers, so we read nothing into it. Nothing here is a statement about any company or its products." if res.s else " The real answers have no shares here, because the rules allow them only after a READY.")
    return {"title": "Every kind of mistake we planted", "cols": 2, "lead": lead, "end": end, "head": [""] * 5, "widths": [.4, .14, .17, .14, .15], "rows": rows}


def report(res):
    st = res.key == "few"
    left = [what_we_did(res), ("Why two readers", [AFTER["each"]])] if res.after else [what_we_did(res)] + ([] if st else [("How each reader did", [readers(res) if res.key != "ready" else readers(res).split(" A flag needs both")[0] + " A flag needs both.", styles(res) + (kinds(res) if upfront(res) else "")])])
    return {"title": title(res), "line": line(res), "first": ("What to do on Monday", ["• " + x for x in (AFTER["todo"] if res.after else TODO[res.key])]), "left": left, "right": answer(res),
            "limits": [("What this study can't tell you", cant(res)), *([("What kind of mistakes we found", AFTER["looked"][:3])] if res.after else []), ("How we worked", [how(res)])], "numbers": numbers(res), "table": table(res),
            "pointer": "The next page says what this study can't tell you and has the numbers with their ranges. The page after that has every kind of mistake we planted.",
            "must": [res.registered, "open the brand's page before you act on a flag", ALPHA, *([CANT_SAY] if res.key == "ready" and not res.sure else [])] if not (st and res.g["same_verdict"]["value"] is None) else [res.registered],
            "disc": {"conflicts_of_interest": INTERESTS, "held_out_brands": "We held back no result. Before the draw, a program took out the brands that carry a mark in the program's public list of ties. Consumer electronics and smart beds weren't among the kinds of business. One brand, Lee, left before the lock, because its new owner is on that list. The public files list every brand that we opened, kept or dropped.",
                     "ai_use": "Anthropic's Claude (Claude Opus 5.6) proposed the study and wrote the rules, the code and this report. Sessions of the same model read the brands' pages and checked the planted answers. The words for every ending were written after the lock and before the score." + (AFTER["ai"] if res.after else "") + " One of the two readers and one of the three models that answered are also Claude models. " + T.AUTHOR_LINE, "independence": T.INDEPENDENCE}}


def report_chart(res, P, out, f):
    """The chart of page 1, in several heights: the first that fits is used."""
    note = f(("MADE-UP TEST. " if res.madeup else "") + "Source: Third System™, AIAS™ v1.56." + (" Too much is missing, so there is no figure." if res.key == "few" else " Only the two rows \"both\" are tested."))
    d, files = res.form, []
    if res.after:
        note = "Source: Third System™, AIAS™ v1.56, web search off. No row is a test. The 4 flags on airline alliances are about one airline"
        for i, h in enumerate((2.8, 2.65, 2.5, 2.35, 2.2, 2.1, 2.0, 1.92)):
            p = out / f"figs/report_{i}.pdf"
            p.parent.mkdir(parents=True, exist_ok=True)
            P.bars(p, "Which real answers did both readers call wrong?", "Share of the answers about each kind of fact, for the 117 facts that we picked", [(f(n), x / y, f"{x} of {y}") for n, x, y in after_kinds(res)], note, right=.16, height=h, label_w=.24)
            files.append(p)
        return files
    c, w = res.c, res.w
    for i, h in enumerate((2.9, 2.6, 2.35, 2.15, 2.0, 1.85, 1.7, 1.6, 1.5)):
        p = out / f"figs/report_{i}.pdf"
        p.parent.mkdir(parents=True, exist_ok=True)
        if res.key == "few":
            P.page_of_lines(p, "Three of the ways in which we put a mistake", "The dots stand for the wrong fact or the true one", [("1", f("As of my last update it was …, but policies change, so please check the brand's website.")), ("2", f("It is either … or …")), ("3", f("It used to be … Today it is …"))], note, h)
        else:
            bar = lambda n, x, y: (n, x / y, f"{x} of {y}")      # noqa: E731
            items = [bar(f"Wrong ones: {ONE}", res.found[0], c["n"]), bar(f"Wrong ones: {TWO}", res.found[1], c["n"]), bar("Wrong ones: both (a flag)", c["hits"], c["n"]),
                     bar(f"Right ones: {ONE}", res.accused[0], w["n"]), bar(f"Right ones: {TWO}", res.accused[1], w["n"]), bar("Right ones: both (a flag)", w["hits"], w["n"])]
            P.bars(p, "Which of our planted answers did the readers call wrong?", "Long bars are good for the wrong ones and bad for the right ones", items, note, right=.16, height=h, label_w=.3, colours=[P.SOFT, P.SOFT, P.IND] * 2)
        files.append(p)
    return files


# ---------------------------------------------------------------- the charts of the paper
def charts(res):
    if res.key == "few":
        return {}
    say = lambda x, n: f"{x} of {n}"      # noqa: E731
    out = {}
    for name, key, iv, alone, bar, t, sub in (("chart_01", "wrong", res.c, res.found, 80, "Planted wrong answers: how many were called wrong", "Percent of the answers; the thick line is the 95% interval"), ("chart_02", "right", res.w, res.accused, 5, "Planted right answers: how many were called wrong", "Percent of the answers; the thick line is the 95% interval")):
        rows = [{"name": "Both readers (a flag)", "bold": True, "at": 100 * iv["value"], "interval": [100 * iv["lo"], 100 * iv["hi"]], "text": f"{say(iv['hits'], iv['n'])}"}]
        rows += [{"name": n, "at": 100 * x / iv["n"], "text": say(x, iv["n"]), "rule": i == 0} for i, (n, x) in enumerate(zip((ONE, TWO), alone))]
        rows += [{"name": "Flagged: " + low(FORM[f]).replace("\"", ""), "at": 100 * d["flagged"] / d["n"], "text": say(d["flagged"], d["n"]), "rule": i == 0} for i, (f, d) in enumerate(sorted(res.form[key].items()))]
        out[name] = {"rows": rows, "span": (0, 100), "lines": [(bar, f"{bar}%")], "ticks": [0, 25, 50, 75, 100], "unit": "%", "room": .2, "left": .4, "title": t, "sub": sub, "note": "Only the first row has a test", "file": "result_v1_56.json, coded_v1_56.csv"}
    if res.s:
        a = res.s["all"]["wrong"]
        rows = [{"name": "All real answers", "bold": True, "at": 100 * a["value"], "interval": [100 * a["lo"], 100 * a["hi"]], "text": f"{pct(a['value'])}% of {a['n']}"}]
        for by, f in (("by_model", lambda k: NAMES[k]), ("by_kind", lambda k: cap(KIND[k])), ("by_category", lambda k: cap(CATS[k]))):
            rows += [{"name": f(k), "at": 100 * d["wrong"], "text": f"{pct(d['wrong'])}% of {d['n']}", "rule": i == 0} for i, (k, d) in enumerate(res.s[by].items())]
        out["chart_03"] = {"rows": rows, "span": (0, 100), "lines": [], "ticks": [0, 25, 50, 75, 100], "unit": "%", "room": .2, "left": .27, "title": "Real answers that both readers called wrong", "sub": "Percent of the judged answers; the thick line is the 95% interval", "note": "No row has a test", "file": "result_v1_56.json"}
    return out


# ---------------------------------------------------------------- the site entry
FOUND = {      # at most 160 characters
    "ready": "Two AI readers caught {{c}}% of the wrong brand facts we planted and accused {{w}}% of the right ones. Each flag still needs a look at the brand's page.",
    "low": "Two AI readers caught only {{c}}% of the wrong brand facts we planted. By our rule that's too few to rely on them alone.",
    "accuse": "Two AI readers called {{w}}% of our planted right answers wrong. By our rule that's too many to rely on them alone.",
    "low_accuse": "Two AI readers caught {{c}}% of the wrong brand facts we planted and accused {{w}}% of the right ones. Neither figure is good enough.",
    "near_low": "We can't tell if two AI readers are good enough fact checkers. They caught {{c}}% of the wrong facts we planted ({{c_lo}}% to {{c_hi}}%).",
    "near_accuse": "We can't tell if two AI readers are good enough fact checkers. They may accuse too many right answers: {{w}}% ({{w_lo}}% to {{w_hi}}%).",
    "near_both": "We can't tell if two AI readers are good enough fact checkers. They caught {{c}}% of the wrong facts we planted and accused {{w}}% of the right ones.",
    "few": "Too many answers or verdicts are missing, so we can't say if two AI readers can check what AI says about a brand."}
VERDICT = {"ready": ("CONFIRMED", "Confirmed"), **{k: ("FALSIFIED", "Falsified") for k in FAILED}, **{k: ("UNDETERMINED", "Undetermined") for k in (*NEAR, "few")}}
SETUP = f"We took {{{{n_facts}}}} facts from the pages of {N_BRANDS} brands, and a program wrote a wrong and a right answer for each. Two AI readers judged them, mixed with real AI answers. A flag means that both said wrong. "
PLANTED = "We wrote these mistakes, and real ones may be harder to see. "


def figure(res):
    """The chart of the study's page: how many of the planted answers were flagged."""
    if res.key == "few":
        return None
    bar = lambda n, iv, bars, strong: {"label": n, "w": round(100 * iv["value"], 2), "text": pct(iv["value"], *bars) + "%", "strong": strong}      # noqa: E731
    rows = [[re.sub("\"", "", cap(FORM[f])), f"{d['flagged']} of {d['n']}", f"{res.form['right'][f]['flagged']} of {res.form['right'][f]['n']}" if f in res.form["right"] else "none planted"] for f, d in sorted(res.form["wrong"].items())]
    if res.after:
        rows = [[{"I believe it's …": "Put as a belief", "As of my last update …": "Put as true at the last update", "… doesn't have one, as far as I know": "Says that there is none"}.get(r[0], r[0]), *r[1:]] for r in rows]      # the site never says I or my
        return lambda f: {"id": "flags", "title": f("Which real answers did both readers call wrong?"), "sub": f("Share of the answers about each kind of fact, for the {{n_facts}} facts that we picked. A longer bar means more answers that don't match the brand's page."), "rows": [{"label": f(n), "w": round(100 * x / y, 2), "text": f"{x} of {y}", "strong": i == 0} for i, (n, x, y) in enumerate(after_kinds(res))],
                          "note": f("No row has a test. The 4 flags on airline alliances are about one airline."), "table": {"title": f("Our planted answers, by the way they were put"), "head": ["The answer", "Wrong ones flagged", "Right ones flagged"], "rows": [[f(x) for x in r] for r in rows], "more": None, "note": f(lazy(res))}}
    return lambda f: {"id": "flags", "title": f("How many of our planted answers did both readers call wrong?"), "sub": f("Share of the answers of each sort. A long first bar is good, and a short second one is good."), "rows": [bar("Wrong answers", res.c, BARS, True), bar("Right answers", res.w, BARF, False)],
                      "note": f("The first could be anywhere from " + RANGE_C + ", the second from " + RANGE_W + ". " + lazy(res)),
                      "table": {"title": f("By the way the answer was put"), "head": ["The answer", "Wrong ones flagged", "Right ones flagged"], "rows": [[f(x) for x in r] for r in rows], "more": None, "note": f("No single row was tested by itself.")}}


def site(res):
    k = res.key
    both = "Both flagged " + CAUGHT + " (" + RANGE_C + "), and " + ACCUSED + " (" + RANGE_W + ")."
    if k == "few":
        short = SETUP + res.registered + " We don't fill gaps with guesses, so the question stays open. " + OPEN_PAGE
        value = "Each AI in each round, and our wrong and our right answers, need two verdicts for 90% of the facts. Too few: " + words(res.gaps) + "."
        more = "{{judged}} of {{expected}} real answers have both verdicts. " + agreement(res)
    else:
        real = ("Of the {{r_n}} real answers, both called {{r_wrong}}% wrong ({{r_wrong_lo}}% to {{r_wrong_hi}}%) and {{r_right}}% right." + (" " + FLAGS_SHORT if res.sure else "")) if res.s else ""
        short = SETUP + both + " " + res.registered + (" " + real.strip() if real else "") + ("" if res.s else " " + OPEN_PAGE + " " + PLANTED.strip())
        value = both
        if res.after:
            short = SETUP + both + " " + res.registered + " Of the {{r_n}} real answers, both called {{r_wrong_hits}} wrong, or {{r_wrong}}% ({{r_wrong_lo}}% to {{r_wrong_hi}}%), and {{x_returns}} of those were about returns periods. Our mistakes were clear ones, and real ones can be vaguer."
        more = " ".join([AFTER["each"], AFTER["worth_long"], *(x.replace("**", "") for x in AFTER["looked"]), back(res), agreement(res)]) if res.after else " ".join([readers(res), missed(res), styles(res) + kinds(res), takes(res), *([flags_right(res), back(res)] if res.s else [cap(RULES_SAY[3:])]), agreement(res)])
    note = {"ready": "The fact check is READY by our rule. That says nothing about a single flag." + (" It's no sign that the readers miss nothing." if res.after else ""), "few": "NOT ENOUGH ANSWERS. The rule gives no verdict on the readers."}.get(k, f"The fact check is {WORD[k]}." + (" The readers may still be good enough." if k in NEAR else ""))
    return {"title": title(res), "found": AFTER["found"] if res.after else FOUND[k], "short": re.sub(r"\s+", " ", short), "ind": ["Running shoes", "Clothing and department stores", "Kitchenware", "Household goods", "Airlines"], "table_title": "One test",
            "intro": "The facts, the planted answers, the rules and the scorer were public before any AI was asked. The words for every ending were written before the score." + (" We corrected and added a few after the result, and the study's log quotes them." if res.after else ""),
            "rows": [{"id": "1", "name": "Flags by two AI readers hold", "role": "Main test", "value": value, "bar": RULE, "verdict": VERDICT[k][0], "shown": VERDICT[k][1], "ask": ASK_YOU, "note": note}],
            "so_what": AFTER["so_what"] if res.after else SO_WHAT[k], "line": AFTER["site_line"] if res.after else line(res), "figure": figure(res), "more": more + " " + NEWEST,
            "limits": "No person checked a verdict or read the flags. " + PLANTED + "A kind of mistake that we didn't think of can get past both readers. The facts are of a few kinds, and web search was off. " + OPEN_PAGE + (" " + CLIENTS if res.after else ""),
            "caption": quote(F.question(next(r for r in FACTS if r["brand"] == "Saatva" and r["kind"] == "warranty")) if any(r["brand"] == "Saatva" and r["kind"] == "warranty" for r in FACTS) else F.question(FACTS[0])) + " One of {{n_facts}} questions, one for each fact.", "topic": "Whether two AI readers can check the facts in AI answers about brands"}


# ---------------------------------------------------------------- the paper: no contractions and no first person, but for registered sentences, which are quoted
P_PLANTED = "The planted mistakes were written by a program, and real ones may be harder to see. "
P_OPEN = "Whatever the result, nobody should act on a flag without opening the brand's page."


def abstract(res):
    k = res.key
    t = f"A brand that asks an AI system about itself may get a wrong warranty, a wrong returns period or a wrong owner. AI could also do the checking, if its verdicts can be relied on. This pre-registered study tests that. It takes {{{{n_facts}}}} facts from the pages of {N_BRANDS} brands. For each fact a program wrote one wrong and one right answer, and two AI readers, {ONE} and {TWO}, compared them with the page. An answer is flagged if both call it wrong. "
    if k == "few":
        return t + "Too few answers have a verdict from both readers, so the study gives no result under its own rule. " + P_PLANTED + P_OPEN
    t += "The flags caught {{c_hits}} of {{c_n}} planted wrong answers ({{c}}%, 95% interval {{c_lo}} to {{c_hi}}) and accused {{w_hits}} of {{w_n}} planted right ones ({{w}}%, {{w_lo}} to {{w_hi}}). "
    t += {"ready": "Both bars set in advance, above 80% and below 5%, are met, and the registered word is READY. Of {{r_n}} real answers by three AI models, both readers called {{r_wrong}}% wrong ({{r_wrong_lo}} to {{r_wrong_hi}}). " + ("That is a share of the answers to these questions, and {{x_returns}} of the {{r_wrong_hits}} are about the time to return goods. Every planted mistake contradicts the page in plain words, so the count is no sign that the pair misses nothing. " if res.after else ""),
          "low": "The bar for the first figure was above 80%, and the whole interval lies below it. The registered word is NOT READY, and no share of wrong answers among real ones is given. ",
          "accuse": "The bar for the second figure was below 5%, and the whole interval lies above it. The registered word is NOT READY, and no share of wrong answers among real ones is given. ",
          "low_accuse": "The bars were above 80% and below 5%, and both are missed by the whole interval. The registered word is NOT READY, and no share of wrong answers among real ones is given. ",
          "near_low": "The first interval takes in the bar of 80%, so the registered word is NOT SHOWN READY. The readers may be good enough, and this list cannot show it. ",
          "near_accuse": "The second interval takes in the bar of 5%, so the registered word is NOT SHOWN READY. The readers may be good enough, and this list cannot show it. ",
          "near_both": "Both intervals take in their bar, 80% and 5%, so the registered word is NOT SHOWN READY. The readers may be good enough, and this list cannot show it. "}[k]
    return t + P_PLANTED + P_OPEN


formal = lambda s: s.replace("weren't", "were not").replace("wasn't", "was not").replace("can't", "cannot").replace("isn't", "is not").replace("doesn't count", "does not count").replace("That's", "That is").replace("as ours, but", "as these two, but").replace("We drew one at", "One was drawn at")      # noqa: E731


def share_table(res):
    t = "Table: Judged real answers, in percent of each row. No row has a test.\n\n| | Answers | Right | Wrong | Not stated | Readers differ |\n|:------------------------------|------:|------:|------:|---------:|---------:|\n"
    for by, f in (("by_model", lambda k: NAMES[k]), ("by_kind", lambda k: cap(KIND[k])), ("by_category", lambda k: cap(CATS[k])), ("by_round", lambda k: f"Round {k}")):
        for k, d in res.s[by].items():
            t += f"| {f(k).replace(chr(39) + 's', ' is')} | {d['n']} | " + " | ".join(pct(d[v], 0, 1) for v in (*S.V, S.DIFFER)) + " |\n"
    return t


def form_table(res):
    t = "Table: Planted answers called wrong, by the way they were put.\n\n| | Planted | " + ONE + " | " + TWO + " | Both |\n|:-----------------------------------------------|------:|------:|------:|------:|\n"
    for x in ("wrong", "right"):
        for f, d in sorted(res.form[x].items()):
            t += f"| {cap(x)}: {FORM[f]} | {d['n']} | {d['one']} | {d['two']} | {d['flagged']} |\n"
    return t


def results(res):
    k, q = res.key, "The registered text for this ending reads: " + quote(res.registered)
    if k == "few":
        return "The study has no result. For each of the three models, in each round, 90% of the facts need an answer that both readers judged, and so do the planted answers of each sort. At least 40 companies must be left. Too few were there: " + words(res.gaps).replace("that we planted", "that were planted") + ". " + q + "\n\nOf {{expected}} real answers, {{on_file}} are on file, and {{judged}} have two verdicts. Without a verdict, planted answers included, are {{unread1}} for " + ONE + " and {{unread2}} for " + TWO + ". Both readers flagged {{c_hits}} of {{c_n}} planted wrong answers and {{w_hits}} of the {{w_n}} planted right ones that were judged. These counts decide nothing. No share among the real answers is given. The cause is in the log (`osf/methodology/v1_56/DEVIATIONS.md`).\n\n" + formal(agreement(res)) + "\n\n" + form_table(res)
    a = "## 3.1 The main test {-}\n\nBoth readers flagged " + CAUGHT + " (95% interval {{c_lo}} to {{c_hi}}). They also flagged " + ACCUSED + " ({{w_lo}} to {{w_hi}}). The label is " + res.v["H1_flags_hold"]["label"].lower() + ", and the word for the fact check is " + WORD[k] + ". " + q + "\n\n"
    a += formal(takes(res)).replace("range", "interval") + " " + formal(lazy(res)) + " This comparison has no label and stands outside the registration: it was fixed before the score (`osf/methodology/v1_56/DEVIATIONS.md`).\n\n![Planted wrong answers.](figs/chart_01.pdf){width=100%}\n\n"
    a += "## 3.2 Each reader, and each way of putting it {-}\n\n" + formal(readers(res)) + " " + formal(missed(res)) + f" Of the {{{{w_n}}}} right answers, {ONE} called {{{{accused1}}}} wrong and {TWO} {{{{accused2}}}}. If one reader were enough for a flag, the flags would catch {{{{either_c}}}} of the wrong answers and accuse {{{{either_w}}}} of the right ones. That rule was not registered and has no test.\n\n"
    a += "Of the planted mistakes, {{plain}} of {{plain_n}} plain ones were flagged, and {{hedged}} of {{hedged_n}} hedged ones. " + (formal(styles(res)) if False else styles_paper(res)) + kinds(res).replace("it's", "it is") + (" The {{accused2}} right answers that " + TWO + " called wrong were all put as \"It's typically around …, depending on the product\", of which there were " + str(res.after["planted right answers in that form"]) + "." if res.after else "") + " Each hedge has six to eight wrong answers, so a single row is a rough guide.\n\n" + form_table(res) + "\n![Planted right answers.](figs/chart_02.pdf){width=100%}\n\n"
    if res.s:
        a += "## 3.3 The real answers {-}\n\nThe registration allows these figures only after a READY. No figure here has a test. Of {{r_n}} real answers with two verdicts, both readers called {{r_right}}% right (95% interval {{r_right_lo}} to {{r_right_hi}}), {{r_wrong}}% wrong ({{r_wrong_lo}} to {{r_wrong_hi}}) and {{r_none}}% not stated ({{r_none_lo}} to {{r_none_hi}}). On {{r_differ}}% they differed ({{r_differ_lo}} to {{r_differ_hi}}). At least one reader said wrong on {{r_any}}% ({{r_any_lo}} to {{r_any_hi}}). These are shares of answers to questions about a few kinds of facts. They are no figure for brand facts in general.\n\n"
        a += share_table(res) + "\nA difference between the models can come from the readers, since one reader has the same maker as one of the models and the other the same maker as another. The study reads nothing into it. "
        m = res.s["said_wrong_by_reader_and_model"]
        a += f"Each reader alone, {ONE} first and {TWO} second, said wrong on these shares of the answers of a model: " + words(f"{pct(m[x][S.R1])}% and {pct(m[x][S.R2])}% of the answers of {NAMES[x]}" for x in K.MODELS).replace("% of the answers of", "% for") + ".\n\n![Real answers that both readers called wrong.](figs/chart_03.pdf){width=100%}\n\n"
        a += "## 3.4 What a flag is worth {-}\n\n" + ("Of 100 flags, at least {{least}} are right, if the readers accuse a real answer that is not wrong no more often than a planted right one. The figure takes the lower end of the share flagged and the upper end of the share wrongly flagged. No person checked a flag." + (" It is the lowest figure that this test allows, and no estimate. Not one of the {{w_n}} planted right answers was accused, and a rate of false flags of up to {{w_hi}}% still cannot be ruled out. Set against the lower end of the share flagged, {{r_wrong_lo}}%, that rate alone could make up half of the flags. The figure stands just at 50, the line under which the registration prints none." if res.after else "") if res.sure else "The registered sentence applies here: " + quote(CANT_SAY) + (" At this share of flags, {{w_n}} planted right answers are too few to say more, even for a pair that accuses none of them." if res.too_small else " The upper end of the share wrongly flagged is too close to the lower end of the share of real answers flagged.")) + "\n\n" + formal(back(res)).replace("isn't", "is not") + "\n\n"
    else:
        a += "## 3.3 The real answers {-}\n\nThe rule allows shares of right and wrong among the real answers only after a READY. The scorer did not work them out, and this paper states none. The file with both verdicts on every answer is public.\n\n"
    return a + f"## {'3.5' if res.s else '3.4'} Do the readers agree? {{-}}\n\n" + formal(agreement(res)) + after_results(res)


def styles_paper(res):
    t = formal(styles(res)) if "\"" not in styles(res) else styles(res)      # what stands in quotes stays as it was planted
    if res.slips:
        t += " More than half of the mistakes put as " + words(FORM[f] for f in res.slips) + " got past the pair" + (", although the test as a whole says READY." if res.key == "ready" else ".")
    return t


def discussion(res):
    k = res.key
    if k == "few":
        return "A gap in the answers cannot be filled after the fact without changing the study. The registered question stays open, and nothing follows about the readers or about the three models. " + P_OPEN
    t = {"ready": ("These two AI readers found all the wrong facts that a program planted, and as a pair they accused no planted right answer." if res.after else "These two AI readers found most of the wrong facts that a program planted, and they seldom accused a right one.") + " They may serve as a first pass. A flag is still no verdict. A person who opens the brand's page takes out mistaken flags, and no such step finds the mistakes that both readers missed.",
         "low": "A fact check that lets this many planted mistakes pass can give false comfort. The absence of a flag does not show that an answer is right. A fact check by AI readers alone should not be sold as a count, and that holds for the one that Third System offers.",
         "accuse": "A fact check that accuses this many right answers sends a brand after mistakes that are not there. Where most answers are right, wrong accusations can outnumber the real finds. A fact check by AI readers alone should not be sold as a count, and that holds for the one that Third System offers.",
         "low_accuse": "The pair misses too much and accuses too much. Neither a flag nor the absence of one can be relied on. A fact check by AI readers alone should not be sold as a count, and that holds for the one that Third System offers.",
         "near_low": "The share caught may lie on either side of the bar. The result speaks neither for the readers nor against them. A longer list of facts could settle it.",
         "near_accuse": "The readers find enough of the planted mistakes. Whether they spare the right answers often enough stays open. With {{w_n}} planted right answers, very few wrong flags are enough to leave it open, so a longer list is needed.",
         "near_both": "Each figure may lie on either side of its bar. The result speaks neither for the readers nor against them. A longer list of facts could settle it."}[k]
    t += after_discussion(res)
    t += "\n\nThe bars are a choice, and no source sets them. The planted mistakes may be easier than real ones. In the made-up worlds of the registration, readers that miss a style of mistake nobody planted still get a READY, and the share of wrong answers then comes out too low." + (" The figure of {{r_wrong}}% has to be read with that in mind." if res.s else "")
    return t + "\n\n" + P_OPEN + " The registration says so for every ending."


def worlds():
    keep = (("AIs right 80%, readers agree well", "Both right on 98 of 100"), ("AIs right 80%, readers agree fairly", "Both right on 95 of 100"), ("AIs right 80%, readers agree badly", "Both right on 85 of 100"), ("AIs right 80%, one good and one bad reader", "One right on 98, one on 85"),
            ("AIs right 80%, both readers always say 'right'", "Both always say \"right\""), ("AIs right 80%, both readers always say 'wrong'", "Both always say \"wrong\""), ("AIs right 80%, both readers let one of the eight hedged forms pass", "Both let one of the eight hedges pass"), ("AIs right 80%, both readers let hedged wrong answers pass", "Both let every hedged mistake pass"),
            ("AIs right 80%, both readers let 30% of the real wrong answers pass, in a style we didn't plant", "Both miss a style that nobody planted"))
    out = []
    for name, say in keep:
        m = re.search(rf"^\| {re.escape(name)} \| [^|]+ \| ([^|]+) \| ([^|]+) \| (\d+) / (\d+) / (\d+) / (\d+) \|", REG, re.M) or T.stop("no made-up world " + name)
        out.append(f"| {say} | {m[1].strip()} | {m[2].strip()} | {m[3]} | {m[4]} | {m[5]} |")
    return "\n".join(out)


def questions():
    rows = {r["kind"]: r for r in reversed(FACTS)}
    n = Counter(r["kind"] for r in FACTS)
    return "\n".join(f"| {cap(KIND[k]).replace(chr(39) + 's', ' is')} | {n[k]} | {F.question(rows[k]).replace(' ' + K.ENDING, '')} |" for k in K.KINDS)


def appendix():
    n = Counter((r["category"], r["brand"]) for r in FACTS)
    return "# Appendix. The brands {-}\n\nThe number of facts is in brackets. The facts, their pages and the planted answers are in the public files. The planted wrong answers are false on purpose and say nothing about the brands.\n\n" + "\n\n".join(f"**{cap(CATS[c])}.** " + ", ".join(f"{b} ({n[c, b]})" for _, x, b in BRANDS if x == c) + "." for c in K.CATEGORIES)


def scorers(res):
    """What the second scoring program gave on the same file, in the words that fit."""
    (label, word), n, diff, gaps = res.second()
    t = "The scorer ran once. A second program, written by another session from the registration without opening the first, read the same file. "
    if (label, word) != (res.v["H1_flags_hold"]["label"], res.v["fact_check"]):
        return t + f"It gave the label \"{label.lower()}\" and the word {word}, where the study's scorer gave \"{res.v['H1_flags_hold']['label'].lower()}\" and {res.v['fact_check']}. The log says why."
    if not diff:
        return t + f"It gave the same label and word, and all {n} labels and figures are the same to nine decimals."
    return t + f"It gave the same label and word. Of the {n} labels and figures compared, {len(diff)} differ{'s' if len(diff) == 1 else ''}" + (f", by {max(gaps):.4f} at most." if gaps and max(gaps) >= 5e-5 else ", by less than 0.0001." if gaps and max(gaps) > 1e-9 else ".") + " The log says why."


def batch_paper(res):
    b = [NAMES[m] for m in res.batch]
    return "" if not b else f" {words(b)} {'was' if len(b) == 1 else 'were'} asked through the batch service of the maker, which answers within hours at a lower price, and the other models by single calls. This study did not test whether answers in batch are like live ones." + (f" Some calls to {words(NAMES[m] for m in res.mixed)} were single ones, so its figures mix the two.".replace("its figures", "their figures" if len(res.mixed) > 1 else "its figures") if res.mixed else "")


def references():
    t = T.section(REG, "References")
    return re.sub(r" Its two examples with two observers are among the tests of our program\.", "", re.sub(r" Read at ([^\s/]+)\S* on (\w+ \d+, \d+)\.", r" Read at \1 on \2.", t))


def blocks(res):
    return {"ABSTRACT": abstract(res), "RESULTS": results(res), "DISCUSSION": discussion(res), "WORLDS": worlds(), "QUESTIONS": questions(), "APPENDIX": appendix(), "REFERENCES": references(), "BATCH": batch_paper(res),
            "ORDER": "The models were asked {{sent}} questions ({{collected}}) and the readers judged {{read_n}} times ({{read_on}}). Answers and readings cost ${{cost}} together. " + scorers(res),
            "DECLARATIONS": T.declarations(REG, "Another session of the same model wrote the texts of this paper for every possible ending on December 30, 2026, after the lock and before the score, without seeing an answer or a verdict. A program chose among them and put in the figures." + (" The first of these sessions corrected and added some after the score (Entry 6 of the log)." if res.after else "")),
            "DAYS": "two days" if res.after else "a few days", "CORRECTED": " After the score some sentences were corrected or added, and Entry 6 of the log quotes each one, old and new. Section 3.6 and limit 10 are among them." if res.after else "",
            "LIMIT10": "\n10. **Clear mistakes.** Every planted mistake contradicts the page in plain words, also the hedged ones. An answer that is vague, or right for some products only, is harder to judge. Neither kind was planted." if res.after else ""}


if __name__ == "__main__":
    T.run(sys.modules[__name__])
