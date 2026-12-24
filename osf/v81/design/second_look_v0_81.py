#!/usr/bin/env python3
"""second_look_v0_81.py -- the main rule of v0.81 on other made-up AIs, by the session that reviewed the kit. It uses none of the study's functions:
the measure and the rule are written again from section 3 of the registration.

World: 16 categories, 45 brands, 48 questions by four writers. A brand's pull in a question = fame + the AI's own taste + what the question wants
(three hidden traits) + the writer + chance; the five strongest are named. The AIs differ in how much weight fame and the question get, in chance,
in taste and in how many names they give. Usage: second_look_v0_81.py [worlds a row]"""
import csv
import sys
from pathlib import Path

import numpy as np
from scipy import stats

W = int(sys.argv[1]) if len(sys.argv) > 1 else 400
C, B, Q = 16, 45, 48


def answers(g, U, noise, lengths):
    """-> ranked places (0 = first) and how many names each question gets"""
    z = U + g.gumbel(0, noise, U.shape)
    place = np.empty(U.shape, int)
    np.put_along_axis(place, np.argsort(-z, axis=0), np.arange(B)[:, None], axis=0)
    return place, g.integers(lengths[0], lengths[1] + 1, Q)


def category(g, fourth, odd):
    fame = g.standard_t(6, B) * 1.1
    traits, wants = g.normal(0, 1, (B, 3)), g.normal(0, .38, (3, Q))
    asked, writer = traits @ wants, np.repeat(g.normal(0, .25, (B, 4)), 12, axis=1)
    spread, Y, rep = g.uniform(.08, .55), [], None
    for k in range(4):
        f = fourth if k == 3 else {}
        U = fame[:, None] * f.get("fame", 1) + (g.normal(0, spread, B) * odd[k] * f.get("taste", 1))[:, None] + f.get("asked", 1) * asked + writer
        p, n = answers(g, U, .15 * f.get("chance", 1), f.get("names", (5, 5)))
        if k == 3:
            p2, n2 = answers(g, U, .15 * f.get("chance", 1), f.get("names", (5, 5)))
            rep = np.mean([len(set(np.where(p[:, q] < n[q])[0]) & set(np.where(p2[:, q] < n2[q])[0])) / max(n[q], n2[q]) for q in range(Q)])
        Y.append((p, n))
    short = np.min([n for _, n in Y], axis=0)
    y = np.stack([(p < short).astype(float) for p, _ in Y])          # AI x brand x question
    if fourth.get("misspelled"):                                      # these brands of the fourth AI stand under a name nobody joined
        bad = g.random(B) < fourth["misspelled"]
        extra = np.zeros_like(y)
        extra[3, bad], y[3, bad] = y[3, bad], 0
        y = np.concatenate([y, extra], axis=1)
    return y, rep


def table(y):
    """Pairs of different questions only: full double sum less the diagonal."""
    s = y.sum(2)
    X = (s @ s.T - np.einsum("abq,cbq->ac", y, y)) / (Q * (Q - 1))
    return X / np.sqrt(np.outer(np.diag(X), np.diag(X)))


def rule(T, rep, who=3):
    """T: categories x 4 x 4. The label if `who` stands where DeepSeek stands."""
    us = [i for i in range(4) if i != who]
    g = np.array([(t[us[0], us[1]] + t[us[0], us[2]] + t[us[1], us[2]]) / 3 - t[who, us].mean() for t in T])
    lo, hi = stats.t.interval(.95, len(g) - 1, g.mean(), stats.sem(g))
    mean = [np.mean([t[i, [j for j in range(4) if j != i]].mean() for t in T]) for i in range(4)]
    if lo > 0 and g.mean() >= .05 and mean[who] < min(mean[i] for i in us) and rep >= .5:
        return "C", g.mean()
    return ("F" if hi < .05 else "U"), g.mean()


def lone_out(y):
    """The kit's own check: names that one AI alone gives are taken out."""
    return y[:, (y.sum(2) > 0).sum(0) > 1]


