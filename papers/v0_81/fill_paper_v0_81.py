#!/usr/bin/env python3
"""Fills the v0.81 paper from the scored files. No word is chosen by hand and nothing is scored here. Written on December 24, 2026, before any answer
of v0.80 or v0.81 existed.

  fill_paper_v0_81.py --events V80_RAW V81_RAW --out events.json     dates, hours, cost and counts of the calls. No answer is printed
  fill_paper_v0_81.py --scores DIR --second second_v0_81.json --events-file events.json --out DIR [--date "4 January 2027"] [--final] [--changes TEXT]
  fill_paper_v0_81.py --not-run ranking|model|served|window --date "..." --out DIR

It refuses made-up data under --final, a second program that doesn't agree or belongs to other figures, a label that doesn't follow from the rule, and any
value that is missing. With fewer than two categories it writes a one-page note in place of a paper."""
import argparse
import csv
import hashlib
import json
import math
import re
import sys
from datetime import datetime
from pathlib import Path

import texts_v0_81 as T

HERE = Path(__file__).resolve().parent
US, DS, AI = T.US, T.DS, T.AI
FOUR, BAR = US + [DS], 0.05
LOOKS = [("with_the_second_answers", "With DeepSeek's second answers"), ("best_case_for_spelling", "Best case for spelling"), ("without_names_that_one_ai_alone_gives", "Without names that one model alone gives"), ("with_v0_80s_joins_too", "With the ranking study's joins too")]


def stop(why):
    sys.exit("fill_paper: REFUSED: " + why)


def num(x, *bars, n=2):
    """Two decimals, or more if rounding would hide on which side of a bar the figure lies."""
    if x is None or isinstance(x, bool) or not math.isfinite(x):
        stop(f"a figure is missing or is no number: {x!r}")
    for d in range(n, 7):
        s = f"{x:.{d}f}"
        if not any(abs(float(s) - b) < 1e-12 < abs(x - b) for b in bars):
            break
    return s if float(s) else s.lstrip("-")


def three(v):
    """Gaps with three decimals: with two, a gap of 0.010 (0.001 to 0.019) reads as 0.01 (0.001 to 0.02)."""
    return {"gap": num(v["gap"], 0, BAR, n=3), "low": num(v["low"], 0, n=3), "high": num(v["high"], 0, BAR, n=3)}


def count(n):
    return ["none", "one", "two", "three", "four", "five", "six", "seven", "eight"][n]


def bars(v):
    """With a US model left out the rule gives no verdict. The cell says which bar the figures miss."""
    miss = ["gap under 0.05"] * (v["gap"] < BAR) + ["interval includes 0"] * (v["low"] <= 0)
    return cap(", ".join(miss)) if miss else "Above both bars"


