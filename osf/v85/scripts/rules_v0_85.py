#!/usr/bin/env python3
"""rules_v0_85.py -- the rule of section 4, with no input and no output. Shared by the scorer and the made-up AIs. No label uses a random draw."""
import numpy as np
from scipy import stats

import config_v0_85 as K


def by_kind(values, kinds, f=np.mean):
    """(figure, low, high). The interval leaves out one kind of business at a time: with g kinds and the g figures that each leave one out, the
    standard error is the root of (g - 1)/g times the sum of squared distances from their mean; Student's t with g - 1 degrees of freedom."""
    v, k = np.asarray(values, float), np.asarray(kinds)
    ks = list(dict.fromkeys(kinds))
    g = len(ks)
    out = np.array([f(v[k != x]) if f is np.mean else f(v[k != x], k != x) for x in ks])
    est = float(f(v) if f is np.mean else f(v, np.ones(len(v), bool)))
    se = float(np.sqrt((g - 1) / g * ((out - out.mean()) ** 2).sum()))
    t = float(stats.t.ppf(0.5 + K.LEVEL / 2, g - 1))
    return [est, est - t * se, est + t * se]


def main_label(x):
    """x: the lift with its interval."""
    if round(x[0], 9) >= K.MIN_LIFT and x[1] > 0:
        return "CONFIRMED"
    return "FALSIFIED" if x[2] < K.MIN_LIFT else "UNDETERMINED"


def leader_label(x):
    """x: the leader's share less the owner's, on the owner's idea."""
    return "LEADER AHEAD" if x[1] > 0 else "OWNER AHEAD" if x[2] < 0 else "CAN'T TELL"


def checked_label(x):
    """x: lift of the claims that can be checked, less the lift of the others."""
    return "CHECKABLE CLAIMS LEAD MORE" if x[1] > 0 else "MOODS LEAD MORE" if x[2] < 0 else "CAN'T TELL"


def inside(values, kinds):
    """Places inside each kind, from -0.5 to 0.5, ties sharing theirs: so no kind weighs through its level."""
    v, k = np.round(np.asarray(values, float), 9), np.asarray(kinds)      # equal figures share a place even if the sums differ in the last digits
    out = np.zeros(len(v))
    for x in dict.fromkeys(kinds):
        i = k == x
        out[i] = (stats.rankdata(v[i]) - 0.5) / i.sum() - 0.5
    return out


def link(a, b, given, kinds):
    """Rank correlation of a and b inside the kinds, with the naming rate held. Interval by Fisher's z, whose error is one over the root of n - g - 3."""
    x, y, z = (inside(q, kinds) for q in (a, b, given))
    n, g = len(x), len(set(kinds))
    r = lambda p, q: float((p * q).sum() / np.sqrt((p * p).sum() * (q * q).sum())) if (p * p).sum() * (q * q).sum() > 0 else 0.0      # noqa: E731
    xy, xz, yz = r(x, y), r(x, z), r(y, z)
    p = (xy - xz * yz) / np.sqrt(max(1e-12, (1 - xz ** 2) * (1 - yz ** 2)))
    p = float(np.clip(p, -0.999999, 0.999999))
    e = float(stats.norm.ppf(0.5 + K.LEVEL / 2)) / np.sqrt(n - g - 3)
    return [p, float(np.tanh(np.arctanh(p) - e)), float(np.tanh(np.arctanh(p) + e))]


def link_label(x):
    return "BETTER KNOWN LINES LEAD MORE" if x[1] > 0 else "LITTLE OR NO LINK" if x[2] < K.SMALL_LINK else "CAN'T TELL"
