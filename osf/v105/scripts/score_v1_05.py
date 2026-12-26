"""score_v1_05.py COMMIT -- do questions with a special need open the door to brands outside the usual five? One run, after v0.80 has been scored and
published.

COMMIT is a commit of branch v0.80 on origin that holds v0.80's codes and its result. The script takes the codes from there, joins the spellings
as v0.80 does, and writes data/v105_verdicts.json and data/v105_questions.csv. No random draw, and no brand is named in the output.
It refuses if the anchor was written after the first call of v0.80.
"""
import csv
import io
import json
import subprocess
import sys
from datetime import datetime

import numpy as np

import config_v1_05 as K
import door_v1_05 as D


def git(*a):
    return subprocess.run(["git", "-C", str(K.ROOT), *a], capture_output=True)


def when(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def anchored_first(anchor_utc, raw):
    """True if the anchor is older than every call of v0.80. Reads the times and nothing else of the raw file."""
    t = [when(x) for x in (json.loads(line).get("started_utc") for line in raw.splitlines() if line.strip()) if x]
    return bool(t) and when(anchor_utc) < min(t)


def codes(commit):
    """v0.80's coded answers at that commit, spellings joined, and the categories v0.80 could use. Refuses a commit that isn't on origin's branch or comes before v0.80's result."""
    if git("merge-base", "--is-ancestor", commit, K.BRANCH80).returncode:
        sys.exit("REFUSED: the commit isn't on " + K.BRANCH80)
    for p in (K.CODED80, K.VERDICT80, K.RAW80):
        if git("cat-file", "-e", f"{commit}:{p}").returncode:
            sys.exit(f"REFUSED: {p} isn't there yet. v0.80 is scored first")
    if not anchored_first(json.loads((K.ANCHOR / "osf_anchor_v1_05.json").read_text())["written_utc"], git("show", f"{commit}:{K.RAW80}").stdout.decode("utf-8")):
        sys.exit("REFUSED: the anchor isn't older than v0.80's first call, so the study can't use these answers")
    rd = lambda p: list(csv.DictReader(io.StringIO(git("show", f"{commit}:{p}").stdout.decode("utf-8"))))
    joins = {}
    if not git("cat-file", "-e", f"{commit}:{K.JOINS80}").returncode:
        joins = {(r["category"], "~" + r["name"].lstrip("~")): r["brand"] for r in rd(K.JOINS80)}
    return [{**r, "brands": [b for b in dict.fromkeys(joins.get((r["category"], x), x) for x in r["brands"].split("|") if x) if b]} for r in rd(K.CODED80)], json.loads(git("show", f"{commit}:{K.VERDICT80}").stdout)["usable_categories"]


def kinds():
    return {r["question"]: r for r in csv.DictReader(io.StringIO(K.KINDS.read_text(encoding="utf-8")))}


def cubes(rows, kind):
    """{category: (y, kinds, questions)}. A question counts if all three AIs answered it. Questions are matched by their name."""
    out = {}
    for c in sorted({r["category"] for r in rows}):
        got = {(r["question"], r["model"]): r["brands"] for r in rows if r["category"] == c and r["question"] in kind}
        qs = [q for q in sorted({q for q, _ in got}) if all((q, m) in got for m in K.AIS)]
        names = sorted({b for q in qs for m in K.AIS for b in got[q, m]})
        at, y = {b: i for i, b in enumerate(names)}, np.zeros((len(names), len(qs), 3))
        for j, q in enumerate(qs):
            for k, m in enumerate(K.AIS):
                for b in got[q, m]:
                    y[at[b], j, k] = 1
        out[c] = (y, [kind[q]["kind"] for q in qs], qs)
    return out


def over(v):
    """Mean over categories with its interval; categories without a value leave"""
    v = [x for x in v if x is not None]
    m, lo, hi = D.interval(v)
    return {"mean": m, "low": lo, "high": hi, "categories": len(v)}


def outsiders(y, z):
    """The names outside the usual five in answers to special needs: share that no everyday answer holds, and how often another AI gives the same name,
    to the same question and to the other special questions"""
    w, new, same, else_ = D.usual(y[:, z["E"]].mean(axis=(1, 2))), [], [], []
    S = z["S"]
    total = y[:, S].sum(axis=1)                                              # brand x AI, over the special questions
    for q in S:
        for m in range(3):
            o = [k for k in range(3) if k != m]
            for b in np.flatnonzero((y[:, q, m] == 1) & (w == 0)):
                new.append(y[b, z["E"]].sum() == 0)
                same.append(y[b, q, o].mean())
                else_.append((total[b, o] - y[b, q, o]).mean() / (len(S) - 1))
    return {"never_in_everyday": float(np.mean(new)) if new else None, "same_question": float(np.mean(same)) if same else None, "other_questions": float(np.mean(else_)) if else_ else None}


def without_one(by, same, word):
    """{category: the word if that category is left out}, only where the word would be another one"""
    out = {c: D.verdict({d: v for d, v in by.items() if d != c}, {d: v for d, v in same.items() if d != c})[0] for c in by}
    return {c: w for c, w in out.items() if w != word}


def beside(C, Z, res, kind):
    """Printed without a word"""
    Y = {c: v[:2] for c, v in C.items()}
    names = sorted({k["kind"] for k in kind.values()})
    out = {"places_kept_by_kind": {k: over([z["kept"].get(k) for z in Z.values()]) for k in names if k != "aside"},
           "door_in_each_ai": {m: over([z["door_in_ai"][i] for z in Z.values()]) for i, m in enumerate(K.AIS)},
           "word_without_one_category": without_one(res["by_category"], {c: z["same_writers"] for c, z in Z.items()}, res["word"]), "categories_with_a_door_of_one_place_or_more": sum(v >= K.BAR - D.EPS for v in res["by_category"].values())}
    for who in ("openai", "google"):                                         # the special questions of one writer alone
        only = {c: (y[:, keep], [k[j] for j in keep]) for c, (y, k, q) in C.items() for keep in [[j for j in range(len(q)) if kind[q[j]]["set"] == who or k[j] == K.EVERYDAY]]}
        v = []
        for c, (y, k) in only.items():
            m = K.MIN_SPECIAL
            z = D.category(y, k) if sum(x == K.SPECIAL for x in k) >= m else None
            v.append(z["door"] if z else None)
        out[f"door_with_special_needs_by_{who}"] = over(v)
    for label, how in (("unclear_counted_as_special", {"special": (K.SPECIAL, K.UNCLEAR)}), ("unclear_counted_as_none", {"plain": (K.MONEY, K.OTHER, K.UNCLEAR)})):
        r, _ = D.study(Y, **how)
        out[label] = {k: r[k] for k in ("door", "low", "high", "word", "may_be_the_writer")}
    o = [outsiders(Y[c][0], z) for c, z in Z.items()]
    out["names_outside_the_usual_five"] = {k: over([x[k] for x in o]) for k in ("never_in_everyday", "same_question", "other_questions")}
    return out


def score(rows, usable=None, kind=None):
    """usable: the categories that v0.80 could use. With fewer than 14, v0.80 has no result and neither does this study"""
    kind = kind or kinds()
    if usable is not None and len(usable) < K.MIN_USABLE80:
        return {"study": "v1.05", "word": "NO RESULT", "usable_categories_of_v0.80": len(usable)}, []
    C = cubes([r for r in rows if usable is None or r["category"] in usable], kind)
    res, Z = D.study({c: v[:2] for c, v in C.items()})
    out = {"study": "v1.05", **res, "categories_left_out": sorted(set(C) - set(Z)), "beside": beside(C, Z, res, kind) if Z else None}
    table = [{"category": c, "question": q, "kind": C[c][1][j], "places_kept": "" if np.isnan(z["questions"][j]) else round(float(z["questions"][j]), 4)} for c, z in Z.items() for j, q in enumerate(C[c][2])]
    return out, sorted(table, key=lambda r: (r["category"], r["question"]))


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    import lock_v1_05
    lock = lock_v1_05.guard()
    if (K.DATA / "v105_verdicts.json").exists():
        sys.exit("REFUSED: scored already")
    commit = git("rev-parse", "--verify", sys.argv[1] + "^{commit}").stdout.decode().strip()
    res, table = score(*codes(commit))
    K.DATA.mkdir(exist_ok=True)
    with open(K.DATA / "v105_questions.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["category", "question", "kind", "places_kept"], lineterminator="\n")
        w.writeheader()
        w.writerows(table)
    (K.DATA / "v105_verdicts.json").write_text(json.dumps({**res, "lock_commit": lock, "v0.80_commit": commit}, indent=1, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    if res["word"] == "NO RESULT":
        return print("NO RESULT: v0.80 has none")
    f = lambda v: "none" if v is None else f"{v:.2f}"
    print(res["word"], "| places of five that the usual names lose:", f(res["door"]), "(", f(res["low"]), "to", f(res["high"]), ") |", res["categories"], "categories", "| may be the writer or the money" if res["may_be_the_writer"] else "")


if __name__ == "__main__":
    main()
