#!/usr/bin/env python3
"""second_score_v0_81.py -- the second scoring program of study v0.81 (does DeepSeek name the same brands?).

It follows sections 3 and 4 of PRE_REGISTRATION_v0_81.md and imports nothing from the study. Products of names are counted pair by pair, as the
text says it, with no shortcut; counts and shares are exact fractions. Its author, a session of Claude, had read the study's own scorer before
writing it. So it can find slips of arithmetic and of bookkeeping, and it is no blind reading of the text.

  python second_score_v0_81.py --study OSF_V81_FOLDER --v80-joins FILE --out DIR
        reads data/v81_coded.csv, data/joins_v0_81.csv, prereg/owners_v0_81.csv, data/owners_added_v0_81.csv (if there) and compares its own
        figures with data/v81_verdicts.json and the two tables. Exit 0: the same everywhere. Exit 1: a difference, and nothing is published.
        Then every open place in the text is read the other way, one at a time, and the program prints what that changes.

The study's result is never changed by this program. OPEN lists the places where the text leaves room."""
import argparse
import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import isfinite, sqrt
from pathlib import Path

from scipy.stats import t as student

US = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
DS = "deepseek-flash"
FOUR = US + (DS,)
SETS = ("grid", "claude", "openai", "google")
CATEGORIES = ("skincare makeup shampoo toothpaste mattresses cookware luggage running jeans jackets coffee dogfood hotels airlines insurance chocolate").split()
BAR, SAME, NEED_Q, NEED_C, MUCH = 0.05, 0.50, 43, 14, F(1, 5)
OPEN = {
    "both_silent": "Asked twice, DeepSeek names nobody both times. The study counts that as the same (1). Other reading: the question says nothing and is left out",
    "steady_everywhere": "The share of the same names is averaged over the categories that count. Other reading: over all 16",
    "keep_the_cut": "With a US model left out, the study cuts the answers again to the shortest of the three AIs left. Other reading: the cut of the four stays",
    "lone_before_cut": "Names that one AI alone gives are taken out after the answers are cut. Other reading: before",
    "second_all": "In the test with the second answers a category needs 43 questions there too. Other reading: the categories of the main test stay",
    "lone_in_full": "Best case for spelling: a name is DeepSeek's alone if no other AI gives it in the cut answers. Other reading: in the full lists",
}


