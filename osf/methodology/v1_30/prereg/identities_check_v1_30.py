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
