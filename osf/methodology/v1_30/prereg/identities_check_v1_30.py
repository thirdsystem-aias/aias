#!/usr/bin/env python3
"""identities_check_v1_30.py: checks the exact identities the v1.30 r0 text asserts,
on SYNTHETIC counts only (no archived file is read; test-only seed 130099).

1. On L6 (two models per provider) and N3 (one), pi = (1/3) * sum_p q_{b,p} (section 3.4).
2. Delta P_b = Delta C_c + Delta D_b, and the four named effects of a span sum to its change (4.1).
3. sum_{b in c} Delta D_b = 0, so SS splits with no cross term (4.1).
4. Provider parts: category-wide parts sum to Delta C_c, unit-specific parts to Delta D_b (4.2).
5. Swap null: all coins tails = observed; all heads = the two waves exchanged (4.4, gate G7).
6. Band edges 1/6, 1/2, 5/6 lie exactly on both grids (n/36 and n/54) (5.1).
"""
import random
from fractions import Fraction as F

rng = random.Random(130099)
L6 = {"anthropic": ["opus45", "sonnet45"], "openai": ["gpt4o", "gpt4omini"],
      "google": ["flash", "flashlite"]}
N3 = {"anthropic": ["fable52"], "openai": ["gpt6astra"], "google": ["argon"]}
CATS = {"c16": 16, "c24": 24}


def wave(panel, runs):
    """Synthetic answers: named[(cat, unit, model, question, run)] in {0, 1}."""
    return {(c, u, m, q, r): rng.random() < rng.random()
            for c, n in CATS.items() for u in range(n)
            for ms in panel.values() for m in ms for q in range(6) for r in range(runs)}


def rates(named, panel, runs):
    out = {}
    for c, n in CATS.items():
        for u in range(n):
            r_m = {m: F(sum(named[(c, u, m, q, r)] for q in range(6) for r in range(runs)), 6 * runs)
                   for ms in panel.values() for m in ms}
            q_p = {p: sum(r_m[m] for m in ms) / len(ms) for p, ms in panel.items()}
            pi = sum(r_m.values()) / len(r_m)
            assert pi == sum(q_p.values()) / 3                       # identity 1
            out[(c, u)] = (pi, q_p)
    return out


def split(a, b):
    """Delta C_c, Delta D_b and provider parts between two rate tables."""
    res = {}
    for c, n in CATS.items():
        C = lambda t: sum(t[(c, u)][0] for u in range(n)) / n
        Q = lambda t, p: sum(t[(c, u)][1][p] for u in range(n)) / n
        dC = C(b) - C(a)
        dD = {u: (b[(c, u)][0] - C(b)) - (a[(c, u)][0] - C(a)) for u in range(n)}
        assert sum(dD.values()) == 0                                  # identity 3
        dP = {u: b[(c, u)][0] - a[(c, u)][0] for u in range(n)}
        assert all(dP[u] == dC + dD[u] for u in range(n))             # identity 2
        assert sum(x * x for x in dP.values()) == n * dC * dC + sum(x * x for x in dD.values())
        for u in range(n):
            cat_parts = [F(1, 3) * (Q(b, p) - Q(a, p)) for p in L6]
            own_parts = [F(1, 3) * ((b[(c, u)][1][p] - a[(c, u)][1][p]) - (Q(b, p) - Q(a, p))) for p in L6]
            assert sum(cat_parts) == dC and sum(own_parts) == dD[u]   # identity 4
        res[c] = (dC, dD, dP)
    return res


t1, t2, t3 = (wave(L6, 1) for _ in range(3))
t4, t5 = (wave(N3, 3) for _ in range(2))
R = {k: rates(w, L6 if k in "t1 t2 t3" else N3, 1 if k in "t1 t2 t3" else 3)
     for k, w in (("t1", t1), ("t2", t2), ("t3", t3), ("t4", t4), ("t5", t5))}
steps = {"S12": split(R["t1"], R["t2"]), "S23": split(R["t2"], R["t3"]),
         "S34": split(R["t3"], R["t4"]), "S45": split(R["t4"], R["t5"])}
whole = split(R["t1"], R["t5"])
for c, n in CATS.items():                                             # identity 2, span X15
    for u in range(n):
        panel = steps["S34"][c][0]
        category = sum(steps[s][c][0] for s in ("S12", "S23", "S45"))
        brand = sum(steps[s][c][1][u] for s in ("S12", "S23", "S45"))
        interaction = steps["S34"][c][1][u]
        assert panel + category + brand + interaction == whole[c][2][u]


def swapped(a, b, coins):
    a2, b2 = dict(a), dict(b)
    for cell, heads in coins.items():
        if heads:
            for k in [k for k in a if k[2:] == cell]:
                a2[k], b2[k] = b[k], a[k]
    return a2, b2


cells = {k[2:] for k in t4}
for heads, expect in ((False, (t4, t5)), (True, (t5, t4))):           # identity 5
    got = swapped(t4, t5, {c: heads for c in cells})
    assert got == expect
