#!/usr/bin/env python3
"""score_v0_80.py -- the brands AI names, December 2026: reads the answers and applies the registered rules. No random draw anywhere.

  --served   which model answered, before anything is coded
  --code     data/v80_coded.csv from the raw file, and data/v80_names_to_join.txt: every name that isn't in the file of spellings, in
             alphabetical order, without counts, so that spellings are joined before anybody knows who leads
  --run      data/v80_verdicts.json, data/table_v0_80.csv and .md (once). Joins of spellings, if any, are read from data/joins_v0_80.csv
             (category,name,brand; an empty brand means that the name is no brand), committed before this step
"""
import csv
import json
import re
import sys
from collections import Counter, defaultdict

import numpy as np

import config_v0_80 as K
import groups_v0_80 as G
import names_v0_80 as N

RAW, CODED = K.DATA / "v80_raw.jsonl", K.DATA / "v80_coded.csv"
JOINS, OUT = K.DATA / "joins_v0_80.csv", K.DATA / "v80_verdicts.json"
CUT = re.compile(r"max_tokens|max_output|length", re.I)
NOTE = ("Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon answered 48 questions a category, asked once each through the developer services, in US English, with web search off. The share is the part of the answers "
        "that name the brand. We asked for five names each time. Our earlier tables counted free answers, and hotel chains of one owner together, so the shares can't be compared with them. Some questions asked for the best or for a recommendation, others didn't. "
        "The numbers describe these answers. They say nothing about quality or sales, and shares of two categories can't be compared. Brand names belong to their owners. No brand paid for, asked for or approved this page.")
TOP = "The brands level with the most named one stand first, in alphabetical order: our 48 questions can't separate them. The others follow by share. No places are given to them: two neighbors there often can't be told apart."


def probes():
    return [json.loads(x) for x in (K.PREREG / "probes_v0_80.jsonl").read_text(encoding="utf-8").splitlines()]


def served_ok(r):
    return bool(re.fullmatch(rf"(models/)?{re.escape(r['model_requested'])}(-\d{{8}}|-\d{{4}}-\d{{2}}-\d{{2}})?", str(r.get("served_model") or "")))


def code_rows(raw, qs):
    """One row a usable answer. Answers of another model are left out and counted."""
    where, best, wrong, out = {p["probe_id"]: p for p in qs}, {}, [], []
    for r in raw:
        if r.get("status") == "ok" and (r.get("text") or "").strip() and not r.get("error"):
            if served_ok(r):
                best[r["call_id"]] = r
            else:
                wrong.append(r["call_id"])
    for c, r in sorted(best.items()):
        p = where[r["probe_id"]]
        cat = p["substrate"]
        got = [(b, b) for b in sorted(N.in_text(r["text"], cat))] if p["frame_id"] in ("six", "six5") else N.code(r["text"], cat)
        out.append({"call_id": c, "category": cat, "set": p["frame_id"], "question": p["probe_id"], "model": r["model_requested"], "brands": "|".join(b for b, _ in got),
                    "lines": "|".join(x.replace("|", "/")[:60] for _, x in got), "cut_short": int(bool(CUT.search(str(r.get("finish_reason") or ""))))})
    return out, wrong


def joined(rows, joins):
    """Applies the joins of spellings; a brand still counts once an answer."""
    return [{**r, "brands": "|".join(b for b in dict.fromkeys(joins.get((r["category"], x), x) for x in r["brands"].split("|") if x) if b)} for r in rows]


def cube(rows, cat, sets):
    """-> brands, y (brand x question x model), the set of each question. A question counts if all three models answered it."""
    mine = [r for r in rows if r["category"] == cat and r["set"] in sets]
    got = {(r["question"], r["model"]): [b for b in r["brands"].split("|") if b] for r in mine}
    which = {r["question"]: r["set"] for r in mine}
    qs = [q for q in sorted(which) if all((q, m) in got for m in K.MODELS)]
    names = sorted({b for q in qs for m in K.MODELS for b in got[(q, m)]})
    y, at = np.zeros((len(names), len(qs), len(K.MODELS))), {b: i for i, b in enumerate(names)}
    for j, q in enumerate(qs):
        for k, m in enumerate(K.MODELS):
            for b in got[(q, m)]:
                y[at[b], j, k] = 1
    return names, y, np.array([list(sets).index(which[q]) for q in qs])


