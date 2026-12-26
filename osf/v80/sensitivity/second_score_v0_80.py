#!/usr/bin/env python3
"""second_score_v0_80.py -- the second, independent scoring program of study v0.80 (the most named brands).

Written from sections 3 and 4 of PRE_REGISTRATION_v0_80.md (and section 5 for reading an answer), before its author had opened the
study's scorer (its first form is second_score_as_first_written.py). It imports nothing from the study. Numbers are kept as exact fractions; the only rounded
ones are the Student quantile and what is printed.

  python second_score_v0_80.py --raw v80_raw.jsonl --names names_v0_80.csv [--ties ties_v0_80.csv] [--joins FILE] [--read FILE] --out OUT.json

--read takes names somebody else has read: one JSON a line, {"substrate","probe_id","model","brands":[...]}. The arithmetic can then be
compared apart from the reading. Where the text leaves room, the choice made here carries a tag [A1], [A2] ... (list in NOTES.md).
"""
import argparse
import csv
import json
import re
import unicodedata
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations

from scipy.stats import t as student

MODELS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
SETS = ("grid", "claude", "openai", "google")          # order of the table in section 2.3; it matters for the mixed lists
OWN = {"claude-fable-5-2": ("grid", "claude"), "gpt-6-astra": ("openai",), "gemini-4-carbon": ("google",)}
PER_SET, WRITER, TWICE = 12, F(56, 1000), F(125, 1000)
BAR_ONE, BAR_CHECK, BAR_HERE, BAR_MODELS = F(8, 10), F(7, 10), F(3, 4), F(1, 2)
PLACED, AHEAD, ANSWERED, MIN_CATS = F(1, 10), F(1, 10), F(9, 10), 14
# The locked scorer's readings, added after this program was finished and compared. Empty: this program's own readings.
#  overlap    [A4] equal firsts: brands in common divided by all brands that are first in either list
#  one_leader [A3] equal firsts at the top: only the first in the file's order is compared with the others
#  placed_top [A3] only brands with 10% or more can stand at the top
#  paired     [A7] "above luck" is read on the difference category by category
#  renumber   [A9] question k is counted among the questions that all models answered; a list is dropped with a set
#  all_three  [A10] in the results without a model or its maker's questions, a question still needs all three answers; use of a category is settled once
#  pooled     [A11] without own makers' questions, the rule "first with two of three models" isn't asked
ALL_LOCKED = frozenset("overlap one_leader placed_top paired renumber all_three pooled".split())
READ = set()


# ---------------------------------------------------------------- numbers
def mean(v):
    return sum(v, F(0)) / len(v)


def variance(v):                                        # [A2] sample variance, n - 1
    m = mean(v)
    return sum(((x - m) ** 2 for x in v), F(0)) / (len(v) - 1) if len(v) > 1 else F(0)


def side(v, bar):
    """+1 if the 95% Student interval of the mean lies wholly above the bar, -1 if wholly below, else 0."""
    if len(v) < 2:
        return 0
    d, se2 = mean(v) - bar, variance(v) / len(v)
    if se2 == 0:
        return (d > 0) - (d < 0)
    if float(d * d / se2) <= float(student.ppf(0.975, len(v) - 1)) ** 2:
        return 0
    return 1 if d > 0 else -1


def interval(v):
    if not v:
        return None
    m = float(mean(v))
    if len(v) < 2:
        return [m, None, None]
    h = float(student.ppf(0.975, len(v) - 1)) * float(variance(v) / len(v)) ** 0.5
    return [m, m - h, m + h]


# ---------------------------------------------------------------- one category; a "question" is (set, k, {model: set of brands})
def shares(qs):
    n = sum(len(a) for _, _, a in qs)
    c = Counter(b for _, _, a in qs for s in a.values() for b in s)
    return {b: F(x, n) for b, x in c.items()}


def firsts(qs):
    """The most named brand, or all of them when the count is equal [A1]."""
    p = shares(qs)
    m = max(p.values(), default=F(0))
    return {b for b, x in p.items() if x == m} if m > 0 else set()


