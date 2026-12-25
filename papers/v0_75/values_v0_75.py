#!/usr/bin/env python3
"""Every printed number of the v0.75 paper, report and site page, read from the study's scored files. Written on December 23, 2026,
before any answer of the study existed.

Result(folder) reads v75_verdicts.json, margins_v0_75.csv and events_v0_75.json, checks the verdicts against the registered rules, and
holds .val (printed values), .prov (source and full value), .h (three verdicts) and the switches that pick sentences. Nothing is scored
again; the margins are worked out from the registered kappa and style term with the registered formula. A folder with a MADE_UP file is
made-up, and everything built from it says so. Any other folder is read only with released=True."""
import csv
import json
import math
import os
import re
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AIAS_ROOT", HERE.parents[1]))
STUDY = ROOT / "osf/v75"
TESTS = ("H_Transfer", "H_Typical", "H_Six")                      # H1 to H3 of the paper
WORD = {"CONFIRMED": "confirmed", "FALSIFIED": "falsified", "MARGINAL": "marginal", "UNDETERMINED": "undetermined"}
MODELS = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-carbon": "Gemini 4 Carbon"}
CALLS, Z = 1890, 1.959964
SILENT = 0.05                       # share of a model's answers that name no listed brand: from here on the text says so with the result
OTHER_ASKED = date(2026, 12, 19)    # the day of the other authors' questions
NUM = ["no", "one", "two", "three", "four", "five"]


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
    return s.replace("-", "\u2212")


def pct(x, bars=()):
    return safe(round(100 * x, 9), 0, [100 * b for b in bars]) + "%"


def words(xs):
    xs = list(xs)
    return "" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def margin(p, kappa, q, style=0.0):
    n = 1 / (kappa / q + style)
    c, h = (p + Z * Z / (2 * n)) / (1 + Z * Z / n), Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / (1 + Z * Z / n)
    return max(0.0, c - h), min(1.0, c + h)


def gap(p, kappa, q, style=0.0):
    return min(1.0, Z * math.sqrt((kappa / q + style) * 2 * p * (1 - p)))


