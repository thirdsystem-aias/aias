#!/usr/bin/env python3
"""score_v0_81.py -- does DeepSeek name the same brands? Reads its answers and v0.80's with v0.80's own reader and applies the registered rule.
No random draw anywhere. No model and no person codes an answer.

  --served   which model answered, how many calls are answered, tokens and cost. No answer is shown
  --code     data/v81_coded.csv (the four AIs) and data/v81_names_to_join.txt: every name of any of the four that isn't in v0.80's file of
             spellings, in alphabetical order, without counts and without saying which AI gave it. v0.80's own joins stand beside the names
  --run      data/v81_verdicts.json and three tables (once). Reads data/joins_v0_81.csv (category,name,brand) and data/owners_added_v0_81.csv
             if they exist; both are committed before this step
"""
import csv
import hashlib
import io
import json
import subprocess
import sys
from collections import Counter, defaultdict

import numpy as np

import config_v0_81 as K
import likeness_v0_81 as L
import acquire_v0_81 as Q
import names_v0_80 as N
import score_v0_80 as S80

CODED, JOINS, OWNERS, OUT = K.DATA / "v81_coded.csv", K.DATA / "joins_v0_81.csv", K.DATA / "owners_added_v0_81.csv", K.DATA / "v81_verdicts.json"
D = K.MODEL


def git(ref, path):
    r = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else None


def same_reader():
    """The questions, the file of spellings and the reader are the ones v0.80 locked."""
    for path, sha in K.FROM_V80.items():
        for what, b in (("here", (K.ROOT / path).read_bytes()), ("in v0.80's lock", (git(K.V80_LOCK, path) or "").encode("utf-8"))):
            if hashlib.sha256(b).hexdigest() != sha:
                sys.exit(f"REFUSED: {path} {what} isn't the file this study was locked with")


def rows_of(text):
    return list(csv.DictReader(io.StringIO(text)))


def code(raw):
    """-> one row a usable answer: category, set, question, AI, run, brands in the order given. The reader gets the text and the category only."""
    ready = []
    for r in raw:
        if r["model_requested"] == D:
            r = {**r, "served_model": D if Q.served_ok(r.get("served_model")) else "another model"}
        ready.append(r)
    rows, wrong = S80.code_rows(ready, Q.probes())
    text = {r["call_id"]: r["text"] for r in ready if (r.get("text") or "").strip()}
    return [{"category": r["category"], "set": r["set"], "question": r["question"], "ai": r["model"], "run": r["call_id"].rsplit("|", 1)[1], "brands": r["brands"], "lines": r["lines"], "words": len(text[r["call_id"]].split())} for r in rows], wrong


def to_join(rows, before):
    new = defaultdict(set)
    for r in rows:
        if r["set"] in K.SETS:
            new[r["category"]] |= {b for b in r["brands"].split("|") if b.startswith("~")}
    return "\n".join(f"[{c}]\n" + "\n".join(b[1:] + (f"   -> {before[(c, b)] or 'no brand'} (v0.80)" if (c, b) in before else "") for b in sorted(new[c])) for c in K.CATEGORIES) + "\n"


def join_table(rows):
    return {(r["category"], "~" + r["name"].lstrip("~")): r["brand"] for r in rows}


def cube(rows, cat, run="1", ais=None, sets=None):
    """-> (names, y brand x question x AI, set of each question). A question counts if all AIs named at least one brand; the answers are cut to the shortest."""
    ais, sets, got, which = ais or K.AIS, sets or K.SETS, {}, {}
    for r in rows:
        if r["category"] == cat and r["set"] in sets and r["run"] == (run if r["ai"] == D else "1"):
            got[(r["question"], r["ai"])] = [b for b in r["brands"].split("|") if b]
            which[r["question"]] = r["set"]
    qs, cut = [], []
    for q in sorted(which):
        if all((q, m) in got for m in ais):
            e = L.even([got[(q, m)] for m in ais])
            if e:
                qs.append(q)
                cut.append(e)
    names = sorted({b for e in cut for x in e for b in x})
    y, at = np.zeros((len(names), len(qs), len(ais))), {b: i for i, b in enumerate(names)}
    for j, e in enumerate(cut):
        for k, x in enumerate(e):
            y[[at[b] for b in x], j, k] = 1
    return names, y, np.array([which[q] for q in qs])