def level(a, b, qs, p, k, writer):
    """Section 3: level unless the distance is larger than the margin."""
    pa, pb = p.get(a, F(0)), p.get(b, F(0))
    d = [sum(((a in s) - (b in s) for s in ans.values()), F(0)) / len(ans) for _, _, ans in qs]
    margin2 = 4 * (variance(d) / len(qs) + writer * (pa * (1 - pa) + pb * (1 - pb)) / k)
    return (pa - pb) ** 2 <= margin2


def top_of(qs, k, writer):
    """The most named brand and every brand level with it. With several first on equal counts: level with any of them [A3]."""
    p = shares(qs)
    f = firsts(qs)
    if "one_leader" in READ and f:
        f = {min(f)}
    if "placed_top" in READ:
        p = {b: x for b, x in p.items() if x >= PLACED}
        f = f & set(p)
    return f | {b for b in p for a in f if b not in f and level(a, b, qs, p, k, writer)}


def same_first(x, y):
    """1 if both have the same first brand; equal firsts count in part: the chance that one drawn from each is the same [A4]."""
    if "overlap" in READ:
        return F(len(x & y), len(x | y)) if x and y else F(0)
    return F(len(x & y), len(x) * len(y)) if x and y else F(0)


def category(qs, models, sets, writer, own=False):
    k, p = len(sets), shares(qs)
    by_set = {s: [q for q in qs if q[0] == s] for s in sets}
    by_model = {m: [(s, i, {m: a[m]}) for s, i, a in qs if m in a] for m in models}
    f_all, f_set = firsts(qs), {s: firsts(by_set[s]) for s in sets}
    f_mod = {m: firsts(by_model[m]) for m in models}
    top = top_of(qs, k, writer)
    order = sorted(p, key=lambda b: (-p[b], b.casefold(), b))
    lead = p[order[0]] - (p[order[1]] if len(order) > 1 else 0) if order else F(0)
    named = None
    if len(top) == 1:
        x = next(iter(top))
        if lead >= AHEAD and (own and "pooled" in READ or sum(x in f_mod[m] for m in models) >= 2) and all(x in f_set[s] for s in sets):      # [A5]
            named = x
    if "renumber" in READ:
        spot = [((sets.index(s) + i) % k, q) for s in sets for i, q in enumerate(by_set[s])]
        mixed = {j: firsts([q for z, q in spot if z == j]) for j in range(k)}
    else:
        mixed = {j: firsts([q for q in qs if (SETS.index(q[0]) + q[1]) % 4 == j]) for j in range(4)}
    held, luck = [], []
    for s in sets:
        rest = [q for q in qs if q[0] != s]
        tp, pr = top_of(rest, k - 1, writer), shares(rest)
        held.append(F(len(f_set[s] & tp), len(f_set[s])) if f_set[s] else F(0))
        placed = sum(x >= PLACED for x in pr.values())
        luck.append(min(F(1), F(len(tp), placed)) if placed else F(min(1, len(tp)) if 'placed_top' in READ else 1))                                       # [A6]
    placed = [b for b in order if p[b] >= PLACED]
    abc = lambda v: sorted(v, key=lambda b: (b.casefold(), b))
    gap = [(p_m, b, m) for m in models for b, p_m in shares(by_model[m]).items()]
    gap = [(x - max(shares(by_model[o]).get(b, F(0)) for o in models if o != m), b, m) for x, b, m in gap] if len(models) > 1 else []
    g = max(gap, key=lambda t: (t[0], t[1]), default=None)
    return {"questions": len(qs), "answers": sum(len(a) for _, _, a in qs), "nobody": sum(not s for _, _, a in qs for s in a.values()),
            "counts": {b: int(p[b] * sum(len(a) for _, _, a in qs)) for b in order}, "first": abc(f_all), "lead": lead,
            "top": abc(top), "others": [b for b in placed if b not in top], "named_most": named,
            "first_by_set": {s: abc(f_set[s]) for s in sets}, "first_by_model": {m: abc(f_mod[m]) for m in models},
            "sets_agree": mean([same_first(f_set[a], f_set[b]) for a, b in combinations(sets, 2)]) if k > 1 else None,
            "mixed_agree": mean([same_first(mixed[a], mixed[b]) for a, b in combinations(sorted(mixed), 2)]),
            "models_agree": mean([same_first(f_mod[a], f_mod[b]) for a, b in combinations(models, 2)]) if len(models) > 1 else None,
            "held": mean(held), "luck": mean(luck), "luck_full": min(F(1), F(len(top), len(placed))) if placed else F(1),
            "one_model_more": {"brand": g[1], "model": g[2], "points_over_next_model": g[0]} if g else None}