def words(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def rng(xs, f="{}"):
    a, b = min(xs), max(xs)
    return f.format(a) if f.format(a) == f.format(b) else f"{f.format(a)} to {f.format(b)}"


def cap(s):
    return s[0].upper() + s[1:]


def day(t):
    return f"{t.day} {t:%B %Y}"


def span(a, b):
    return day(a) if a.date() == b.date() else f"{a.day} to {day(b)}" if (a.year, a.month) == (b.year, b.month) else f"{day(a)} to {day(b)}"


# ---------------------------------------------------------------- facts of the calls
def events(v80, v81, out):
    def read(p):
        return [json.loads(x) for x in open(p, encoding="utf-8") if x.strip()]
    a, b = read(v80), read(v81)
    t = {k: [datetime.fromisoformat(r[f]) for r in R if r.get("status") == "ok" for f in ("started_utc", "finished_utc")] for k, R in (("us", a), ("ds", b))}
    if not t["us"] or not t["ds"]:
        stop("no answer in one of the raw files")
    good = re.compile(r"deepseek-(v4\.1-)?flash(-1214)?")
    ok = {r["call_id"]: r for r in b if r["status"] == "ok"}
    e = {"when_us": span(min(t["us"]), max(t["us"])) + " (UTC)", "when_ds": span(min(t["ds"]), max(t["ds"])) + " (UTC)", "hours": math.ceil((max(t["ds"]) - min(t["ds"])).total_seconds() / 3600), "cost": round(sum(r.get("cost_usd") or 0 for r in b), 2),
         "asked": len({r["call_id"] for r in b}), "answered": sum(bool(good.fullmatch(str(r["served_model"]).lower())) for r in ok.values()), "other_version": sum(not good.fullmatch(str(r["served_model"]).lower()) for r in ok.values()),
         "chinese": {m: sum(bool(re.search(r"[\u3400-\u9fff]", r["text"] or "")) for r in {r["call_id"]: r for r in a + b if r["status"] == "ok" and r["model_requested"] == m}.values()) for m in FOUR}, "made_up": any(r.get("made_up") for r in a + b)}
    Path(out).write_text(json.dumps(e, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(e)


# ---------------------------------------------------------------- checks before a word is written
def check(V, second, ev, final):
    made = bool(V.get("made_up"))
    if made != bool(ev.get("made_up")):
        stop("made-up and real files are mixed")
    if final and made:
        stop("the data is made up")
    if second.get("agrees") is not True or second.get("differences"):
        stop("the second program doesn't agree with the scorer")
    H = V["H_Further"]
    for k in ("gap", "low", "high", "label"):
        a, b = H.get(k), second["main"].get(k)
        if a != b and not (isinstance(a, float) and isinstance(b, float) and abs(a - b) < 1e-9):
            stop(f"the second program's file belongs to other figures ({k}: {a} and {b})")
    if len(V["categories"]) < 2 or "gap" not in H:
        return "answers"
    enough = len(V["categories"]) >= 14
    lab = "UNDETERMINED"
    if enough and H["low"] > 0 and H["gap"] >= BAR and H["deepseek_is_the_least_alike"] and H["same_names_when_asked_twice"] >= .5:
        lab = "CONFIRMED"
    elif enough and H["high"] < BAR:
        lab = "FALSIFIED"
    if lab != H["label"]:
        stop(f"the label {H['label']} doesn't follow from the rule, which gives {lab}")
    return None


def outcome(V):
    H, o = V["H_Further"], V["H_Further"]["likeness_to_the_three_others"]
    if len(V["categories"]) < 14:
        return "few", ""
    if H["label"] == "CONFIRMED":
        return ("further_turns" if V["confirmed_but_turns_on"] else "further"), ""
    if H["label"] == "FALSIFIED":
        return ("nearer" if H["high"] < 0 else "little" if H["low"] > 0 else "not_further"), ""
    if not V["same_names_when_asked_twice"]:
        return "once", ""
    why = [T.WHY["range"]] * (H["low"] <= 0) + [T.WHY["small"]] * (H["gap"] < BAR)
    noisy, passed = H["same_names_when_asked_twice"] < .5, H["low"] > 0 and H["gap"] >= BAR
    why += [T.WHY["noisy"]] * noisy + [T.WHY["not_last"]] * (not o[3] < min(o[:3]) - 1e-9)
    return ("open" if not passed else "noisy" if noisy else "not_last"), " ".join(why)


def turn(k, when=False):
    if k.startswith("without the questions of set "):
        s = T.SETS[k.rsplit(" ", 1)[1]]
        return f"the questions from {s} are left out" if when else f"the questions from {s}"
    t = T.TURNS_WHEN if when else T.TURNS
    m = AI.get(k.removeprefix("without "), "")
    return t[k] if k in t else f"{m} is left out of the three" if when else f"having {m} among the three"


# ---------------------------------------------------------------- the paper
def like(r, a, b):
    return r[f"{a} and {b}"] if f"{a} and {b}" in r else r[f"{b} and {a}"]


def named(b):
    return b[1:].title() if b.startswith("~") else b


def cell(s):
    return s.replace("|", "/").replace("*", "").replace("_", " ").replace("$", r"\$")


def paper(V, second, ev, far, repo, date, final, changes, rows_table=()):
    H, by, n = V["H_Further"], V["H_Further"]["by_category"], len(V["H_Further"]["by_category"])
    case, why = outcome(V)
    us = {c: sum(like(r, a, b) for i, a in enumerate(US) for b in US[:i]) / 3 for c, r in by.items()}
    ds = {c: sum(like(r, DS, m) for m in US) / 3 for c, r in by.items()}
    o = H["likeness_to_the_three_others"]
    nxt = min(range(3), key=lambda i: o[i])
    F = {**three(H), "us": num(sum(us.values()) / n), "ds": num(sum(ds.values()) / n), "same": f"{100 * H['same_names_when_asked_twice']:.0f}", "last": AI[FOUR[o.index(min(o))]], "next": AI[US[nxt]], "next_v": num(o[nxt]), "usable": len(V["categories"])}
    if abs(H["same_names_when_asked_twice"] - .5) < .005:
        F["same"] = num(100 * H["same_names_when_asked_twice"], 50, n=1)
    t = V["confirmed_but_turns_on"]
    F["turns"], F["turns_when"] = (words(turn(k) for k in t), words(turn(k, True) for k in t).replace(" and ", " or ")) if t else ("", "")
    F["why"] = why.format(**F)
    five = V["top_five_shared"]
    fv = {k: 5 * five[k]["mean"] for k in five}
    F["five_ds"] = rng([v for k, v in fv.items() if DS in k], "{:.1f}")
    F["five_us"] = rng([v for k, v in fv.items() if DS not in k], "{:.1f}")
    runs = [V["with_the_second_answers"], V["best_case_for_spelling"], V["without_names_that_one_ai_alone_gives"], V["with_v0_80s_joins_too"], *V["without_the_questions_of_set"].values()]
    n_zero, best = sum(v.get("low", 1) <= 0 for v in runs), V["best_case_for_spelling"]
    gone = [m for m, v in V["without_us_model"].items() if v and v["low"] <= 0]
    F |= {"o_ds": num(o[3], n=3), "next_v3": num(o[nxt], n=3)}
    parts = [T.ABS_BEST.format(best=three(best)["gap"])] * ("low" in best and best["low"] <= 0) + [T.ABS_LEFT.format(model=AI[m], left=three(V["without_us_model"][m])["gap"]) for m in gone]
    F["ABS"] = ". The interval includes zero " + " and ".join(parts) if parts else ""
    F["CHECKS"] = T.CHECKS.format(n_zero=count(n_zero), models=words(AI[m] for m in gone)) if n_zero and gone else ""
    K = {"A": T.A[case].format(**F), "R": T.R[case].format(**F), "D": T.D[case].format(**F), "five_ds": F["five_ds"], "five_us": F["five_us"]}
    K["DO"] = T.DO[case]
    K["STEADY"] = T.STEADY.format(**F) if V["same_names_when_asked_twice"] else ""
    ties = {r["brand"].casefold() for r in csv.DictReader(open(Path(repo) / "osf/v80/prereg/ties_v0_80.csv", encoding="utf-8"))}
    hit = len(ties & {named(r["brand"]).casefold() for r in rows_table})
    K["MARKED"] = f" The registration of the ranking study marks brands with a tie to the group, and {'one' if hit == 1 else hit} of them {'was' if hit == 1 else 'were'} named in these answers." if hit else ""
    conf = [m for m in US if V["the_same_rule_for_each_us_model"][m]["label"] == "CONFIRMED"]
    K["WHO"] = T.WHO["none_few"] if case == "few" else T.WHO["us"].format(model=AI[conf[0]], **three(V["the_same_rule_for_each_us_model"][conf[0]])) if conf else T.WHO["none"]
    K["A_US"] = f"By the same rule, {AI[conf[0]]} is further from the other three." if conf else ""
    K["D_US"] = f"The same rule does single out {AI[conf[0]]}, one of the US models. A reader who takes DeepSeek's distance as news has to take this one as news as well." if conf else ""
    lab = lambda s: s.capitalize()      # noqa: E731
    rows = sorted([(DS, H)] + [(m, V["the_same_rule_for_each_us_model"][m]) for m in US], key=lambda x: -x[1]["gap"])
    K["RULE_TABLE"] = "\n".join(["| Model | Gap | 95% interval | Likeness to the others | Result |", "|:-----------------------|-----:|:---------------|-----:|:---------------|"] + [f"| {AI[m]} | {three(v)['gap']} | {three(v)['low']} to {three(v)['high']} | {num(o[FOUR.index(m)], n=3)} | {lab(v['label'])} |" for m, v in rows])
    looks = [(x, V[k]) for k, x in LOOKS] + [(f"Without the questions from {T.SETS[s]}", V["without_the_questions_of_set"][s]) for s in T.SETS]
    if any("gap" not in v for _, v in looks):
        looks_t = [(x, v) for x, v in looks if "gap" in v]
        K["LOOKS"] = f"{words(x for x, v in looks if 'gap' not in v)}: too few answers for a figure. "
    else:
        looks_t, K["LOOKS"] = looks, ""
    same = [x for x, v in looks if v["label"] == H["label"]]
    other = [(x, v["label"].lower()) for x, v in looks if v["label"] != H["label"]]
    K["LOOKS"] += "Eight other runs carry a label. It is the same as in the main test in all of them." if not other else f"Eight other runs carry a label. It is the same as in the main test in {len(same)}. It changes in {'this one' if len(other) == 1 else 'these'}: " + "; ".join(f"{x[0].lower() + x[1:] if not x.startswith('DeepSeek') else x} ({l})" for x, l in other) + "."
    if H["label"] == "FALSIFIED" and n_zero:
        K["LOOKS"] += T.LABELS.format(n_zero=count(n_zero))
    if H["label"] == "FALSIFIED":
        K["LOOKS"] += "".join(T.LEFT.format(model=AI[m], **three(V["without_us_model"][m])) for m in gone)
    fell = [AI[m] for m, v in V["without_us_model"].items() if v and not (v["low"] > 0 and v["gap"] >= BAR)]
    if H["label"] == "CONFIRMED":
        K["LOOKS"] += f" Without {words(fell)}, the figures do not stay above both bars." if fell else " With any one US model left out, the figures stay above both bars."
    L = ["| Run | Gap | 95% interval | Result |", "|:------------------------------------------|-----:|:---------------|:---------------|", f"| The main test | {F['gap']} | {F['low']} to {F['high']} | {lab(H['label'])} |"]
    L += [f"| {x} | {three(v)['gap']} | {three(v)['low']} to {three(v)['high']} | {lab(v['label'])} |" for x, v in looks_t]
    L += [f"| Without {AI[m]} | {three(v)['gap']} | {three(v)['low']} to {three(v)['high']} | {bars(v)} |" for m, v in V["without_us_model"].items()]
    K["LOOKS_TABLE"] = "\n".join(L)
    s = V["best_case_for_spelling"]
    K["SPELLING"] = T.SPELLING["shown" if H["label"] != "CONFIRMED" else "held" if s["label"] == "CONFIRMED" else "fell"].format(**three(s))
    own = V["unlisted_names_of_one_ai_alone_pct"]
    K["own_ds"], K["own_us"] = f"{own[DS]:.1f}", rng([own[m] for m in US], "{:.1f}%")
    zh = ev["chinese"]
    K["CJK"] = "No answer of DeepSeek holds Chinese characters." if not zh[DS] else f"{zh[DS]:,} of DeepSeek's {ev['answered'] + ev['other_version']:,} answers hold Chinese characters. The reader skips names written in them, which shortens those lists."
    ch = {k: v["changes"] for k, v in second["open_places"].items() if v["changes"]}
    place = {"both_silent": "how a question counts to which DeepSeek named nobody twice", "steady_everywhere": "which categories enter the share of the same names", "keep_the_cut": "how long the lists are when a US model is left out", "lone_before_cut": "whether single names go before or after the lists are cut",
             "second_all": "which categories enter the run with the second answers", "lone_in_full": "whether a name counts as DeepSeek's alone in the cut lists or in the full ones"}
    main_ch = [k for k in ch if any(x.startswith("main test") for x in ch[k])]
    K["OPEN"] = f"The registered text can be read in two ways in six small places, and the locked program settles each one. " + ("The other reading changes no label in any of them." if not ch else f"The other reading changes a label beside the main test in {len(ch)}: {'; '.join(place[k] for k in ch)}. The main test keeps its label." if not main_ch else f"The other reading changes the label of the main test in {len(main_ch)}: {'; '.join(place[k] for k in main_ch)}. The result has to be read with that in mind.")
    counts, short = V["names_far_from_the_three_others"], {US[0]: "Claude", US[1]: "GPT", US[2]: "Gemini", DS: "DeepSeek"}
    K["FAR"] = (f"DeepSeek names {'one brand' if len(far) == 1 else f'{len(far)} brands'} at least 20 points more, or less, often than each of the three US models, in both of its runs." if far else "DeepSeek names no brand at least 20 points more, or less, often than each of the three US models in both of its runs.") + " Counted on one run, so that the four compare, the numbers are " + words(f"{counts[m]} for {short[m]}" for m in [DS] + US) + "."
    lead = lambda r: max(float(r[DS]) - max(float(r[m]) for m in US), min(float(r[m]) for m in US) - float(r[DS]))      # noqa: E731
    top = sorted(far, key=lambda r: (-lead(r), r["category"], r["brand"]))[:10]
    K["FAR_TABLE"] = "\n".join([f"Table: Brands far from the three US models, share of answers{'' if len(far) <= 10 else f' (the ten widest of {len(far)})'}.", "", "| Brand | Category | DeepSeek | Claude | GPT | Gemini |", "|:----------------------|:------------------|-----:|-----:|-----:|-----:|"] + [f"| {cell(named(r['brand']))} | {T.CATEGORIES[r['category']]} | " + " | ".join(f"{float(r[m]):.0f}%" for m in [DS] + US) + " |" for r in top]) if far else ""
    O = V["chinese_owners_and_origins"]
    kinds = [("mainland China", "founded in mainland China or controlled from there"), ("Hong Kong", "founded in Hong Kong or controlled from there"), ("largest shareholder", "with a Chinese company as largest shareholder")]
    share = lambda m, k: 100 * O[m]["by_kind"].get(k, 0) / O[m]["names"]      # noqa: E731
    held = {m: sum(O[m]["by_kind"].values()) for m in FOUR}
    K["OWNERS"] = "Brands from a table of Chinese owners and origins make up a small part of all names: " + words(f"{O[m]['share_pct']:.2f}% from {short[m]} ({held[m]} of {O[m]['names']:,})" for m in [DS] + US) + ". For DeepSeek this splits into " + words(f"{share(DS, k):.2f}% {x}" for k, x in kinds) + ". The shares are descriptive. They rest on a few dozen names each, and no test was made of the differences."
    own = [r for f in ("prereg/owners_v0_81.csv", "data/owners_added_v0_81.csv") for r in csv.DictReader(open(Path(repo) / "osf/v81" / f, encoding="utf-8"))]
    print_as = lambda b: b if b[0].isupper() else b.title()      # noqa: E731
    marks, review = sorted({r["brand"] for r in own if "trademark" in r["what"].lower()}), sorted({r["brand"] for r in own if "review site" in r["what"]})
    weak = {m: sum(n for b, n in O[m]["brands"].items() if b.split(": ", 1)[1] in marks) for m in FOUR}
    K["WEAK"] = ("Some of the sources are weak. " + (f"{words(map(print_as, marks))} {'is' if len(marks) == 1 else 'are'} in the table only because a trademark record gives an owner with an address in China. Without {'it' if len(marks) == 1 else 'them'} the share of DeepSeek is {100 * (held[DS] - weak[DS]) / O[DS]['names']:.2f}% and those of the US models {rng([100 * (held[m] - weak[m]) / O[m]['names'] for m in US], '{:.2f}%')}, which was worked out after the results. " if marks else "") + (f"{words(map(print_as, review))} {'rests' if len(review) == 1 else 'rest'} on one review site." if review else "")).strip() if marks or review else ""
    ln = V["length"]
    K["len_ds"], K["len_us"] = f"{ln[DS]['names_an_answer']:.1f}", rng([ln[m]["names_an_answer"] for m in US], "{:.1f}")
    none = {m: ln[m]["answers_without_a_name"] for m in FOUR}
    K["NONAME"] = "Every answer held a name." if not any(none.values()) else "Answers without a name: " + words(f"{none[m]} from {short[m]}" for m in [DS] + US) + ". For DeepSeek only the first answers are counted."
    wd = {m: ln[m]["words_in_a_free_answer"] for m in FOUR}
    if all(v is not None for v in wd.values()):
        K["NONAME"] += f" In running text its answers had {wd[DS]:.0f} words on average, and those of the US models {rng([wd[m] for m in US], '{:.0f}')}."
    order = sorted(by, key=lambda c: (-by[c]["gap"], T.CATEGORIES[c]))
    say = lambda cs: words(f"{T.CATEGORIES[c].lower()} ({num(by[c]['gap'], BAR, n=3)})" for c in cs)      # noqa: E731
    K["top_cats"], K["low_cats"] = say(order[:3]), say(order[-3:])
    K["CAT_TABLE"] = "\n".join(["| Category | US models with each other | DeepSeek with the three | Gap |", "|:-------------------|-----:|-----:|-----:|"] + [f"| {T.CATEGORIES[c]} | {num(us[c])} | {num(ds[c])} | {num(by[c]['gap'], BAR, n=3)} |" for c in order])
    left = V["left_out"]
    K["LEFT"] = "" if not left else f"{cap(words(f'{T.CATEGORIES[c].lower()} ({k} of 48)' for c, k in left.items()))} had too few questions that all four models answered with a brand, and {'does' if len(left) == 1 else 'do'} not count.\n\n"
    K["VERSION"] = "All of them name the registered model." if not ev["other_version"] else f"Another {ev['other_version']:,} came from another version of the model and were left out, as the registration asks."
    J = list(csv.DictReader(open(Path(repo) / "osf/v81/data/joins_v0_81.csv", encoding="utf-8")))
    listed = [x for x in (Path(repo) / "osf/v81/data/v81_names_to_join.txt").read_text(encoding="utf-8").splitlines() if x and not x.startswith("[")]
    K["JOINED"] = f"It joined {len(J)} of the {len(listed):,} names on that list to another spelling."
    coded = {}
    for r in csv.DictReader(open(Path(repo) / "osf/v81/data/v81_coded.csv", encoding="utf-8")):
        if r["set"] in T.SETS and r["run"] == "1":
            coded.setdefault((r["category"], r["question"]), []).append(bool(r["brands"]))
    K["USED"] = f"Of the {len(coded)} questions, {sum(len(x) == 4 and all(x) for x in coded.values())} count."
    K |= {"paper_date": date, "when_us": ev["when_us"], "when_ds": ev["when_ds"], "hours": "an hour" if ev["hours"] == 1 else f"{ev['hours']} hours", "cost": f"{ev['cost']:.2f}", "CALLS": f"All {ev['asked']:,} calls were answered." if ev["answered"] == ev["asked"] else f"{ev['answered']:,} of the {ev['asked']:,} calls count.", "CHANGES": " " + changes.strip() if changes else ""}
    K["status"] = f"Working paper, {date}" if final else ("MADE-UP TEST. NOTHING HERE IS A RESULT. " if V.get("made_up") else "") + "DRAFT. Text not yet approved by the author."
    r81, r80 = ((Path(repo) / f"osf/v{k}/prereg/PRE_REGISTRATION_v0_{k}.md").read_text(encoding="utf-8") for k in (81, 80))

    def locked(t, a, b):
        i = t.index(a) + len(a)
        return re.sub(r"\s*\n\s*", " ", t[i:t.index(b, i)].strip())
    K |= {"COI": locked(r81, "**Conflict of interest.**", "**The makers of the models.**"), "MAKERS": locked(r81, "**The makers of the models.**", "**Financial interests.**"), "FIN": locked(r81, "**Financial interests.**", "**No early use.**"),
          "NOEARLY": locked(r81, "**No early use.**", "**Funding.**"), "TIES": locked(r80, "**Ties with the makers of the models.**", " so no model is flagged.") + " so no model is flagged."}
    t, used = (HERE / "v0_81_paper_template.md").read_text(encoding="utf-8"), set()

    def put(m):
        used.add(m.group(1))
        return K[m.group(1)] if m.group(1) in K else stop(f"the template asks for {m.group(1)}")
    t = re.sub(r"\{\{(\w+)\}\}", put, t)
    t = re.sub(r"(?<=\S)  +(?=\S)(?![^\n]*\|)", " ", t)
    if set(K) - used:
        stop(f"values without a place: {sorted(set(K) - used)}")
    if "{{" in t or re.search(r"\bnan\b|\bNone\b|(?<![\\\w^_}])\{\w+\}", t.split("# Abstract")[1]):
        stop("something was left open in the text")
    if "Samsung" in t.split("# Declarations")[0] + t.split("# References")[1]:
        stop("the employer is named outside the Declarations")
    return t, {"case": case, "label": H["label"], "made_up": bool(V.get("made_up")), "values": {k: v for k, v in K.items() if len(str(v)) < 400}}, (order, us, ds, by)


def chart(p, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm
    for d in (Path.home() / "Library/Fonts", Path.home() / ".fonts"):
        for f in d.rglob("*kkurat*.[ot]tf") if d.exists() else ():
            fm.fontManager.addfont(str(f))
    have = {f.name for f in fm.fontManager.ttflist}
    plt.rcParams.update({"font.family": next((x for x in ("Akkurat Pro", "Carlito") if x in have), "sans-serif"), "font.size": 9, "pdf.fonttype": 42})
    order, us, ds, by = p
    fig, ax = plt.subplots(figsize=(6.5, 0.8 + .235 * len(order)))
    ind = "#37237B"
    for i, c in enumerate(reversed(order)):
        ax.plot([us[c], ds[c]], [i, i], color="#c9c5d9", lw=2, zorder=1)
        ax.scatter(ds[c], i, s=30, color=ind, zorder=2)
        ax.scatter(us[c], i, s=30, facecolor="white", edgecolor=ind, lw=1.2, zorder=3)
        ax.text(1.015, i, num(by[c]["gap"], BAR, n=3), transform=ax.get_yaxis_transform(), va="center", ha="left")
    ax.text(1.015, len(order) - .1, "Gap", transform=ax.get_yaxis_transform(), weight="bold", va="bottom")
    ax.set_yticks(range(len(order)), [T.CATEGORIES[c] for c in reversed(order)])
    v = [*us.values(), *ds.values()]
    ax.set_xlim(min(.5, min(v) - .03), max(1.02, max(v) + .03)), ax.set_ylim(-.7, len(order) - .3)
    ax.set_xlabel("Likeness (1: same brands in the same proportions)")
    ax.grid(axis="x", color="#e6e4ee", lw=.6), ax.set_axisbelow(True)
    ax.tick_params(length=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.scatter([], [], s=30, facecolor="white", edgecolor=ind, lw=1.2, label="US models with each other"), ax.scatter([], [], s=30, color=ind, label="DeepSeek with the three")
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(.16, 1.0), ncols=2, frameon=False, handletextpad=.2)
    out.mkdir(parents=True, exist_ok=True)
    fig.tight_layout(rect=(0, 0, 1, .965))
    fig.savefig(out / "chart_01_likeness.pdf"), plt.close(fig)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--events", nargs=2, metavar=("V80_RAW", "V81_RAW")), a.add_argument("--scores", type=Path), a.add_argument("--second", type=Path), a.add_argument("--events-file", type=Path), a.add_argument("--out", type=Path, required=True)
    a.add_argument("--repo", type=Path, default=HERE.parents[1]), a.add_argument("--date", default="[date to be filled]"), a.add_argument("--final", action="store_true"), a.add_argument("--changes", default=""), a.add_argument("--not-run", choices=[k for k in T.WHY_NOT_RUN if k != "answers"])
    a = a.parse_args()
    if a.events:
        return events(*a.events, a.out)
    if a.final and "[" in a.date:
        stop("--final needs --date")
    a.out.mkdir(parents=True, exist_ok=True)
    for f in ("PAPER.md", "NOT_RUN.md", "provenance.json"):
        (a.out / f).unlink(missing_ok=True)

    def note(k):
        (a.out / "NOT_RUN.md").write_text(T.NOT_RUN.replace("{{date}}", a.date).replace("{why}", T.WHY_NOT_RUN[k]), encoding="utf-8")
        print("no paper:", k, "-> NOT_RUN.md")
    if a.not_run:
        return note(a.not_run)
    try:
        V, second, ev = (json.loads(p.read_text(encoding="utf-8")) for p in (a.scores / "v81_verdicts.json", a.second, a.events_file))
        why = check(V, second, ev, a.final)
        if why:
            return note(why)
        f = a.scores / "far_names_v0_81.csv"
        far = list(csv.DictReader(open(f, encoding="utf-8"))) if f.exists() else []
        t, prov, c = paper(V, second, ev, far, a.repo, a.date, a.final, a.changes, list(csv.DictReader(open(a.scores / "table_v0_81.csv", encoding="utf-8"))))
    except (KeyError, TypeError, FileNotFoundError, json.JSONDecodeError) as e:
        stop(f"a file is missing or incomplete ({type(e).__name__}: {e})")
    (a.out / "PAPER.md").write_text(t, encoding="utf-8")
    inside = ["osf/v81/data/v81_names_to_join.txt", "osf/v81/data/joins_v0_81.csv", "osf/v81/data/v81_coded.csv", "osf/v81/data/owners_added_v0_81.csv", "osf/v81/prereg/owners_v0_81.csv", "osf/v81/prereg/PRE_REGISTRATION_v0_81.md", "osf/v80/prereg/PRE_REGISTRATION_v0_80.md", "osf/v80/prereg/ties_v0_80.csv"]
    files = {p.name: p for p in (a.scores / "v81_verdicts.json", a.scores / "far_names_v0_81.csv", a.scores / "table_v0_81.csv", a.second, a.events_file) if p.exists()} | {x: a.repo / x for x in inside}
    files |= {f"papers/v0_81/{x}": HERE / x for x in ("v0_81_paper_template.md", "texts_v0_81.py", "fill_paper_v0_81.py")}
    prov["sha256_of_the_sources"] = {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in files.items()}
    (a.out / "provenance.json").write_text(json.dumps(prov, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    chart(c, a.out / "figs")
    raw = sorted({r["brand"] for r in far if r["brand"].startswith("~") and named(r["brand"]) in t})
    if raw:
        print("check by hand how these names are written:", ", ".join(raw))
    print("paper:", prov["case"], prov["label"], len(t.split()), "words")


if __name__ == "__main__":
    main()
