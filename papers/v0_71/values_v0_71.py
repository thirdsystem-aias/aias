#!/usr/bin/env python3
"""Every printed number of the v0.71 paper and report, read from the locked scorer's files. Written before any model was asked.

Result(folder) reads v71_verdicts.json, right_town_v0_71.csv and events_v0_71.json and holds .val (printed values), .prov (source and full value),
.h (three verdicts) and .kind (why the first one came out as it did). Nothing is scored again. A folder with a MADE_UP file is made-up, and all
that is built from it carries a watermark. Any other folder is read only with released=True."""
import csv
import hashlib
import json
import os
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STUDY = Path(os.environ.get("V71_STUDY", str(ROOT / "osf" / "v71")))      # the locked study folder; the kit before the lock
PREREG = STUDY / "prereg"
sys.path.insert(0, str(STUDY / "scripts"))
MODELS = [("claude-fable-5-2", "Claude Fable 5.2"), ("gpt-6-astra", "GPT-6 Astra"), ("gemini-4-carbon", "Gemini 4 Carbon")]
TESTS = ("H_Local", "H_Hometown", "H_Map")
FILES = ("v71_verdicts.json", "right_town_v0_71.csv", "right_town_v0_71.md")
WHY = {"in the heartland only": "home", "home region not ruled out": "far", "competition from home banks not ruled out": "rival"}


def rnd(x, n):
    return str(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))


def safe(x, scale=1, first=2, bars=()):
    """Rounded, with more decimals if rounding would hide on which side of a bar the value lies."""
    if x is None or x != x:
        return "not computable"
    for n in range(first, first + 4):
        s = rnd(scale * x, n)
        if all((float(s) > scale * b) == (x > b) and (float(s) < scale * b) == (x < b) for b in bars):
            break
    return ("0" if float(s) == 0 and n == 0 else s).replace("-", "\u2212")


def percent(x, n=0, bars=()):
    s = safe(x, 100, n, bars)
    return s if s == "not computable" else s + "%"


