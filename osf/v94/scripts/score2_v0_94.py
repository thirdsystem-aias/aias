"""score2_v0_94.py -- second scorer in plain Python, from section 4 of the registration. It uses no function of the first one.
It reads v0.80's codes at the commit that the result names, works out the word and the figures again, and stops if one differs."""
import csv
import io
import json
import statistics
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

from scipy.special import stdtrit

STUDY = Path(__file__).resolve().parents[1]
AIS, SETS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"), ("grid", "claude", "openai", "google")
HALVES = [(a, b) for i, a in enumerate(SETS) for b in SETS[i + 1:]]


def work(rows):
    """rows: [(category, set, question, ai, [brands])]"""
    said = defaultdict(dict)
    for c, s, q, m, b in rows:
        if s in SETS:
            said[c, s, q][m] = set(b)
    sets = defaultdict(lambda: defaultdict(list))
    for (c, s, q), d in said.items():
        if len(d) == 3:
            sets[c][s].append(d)
    by, count = {}, 0
    for c, d in sets.items():
        if any(len(d[s]) < 10 for s in SETS):
            continue
        brands = {b for s in SETS for x in d[s] for v in x.values() for b in v}
        rate = {(b, s, m): sum(b in x[m] for x in d[s]) / len(d[s]) for b in brands for s in SETS for m in AIS}
        left = []
        for half in HALVES:
            other = [s for s in SETS if s not in half]
            for b in sorted(brands):
                for m in AIS:
                    ahead = lambda two: sum(rate[b, s, m] for s in two) / 2 - max(sum(rate[b, s, n] for s in two) / 2 for n in AIS if n != m)
                    if ahead(half) > 0.2 - 1e-9:
                        left.append(ahead(other))
        count += len(left)
        if len(left) >= 3:
            by[c] = statistics.fmean(left)
    n = len(by)
    if n < 2:
        return "CAN'T TELL", None, None, None, n, count
    m, h = statistics.fmean(by.values()), stdtrit(n - 1, 0.975) * statistics.stdev(by.values()) / n ** 0.5
    w = "CAN'T TELL" if n < 8 else "THEY REPEAT" if m - h > 0.1 - 1e-9 else "THEY DON'T REPEAT" if m + h < 0.1 - 1e-9 else "CAN'T TELL"
    return w, m, m - h, m + h, n, count


def main():
    res = json.loads((STUDY / "data/v94_verdicts.json").read_text(encoding="utf-8"))

    def rd(name):
        r = subprocess.run(["git", "-C", str(STUDY), "show", f"{res['v0.80_commit']}:osf/v80/data/{name}"], capture_output=True)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
    join = {(r["category"], r["name"].lstrip("~")): r["brand"] for r in rd("joins_v0_80.csv")}
    rows = []
    for r in rd("v80_coded.csv"):
        b = [join.get((r["category"], x[1:]), x) if x.startswith("~") else x for x in r["brands"].split("|") if x]
        rows.append((r["category"], r["set"], r["question"], r["model"], [x for x in b if x]))
    w, m, lo, hi, n, count = work(rows)
    near = lambda a, b: (a is None) == (b is None) and (a is None or abs(a - b) < 1e-9)
    if w == res["word"] and n == res["categories"] and count == res["beside"]["finds"] and (n < 2 or (near(m, res["lead_left"]) and near(lo, res["low"]) and near(hi, res["high"]))):
        return print("SAME", w)
    print("DIFFERENT", (w, m, lo, hi, n, count), (res["word"], res["lead_left"], res["low"], res["high"], res["categories"]))
    sys.exit(1)


if __name__ == "__main__":
    main()
