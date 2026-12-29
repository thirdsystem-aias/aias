"""recount_v0_99.py -- written AFTER the score. It works out the figures of v0.99 again from the public files, without the study's rules or scorer; only the
lines of v0.80 go through the study's name reader. It also mixes the questions of the two lists and deals them again 1,000 times, to see what chance alone gives.
That last part wasn't registered, has no label and changes none. Usage: recount_v0_99.py V99_DIR OUT_DIR"""
import csv, json, sys, os
from collections import defaultdict, Counter
from pathlib import Path
from statistics import median, mean, stdev, variance
import random
V = Path(sys.argv[1])
T975 = 2.3646242515927844      # Student, 7 degrees of freedom
rd = lambda p: list(csv.DictReader(open(p, encoding="utf-8")))
rows = rd(V / "data/v99_coded.csv")
cats = ["skincare", "jeans", "makeup", "jackets", "cookware", "luggage", "shampoo", "mattresses"]
MS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
A = {}
for r in rows:
    if r["answered"] == "1":
        A.setdefault((r["category"], r["set"], int(r["number"])), {})[r["model"]] = {x for x in r["names"].split("; ") if x}
ref = {(r["category"], int(r["number"])): r["ref"] for r in rows if r["set"] == "ours"}
sys.path.insert(0, str(V / "scripts")); sys.dont_write_bytecode = True
import read_v0_99 as RD
v80 = rd(V / "prereg/brands_v0_99.csv")
first = {c: {r["brand"] for r in v80 if r["category"] == c} for c in cats}
top3 = {c: {r["brand"] for r in v80 if r["category"] == c and r["top_three"] == "1"} for c in cats}
qs = lambda c, s: sorted(n for (c_, s_, n), m in A.items() if c_ == c and s_ == s and len(m) == 3)


def shop(c, pool=None):
    n = Counter(b for q in (pool or [A[c, "people", k] for k in qs(c, "people")]) for m in q.values() for b in m)
    return set(sorted(n, key=lambda b: (-n[b], RD.key(b), b))[:24])


listed = {c: sorted(first[c] | shop(c)) for c in cats}


def share(answers, brands, ms=MS):
    """per brand: list over questions"""
    return [[sum(b in q[m] for m in ms) / len(ms) for q in answers] for b in brands]


def ranks(v):
    v = [round(x, 9) for x in v]
    pos = defaultdict(list)
    for i, x in enumerate(sorted(v)):
        pos[x].append(i + 1)
    return [mean(pos[x]) for x in v]


def rho(x, y):
    a, b = ranks(x), ranks(y)
    ma, mb = mean(a), mean(b)
    sa, sb = sum((p - ma) ** 2 for p in a), sum((q - mb) ** 2 for q in b)
    return sum((p - ma) * (q - mb) for p, q in zip(a, b)) / (sa * sb) ** .5 if sa * sb else 0.0


def mv(x, y):
    d = [abs(p - q) for p, q in zip(x, y) if (p + q) / 2 >= .1 - 1e-9]
    return median(d) if d else 0.0


def gp(X, Y, paired=False):
    num = den = 0
    for a, b in zip(X, Y):
        ma, mb = mean(a), mean(b)
        noise = variance([p - q for p, q in zip(a, b)]) / len(a) if paired else variance(a) / len(a) + variance(b) / len(b)
        num += (ma - mb) ** 2 - noise
        m = (ma + mb) / 2
        den += 2 * m * (1 - m)
    return num / den if den else 0.0


def ci(v):
    h = T975 * stdev(v) / len(v) ** .5
    return [mean(v), mean(v) - h, mean(v) + h]


def lab(o, t):
    return "YES" if o[0] >= .7 and o[1] > .5 and t[0] <= .15 else "NO" if o[2] < .7 or t[1] > .15 else "CAN'T TELL"


def main(lst, ms=MS):
    o, t = [], []
    for c in cats:
        P = [mean(x) for x in share([A[c, "people", k] for k in qs(c, "people")], lst[c], ms)]
        O = [mean(x) for x in share([A[c, "ours", k] for k in qs(c, "ours")], lst[c], ms)]
        o.append(rho(P, O)), t.append(mv(P, O))
    return o, t


out = {}
o, t = main(listed)
out["order"], out["move"], out["label"] = ci(o), ci(t), lab(ci(o), ci(t))
gk, gw, ktm = [], [], []
for c in cats:
    tw = qs(c, "twins"); both = [k for k in tw if k in qs(c, "people")]
    S = lambda s, ks: share([A[c, s, k] for k in ks], listed[c])      # noqa: E731
    P, W, O = S("people", both), S("twins", both), S("ours", qs(c, "ours"))
    gk.append(gp(W, O)), gw.append(gp(P, W, True)), ktm.append(mv([mean(x) for x in W], [mean(x) for x in O]))
