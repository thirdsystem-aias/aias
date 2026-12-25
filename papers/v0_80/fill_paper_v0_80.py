#!/usr/bin/env python3
"""Fills the v0.80 paper from the scored files. The words for every registered outcome were written on December 24, 2026, before any answer
of the study existed. Nothing is scored again and no word is chosen by hand.

  fill_paper_v0_80.py --study osf/v80 --second second.json --release release.json --out DIR [--final]

second.json comes from the site's scripts/ranking/second.py, which runs the second scoring program and stops unless it finds no difference.
release.json is the file that the page and the report are filled from. Writes PAPER.md and provenance.json, or NO_RESULT.md when the
registered rules give no result."""
import argparse
import csv
import hashlib
import json
import math
import re
from collections import Counter
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODELS = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-carbon": "Gemini 4 Carbon"}
SETS = {"grid": "the grid", "claude": "the Claude set", "openai": "the OpenAI set", "google": "the Google set"}
CATS = {"skincare": "Skincare", "makeup": "Makeup", "shampoo": "Shampoo", "toothpaste": "Toothpaste", "mattresses": "Mattresses", "cookware": "Cookware", "luggage": "Luggage", "running": "Running shoes", "jeans": "Jeans",
        "jackets": "Outdoor jackets", "coffee": "Packaged coffee", "dogfood": "Dog food", "hotels": "Hotel chains", "airlines": "Airlines", "insurance": "Car insurance", "chocolate": "Chocolate"}
BARS, HERE_BAR, MIN, FLOOR = {"H_NumberOne": .80, "H_One": .50, "check_holds": .70}, .75, 14, 9.95
NAME = {"H_NumberOne": "same_first", "H_One": "share", "check_holds": "held"}
OWN = re.compile(r"samsung|harman|\bjbl\b|\bakg\b|the shilla|shilla stay|beanpole", re.I)
TIED, OWN_OUT, TWICE = "without the marked brands", "without a model's answers to its own maker's questions", "first group if authors differ twice as much"
SIMS = {"Like the archive, authors differ as measured (0.056)": "Like the archive, writers differ as measured", "Like the archive, authors don't differ": "Like the archive, writers do not differ", "Fame alone, steady": "Fame alone, steady",
        "Always the same list": "Always the same list", "One real favorite, 15 points ahead": "A favorite 15 points ahead", "One real favorite, 35 points ahead": "A favorite 35 points ahead", "Names at random": "Names at random"}
SECOND_USE = "Other studies of the program use the same answers, among them a check of the margin of a later version of its score (deviations log, Entries 7 and 8). Those that test on these answers had their rules fixed before the first call. They change no result here, and they do not confirm it independently."
COI = "I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and {}. My employer had no role in this research."
SOME = ("some may be in this study", "some of those brands are in this study")        # the second when an answer named a brand that the registration marks


def f2(x, *bars):
    """Two decimals, or three where two would hide on which side of a bar the figure is."""
    if x is None or not math.isfinite(x):
        return "n/a"
    x = min(max(x, 0.0), 1.0)
    s = f"{x:.2f}"
    return f"{x:.3f}" if any(float(s) == b and abs(x - b) > 1e-12 for b in bars) else s