class Result:
    def __init__(self, folder, released=False):
        self.dir = Path(folder).resolve()
        self.madeup = (self.dir / "MADE_UP").exists()
        if self.madeup == bool(released):
            raise SystemExit("REFUSED: made-up results are read without --released, and real ones only with it, once the result may be read")
        self.v = json.loads((self.dir / "v75_verdicts.json").read_text(encoding="utf-8"))
        self.ev = json.loads(((self.dir if self.madeup else HERE) / "events_v0_75.json").read_text(encoding="utf-8"))
        self.val, self.prov = {}, {}
        self.h = {t: self.v[t]["verdict"] for t in TESTS}
        self.answers()
        self.short = "held" not in self.v["H_Transfer"]           # everything is undetermined and no number exists
        if self.short:
            self.why = "model" if "model" in self.v["H_Transfer"].get("why", "") else "categories"
            return
        p = self.dir / "margins_v0_75.csv"
        self.table = list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []
        self.tests()
        self.margins()
        self.around()
        self.parts()
        self.audit()
        self.after()

    def after(self):
        """What the checks after the result say (sensitivity/). A real text isn't made without them. For made-up folders missing files count as passed."""
        d = self.dir if self.madeup else STUDY / "sensitivity"
        say = lambda n, other: (d / n).read_text(encoding="utf-8") if (d / n).exists() or not self.madeup else other      # noqa: E731
        if "THE SAME" not in say("second_scorer_v0_75.txt", "THE SAME"):
            raise SystemExit("REFUSED: the second scorer doesn't give the same labels")
        t = self.v["H_Transfer"]
        self.set("inside", t["held"] * t["brands"], round(t["held"] * t["brands"]), "H_Transfer.held times H_Transfer.brands")
        n = int(re.search(r"(\d+) of 200 seeds agree", say("seed_check_v0_75.txt", "200 of 200 seeds agree")).group(1)) if self.typical else None
        self.set("seeds", n, n if self.typical else "no", "sensitivity/seed_check_v0_75.txt")
        self.seedy = self.typical and n < 190
        x = json.loads(say("two_spellings_v0_75.json", '{"answers_affected": 0, "same_labels": true, "with_the_two_spellings": {"held": 0, "labels": {}}}'))
        self.spell = "none" if not x["answers_affected"] else "same" if x["same_labels"] else "moves"
        self.set("spell_n", x["answers_affected"], x["answers_affected"], "sensitivity/two_spellings_v0_75.json")
        self.set("spell_held", x["with_the_two_spellings"]["held"], pct(x["with_the_two_spellings"]["held"], (.9, .8)), "sensitivity/two_spellings_v0_75.json")
        new = {k: v for k, v in x["with_the_two_spellings"]["labels"].items() if v != self.h[k]}
        self.set("spell_labels", new, words(f"H{TESTS.index(k) + 1} would be {WORD[v]}" for k, v in new.items()) or "none", "sensitivity/two_spellings_v0_75.json")

    def set(self, k, value, printed, source):
        self.val[k] = str(printed)
        self.prov[k] = {"value": value, "printed": str(printed), "source": source}

    def answers(self):
        for k in ("collected_on", "event_note", "author_read"):
            self.set(k, self.ev[k], self.ev[k], "events_v0_75.json")
        self.set("cost", self.ev["cost_usd"], rnd(self.ev["cost_usd"], 2), "events_v0_75.json")
        self.set("hours", self.ev["hours"], rnd(self.ev["hours"], 0), "events_v0_75.json")
        d = (date.fromisoformat(self.ev["first_day"]) - OTHER_ASKED).days
        self.set("days_since", d, f"{d} day" + "s" * (d != 1), "first day minus December 19, 2026")
        n = self.v["answers_read"]
        self.set("n_answers", sum(n.values()), f"{sum(n.values()):,}", "answers_read, summed")
        self.set("n_missing", CALLS - sum(n.values()), f"{CALLS - sum(n.values()):,}", "1,890 minus the answers")
        a = self.v.get("D_Answers", {})
        z = {m: a.get(f"{m}: name no registry brand", 0) for m in MODELS}
        self.silent = [m for m in MODELS if z[m] >= SILENT * max(n.get(m, 0), 1)]
        self.set("silent_all", z, words(f"{MODELS[m]} {k}" for m, k in z.items()), "D_Answers")
        self.set("silent_total", sum(z.values()), sum(z.values()), "D_Answers, summed")
        self.set("silent_who", self.silent, words(MODELS[m] for m in self.silent) or "no model", "share of 5% or more")
        self.set("declines", a, sum(a.get(f"{m}: declines", 0) for m in MODELS), "D_Answers, summed")
        self.set("filled", self.v.get("Runs_filled"), self.v.get("Runs_filled", "none"), "Runs_filled")
        self.left_out = self.v.get("Categories_left_out", [])
        self.set("left_out", self.left_out, words(self.left_out) or "none", "Categories_left_out")
        self.set("n_cat", 5 - len(self.left_out), NUM[5 - len(self.left_out)].capitalize(), "five minus those left out")

    def tests(self):
        t, y, s = (self.v[k] for k in TESTS)
        for k, q in zip(("v1", "v2", "v3"), TESTS):
            self.set(k, self.h[q], WORD[self.h[q]], q + ".verdict")
        self.set("held", t["held"], pct(t["held"], (.9, .8)), "H_Transfer.held")
        self.set("n_t", t["brands"], t["brands"], "H_Transfer.brands")
        self.set("held_cat", t["by_category"], words(f"{pct(x)} in {c}" for c, x in t["by_category"].items()), "H_Transfer.by_category")
        self.set("spread", t["difference_against_expected"], rnd(t["difference_against_expected"], 1), "H_Transfer.difference_against_expected")
        self.set("style", t["style"], rnd(t["style"], 3), "H_Transfer.style")
        for k, a in (("first", "first_author"), ("second", "second_author")):
            x = self.v["D_Transfer_by_author"][a]
            self.set("held_" + k, x["held"], pct(x["held"]), f"D_Transfer_by_author.{a}.held")
        x = self.v.get("D_Transfer_hotels_and_car_insurance")
        self.services = bool(x)
        self.set("held_services", x and x["held"], pct(x["held"]) if x else "not computed", "D_Transfer_hotels_and_car_insurance.held")
        self.set("n_services", x and x["brands"], x["brands"] if x else "no", "D_Transfer_hotels_and_car_insurance.brands")
        self.typical = "loss" in y
        for k, q, d, bars in (("loss", "loss", 2, (.05,)), ("p", "p", 3, (.1, .025)), ("cur", "current_six", 2, ()), ("ran", "random_six", 2, ()), ("ran_lo", "random_six_lo", 2, ()), ("ran_hi", "random_six_hi", 2, ())):
            z = y.get(q)
            self.set(k, z, "not computed" if z is None else "below 0.001" if k == "p" and z < .001 else safe(z, d, bars), "H_Typical." + q)
        self.set("n_y", y.get("brands"), y.get("brands", "no"), "H_Typical.brands")
        for k, q in (("seen", "D_Typical_consumer_categories"), ("all5", "D_Typical_all_five")):
            for a, b in (("cur", "current_six"), ("ran", "random_six")):
                self.set(f"{k}_{a}", self.v[q][b], safe(self.v[q][b]), f"{q}.{b}")
        c = self.v["D_Six_by_category"].get("premium spirits")
        self.spirits = "out" if not c else "misfit" if c["loss"] > .05 and c["p"] < .025 else "fits" if c["loss"] <= .05 and c["p"] >= .1 else "open"
        for a, b in (("cur", "current_six"), ("ran", "random_six")):
            self.set("sp_" + a, c and c[b], safe(c[b]) if c else "not computed", f"D_Six_by_category.premium spirits.{b}")
        self.set("rel6", s["value"], safe(s["value"], 2, (.7,)), "H_Six.value")
        self.set("rel6_lo", s["lo"], safe(s["lo"], 2, (.5,)), "H_Six.lo")
        self.set("rel6_hi", s["hi"], safe(s["hi"], 2, (.7,)), "H_Six.hi")
        self.set("rel_cat", s["by_category"], words(f"{safe(x)} in {c}" for c, x in s["by_category"].items()), "H_Six.by_category")
        for q in ("12", "24"):
            x = self.v["R_Reliability"][q]
            self.set("rel" + q, x["value"], safe(x["value"], 2, (.7,)), f"R_Reliability.{q}")
            self.set(f"rel{q}_ci", [x["lo"], x["hi"]], f"{safe(x['lo'])} to {safe(x['hi'])}", f"R_Reliability.{q}")
        need = next((q for q in ("12", "24") if self.v["R_Reliability"][q]["value"] >= .7), None)
        self.enough = need is not None
        self.set("need", need, need or "more than 24", "smallest size with a reliability of 0.70")

    def margins(self):
        k, st = self.v["R_Kappa"]["value"], self.v["H_Transfer"]["style"]
        self.k, self.st = k, self.v["R_Style_in_the_printed_margins"]
        x = self.v["R_Kappa"]
        self.set("kappa", k, safe(k), "R_Kappa")
        self.set("kappa_ci", [x["lo"], x["hi"]], f"{safe(x['lo'])} to {safe(x['hi'])}", "R_Kappa")
        for q in (6, 12, 24, 36):
            for n, s in (("n", 0.0), ("w", st), ("m", self.st)):          # n: narrow, w: with the style term, m: as printed under the registered rule
                lo, hi = margin(.5, k, q, s)
                self.set(f"{n}{q}", [lo, hi], f"{rnd(100 * lo, 0)}% to {rnd(100 * hi, 0)}%", "registered formula at a rate of one half")
                self.set(f"{n}gap{q}", gap(.5, k, q, s), rnd(100 * gap(.5, k, q, s), 0), "registered gap formula, two brands at one half")
            self.set(f"zero{q}", margin(0, k, q, self.st)[1], rnd(100 * margin(0, k, q, self.st)[1], 0) + "%", "registered formula at a rate of zero")
        a, c = self.v["R_Margin_same_questions_asked_again"]["6"]["0.5"], self.v["R_Smallest_change_between_two_waves"]["6"]["0.5"]
        self.set("again6", a, rnd(100 * a, 0), "R_Margin_same_questions_asked_again.6")
        self.set("change6", c, rnd(100 * c, 0), "R_Smallest_change_between_two_waves.6")
        w = self.v.get("D_Margin_if_the_levels_were_a_draw_too")
        self.levels = bool(w)
        self.set("wide_factor", w, rnd(w["times_as_wide"], 1) if w else "not computed", "D_Margin_if_the_levels_were_a_draw_too")
        x = self.v["D_Printed_margin_from_six"]["all"]["held"]
        self.set("printed_held", x, pct(x), "D_Printed_margin_from_six.all")

    def around(self):
        v = self.v["R_Variance_shares"]
        for k, q in (("sh_b", "brand"), ("sh_q", "brand x question"), ("sh_m", "brand x model"), ("sh_qm", "brand x question x model"), ("sh_r", "runs")):
            self.set(k, v[q]["value"], pct(v[q]["value"]), f"R_Variance_shares.{q}")
        self.questions_lead = v["brand x question"]["value"] > v["runs"]["value"]
        d = self.v["D_Days"]
        self.days = "more" if d["lo"] > 0 else "less" if d["hi"] < 0 else "alike"
        for k, q in (("day_same", "differ_same_day"), ("day_across", "differ_across_days")):
            self.set(k, d[q], safe(100 * d[q], 1) + "%", "D_Days." + q)
        self.set("day_order", d["order_of_brands_day_one_with_day_two"], safe(d["order_of_brands_day_one_with_day_two"]), "D_Days")
        z = self.v["D_Brands_the_current_six_never_name"]
        self.set("never", z["brands"], z["brands"], "D_Brands_the_current_six_never_name.brands")
        self.set("never_bank", z["named_by_the_bank"], z["named_by_the_bank"], "D_Brands_the_current_six_never_name.named_by_the_bank")
        name = {"need": "the need", "occasion": "the occasion", "budget": "the budget", "buyer": "the buyer", "form": "the wording of the request"}
        parts = {name[k]: x for k, x in (self.v.get("D_Which_part_of_the_question") or {}).items() if k in name}
        top = max(parts, key=parts.get) if parts else None
        self.set("top_part", top, top or "none", "D_Which_part_of_the_question, largest")
        self.set("top_share", parts.get(top), pct(parts[top]) if top else "0%", "D_Which_part_of_the_question")
        self.part_clear = bool(top) and parts[top] >= .10

    def parts(self):
        S, y = self.v, self.v["H_Typical"]
        R = [("The test", S["H_Transfer"]["held"], y.get("loss"), S["H_Six"]["value"])]

        def add(n, x, loss=True):
            R.append((n, x.get("held_other_author"), x.get("loss_hotels_and_car_insurance") if loss else None, x["reliability_6"]))
        add("Without the marked brands", S["S_Without_brands_with_a_tie"])
        add("Only brands named", S["S_Only_brands_the_bank_names"])
        for m, x in S["S_Without_each_model"].items():
            add("Without " + MODELS[m], x)
        for c, x in S["S_Without_each_category"].items():
            add("Without " + c, x, False)                         # with one service left the second test isn't the same test
        self.runs = R
        h = [r[1] for r in R[1:] if r[1] is not None and r[1] == r[1]]
        self.set("parts_lo", min(h), pct(min(h), (.9, .8)), "lowest share held on a part")
        self.set("parts_hi", max(h), pct(max(h), (.9, .8)), "highest share held on a part")

        def band(x):
            return "C" if x >= .9 else "F" if x < .8 else "M"
        other = [r[0] for r in R[1:] if r[1] is not None and band(r[1]) != band(R[0][1])]
        self.fragile = bool(other)
        self.set("parts_other", other, words(x[0].lower() + x[1:] for x in other) or "none", "parts in another band of the rule")

    def audit(self):
        """Every verdict follows from its numbers by the registered rules, and the table carries the margins of the text."""
        t, y, s = (self.v[k] for k in TESTS)
        assert t["verdict"] == ("CONFIRMED" if t["held"] >= .9 else "FALSIFIED" if t["held"] < .8 else "MARGINAL")
        if self.typical:
            assert y["verdict"] == ("CONFIRMED" if y["loss"] <= .05 and y["p"] >= .1 else "FALSIFIED" if y["loss"] > .05 and y["p"] < .025 else "MARGINAL")
        else:
            assert y["verdict"] == "UNDETERMINED"
        assert s["verdict"] == ("CONFIRMED" if s["value"] >= .7 and s["lo"] > .5 else "FALSIFIED" if s["hi"] < .7 else "MARGINAL")
        assert self.st == (0 if t["verdict"] == "CONFIRMED" else t["style"])
        for r in self.table:
            lo, hi = margin(float(r["rate_36"]) / 100, self.k, 36, self.st)
            assert abs(100 * lo - float(r["low_36"])) < .3 and abs(100 * hi - float(r["high_36"])) < .3, (lo, hi, r)


def expand(text, blocks):
    for _ in range(8):
        text = re.sub(r"\{\{B:(\w+)\}\}", lambda m: blocks[m.group(1)], text)
    assert "{{B:" not in text
    return text


def fill(text, res):
    used = set()

    def rep(m):
        used.add(m.group(1))
        return res.val[m.group(1)]
    return re.sub(r"(?<=\S)  +", " ", re.sub(r"\{\{(\w+)\}\}", rep, text)), used