out["gap_kind"], out["gap_writer"], out["kind_less_writer"], out["kind_move"] = ci(gk), ci(gw), ci([a - b for a, b in zip(gk, gw)]), mean(ktm)
out["by_category"] = {c: {"order": a, "move": b, "gk": x, "gw": y} for c, a, b, x, y in zip(cats, o, t, gk, gw)}
for m in MS:
    a, b = main(listed, [x for x in MS if x != m]); out["without " + m] = [ci(a), ci(b), lab(ci(a), ci(b))]
a, b = main({c: [x for x in listed[c] if x not in top3[c]] for c in cats}); out["without top three"] = [ci(a), ci(b), lab(ci(a), ci(b))]
a, b = main({c: sorted(first[c]) for c in cats}); out["v80 24 alone"] = [ci(a), ci(b), lab(ci(a), ci(b))]
for s in ("people", "ours"):
    n = [b not in first[c] for (c, s_, k), m in A.items() if s_ == s for q in m.values() for b in q]
    out["outside " + s] = sum(n) / len(n)
for s, z in (("twins", "same_twin"), ("bare", "same_bare")):
    v = []
    for (c, s_, k), m in A.items():
        if s_ == s and (c, "people", k) in A:
            for mm, q in m.items():
                x, y = q & set(listed[c]), A[c, "people", k].get(mm, set()) & set(listed[c])
                if x | y: v.append(len(x & y) / len(x | y))
    out[z] = mean(v)
# v0.80's answers
B = {}
for r in rd(V / "prereg/inputs/v80_coded.csv"):
    if r["category"] in cats:
        B.setdefault((r["category"], r["set"], r["question"]), {})[r["model"]] = set(RD.names(r["lines"].replace("|", "\n") + "\n\n", r["category"]))
day, near = [], defaultdict(list)
for c in cats:
    P = share([A[c, "people", k] for k in qs(c, "people")], listed[c])
    for s in ("grid", "claude", "openai", "google"):
        near[s].append(gp(P, share([m for (c_, s_, q), m in sorted(B.items()) if c_ == c and s_ == s and len(m) == 3], listed[c])))
    ks = [k for k in qs(c, "ours")]
    old = {q: m for (c_, s_, q), m in B.items() if c_ == c}
    ks = [k for k in ks if len(old.get(ref[c, k], {})) == 3]
    day.append(mv([mean(x) for x in share([A[c, "ours", k] for k in ks], listed[c])], [mean(x) for x in share([old[ref[c, k]] for k in ks], listed[c])]))
out["day"], out["near"] = mean(day), {s: mean(x) for s, x in near.items()}
z = sorted(near, key=lambda s: mean(near[s])); out["nearest"] = z[0]; out["lead"] = ci([p - q for p, q in zip(near[z[1]], near[z[0]])])
# chance: the two lists mixed and dealt again. Beyond the study: how often such a deal gets each label, and how often its order is as low as ours (post hoc)
rng = random.Random(767); D = []; L = Counter(); L2 = Counter(); D2 = []; N = 1000
M = {c: [[sum(b in q[m] for m in MS) / 3 for b in listed[c]] for q in [A[c, "people", k] for k in qs(c, "people")] + [A[c, "ours", k] for k in qs(c, "ours")]] for c in cats}
pool = {c: [A[c, "people", k] for k in qs(c, "people")] + [A[c, "ours", k] for k in qs(c, "ours")] for c in cats}
allb = {c: sorted({b for q in pool[c] for m in q.values() for b in m} | first[c]) for c in cats}
col = lambda X, i: [sum(X[j][k] for j in i) / len(i) for k in range(len(X[0]))]
for _ in range(N):
    a, b, a2, b2 = [], [], [], []
    for c in cats:
        i = list(range(len(M[c]))); rng.shuffle(i); k = len(qs(c, "people"))
        x, y = col(M[c], i[:k]), col(M[c], i[k:])
        a.append(rho(x, y)), b.append(mv(x, y))
        if _ < 300:      # the shoppers' 24 picked again from the dealt answers, as the registration's rule does
            l = sorted(first[c] | shop(c, [pool[c][j] for j in i[:k]]))
            x2 = [mean(v) for v in share([pool[c][j] for j in i[:k]], l)]; y2 = [mean(v) for v in share([pool[c][j] for j in i[k:]], l)]
            a2.append(rho(x2, y2)), b2.append(mv(x2, y2))
    D.append((mean(a), mean(b))); L[lab(ci(a), ci(b))] += 1
    if a2: D2.append(mean(a2)); L2[lab(ci(a2), ci(b2))] += 1
out["chance"] = {"order": mean(x for x, _ in D), "move": mean(x for _, x in D), "deals": N, "labels": dict(L), "order at or under ours": sum(x <= mean(o) for x, _ in D) / N, "move at or over ours": sum(x >= mean(t) for _, x in D) / N, "lowest order": min(x for x, _ in D), "largest move": max(x for _, x in D),
                 "with the shoppers' list picked again": {"deals": len(D2), "order": mean(D2), "at or under ours": sum(x <= mean(o) for x in D2) / len(D2), "labels": dict(L2)}}
