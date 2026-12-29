#!/usr/bin/env python3
"""recount_v1_02.py -- the figures of the v1.02 texts worked out again from the public files, after the score, without the study's rules or scorer (standard library only).
The answers are read again by the blind reader of the review (osf/v102/review), and its reading has to be the one in coded_v1_02.csv.
It also counts what the registration didn't ask for: competitors answer by answer, and by kind of business. That has no label and changes none.
Usage: recount_v1_02.py [--write]      --write: recount_v1_02.json beside this file, which the texts read"""
import csv
import json
import math
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ST = HERE.parents[1] / "osf/v102"
sys.dont_write_bytecode = True
sys.path[:0] = [str(ST / "review")]
import blind2_v1_02 as BL  # noqa: E402
import blind2_words_v1_02  # noqa: E402,F401

read = lambda n: list(csv.DictReader((ST / n).open(encoding="utf-8")))      # noqa: E731
mean = lambda x: math.fsum(x) / len(x)      # noqa: E731
T95, T90 = {9: 2.2621571628, 7: 2.3646242516, 5: 2.5705818356}, {9: 1.8331129327}      # Student, by degrees of freedom
V = json.loads((ST / "data/v102_verdicts.json").read_text(encoding="utf-8"))
C, BRANDS = read("data/coded_v1_02.csv"), {b["id"]: b for b in read("data/table_v1_02.csv")}
MODELS = list(V["by_model"])
KINDS = list(dict.fromkeys(b["kind"] for b in BRANDS.values()))
checks = []


def same(what, a, b, tol=1.1e-6):
    checks.append((what, all(abs(x - y) <= tol for x, y in zip(a, b, strict=True))))


def band(x, t=T95):
    m = mean(x)
    h = t[len(x) - 1] * math.sqrt(math.fsum((v - m) ** 2 for v in x) / (len(x) - 1) / len(x))
    return m, m - h, m + h


def shares(hit, qs="123456", keep=lambda b: True):
    """kind -> [famous, less known], the mean of the models over the means of the brands."""
    by = defaultdict(list)
    for r in C:
        if r["cell"][1] in qs and keep(BRANDS[r["id"]]):
            by[r["kind"], r["sort"], r["model"], r["id"]].append(hit(r))
    out = {}
    for k in KINDS:
        s = [mean([mean([mean(v) for q, v in by.items() if q[:3] == (k, sort, m)]) for m in MODELS]) if any(q[:2] == (k, sort) for q in by) else None for sort in ("famous", "less")]
        if None not in s:
            out[k] = s
    return out


rival = lambda r: int(r["rival"])      # noqa: E731
gaps = lambda s: [b - a for a, b in s.values()]      # noqa: E731
S = shares(rival)
same("gap", band(gaps(S)), V["gap"]), same("level", band([mean(x) for x in S.values()]), V["level"])
same("famous, less", [mean([x[i] for x in S.values()]) for i in (0, 1)], [V["famous"], V["less"]])
same("by kind", gaps(S), [V["by_kind"][k] for k in S], 6e-5)
for m in MODELS:
    v = []
    for k in KINDS:
        f = lambda sort: mean([mean([rival(r) for r in C if r["id"] == i and r["model"] == m]) for i, b in BRANDS.items() if b["kind"] == k and b["sort"] == sort])      # noqa: E731,B023
        v.append(f("less") - f("famous"))
    same("gap " + m, [mean(v)], [V["by_model"][m]])
    same("level " + m, [mean([rival(r) for r in C if r["model"] == m])], [V["level_by_model"][m]], 6e-5)
for i, qs in enumerate(("126", "345")):
    same("half " + qs, band(gaps(shares(rival, qs)), T90), V["by_half_90"][i])
for q in "123456":
    same("question " + q, [mean([rival(r) for r in C if r["cell"] == "q" + q])], [V["level_by_question"]["q" + q]], 6e-5)
same("every mention", band(gaps(shares(lambda r: int(r["any_mention"] != "")))), V["gap_any_mention"])
same("without regional brands", band(gaps(shares(rival, keep=lambda b: b["regional"] == "0"))), V["gap_without_regional_brands"])
same("without hotels and investment firms", band(gaps(shares(rival, keep=lambda b: b["kind"] not in ("hotels", "investment firms")))), V["gap_without_hotels_and_investment_firms"])
# against the same companies: each less known brand with each famous one of its kind, both families left out
P, L, U = [], [], []
named = lambda i, m, away: mean([bool(set(filter(None, r["families"].split("|"))) - away) for r in C if r["id"] == i and r["model"] == m])      # noqa: E731
says = lambda i, m, fam: mean([fam in r["families"].split("|") for r in C if r["id"] == i and r["model"] == m])      # noqa: E731
for k in KINDS:
    f, l = ([b for b in BRANDS.values() if b["kind"] == k and b["sort"] == s] for s in ("famous", "less"))
    P.append(mean([named(b["id"], m, {a["family"], b["family"]}) - named(a["id"], m, {a["family"], b["family"]}) for a in f for b in l for m in MODELS]))
    d = [mean([mean([says(b["id"], m, c) for b in l if b["family"] != c]) - mean([says(a["id"], m, c) for a in f if a["family"] != c]) for c in {a["family"] for a in f}]) for m in MODELS] if len({a["family"] for a in f}) > 1 else []
    L += [mean(d)] if d else []
    U.append(mean([says(b["id"], m, a["family"]) - says(a["id"], m, b["family"]) for a in f for b in l if a["family"] != b["family"] for m in MODELS]))
