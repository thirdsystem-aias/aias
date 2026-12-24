"""groups.py -- v0.80: how the order is printed when brands can't be told apart, and the tests. No random draw anywhere.

y      array brand x question x model, 1 if the answer names the brand (runs averaged first)
sets   array question -> number of the question set (who wrote it)
STYLE  how far a brand's rate moves because of who wrote the questions, as a share of p(1-p); fixed before the calls

A brand is level with the leader unless the leader's advantage is larger than its margin:
  margin = Z * sqrt( variance over questions of the paired difference / n  +  STYLE * (p1(1-p1) + p2(1-p2)) / number of sets )
"""
import numpy as np
from scipy.stats import t as student

STYLE = 0.056     # from the archive (two AI authors, v1.29); not re-estimated on this study's answers
Z = 2.0           # chosen by simulation (calibrate_z.csv): the true first brand stays in the first group in 95% of lists or more
FLOOR = 0.10      # brands in under 10% of answers are listed and not placed
LEAD = 0.10       # "named most" needs at least 10 points over the second
EPS = 1e-9


def rates(y):
    return y.mean(axis=(1, 2))


def spread(x):
    x = np.clip(x, 0.0, 1.0)
    return x * (1 - x)


def level_with(y, sets, lead, others, style=STYLE, z=Z):
    """The brands of `others` that can't be told apart from `lead`."""
    p, q = rates(y), y.mean(axis=2)
    k, n = len(set(np.asarray(sets).tolist())), y.shape[1]
    return [b for b in others if p[lead] - p[b] <= EPS + z * np.sqrt((q[lead] - q[b]).var(ddof=1) / n + style * (spread(p[lead]) + spread(p[b])) / k)]


def groups(y, sets, style=STYLE, z=Z, floor=FLOOR, only_first=False):
    """Every placed brand in groups. The highest brand left opens a group; all brands level with it join. Equal rates are always level."""
    p = rates(y)
    left, out = [int(b) for b in np.argsort(-p, kind="stable") if p[b] >= floor - EPS], []
    while left:
        g = [left[0]] + level_with(y, sets, left[0], left[1:], style, z)
        out.append(g)
        left = [b for b in left if b not in g]
        if only_first:
            break
    return out


def first_group(y, sets, style=STYLE, z=Z):
    g = groups(y, sets, style, z, only_first=True)
    return g[0] if g else []


def firsts(p):
    """Every brand that is first or level first."""
    return np.flatnonzero(p >= p.max() - EPS)


def most_named(y, sets, style=STYLE, z=Z):
    """The one brand that may be called "named most", or None. All of: alone in the first group; 10 points or more over the second;
    first or level first with at least two of the three models; first or level first in every question set."""
    p, sets = rates(y), np.asarray(sets)
    g = first_group(y, sets, style, z)
    if len(g) != 1 or (len(p) > 1 and p[g[0]] - np.sort(np.delete(p, g[0]))[-1] < LEAD - EPS):
        return None
    b, one = g[0], sorted(set(sets.tolist()))
    models = sum(b in firsts(y[:, :, m].mean(axis=1)) for m in range(y.shape[2]))
    asked = sum(b in firsts(rates(y[:, sets == a])) for a in one)
    return b if models >= min(2, y.shape[2]) and asked == len(one) else None


def holds(y, sets):
    """H_Holds, one category: the first group made from all question sets but one, against the brand (or brands) most named in the set left out.
    -> share of sets where that brand is in the group, and what a group of that size drawn from the placed brands would get."""
    sets, hit, luck = np.asarray(sets), [], []
    for a in sorted(set(sets.tolist())):
        rest, out = y[:, sets != a], rates(y[:, sets == a])
        g, top = first_group(rest, sets[sets != a]), firsts(out)
        placed = max(int((rates(rest) >= FLOOR - EPS).sum()), 1)
        hit.append(np.isin(top, g).mean() if out.max() > 0 else 0.0)
        luck.append(min(len(g) / placed, 1.0))
    return float(np.mean(hit)), float(np.mean(luck))


def same_first(shares):
    """Mean over all pairs of lists: 1 if both have the same first brand; level firsts count in part."""
    f = [set(firsts(p).tolist()) for p in shares]
    if len(f) < 2:
        return float("nan")
    return float(np.mean([len(f[i] & f[j]) / len(f[i] | f[j]) for i in range(len(f)) for j in range(i)]))


def number_one(y, sets):
    """H_NumberOne, one category: the six pairs of question sets."""
    sets = np.asarray(sets)
    return same_first([rates(y[:, sets == a]) for a in sorted(set(sets.tolist()))])


def mixed(sets):
    """The control: as many lists of the same size, each with questions from all writers. Question k of writer a goes to list (a + k) modulo the number of writers."""
    sets, out, seen = np.asarray(sets), [], {}
    n = len(set(sets.tolist()))
    for a in sets.tolist():
        k = seen[a] = seen.get(a, -1) + 1
        out.append((a + k) % n)
    return np.array(out)


def one_ai(y):
    """H_One, one category: share of the three pairs of models that share a first brand (level firsts count in part)."""
    return same_first([y[:, :, m].mean(axis=1) for m in range(y.shape[2])])


def interval(x):
    """Mean and 95% interval over categories (Student)."""
    x = np.asarray(x, float)
    h = student.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return float(x.mean()), float(x.mean() - h), float(x.mean() + h)


def label(lo, hi, bar):
    return "CONFIRMED" if lo > bar else "FALSIFIED" if hi < bar else "UNDETERMINED"


def label_holds(lo, hi, above, above_lo, luck, bar):
    """H_Holds. Groups that hold half of the placed brands or more on average say nothing, whatever they contain."""
    if luck >= 0.5 or hi < bar or above <= 0:
        return "FALSIFIED"
    return "CONFIRMED" if lo > bar and above_lo > 0 else "UNDETERMINED"
