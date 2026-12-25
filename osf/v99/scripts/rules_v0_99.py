#!/usr/bin/env python3
"""rules_v0_99.py -- the rules of section 4, with no input and no output. Shared by the scorer and the made-up AIs. No random draw.
A set in a category is an array brand x question: the share of the three models whose answer names the brand."""
import numpy as np
from scipy import stats

import config_v0_99 as K


def order(x, y):
    """Spearman's rank correlation of two lists of shares; equal shares (nine decimals) share a place; 0 if one list is flat."""
    a, b = (stats.rankdata(np.round(v, 9)) for v in (x, y))
    a, b = a - a.mean(), b - b.mean()
    d = np.sqrt((a @ a) * (b @ b))
    return float(a @ b / d) if d > 0 else 0.0


def move(x, y):
    """The middle distance of the brands whose two shares are 10% or more on average."""
    i = (x + y) / 2 >= K.FLOOR - 1e-9
    return float(np.median(np.abs(x - y)[i])) if i.any() else 0.0


def gap(X, Y, pairs=False):
    """What is left of the squared distance of two sets once the chance in the questions is taken out, as a share of p(1 - p).
    pairs: question j of X and question j of Y ask for the same need."""
    x, y = X.mean(1), Y.mean(1)
    noise = (X - Y).var(1, ddof=1) / X.shape[1] if pairs else X.var(1, ddof=1) / X.shape[1] + Y.var(1, ddof=1) / Y.shape[1]
    m = (x + y) / 2
    s = 2 * (m * (1 - m)).sum()
    return float((((x - y) ** 2) - noise).sum() / s) if s > 0 else 0.0


def interval(v):
    """Mean over categories and Student's 95% interval."""
    v = np.asarray(v, float)
    h = float(stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v)))
    return [float(v.mean()), float(v.mean()) - h, float(v.mean()) + h]


def main_label(o, t):
    if round(o[0], 9) >= K.ORDER and o[1] > K.ORDER_LOW and round(t[0], 9) <= K.MOVE:
        return "YES"
    return "NO" if o[2] < K.ORDER or t[1] > K.MOVE else "CAN'T TELL"


def why_no(o, t):
    return "both" if o[2] < K.ORDER and t[1] > K.MOVE else "order" if o[2] < K.ORDER else "move" if t[1] > K.MOVE else ""


def kind_label(x):
    """x: the gap by kind of question less the gap by writer."""
    return "KIND" if x[1] > 0 else "WRITER" if x[2] < 0 else "CAN'T TELL"


def closest(D):
    """D: {set: [gap to people's words, by category]} -> the nearest set, the second, the lead with its interval, the label."""
    o = sorted(D, key=lambda s: (round(float(np.mean(D[s])), 9), s))
    lead = interval(np.asarray(D[o[1]]) - np.asarray(D[o[0]]))
    return {"nearest": o[0], "second": o[1], "lead": lead, "label": o[0] if lead[1] > 0 else "CAN'T TELL"}


def study(S):
    """S: {category: {people, twins, ours}}; people's first 24 questions are the twins' needs, in the same order."""
    n = K.N_TWINS
    f = lambda a, b: ([order(S[c][a].mean(1), S[c][b].mean(1)) for c in S], [move(S[c][a].mean(1), S[c][b].mean(1)) for c in S])      # noqa: E731
    o, t = map(interval, f("people", "ours"))
    by_writer = [gap(S[c]["matched"], S[c]["twins"], True) for c in S]
    by_kind = [gap(S[c]["twins"], S[c]["ours"]) for c in S]
    x = interval(np.asarray(by_kind) - np.asarray(by_writer))
    return {"label": main_label(o, t), "why": why_no(o, t), "order": o, "move": t, "kind_or_writer": kind_label(x), "kind_less_writer": x, "gap_by_kind": interval(by_kind), "gap_by_writer": interval(by_writer), "n": n}