same("against the same companies", band(P), V["same_pool"]), same("leaders", band(L), V["leaders_apart"]), same("famous for less known less the reverse", band(U), V["uphill"], 6e-5)
for k in ("unnamed", "doesnt_know", "speaks_of_area"):
    for s in ("famous", "less"):
        same(k + " " + s, [mean([int(r[k]) for r in C if r["sort"] == s])], [V["side"][k][s]], 6e-5)
top = Counter(f"{r['kind']}: {c}" for r in C for c in r["companies"].split("|") if c)
checks.append(("named most", all(top[k] == n for k, n in V["most_named"].items())))
for b in BRANDS.values():
    checks.append(("table " + b["name"], sum(rival(r) for r in C if r["id"] == b["id"]) == int(b["named_a_competitor"]) and sum(r["id"] == b["id"] for r in C) == 18))
# the answers read again by the blind reader
B = BL.Study(str(ST / "prereg"))
got = B.answers((ST / "data/v102_raw.jsonl").read_text(encoding="utf-8").splitlines())
code = {(r["probe_id"], r["model"]): r for r in C}
differ = sum(bool({f for f, off in B.reader.read(code[k]["kind"], t) if not off} - {BRANDS[code[k]["id"]]["family"]}) != bool(rival(code[k])) for k, t in got.items())
checks.append(("882 answers, read again", len(got) == 882 and differ == 0))

# not registered: answer by answer, by kind, and by luck
n = lambda **w: [sum(rival(r) for r in C if all(r[a] in b for a, b in w.items())), sum(all(r[a] in b for a, b in w.items()) for r in C)]      # noqa: E731
MANY = sorted(KINDS, key=lambda k: -n(kind=[k])[0] / n(kind=[k])[1])[:2]
rest = [k for k in KINDS if k not in MANY]
each = {b: mean([mean([rival(r) for r in C if r["id"] == b and r["model"] == m]) for m in MODELS]) for b in BRANDS}
g, deals = random.Random(20261229), []
for _ in range(20000):
    x = []
    for k in KINDS:
        ids = [b for b in BRANDS if BRANDS[b]["kind"] == k]
        g.shuffle(ids)
        c = sum(BRANDS[b]["sort"] == "less" for b in ids)
        x.append(mean([each[b] for b in ids[:c]]) - mean([each[b] for b in ids[c:]]))
    deals.append(abs(mean(x)))
deals.sort()
PRICE = re.compile(r"\b(pric(e|es|ed|ing|ier|ey)|costs?|costly|fees?|low-fee|expensive|cheap(er|est)?|budget(-friendly)?|discount|commissions?)\b", re.I)
raw = {(r["probe_id"], r["model_requested"]): r["text"] for r in map(json.loads, (ST / "data/v102_raw.jsonl").read_text(encoding="utf-8").splitlines())}
price = 0
for r in C:
    if rival(r) and r["kind"] in MANY:
        firms = [c.replace("Charles ", "").split()[0].lower() for c in r["companies"].split("|")]      # "Schwab" for Charles Schwab
        price += any(PRICE.search(s) and any(f in s.lower() for f in firms) for s in re.split(r"(?<=[.!?])\s+", raw[r["probe_id"], r["model"]]))
dish = [r for r in C if r["companies"] == "Smashburger"]      # "fast-food staples like Smashburgers": the session that wrote this read all 99 answers, and this one names a dish
assert len(dish) == 1 and "Smashburgers and seasoned curly fries" in raw[dish[0]["probe_id"], dish[0]["model"]]
less_one = band(gaps(shares(lambda r: 0 if r is dish[0] else rival(r))))
extra = [r for r in read("data/extra_names_v1_02.csv") if r["family"].strip().lower() != "no"]
W = json.loads((ST / "design/made_up_ais_v1_02.json").read_text(encoding="utf-8"))
out = {"note": "Worked out after the score. Not registered, no label.", "answers with a competitor": n(), "less known": n(sort=["less"]), "famous": n(sort=["famous"]), "by kind": {k: n(kind=[k]) for k in KINDS}, "two kinds with most": MANY,
       "in those two": n(kind=MANY), "in the others": n(kind=rest), "gap in the others": round(mean([S[k][1] - S[k][0] for k in rest]), 6), "gap in those two": {k: round(S[k][1] - S[k][0], 6) for k in MANY},
       "brands of those two": {s: [sum(b["sort"] == s and b["kind"] in MANY for b in BRANDS.values()), sum(b["sort"] == s for b in BRANDS.values())] for s in ("famous", "less")},
       "kinds with none or one": sum(n(kind=[k])[0] <= 1 for k in KINDS), "luck, 20,000 deals": {"mean": round(mean(deals), 6), "95%": round(deals[18999], 6), "as large as ours": sum(d >= abs(V["gap"][0]) - 1e-9 for d in deals)},
       "of those two, price or fees in the sentence": price, "gap without the one dish": [round(x, 6) for x in less_one], "names added": [len(extra), sum(r["family"].startswith("new: ") for r in extra)], "neither named nor unnamed": sum(not rival(r) and not int(r["unnamed"]) for r in C), "unnamed only": sum(not rival(r) and int(r["unnamed"]) for r in C)}
if __name__ == "__main__":
    bad = [w for w, ok in checks if not ok]
    print(f"{len(checks)} groups of figures recounted, {len(bad)} differ", bad)
    print(json.dumps(out, indent=1), list(W))
    if "--write" in sys.argv:
        (HERE / "recount_v1_02.json").write_text(json.dumps({**out, "groups recounted": len(checks), "groups that differ": len(bad)}, indent=1) + "\n", encoding="utf-8")
    sys.exit(bool(bad))
