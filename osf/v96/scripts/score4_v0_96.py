"""Fourth scorer of v0.96, written from sections 3 to 5 of the registration and the
header lines of three csv files, before any other script of the study was opened.

Where the text left a choice open, the choice is marked OPEN.
"""
import csv
import math
from collections import defaultdict
from pathlib import Path

FORECASTS = Path(__file__).resolve().parent.parent / "prereg" / "forecasts_v0_96.csv"
EPS = 1e-9
# OPEN: the text doesn't give the words used in the columns scope, known, counts,
# or for "only a direction" and "nothing beyond the hypothesis".
NO_LABEL = {"", "-", "NONE", "NO", "NA", "N/A", "NOTHING", "NO LABEL", "NO ANSWER", "NOT RUN"}
OUT_OF_SCOPE = {"no", "n", "0", "false", "out", "none"}
KNOWN = {"yes", "y", "1", "true", "known", "built", "built in", "by construction"}
COUNTS = {"yes", "y", "1", "true", "test", "tests", "label", "main"}


def norm(x):
    return " ".join(str("" if x is None else x).replace("\u2019", "'").split()).upper()


def labels(x):
    """The set of labels a reading found; empty for none or only a direction."""
    s = norm(x)
    if s in NO_LABEL or s.startswith("DIRECTION"):
        return frozenset()
    return frozenset(p.strip() for p in s.replace(" OR ", "/").split("/") if p.strip())


def t975(df):
    """97.5% point of Student's t, by bisection on a Simpson integral."""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)

    def upper_half(x):  # integral from 0 to x, with x = sqrt(df) * tan(angle)
        top, n = math.atan(x / math.sqrt(df)), 2000
        h = top / n
        f = lambda a: math.cos(a) ** (df - 1)
        s = f(0) + f(top) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
        return c * math.sqrt(df) * s * h / 3

    lo, hi = 0.0, 20.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if upper_half(mid) < 0.475 else (lo, mid)
    return (lo + hi) / 2


def interval(pairs):
    """pairs: (study, value). Mean over tests, 95% interval leaving out one study at a time."""
    groups = defaultdict(list)
    for study, value in pairs:
        groups[study].append(value)
    n, g = len(pairs), len(groups)
    if n == 0:
        return (math.nan,) * 3
    total = math.fsum(v for _, v in pairs)
    mean = total / n
    if g < 2:
        return mean, -math.inf, math.inf
    left = [(total - math.fsum(v)) / (n - len(v)) for v in groups.values()]
    mid = math.fsum(left) / g
    half = t975(g - 1) * math.sqrt((g - 1) / g * math.fsum((x - mid) ** 2 for x in left))
    return mean, mean - half, mean + half


def key(row):
    return norm(row.get("id")), norm(row["study"]), norm(row["test"])


def past(first, second):
    other = {}
    for r in second:
        if key(r) in other:
            raise ValueError("a test stands twice in the second reading: %s" % (key(r),))
        other[key(r)] = labels(r["expected"])
    seen, pairs = set(), []
    for r in first:
        if key(r) in seen:
            raise ValueError("a test stands twice in the first reading: %s" % (key(r),))
        seen.add(key(r))
        said, came = labels(r["expected"]), norm(r.get("outcome"))
        if str(r.get("scope", "")).strip().lower() in OUT_OF_SCOPE or came in NO_LABEL:
            continue
        if str(r.get("known", "")).strip().lower() in KNOWN:
            continue
        if not said or said != other.get(key(r)):
            continue
        if len(said) > 2:
            raise ValueError("more than two labels: %s" % (key(r),))
        ours = (1.0 / len(said)) if came in said else 0.0
        pairs.append((key(r)[1], ours - (1.0 if came == "CONFIRMED" else 0.0)))
    m, lo, hi = interval(pairs)
    # OPEN: an interval between 0 and 10 points meets both rules; the first line of the table wins.
    if len(pairs) < 40 or len({s for s, _ in pairs}) < 15:
        label = "UNDETERMINED"
    elif lo > EPS:
        label = "CONFIRMED"
    elif hi < 0.10 - EPS:
        label = "FALSIFIED"
    else:
        label = "UNDETERMINED"
    return label, (m, lo, hi)


def plain(names):
    """Shares of the public list: 118 confirmed, 41 falsified, 27 undetermined."""
    cant = [x for x in names if x in ("UNDETERMINED", "CAN'T TELL", "NOTHING TO COMPARE")]
    rest = [x for x in names if x not in cant]
    out = {x: 27 / 186 / len(cant) for x in cant}
    if set(rest) <= {"CONFIRMED", "FALSIFIED"}:
        yes, no = "CONFIRMED", "FALSIFIED"
    else:  # OPEN: for other words, the ending named first stands for "confirmed"
        yes, no = rest
    out.update({yes: 118 / 186, no: 41 / 186})
    return out


def nxt(came):
    chances = defaultdict(dict)
    with open(FORECASTS, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["counts"].strip().lower() in COUNTS:
                chances[(norm(r["study"]), norm(r["test"]))][norm(r["label"])] = float(r["chance"])
    result = {(norm(s), norm(t)): norm(v) for (s, t), v in came.items()}
    pairs = []
    for test, ch in chances.items():
        got = result.get(test, "")
        if got in NO_LABEL - {"NO"}:
            continue  # never ran, so it isn't counted
        whole = math.fsum(ch.values())
        base = plain(list(ch))
        ends = set(ch) | {got}  # an ending without a chance counts as a chance of 0
        ours = math.fsum((ch.get(e, 0.0) / whole - (e == got)) ** 2 for e in ends)
        theirs = math.fsum((base.get(e, 0.0) - (e == got)) ** 2 for e in ends)
        pairs.append((test[0], theirs - ours))
    m, lo, hi = interval(pairs)
    if len(pairs) < 8 or len({s for s, _ in pairs}) < 5:
        label = "UNDETERMINED"
    elif lo > EPS:
        label = "CONFIRMED"
    elif hi < -EPS:
        label = "FALSIFIED"
    else:
        label = "UNDETERMINED"
    return label, (m, lo, hi)