def words(xs):
    xs = list(xs)
    return "" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def read(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


class Result:
    def __init__(self, folder, released=False):
        self.dir = Path(folder).resolve()
        self.madeup = (self.dir / "MADE_UP").exists()
        if self.madeup == bool(released):
            raise SystemExit("REFUSED: --released goes with the real result and only with it")
        side = self.dir if self.madeup else HERE
        self.v = json.loads((self.dir / FILES[0]).read_text(encoding="utf-8"))
        self.ev = json.loads((side / "events_v0_71.json").read_text(encoding="utf-8"))
        self.sha = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in [self.dir / f for f in FILES] + [side / "events_v0_71.json"]}
        self.table, self.cities = read(self.dir / FILES[1]), read(PREREG / "cities_v0_71.csv")
        self.leaders, self.banks = read(PREREG / "leaders_v0_71.csv"), read(PREREG / "banks_v0_71.csv")
        self.val, self.prov = {}, {}
        # the leading bank and its answers stand only in the scorer's readable table, since some leaders are outside the panel
        self.led = {m[1]: (m[2].strip(), int(m[3])) for m in re.finditer(r"^\| ([^|]+) \| \d+ \|.*\| ([^|()]+?) \((\d+)\) \|$", (self.dir / FILES[2]).read_text(encoding="utf-8"), re.M)}
        self.h = tuple(self.v["verdicts"][k] for k in TESTS)
        self.short = min(self.v["answered"].values()) < 0.9
        note = self.v["H_Local_note"]
        self.kind = self.h[0][0] if self.h[0] != "UNDETERMINED" else "none" if self.v["H_Local"]["value"] is None else "bar" if not note else "note"
        self.why = [WHY[x] for x in note.split("; ") if x]
        self.numbers()
        self.audit()

    def set(self, k, value, printed, source):
        self.val[k] = str(printed)
        self.prov[k] = {"value": value, "printed": str(printed), "source": source}

    def four(self, k, r, src, bars=(), scale=1, n=2):
        """k, k_lo and k_hi; percent() is used where scale is 100."""
        f = (lambda x, b: percent(x, n, b)) if scale == 100 else (lambda x, b: safe(x, 100, n, b)) if scale == "points" else (lambda x, b: safe(x, 1, n, b))
        self.set(k, r["value"], f(r["value"], bars), src + ".value")
        for e, g in (("lo", "low"), ("hi", "high")):
            self.set(f"{k}_{e}", r[g], f(r[g], bars), f"{src}.{g}")

    def numbers(self):
        v, d = self.v, self.v["descriptives"]
        for k, x in zip(("v1", "v2", "v3"), self.h):
            self.set(k, x, x.lower(), "verdicts")
        for k in ("collected_on", "event_note", "author_read"):
            self.set(k, self.ev[k], self.ev[k], "events_v0_71.json")
        self.set("cost", self.ev["cost_usd"], rnd(self.ev["cost_usd"], 2), "events_v0_71.json")
        for k, name, bar in (("loc", "H_Local", .6), ("out", "H_Local_outside_heartland", .6), ("far", "H_Local_farther_city", .5), ("riv", "H_Local_equal_rivals", .5)):
            self.four(k, v[name], name, (bar,), 100, 0)
            self.set(k + "_n", v[name].get("banks"), v[name].get("banks"), name + ".banks")
        self.set("loc_c", v["H_Local"].get("comparisons"), f"{v['H_Local'].get('comparisons') or 0:,}", "H_Local.comparisons")
        h = v["H_Hometown"]
        self.four("hm", h, "H_Hometown", (0,), "points", 0)
        self.set("hm_pts", h["value"], safe(None if h["value"] is None else abs(h["value"]), 100, 0), "H_Hometown.value, absolute")
        for k, f in (("hm_n", "cities"), ("hm_l", "leaders")):
            self.set(k, h.get(f), h.get(f), "H_Hometown." + f)
        for k in ("leader_rate", "giant_rate"):
            self.set(k, h.get(k), percent(h.get(k)), "H_Hometown." + k)
        m = v["H_Map"]
        self.four("map", m, "H_Map", (.5,))
        for k, f in (("wrong", "wrong_town_rate"), ("blind", "rate_if_city_ignored")):
            self.set(k, m.get(f), percent(m.get(f), 1), "H_Map." + f)
        self.set("wrong_c", d["no_office_in_the_citys_county"], percent(d["no_office_in_the_citys_county"], 1), "descriptives")
        self.set("wrong_s", d["no_office_in_metro_nor_state"], percent(d["no_office_in_metro_nor_state"], 1), "descriptives")
        self.set("ins", d["banks_in_H_Local"], words(d["banks_in_H_Local"]), "descriptives")
        self.set("outs", d["banks_out_of_H_Local"], words(d["banks_out_of_H_Local"]) or "none", "descriptives")
        self.set("outs_n", len(d["banks_out_of_H_Local"]), len(d["banks_out_of_H_Local"]), "descriptives")
        self.set("nat", d["giant_named_most_in_the_national_questions"], d["giant_named_most_in_the_national_questions"], "descriptives")
        self.four("hmn", d["hometown_against_that_giant"], "descriptives.hometown_against_that_giant", (0,), "points", 0)
        self.four("hms", d["hometown_same_leader_with_plain_deposits"], "descriptives.hometown_same_leader_with_plain_deposits", (0,), "points", 0)
        n = {m: d["names_given_" + m] for m, _ in MODELS}
        for k, f in (("other", "OTHER"), ("union", "UNION"), ("linked", "LINKED"), ("silent", "NONE")):
            self.set(k + "_all", {m: n[m].get(f) for m in n}, words(f"{percent(n[m].get(f), 1)} for {lab}" for m, lab in MODELS), f"descriptives.names_given.{f}")
        cut = d["answers_cut_off"]
        self.set("cut", cut, "No answer was cut off at the length limit." if not sum(cut.values()) else f"{sum(cut.values())} answers were cut off at the length limit and count with the names they have.", "descriptives.answers_cut_off")
        a = v["answered"]
        self.set("answers", a, f"{sum(round(x * 432) for x in a.values()):,}", "answered, times 432 a model")
        self.set("answered_words", a, words(f"{percent(a[m], 1)} for {lab}" for m, lab in MODELS), "answered")
        tied = d["verdicts_without_TD_Bank_and_M&T"], d["verdicts_without_TD_Bank"], d["verdicts_without_TD_Bank_and_Chase"]
        moved = sorted({t for x in tied for t, y in zip(TESTS, self.h) if x[t] != y}, key=TESTS.index)
        self.tie_moves = moved
        self.set("tied_words", tied, "No verdict changes in any of the three." if not moved else "The label changes in at least one of the three for " + words("H%d" % (TESTS.index(t) + 1) for t in moved) + ". The table shows where.", "descriptives.verdicts_without_...")
        by = [d[f"local_by_model_{m}"]["value"] for m, _ in MODELS]
        self.set("mod_words", by, words(f"{percent(x)} for {lab}" for x, (_, lab) in zip(by, MODELS)), "descriptives.local_by_model")
        wm = [d[f"map_by_model_{m}"].get("wrong_town_rate") for m, _ in MODELS]
        self.set("wrong_words", wm, words(f"{percent(x, 1)} for {lab}" for x, (_, lab) in zip(wm, MODELS)), "descriptives.map_by_model")
        hmo = [d[f"hometown_by_model_{m}"]["value"] for m, _ in MODELS]
        self.set("hm_words", hmo, words(f"{safe(x, 100, 0)} points for {lab}" for x, (_, lab) in zip(hmo, MODELS)), "descriptives.hometown_by_model")

    def audit(self):
        """The verdicts follow from the statistics by the registered rules."""
        v = self.v
        assert {p: b.rstrip("\u2020") for p, (b, _) in self.led.items()} == {self.cities[int(r["city"])]["place"]: r["leader"] for r in self.leaders}
        side = lambda r, b, u, w: "UNDETERMINED" if r["value"] is None else u if r["low"] > b else w if r["high"] < b else "UNDETERMINED"      # noqa: E731
        if self.short:
            assert set(self.h) == {"UNDETERMINED"}
            return
        a = side(v["H_Local"], .6, "CONFIRMED", "FALSIFIED")
        if a == "CONFIRMED" and not (side(v["H_Local_outside_heartland"], .6, "C", "F") == side(v["H_Local_farther_city"], .5, "C", "F") == side(v["H_Local_equal_rivals"], .5, "C", "F") == "C"):
            a = "UNDETERMINED"
        assert self.h == (a, side(v["H_Hometown"], 0, "CONFIRMED", "FALSIFIED"), side(v["H_Map"], .5, "FALSIFIED", "CONFIRMED")), self.h
        assert (self.kind == "note") == bool(self.why)

    def mark(self, bank):
        return "\u2020" if any(b["bank"] == bank and b["tied"] == "1" for b in self.banks) else ""


def expand(text, blocks):
    for _ in range(9):
        text = re.sub(r"\{\{B:(\w+)\}\}", lambda m: blocks[m.group(1)], text)
    assert "{{B:" not in text
    return text


NEED = {"loc": "loc_lo", "out": "out_lo", "far": "far_lo", "riv": "riv_lo", "hm": "hm_lo", "map": "map_lo"}


def sentences(text):
    return re.split(r"(?<=[.!?])\s+(?=[A-Z\"\u201c{\[<])|\n\n", text)


def fill(text, res, where="", check=True):
    """Puts the printed values in. A test's figure never stands without its interval in the same sentence."""
    for s in sentences(text) if check else ():
        for k, i in NEED.items():
            if "{{" + k + "}}" in s and "{{" + i + "}}" not in s:
                raise SystemExit(f"{where}: a figure stands without its interval: {s}")
    used = set(re.findall(r"\{\{(\w+)\}\}", text))
    return re.sub(r"\{\{(\w+)\}\}", lambda m: res.val[m.group(1)], text), used
