"""third_v1_05.py -- a third scorer, by the session that reviewed v1.05, from section 4 of the registration. That session had read the two other scorers
before, so this isn't a blind one. Plain lists and floats, no function of the others.

codes: {(category, question, ai): [brands]}, usable categories only; kind: {question: kind}"""
from statistics import fmean, stdev

from scipy.stats import t

AIS = {"claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"}


def usual_five(answers):
    votes = {}
    for a in answers:
        for b in a:
            votes[b] = votes.get(b, 0) + 1
    ranked, out, free = sorted(votes.items(), key=lambda x: -x[1]), {}, 5
    while ranked and free > 0:
        level = [b for b, n in ranked if n == ranked[0][1]]
        out.update({b: 1.0 if len(level) <= free else free / len(level) for b in level})
        free, ranked = free - len(level), ranked[len(level):]
    return out


def held(question, five):
    return fmean(5 * sum(five.get(b, 0) for b in a) / len(a) for a in question if a)


def ci(v):
    if len(v) < 8:
        return (fmean(v) if v else None), None, None
    h = t.ppf(.975, len(v) - 1) * stdev(v) / len(v) ** .5
    return fmean(v), fmean(v) - h, fmean(v) + h


def third(codes, kind):
    tree = {}
    for (c, q, ai), b in codes.items():
        if ai in AIS and q in kind:
            tree.setdefault(c, {}).setdefault(q, {})[ai] = set(b)
    doors, seconds = [], []
    for c, qs in tree.items():
        group = {"everyday": [], "special": [], "plain": []}
        for q, a in qs.items():
            k = "plain" if kind[q] in ("money", "other") else kind[q]
            if len(a) == 3 and any(a.values()) and k in group:
                group[k].append(list(a.values()))
        every, special, plain = group.values()
        if min(len(every), len(special)) < 6:
            continue
        fives = [usual_five([a for q in every[:i] + every[i + 1:] for a in q]) for i in range(len(every))]
        outside = lambda g: fmean(held(q, f) for q in g for f in fives)
        s = outside(special)
        doors.append(fmean(held(q, f) for q, f in zip(every, fives)) - s)
        if len(plain) >= 3:
            seconds.append(outside(plain) - s)
    d, w, e = ci(doors), ci(seconds), 1e-9
    word, stopped = "CAN'T TELL", False
    if d[1] is not None and d[2] < 1 - e:
        word = "THE DOOR STAYS NARROW"
    elif d[1] is not None and d[1] > 1 + e:
        stopped = w[1] is None or w[1] <= e or w[0] < d[0] / 2 - e
        word = word if stopped else "THE DOOR OPENS"
    return {"word": word, "main": d, "n": len(doors), "same": w, "n_same": len(seconds), "mark": stopped}
