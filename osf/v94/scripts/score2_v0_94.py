"""score2_v0_94.py -- second scorer, exact fractions, no function of the first one. The main test was written from the registration text alone, by the session
that reviewed this study, before it had opened a script (review/blind_scorer_v0_94.py). The rule for the name "favorite" and the other side were added with the review.
It reads v0.80's codes at the commit that the result names, works out the words and the figures again, and stops if one differs."""
import csv
import io
import json
import math
import subprocess
import sys
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
AIS, SETS = ("claude-fable-5-2", "gemini-4-carbon", "gpt-6-astra"), ("claude", "google", "grid", "openai")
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


def word(v):
    _, lo, hi = interval(v)
    return "CAN'T TELL" if lo is None else "THEY REPEAT" if lo >= 0.1 - 1e-9 else "THEY DON'T REPEAT" if hi < 0.1 - 1e-9 else "CAN'T TELL"


def work(codes):
    """codes: {(category, set, question, ai): brands}"""
    lead, order, back, count = [], [], [], [0, 0]
    for c in sorted({k[0] for k in codes}):
        share, enough = {}, True
        for s in SETS:
            qs = [q for q in {k[2] for k in codes if k[0] == c and k[1] == s} if all((c, s, q, a) in codes for a in AIS)]
            enough &= len(qs) >= 10
            for a in AIS:
                for q in qs:
                    for b in set(codes[c, s, q, a]):
                        share[s, a, b] = share.get((s, a, b), Q(0)) + Q(1, len(qs))
        if not enough:
            continue
        brands, got = sorted({k[2] for k in share}), {"ahead": [], "order": [], "behind": []}
        pair = {(g, a): {b: (share.get((g[0], a, b), Q(0)) + share.get((g[1], a, b), Q(0))) / 2 for b in brands} for g in combinations(SETS, 2) for a in AIS}

        def place(h, a, b):
            v = pair[h, a]
            return 1 + sum(v[x] > v[b] for x in brands) + Q(sum(v[x] == v[b] for x in brands) - 1, 2)

        for g in combinations(SETS, 2):
            h = tuple(s for s in SETS if s not in g)
            for a in AIS:
                o = [x for x in AIS if x != a]
                for b in brands:
                    if pair[g, a][b] - max(pair[g, x][b] for x in o) >= Q(1, 5):
                        got["ahead"].append(pair[h, a][b] - max(pair[h, x][b] for x in o))
                        got["order"].append(Q(int(place(h, a, b) < min(place(h, x, b) for x in o))))
                    if min(pair[g, x][b] for x in o) - pair[g, a][b] >= Q(1, 5):
                        got["behind"].append(min(pair[h, x][b] for x in o) - pair[h, a][b])
        count = [count[0] + len(got["ahead"]), count[1] + len(got["behind"])]
        for k, v in (("ahead", lead), ("order", order), ("behind", back)):
            if len(got[k]) >= 3:
                v.append(sum(got[k]) / len(got[k]))
    w, own = word(lead), interval(order)
    return {"word": w, "main": interval(lead), "n": len(lead), "finds": count[0], "own": own, "favorites": bool(w == "THEY REPEAT" and own[1] > 0.5 + 1e-9),
            "behind_word": word(back), "behind": interval(back), "behind_n": len(back), "behind_finds": count[1]}


def same(mine, res):
    """The names of what differs"""
    b, o = res["behind"], res["own_order"]
    theirs = {"word": res["word"], "n": res["categories"], "finds": res["beside"]["finds"] if res["beside"] else 0, "favorites": o["may_be_called_favorites"],
              "behind_word": b["word"], "behind_n": b["categories"], "behind_finds": b["finds"]}
    bad = [k for k, v in theirs.items() if mine[k] != v]
    for k, t in (("main", (res["lead_left"], res["low"], res["high"])), ("own", (o["share"], o["low"], o["high"])), ("behind", (b["gap_left"], b["low"], b["high"]))):
        if any(x is not None and (y is None or abs(x - y) > 1e-7) for x, y in zip(mine[k], t)):
            bad.append(k)
    return bad


def main():
    res = json.loads((STUDY / "data/v94_verdicts.json").read_text(encoding="utf-8"))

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
    print("DIFFERENT" if bad else "SAME", bad or mine["word"], "| behind:", mine["behind_word"])
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