# ---------------------------------------------------------------- the whole study
def study(data, writer=WRITER, no_model=None, no_set=None, no_brands=(), own_maker_out=False):
    """data: {category: {(set, k): {model: set of brands}}}; a model that didn't answer is missing from the inner dict."""
    models, sets = [m for m in MODELS if m != no_model], [s for s in SETS if s != no_set]
    gone = {same_key(b) for b in no_brands}
    out, use = {}, []
    for c in sorted(data):
        qs, seen, due = [], Counter(), Counter()
        for (s, k), a in sorted(data[c].items(), key=lambda t: (SETS.index(t[0][0]), t[0][1])):
            if s not in sets:
                continue
            asked = [m for m in models if not (own_maker_out and s in OWN[m])]
            due.update(asked)
            seen.update(m for m in asked if m in a)
            if all(m in a for m in (MODELS if "all_three" in READ else asked)):
                qs.append((s, k, {m: frozenset(b for b in a[m] if not gone or same_key(b) not in gone) for m in asked}))
        ok = bool(qs) and all(F(seen[m], due[m]) >= ANSWERED for m in models)
        if "all_three" in READ:
            ok = bool(qs) and all(F(sum(m in a for a in data[c].values()), len(data[c])) >= ANSWERED for m in MODELS)
        if ok:
            out[c] = category(qs, models, sets, writer, own_maker_out)
            use.append(c)
        else:
            out[c] = {"left_out": {m: f"{seen[m]}/{due[m]}" for m in models}}
    res = {"categories": out, "n_categories": len(use), "enough": len(use) >= MIN_CATS}
    if not use:
        return res | {"check": {"passes": False}, "H_NumberOne": {"label": "UNDETERMINED"}, "H_One": {"label": "UNDETERMINED"}}
    col = lambda name: [out[c][name] for c in use]
    held, luck = col("held"), mean(col("luck"))
    ci = interval(held)
    above = side(held, BAR_CHECK) == 1
    lucky = (side([a - b for a, b in zip(held, col("luck"))], F(0)) if "paired" in READ else side(held, luck)) == 1                                                                            # [A7]
    res["check"] = {"interval": ci, "luck": luck, "luck_from_printed_tops": mean(col("luck_full")), "above_0.70": above, "above_luck": lucky,
                    "tops_under_half": luck < F(1, 2), "passes": res["enough"] and above and lucky and luck < F(1, 2)}
    for c in use:                                                                                            # what the page shows
        r = out[c]
        r["top_shown"] = r["top"] if res["check"]["passes"] and r["held"] >= BAR_HERE else None
        r["named_most_shown"] = r["named_most"] if r["top_shown"] else None                                  # [A8]
    word = {1: "CONFIRMED", -1: "FALSIFIED", 0: "UNDETERMINED"}
    for h, name, bar in (("H_NumberOne", "sets_agree", BAR_ONE), ("H_One", "models_agree", BAR_MODELS)):
        v = col(name)
        res[h] = {"interval": interval(v), "label": word[side(v, bar)] if res["enough"] else "UNDETERMINED"}
    if len(sets) == 4:
        res["mixed"] = {"interval": interval(col("mixed_agree")), "sets_minus_mixed": interval([a - b for a, b in zip(col("sets_agree"), col("mixed_agree"))])}
    res["clear_firsts"] = {c: out[c]["named_most_shown"] for c in use if out[c]["named_most_shown"]}
    res["clear_firsts_before_check"] = {c: out[c]["named_most"] for c in use if out[c]["named_most"]}
    return res


