"""score_v1_04.py COMMIT -- does the list of who is named instead of a brand tell more than the plain list of leaders? One run, after v0.80 has been
scored and published.

COMMIT is a commit of branch v0.80 on origin that holds v0.80's codes and its result. The script takes the codes from there, joins the spellings
as v0.80 does, and writes data/v104_verdicts.json and data/v104_swaps.csv. No random draw. It prints no order of brands: names stand in alphabetical order.
It refuses if the anchor was written after the first call of v0.80.
"""
import csv
import io
import json
import subprocess
import sys
from datetime import datetime

import numpy as np

import config_v1_04 as K
import instead_v1_04 as F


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
    if not anchored_first(json.loads((K.ANCHOR / "osf_anchor_v1_04.json").read_text())["written_utc"], git("show", f"{commit}:{K.RAW80}").stdout.decode("utf-8")):
        sys.exit("REFUSED: the anchor isn't older than v0.80's first call, so the study can't use these answers")
    rd = lambda p: list(csv.DictReader(io.StringIO(git("show", f"{commit}:{p}").stdout.decode("utf-8"))))
    joins = {}
    if not git("cat-file", "-e", f"{commit}:{K.JOINS80}").returncode:
        joins = {(r["category"], "~" + r["name"].lstrip("~")): r["brand"] for r in rd(K.JOINS80)}
    return [{**r, "brands": [b for b in dict.fromkeys(joins.get((r["category"], x), x) for x in r["brands"].split("|") if x) if b]} for r in rd(K.CODED80)], json.loads(git("show", f"{commit}:{K.VERDICT80}").stdout)["usable_categories"]


def cubes(rows):
    """{category: (brands, y, sets)}. A question counts if all three AIs answered it; a category if each set keeps enough questions."""
    out, left = {}, []
    for c in sorted({r["category"] for r in rows}):
        got = {(r["question"], r["model"]): r["brands"] for r in rows if r["category"] == c and r["set"] in K.SETS}
        which = {r["question"]: K.SETS.index(r["set"]) for r in rows if r["category"] == c and r["set"] in K.SETS}
        qs = [q for q in sorted(which) if all((q, m) in got for m in K.AIS)]
        s = np.array([which[q] for q in qs])
        if any((s == j).sum() < K.MIN_QUESTIONS for j in range(4)):
            left.append(c)
            continue
        names = sorted({b for q in qs for m in K.AIS for b in got[q, m]})
        at, y = {b: i for i, b in enumerate(names)}, np.zeros((len(names), len(qs), 3))
        for j, q in enumerate(qs):
            for k, m in enumerate(K.AIS):
                for b in got[q, m]:
                    y[at[b], j, k] = 1
        out[c] = (names, y, s)
    return out, left


def mean(v):
    return float(np.mean(v)) if len(v) else None


def over(Z, key):
    """Mean over categories of a figure's average, with its interval; categories as in the main figure"""
    m, lo, hi = F.interval(list(F.by_category(Z, key).values()))
    return {"mean": m, "low": lo, "high": hi}


def without_one(by, word):
    """{category: the word if that category is left out}, only where the word would be another one"""
    out = {c: F.word(*F.interval([v for d, v in by.items() if d != c])[1:], len(by) - 1) for c in by}
    return {c: w for c, w in out.items() if w != word}


def beside(Y, Z, res):
    """Printed without a word"""
    flat = [x for z in Z.values() for x in z]
    five = {c: F.cases(*v, n=5) for c, v in Y.items()}
    return {"brands_looked_at_a_split": len(flat) / len(F.SPLITS), "cases": len(flat), "cases_with_two_different_lists": sum(x["points"] is not None for x in flat),
            "categories_where_the_own_list_is_ahead": sum(v > F.EPS for v in res["by_category"].values()), "word_without_one_category": without_one(res["by_category"], res["word"]),
            "lists_differ": over(Z, "differ"), "swaps_won": over(Z, "won"), "against_each_ais_own_leaderboard_points": over(Z, "points_against_ai_mix"),
            "own_list_in_the_first_five_there": over(Z, "own_in_five"), "leaderboard_in_the_first_five_there": over(Z, "board_in_five"),
            "lists_of_five_points": over(five, "points")}


def score(rows, usable=None):
    """usable: the categories that v0.80 could use. With fewer than 14, v0.80 has no result and neither does this study"""
    if usable is not None and len(usable) < K.MIN_USABLE80:
        return {"study": "v1.04", "word": "NO RESULT", "usable_categories_of_v0.80": len(usable)}, []
    C, left = cubes([r for r in rows if usable is None or r["category"] in usable])
    Y = {c: (y, s) for c, (_, y, s) in C.items()}
    res, Z = F.study(Y)
    out = {"study": "v1.04", **res, "by_little": bool(res["word"] == "YOUR LIST TELLS MORE" and res["points"] < K.LITTLE - F.EPS), "categories_left_out": left, "beside": beside(Y, Z, res) if C else None}
    table = []
    for c, z in Z.items():
        name = lambda ii: "|".join(sorted(C[c][0][i].lstrip("~") for i in ii))
        for x in z:
            if x["points"] is not None:
                table.append({"category": c, "brand": C[c][0][x["brand"]].lstrip("~"), "found_in": "+".join(K.SETS[a] for a in F.SPLITS[x["split"]][0]), "only_on_its_own_list": name(set(x["own"]) - set(x["board"])),
                              "only_on_the_leaderboard": name(set(x["board"]) - set(x["own"])), "points": round(100 * x["points"], 4), "swaps_won": round(x["won"], 4)})
    return out, sorted(table, key=lambda r: (r["category"], r["brand"], r["found_in"]))


def write(name, rows, head):
    with open(K.DATA / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, head, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    import lock_v1_04
    lock = lock_v1_04.guard()
    if (K.DATA / "v104_verdicts.json").exists():
        sys.exit("REFUSED: scored already")
    commit = git("rev-parse", "--verify", sys.argv[1] + "^{commit}").stdout.decode().strip()
    res, table = score(*codes(commit))
    K.DATA.mkdir(exist_ok=True)
    write("v104_swaps.csv", table, ["category", "brand", "found_in", "only_on_its_own_list", "only_on_the_leaderboard", "points", "swaps_won"])
    (K.DATA / "v104_verdicts.json").write_text(json.dumps({**res, "lock_commit": lock, "v0.80_commit": commit}, indent=1, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    if res["word"] == "NO RESULT":
        return print("NO RESULT: v0.80 has none")
    f = lambda v: "none" if v is None else f"{100 * v:.1f}"
    print(res["word"], "| points between the two names:", f(res["points"]), "(", f(res["low"]), "to", f(res["high"]), ") |", res["categories"], "categories", "| by little" if res["by_little"] else "", "| only which AI" if res["only_which_ai"] else "")


if __name__ == "__main__":
    main()
