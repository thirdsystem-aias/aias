#!/usr/bin/env python3
"""Every printed number of the v1.44 texts, read from the scored files. Written on December 24, 2026, before any answer of the study existed.

Result(folder) reads v144_verdicts.json, jumps_v1_44.csv and events_v1_44.json, checks each verdict against the registered rule, and holds
.val (printed), .prov (full value and source) and the letters that pick the sentences:
  .same    C confirmed; R undetermined, only the curve check fails; D undetermined, the date can't be ruled out; F falsified; U undetermined otherwise
  .bridge  C, F, U    .gain  C, F, U
  .short   None, or why there is no result: seat, questions, brands, nothing (the statistic can't be computed)
Nothing is scored again. A folder with a MADE_UP file is made up, and everything built from it says so."""
import csv
import json
import math
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STUDY = ROOT / "osf/methodology/v1_44"
TESTS = ("H_Same_Jump", "H_Bridge_24", "H_Old_Bridge_Helps")
WORD = {"CONFIRMED": "confirmed", "FALSIFIED": "falsified", "UNDETERMINED": "undetermined"}
MODELS = {"claude-opus-4-5": "Claude Opus 4.5", "gpt-4o": "GPT-4o", "gpt-4o-mini": "GPT-4o mini", "gemini-2.5-flash-lite": "Gemini 2.5 Flash-Lite",
          "claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-carbon": "Gemini 4 Carbon"}
CATS = ("skincare", "makeup", "premium spirits")
CURVE = "with a curve in the older rate taken out"
CALLS, SILENT = 1596, 0.05


def rnd(x, n):
    return str(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))


def fine(x):
    return x is not None and math.isfinite(x)


def safe(x, n=2, bars=()):
    """Rounded, with more decimals if rounding would hide which side of a bar the value is on."""
    if not fine(x):
        return "not computable"
    for k in range(n, n + 4):
        s = rnd(x, k)
        if all((float(s) > b) == (x > b) and (float(s) < b) == (x < b) for b in bars):
            break
    return (s.lstrip("-") if float(s) == 0 else s).replace("-", "\u2212")


def pct(x, bars=()):
    return safe(round(100 * x, 9), 0, [100 * b for b in bars]) + "%" if fine(x) else "not computable"


def words(xs):
    xs = list(xs)
    return "" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def curve_share(rows):
    """How much of the brands' jumps on the six questions a cubic curve in the older rate explains, within category (descriptive)."""
    import numpy as np
    left = whole = 0.0
    for c in CATS:
        o, j = (np.array([float(r[k]) for r in rows if r["category"] == c]) for k in ("older_six", "jump_six"))
        M = np.vander(o / 100, 4)
        e = j - M @ np.linalg.lstsq(M, j, rcond=None)[0]
        left, whole = left + e @ e, whole + ((j - j.mean()) ** 2).sum()
    return float(1 - left / whole)


