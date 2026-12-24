"""likeness_v0_81.py -- how alike the brands of two AIs are in one category, and the rule of the main test. No random draw anywhere.

y      array brand x question x AI, 1 if the answer names the brand. The fourth AI (the last one) is DeepSeek.

alike(a, b) compares how often each brand is named: 1 if both AIs name the same brands in the same proportions, 0 if they share none.
It is the cosine of the two lists of rates, with one change. Rates from 48 questions carry chance, and chance alone makes two equal AIs look
different. So each product is taken over pairs of DIFFERENT questions only, which has the chance of the draw of questions and of the single
answer taken out on average. Values a little over 1 can occur and are kept. The cosine doesn't care how many names an AI gives.
"""
import numpy as np
from scipy.stats import t as student

MARGIN = 0.05        # the smallest distance that counts as "further"
STEADY = 0.50        # DeepSeek asked twice has to give this share of the same names, else "different" can't be told from "noisier"
EPS = 1e-9


def cross(a, b):
    """Mean over all pairs of different questions of (names of a in one question) x (names of b in the other), summed over brands."""
    n = a.shape[1]
    return ((a.sum(axis=1) * b.sum(axis=1)).sum() - (a * b).sum()) / (n * (n - 1))


def alike(a, b):
    d = cross(a, a) * cross(b, b)
    return float(cross(a, b) / np.sqrt(d)) if cross(a, a) > EPS and cross(b, b) > EPS else float("nan")


def even(answers):
    """answers: for one question, one list of names an AI, in the order given. -> the same lists, all cut to the length of the shortest.
    So an AI that names fewer brands isn't "different" for that. A question to which an AI names nobody doesn't count: None."""
    k = min(len(a) for a in answers)
    return [a[:k] for a in answers] if k else None


def again(a, b):
    """The same question asked twice: names in both answers / the longer of the two."""
    return len(set(a) & set(b)) / max(len(a), len(b)) if a or b else 1.0


def pairs(y):
    k = y.shape[2]
    s = np.full((k, k), np.nan)
    for i in range(k):
        for j in range(i):
            s[i, j] = s[j, i] = alike(y[:, :, i], y[:, :, j])
    return s


def gap(s):
    """One category: how alike the first three are among themselves, less how alike the fourth is to them. Above 0: the fourth is further away."""
    return float((s[0, 1] + s[0, 2] + s[1, 2]) / 3 - (s[3, 0] + s[3, 1] + s[3, 2]) / 3)


def to_the_others(s):
    """For each of the four AIs, its mean likeness to the three others."""
    return np.nanmean(s, axis=1)


def interval(x):
    x = np.asarray(x, float)
    h = student.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return float(x.mean()), float(x.mean() - h), float(x.mean() + h)


def verdict(S, steady, enough=True):
    """S: one 4 x 4 table a category; steady: mean of again() for DeepSeek. -> the result of the main test"""
    m, lo, hi = interval([gap(s) for s in S])
    o = np.mean([to_the_others(s) for s in S], axis=0)
    last = bool(o[3] < o[:3].min() - EPS)
    if not enough:
        lab = "UNDETERMINED"
    elif lo > 0 and m >= MARGIN and last and steady >= STEADY:
        lab = "CONFIRMED"
    else:
        lab = "FALSIFIED" if hi < MARGIN else "UNDETERMINED"
    return {"gap": m, "low": lo, "high": hi, "likeness_to_the_three_others": [float(x) for x in o], "deepseek_is_the_least_alike": last, "same_names_when_asked_twice": float(steady), "label": lab}


def top_five_shared(a, b):
    """Plain count for readers: of the five brands each AI names most, the share that both have. Brands level at the fifth place count in part."""
    def w(x):
        p = x.mean(axis=1)
        if (p > 0).sum() <= 5:
            return (p > 0).astype(float)
        c = np.sort(p)[-5]
        up, at = p > c + EPS, np.abs(p - c) <= EPS
        return up + at * (5 - up.sum()) / at.sum()
    return float(np.minimum(w(a), w(b)).sum() / 5)