# ---------------------------------------------------------------- reading the files
def rows(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def joins(p):
    return {(r["category"], r["name"].lstrip("~")): r["brand"] for r in rows(p)}


def load(coded, *join):
    """{category: {question: {(ai, run): [names in order]}}}, the set of each question, and the free answers. Earlier files of joins win."""
    data, where, free = defaultdict(lambda: defaultdict(dict)), {}, defaultdict(list)
    for r in coded:
        names = []
        for b in r["brands"].split("|"):
            if b.startswith("~"):
                b = next((j[r["category"], b[1:]] for j in join if (r["category"], b[1:]) in j), b)
            if b and b not in names:
                names.append(b)
        if r["set"] in SETS:
            data[r["category"]][r["question"]][r["ai"], int(r["run"])] = names
            where[r["question"]] = r["set"]
        elif r["set"] == "six" and r["run"] == "1":
            free[r["ai"]].append(int(r["words"]))
    return data, where, free


# ---------------------------------------------------------------- section 3
def cut(cat, ais, run=1, cut_with=None, drop=()):
    """[(question, {ai: list of names})], all lists as long as the shortest; a question to which one of the AIs names nobody is out."""
    out = []
    for q in sorted(cat):
        a = {m: cat[q].get((m, run if m == DS else 1)) for m in cut_with or ais}
        a = {m: None if v is None else [b for b in v if b not in drop] for m, v in a.items()}
        if all(a.values()):
            n = min(len(v) for v in a.values())
            out.append((q, {m: a[m][:n] for m in ais}))
    return out


def x(qs, a, b):
    """Mean over all ordered pairs of different questions p, q of the number of brands that a names in p and b names in q."""
    A, B = [frozenset(z[a]) for _, z in qs], [frozenset(z[b]) for _, z in qs]
    n = len(qs)
    return F(sum(len(A[i] & B[j]) for i in range(n) for j in range(n) if i != j), n * (n - 1)) if n > 1 else F(0)


def likeness(qs, ais=FOUR):
    own, out = {m: x(qs, m, m) for m in ais}, {}
    for a, b in combinations(ais, 2):
        d = float(own[a]) * float(own[b])
        out[frozenset((a, b))] = float(x(qs, a, b)) / sqrt(d) if own[a] > 0 and own[b] > 0 else float("nan")
    return out


def student95(v):
    n, m = len(v), sum(v) / len(v)
    h = float(student.ppf(0.975, n - 1)) * sqrt(sum((z - m) ** 2 for z in v) / (n - 1) / n)
    return m, m - h, m + h


def gap(L, odd):
    """Mean likeness of the pairs without `odd`, less the mean likeness of `odd` with the others."""
    with_, without = [v for k, v in L.items() if odd in k], [v for k, v in L.items() if odd not in k]
    return sum(without) / len(without) - sum(with_) / len(with_)


def test(T, same, enough=True, odd=DS):
    T = {c: L for c, L in T.items() if all(map(isfinite, L.values()))}
    if len(T) < 2:
        return {"label": "UNDETERMINED"}
    g = {c: gap(L, odd) for c, L in T.items()}
    m, lo, hi = student95(list(g.values()))
    near = {a: sum(sum(v for k, v in L.items() if a in k) / 3 for L in T.values()) / len(T) for a in FOUR}
    least = all(near[odd] < near[a] - 1e-9 for a in FOUR if a != odd)
    if not enough or len(T) < NEED_C:
        label = "UNDETERMINED"
    elif lo > 0 and m >= BAR and least and same >= SAME:
        label = "CONFIRMED"
    else:
        label = "FALSIFIED" if hi < BAR else "UNDETERMINED"
    return {"gap": m, "low": lo, "high": hi, "label": label, "least": least, "near": near, "by_category": g}


def twice(cat, other):
    v = []
    for q in cat.values():
        a, b = q.get((DS, 1)), q.get((DS, 2))
        if a is None or b is None or (other and not a and not b):
            continue
        v.append(F(len(set(a) & set(b)), max(len(a), len(b))) if a or b else F(1))
    return sum(v) / len(v) if v else None


def best_case(cat, qs, in_full):
    """Each name outside the file that DeepSeek alone gives becomes the brand that the three name most ahead of DeepSeek, one after the other."""
    n, mine = len(qs), [list(a[DS]) for _, a in qs]
    three = Counter(b for _, a in qs for m in US for b in a[m])
    others = {b for q in cat.values() for (m, r), v in q.items() if m != DS for b in v} if in_full else set(three)
    count = Counter(b for v in mine for b in v)
    for w in sorted((b for b in count if b.startswith("~") and b not in others), key=lambda b: (-count[b], b)):
        now = Counter(b for v in mine for b in v)
        ahead = {b: F(three[b], 3 * n) - F(now[b], n) for b in three if b != w and not any(w in v and b in v for v in mine)}
        if ahead and max(ahead.values()) > 0:
            to = min(b for b in ahead if ahead[b] == max(ahead.values()))
            mine = [[to if b == w else b for b in v] for v in mine]
    return [(q, {**a, DS: v}) for (q, a), v in zip(qs, mine)]


def by_ai(pairs):
    who = defaultdict(set)
    for m, v in pairs:
        for b in v:
            who[b].add(m)
    return who


def score(data, where, other=()):
    """-> every number of section 3. `other`: the open places that are read the other way."""
    Q = {c: cut(data[c], FOUR) for c in CATEGORIES}
    use = [c for c in CATEGORIES if len(Q[c]) >= NEED_Q]
    enough = len(use) >= NEED_C
    again = {c: twice(data[c], "both_silent" in other) for c in (CATEGORIES if "steady_everywhere" in other else use)}
    again = {c: v for c, v in again.items() if v is not None}
    same = float(sum(again.values()) / len(again)) if again else 0.0
    T = {c: likeness(Q[c]) for c in use}
    out = {"use": use, "left_out": {c: len(Q[c]) for c in CATEGORIES if c not in use}, "same": same, "main": test(T, same, enough), "looks": {}, "without": {}, "us": {}}
    Q2 = {c: cut(data[c], FOUR, run=2) for c in use}
    out["looks"]["with_the_second_answers"] = test({c: likeness(q) for c, q in Q2.items() if len(q) >= (2 if "second_all" in other else NEED_Q)}, same, enough)
    for s in SETS:
        out["looks"][f"without the questions of set {s}"] = test({c: likeness([z for z in Q[c] if where[z[0]] != s]) for c in use}, same, enough)
    lone = {}
    for c in use:
        if "lone_before_cut" in other:
            who = by_ai((m, v) for q in data[c].values() for (m, r), v in q.items() if r == 1)
            lone[c] = cut(data[c], FOUR, drop={b for b, w in who.items() if len(w) == 1})
        else:
            who = by_ai((m, v) for _, a in Q[c] for m, v in a.items())
            lone[c] = [(q, {m: [b for b in v if len(who[b]) > 1] for m, v in a.items()}) for q, a in Q[c]]
    out["looks"]["without_names_that_one_ai_alone_gives"] = test({c: likeness(q) for c, q in lone.items()}, same, enough)
    out["looks"]["best_case_for_spelling"] = test({c: likeness(best_case(data[c], Q[c], "lone_in_full" in other)) for c in use}, same, enough)
    for m in US:
        left = tuple(a for a in FOUR if a != m)
        g = [gap(likeness(cut(data[c], left, cut_with=FOUR if "keep_the_cut" in other else left), left), DS) for c in use]
        out["without"][m] = dict(zip(("gap", "low", "high"), student95(g))) if len(g) > 1 else None
        out["us"][m] = test(T, 1.0, enough, odd=m)
    out["turns"] = [k for k, v in out["looks"].items() if v["label"] != "CONFIRMED"] + [f"without {m}" for m, v in out["without"].items() if not (v and v["low"] > 0 and v["gap"] >= BAR)] if out["main"]["label"] == "CONFIRMED" else []
    out["Q"], out["Q2"] = Q, Q2
    return out


# ---------------------------------------------------------------- section 4
def rates(qs, m):
    return {b: F(n, len(qs)) for b, n in Counter(b for _, a in qs for b in a[m]).items()}


def five(r):
    """{brand: 1, or the part of a place at the fifth}"""
    v = sorted(r.values(), reverse=True)
    if len(v) <= 5:
        return {b: F(1) for b in r}
    over, level = [b for b in r if r[b] > v[4]], [b for b in r if r[b] == v[4]]
    return {b: F(1) for b in over} | {b: F(5 - len(over), len(level)) for b in level}


def key(b):
    s = unicodedata.normalize("NFKD", b.lstrip("~").replace("\u2019", "'").replace("ø", "o").replace("Ø", "O"))
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if not unicodedata.combining(c)).lower().replace("&", "and"))


