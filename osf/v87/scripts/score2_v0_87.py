"""score2_v0_87.py -- a second scorer, written from section 4 of the registration in plain Python. It shares no function with score_v0_87.py but the lock guard.

python3 score2_v0_87.py     after the first scorer: reads data/v87_flags.json and the types, and compares.
"""
import csv
import json
import math
import sys
from fractions import Fraction as Q

T975 = {7: 2.364624, 8: 2.306004, 9: 2.262157, 10: 2.228139, 11: 2.200985, 12: 2.178813}      # Student's t, 97.5%, by degrees of freedom


def avg(v):
    v = list(v)
    return sum(v, Q(0)) / len(v)


def score(runs_named, kind):
    """runs_named: {category: [AI][brand][situation], 0 to 3}; kind: {category: [type or None]} -> (word, mean, low, high, finds)"""
    means, total = [], 0
    for c, k in runs_named.items():
        gaps, S = [], len(k[0][0])
        up = [[[Q(x, 3) - Q(sum(row) - x, 3 * (S - 1)) for x in row] for row in ai] for ai in k]
        for judge in range(3):
            i, j = [a for a in range(3) if a != judge]
            pair = lambda b, s: (up[i][b][s] + up[j][b][s]) / 2      # noqa: E731
            for b, t in enumerate(kind[c]):
                rivals = [r for r, u in enumerate(kind[c]) if u == t and r != b] if t else []
                if len(rivals) < 2:
                    continue
                for s in range(S):
                    if pair(b, s) >= Q(1, 2):
                        top = max(pair(r, s) for r in rivals)
                        gaps.append(up[judge][b][s] - avg(up[judge][r][s] for r in rivals if pair(r, s) == top))
        total += len(gaps)
        if len(gaps) >= 3:
            means.append(avg(gaps))
    n = len(means)
    if n < 8:
        return "UNDETERMINED", float(avg(means)) if means else None, None, None, total
    m = avg(means)
    half = T975[n - 1] * math.sqrt(float(sum((x - m) ** 2 for x in means)) / (n - 1) / n)
    lo, hi = float(m) - half, float(m) + half
    return ("OWNED" if lo >= 0.10 else "NOT OWNED" if hi < 0.10 else "UNDETERMINED"), float(m), lo, hi, total


def read_types(path):
    out = {}
    for r in csv.DictReader(path.read_text(encoding="utf-8").splitlines()):
        out.setdefault(r["category"], []).append(r["type"] if r["in_test"] == "1" else None)
    return out


if __name__ == "__main__":
    import config_v0_87 as K
    import lock_v0_87 as G
    G.guard()
    flags = {c: d["runs_named"] for c, d in json.loads((K.DATA / "v87_flags.json").read_text()).items()}
    first = json.loads((K.DATA / "v87_verdicts.json").read_text())
    a = score(flags, read_types(K.PREREG / "types_v0_87.csv"))
    word, p = a[0], K.PREREG / "types_second_v0_87.csv"
    if p.exists() and score(flags, read_types(p))[0] != word:
        word = "UNDETERMINED"
    c = first["main"]["closest"]
    same = word == first["verdict"] and a[4] == sum(first["main"]["finds"].values()) and all((x is None and y is None) or abs(x - y) < 1e-5 for x, y in zip(a[1:4], (c["mean"], c["low"], c["high"])))
    print("second scorer:", word, a[1:], "SAME" if same else "DIFFERENT")
    sys.exit(not same)