out["brands"] = {"listed": sum(map(len, listed.values())), "added": {c: len(set(listed[c]) - first[c]) for c in cats}}
# v0.75's margin
def held(sh):
    v = []
    for c in cats:
        x = col(M[c][:len(qs(c, "people"))], range(len(qs(c, "people")))); y = col(M[c][len(qs(c, "people")):], range(len(qs(c, "ours"))))
        if sh: y = rng.sample(y, len(y))
        for p, q in zip(x, y):
            m = (48 * p + 24 * q) / 72
            if 1e-9 < m < 1 - 1e-9: v.append(abs(p - q) <= 1.959964 * (m * (1 - m) * (.55901 * (1 / 48 + 1 / 24) + 2 * .14893)) ** .5 + 1e-9)
    return mean(v)
out["margin"] = [held(False), mean(held(True) for _ in range(200))]
# the brands file: the same shares?
f = {(r["category"], r["brand"]): r for r in rd(V / "data/brands_result_v0_99.csv")}; bad = 0
for c in cats:
    for s in ("people", "twins", "ours"):
        for b, x in zip(listed[c], share([A[c, s, k] for k in qs(c, s)], listed[c])):
            bad += abs(float(f[c, b][s]) - 100 * mean(x)) > .051
out["brands_file"] = {"rows": len(f), "differences": bad}
# counts
s_ = rd(V / "prereg/searches_v0_99.csv"); r_ = rd(V / "prereg/searches_read_v0_99.csv")
raw = [json.loads(x) for x in open(V / "data/v99_raw.jsonl", encoding="utf-8")]
out["counts"] = {"found": len(r_), "usable": sum(r["decision"] == "usable" for r in r_), "asked": len([r for r in s_ if int(r["place"]) <= 48]), "kinds": dict(Counter(r["kind"] for r in s_ if int(r["place"]) <= 48)), "rows": len(rows), "answered": sum(r["answered"] == "1" for r in rows),
                 "raw": len(raw), "from": min(x["started_utc"] for x in raw if x.get("started_utc")), "to": max(x["finished_utc"] for x in raw if x.get("finished_utc")), "keys": sorted(raw[0])}
j = rd(V / "data/joins_v0_99.csv"); out["joins"] = {"rows": len(j), "sample": j[0]}
json.dump({**out["chance"], "note": "worked out after the score; not registered, no label"}, open(Path(sys.argv[2]) / "chance_after_the_score.json", "w"), indent=1)
json.dump(out, open(Path(sys.argv[2]) / "recount.json", "w"), indent=1, ensure_ascii=False)
v = json.load(open(V / "data/v99_verdicts.json")); b = v["beside"]
near_ = lambda p, q: all(abs(x - y) < 1e-6 for x, y in zip(p, q))
chk = {"order": near_(out["order"], v["order"]), "move": near_(out["move"], v["move"]), "label": out["label"] == v["label"], "gk": near_(out["gap_kind"], v["gap_by_kind"]), "gw": near_(out["gap_writer"], v["gap_by_writer"]), "kw": near_(out["kind_less_writer"], v["kind_less_writer"]),
       "lead": near_(out["lead"], v["closest"]["lead"]), "near": near_([out["near"][s] for s in sorted(near)], [v["closest"]["gaps"][s] for s in sorted(near)]), "day": abs(out["day"] - v["closest"]["move_between_the_days"]) < 1e-6,
       "alone": near_(out["v80 24 alone"][0], b["with_v0_80_s_24_alone"]["order"]), "top3": near_(out["without top three"][0], b["without_the_three_most_named"]["order"]), "models": all(near_(out["without " + m][0], b["without_a_model"][m]["order"]) and near_(out["without " + m][1], b["without_a_model"][m]["move"]) for m in MS),
       "outside": near_([out["outside people"], out["outside ours"]], [b["names_outside_v0_80_s_24"][k] for k in ("people", "ours")]), "same": near_([out["same_twin"], out["same_bare"]], [b["same_names_search_and_sentence"], b["same_names_with_and_without_our_question"]]),
       "kindmove": abs(out["kind_move"] - b["move_by_kind_and_by_repeat"]["twins_against_ours"]) < 1e-6, "cats": all(abs(out["by_category"][c][k] - b["one_category"][c][q]) < 1e-6 for c in cats for k, q in (("order", "order"), ("move", "move"), ("gk", "gap_by_kind"), ("gw", "gap_by_writer")))}
print(json.dumps(chk)); print({k: out[k] for k in ("chance", "margin", "brands_file", "brands", "counts", "joins", "same_twin", "same_bare")})