def described(data, r, free, owners):
    out, use = {"five": {}, "far": {}, "owners": {}, "length": {}, "unlisted": {}}, r["use"]
    R = {c: {m: rates(r["Q"][c], m) for m in FOUR} for c in use}
    for a, b in combinations(FOUR, 2):
        shared = [sum(min(five(R[c][a]).get(z, F(0)), w) for z, w in five(R[c][b]).items()) for c in use]
        out["five"][f"{a} and {b}"] = float(sum(shared) / (5 * len(use))) if use else None
    second = {c: rates(r["Q2"][c], DS) if r["Q2"][c] else {} for c in use}

    def far(m, both):
        n = []
        for c in use:
            if both and not r["Q2"][c]:
                continue
            for b in sorted({b for a in FOUR for b in R[c][a]}):
                mine = [R[c][m].get(b, F(0))] + ([second[c].get(b, F(0))] if both else [])
                rest = [R[c][a].get(b, F(0)) for a in FOUR if a != m]
                if min(mine) - max(rest) >= MUCH or min(rest) - max(mine) >= MUCH:
                    n.append((c, b))
        return n
    out["far"] = {m: len(far(m, False)) for m in FOUR}
    out["far_list"] = far(DS, True)
    kind = {(o["category"], key(o["brand"])): o["kind"] for o in owners}
    lists = {m: [(c, b) for c in use for q in data[c].values() for b in q.get((m, 1), [])] for m in FOUR}
    who = defaultdict(set)
    for m in FOUR:
        for z in lists[m]:
            who[z].add(m)
    for m in FOUR:
        n, k = len(lists[m]), Counter(kind[c, key(b)] for c, b in lists[m] if (c, key(b)) in kind)
        out["owners"][m] = {"names": n, "by_kind": dict(k), "share_pct": round(100 * sum(k.values()) / n, 2) if n else None}
        out["unlisted"][m] = round(100 * sum(b.startswith("~") and len(who[c, b]) == 1 for c, b in lists[m]) / n, 2) if n else None
        every = [q[m, 1] for c in data for q in data[c].values() if (m, 1) in q]
        out["length"][m] = {"names_an_answer": round(sum(map(len, every)) / len(every), 2) if every else None, "answers_without_a_name": sum(not v for v in every), "words_in_a_free_answer": round(sum(free[m]) / len(free[m])) if free[m] else None}
    out["table"] = {(c, b): [round(float(100 * R[c][m].get(b, F(0))), 1) for m in FOUR] for c in use for b in {b for m in FOUR for b in R[c][m]}}
    return out


