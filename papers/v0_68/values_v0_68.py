#!/usr/bin/env python3
"""Every printed number of the v0.68 paper, report and site page, read from the study's scored files. Written on December 23,
2026, before any answer of the study existed.

Result(folder) reads v68_verdicts.json and v68_brands.csv (written by the locked scorer), declared_runs_v0_68.json (the two
readings declared in DEVIATIONS Entry 3) and events_v0_68.json. It checks them against each other and holds .val (printed
values), .prov (source and full value), .h (five verdicts), .why (why the first is undetermined) and the switches that pick
sentences. Nothing is scored again. A folder with a MADE_UP file is made-up, and everything built from it carries a watermark.
Any other folder is read only with released=True."""
import csv
import hashlib
import json
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STUDY = ROOT / "osf/v68"
PREREG = STUDY / "prereg"
NAMES = {"claude-opus-4-5": "Claude Opus 4.5", "gpt-4o": "GPT-4o", "gpt-4o-mini": "GPT-4o mini", "gemini-2.5-flash-lite": "Gemini 2.5 Flash-Lite",
         "claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-carbon": "Gemini 4 Carbon"}
TESTS = ("H_Model_Change", "H_Carry", "H_Model_Change_Item", "H_Model_Change_Ratio", "H_Inclusion_Carry")      # H1 to H5 of the paper
WORD = {"CONFIRMED": "confirmed", "FALSIFIED": "falsified", "UNDETERMINED": "undetermined", "MARGINAL": "marginal", "SMALL CHANGE": "a small change"}
FILES = ("v68_verdicts.json", "v68_brands.csv")
EXTRA = ("declared_runs_v0_68.json", "events_v0_68.json")
SMALL, ITEM_SMALL, MIN_AGAIN, MIN_BRANDS, CALLS = 0.10, 0.15, 0.40, 25, 360
# Sentences that depend on a size use these rules, fixed before any answer:
LONGER = 1.25          # names per answer of one generation over the other: at or above this, or below its inverse, is "clear"
EMPTY = 0.05           # share of a model's answers that name no listed brand: from here on the text says so with the result
CUT = 0.05             # share of a model's answers cut at the limit: same
SETTINGS = 0.10        # settings: a gap at or above this is called lower or higher
# DEVIATIONS Entry 3: ties that the locked scorer doesn't mark.
SUPPLY = {("cars", b) for b in ("BMW", "Bentley", "Cadillac", "Chevrolet", "Ford", "Hyundai", "Lucid", "Mercedes-Benz", "Polestar", "Porsche", "Rivian", "Tesla", "Toyota", "Volkswagen")} | \
    {("skincare", b) for b in ("Lancôme", "SkinCeuticals", "La Roche-Posay", "CeraVe")} | \
    {("cosmetics", b) for b in ("Maybelline", "L'Oréal Paris", "NYX Professional Makeup", "Giorgio Armani Beauty")}
AGENCY = {("cars", "Chevrolet"), ("cars", "BMW"), ("cars", "Bentley"), ("premium spirits", "Jack Daniel's"), ("skincare", "Eucerin")}
OWNED = {("headphones", "Denon")}
OPTIONS = (("claude-opus-4-5",), ("gpt-4o", "gpt-4o-mini"), ("gemini-2.5-flash-lite",), ("claude-fable-5-2",), ("gpt-6-astra",), ("gemini-4-carbon",))
NUM = ["none", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
MEASURE = (("s", "H_Model_Change", SMALL), ("k", "H_Model_Change_Item", ITEM_SMALL), ("r", "H_Model_Change_Ratio", SMALL), ("i", "H_Inclusion_Carry", None))
SEATS = ("Anthropic's older seat", "OpenAI's older seat", "Google's older seat", "Anthropic's newest seat", "OpenAI's newest seat", "Google's newest seat")


def rnd(x, n):
    return str(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))


def safe(x, n=2, bars=()):
    """Rounded, with more decimals if rounding would hide which side of a bar the value is on."""
    if x is None or x != x:
        return "not computable"
    for k in range(n, n + 4):
        s = rnd(x, k)
        if all((float(s) > b) == (x > b) and (float(s) < b) == (x < b) for b in bars):
            break
    s = s.lstrip("-") if float(s) == 0 else s
    return s.replace("-", "−")


def percent(x, n=0):
    return rnd(100 * x, n) + "%"


def words(xs):
    xs = list(xs)
    return "" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def count(n):
    return NUM[n] if n < 11 else str(n)