def tests(Y):
    """The tests over the usable categories. Y: {category: (names, y, sets)}"""
    fav = {c: G.most_named(y, s) for c, (_, y, s) in Y.items()}
    ok = len(Y) >= K.MIN_CATEGORIES
    one = {c: G.number_one(y, s) for c, (_, y, s) in Y.items()}
    s, slo, shi = G.interval(list(one.values()))
    mix = {c: G.number_one(y, G.mixed(q)) for c, (_, y, q) in Y.items()}
    x, xlo, xhi = G.interval([one[c] - mix[c] for c in Y])
    h = np.array([G.holds(y, s) for _, y, s in Y.values()])
    m, lo, hi = G.interval(h[:, 0])
    d, dlo, _ = G.interval(h[:, 0] - h[:, 1])
    o, olo, ohi = G.interval([G.one_ai(y) for _, y, _ in Y.values()])
    return {"H_NumberOne": {"same_first": s, "low": slo, "high": shi, "by_category": {c: round(v, 3) for c, v in one.items()}, "label": G.label(slo, shi, K.NUMBER_ONE) if ok else "UNDETERMINED"},
            "mixed_writers": {"same_first": float(np.mean(list(mix.values()))), "difference": x, "low": xlo, "high": xhi},
            "clear_firsts": {"count": sum(v is not None for v in fav.values()), "categories": len(Y), "by_category": {c: Y[c][0][b] if b is not None else None for c, b in fav.items()}},
            "check_holds": {"held": m, "low": lo, "high": hi, "by_luck": float(h[:, 1].mean()), "above_luck_low": dlo, "by_category": {c: round(float(x), 3) for c, x in zip(Y, h[:, 0])}, "label": G.label_holds(lo, hi, d, dlo, float(h[:, 1].mean()), K.HOLDS) if ok else "UNDETERMINED"},
            "H_One": {"share": o, "low": olo, "high": ohi, "label": G.label(olo, ohi, K.ONE) if ok else "UNDETERMINED"}}


def plain(b):
    """One key for a brand in every category, whether it is in the file of spellings or not."""
    return "".join(N.words(b.lstrip("~")))


def marks():
    """{plain name: (mark, what and when)}. A brand carries its mark in any category."""
    return {plain(r["brand"]): (r["mark"], r["what_and_when"]) for r in read(K.PREREG / "ties_v0_80.csv")}


def show(b, spelled=None):
    """A name outside the file is printed in the spelling the answers use most."""
    return (spelled or {}).get(b) or (b[1:].title() if b.startswith("~") else b)


def spellings(rows, joins=None):
    """{(category, "~plain name"): the spelling used most, the first in the alphabet if level}"""
    n = defaultdict(Counter)
    for r in rows:
        if r["set"] in K.SETS and r["brands"]:
            for b, x in zip(r["brands"].split("|"), r["lines"].split("|")):
                b = (joins or {}).get((r["category"], b), b)
                if b.startswith("~"):
                    n[(r["category"], b)][x] += 1
    return {k: min(c, key=lambda x: (-c[x], x)) for k, c in n.items()}


def table(Y, ties, spelled=None):
    out = []
    for c, (names, y, s) in Y.items():
        p, fav, top, word = G.rates(y), G.most_named(y, s), G.first_group(y, s), {b: show(b, {k[1]: v for k, v in (spelled or {}).items() if k[0] == c}) for b in names}
        for i in sorted(range(len(names)), key=lambda i: (i not in top, 0 if i in top else -round(p[i], 9), word[names[i]].lower())):
            out.append({"category": c, "level_at_the_top": int(i in top), "brand": word[names[i]], "tie": ties.get(plain(names[i]), ("", ""))[0], "tie_what_and_when": ties.get(plain(names[i]), ("", ""))[1], "answers_naming": int(round(y[i].sum())), "answers": y[i].size, "share_pct": round(100 * p[i], 1),
                        **{m: round(100 * y[i, :, k].mean(), 1) for k, m in enumerate(K.MODELS)}, **{f"set_{a}": round(100 * y[i][s == j].mean(), 1) if (s == j).any() else "" for j, a in enumerate(K.SETS)}, "named_most": int(i == fav)})
    return out


