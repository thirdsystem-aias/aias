"""score2_v1_04.py -- second scorer, exact fractions, no function of the first one, written from sections 3 and 4 of the registration by the same AI session
as the first. It reads v0.80's codes at the commit that the result names, works out the word and the figures again, and stops if one differs."""
import csv
import io
import json
import math
import subprocess
import sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
AIS, SETS = ("gemini-4-carbon", "claude-fable-5-2", "gpt-6-astra"), ("openai", "google", "claude", "grid")
HALVES = [(a, b) for a in SETS for b in SETS if a < b]
T975 = {7: 2.364624251, 8: 2.306004135, 9: 2.262157163, 10: 2.228138852, 11: 2.200985160, 12: 2.178812830, 13: 2.160368656, 14: 2.144786688, 15: 2.131449546}


def interval(v):
    """mean, low, high; the interval is given from 8 categories on, below that no word can rest on it"""
    n = len(v)
    if not n:
        return None, None, None
    m = float(sum(v) / n)
    if n < 8:
        return m, None, None
    h = T975[n - 1] * math.sqrt(sum((float(x) - m) ** 2 for x in v) / (n - 1) / n)
    return m, m - h, m + h


def word(lo, hi):
    return "CAN'T TELL" if lo is None else "YOUR LIST TELLS MORE" if lo > 1e-9 else "THE LEADERBOARD TELLS MORE" if hi < -1e-9 else "CAN'T TELL"


def shares(answers):
    n = Counter(b for a in answers for b in a)
    return {b: Q(k, len(answers)) for b, k in n.items()}


def three(p, tie, me):
    return set(sorted((b for b in p if b != me), key=lambda b: (-p.get(b, 0), -tie.get(b, 0), b))[:3])


def work(codes):
    """codes: {(category, set, question, ai): brands}"""
    main, wins, ais, count = [], [], [], 0
    for c in sorted({k[0] for k in codes}):
        by = {}
        for s in SETS:
            qs = sorted({k[2] for k in codes if k[0] == c and k[1] == s})
            qs = [q for q in qs if all((c, s, q, a) in codes for a in AIS)]
            by[s] = [frozenset(codes[c, s, q, a]) for q in qs for a in AIS]
        if min(len(v) for v in by.values()) < 30:
            continue
        d, w, e3 = [], [], []
        for h in HALVES:
            here, there = by[h[0]] + by[h[1]], [a for s in SETS if s not in h for a in by[s]]
            board = shares(here)
            each = [shares(here[k::3]) for k in range(3)]                     # the answers stand in threes, one an AI, in one order
            for me, p in board.items():
                x, z = [a for a in here if me not in a], [a for a in there if me not in a]
                if p < Q(1, 10) or len(x) < 12 or len(z) < 12:
                    continue
                left, later = shares(x), shares(z)
                mine, theirs = three(left, board, me), three(board, left, me)
                pairs = [later.get(i, Q(0)) - later.get(j, Q(0)) for i in mine - theirs for j in theirs - mine]
                gone = [sum(me not in a for a in here[k::3]) for k in range(3)]
                mix = {b: sum(g * s.get(b, 0) for g, s in zip(gone, each)) for b in board}
                mix = {b: v for b, v in mix.items() if v}
                mine, theirs = three(left, mix, me), three(mix, left, me)
                other = [later.get(i, Q(0)) - later.get(j, Q(0)) for i in mine - theirs for j in theirs - mine]
                if other:
                    e3.append(sum(other) / len(other))
                if pairs:
                    d.append(sum(pairs) / len(pairs))
                    w.append(sum(Q(1) if e > 0 else Q(1, 2) if e == 0 else Q(0) for e in pairs) / len(pairs))
        count += len(d)
        if len(e3) >= 3:
            ais.append(sum(e3) / len(e3))
        if len(d) >= 3:
            main.append(sum(d) / len(d))
            wins.append(sum(w) / len(w))
    m, lo, hi = interval(main)
    hang = sum(word(*interval(main[:i] + main[i + 1:])[1:]) != word(lo, hi) for i in range(len(main)))
    a = interval(ais)
    return {"word": word(lo, hi), "only": word(lo, hi)[0] == "Y" and (a[1] is None or a[1] <= 1e-9), "ais": a, "main": (m, lo, hi), "wins": interval(wins), "n": len(main), "cases": count, "ahead": sum(v > 0 for v in main), "hang": hang}


def same(mine, res):
    """The names of what differs"""
    b = res["beside"] or {"cases_with_two_different_lists": 0, "categories_where_the_own_list_is_ahead": 0, "word_without_one_category": {}, "swaps_won": {"mean": None, "low": None, "high": None},
                             "against_each_ais_own_leaderboard_points": {"mean": None, "low": None, "high": None}}
    bad = [k for k, v in (("word", res["word"]), ("only", res["only_which_ai"]), ("n", res["categories"]), ("cases", b["cases_with_two_different_lists"]),
                             ("ahead", b["categories_where_the_own_list_is_ahead"]), ("hang", len(b["word_without_one_category"]))) if mine[k] != v]
    for k, t in (("main", (res["points"], res["low"], res["high"])), ("wins", tuple(b["swaps_won"][x] for x in ("mean", "low", "high"))),
                 ("ais", tuple(b["against_each_ais_own_leaderboard_points"][x] for x in ("mean", "low", "high")))):
        if any(x is not None and (y is None or abs(x - y) > 1e-7) for x, y in zip(mine[k], t)):
            bad.append(k)
    return bad


def main():
    res = json.loads((STUDY / "data/v104_verdicts.json").read_text(encoding="utf-8"))

    def rd(name):
        r = subprocess.run(["git", "-C", str(STUDY), "show", f"{res['v0.80_commit']}:osf/v80/data/{name}"], capture_output=True)
        return r.stdout.decode("utf-8") if r.returncode == 0 else ""
    usable = json.loads(rd("v80_verdicts.json"))["usable_categories"]
    if len(usable) < 14 or res["word"] == "NO RESULT":
        ok = len(usable) < 14 and res["word"] == "NO RESULT"
        print("SAME" if ok else "DIFFERENT", "NO RESULT")
        sys.exit(not ok)
    join = {(r["category"], r["name"].lstrip("~")): r["brand"] for r in csv.DictReader(io.StringIO(rd("joins_v0_80.csv")))}
    codes = {}
    for r in csv.DictReader(io.StringIO(rd("v80_coded.csv"))):
        if r["set"] in SETS and r["category"] in usable:
            b = [join.get((r["category"], x[1:]), x) if x.startswith("~") else x for x in r["brands"].split("|") if x]
            codes[r["category"], r["set"], r["question"], r["model"]] = [x for x in b if x]
    mine = work(codes)
    bad = same(mine, res)
    print("DIFFERENT" if bad else "SAME", bad or mine["word"])
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
