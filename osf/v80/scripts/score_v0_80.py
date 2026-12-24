#!/usr/bin/env python3
"""score_v0_80.py -- the brands AI names, December 2026: reads the answers and applies the registered rules. No random draw anywhere.

  --served   which model answered, before anything is coded
  --code     data/v80_coded.csv from the raw file, and data/v80_names_to_join.txt: every name that isn't in the file of spellings, in
             alphabetical order, without counts, so that spellings are joined before anybody knows who leads
  --run      data/v80_verdicts.json, data/table_v0_80.csv and .md (once). Joins of spellings, if any, are read from data/joins_v0_80.csv
             (category,name,brand), committed before this step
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
        "that name the brand. Brands in one group can't be told apart, and inside a group they stand in alphabetical order. The numbers describe these answers. They say nothing about quality or sales, and shares of two categories can't be compared.")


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
        got = [(b, b) for b in sorted(N.in_text(r["text"], cat))] if p["frame_id"] == "six" else N.code(r["text"], cat)
        out.append({"call_id": c, "category": cat, "set": p["frame_id"], "question": p["probe_id"], "model": r["model_requested"], "brands": "|".join(b for b, _ in got),
                    "lines": "|".join(x.replace("|", "/")[:60] for _, x in got), "cut_short": int(bool(CUT.search(str(r.get("finish_reason") or ""))))})
    return out, wrong


def joined(rows, joins):
    """Applies the joins of spellings; a brand still counts once an answer."""
    return [{**r, "brands": "|".join(dict.fromkeys(joins.get((r["category"], x), x) for x in r["brands"].split("|") if x))} for r in rows]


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
    """The three tests over the usable categories. Y: {category: (names, y, sets)}"""
    n = len(Y)
    fav = {c: G.most_named(y, s) for c, (_, y, s) in Y.items()}
    k = sum(v is not None for v in fav.values())
    ok = n >= K.MIN_CATEGORIES
    h = np.array([G.holds(y, s) for _, y, s in Y.values()])
    m, lo, hi = G.interval(h[:, 0])
    d, dlo, _ = G.interval(h[:, 0] - h[:, 1])
    o, olo, ohi = G.interval([G.one_ai(y) for _, y, _ in Y.values()])
    return {"H_Favorite": {"clear": k, "categories": n, "label": "UNDETERMINED" if not ok else "CONFIRMED" if k >= K.FAVORITE_YES * n else "FALSIFIED" if k <= K.FAVORITE_NO * n else "UNDETERMINED",
                           "by_category": {c: Y[c][0][b] if b is not None else None for c, b in fav.items()}},
            "H_Holds": {"held": m, "low": lo, "high": hi, "by_luck": float(h[:, 1].mean()), "above_luck_low": dlo, "by_category": {c: round(float(x), 3) for c, x in zip(Y, h[:, 0])}, "label": G.label_holds(lo, hi, d, dlo, float(h[:, 1].mean()), K.HOLDS) if ok else "UNDETERMINED"},
            "H_One": {"share": o, "low": olo, "high": ohi, "label": G.label(olo, ohi, K.ONE) if ok else "UNDETERMINED"}}


def show(b):
    return b[1:].title() if b.startswith("~") else b


def table(Y, ties):
    out = []
    for c, (names, y, s) in Y.items():
        p, fav = G.rates(y), G.most_named(y, s)
        rank = {b: g + 1 for g, bs in enumerate(G.groups(y, s)) for b in bs}
        for i in sorted(range(len(names)), key=lambda i: (rank.get(i, 999), 0 if i in rank else -p[i], show(names[i]).lower())):
            out.append({"category": c, "group": rank.get(i, ""), "brand": show(names[i]), "tie": ties.get((c, names[i]), ""), "answers_naming": int(round(y[i].sum())), "answers": y[i].size, "share_pct": round(100 * p[i], 1),
                        **{m: round(100 * y[i, :, k].mean(), 1) for k, m in enumerate(K.MODELS)}, **{f"set_{a}": round(100 * y[i][s == j].mean(), 1) if (s == j).any() else "" for j, a in enumerate(K.SETS)}, "named_most": int(i == fav)})
    return out


def markdown(T, usable, groups=True):
    """groups=False if H_Holds isn't confirmed: then no place is printed, only the counts in alphabetical order."""
    L = ["# The brands three AI models named, by category", "", NOTE if groups else NOTE.replace(" Brands in one group can't be told apart, and inside a group they stand in alphabetical order.", " The order didn't hold when somebody else's questions were asked, so no places are printed."), ""]
    for c in usable:
        R = [r for r in T if r["category"] == c]
        fav, first, placed = [r["brand"] for r in R if r["named_most"]], [r["brand"] for r in R if r["group"] == 1], [r for r in R if r["group"] != ""]
        L += [f"## {K.CATEGORIES[c][0]}", ""]
        if groups:
            L += [f"**Named most: {fav[0]}**" if fav else f"**First, with less than ten points or too few models or sets behind it: {first[0]}**" if len(first) == 1 else f"**No clear first.** Level at the top: {', '.join(first)}", "", "| Group | Brand | Named in | Share |", "|---|---|---|---|"]
            L += [f"| {r['group']} | {r['brand']}{r['tie']} | {r['answers_naming']} of {r['answers']} | {r['share_pct']:.0f}% |" for r in placed]
        else:
            L += ["| Brand | Named in | Share |", "|---|---|---|"] + [f"| {r['brand']}{r['tie']} | {r['answers_naming']} of {r['answers']} | {r['share_pct']:.0f}% |" for r in sorted(placed, key=lambda r: r["brand"].lower())]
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