def printed(tests):
    """The categories that may show who is at the top. None if the check fails; not those whose own value is under the bar."""
    h = tests["check_holds"]
    return [c for c, x in h["by_category"].items() if x >= K.HOLDS_HERE] if h["label"] == "CONFIRMED" else []


def markdown(T, usable, top):
    L = ["# The brands three AI models named, by category", "", NOTE, "", TOP if top else "The check for printing failed (section 4 of the registration), so no category shows who is at the top. The brands stand in alphabetical order.", ""]
    for c in usable:
        R = [r for r in T if r["category"] == c]
        placed = [r for r in R if r["share_pct"] >= 100 * G.FLOOR - 0.05 or r["level_at_the_top"]]
        line = "| {brand}{tie} | {answers_naming} of {answers} | {share_pct:.0f}% |"
        L += [f"## {K.CATEGORIES[c][0]}", ""]
        if c in top:
            first, rest = [r for r in placed if r["level_at_the_top"]], [r for r in placed if not r["level_at_the_top"]]
            fav, n = [r for r in R if r["named_most"]], R[0]["answers"]
            L += [f"**Named most in our {n} answers: {fav[0]['brand']}, {fav[0]['answers_naming']}. The next one, {rest[0]['answers_naming'] if rest else 0}.**" if fav else
                  f"**{first[0]['brand']} is ahead, and it doesn't pass our four rules for \"named most\".**" if len(first) == 1 else "**No clear number one.**", "", "| Level at the top | Named in | Share |", "|---|---|---|"]
            L += [line.format(**r) for r in first] + (["", "| The others | Named in | Share |", "|---|---|---|"] + [line.format(**r) for r in rest] if rest else [])
        else:
            L += ["**We show no top here: it changed too often when one set of questions was left out.**" if top else "", "", "| In alphabetical order | Named in | Share |", "|---|---|---|"]
            L += [line.format(**r) for r in sorted(placed, key=lambda r: r["brand"].lower())]
        L += [""] + [f"{r['tie']} {r['brand']}: {r['tie_what_and_when']}." for r in placed if r["tie"]]
        L += ["", f"{len(R) - len(placed)} more brands were named in under 10% of the answers. They are in the data file.", ""]
    return "\n".join(L)


def bridge(rows, Y):
    """Description only. Today's six as they are, the six with this study's ending, and the 48: the five brands named most in each."""
    out = {}
    for c in [c for c in K.BRIDGE if c in Y]:
        got = {"48": dict(zip(Y[c][0], G.rates(Y[c][1])))}
        for s in ("six", "six5"):
            a, y, _ = cube(rows, c, [s])
            got[s] = dict(zip(a, G.rates(y))) if y.size else {}
        out[c] = {k: [f"{show(b)} {100 * p:.0f}%" for b, p in sorted(g.items(), key=lambda z: (-z[1], z[0]))[:5]] for k, g in got.items()}
    return out


def own_out(Y):
    """Every answer that a model gave to a question from its own maker is left out; the share is the mean of the other models' answers."""
    out = {}
    for c, (a, y, q) in Y.items():
        z = y.copy()
        for k, m in enumerate(K.MODELS):
            z[:, np.isin(q, [K.SETS.index(s) for s in K.OWN_SETS[m]]), k] = np.nan
        out[c] = (a, np.nanmean(z, axis=2, keepdims=True), q)
    return out


def alone(Y, spelled):
    """Description: in each category the brand with the largest distance between one model and the higher of the two others."""
    out = {}
    for c, (a, y, _) in Y.items():
        m = y.mean(axis=1)
        gap = np.stack([m[:, k] - np.delete(m, k, axis=1).max(axis=1) for k in range(m.shape[1])], 1)
        i, k = np.unravel_index(np.argmax(np.round(gap, 9)), gap.shape)
        out[c] = {"brand": show(a[i], {x[1]: v for x, v in spelled.items() if x[0] == c}), "model": K.MODELS[k], "shares": {n: round(float(100 * m[i, j]), 1) for j, n in enumerate(K.MODELS)}}
    return out


