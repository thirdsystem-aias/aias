#!/usr/bin/env python3
"""A third scorer for v1.04, written by the reviewing session from the registration's text alone,
before it opened any of the study's scripts (commit bfd117a1). Two lines changed after that, both marked CHANGED: see DEVIATIONS.md, Entry 1. It takes plain rows, so it knows no file format:

    rows = [(category, set, question, model, [names]), ...]     one row an answer

Readings the text left open are marked OPEN.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
import math

from scipy.stats import t as student

MODELS = 3
SETS = 4


def order(count, tiebreak, alpha, brand):
    names = [n for n in count if n != brand and count[n] > 0]          # OPEN: a name never seen isn't on a list
    return sorted(names, key=lambda n: (-count[n], -tiebreak.get(n, 0), alpha(n)))


def share(answers, name):
    return F(sum(name in a for a in answers), len(answers))


def pairs(own, lead, out2):
    a, b = [n for n in own if n not in lead], [n for n in lead if n not in own]
    if not a or not b:
        return None
    d = [share(out2, x) - share(out2, y) for x in a for y in b]
    won = [F(1) if v > 0 else F(1, 2) if v == 0 else F(0) for v in d]
    return sum(d) / len(d), sum(won) / len(won)


def first_five(names, out2):
    c = Counter(n for a in out2 for n in a)
    return F(sum(sum(v > c[n] for v in c.values()) < 5 for n in names), len(names))


def cases(rows, alpha, length=3):
    """rows of ONE category -> list of cases, one for each brand and split"""
    by_q = defaultdict(dict)
    for _, s, q, m, names in rows:
        by_q[(s, q)][m] = frozenset(names)
    good = {k: v for k, v in by_q.items() if len(v) == MODELS}
    sets = sorted({s for _, s, *_ in rows})
    if len(sets) < SETS or any(sum(k[0] == s for k in good) < 10 for s in sets):
        return None
    out = []
    for first in combinations(sets, 2):
        h1 = [(m, a) for k, v in good.items() if k[0] in first for m, a in v.items()]
        h2 = [(m, a) for k, v in good.items() if k[0] not in first for m, a in v.items()]
        allc = Counter(n for _, a in h1 for n in a)
        for b in sorted(allc):
            o1 = [(m, a) for m, a in h1 if b not in a]
            o2 = [a for _, a in h2 if b not in a]
            if allc[b] * 10 < len(h1) or len(o1) < 12 or len(o2) < 12:
                continue
            ownc = Counter(n for _, a in o1 for n in a)
            own = order(ownc, allc, alpha, b)[:length]
            lead = order(allc, ownc, alpha, b)[:length]
            # each AI counts as often as it leaves the brand out
            wc = defaultdict(F)
            for m in {m for m, _ in h1}:
                mine = [a for mm, a in h1 if mm == m]
                w = sum(b not in a for a in mine)
                for n in {n for a in mine for n in a}:
                    wc[n] += F(w * sum(n in a for a in mine), len(mine))
            lead_ai = order(wc, ownc, alpha, b)[:length]
            out.append(dict(brand=b, split=first, own=own, lead=lead, lead_ai=lead_ai,
                            main=pairs(own, lead, o2), ai=pairs(order(ownc, wc, alpha, b)[:length], lead_ai, o2),      # CHANGED: a tie on the own list is decided by the list it is set against
                            hold=first_five(own, o2) if own else None,
                            hold_lead=first_five(lead, o2) if lead else None))
    return out


def summary(vals):
    n = len(vals)
    if n < 2:
        return dict(n=n, mean=float(sum(vals)) if n else None, lo=None, hi=None)
    m = sum(vals) / n
    sd = math.sqrt(sum((v - m) ** 2 for v in vals) / (n - 1))
    h = student.ppf(.975, n - 1) * sd / math.sqrt(n)
    return dict(n=n, mean=float(m), lo=float(m) - h, hi=float(m) + h)


def score(rows, alpha=lambda n: n, usable=None, length=3):
    cats = defaultdict(list)
    for r in rows:
        cats[r[0]].append(r)
    if usable is not None and len(usable) < 14:
        return dict(word="NO RESULT")
    res, looked = {}, {}
    for c, rs in sorted(cats.items()):
        if usable is not None and c not in usable:
            continue
        cs = cases(rs, alpha, length)
        if cs is None:
            continue
        looked[c] = cs
    out = {}
    for key in ("main", "ai"):
        pts, won = {}, {}
        for c, cs in looked.items():
            d = [x[key] for x in cs if x[key] is not None]
            if len(d) >= 3:
                pts[c] = sum(v[0] for v in d) / len(d)
                won[c] = sum(v[1] for v in d) / len(d)
        out[key] = dict(summary(list(pts.values())), points={c: float(v) for c, v in pts.items()},
                        won={c: float(v) for c, v in won.items()})
    m = out["main"]
    if m["n"] < 8:
        word = "CAN'T TELL"
    elif m["lo"] > 0:
        word = "YOUR LIST TELLS MORE"
    elif m["hi"] < 0:
        word = "THE LEADERBOARD TELLS MORE"
    else:
        word = "CAN'T TELL"
    # CHANGED: a brand whose list is empty has no share that holds (it crashed)
    # OPEN: these shares are taken over all brands looked at, then averaged over categories (with three cases, CHANGED)
    differ = {c: float(F(sum(x["main"] is not None for x in cs), len(cs))) for c, cs in looked.items() if len(cs) >= 3}
    have = lambda k: {c: [x[k] for x in cs if x[k] is not None] for c, cs in looked.items()}
    hold = {c: float(sum(v) / len(v)) for c, v in have("hold").items() if len(v) >= 3}
    hold_lead = {c: float(sum(v) / len(v)) for c, v in have("hold_lead").items() if len(v) >= 3}
    return dict(word=word, small=word.startswith("YOUR") and m["mean"] < .05, **out, differ=differ, hold=hold,
                hold_lead=hold_lead, cases=looked)