def score(rows, ties=None):
    main = [r for r in rows if r["set"] in K.SETS]
    n = Counter((r["category"], r["model"]) for r in main)
    usable = [c for c in K.CATEGORIES if all(n[(c, m)] >= K.MIN_ANSWERED * K.N_MAIN for m in K.MODELS)]
    Y = {c: cube(main, c, K.SETS) for c in usable}
    if len(Y) < 2:
        return {"usable_categories": usable, "tests": None}, [], usable
    v = {"usable_categories": usable, "left_out": [c for c in K.CATEGORIES if c not in usable], "tests": tests(Y), "answers_without_a_name": dict(Counter(r["category"] for r in main if not r["brands"])),
         "cut_short": sum(int(r["cut_short"]) for r in rows), "sensitivity": {}, "bridge": bridge(rows, Y)}
    for k, m in enumerate(K.MODELS):
        v["sensitivity"][f"without {m}"] = tests({c: (a, np.delete(y, k, axis=2), q) for c, (a, y, q) in Y.items()})
    for j, a in enumerate(K.SETS):
        v["sensitivity"][f"without the questions of set {a}"] = tests({c: (b, y[:, q != j], q[q != j]) for c, (b, y, q) in Y.items()})
    marked = {c: (a, y, q, [i for i, b in enumerate(a) if (c, b) not in (ties or {})]) for c, (a, y, q) in Y.items()}
    v["sensitivity"]["without the marked brands"] = tests({c: ([a[i] for i in k], y[k], q) for c, (a, y, q, k) in marked.items()})
    v["sensitivity"]["first group if authors differ twice as much"] = {c: [show(a[i]) for i in G.first_group(y, q, 0.125)] for c, (a, y, q) in Y.items()}
    return v, table(Y, ties or {}), usable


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
    ties = {(r["category"], r["brand"]): r["mark"] for r in read(K.PREREG / "ties_v0_80.csv")}
    v, T, usable = score(joined(read(CODED), joins), ties)
    OUT.write_text(json.dumps(v, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if v["tests"]:
        write(K.DATA / "table_v0_80.csv", T)
        (K.DATA / "table_v0_80.md").write_text(markdown(T, usable, v["tests"]["H_Holds"]["label"] == "CONFIRMED"), encoding="utf-8")
        for k, x in v["tests"].items():
            print(k, x["label"])


if __name__ == "__main__":
    main(sys.argv[1:])