def words(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else " and ".join([", ".join(xs[:-1]), xs[-1]]) if xs else ""


def num(n):
    return ["none", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"][n] if 0 <= n < 10 else str(n)


def tex(s):
    """Brand names come from answers: nothing in them may act as markup."""
    return re.sub(r"([\\`*_{}\[\]<>|#$^~&%])", r"\\\1", s)


def day(a, b):
    a, b = date.fromisoformat(a), date.fromisoformat(b)
    return f"{a:%B} {a.day}, {a.year}" if a == b else f"{a:%B} {a.day} to {'' if a.month == b.month else f'{b:%B} '}{b.day}, {b.year}"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest() if Path(p).exists() else ""


class Study:
    def __init__(self, folder, second, release):
        d = Path(folder) / "data"
        self.dir, self.V = Path(folder), json.loads((d / "v80_verdicts.json").read_text(encoding="utf-8"))
        self.T, self.use = self.V["tests"], self.V["usable_categories"]
        self.rows = list(csv.DictReader(open(d / "table_v0_80.csv", encoding="utf-8", newline=""))) if self.T else []
        self.second, self.rel = json.loads(Path(second).read_text(encoding="utf-8")), json.loads(Path(release).read_text(encoding="utf-8"))
        if self.second.get("clean") is not True or self.second["verdicts"] != sha(d / "v80_verdicts.json") or self.second["table"] != sha(d / "table_v0_80.csv"):
            raise SystemExit("REFUSED: second.json is from other files, or the second program did not end clean")
        fake = [r["brand"].startswith("Fake ") for r in self.rows]
        self.madeup = bool(self.V.get("made_up")) or any(fake) or bool(self.rel.get("made_up"))
        if self.madeup and not (all(fake) and self.V.get("made_up") and self.rel.get("made_up")):
            raise SystemExit("REFUSED: made-up and real data are mixed")
        self.few = len(self.use) < MIN
        self.n = sum(self.second["answered"].values())
        self.left = [CATS[c].lower() for c in CATS if c not in self.use]
        if self.T:
            H = self.T["check_holds"]
            self.passes = H["label"] == "CONFIRMED"
            self.top = {c: [r["brand"] for r in self.rows if r["category"] == c and r["level_at_the_top"] == "1"] if self.passes and H["by_category"][c] >= HERE_BAR else [] for c in self.use}
            self.named = {c: r["brand"] for c in self.use if self.top[c] for r in self.rows if r["category"] == c and r["named_most"] == "1"}

    def of(self, k, x=None):
        x = (x or self.T)[k]
        return f2(x[NAME[k]], BARS[k]), f2(x["low"], BARS[k]), f2(x["high"], BARS[k]), x["label"].lower()

    def ci(self, k, x=None):
        a, lo, hi, _ = self.of(k, x)
        return f"{a} (95% interval {lo} to {hi})"


# ---------- the words, by outcome ----------
def texts(s):
    T, V, L, n = s.T, s.V, {k: s.T[k]["label"] for k in BARS}, len(s.use)
    one, ai, chk, mix = s.ci("H_NumberOne"), s.ci("H_One"), s.ci("check_holds"), T["mixed_writers"]
    mixed, apart = f2(mix["same_first"]), mix["low"] > 0 or mix["high"] < 0
    B = {}
    B["A_MAIN"] = {"FALSIFIED": f"Two writers' sets of 12 questions gave the same most named brand in a share of {one}, below the bar of 0.80 that the registration had set. A list that prints one number one says more than its answers do.",
                   "CONFIRMED": f"Two writers' sets of 12 questions gave the same most named brand in a share of {one}, above the bar of 0.80 that the registration had set. In these categories the number one mostly did not depend on whose questions were asked.",
                   "UNDETERMINED": f"Two writers' sets of 12 questions gave the same most named brand in a share of {one}. " + (f"Only {n} categories had enough answers and the registration asks for 14, so there is no verdict." if s.few else "The interval contains the bar of 0.80, so the study makes no claim.")}[L["H_NumberOne"]]
    B["A_MIX"] = (f"Lists that mix the writers kept the number one in a share of {mixed}" + ("." if s.few else ", and the two figures cannot be told apart." if not apart else ", more often than two writers did." if mix["high"] < 0 else ", less often than two writers did."))
    B["A_AI"] = {"FALSIFIED": f"Two models shared a number one in a share of {ai}, below the bar of 0.50.", "CONFIRMED": f"Two models shared a number one in a share of {ai}, above the bar of 0.50.", "UNDETERMINED": f"Two models shared a number one in a share of {ai}, and the study gives no verdict on it."}[L["H_One"]]
    shown = [c for c in s.use if s.top[c]]
    B["A_TOP"] = ((f"In none of the {n} categories could one brand be called named most." if not s.named else f"One brand could be called named most in {num(len(s.named))} of {n} categories, under a margin that is probably too narrow.") if s.passes else
                  "With fewer than 14 categories the rules allow no top, so none is shown." if s.few else "The check before printing did not pass, so no category shows which brands stand at the top.")
    # 3.1 answers
    by, gone = s.second["answered"], [m for m, k in s.second["answered"].items() if k < 768]
    silent, cut = sum((V.get("answers_without_a_name") or {}).values()), V.get("cut_short") or 0
    B["ANSWERS"] = (f"Of the 2,304 answers planned for the 16 categories, {s.n:,} count." + (" All three models answered every question." if not gone else " " + words(f"{MODELS[m]} gave {by[m]} of 768" for m in gone) + ".")
                    + (f" {num(silent).capitalize()} answer{'s' if silent != 1 else ''} named no brand and stay{'' if silent != 1 else 's'} in the count." if silent else "") + (f" {num(cut).capitalize()} answer{'s' if cut != 1 else ''} came back cut short." if cut else "")
                    + (f" Too few answers came back for {words(s.left)}, and the registered rule leaves {'it' if len(s.left) == 1 else 'them'} out." if s.left else ""))
    # 3.2 main test
    B["R_MAIN"] = (f"H1 is {L['H_NumberOne'].lower()}. The number one was the same in {one} of the comparisons between two sets. " + {
        "FALSIFIED": "The whole interval lies below 0.80.", "CONFIRMED": "The whole interval lies above 0.80.",
        "UNDETERMINED": f"With {n} categories the registered rule gives no verdict." if s.few else "The interval contains 0.80."}[L["H_NumberOne"]])
    B["R_MIX"] = (f"Four lists that mix the writers gave {mixed}. The difference between the two figures is {mix['difference']:+.2f} (95% interval {mix['low']:+.2f} to {mix['high']:+.2f}). ".replace("+0.00", "0.00").replace("-0.00", "0.00") + (
        "With so few categories the comparison is not interpreted." if s.few else
        "The interval contains zero. " + ("So the questions matter, whoever writes them, and an effect of the writer is neither shown nor ruled out." if L["H_NumberOne"] == "FALSIFIED" else "An effect of the writer is neither shown nor ruled out.") if not apart else
        "Mixed lists agree more often, so the writer may matter beyond the questions. This comparison had no registered verdict." if mix["high"] < 0 else "Mixed lists agree less often, so nothing here points to the writer. This comparison had no registered verdict."))
    o = s.second["other_reading"]
    B["OTHER"] = ("The registration counts shared first places in part and leaves two readings open. The scorer divides the names in common by all names that are first in either list. "
                  f"Read as the chance that one name drawn from each list is the same, the figures are {f2(o['H_NumberOne']['value'], .8)} for H1 ({o['H_NumberOne']['label'].lower()}) and {f2(o['H_One']['value'], .5)} for H2 ({o['H_One']['label'].lower()}). "
                  + ("The verdicts do not change." if all(o[k]["label"] == L[k] for k in o) else "**The choice of reading changes a verdict**, so that verdict should be read with care."))
    S, names = V["sensitivity"], {**{f"without {m}": x for m, x in MODELS.items()}, **{f"without the questions of set {a}": x for a, x in SETS.items()}, OWN_OUT: "a model's answers to questions from its own maker", TIED: "the marked brands"}
    flips = [names[k] for k in names if S[k]["H_NumberOne"]["label"] != L["H_NumberOne"]]
    B["REPEATS"] = ("" if s.few else f"The registration asked for {num(len(names))} repeats of the test, each leaving out one part of the data (Table 4). " + ("The verdict was the same in all of them." if not flips else (f"The verdict changed in {num(len(flips))} of them, the one{'s' if len(flips) > 1 else ''} without " + words(flips).replace(" and ", " and without ") + ".")))
    # 3.3 models
    B["R_AI"] = (f"H2 is {L['H_One'].lower()}. Two models had the same number one in {ai} of the comparisons. " + {
        "CONFIRMED": "Two models share a number one more often than not. Fame would do that too.", "FALSIFIED": "In most cases another model gives another number one.",
        "UNDETERMINED": f"With {n} categories the registered rule gives no verdict." if s.few else "The interval contains 0.50, so the study cannot say whether two models agree more often than not."}[L["H_One"]])
    # 3.4 tops
    luck = f2(T["check_holds"]["by_luck"])
    ok = [c for c in s.use if s.passes and not s.top[c]]
    B["R_CHECK"] = (f"The check looks for the number one of one set in the top built from the other three. It was there in {chk}, and luck would give {luck}. " + (
        "The check passes, so tops are printed." + (f" {words(CATS[c].lower() for c in ok).capitalize()} {'shows' if len(ok) == 1 else 'show'} none, because {'its' if len(ok) == 1 else 'their'} own value is under 0.75 or no brand reached 10% of answers." if ok else "") if s.passes else
        "The check " + ("cannot be confirmed" if L["check_holds"] == "UNDETERMINED" else "fails") + (f", because only {n} categories had enough answers" if s.few else ", because the tops hold half of the placed brands or more" if T["check_holds"]["by_luck"] >= .5 else "") + ". By the registered rule no category shows a top and no brand is called named most. The appendix lists the brands in alphabetical order."))
    sizes = [len(s.top[c]) for c in shown]
    B["R_TOPS"] = "" if not shown else (f"In the {len(shown)} categories that show a top, between {num(min(sizes))} and {num(max(sizes))} brands stand there. " if min(sizes) != max(sizes) else f"Each of the {len(shown)} categories that show a top has {num(sizes[0])} brand{'s' if sizes[0] > 1 else ''} there. ") + (
        "No brand passed the four rules for named most." if not s.named else f"{num(len(s.named)).capitalize()} brand{'s' if len(s.named) > 1 else ''} passed the four rules for named most: " + words(f"{tex(b)} ({CATS[c].lower()})" for c, b in s.named.items()) + ".")
    wide = [c for c in shown if set(S[TWICE].get(c, [])) and len(S[TWICE][c]) > len(s.top[c])]
    lost = [c for c in s.named if c in wide]
    B["R_TWICE"] = "" if not shown else (f"With 0.125 in place of 0.056 for the writer, the top grows in {num(len(wide))} of these categories" + (f", among them {words(CATS[c].lower() for c in lost)}, where one brand is called named most" if lost else "") + ". " if wide else "With 0.125 in place of 0.056 for the writer, no top grows. ") + "This wider margin is the safer reading, because the program has since measured 0.149 (section 2.5). A margin made with that figure would be wider still and was not registered."
    # discussion
    B["D_MAIN"] = {"FALSIFIED": "The result supports a simple caution. A table that names a number one from one set of a dozen questions says more than its answers do, because a dozen questions by another writer often gave another number one. Longer lists may be steadier, and this test does not cover them.",
                   "CONFIRMED": "The result does not support the caution that motivated the study. In these categories a set of a dozen questions mostly gave the number one that another set gave. A steady number one can still come from fame alone, and the study has no measure of fame.",
                   "UNDETERMINED": "The study leaves its main question open. " + ("Too few categories came back complete." if s.few else "The number one held in part of the comparisons, and " + str(n) + " categories are too few to place that part on one side of the bar.")}[L["H_NumberOne"]]
    B["D_USE"] = ({"FALSIFIED": "For a brand manager one practical step follows. Before a first place in AI answers is announced, or a rival's first place is acted on, ask for the result with questions by a second writer.",
                   "CONFIRMED": "For a brand manager one practical step follows. Before a first place in AI answers is announced, ask which brands the publisher could not separate from the first. Another writer's questions would mostly give the same number one, and that alone does not show a lead.",
                   "UNDETERMINED": "For a brand manager one practical step follows. As long as this is open, no message should rest on a first place in AI answers before questions by a second writer have given it too."}[L["H_NumberOne"]])
    return B


# ---------- the tables ----------
def main_table(s):
    L = ["| Test | Statistic | Bar | Result |", "|:-----------------------------|:---------------------|:------|:------------|"]
    for k, a, b in (("H_NumberOne", "H1: same number one, other writer", "0.80"), ("H_One", "H2: same number one, other model", "0.50"), ("check_holds", "Check before printing", "0.70")):
        x = s.of(k)
        L.append(f"| {a} | {x[0]} ({x[1]} to {x[2]}) | {b} | {x[3]} |")
    return "\n".join(L)


def repeats_table(s):
    S = s.V["sensitivity"]
    L = ["| Left out | H1 | Result | H2 | Result |", "|:------------------------------|:-------------------|:------------|:-------------------|:------------|"]
    rows = [("Nothing (the registered test)", s.T)] + [(x, S[f"without {m}"]) for m, x in MODELS.items()] + [(x[0].upper() + x[1:], S[f"without the questions of set {a}"]) for a, x in SETS.items()] + [("Answers to the model's own maker", S[OWN_OUT]), ("The marked brands", S[TIED])]
    for name, x in rows:
        a = s.of("H_NumberOne", x)
        b = s.of("H_One", x) if "H_One" in x else None
        L.append(f"| {name} | {a[0]} ({a[1]} to {a[2]}) | {a[3]} | " + (f"{b[0]} ({b[1]} to {b[2]}) | {b[3]} |" if b else "n/a | n/a |"))
    return "\n".join(L)


def tops_table(s):
    L = ["| Category | At the top, A to Z | Highest share | Over the next |", "|:----------------|:--------------------------------------------------|---:|---:|"]
    for c in s.use:
        R = [r for r in s.rows if r["category"] == c]
        x = sorted((int(r["answers_naming"]) for r in R), reverse=True) + [0]
        n = int(R[0]["answers"])
        if s.top[c]:
            gap = 100 * (x[0] - x[1]) / n
            L.append(f"| {CATS[c]} | {', '.join(tex(b) for b in s.top[c])}{' (named most)' if c in s.named else ''} | {100 * x[0] / n:.0f}% | {'level' if not gap else 'under 1' if gap < .5 else f'{gap:.0f}'} |")
        else:
            L.append(f"| {CATS[c]} | none shown | | |")
    return "\n".join(L)


def appendix(s):
    L = []
    for c in s.use:
        R = [r for r in s.rows if r["category"] == c]
        placed = [r for r in R if float(r["share_pct"]) >= FLOOR or r["brand"] in s.top[c]]
        n = R[0]["answers"]
        L += [f"**{CATS[c]}** ({n} answers). " + ("Named most: " if c in s.named else "Level at the top: " if len(s.top[c]) > 1 else "Alone at the top, without passing the four rules: " if s.top[c] else "No top shown. ")]
        cell = lambda r: f"{tex(r['brand'])} {r['answers_naming']}"      # noqa: E731
        first = [r for r in placed if r["brand"] in s.top[c]]
        rest = [r for r in placed if r not in first]
        if first:
            L[-1] += ", ".join(map(cell, first)) + ". " + ("The others, by share: " + ", ".join(map(cell, rest)) + "." if rest else "")
        else:
            L[-1] += ("In alphabetical order: " + ", ".join(map(cell, sorted(rest, key=lambda r: r["brand"].lower()))) + "." if rest else "No brand was named in 10% of the answers.")
        more = len(R) - len(placed)
        L[-1] += f" {num(more).capitalize()} more under 10%." if more else ""
        L.append("")
    return "\n".join(L)


def sims(s):
    t, out = (s.dir / "prereg/PRE_REGISTRATION_v0_80.md").read_text(encoding="utf-8"), []
    for line in t.splitlines():
        x = [y.strip() for y in line.strip("|").split("|")]
        if x[0] in SIMS and len(x) == 10:
            out.append(f"| {SIMS[x[0]]} | {x[1]} | {x[2]} | {x[7]} | {x[8]} |")
    if len(out) != len(SIMS):
        raise SystemExit("REFUSED: the registration's table of made-up AIs was not read whole")
    return "\n".join(out)


def locked(s, start, end):
    t = (s.dir / "prereg/PRE_REGISTRATION_v0_80.md").read_text(encoding="utf-8")
    i = t.index(start) + len(start)
    return t[i:t.index(end, i)].strip()


def main():
    a = argparse.ArgumentParser()
    for x in ("study", "second", "release", "out"):
        a.add_argument("--" + x, required=True, type=Path)
    a.add_argument("--final", action="store_true")
    a = a.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    for old in ("PAPER.md", "NO_RESULT.md", "provenance.json"):
        (a.out / old).unlink(missing_ok=True)
    s = Study(a.study, a.second, a.release)
    if a.final and (s.madeup or not re.fullmatch(r"20\d\d-\d\d-\d\d", s.rel.get("author_yes") or "")):
        raise SystemExit("REFUSED: --final needs real data and the day of the author's yes in release.json")
    if not s.T:
        by = words(f"{MODELS[m]} gave {n} of 768" for m, n in s.second["answered"].items())
        (a.out / "NO_RESULT.md").write_text(f"v0.80 gave no result. {by} answers, and {len(s.use)} of 16 categories had enough from all three models. The registration (section 2.5) asks for all three. No paper is written. "
                                            "While the window is open (until December 31, 2026, 23:59 US Central) the missing calls can still be made.\n", encoding="utf-8")
        return print("no result by the study's own rule: NO_RESULT.md")
    own = sorted({r["brand"] for r in s.rows if OWN.search(r["brand"])})
    if own and not s.rel.get("own_brands_note"):
        raise SystemExit("REFUSED: a brand of the group of the author's employer was named. Write own_brands_note in release.json: " + ", ".join(own))
    B = texts(s)
    B.update(MAIN=main_table(s), REPEATS_TABLE=repeats_table(s), TOPS=tops_table(s), TABLE=appendix(s), SIMS=sims(s), FIG2="Filled circles stand at the top." if any(s.top.values()) else "No tops are shown, because the check before printing did not pass.", COI=COI.format(SOME[any(r["tie"] for r in s.rows)]) + (" " + s.rel["own_brands_note"] if own else ""), WHEN=day(*s.rel["collected"]),
             MAKERS=locked(s, "**Ties with the makers of the models.**", "Samsung Electronics had no role in the design"), NOEARLY=locked(s, "**No early use.**", "**Financial interests.**"), FIN=locked(s, "**Financial interests.**", "**Funding.**"),
             AUTHOR=s.rel.get("author_statement") or "The author takes responsibility for the publication.", CHANGES=" ".join([*([SECOND_USE] if re.search(r"^## Entry 7 .*second use", (s.dir / "DEVIATIONS.md").read_text(encoding="utf-8") if (s.dir / "DEVIATIONS.md").exists() else "", re.M) else []), *(x.replace("number one", "number one") for x in s.rel.get("changes", []))]), SHA=sha(s.dir / "data/v80_verdicts.json"),
             STATUS=("MADE-UP TEST. NOTHING HERE IS A RESULT." if s.madeup else "DRAFT" if not a.final else f"Working paper, {day(s.rel['published'], s.rel['published'])}"),
             DATE=day(s.rel["published"], s.rel["published"]) if a.final else "Draft")
    t = (HERE / "v0_80_paper_template.md").read_text(encoding="utf-8")
    keys = set(re.findall(r"\{\{(\w+)\}\}", t))
    if keys != set(B):
        raise SystemExit(f"REFUSED: template and texts do not match: {sorted(keys ^ set(B))}")
    for k, v in B.items():
        t = t.replace("{{" + k + "}}", v)
    t = re.sub(r"\n{3,}", "\n\n", t)
    body, rest = t.split("# Declarations")
    if re.search("Samsung", body + rest.split("# References")[1]) and not own:
        raise SystemExit("REFUSED: the employer is named only in the Declarations")
    if "{{" in t or re.search(r"\bnan\b|\bNone\b", t):
        raise SystemExit("REFUSED: a gap was left in the text")
    (a.out / "PAPER.md").write_text(t, encoding="utf-8")
    (a.out / "provenance.json").write_text(json.dumps({"made_up": s.madeup, "verdicts": sha(s.dir / "data/v80_verdicts.json"), "table": sha(s.dir / "data/table_v0_80.csv"), "labels": {k: s.T[k]["label"] for k in BARS}, "named_most": s.named,
                                                       "tops": s.top, "main": s.of("H_NumberOne"), "models": s.of("H_One")}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("paper:", *(f"{k} {s.T[k]['label']}" for k in BARS), "| named most", len(s.named), "| tops shown", sum(map(bool, s.top.values())))


if __name__ == "__main__":
    main()
