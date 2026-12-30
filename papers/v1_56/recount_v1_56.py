#!/usr/bin/env python3
"""recount_v1_56.py -- the figures of the v1.56 texts worked out again from the public files, without the study's scorers or the texts' program (standard library only).
Written before the score. It says nothing about the real answers unless the result is READY. It gives no label.
Usage: recount_v1_56.py DATA [PROVENANCE]     DATA: the folder with coded_v1_56.csv and result_v1_56.json. PROVENANCE: provenance.json of the texts, whose counts are compared too"""
import csv
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

D = Path(sys.argv[1])
PRE = Path(__file__).resolve().parents[2] / "osf/methodology/v1_56/prereg"
R = json.loads((D / "result_v1_56.json").read_text(encoding="utf-8"))
C = list(csv.DictReader((D / "coded_v1_56.csv").open(encoding="utf-8")))
P = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))["values"] if len(sys.argv) > 2 else None
checks = []


def same(what, a, b, tol=1e-6):
    checks.append((what, a == b if a is None or b is None or isinstance(a, str) else abs(a - b) <= tol))


def tail(x, n, p):
    """The chance of x or more hits among n, for a true share p."""
    return math.fsum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(x, n + 1))


def solve(f):
    lo, hi = 0.0, 1.0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    return (lo + hi) / 2


def student(df, q=.975):
    """The quantile of Student's t, by summing its density with Simpson's rule."""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    f = lambda x: c * (1 + x * x / df) ** (-(df + 1) / 2)      # noqa: E731
    area = lambda t, m=2000: .5 + t / m / 3 * math.fsum((1 if i in (0, m) else 4 if i % 2 else 2) * f(i * t / m) for i in range(m + 1))      # noqa: E731
    lo, hi = 0.0, 50.0
    for _ in range(60):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if area(t) < q else (lo, t)
    return (lo + hi) / 2


T = {}


def share(rows, hit):
    """Hits, answers, share and the wider of the two ranges at each end."""
    x, n = sum(map(hit, rows)), len(rows)
    if not n:
        return x, n, None, None, None
    by = defaultdict(lambda: [0, 0])
    for r in rows:
        by[r["owner_group"]][0] += hit(r)
        by[r["owner_group"]][1] += 1
    g = len(by)
    if g < 2:
        return x, n, x / n, None, None
    out = [(x - a) / (n - b) for a, b in by.values()]
    m = math.fsum(out) / g
    T.setdefault(g, student(g - 1))
    h = T[g] * math.sqrt((g - 1) / g * math.fsum((v - m) ** 2 for v in out))
    lo = 0.0 if x == 0 else solve(lambda p: tail(x, n, p) - .025)
    hi = 1.0 if x == n else solve(lambda p: .025 - (1 - tail(x + 1, n, p)))
    return x, n, x / n, max(0.0, min(lo, x / n - h)), min(1.0, max(hi, x / n + h))


def compare(what, got, want):
    for k, v in zip(("hits", "n", "value", "lo", "hi"), got):
        same(f"{what}, {k}", v, want[k])


one, two = (lambda r: r["reader_1"] == "wrong"), (lambda r: r["reader_2"] == "wrong")
flag = lambda r: one(r) and two(r)      # noqa: E731
full = lambda r: bool(r["reader_1"] and r["reader_2"])      # noqa: E731
bad, good = ([r for r in C if r["planted"] == v] for v in ("wrong", "right"))
read_good = [r for r in good if full(r)]
real = [r for r in C if not r["planted"]]
both = [r for r in real if full(r)]
compare("caught", share(bad, flag), R["H1_flags_hold"]["caught"])
compare("wrongly flagged", share(read_good, flag), R["H1_flags_hold"]["false_flags"])
same("judged real answers", len(both), R["answers_judged_by_both"])
if both:
    compare("same verdict", share(both, lambda r: r["reader_1"] == r["reader_2"]), R["agreement"]["same_verdict"])
planted = {(p["planted_id"], p["verdict"], p["form"]) for p in map(json.loads, (PRE / "planted_v1_56.jsonl").read_text(encoding="utf-8").splitlines())}
checks.append(("the planted answers are the locked ones", planted == {(r["answer_id"], r["planted"], r["planted_form"]) for r in C if r["planted"]}))
for v, rows in (("wrong", bad), ("right", good)):
    for f, w in R["planted"]["flagged_by_form"][v].items():
        same(f"form {v} {f}", sum(flag(r) for r in rows if r["planted_form"] == f), w["flagged"])
if R["fact_check"] == "READY":
    for v in ("right", "wrong", "not stated"):
        compare("real " + v, share(both, lambda r, v=v: r["reader_1"] == r["reader_2"] == v), R["shares"]["all"][v])
    compare("real, readers differ", share(both, lambda r: r["reader_1"] != r["reader_2"]), R["shares"]["all"]["readers differ"])
    compare("real, one reader said wrong", share(both, lambda r: one(r) or two(r)), R["shares"]["wrong_by_at_least_one_reader"])
    later = {(r["fact_id"], r["model"]): r for r in both if r["round"] == "2"}
    first = [r for r in both if r["round"] == "1" and flag(r) and (r["fact_id"], r["model"]) in later]
    compare("flags that come back", share(first, lambda r: flag(later[r["fact_id"], r["model"]])), R["shares"]["flags_come_back"])
if P:      # what the texts add to the scorer's figures
    n = len(bad) + len(good)
    luck = sum(map(one, bad + good)) / n * sum(map(two, bad + good)) / n
    same("luck", luck, P["luck"]["value"])
    for k, v in {"found1": sum(map(one, bad)), "found2": sum(map(two, bad)), "accused1": sum(map(one, read_good)), "accused2": sum(map(two, read_good)), "past": sum(not one(r) and not two(r) for r in bad), "only1": sum(one(r) and not two(r) for r in bad),
                 "only2": sum(two(r) and not one(r) for r in bad), "either_c": sum(one(r) or two(r) for r in bad), "either_w": sum(one(r) or two(r) for r in read_good), "plain": sum(flag(r) for r in bad if r["planted_form"] == "0"), "hedged": sum(flag(r) for r in bad if r["planted_form"] != "0"),
                 "need": next(x for x in range(len(bad) + 1) if x and solve(lambda p: tail(x, len(bad), p) - .025) > .8), "most": max((x for x in range(len(read_good)) if solve(lambda p: .025 - (1 - tail(x + 1, len(read_good), p))) < .05), default=None)}.items():
        same("texts: " + k, str(v), P[k]["printed"])
wrong = [w for w, ok in checks if not ok]
print(f"{len(checks)} figures recounted, {len(wrong)} differ", wrong)
sys.exit(bool(wrong))
