"""score3_v0_96.py -- a third scorer, in exact fractions, written in the separate review from sections 3 to 5 of the registration.

Its writer had seen the first two scorers, so it guards against slips in arithmetic and matching, and says less about the text being clear.
usage: score3_v0_96.py --past | --next     says SAME or DIFFERENT beside the first scorer's file
"""
import csv, json, sys
from fractions import Fraction as Q
from math import sqrt
from pathlib import Path
S = Path(__file__).resolve().parents[1]
T = {n: t for n, t in zip(range(1, 41), [12.7062, 4.30265, 3.18245, 2.77645, 2.57058, 2.44691, 2.36462, 2.30600, 2.26216, 2.22814, 2.20099, 2.17881, 2.16037, 2.14479, 2.13145, 2.11991, 2.10982, 2.10092, 2.09302, 2.08596, 2.07961, 2.07387, 2.06866, 2.06390, 2.05954, 2.05553, 2.05183, 2.04841, 2.04523, 2.04227, 2.03951, 2.03693, 2.03452, 2.03224, 2.03011, 2.02809, 2.02619, 2.02439, 2.02269, 2.02108])}

def rows(name):
    with open(S / name) as f: return list(csv.DictReader(f))

def words(x): return frozenset(x.replace(" or ", "/").split("/"))

def spread(pairs):
    studies = {s for s, _ in pairs}; n, g = len(pairs), len(studies)
    if g < 2: return None
    mean = sum(v for _, v in pairs) / Q(n)
    left = []
    for s in studies:
        rest = [v for t, v in pairs if t != s]; left.append(sum(rest) / Q(len(rest)))
    mid = sum(left) / Q(g); half = T[g - 1] * sqrt(Q(g - 1, g) * sum((x - mid) ** 2 for x in left))
    return float(mean), float(mean) - half, float(mean) + half

def past(first, second):
    two = {r["id"]: words(r["expected"]) for r in second}; pairs = []
    if len(two) != len(second) or sorted(two) != sorted(r["id"] for r in first): raise SystemExit("the two readings don't hold the same tests, each once")
    if {r["outcome"] for r in first if r["scope"] == "in"} - {"YES", "BETWEEN", "NO", "CAN'T TELL"}: raise SystemExit("an outcome isn't one of the four words")
    for r in first:
        said = words(r["expected"])
        if r["scope"] != "in" or r["known"] == "KNOWN" or said != two[r["id"]] or said & {"NONE", "DIRECTION"}: continue
        pairs.append((r["study"], (Q(1, len(said)) if r["outcome"] in said else Q(0)) - Q(r["outcome"] == "YES")))
    s = spread(pairs)
    if len(pairs) < 40 or len({a for a, _ in pairs}) < 15: return "UNDETERMINED", s
    return ("CONFIRMED" if s[1] > 0 else "FALSIFIED" if s[2] < .1 else "UNDETERMINED"), s

def nxt(came, name="prereg/forecasts_v0_96.csv"):
    said = {}
    for r in rows(name):
        if r["counts"] == "test": said.setdefault((r["study"], r["test"]), {})[r["label"]] = Q(r["chance"]) / 100
    pairs = []
    for k, c in came.items():
        if k not in said: continue
        if c not in said[k]: raise SystemExit(f"no such ending: {k} {c!r}")
        p = said[k]; mine = theirs = Q(0); soft = [l for l in p if l not in ("CONFIRMED", "KNOWN", "MORE", "FALSIFIED", "SEARCHES", "NO")]
        for l, v in p.items():
            b = Q(118, 186) if l in ("CONFIRMED", "KNOWN", "MORE") else Q(27, 186 * len(soft)) if l in soft else Q(41, 186)
            mine += (v - (l == c)) ** 2; theirs += (b - (l == c)) ** 2
        pairs.append((k[0], theirs - mine))
    s = spread(pairs)
    if len(pairs) < 8 or len({a for a, _ in pairs}) < 5: return "UNDETERMINED", s
    return ("CONFIRMED" if s[1] > 0 else "FALSIFIED" if s[2] < 0 else "UNDETERMINED"), s

if __name__ == "__main__":
    import lock_v0_96 as LOCK
    LOCK.guard()
    if sys.argv[1:] == ["--past"]: got = past(rows("prereg/coding_a_v0_96.csv"), rows("prereg/coding_c_v0_96.csv")); one = json.load(open(S / "data/past_v0_96.json"))["H_Beats_Yes"]; fig = one["difference"]
    elif sys.argv[1:] == ["--next"]: got = nxt({(r["study"], r["test"]): r["label"] for r in rows("data/outcomes_next_v0_96.csv")}); one = json.load(open(S / "data/next_v0_96.json"))["H_Next"]; fig = one["gain"]
    else: raise SystemExit(__doc__)
    same = got[0] == one["label"] and (got[1] is None and fig[1] != fig[1] or got[1] is not None and max(abs(a - b) for a, b in zip(got[1], fig)) < .001)
    print("SAME" if same else "DIFFERENT", got[0], got[1]); sys.exit(not same)
