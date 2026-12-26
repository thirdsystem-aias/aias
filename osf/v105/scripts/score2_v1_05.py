"""score2_v1_05.py -- second scorer, exact fractions, no function of the first one, written from section 4 of the registration by the same AI session as
the first; the rule that blocks a yes was added by the session that reviewed the study. It reads v0.80's codes at the commit that the result names, works out the word and the figures again, and stops if one differs."""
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
AIS = ("gemini-4-carbon", "claude-fable-5-2", "gpt-6-astra")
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
    return "CAN'T TELL" if lo is None else "THE DOOR OPENS" if lo > 1 + 1e-9 else "THE DOOR STAYS NARROW" if hi < 1 - 1e-9 else "CAN'T TELL"


def five(answers):
    """The usual names with their weights: whole places while there is room, and a shared rest for names that are level"""
    n, room, w = Counter(b for a in answers for b in a), 5, {}
    for k in sorted(set(n.values()), reverse=True):
        level = [b for b in n if n[b] == k]
        for b in level:
            w[b] = min(Q(1), Q(room, len(level)))
        room -= len(level)
        if room <= 0:
            break
    return w


def places(question, w):
    """Mean over the AIs that named somebody"""
    v = [5 * sum((w.get(b, Q(0)) for b in a), Q(0)) / len(a) for a in question if a]
    return sum(v) / len(v)


def work(codes, kind):
    """codes: {(category, question, ai): brands}; kind: {question: kind}"""
    door, plain, mean = [], [], lambda v: sum(v) / len(v)
    for c in sorted({k[0] for k in codes}):
        by = {}
        for q in sorted({k[1] for k in codes if k[0] == c}):
            if q in kind and all((c, q, a) in codes for a in AIS):
                three = [set(codes[c, q, a]) for a in AIS]
                if any(three):
                    by.setdefault(kind[q], []).append(three)
        E, S, P = by.get("everyday", []), by.get("special", []), by.get("money", []) + by.get("other", [])
        if len(E) < 6 or len(S) < 6:
            continue
        L = [five([a for j, q in enumerate(E) if j != i for a in q]) for i in range(len(E))]
        kept = lambda qs: mean([mean([places(q, w) for w in L]) for q in qs])
        s = kept(S)
        door.append(mean([places(q, w) for q, w in zip(E, L)]) - s)
        if len(P) >= 3:
            plain.append(kept(P) - s)
    m, w = interval(door), interval(plain)
    says = word(*m[1:])
    clear = w[1] is not None and w[1] > 1e-9 and 2 * w[0] >= m[0] - 1e-9
    mark = says == "THE DOOR OPENS" and not clear
    return {"word": "CAN'T TELL" if mark else says, "main": m, "n": len(door), "same": w, "n_same": len(plain), "mark": mark}


def same(mine, res):
    """The names of what differs"""
    r = res["same_writers"]
    bad = [k for k, v in (("word", res["word"]), ("n", res["categories"]), ("mark", res["may_be_the_writer"]), ("n_same", r["categories"])) if mine[k] != v]
    for k, t in (("main", (res["door"], res["low"], res["high"])), ("same", (r["mean"], r["low"], r["high"]))):
        if any(x is not None and (y is None or abs(x - y) > 1e-7) for x, y in zip(mine[k], t)):
            bad.append(k)
    return bad


def main():
    res = json.loads((STUDY / "data/v105_verdicts.json").read_text(encoding="utf-8"))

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
        if r["category"] in usable:
            b = [join.get((r["category"], x[1:]), x) if x.startswith("~") else x for x in r["brands"].split("|") if x]
            codes[r["category"], r["question"], r["model"]] = [x for x in b if x]
    mine = work(codes, {r["question"]: r["kind"] for r in csv.DictReader(open(STUDY / "prereg/kinds_v1_05.csv", encoding="utf-8"))})
    bad = same(mine, res)
    print("DIFFERENT" if bad else "SAME", bad or mine["word"])
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