class Result:
    def __init__(self, folder, released=False):
        self.dir = Path(folder).resolve()
        self.madeup = (self.dir / "MADE_UP").exists()
        if self.madeup == bool(released):
            raise SystemExit("REFUSED: made-up results are read without --released, and real ones only with it, once the result may be read")
        self.v = json.loads((self.dir / "v144_verdicts.json").read_text(encoding="utf-8"))
        self.ev = json.loads(((self.dir if self.madeup else Path(__file__).parent) / "events_v1_44.json").read_text(encoding="utf-8"))
        self.val, self.prov = {}, {}
        said = self.dir / "second_scorer_v1_44.txt" if self.madeup else STUDY / "sensitivity/second_scorer_v1_44.txt"
        if said.read_text(encoding="utf-8").strip().splitlines()[-1] != "THE SAME":
            raise SystemExit("REFUSED: the second scorer doesn't give the same result")
        self.h = {t: self.v[t]["verdict"] for t in TESTS}
        for k, t in zip(("v1", "v2", "v3"), TESTS):
            self.set(k, self.h[t], WORD[self.h[t]], t + ".verdict")
        self.answers()
        self.table = []
        s = self.v["H_Same_Jump"]
        self.short = None
        if "value" not in s:
            self.short = "seat" if "seat" in s["why"] else "questions"
            return
        self.set("n", s["brands"], s["brands"], "H_Same_Jump.brands")
        if s["brands"] < 40 or not fine(s["value"]):
            self.short = "brands" if s["brands"] < 40 else "nothing"
            return
        p = self.dir / "jumps_v1_44.csv"
        self.table = list(csv.DictReader(open(p, encoding="utf-8")))
        self.tests(), self.around(), self.audit(), self.later(), self.after()

    def after(self):
        """Figures worked out after the result (sensitivity/after_result_v1_44.json). A made-up folder has none."""
        p = STUDY / "sensitivity/after_result_v1_44.json"
        self.has_after = not self.madeup and p.exists()
        if not self.madeup and not self.has_after:
            raise SystemExit("REFUSED: after_result_v1_44.py has to run first")
        x = json.loads(p.read_text(encoding="utf-8")) if self.has_after else {}
        for a, k in (("all", "moved_ten_points_or_more_on_the_six"), ("up", "of_these_rose"), ("dn", "of_these_fell")):
            for b, q in (("n", "brands"), ("same", "same_way_on_the_24"), ("ten", "same_way_by_ten_points_or_more"), ("opp", "other_way"), ("none", "never_named_on_the_24")):
                y = x.get(k, {}).get(q, 0)
                self.set(f"{a}_{b}", y, y, f"after_result_v1_44.json.{k}.{q}")
        o = x.get("older_and_newest_order_the_brands_alike", {})
        for k, q in (("ord6", "on_the_six"), ("ord24", "on_the_24"), ("ord24n", "on_the_24_named_there_only")):
            self.set(k, o.get(q), safe(o.get(q)), "after_result_v1_44.json, order." + q)
        self.set("ord_n", o.get("brands_named_on_the_24"), o.get("brands_named_on_the_24", 0), "after_result_v1_44.json, order")
        w = json.loads((STUDY / "sensitivity/without_marked_v1_44.json").read_text(encoding="utf-8")) if self.has_after else {k: {"value": 0, "lo": 0, "hi": 0} for k in ("same", "bridge", "gain")}
        for k, q, s, how in (("e11_r", "same", "value", safe), ("e11_lo", "same", "lo", safe), ("e11_hi", "same", "hi", safe), ("e11_rel", "bridge", "value", safe), ("e11_gain", "gain", "value", pct)):
            self.set(k, w[q][s], how(w[q][s]), f"without_marked_v1_44.json.{q}.{s}")
        c = self.v["D_By_category"]
        for k, q in (("rel_skin", "skincare"), ("rel_make", "makeup"), ("rel_spir", "premium spirits")):
            self.set(k, c[q]["reliability_24"], safe(c[q]["reliability_24"]), f"D_By_category.{q}.reliability_24")
        s = x.get("mean_size_of_a_jump_on_the_24_in_points", {})
        for k, q in (("abs_skin", "skincare"), ("abs_make", "makeup"), ("abs_spir", "premium spirits")):
            self.set(k, s.get(q), safe(s.get(q), 1), "after_result_v1_44.json, size." + q)

    def set(self, k, value, printed, source):
        self.val[k] = str(printed)
        self.prov[k] = {"value": value, "printed": str(printed), "source": source}

    def answers(self):
        e, v = self.ev, self.v
        for k in ("collected_on", "event_note"):
            self.set(k, e[k], e[k], "events_v1_44.json")
        self.set("cost", e["cost_usd"], rnd(e["cost_usd"], 2), "events_v1_44.json")
        self.set("hours", e["hours"], safe(e["hours"], 1), "events_v1_44.json")
        self.set("n_answers", e["answers"], f"{e['answers']:,}", "events_v1_44.json (rows of v144_coded.csv)")
        self.set("n_missing", CALLS - e["answers"], f"{CALLS - e['answers']:,}" if CALLS > e["answers"] else "none", "1,596 minus the answers")
        a, n = v["D_Answers"], e["answers_by_model"]
        none = {m: a.get(f"{m}: names no registry brand", 0) for m in MODELS}
        self.silent = [m for m in MODELS if none[m] >= SILENT * max(n.get(m, 0), 1) and n.get(m)]
        self.set("silent_all", none, words(f"{MODELS[m]} {k}" for m, k in none.items()), "D_Answers")
        self.set("silent_who", self.silent, words(f"{MODELS[m]} ({none[m]} of {n[m]})" for m in self.silent) or "no model", "share of 5% or more, with the counts")
        for k in ("declines", "cut_short"):
            self.set(k, None, sum(a.get(f"{m}: {k}", 0) for m in MODELS), "D_Answers, summed")
        self.set("share_answered", v["answered"], words(f"{MODELS[m]} {pct(x, (.9,))}" for m, x in v["answered"].items()), "answered")
        old, new = v["older_seats"], v["newest_seats"]
        self.standin = old[1] == "gpt-4o-mini"
        gone = [("OpenAI's older" if i == 1 else MODELS[("claude-opus-4-5", "", "gemini-2.5-flash-lite")[i]]) for i, m in enumerate(old) if not m] + [MODELS[("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")[i]] for i, m in enumerate(new) if not m]
        self.set("gone", gone, words("GPT-4o and GPT-4o mini" if g.startswith("OpenAI") else g for g in gone) or "none", "older_seats, newest_seats")
        q = v.get("questions_that_count") or {}
        self.set("q_count", q, words(f"{n} in {c}" for c, n in q.items()) or "none", "questions_that_count")
        self.all24 = bool(q) and set(q.values()) == {24}
        self.set("q_low", q, words(f"{c} ({n})" for c, n in q.items() if n < 20) or "none", "questions_that_count, under 20")

    def tests(self):
        s, b, g = (self.v[t] for t in TESTS)
        ch = s["checks"]
        self.set("r", s["value"], safe(s["value"], 2, (.5, .3)), "H_Same_Jump.value")
        self.set("r_lo", s["lo"], safe(s["lo"], 2, (.3,)), "H_Same_Jump.lo")
        self.set("r_hi", s["hi"], safe(s["hi"], 2, (.5,)), "H_Same_Jump.hi")
        self.checks = [(f"Without {k[8:]}", ch[k]) for k in ch if k.startswith("without ")] + [("After a curve in the older rate is taken out", ch[CURVE]), ("Points of jump on the 24 for each point on the six", ch["size"])]
        self.set("curve", ch[CURVE], safe(ch[CURVE], 2, (.5,)), "H_Same_Jump.checks, curve")
        self.set("size", ch["size"], safe(ch["size"], 2, (.5,)), "H_Same_Jump.checks.size")
        cut = [x for k, x in ch.items() if k.startswith("without ")]
        self.set("cut_lo", cut, safe(min(cut), 2, (.5,)) if all(map(fine, cut)) else "not computable", "H_Same_Jump.checks, lowest with a category or vendor left out")
        self.set("cut_hi", cut, safe(max(cut), 2, (.5,)) if all(map(fine, cut)) else "not computable", "H_Same_Jump.checks, highest with a category or vendor left out")
        d = s["six_in_december_with_six_on_the_day"]
        self.day_known = fine(d)
        self.set("day", d, safe(d, 2, (.7,)), "H_Same_Jump.six_in_december_with_six_on_the_day")
        note = s.get("note") or ""
        self.same = {"CONFIRMED": "C", "FALSIFIED": "F"}.get(s["verdict"]) or ("R" if note.startswith("jumps repeat") else "D" if note.startswith("the date") else "U")
        self.bridge, self.gain = (self.h[t][0] for t in TESTS[1:])
        why = []
        if s["value"] >= .5:
            if not s["lo"] > .3:
                why.append(f"the lower end of the interval, {self.val['r_lo']}, is not above 0.30")
            low = [(k, x) for k, x in self.checks if not (fine(x) and x >= .5)]
            say = lambda x: safe(x, 2, (.5,))      # noqa: E731
            parts = [f"{k[0].lower() + k[1:]} ({say(x)})" for k, x in low if k.startswith("Without")]
            if parts:
                why.append("the correlation falls below 0.50 " + words(parts))
            why += [f"it is {say(x)} after the curve is taken out, below 0.50" for k, x in low if k.startswith("After")]
            why += [f"the size check gives {say(x)}, below 0.50" for k, x in low if k.startswith("Points")]
        elif s["value"] >= .3:
            why.append("the value lies between 0.30 and 0.50, where the registered rule gives no verdict")
        elif not s["hi"] < .5:
            why.append("the value is below 0.30 and the interval still reaches 0.50")
        self.failed = why
        self.set("why", why, ("; ".join(why) if len(why) > 1 else words(why)) or "none", "the registered conditions that aren't met")
        self.set("rel", b["value"], safe(b["value"], 2, (.7,)), "H_Bridge_24.value")
        self.set("rel_lo", b["lo"], safe(b["lo"], 2, (.5,)), "H_Bridge_24.lo")
        self.set("rel_hi", b["hi"], safe(b["hi"], 2, (.7,)), "H_Bridge_24.hi")
        x = g["value"]
        self.set("gain", x, pct(x, (.2, .1)), "H_Old_Bridge_Helps.value")
        self.set("gain_lo", g["lo"], pct(g["lo"], (0,)), "H_Old_Bridge_Helps.lo")
        self.set("gain_hi", g["hi"], pct(g["hi"], (.2,)), "H_Old_Bridge_Helps.hi")
        self.worse = fine(x) and x < 0
        self.set("gain_size", x, pct(abs(x), (.2, .1)) if fine(x) else "not computable", "H_Old_Bridge_Helps.value, without its sign")
        self.set("miss_mean", g["miss_with_the_category_mean"], safe(100 * g["miss_with_the_category_mean"], 1), "H_Old_Bridge_Helps, in points")
        self.set("miss_own", g["miss_with_the_brands_own_jump"], safe(100 * g["miss_with_the_brands_own_jump"], 1), "H_Old_Bridge_Helps, in points")

    def around(self):
        v = self.v
        x = curve_share([r for r in self.table if r["in_the_tests"] == "1"])
        self.set("curve_share", x, pct(x), "jumps_v1_44.csv, share of the variance of the jumps on the six that the cubic curve gives")
        R = v["D_Reliability_of_a_jump"]
        for a, k in (("o", "other_questions"), ("s", "six_in_use")):
            for q in ("6", "12", "24"):
                self.set(f"{a}{q}", R[k][q], safe(R[k][q], 2, (.7,)), f"D_Reliability_of_a_jump.{k}.{q}")
        self.set("top", v["D_Highest_correlation_to_expect"], safe(v["D_Highest_correlation_to_expect"]), "D_Highest_correlation_to_expect")
        c, w = v["D_By_category"], v["D_By_vendor"]
        self.set("cat_r", c, words(f"{safe(c[x]['r'])} in {x}" for x in CATS), "D_By_category")
        self.set("vendor_r", w, words(f"{safe(x)} for {k}" for k, x in w.items()), "D_By_vendor")
        self.set("ranks", v["D_Ranks"], safe(v["D_Ranks"]), "D_Ranks")
        b = v["D_Jumps_of_ten_points_or_more_under_the_six"]
        for k, q in (("big_n", "brands"), ("big_same", "same_direction"), ("big_ten", "same_direction_and_ten_points")):
            self.set(k, b[q], b[q], "D_Jumps_of_ten_points_or_more_under_the_six." + q)
        d = v["D_Difference_between_the_two_jumps_in_points"]
        for k, q in (("diff_mean", "mean_absolute"), ("diff_med", "median_absolute"), ("diff_max", "largest")):
            self.set(k, d[q], safe(d[q], 1), "D_Difference_between_the_two_jumps_in_points." + q)
        for k in ("older", "newest"):
            self.set("lev_" + k, v["D_Levels"][k], safe(v["D_Levels"][k]), "D_Levels." + k)
            x = (v.get("D_The_day") or {}).get(f"{k} models' rates on the six, December with the day")
            self.set("dayrate_" + k, x, safe(x), "D_The_day")
        x = (v.get("D_The_day") or {}).get("six on the day with the 24")
        self.set("day_24", x, safe(x), "D_The_day")
        t = v["S_Without_the_ten_largest_jumps_under_the_six"]
        self.set("t10_n", t["brands"], t["brands"], "S_Without_the_ten_largest_jumps_under_the_six")
        for k, q in (("t10_r", "same"), ("t10_rel", "bridge")):
            self.set(k, t[q], safe(t[q]), "S_Without_the_ten_largest_jumps_under_the_six")
        self.set("t10_gain", t["gain"], pct(t["gain"]), "S_Without_the_ten_largest_jumps_under_the_six")
        m = v.get("S_With_GPT_4o_mini_in_OpenAIs_seat")
        self.mini = bool(m)
        for k, q in zip(("mini_r", "mini_rel"), TESTS):
            self.set(k, m and m[q]["value"], safe(m[q]["value"]) if m else "not computed", "S_With_GPT_4o_mini_in_OpenAIs_seat")
        self.set("mini_gain", m and m[TESTS[2]]["value"], pct(m[TESTS[2]]["value"]) if m else "not computed", "S_With_GPT_4o_mini_in_OpenAIs_seat")

    def audit(self):
        """Every verdict follows from its numbers by the registered rule, and the table gives the correlation of the text."""
        s, b, g = (self.v[t] for t in TESTS)
        ok = all(fine(x) and x >= .5 for x in s["checks"].values())
        d = s["six_in_december_with_six_on_the_day"]
        assert s["verdict"] == ("CONFIRMED" if s["value"] >= .5 and s["lo"] > .3 and ok else "FALSIFIED" if s["value"] < .3 and s["hi"] < .5 and fine(d) and d >= .7 else "UNDETERMINED")
        assert b["verdict"] == ("CONFIRMED" if fine(b["value"]) and b["value"] >= .7 and b["lo"] > .5 else "FALSIFIED" if fine(b["value"]) and b["hi"] < .7 else "UNDETERMINED")
        assert g["verdict"] == ("CONFIRMED" if fine(g["value"]) and g["value"] >= .2 and g["lo"] > 0 else "FALSIFIED" if fine(g["value"]) and g["value"] < .1 and g["hi"] < .2 else "UNDETERMINED")
        xy = []
        for c in CATS:
            t = [(float(r["jump_six"]), float(r["jump_other_24"])) for r in self.table if r["category"] == c and r["in_the_tests"] == "1"]
            m = [sum(x) / len(t) for x in zip(*t)]
            xy += [(a - m[0], z - m[1]) for a, z in t]
        r = sum(a * z for a, z in xy) / math.sqrt(sum(a * a for a, _ in xy) * sum(z * z for _, z in xy))
        assert len(xy) == s["brands"] and abs(r - s["value"]) < .003, (r, s["value"])

    def later(self):
        p = self.dir / "v144_later.json"
        self.has_later = p.exists()
        if self.has_later:
            x = json.loads(p.read_text(encoding="utf-8"))
            self.set("lt_r", x["jumps_same_day_with_jumps_using_v0_75"], safe(x["jumps_same_day_with_jumps_using_v0_75"]), "v144_later.json")
            self.set("lt_diff", x["mean_absolute_difference_in_points"], safe(x["mean_absolute_difference_in_points"], 1), "v144_later.json")
            for k, q in (("lt_hot", "hotels"), ("lt_ins", "car insurance")):
                self.set(k, x[q]["reliability_24_with_v0_75"], safe(x[q]["reliability_24_with_v0_75"]), "v144_later.json." + q)


def fill(text, res, blocks=None):
    used = set()

    def rep(m):
        used.add(m.group(1))
        return res.val[m.group(1)]
    for _ in range(6):
        text = re.sub(r"\{\{B:(\w+)\}\}", lambda m: (blocks or {})[m.group(1)], text)
    return re.sub(r"(?<=\S)  +", " ", re.sub(r"\{\{(\w+)\}\}", rep, text)), used