# ---------------------------------------------------------------- reading an answer (section 5), written from its five rules
def plain(s):
    s = unicodedata.normalize("NFKD", s.replace("™", "").replace("®", "").replace("’", "'").replace("ø", "o").replace("Ø", "O"))
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).casefold().replace("&", " and ").replace("'", "").replace(".", "")
    return " ".join(re.sub(r"[^\w+]+", " ", s).split())


def same_key(b):
    return plain(b.lstrip("~")).replace(" ", "")


NO_BRAND = re.compile(r"^(an? |any |your |the )?(local|store|generic|private|independent|regional|small batch|house)\b.*"
                      r"\b(brands?|labels?|roasters?|shops?|stores?|bakers?|chocolatiers?|agents?|makers?)$")


def load_names(path):
    book = defaultdict(dict)
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            book[r["category"]][plain(r["name"])] = r["brand"]
    return book


SENTENCE = re.compile(r"\b(i|im|id|ill|you|cant|cannot|sorry|unable|depends|recommend|would|which|because|here are)\b")


def read_line(line, book):
    """One line of an answer: ('brand', name), ('new', plain form, spelling) or None."""
    s = re.sub(r"[*_`#]", "", line)
    s = re.sub(r"^\s*(?:[-•–—·]\s*|\(?\d{1,2}[.):]\s+|\d{1,2}\s*-\s+)+", "", s).strip()
    if not s or (s.endswith(":") and len(s.split()) > 3):
        return None
    for piece in (s, re.split(r"\s+[-–—]\s+|:\s|\s*\(", s)[0]):
        if plain(piece) in book:
            return ("brand", book[plain(piece)])
    head = re.split(r"\s+[-–—]\s+|:\s|\s*\(", s)[0].strip(" .,;")
    words = plain(head).split()
    for n in range(len(words), 0, -1):
        if " ".join(words[:n]) in book:
            return ("brand", book[" ".join(words[:n])])
    if not words or (len(words) > 2 and SENTENCE.search(" ".join(words))) or NO_BRAND.match(" ".join(words)) or len(words) > 6:
        return None
    return ("new", " ".join(words), head)


def read_answer(text, book):
    lines = [x for x in text.splitlines() if x.strip()]
    if len(lines) == 1 and lines[0].count(",") >= 2:
        lines = re.split(r",\s*(?:and\s+)?", lines[0])
    got = []
    for x in lines:
        r = read_line(x, book)
        if r and all(r[:2] != g[:2] for g in got):
            got.append(r)
    return got[:5]


def answered(r):
    s, m = str(r.get("served_model") or ""), re.escape(r["model_requested"])
    return bool((r.get("text") or "").strip()) and not r.get("error") and r.get("status", "ok") == "ok" and \
        bool(re.fullmatch(rf"(models/)?{m}(-\d{{8}}|-\d{{4}}-\d\d-\d\d)?", s))


def joined_as(c, name, join):
    # The brand a new name was joined to; the longest opening of the name that the list of joins holds. None: not in the list.
    w = name.split()
    w = w[1:] if w[:1] == ["the"] and len(w) > 1 else w
    return next((join[c, " ".join(w[:n])] for n in range(len(w), 0, -1) if (c, " ".join(w[:n])) in join), None)