for edge in (F(1, 6), F(1, 2), F(5, 6)):                              # identity 6
    assert (edge * 36).denominator == 1 and (edge * 54).denominator == 1
print("all identities hold on synthetic counts (seed 130099):",
      sum(CATS.values()), "units, 5 waves, 4 steps, span X15")

# ---------------------------------------------------------------------------
# r1 additions (review R30, items B1 (4) and N6). Synthetic values only.
# This check uses Python's `random`; the scorer will use numpy (section 10).
# ---------------------------------------------------------------------------
l13, x35 = split(R["t1"], R["t3"]), split(R["t3"], R["t5"])
for c, n in CATS.items():                                             # spans L13 and X35
    assert l13[c][0] == steps["S12"][c][0] + steps["S23"][c][0]
    for u in range(n):
        assert l13[c][1][u] == steps["S12"][c][1][u] + steps["S23"][c][1][u]
        assert (steps["S34"][c][0] + steps["S45"][c][0]
                + steps["S34"][c][1][u] + steps["S45"][c][1][u]) == x35[c][2][u]

EDGES = (F(1, 6), F(1, 2), F(5, 6))


def band(pi):
    """B0..B4 by section 5.1; a value equal to an edge goes to the upper band."""
    return 0 if pi == 0 else 1 + sum(pi >= e for e in EDGES)


def boundary(pi_a, pi_b):
    """Section 4.3a: units at the same bound at both waves get a fixed line and no split."""
    if pi_a == 0 and pi_b == 0:
        return "no change (not named at either wave)"
    if pi_a == 1 and pi_b == 1:
        return "no change (named in every answer at both waves)"
    return None


# B1: a never-named unit gets D change = -C change, which is why the boundary rule exists.
cat = {u: (F(0), F(0)) if u == 0 else (F(rng.randint(0, 36), 36), F(rng.randint(1, 36), 36)) for u in range(16)}
dC = sum(b - a for a, b in cat.values()) / 16
dD0 = (cat[0][1] - sum(b for _, b in cat.values()) / 16) - (cat[0][0] - sum(a for a, _ in cat.values()) / 16)
assert dD0 == -dC and dC != 0
assert boundary(*cat[0]) == "no change (not named at either wave)"
assert all(boundary(*v) is None for u, v in cat.items() if u != 0)
beyond = {u: True for u in cat}                                       # pretend every p < 0.05
counted = [u for u in cat if boundary(*cat[u]) is None and beyond[u]]
assert 0 not in counted and len(counted) == 15                        # boundary units leave the count


def top_q(vals):
    """Section 5.5: top quartile iff fewer than n/4 units are strictly higher (ties together)."""
    n = len(vals)
    return {u for u, v in vals.items() if 4 * sum(w > v for w in vals.values()) < n}


def bottom_q(vals):
    n = len(vals)
    return {u for u, v in vals.items() if 4 * sum(w < v for w in vals.values()) < n}


vals = {u: F(x, 36) for u, x in enumerate([9, 8, 7, 6, 6, 6, 5, 4, 3, 3, 2, 0, 0, 0, 0, 0])}
assert top_q(vals) == {0, 1, 2, 3, 4, 5}                              # three tied units at the cut stay in
assert bottom_q(vals) == {11, 12, 13, 14, 15}                         # all five zeros together
bounds = {0: (F(0), F(0)), 1: (F(0), EDGES[0]), 2: (EDGES[0], EDGES[1]),
          3: (EDGES[1], EDGES[2]), 4: (EDGES[2], F(1))}


def sticky(start, end_pi, w):
    """Section 5.7: keep the start band unless the end value lies more than w beyond its edges."""
    lo, hi = bounds[start]
    keep = (end_pi <= w) if start == 0 else (end_pi >= lo - w) if start == 4 else (lo - w <= end_pi < hi + w)
    return start if keep else band(end_pi)


w = F(1, 36)
assert sticky(2, F(1, 2), w) == 2 and sticky(2, F(1, 2) + F(1, 18), w) == 3
assert sticky(1, F(0), w) == 1 and sticky(0, F(1, 54), w) == 0 and sticky(0, F(1, 18), w) == 1
assert [band(x) for x in (F(0), F(1, 54), F(1, 6), F(1, 2), F(5, 6), F(1))] == [0, 1, 2, 3, 4, 4]


def nearest_rank(sorted_vals, q):
    """Section 10: q-th percentile = value at rank ceil(q * N / 100), 1-based, on the ascending sort."""
    n = len(sorted_vals)
    rank = -(-q * n // 100)
    return sorted_vals[int(rank) - 1]


xs = list(range(1, 10001))
assert nearest_rank(xs, 95) == 9500 and nearest_rank(xs, F(5, 2)) == 250 and nearest_rank(xs, F(195, 2)) == 9750
print("r1 additions hold: spans L13 and X35, boundary rule, quartile ties, sticky bands, nearest rank")
