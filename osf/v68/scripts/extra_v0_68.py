#!/usr/bin/env python3
"""extra_v0_68.py -- the analyses added before the lock (pre-registration sections 3.2 and 3.3). No file is read here."""
import numpy as np

import stats_v0_68 as T

NAMES = ("score", "ratio", "kappa", "ac1")


def ac1(X):
    """Gwet's AC1, question by question, per run, averaged over the runs where it exists (two at least).
    n = how many of the three models name the brand in a question; Pa = mean of [n(n-1) + (3-n)(2-n)] / 6;
    Pe = 2p(1-p), p = share of the run's answers that name it; AC1 = (Pa - Pe) / (1 - Pe)."""
    X, out, M = np.asarray(X), [], T.M
    for r in range(X.shape[2]):
        Y = X[:, :, r]
        Y = Y[:, :, (Y >= 0).all(axis=(0, 1))]
        if Y.shape[2] < T.F - 1:
            out.append(np.full(len(X), np.nan))
            continue
        n, p = Y.sum(1), Y.mean((1, 2))
        pa = ((n * (n - 1) + (M - n) * (M - n - 1)) / (M * (M - 1))).mean(1)
        pe = 2 * p * (1 - p)
        out.append((pa - pe) / (1 - pe))
    return T._mean_of_runs(out)


FN = {"score": T.score, "ratio": T.ratio, "kappa": T.kappa, "ac1": ac1}


def by_cat(fn, X, G):
    out = np.full(len(G), np.nan)
    for s in np.unique(G):
        out[G == s] = fn(X[G == s])
    return out


def common(V):
    """Brands with score, ratio, kappa and AC1 in every round."""
    return np.all([np.isfinite(v) for k in NAMES for v in V[k]], 0)


def points(*v):
    """[mean absolute change across, again, across minus again, mean signed change old to new], in points of the score."""
    o, n = v[:len(v) // 2], v[len(v) // 2:]
    a = np.mean([np.abs(x - y).mean() for x in o for y in n])
    b = np.mean([np.abs(q[i] - q[j]).mean() for q in (o, n) for i in range(len(q)) for j in range(i)])
    return [a, b, a - b, np.mean(n) - np.mean(o)]


def boot(f, vals, G, seed, draws):
    rng, idx = np.random.default_rng(seed), [np.where(G == s)[0] for s in np.unique(G)]
    b = np.array([f(*[v[i] for v in vals]) for i in (np.concatenate([rng.choice(q, len(q)) for q in idx]) for _ in range(draws))])
    return np.nanpercentile(b, [2.5, 97.5], axis=0)


def counts(X, V, G):
    """Brands left at each step: listed; named at least once in every round; six mentions in every round; score in every
    round; in the common set. By category too."""
    named = np.all([np.maximum(x, 0).sum((1, 2, 3)) > 0 for x in X], 0)
    six = np.all([np.maximum(x, 0).sum((1, 2, 3)) >= 6 for x in X], 0)
    sc = np.all([np.isfinite(v) for v in V["score"]], 0)
    six_by_round = [int((np.maximum(x, 0).sum((1, 2, 3)) >= 6).sum()) for x in X]
    steps = {"listed": np.ones(len(G), bool), "named_in_every_round": named, "six_mentions_in_every_round": six, "score_in_every_round": sc, "common_set": common(V)}
    return {**{k: {"all": int(m.sum()), **{str(s): int(m[G == s].sum()) for s in np.unique(G)}} for k, m in steps.items()}, "six_mentions_by_round": six_by_round}


def questions_too(X, fn, G, seed, draws):
    """The drop's 95% interval when brands AND the six questions of each category are drawn again. The same questions are
    drawn for both generations and rounds. A brand without a value in every round in a draw is left out of that draw."""
    rng, out = np.random.default_rng(seed), []
    for _ in range(draws):
        Z, g = [[] for _ in X], []
        for s in np.unique(G):
            i = rng.choice(np.where(G == s)[0], int((G == s).sum()))
            q = rng.integers(0, T.F, T.F)
            g.append(G[i])
            for z, x in zip(Z, X):
                z.append(fn(x[i][:, :, :, q]))
        v, g = [np.concatenate(z) for z in Z], np.concatenate(g)
        ok = np.all([np.isfinite(a) for a in v], 0)
        out.append(T.four(*[a[ok] for a in v], g[ok])[3])
    return [float(x) for x in np.nanpercentile(out, [2.5, 97.5])]


def extra(X, G, seed, draws, q_draws):
    """X: the rounds, older first [old 1, ..., new 1, ...], each brand x model x run x question."""
    V = {k: [by_cat(f, x, G) for x in X] for k, f in FN.items()}
    ok = common(V)
    res = {"counts": counts(X, V, G)}
    res["common_set"] = {k: T.analyse([np.where(ok, v, np.nan) for v in V[k]], G, seed, draws) for k in NAMES}
    inc = [by_cat(T.inclusion, x, G) for x in X]
    res["with_inclusion"] = {k: [round(T.corr(v[ok], i[ok], G[ok]), 6) for v, i in zip(V[k], inc)] for k in NAMES}
    s = [v[ok] for v in V["score"]]
    if ok.sum() >= 10:
        est, ci = points(*s), boot(points, s, G[ok], seed, draws)
        res["points"] = {k: {"est": float(est[i]), "lo": float(ci[0, i]), "hi": float(ci[1, i])} for i, k in enumerate(("across", "again", "across_minus_again", "signed_old_to_new"))}
    res["questions_too"] = {k: questions_too(X, FN[k], G, seed, q_draws) for k in ("score", "ratio", "kappa")}
    return res
