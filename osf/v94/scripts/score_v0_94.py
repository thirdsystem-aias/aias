"""score_v0_94.py COMMIT -- do an AI's house favorites repeat on other questions? One run, after v0.80 has been scored and published.

COMMIT is a commit of branch v0.80 on origin that holds v0.80's codes and its result. The script takes the codes from there, joins the spellings
as v0.80 does, and writes data/v94_verdicts.json, data/v94_finds.csv and data/v94_favorites.csv. No random draw.
"""
import csv
import io
import json
import subprocess
import sys
from collections import Counter, defaultdict

import numpy as np

import config_v0_94 as K
import favorites_v0_94 as F


def git(*a):
    return subprocess.run(["git", "-C", str(K.ROOT), *a], capture_output=True)


def codes(commit):
    """v0.80's coded answers at that commit, spellings joined. Refuses a commit that isn't on origin's branch or comes before v0.80's result."""
    if git("merge-base", "--is-ancestor", commit, K.BRANCH80).returncode:
        sys.exit("REFUSED: the commit isn't on " + K.BRANCH80)
    for p in (K.CODED80, K.VERDICT80):
        if git("cat-file", "-e", f"{commit}:{p}").returncode:
            sys.exit(f"REFUSED: {p} isn't there yet. v0.80 is scored first")
    rd = lambda p: list(csv.DictReader(io.StringIO(git("show", f"{commit}:{p}").stdout.decode("utf-8"))))
    joins = {}
    if not git("cat-file", "-e", f"{commit}:{K.JOINS80}").returncode:
        joins = {(r["category"], "~" + r["name"].lstrip("~")): r["brand"] for r in rd(K.JOINS80)}
    return [{**r, "brands": [b for b in dict.fromkeys(joins.get((r["category"], x), x) for x in r["brands"].split("|") if x) if b]} for r in rd(K.CODED80)]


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


def beside(C, found):
    """Printed without a word"""
    flat = [(c, *x) for c, f in found.items() for x in f]
    own = {k: {K.SETS.index(s) for s in K.OWN[m]} for k, m in enumerate(K.AIS)}
    out = {"finds": len(flat), "still_10_points_ahead": mean([x[5] >= K.BAR - F.EPS for x in flat]), "still_ahead_at_all": mean([x[5] > F.EPS for x in flat]),
           "average_lead_when_found": mean([x[4] for x in flat]),
           "by_ai": {m: {"finds": sum(x[2] == k for x in flat), "lead_left": mean([x[5] for x in flat if x[2] == k])} for k, m in enumerate(K.AIS)}}
    clean = [x for x in flat if not own[x[2]] & set(F.SPLITS[x[3]][1])]
    out["tested_without_the_makers_own_questions"] = {"finds": len(clean), "lead_left": mean([x[5] for x in clean])}
    narrow = {}
    for k, m in enumerate(K.AIS):
        d = {c: np.sort(y[:, :, k].sum(axis=1))[::-1] for c, (_, y, _) in C.items()}
        narrow[m] = {"different_brands_average": mean([int((v > 0).sum()) for v in d.values()]), "share_of_names_to_its_five_most_named": mean([v[:5].sum() / v.sum() for v in d.values()])}
    out["how_narrow"] = narrow
    return out


def favorites(C):
    """By name, over all 48 questions: 20 points or more ahead of both others, and ahead in each of the four question sets"""
    out = []
    for c, (names, y, s) in C.items():
        l, each, p = F.lead(F.share(y, s, range(4))), np.stack([F.lead(F.share(y, s, [a])) for a in range(4)]), F.share(y, s, range(4))
        for i, m in zip(*np.nonzero((l >= K.FIND - F.EPS) & (each > F.EPS).all(axis=0))):
            out.append({"category": c, "brand": names[i].lstrip("~"), "ai": K.AIS[m], "lead": round(100 * l[i, m], 1), **{a: round(100 * p[i, k], 1) for k, a in enumerate(K.AIS)}})
    return sorted(out, key=lambda r: (r["ai"], r["category"], -r["lead"], r["brand"]))


def expected(C):
    """The seven leads named before v0.80 was collected"""
    out = []
    for c, b, m, was in K.EXPECTED:
        l = None
        if c in C:
            names, y, s = C[c]
            l = float(F.lead(F.share(y, s, range(4)))[names.index(b), K.AIS.index(m)]) if b in names else 0.0
        out.append({"category": c, "brand": b, "ai": m, "lead_in_v0.75": was, "lead_in_v0.80": None if l is None else round(100 * l, 1)})
    return out


def score(rows):
    C, left = cubes(rows)
    res, found = F.study({c: (y, s) for c, (_, y, s) in C.items()})
    out = {"study": "v0.94", **res, "categories_left_out": left, "beside": beside(C, found) if C else None, "expected_from_v0.75": expected(C)}
    table = [{"category": c, "brand": C[c][0][i].lstrip("~"), "ai": K.AIS[m], "found_in": "+".join(K.SETS[a] for a in F.SPLITS[k][0]), "lead_found": round(a, 6), "lead_left": round(b, 6)}
             for c, f in found.items() for i, m, k, a, b in f]
    return out, table, favorites(C)


def write(name, rows, head):
    with open(K.DATA / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, head, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    import lock_v0_94
    lock = lock_v0_94.guard()
    if (K.DATA / "v94_verdicts.json").exists():
        sys.exit("REFUSED: scored already")
    commit = git("rev-parse", "--verify", sys.argv[1] + "^{commit}").stdout.decode().strip()
    res, table, fav = score(codes(commit))
    K.DATA.mkdir(exist_ok=True)
    write("v94_finds.csv", table, ["category", "brand", "ai", "found_in", "lead_found", "lead_left"])
    write("v94_favorites.csv", fav, ["category", "brand", "ai", "lead", *K.AIS])
    (K.DATA / "v94_verdicts.json").write_text(json.dumps({**res, "lock_commit": lock, "v0.80_commit": commit}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    f = lambda v: "none" if v is None else f"{100 * v:.1f}"
    print(res["word"], "| lead left:", f(res["lead_left"]), "points (", f(res["low"]), "to", f(res["high"]), ") |", res["categories"], "categories |", len(fav), "favorites by name")


if __name__ == "__main__":
    main()
