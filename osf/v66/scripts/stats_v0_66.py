#!/usr/bin/env python3
"""stats_v0_66.py -- the interval and the three-way label of the pre-registration (section 2)."""
from scipy.stats import beta


def cp(x, n, conf=0.95):
    """Two-sided Clopper-Pearson interval."""
    if n <= 0:
        return (0.0, 1.0)
    a = (1 - conf) / 2
    return (0.0 if x == 0 else float(beta.ppf(a, x, n - x + 1))), (1.0 if x == n else float(beta.ppf(1 - a, x + 1, n - x)))


def label_low(lo, hi, bar):
    """Is a rate low? CONFIRMED if the whole interval is at or below the bar, FALSIFIED if it is wholly above."""
    return "CONFIRMED" if hi <= bar else ("FALSIFIED" if lo > bar else "UNDETERMINED")