def steady(rows, cats):
    """DeepSeek's two answers to one question: share of the same names, mean over questions, then over categories."""
    got = {(r["category"], r["question"], r["run"]): [b for b in r["brands"].split("|") if b] for r in rows if r["ai"] == D and r["set"] in K.SETS}
    by = {c: [L.again(x, got[(c, q, "2")]) for (k, q, n), x in got.items() if k == c and n == "1" and (c, q, "2") in got] for c in cats}
    return {c: float(np.mean(v)) for c, v in by.items() if v}


def test(Y, twice, enough):
    """Y: {category: y}"""
    T = {c: L.pairs(y) for c, y in Y.items()}
    T = {c: s for c, s in T.items() if np.isfinite(s[~np.eye(4, dtype=bool)]).all()}
    if len(T) < 2:
        return {"label": "UNDETERMINED"}
    v = L.verdict(list(T.values()), float(np.mean(list(twice.values()))) if twice else 0.0, enough and len(T) >= K.MIN_CATEGORIES)
    v["by_category"] = {c: {"gap": round(L.gap(s), 3), **{f"{a} and {b}": round(float(s[i, j]), 3) for i, a in enumerate(K.AIS) for j, b in enumerate(K.AIS) if i < j}} for c, s in T.items()}
    return v


def odd_names(Y, names, k, other=None):
    """Brands that AI k names at least 20 points more, or less, often than every other AI. other: the same rates from DeepSeek's second run, which have to agree."""
    out = []
    for c, y in Y.items():
        p = y.mean(axis=1)
        rest = np.delete(p, k, axis=1)
        for i, b in enumerate(names[c]):
            mine = [p[i, k]] + ([other[c].get(b, 0.0)] if other else [])
            up, down = min(mine) - rest[i].max(), rest[i].min() - max(mine)
            if max(up, down) >= K.MUCH - L.EPS:
                out.append({"category": c, "brand": b, "more_or_less": "more" if up > 0 else "less", **{m: round(100 * p[i, j], 1) for j, m in enumerate(K.AIS)}})
    return out


def owners(rows, table, cats):
    """Of all names given (first run, uncut), the share whose brand is in the table of Chinese owners and origins, by AI and by kind."""
    kind = {(r["category"], S80.plain(r["brand"])): r["kind"] for r in table}
    n, k, who = Counter(), defaultdict(Counter), defaultdict(Counter)
    for r in rows:
        if r["set"] in K.SETS and r["run"] == "1" and r["category"] in cats:
            for b in filter(None, r["brands"].split("|")):
                n[r["ai"]] += 1
                x = kind.get((r["category"], S80.plain(b)))
                if x:
                    k[r["ai"]][x] += 1
                    who[r["ai"]][f"{r['category']}: {b.lstrip('~')}"] += 1
    return {m: {"names": n[m], "by_kind": dict(k[m]), "share_pct": round(100 * sum(k[m].values()) / n[m], 2) if n[m] else None, "brands": dict(who[m].most_common())} for m in K.AIS}


def length(rows):
    out = {}
    for m in K.AIS:
        x = [r for r in rows if r["ai"] == m and r["run"] == "1"]
        five, free = [r for r in x if r["set"] in K.SETS], [r for r in x if r["set"] == "six"]
        out[m] = {"names_an_answer": round(float(np.mean([len([b for b in r["brands"].split("|") if b]) for r in five])), 2) if five else None, "answers_without_a_name": sum(not r["brands"] for r in five),
                  "words_in_a_free_answer": round(float(np.mean([int(r["words"]) for r in free])), 0) if free else None}
    return out