def load(raw, names=None, joins=None, read=None):
    """-> data for study(), and the new names met. Without `read` this program reads the answers itself."""
    book = load_names(names) if names else {}
    join = {}
    if joins:
        with open(joins, encoding="utf-8", newline="") as f:
            join = {(r["category"], plain(r["name"])): r["brand"].strip() for r in csv.DictReader(f)}      # an empty brand takes the line out
    given = {}
    if read and str(read).endswith(".csv"):                # the study's data/v80_coded.csv, joins applied here by its own keys ("~" + plain name)
        as_is = {}
        if joins:
            with open(joins, encoding="utf-8", newline="") as f:
                as_is = {(r["category"], "~" + r["name"].lstrip("~")): r["brand"] for r in csv.DictReader(f)}
        with open(read, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                b = [as_is.get((r["category"], x), x) for x in r["brands"].split("|") if x]
                given[r["category"], r["question"], r["model"]] = [x for x in dict.fromkeys(b) if x]
    elif read:
        for l in open(read, encoding="utf-8"):
            r = json.loads(l)
            given[r["substrate"], r["probe_id"], r["model"]] = r["brands"]
    data, seen, spelled, hold = defaultdict(lambda: defaultdict(dict)), set(), defaultdict(Counter), []
    for l in open(raw, encoding="utf-8"):
        if not l.strip():
            continue
        r = json.loads(l)
        s, m, c = r["frame_id"], r["model_requested"], r["substrate"]
        if s not in SETS or m not in MODELS:
            continue
        k = int(r["probe_id"].rsplit("-", 1)[1])
        data[c][s, k]
        if not answered(r) or (c, s, k, m) in seen:
            continue
        seen.add((c, s, k, m))
        if read:
            data[c][s, k][m] = set(given[c, r["probe_id"], m][:5])
            continue
        brands = set()
        for g in read_answer(r["text"], book.get(c, {})):
            if g[0] == "brand":
                brands.add(g[1])
            elif joined_as(c, g[1], join) is not None:
                if joined_as(c, g[1], join):
                    brands.add(joined_as(c, g[1], join))
            else:
                spelled[c, g[1]][g[2]] += 1
                brands.add(("new", c, g[1]))
        data[c][s, k][m] = brands
    show = {k: min(v, key=lambda x: (-v[x], x)) for k, v in spelled.items()}
    for c in data:
        for q in data[c]:
            data[c][q] = {m: {show[b[1:]] if isinstance(b, tuple) else b for b in v} for m, v in data[c][q].items()}
    return {c: dict(v) for c, v in data.items()}, sorted((c, show[c, n]) for c, n in show)


def everything(data, marked=()):
    runs = {"main": study(data), "writers_differ_0.125": study(data, writer=TWICE), "without_marked_brands": study(data, no_brands=set(marked)),
            "without_own_makers_questions": study(data, own_maker_out=True)}
    runs |= {f"without_model_{m}": study(data, no_model=m) for m in MODELS}
    return runs | {f"without_set_{s}": study(data, no_set=s) for s in SETS}


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for x, need in (("raw", True), ("names", True), ("ties", False), ("joins", False), ("read", False), ("out", True)):
        a.add_argument("--" + x, required=need)
    a.add_argument("--as-locked", action="store_true", help="take the locked scorer's readings where the registration leaves room")
    a = a.parse_args()
    if a.as_locked:
        READ.update(ALL_LOCKED)
    data, new = load(a.raw, a.names, a.joins, a.read)
    marked = set()
    if a.ties:
        with open(a.ties, encoding="utf-8", newline="") as f:
            marked = {r["brand"] for r in csv.DictReader(f)}
    runs = everything(data, marked)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump({"new_names": new, "runs": runs}, f, ensure_ascii=False, indent=1, default=lambda x: float(x) if isinstance(x, F) else str(x))
    r = runs["main"]
    for h in ("H_NumberOne", "H_One"):
        print(h, r[h])
    print("check", {k: float(v) if isinstance(v, F) else v for k, v in r["check"].items()})
    for c, x in r["categories"].items():
        print(f"{c:11s}", x.get("left_out") or f"top {x['top_shown']}  named most: {x['named_most_shown'] or 'No clear number one'}")


if __name__ == "__main__":
    main()