# ---------------------------------------------------------------- side by side with the study's file
def same_number(a, b, tol=1e-9):
    return a is None and b is None or a is not None and b is not None and abs(a - b) <= tol


def compare(V, r, d, joined_too, table, far):
    bad = []

    def one(name, his, mine):
        if his.get("label") != mine["label"]:
            bad.append(f"LABEL {name}: study {his.get('label')}, second {mine['label']}")
        for k in ("gap", "low", "high"):
            if not same_number(his.get(k), mine.get(k)):
                bad.append(f"{name}, {k}: study {his.get(k)}, second {mine.get(k)}")
        for c, z in his.get("by_category", {}).items():
            if abs(z["gap"] - mine.get("by_category", {}).get(c, 9)) > 5.1e-4:
                bad.append(f"{name}, {c}: study {z['gap']}, second {mine.get('by_category', {}).get(c)}")
    if V["categories"] != r["use"] or V["left_out"] != r["left_out"]:
        return [f"categories: study {V['categories']} without {V['left_out']}, second {r['use']} without {r['left_out']}"]
    one("main test", V["H_Further"], r["main"])
    if "gap" in r["main"] and "gap" in V["H_Further"]:
        if V["H_Further"]["deepseek_is_the_least_alike"] != r["main"]["least"]:
            bad.append("who is the least alike differs")
        if not same_number(V["H_Further"]["same_names_when_asked_twice"], r["same"]):
            bad.append(f"same names asked twice: study {V['H_Further']['same_names_when_asked_twice']}, second {r['same']}")
        for m, z in zip(FOUR, V["H_Further"]["likeness_to_the_three_others"]):
            if not same_number(z, r["main"]["near"][m]):
                bad.append(f"likeness of {m} to the others: study {z}, second {r['main']['near'][m]}")
    for k, mine in r["looks"].items():
        one(k, V["without_the_questions_of_set"][k.rsplit(" ", 1)[1]] if k.startswith("without the questions") else V[k], mine)
    for m in US:
        his, mine = V["the_same_rule_for_each_us_model"].get(m), r["us"][m]
        if his is None and "gap" in mine:
            bad.append(f"same rule, {m}: the study has none")
        elif his:
            one(f"same rule, {m}", his, mine)
        his, mine = V["without_us_model"][m], r["without"][m]
        if (his is None) != (mine is None) or his and any(not same_number(his[k], mine[k]) for k in his):
            bad.append(f"without {m}: study {his}, second {mine}")
    one("with v0.80's joins too", V["with_v0_80s_joins_too"], joined_too)
    turns = r["turns"] + (["with v0.80's joins too"] if r["main"]["label"] == "CONFIRMED" != joined_too["label"] else [])
    if sorted(turns) != sorted(V["confirmed_but_turns_on"]):
        bad.append(f"LABEL turns on: study {V['confirmed_but_turns_on']}, second {turns}")
    for m in FOUR:
        his = {k: V["chinese_owners_and_origins"][m][k] for k in ("names", "by_kind", "share_pct")}
        for what, a, b in (("owners", his, d["owners"][m]), ("length", V["length"][m], d["length"][m]), ("unlisted", V["unlisted_names_of_one_ai_alone_pct"][m], d["unlisted"][m]),
                           ("far names", V["names_far_from_the_three_others"][m], d["far"][m])):
            if a != b:
                bad.append(f"{what}, {m}: study {a}, second {b}")
    for k, z in V["top_five_shared"].items():
        if not same_number(z["mean"], d["five"][k], 5.1e-4):
            bad.append(f"first five, {k}: study {z['mean']}, second {d['five'][k]}")
    his = {(t["category"], t["brand"]): [float(t[m]) for m in FOUR] for t in table}
    odd = [k for k in set(his) | set(d["table"]) if k not in his or k not in d["table"] or max(abs(a - b) for a, b in zip(his[k], d["table"][k])) > 0.101]
    if odd:
        bad.append(f"table: {len(odd)} rows differ, such as {sorted(odd)[:5]}")
    if sorted((t["category"], t["brand"]) for t in far) != sorted(d["far_list"]):
        bad.append("the list of far names differs")
    return bad


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--study", type=Path, required=True), a.add_argument("--v80-joins", type=Path, required=True), a.add_argument("--out", type=Path, required=True)
    a = a.parse_args()
    D, P = a.study / "data", a.study / "prereg"

    def opt(p):
        return rows(p) if p.exists() else []
    coded, mine, theirs = rows(D / "v81_coded.csv"), joins(D / "joins_v0_81.csv"), joins(a.v80_joins)
    V = json.loads((D / "v81_verdicts.json").read_text(encoding="utf-8"))
    data, where, free = load(coded, mine)
    r = score(data, where)
    d = described(data, r, free, rows(P / "owners_v0_81.csv") + opt(D / "owners_added_v0_81.csv"))
    too = score(*load(coded, mine, theirs)[:2])["main"]
    bad = compare(V, r, d, too, opt(D / "table_v0_81.csv"), opt(D / "far_names_v0_81.csv"))
    print("Second program:", r["main"]["label"], *(f"{k} {r['main'][k]:.4f}" for k in ("gap", "low", "high") if k in r["main"]), "| turns on:", r["turns"] or "nothing")
    print("AGREES with the study's scorer" if not bad else f"{len(bad)} DIFFERENCES. Publish nothing:")
    for z in bad:
        print("  ", z)
    other = {}
    for k, what in OPEN.items():
        o = score(data, where, (k,))
        ch = [f"main test {r['main']['label']} -> {o['main']['label']}"] if o["main"]["label"] != r["main"]["label"] else []
        ch += [f"{n}: {v['label']} -> {o['looks'][n]['label']}" for n, v in r["looks"].items() if o["looks"][n]["label"] != v["label"]]
        ch += [f"turns on: {r['turns']} -> {o['turns']}"] if o["turns"] != r["turns"] else []
        other[k] = {"place": what, "changes": ch, "main": {n: o["main"].get(n) for n in ("gap", "low", "high", "label")}, "same_names": o["same"], "without": o["without"]}
        print(f"Open place {k}:", "; ".join(ch) or "changes no label")
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "second_v0_81.json").write_text(json.dumps({"agrees": not bad, "differences": bad, "main": r["main"], "looks": r["looks"], "same_rule": r["us"], "without_us_model": r["without"], "with_v0_80s_joins_too": too,
                                                         "turns_on": r["turns"], "open_places": other}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