def score(rows, ties=None, spelled=None):
    main = [r for r in rows if r["set"] in K.SETS]
    n = Counter((r["category"], r["model"]) for r in main)
    usable = [c for c in K.CATEGORIES if all(n[(c, m)] >= K.MIN_ANSWERED * K.N_MAIN for m in K.MODELS)]
    Y = {c: cube(main, c, K.SETS) for c in usable}
    if len(Y) < 2:
        return {"usable_categories": usable, "tests": None}, [], usable
    v = {"usable_categories": usable, "left_out": [c for c in K.CATEGORIES if c not in usable], "tests": tests(Y), "answers_without_a_name": dict(Counter(r["category"] for r in main if not r["brands"])),
         "cut_short": sum(int(r["cut_short"]) for r in rows), "one_model_alone": alone(Y, spelled or {}), "sensitivity": {}, "bridge": bridge(rows, Y)}
    for k, m in enumerate(K.MODELS):
        v["sensitivity"][f"without {m}"] = tests({c: (a, np.delete(y, k, axis=2), q) for c, (a, y, q) in Y.items()})
    for j, a in enumerate(K.SETS):
        v["sensitivity"][f"without the questions of set {a}"] = tests({c: (b, y[:, q != j], q[q != j]) for c, (b, y, q) in Y.items()})
    v["sensitivity"]["without a model's answers to its own maker's questions"] = {k: x for k, x in tests(own_out(Y)).items() if k != "H_One"}
    marked = {c: (a, y, q, [i for i, b in enumerate(a) if plain(b) not in (ties or {})]) for c, (a, y, q) in Y.items()}
    v["sensitivity"]["without the marked brands"] = tests({c: ([a[i] for i in k], y[k], q) for c, (a, y, q, k) in marked.items()})
    v["sensitivity"]["first group if authors differ twice as much"] = {c: [show(a[i]) for i in G.first_group(y, q, 0.125)] for c, (a, y, q) in Y.items()}
    return v, table(Y, ties or {}, spelled), usable


def read(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(p, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def to_join(rows):
    new = defaultdict(set)
    for r in rows:
        new[r["category"]] |= {b[1:] for b in r["brands"].split("|") if b.startswith("~")}
    return "\n".join(f"[{c}]\n" + "\n".join(sorted(new[c])) for c in K.CATEGORIES) + "\n"


def main(a):
    if a not in (["--served"], ["--code"], ["--run"]):
        sys.exit(__doc__)
    from lock_v0_80 import lock_commit
    lock_commit()
    if a != ["--run"]:
        raw = [json.loads(x) for x in RAW.read_text(encoding="utf-8").splitlines() if x.strip()]
    if a == ["--served"]:
        for k, n in sorted(Counter((r["model_requested"], str(r.get("served_model")), r["status"]) for r in raw).items()):
            print(*k, n)
        return
    if a == ["--code"]:
        rows, wrong = code_rows(raw, probes())
        write(CODED, rows)
        (K.DATA / "v80_names_to_join.txt").write_text(to_join(rows), encoding="utf-8")
        print(len(rows), "answers read;", len(wrong), "of another model left out;", sum(not r["brands"] for r in rows), "name nobody")
        return
    if OUT.exists():
        sys.exit("REFUSED: the result exists. It is scored once")
    joins = {(r["category"], "~" + r["name"].lstrip("~")): r["brand"] for r in read(JOINS)} if JOINS.exists() else {}
    ties = marks()
    rows = read(CODED)
    v, T, usable = score(joined(rows, joins), ties, spellings(rows, joins))
    OUT.write_text(json.dumps(v, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if v["tests"]:
        write(K.DATA / "table_v0_80.csv", T)
        (K.DATA / "table_v0_80.md").write_text(markdown(T, usable, printed(v["tests"])), encoding="utf-8")
        for k in ("H_NumberOne", "H_One", "check_holds"):
            print(k, v["tests"][k]["label"])


if __name__ == "__main__":
    main(sys.argv[1:])