def best_case(y):
    """Every unlisted name that the fourth AI alone gives is taken for the brand that brings the fourth closest to the three."""
    y = y.copy()
    rest = y[:3].mean((0, 2))
    lone = [b for b in range(B, y.shape[1]) if y[3, b].any() and not rest[b]]
    for b in sorted(lone, key=lambda b: -y[3, b].sum()):
        room = [(rest[k] - y[3, k].mean(), k) for k in range(B) if not (y[3, k] * y[3, b]).any()]
        d, k = max(room)
        if d > 0:
            y[3, k] += y[3, b]
            y[3, b] = 0
    return y


ROWS = [("Of the same kind as the three", {}, 0), ("Smaller: chance x 3, half the attention to the question, fame counts 1.3 times", dict(chance=3, asked=.5, fame=1.3), 0),
        ("Smaller still: chance x 5, fame counts 1.6 times, 3 to 5 names", dict(chance=5, asked=.5, fame=1.6, names=(3, 5)), 0), ("Smaller, and a taste of its own (x 1.5)", dict(chance=3, asked=.5, fame=1.3, taste=1.5), 0),
        ("Only noisier: chance x 8", dict(chance=8), 0), ("Thinks longer: half the chance, 1.5 times the attention", dict(chance=.5, asked=1.5), 0),
        ("Thinks longer: twice the attention, fame counts 0.8 times", dict(chance=.5, asked=2, fame=.8), 0),
        ("One brand in 50 under a spelling nobody joined", dict(misspelled=.02), 0), ("One brand in 20", dict(misspelled=.05), 0), ("One brand in 10", dict(misspelled=.10), 0),
        ("One brand in 10, and really different (taste x 2)", dict(misspelled=.10, taste=2), 0),
        ("Each AI has its own oddness, a little (0.2)", {}, .2), ("Each AI has its own oddness, as in the kit (0.35)", {}, .35), ("Each AI has its own oddness, a lot (0.6)", {}, .6),
        ("Really different: taste x 1.5", dict(taste=1.5), 0), ("Really different: taste x 2", dict(taste=2), 0)]


def main():
    out = []
    for i, (name, fourth, sd) in enumerate(ROWS):
        g, L, G, rp, us, S1, S2 = np.random.default_rng([393, i]), [], [], [], [], [], []
        for _ in range(W):
            odd = np.exp(g.normal(0, sd, 4))
            Y, r = zip(*[category(g, fourth, odd) for _ in range(C)])
            T, r = [table(y) for y in Y], np.mean(r)
            lab = [rule(T, r if k == 3 else 1, k) for k in range(4)]
            L.append([x[0] for x in lab])
            G.append(lab[3][1])
            rp.append(r)
            us.append(np.mean([(t[0, 1] + t[0, 2] + t[1, 2]) / 3 for t in T]))
            if fourth.get("misspelled"):
                S1.append(rule([table(lone_out(y)) for y in Y], r)[0])
                S2.append(rule([table(best_case(y)) for y in Y], r)[0])
        L = np.array(L)
        pc = lambda x: f"{100 * np.mean(x):.1f}"      # noqa: E731
        out.append({"made-up fourth AI": name, "the three among themselves": f"{np.mean(us):.2f}", "gap": f"{np.mean(G):.3f}", "same names asked twice": f"{np.mean(rp):.2f}", "confirmed %": pc(L[:, 3] == "C"), "undetermined %": pc(L[:, 3] == "U"), "falsified %": pc(L[:, 3] == "F"),
                    "rule says it of one of the three %": pc((L[:, :3] == "C").any(1)), "confirmed without lone names %": pc(np.array(S1) == "C") if S1 else "", "confirmed in the best case for spelling %": pc(np.array(S2) == "C") if S2 else ""})
        print(list(out[-1].values()), flush=True)
    with open(Path(__file__).with_suffix(".csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)


if __name__ == "__main__":
    main()