def score(rows, table=()):
    main = [r for r in rows if r["set"] in K.SETS]
    C = {c: cube(main, c) for c in K.CATEGORIES}
    use = [c for c in C if C[c][1].shape[1] >= K.MIN_QUESTIONS]
    enough, twice = len(use) >= K.MIN_CATEGORIES, steady(main, use)
    names, Y = {c: C[c][0] for c in use}, {c: C[c][1] for c in use}
    v = {"categories": use, "left_out": {c: int(C[c][1].shape[1]) for c in C if c not in use}, "H_Further": test(Y, twice, enough), "same_names_when_asked_twice": twice}
    two = {c: cube(main, c, "2") for c in use}
    v["with_the_second_answers"] = test({c: x[1] for c, x in two.items() if x[1].shape[1] >= K.MIN_QUESTIONS}, twice, enough)
    v["without_the_questions_of_set"] = {s: test({c: Y[c][:, C[c][2] != s] for c in use}, twice, enough) for s in K.SETS}
    v["without_names_that_one_ai_alone_gives"] = test({c: Y[c][(Y[c].any(axis=1)).sum(axis=1) > 1] for c in use}, twice, enough)
    v["without_us_model"] = {}
    for m in K.US_MODELS:      # description: the two others with each other, less DeepSeek with those two
        g = []
        for c in use:
            s = L.pairs(cube(main, c, ais=[a for a in K.AIS if a != m])[1])
            g.append(float(s[0, 1] - (s[2, 0] + s[2, 1]) / 2))
        v["without_us_model"][m] = dict(zip(("gap", "low", "high"), L.interval(g))) if len(g) > 1 else None
    v["top_five_shared"] = {f"{a} and {b}": {"mean": round(float(np.mean(x)), 3), "by_category": dict(zip(use, [round(z, 2) for z in x]))} for i, a in enumerate(K.AIS) for j, b in enumerate(K.AIS) if i < j
                            for x in [[L.top_five_shared(Y[c][:, :, i], Y[c][:, :, j]) for c in use]] if x}
    rate2 = {c: dict(zip(two[c][0], two[c][1][:, :, 3].mean(axis=1))) for c in use if two[c][1].size}
    odd = odd_names({c: Y[c] for c in rate2}, names, 3, rate2)
    v["names_far_from_the_three_others"] = {m: len(odd_names(Y, names, k)) for k, m in enumerate(K.AIS)}
    v["chinese_owners_and_origins"], v["length"] = owners(rows, table, use), length(rows)
    return v, odd, [{"category": c, "brand": b, **{m: round(100 * Y[c][i, :, k].mean(), 1) for k, m in enumerate(K.AIS)}} for c in use for i, b in enumerate(names[c])]


def main(a):
    if a not in (["--served"], ["--code"], ["--run"]):
        sys.exit(__doc__)
    import lock_v0_81
    lock_v0_81.lock_commit()
    same_reader()
    if a == ["--served"]:
        R = [json.loads(x) for x in Q.RAW.read_text(encoding="utf-8").splitlines() if x.strip()]
        for k, n in sorted(Counter((str(r["served_model"]), str(r["fingerprint"]), r["status"], r["run"]) for r in R).items()):
            print(*k, n)
        ok = [r for r in R if r["status"] == "ok"]
        print("answered:", len({r["call_id"] for r in ok}), "of", K.N_CALLS, "; without thinking tokens:", sum(not r["thinking_tokens"] for r in ok), f"; ${sum(r['cost_usd'] for r in R):.2f}")
        return
    before = join_table(rows_of(git(K.V80_BRANCH, K.V80_JOINS) or "category,name,brand\n"))
    if a == ["--code"]:
        old = git(K.V80_DATA, K.V80_RAW)
        if not old:
            sys.exit(f"REFUSED: v0.80's answers aren't at the tag {K.V80_DATA}")
        rows, wrong = code([json.loads(x) for t in (old, Q.RAW.read_text(encoding="utf-8")) for x in t.splitlines() if x.strip()])
        S80.write(CODED, rows)
        (K.DATA / "v81_names_to_join.txt").write_text(to_join(rows, before), encoding="utf-8")
        print(len(rows), "answers read;", len(wrong), "of another model left out")
        return
    if OUT.exists():
        sys.exit("REFUSED: the result exists. It is scored once")
    joins = {**before, **(join_table(S80.read(JOINS)) if JOINS.exists() else {})}
    rows = S80.joined(S80.read(CODED), joins)
    v, odd, table = score(rows, S80.read(K.PREREG / "owners_v0_81.csv") + (S80.read(OWNERS) if OWNERS.exists() else []))
    OUT.write_text(json.dumps(v, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    S80.write(K.DATA / "table_v0_81.csv", table)
    if odd:
        S80.write(K.DATA / "far_names_v0_81.csv", odd)
    print("H_Further", v["H_Further"]["label"], {k: x for k, x in v["H_Further"].items() if k in ("gap", "low", "high")})


if __name__ == "__main__":
    main(sys.argv[1:])
