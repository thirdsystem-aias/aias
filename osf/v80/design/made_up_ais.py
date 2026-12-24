#!/usr/bin/env python3
"""made_up_ais.py -- the tests of v0.80 on made-up AIs, 16 categories, 4 question sets of 12, 3 models, 1 run.
Archive-like worlds draw categories, questions and answers from the archived codings (as simulate_places.py). The others have simple rules."""
import sys

REPS = int(sys.argv[1]) if len(sys.argv) > 1 else 100
sys.argv = [sys.argv[0]]
import numpy as np      # noqa: E402
import pandas as pd      # noqa: E402

import simulate_places as S      # noqa: E402
import groups_v0_80 as G      # noqa: E402

rng, C = np.random.default_rng(800002), list(S.cubes().values())
CATS, SETS, PER, NB = 16, 4, 12, 24
W = np.repeat(np.arange(SETS), PER)


def pick(score, k):
    """brand x question x model scores -> 1 for the k highest of each answer"""
    r = (-score).argsort(axis=0).argsort(axis=0)
    return (r < k).astype(float)


def archive(style):
    def f():
        a = C[rng.integers(len(C))][1]
        t = a.mean(axis=(1, 2, 3))
        q, (Q, M, R) = rng.integers(a.shape[1], size=len(W)), a.shape[1:]
        y = a[:, q[:, None], np.arange(M)[None], rng.integers(R, size=(len(W), M))]
        sh = rng.normal(0, 1, (len(t), SETS)) * np.sqrt(style * t * (1 - t))[:, None]
        p = np.clip(y + sh[:, W][:, :, None], 0, 1)
        return (rng.random(p.shape) < p).astype(float)
    return f


def shape(x):
    return np.broadcast_to(x, (NB, len(W), 3)).copy()


def fame(noise):      # one fame for each brand, the same for all models; the question is ignored
    return lambda: pick(shape(rng.normal(0, 1, NB)[:, None, None]) + rng.gumbel(0, noise, (NB, len(W), 3)), 5)


def same_list():      # each model has one list of five and always gives it; the lists come from shared fame
    f = rng.normal(0, 1, NB)[:, None, None]
    return pick(shape(f + rng.normal(0, 0.7, (NB, 1, 3))), 5)


def one_model():      # one model has a favorite and always names it; the two others name brands at random
    y = pick(rng.random((NB, len(W), 3)), 5)
    y[:, :, 0] = pick(shape(rng.normal(0, 1, NB)[:, None, None]), 5)[:, :, 0]
    return y


def set_only():      # who wrote the questions decides everything: each set has its own order of brands
    return pick(rng.normal(0, 1, (NB, SETS))[:, W][:, :, None] + rng.gumbel(0, .3, (NB, len(W), 3)), 5)


def question_only():      # each question has its own order of brands: no brand leads
    return pick(rng.normal(0, 1, (NB, len(W)))[:, :, None] + rng.gumbel(0, .3, (NB, len(W), 3)), 5)


def favorite(lead):      # in every category one brand is really `lead` ahead of a second one that sits at 50%; both depend on the question (kappa 0.5) and on its author
    def f():
        p = np.r_[0.5 + lead, 0.5, rng.uniform(0.02, 0.4, NB - 2)]
        q = np.clip(rng.beta(p[:, None], 1 - p[:, None], (NB, len(W))) + (rng.normal(0, 1, (NB, SETS)) * np.sqrt(0.056 * p * (1 - p))[:, None])[:, W], 0, 1)
        return (rng.random((NB, len(W), 3)) < q[:, :, None]).astype(float)
    return f


def coin():
    return pick(rng.random((NB, len(W), 3)), 5)


WORLDS = {"Like the archive, authors differ as measured (0.056)": archive(0.056), "Like the archive, authors differ twice as much (0.125)": archive(0.125), "Like the archive, authors differ far more (0.25)": archive(0.25),
          "Like the archive, authors don't differ": archive(0.0), "Fame alone, steady": fame(0.3), "Fame alone, noisy": fame(1.0), "Always the same list": same_list,
          "One model has a favorite, two answer at random": one_model, "The author of the questions decides all": set_only,
          "One real favorite, 5 points ahead": favorite(.05), "One real favorite, 15 points ahead": favorite(.15), "One real favorite, 25 points ahead": favorite(.25), "One real favorite, 35 points ahead": favorite(.35),
          "Each question has its own answer": question_only, "Names at random": coin}


def main():
    rows = []
    for name, f in WORLDS.items():
        lab, val = [], []
        for _ in range(REPS):
            Y = [f() for _ in range(CATS)]
            h = np.array([G.holds(y, W) for y in Y])
            m, lo, hi = G.interval(h[:, 0])
            d, dlo, _ = G.interval(h[:, 0] - h[:, 1])
            fav = sum(G.most_named(y, W) is not None for y in Y)
            o = G.interval([G.one_ai(y) for y in Y])
            a = G.interval([G.number_one(y, W) for y in Y])
            mix = np.mean([G.number_one(y, G.mixed(W)) for y in Y])
            holds = G.label_holds(lo, hi, d, dlo, float(h[:, 1].mean()), 0.70)
            lab.append((holds, G.label(a[1], a[2], 0.80), G.label(o[1], o[2], 0.5)))
            val.append((m, h[:, 1].mean(), np.mean([len(G.first_group(y, W)) for y in Y]), fav, o[0], a[0], mix, (h[:, 0] < 0.75).sum()))
        pc = lambda i: " / ".join(f"{100 * np.mean([x[i] == k for x in lab]):.0f}" for k in ("CONFIRMED", "UNDETERMINED", "FALSIFIED"))      # noqa: E731
        v = np.mean(val, axis=0)
        fv = [x[3] for x in val]
        rows.append({"made-up AI": name, "held": round(v[0], 2), "by luck": round(v[1], 2), "group size": round(v[2], 1), "clear firsts of 16": f"{v[3]:.1f} ({np.percentile(fv, 5):.0f}-{np.percentile(fv, 95):.0f})", "same first, two writers": round(v[5], 2), "same first, mixed lists": round(v[6], 2), "same first, two models": round(v[4], 2), "categories under 0.75": round(v[7], 1),
                     "check c/u/f": pc(0), "H_NumberOne c/u/f": pc(1), "H_One c/u/f": pc(2)})
    t = pd.DataFrame(rows)
    t.to_csv(S.HERE / "made_up_ais.csv", index=False)
    pd.set_option("display.width", 260)
    print(t.to_string(index=False))


if __name__ == "__main__":
    main()
