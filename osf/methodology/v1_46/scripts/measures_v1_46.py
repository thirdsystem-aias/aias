"""measures_v1_46.py -- seven ways to count a brand in answers, how far each moves between question sets, and how many pairs of brands it tells apart.

An answer is the list of listed brands it names, in the order of their first mention. A set of questions is a list of questions; each question holds
one list of answers for each AI. Answers are averaged within an AI, then over the AIs, then over the questions, so each question counts the same.
"""
import numpy as np

import config_v1_46 as K


def table(questions, brands):
    """questions: [[[answer, ...] for each AI] for each question] -> ({measure: brand x question}, listed brands an answer, by question)"""
    at = {b: i for i, b in enumerate(brands)}
    X = {k: np.zeros((len(brands), len(questions))) for k in ("share", "first", "weight", "peranswer", "rank")}
    n = np.zeros(len(questions))
    for j, q in enumerate(questions):
        for ai in q:
            w = 1 / len(ai) / len(q)
            for a in ai:
                n[j] += w * len(a)
                for r, b in enumerate(a, 1):
                    i = at[b]
                    X["share"][i, j] += w
                    X["first"][i, j] += w * (r == 1)
                    X["weight"][i, j] += w / np.log2(1 + r)
                    X["peranswer"][i, j] += w / len(a)
                    X["rank"][i, j] += w * (len(a) - r + 1) / len(a)
    return X, n


def value(t, k):
    """The measure of every brand over the set."""
    X, n = t
    if k == "mentions":
        return X["share"].sum(1) / n.sum()
    if k == "odds":
        p = (X["share"].mean(1) * 36 + 0.5) / 37            # pulled a little away from 0 and 1, alike for sets of any size
        return np.log(p / (1 - p))
    return X[k].mean(1)


def by_question(t, k):
    """Values by question whose spread gives the error of the measure (first-order for the two that are no plain averages)."""
    X, n = t
    if k == "mentions":
        v = value(t, k)[:, None]
        return v + (X["share"] - v * n) / n.mean()
    if k == "odds":
        m = X["share"].mean(1)[:, None]
        p = (m * 36 + 0.5) / 37
        return np.log(p / (1 - p)) + (X["share"] - m) * (36 / 37) / (p * (1 - p))
    return X[k]


def kept(sets, floor=K.FLOOR):
    return np.mean([t[0]["share"].mean(1) for t in sets], 0) >= max(floor, 1e-9) - 1e-9


def move(sets, k, keep):
    """The typical move of a brand between two sets, divided by the spread between brands."""
    v = np.array([value(t, k)[keep] for t in sets])
    if k == "odds":
        v = v - v.mean(1, keepdims=True)
    pairs = [((v[i] - v[j]) ** 2).mean() / 2 for i in range(len(v)) for j in range(i)]
    return float(np.sqrt(np.mean(pairs)) / v.mean(0).std(ddof=1))


def separates(sets, k, keep):
    """The share of pairs of brands whose difference is more than 1.96 standard errors, the error coming from the questions."""
    Z = np.concatenate([by_question(t, k)[keep] for t in sets], 1)
    m, C, (i, j) = Z.mean(1), np.cov(Z), np.tril_indices(len(Z), -1)
    se = np.sqrt(np.maximum(C[i, i] + C[j, j] - 2 * C[i, j], 0) / Z.shape[1])
    return float((np.abs(m[i] - m[j]) > 1.96 * se + 1e-9).mean())