def pval(p):
    return "below 0.001" if p < 0.001 else rnd(p, 3)


def read(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def tie_marks(category, brand):
    k = (category, brand)
    return ("§" if k in OWNED else "") + ("†" if k in AGENCY else "") + ("‡" if k in SUPPLY else "")


class Result:
    def __init__(self, folder, released=False):
        self.dir = Path(folder).resolve()
        self.madeup = (self.dir / "MADE_UP").exists()
        if not self.madeup and not released:
            raise SystemExit("REFUSED: these aren't made-up results. Add --released once the result may be read")
        if self.madeup and released:
            raise SystemExit("REFUSED: --released with a made-up folder")
        side = self.dir if self.madeup else HERE
        self.v = json.loads((self.dir / FILES[0]).read_text(encoding="utf-8"))
        self.ev = json.loads((side / EXTRA[1]).read_text(encoding="utf-8"))
        self.sha = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in [self.dir / f for f in FILES] + [side / f for f in EXTRA] if p.exists()}
        self.val, self.prov = {}, {}
        self.h = {t: self.v[t]["verdict"] for t in TESTS}
        x = self.v["H_Model_Change"]
        self.answers()
        self.short = "drop" not in x or x["drop"]["est"] is None                # no number exists
        if self.short:
            self.why = "short" if "drop" not in x else "few"
            self.set("n_s", x.get("n"), x.get("n", "none"), "H_Model_Change.n")
            return
        self.declared = json.loads((side / EXTRA[0]).read_text(encoding="utf-8"))
        self.table = read(self.dir / FILES[1])
        self.tests()
        self.around()
        self.parts()
        self.rows()
        self.audit()

    def set(self, k, value, printed, source):
        self.val[k] = str(printed)
        self.prov[k] = {"value": value, "printed": str(printed), "source": source}

    # ---------------------------------------------------------------- the answers: who answered, what is missing
    def answers(self):
        v = self.v
        for k in ("collected_on", "author_read", "event_note"):
            self.set(k, self.ev[k], self.ev[k], EXTRA[1])
        self.set("cost", self.ev["cost_usd"], rnd(self.ev["cost_usd"], 2), EXTRA[1])
        self.set("hours", self.ev["hours"], rnd(self.ev["hours"], 1), EXTRA[1])
        o = self.ev.get("answered_by_another_model", 0)
        self.set("other_model", o, o, EXTRA[1])
        n = {m: round(x * CALLS) for m, x in v["answered"].items()}
        self.n_answers = n
        self.set("n_answers", sum(n.values()), f"{sum(n.values()):,}", "answered x 360, summed")
        self.set("n_missing", 7 * CALLS - sum(n.values()), f"{7 * CALLS - sum(n.values()):,}", "2,520 minus the answers")
        self.old, self.new = v["old_seats"], v["new_seats"]
        r = len(v.get("rounds_used", []))
        self.n_rounds = r
        self.set("rounds", r, NUM[r], "rounds_used")
        self.standin = "gpt-4o-mini" in self.old
        self.set("old_models", self.old, words(NAMES.get(m, "an empty seat") for m in self.old), "old_seats")
        self.set("new_models", self.new, words(NAMES.get(m, "an empty seat") for m in self.new), "new_seats")
        full = {m for m, x in v["answered"].items() if x >= 0.9}                 # with no complete round the scorer names nobody
        gone = [w for w, g, s in zip(SEATS, OPTIONS, self.old + self.new) if s is None and not full & set(g)]
        self.gone = gone
        self.set("empty_seats", gone, words(gone) or "none", "old_seats and new_seats")
        low = {NAMES[m]: v["answered"].get(m, 0) for m in NAMES if v["answered"].get(m, 0) < 0.9}
        self.set("low_models", low, words(f"{m} ({percent(x)})" for m, x in low.items()) or "none", "answered below 0.90")
        z = v.get("D_Answers_that_name_no_listed_brand", {})
        s = {m: k / max(n[m], 1) for m, k in z.items()}
        self.silent = [m for m, x in s.items() if x >= EMPTY and m in self.old + self.new]
        self.set("silent_all", z, words(f"{NAMES[m]} {k}" for m, k in z.items()), "D_Answers_that_name_no_listed_brand")
        self.set("silent_total", sum(z.values()), sum(z.values()), "D_Answers_that_name_no_listed_brand, summed")
        self.set("silent_who", self.silent, words(f"{NAMES[m]} ({percent(s[m])})" for m in self.silent) or "no model", "share of 5% or more")
        c = v.get("D_Cut_at_limit", {})
        cs = {m: k / max(n[m], 1) for m, k in c.items()}
        self.cut = [m for m, x in cs.items() if x >= CUT and m in self.old + self.new]
        self.set("cut_total", sum(c.values()), sum(c.values()), "D_Cut_at_limit, summed")
        self.set("cut_who", self.cut, words(f"{NAMES[m]} ({percent(cs[m])})" for m in self.cut) or "no model", "share of 5% or more")

    # ---------------------------------------------------------------- the five tests
    def tests(self):
        v = self.v
        for t, k in zip(TESTS, ("v1", "v2", "v3", "v4", "v5")):
            self.set(k, self.h[t], WORD[self.h[t]], t + ".verdict")
        for p, t, bar in MEASURE:
            x = v[t]
            self.set("n_" + p, x["n"], x["n"], t + ".n")
            again = x.get("again")
            if again is None and x["old_again"]["est"] is not None:
                b, d = (max(x[q]["est"], 0) for q in ("old_again", "new_again"))
                again = (b * d) ** .5
            self.set("again_" + p, again, safe(again, 2, (MIN_AGAIN,)), t + ".again")
            lv = {"i": (0.70, 0.50), "s": (0.50, 0.30)}.get(p, ())
            for q in ("across", "old_again", "new_again", "drop"):
                self.set(f"{q}_{p}", x[q]["est"], safe(x[q]["est"], 2, lv if q == "across" else ()), f"{t}.{q}.est")
                self.set(f"{q}_lo_{p}", x[q]["lo"], safe(x[q]["lo"], 2, (0,) if q == "drop" else ()), f"{t}.{q}.lo")
                self.set(f"{q}_hi_{p}", x[q]["hi"], safe(x[q]["hi"], 2, ((bar, 0) if bar else (0,)) if q == "drop" else ()), f"{t}.{q}.hi")
        x, g = v["H_Model_Change"], v["H_Model_Change"]["again"]
        self.low_again = g < MIN_AGAIN
        self.why = "" if self.h["H_Model_Change"] != "UNDETERMINED" else "few" if x["n"] < MIN_BRANDS else "noisy" if x["drop"]["hi"] < SMALL else "wide"

    # ---------------------------------------------------------------- what surrounds the tests
    def around(self):
        v, E = self.v, self.v["D_Extra"]
        c = E["counts"]
        for k, a in (("c_listed", "listed"), ("c_named", "named_in_every_round"), ("c_six", "six_mentions_in_every_round"), ("c_score", "score_in_every_round"), ("c_common", "common_set")):
            self.set(k, c[a]["all"], c[a]["all"], f"D_Extra.counts.{a}")
        cat = {"v19": "headphones", "v20": "skincare", "v21": "cosmetics", "v22": "cars", "v23": "premium spirits"}
        self.set("c_by_cat", c["score_in_every_round"], words(f"{c['score_in_every_round'].get(s, 0)} in {n}" for s, n in cat.items()), "D_Extra.counts.score_in_every_round")
        for k, q in (("ps", "score"), ("pk", "kappa")):
            z = E["questions_too"][q]
            self.set(k + "_lo", z[0], safe(z[0], 2, (0,)), f"D_Extra.questions_too.{q}")
            self.set(k + "_hi", z[1], safe(z[1], 2, (0,)), f"D_Extra.questions_too.{q}")
        z = E["questions_too"]["score"]
        self.q_zero = z[0] <= 0 <= z[1]
        P = E.get("points")
        self.points = P
        for k, a in (("pt_across", "across"), ("pt_again", "again"), ("pt_more", "across_minus_again"), ("pt_signed", "signed_old_to_new")):
            z = P[a] if P else {"est": None, "lo": None, "hi": None}
            for q in ("est", "lo", "hi"):
                self.set(k + ("" if q == "est" else "_" + q), z[q], safe(z[q], 1, (0,) if k in ("pt_more", "pt_signed") else ()), f"D_Extra.points.{a}.{q}")
        sg = P["signed_old_to_new"] if P else {"est": 0, "lo": -1, "hi": 1}
        self.level = "none" if not P else "up" if sg["lo"] > 0 else "down" if sg["hi"] < 0 else "flat"
        self.set("pt_size", abs(sg["est"]), safe(abs(sg["est"]), 1), "D_Extra.points.signed_old_to_new, size")
        for k in ("score", "ratio", "kappa", "ac1"):
            z = E["common_set"][k]["drop"]
            self.set("cs_" + k, z["est"], safe(z["est"]), f"D_Extra.common_set.{k}.drop")
            self.set("cs_" + k + "_ci", [z["lo"], z["hi"]], "not computable" if z["lo"] is None else f"{safe(z['lo'], 2, (0,))} to {safe(z['hi'], 2, (0,))}", f"D_Extra.common_set.{k}.drop")
            w = [x for x in E["with_inclusion"][k] if x == x]
            self.set("wi_" + k, w, f"{safe(min(w))} to {safe(max(w))}" if w else "not computable", f"D_Extra.with_inclusion.{k}, by round")
        nl = v.get("D_Null_questions_only")
        self.set("null_mean", nl and nl["mean"], safe(nl["mean"]) if nl else "not computed", "D_Null_questions_only.mean")
        self.set("null_p95", nl and nl["p95"], safe(nl["p95"]) if nl else "not computed", "D_Null_questions_only.p95")
        self.set("null_p", nl and nl["p"], pval(nl["p"]) if nl else "not computed", "D_Null_questions_only.p")
        self.null_above = bool(nl) and nl["p"] < 0.05
        d = v["D_Settings"]
        gap = None if d.get("december_with_now") is None else d["now_with_now"] - d["december_with_now"]
        self.settings = "none" if gap is None else "lower" if gap >= SETTINGS else "higher" if gap <= -SETTINGS else "alike"
        self.set("set_n", d.get("brands"), d.get("brands", "no"), "D_Settings.brands")
        for k in ("december_with_now", "now_with_now"):
            self.set(k, d.get(k), safe(d.get(k)), f"D_Settings.{k}")
        L = {m: sum(x) / len(x) for m, x in v["D_Names_per_answer"].items()}
        a, b = (sum(L[m] for m in g) / 3 for g in (self.old, self.new))
        self.set("len_old", a, rnd(a, 1), "D_Names_per_answer, mean of the older models")
        self.set("len_new", b, rnd(b, 1), "D_Names_per_answer, mean of the newest models")
        self.set("len_all", L, words(f"{NAMES[m]} {rnd(x, 1)}" for m, x in L.items()), "D_Names_per_answer, mean over rounds")
        self.length = "longer" if b >= LONGER * a else "shorter" if a >= LONGER * b else "alike"

    # ---------------------------------------------------------------- the same drop on parts of the data
    def parts(self):
        v, R = self.v, []

        def add(name, x):
            if x and x.get("drop") and x["drop"]["est"] is not None:
                g = x.get("again")
                g = (max(x["old_again"]["est"], 0) * max(x["new_again"]["est"], 0)) ** .5 if g is None else g
                R.append({"name": name, "n": x["n"], "across": x["across"]["est"], "again": g, "drop": x["drop"]["est"], "lo": x["drop"]["lo"], "hi": x["drop"]["hi"]})
        add("The test", v["H_Model_Change"])
        add("Without six brands with an ownership or agency tie", v["S_Without_tied_brands"])
        for n, x in self.declared["runs"].items():
            add(n, x)
        for c, x in v["S_Leave_category_out"].items():
            add(f"Without {c}", x)
        for x in v["D_Other_older_sets"]:
            if x["older"] != self.old:
                add("With " + words(NAMES[m] for m in x["older"] if m not in self.old) + " in OpenAI's older seat", x["score"])
        add("Floor of nine mentions", v["S_Floor_nine"])
        add("Published coding", v["S_Published_coding"]["score"])
        if "S_Without_cut_answers" in v:
            add("Without answers cut at the limit", v["S_Without_cut_answers"]["score"])
        self.runs = R

        def word(r):
            return "drop" if r["lo"] > 0 else "small" if r["hi"] < SMALL and r["again"] >= MIN_AGAIN else "open"
        self.differ = [r["name"] for r in R[1:] if word(r) != word(R[0])]
        n = len(R) - 1
        self.set("parts_n", n, count(n), "rows below the first")
        self.set("parts_same", n - len(self.differ), count(n - len(self.differ)), "rows whose interval has the same reading as the test")
        self.set("parts_differ", self.differ, words(x[0].lower() + x[1:] for x in self.differ) or "none", "rows with another reading")
        self.set("parts_lo", min(r["drop"] for r in R[1:]), safe(min(r["drop"] for r in R[1:])), "smallest drop on a part")
        self.set("parts_hi", max(r["drop"] for r in R[1:]), safe(max(r["drop"] for r in R[1:])), "largest drop on a part")
        q = [x["drop"]["est"] for x in v["S_Leave_question_out"] if x["drop"]["est"] is not None]
        self.set("lq_lo", min(q) if q else None, safe(min(q)) if q else "not computable", "S_Leave_question_out, smallest drop")
        self.set("lq_hi", max(q) if q else None, safe(max(q)) if q else "not computable", "S_Leave_question_out, largest drop")

    def rows(self):
        r, self.brand_rows = self.n_rounds, []
        f = lambda q, p: [float(q[f"{p}_{i + 1}"]) for i in range(r) if q[f"{p}_{i + 1}"] != ""]      # noqa: E731
        for q in self.table:
            o, n = f(q, "score_old"), f(q, "score_new")
            self.brand_rows.append({"category": q["category"], "brand": q["brand"], "marks": tie_marks(q["category"], q["brand"]), "old": sum(o) / r if len(o) == r else None, "new": sum(n) / r if len(n) == r else None,
                                    "old_range": (min(o), max(o)) if len(o) == r else None, "new_range": (min(n), max(n)) if len(n) == r else None,
                                    "inc_old": sum(f(q, "inclusion_old")) / r, "inc_new": sum(f(q, "inclusion_new")) / r})
        self.both = [q for q in self.brand_rows if q["old"] is not None and q["new"] is not None]
        self.set("both", len(self.both), len(self.both), "v68_brands.csv: a score in every round of both generations")
        for k, a, b in (("only_old", "old", "new"), ("only_new", "new", "old")):
            n = sum(q[a] is not None and q[b] is None for q in self.brand_rows)
            self.set(k, n, n, f"v68_brands.csv: a score in every {a} round, and not in every round of the other generation")

    def audit(self):
        """The scored files agree with each other, and every verdict follows from its numbers by the registered rules."""
        v = self.v

        def label(x, bar):
            d, g = x["drop"], x["again"]
            if x["n"] < MIN_BRANDS or g is None or g != g:
                return "UNDETERMINED"
            if d["lo"] > 0:
                return "SMALL CHANGE" if d["hi"] < bar else "CONFIRMED"
            return "FALSIFIED" if d["hi"] < bar and g >= MIN_AGAIN else "UNDETERMINED"

        def level(x, hi, lo, n):
            return "UNDETERMINED" if n < MIN_BRANDS else "CONFIRMED" if x >= hi else "FALSIFIED" if x < lo else "MARGINAL"
        s = v["H_Model_Change"]
        assert s["verdict"] == label(s, SMALL), s
        assert v["H_Model_Change_Item"]["verdict"] == label(v["H_Model_Change_Item"], ITEM_SMALL)
        assert v["H_Model_Change_Ratio"]["verdict"] == label(v["H_Model_Change_Ratio"], SMALL)
        assert v["H_Carry"]["verdict"] == level(s["across"]["est"], .5, .3, s["n"]) and v["H_Carry"]["across"]["est"] == s["across"]["est"]
        assert v["H_Inclusion_Carry"]["verdict"] == level(v["H_Inclusion_Carry"]["across"]["est"], .7, .5, v["H_Inclusion_Carry"]["n"])
        assert abs(s["again"] - s["across"]["est"] - s["drop"]["est"]) < 1e-9
        assert len(self.both) == s["n"] == self.prov["c_score"]["value"], (len(self.both), s["n"])
        assert len(self.table) == 112 and sum(q["marks"] != "" for q in self.brand_rows) == 25


# ---------------------------------------------------------------- filling
def expand(text, blocks):
    for _ in range(12):
        text = re.sub(r"\{\{B:(\w+)\}\}", lambda m: blocks[m.group(1)], text)
    assert "{{B:" not in text, "a text block refers to itself"
    return text


def sentences(text):
    return re.split(r"(?<=[.!?])\s+(?=[A-Z\"“{\[<])|\n\n", text)


def interval_audit(text, where=""):
    """A drop never stands without its interval in the same sentence. Runs on expanded text whose keys are still open."""
    n = 0
    for s in sentences(text):
        for p in "skri":
            if f"{{{{drop_{p}}}}}" in s:
                n += 1
                if f"{{{{drop_lo_{p}}}}}" not in s or f"{{{{drop_hi_{p}}}}}" not in s:
                    raise SystemExit(f"{where}: a drop stands without its interval: {s}")
    return n


def fill(text, res):
    used = set()

    def rep(m):
        used.add(m.group(1))
        return res.val[m.group(1)]
    return re.sub(r"\{\{(\w+)\}\}", rep, text), used
