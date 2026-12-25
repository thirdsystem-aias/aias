"""score2_v0_95.py -- the registered result worked out a second time, by other formulas and with no code of the first scorer. Compares and writes nothing.

Ranks are counted pair by pair, the spreads come from a grid that is made finer in steps, and the average is found by elimination.
"""
import csv
import json
import math
import sys

from scipy.stats import t as student

import config_v0_95 as K


def order(v):
    v = [round(x, 10) for x in v]
    return [sum(y < x for y in v) + (sum(y == x for y in v) + 1) / 2 for x in v]


def corr(a, b):
    a, b, n = order(a), order(b), len(a)
    m = (n + 1) / 2
    top = sum((x - m) * (y - m) for x, y in zip(a, b))
    return top / math.sqrt(sum((x - m) ** 2 for x in a) * sum((y - m) ** 2 for y in b))


def block(rows, tb, tw):
    """Sums over studies, each study's block turned round by the formula for a diagonal plus a constant."""
    W = A = B = C = L = 0.0
    for g in {r[2] for r in rows}:
        z = [(y, 1 / (v + tw)) for y, v, h in rows if h == g]
        s0, s1, s2 = sum(w for _, w in z), sum(w * y for y, w in z), sum(w * y * y for y, w in z)
        f = tb / (1 + tb * s0)
        A += s0 - f * s0 * s0
        B += s1 - f * s0 * s1
        C += s2 - f * s1 * s1
        L += sum(-math.log(w) for _, w in z) + math.log(1 + tb * s0)
    m = B / A
    return m, 1 / A, C - B * B / A, L + math.log(A)


def fit(rows, nested):
    cost = lambda a, b: (lambda r: r[3] + r[2])(block(rows, a, b))      # noqa: E731
    # the spreads are searched as standard deviations
    ctr, h = (0.6 if nested else 0.0, 0.6), 0.6
    first = True
    for _ in range(26):
        k = 12 if first else 3
        g = lambda c: sorted({max(0.0, c + h * i / k) for i in range(-k, k + 1)})      # noqa: E731
        ctr = min(((a, b) for a in (g(ctr[0]) if nested else [0.0]) for b in g(ctr[1])), key=lambda p: cost(p[0] ** 2, p[1] ** 2))
        h *= 0.25 if first else 0.6
        first = False
    return ctr[0] ** 2, ctr[1] ** 2


def pooled(rows, nested):
    tb, tw = fit(rows, nested)
    m, var, q, _ = block(rows, tb, tw)
    k = len(rows)
    var *= max(1, q / (k - 1))
    s = len({r[2] for r in rows}) - 1
    c1, c2 = (student.ppf(.975, s), student.ppf(.975, s - 1)) if nested else (student.ppf(.975, k - 1), student.ppf(.975, k - 2))
    a, b = c1 * math.sqrt(var), c2 * math.sqrt(var + tb + tw)
    return dict(zip(("average", "low", "high", "next_low", "next_high"), map(math.tanh, (m, m - a, m + a, m - b, m + b))))


def rows_of(brand_rows, printed_rows):
    rho = {r["set"]: (float(r["rho"]), int(r["brands"]), int(r["ever_named"])) for r in printed_rows}
    for s in {r["set"] for r in brand_rows}:
        x = [(float(r["named"]), float(r["size"])) for r in brand_rows if r["set"] == s]
        if len({a for a, _ in x}) > 1:
            rho[s] = (corr(*zip(*x)), len(x), sum(a > 0 for a, _ in x))
    out = []
    for s, v in K.SETS.items():
        if v[5] == "main" and s in rho and rho[s][1] >= 8 and rho[s][2] >= 4:
            r, n, _ = rho[s]
            r = max(-.98, min(.98, r))
            out.append((math.atanh(r), (1 + r * r / 2) / (n - 3), v[0]))
    return out


def words(rows):
    a, b = pooled(rows, False), pooled(rows, True)
    if len(rows) < 10 or len({r[2] for r in rows}) < 5:
        return "NOT READ", "NOT READ", a, b
    zero = lambda p, q: "ABOVE ZERO" if a[p] > 0 and b[p] > 0 else "BELOW ZERO" if a[q] < 0 and b[q] < 0 else "ZERO IS INSIDE"      # noqa: E731
    return zero("low", "high"), zero("next_low", "next_high"), a, b


def same(one, two, a, b, res, tol=0.002):
    return one == res["average_reading"] and two == res["next_reading"] and all(abs(x[k] - y[k]) <= tol for x, y in ((a, res["sets_alone"]), (b, res["sets_in_studies"])) for k in x)


if __name__ == "__main__":
    import lock_v0_95 as L
    L.guard()
    rd = lambda n: list(csv.DictReader((K.INPUTS / n).open(encoding="utf-8")))      # noqa: E731
    w = words(rows_of(rd("brands_v0_95.csv"), rd("printed_v0_95.csv")))
    ok = same(*w, json.loads((K.DATA / "v95_verdicts.json").read_text())["result"])
    print("SAME" if ok else "DIFFERENT", w[0], "/", w[1])
    sys.exit(not ok)
