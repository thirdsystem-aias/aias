"""score2_v0_96.py -- the second scorer, other code, from the registration's sections 4 and 5. Needs numpy and scipy.

usage: score2_v0_96.py --past | --next     compares with data/past_v0_96.json or data/next_v0_96.json and says SAME or DIFFERENT
"""
import csv, json, sys
from pathlib import Path
import numpy as np
from scipy.stats import t as student
S = Path(__file__).resolve().parents[1]

def rd(p):
    with open(S / p) as f: return [dict(r) for r in csv.DictReader(f)]

def interval(study, x):
    study, x = np.array(study), np.array(x, float); us = np.unique(study); g = us.size
    means = np.array([x[study != u].mean() for u in us])
    half = student.ppf(.975, g - 1) * np.sqrt((g - 1) * np.var(means))
    return x.mean(), x.mean() - half, x.mean() + half

def past(rows, second):
    other = {r["id"]: set(r["expected"].replace("/", " or ").split(" or ")) for r in second}
    if len(other) != len(second) or sorted(other) != sorted(r["id"] for r in rows): raise SystemExit("the two readings don't hold the same tests, each once")
    if {r["outcome"] for r in rows if r["scope"] == "in"} - {"YES", "BETWEEN", "NO", "CAN'T TELL"}: raise SystemExit("an outcome isn't one of the four words")
    use = [r for r in rows if other[r["id"]] == set(r["expected"].split(" or ")) and r["scope"] == "in" and r["known"] in ("NEW", "OLD DATA") and r["expected"] not in ("NONE", "DIRECTION")]
    d = []
    for r in use:
        said = set(r["expected"].split(" or "))
        d.append((1 / len(said) if r["outcome"] in said else 0) - (1 if r["outcome"] == "YES" else 0))
    if len({r["study"] for r in use}) < 2: return "UNDETERMINED", (float("nan"),) * 3
    m, lo, hi = interval([r["study"] for r in use], d)
    lab = "CONFIRMED" if lo > 1e-9 else "FALSIFIED" if hi < .1 - 1e-9 else "UNDETERMINED"
    if len(use) < 40 or len({r["study"] for r in use}) < 15: lab = "UNDETERMINED"
    return lab, (m, lo, hi)

def nxt(came):
    fc = {}
    for r in rd("prereg/forecasts_v0_96.csv"):
        if r["counts"] == "test": fc.setdefault((r["study"], r["test"]), []).append((r["label"], int(r["chance"]) / 100))
    first = {"CONFIRMED": 118, "KNOWN": 118, "MORE": 118}; second = {"FALSIFIED": 41, "SEARCHES": 41, "NO": 41}
    st, x = [], []
    for k, label in came.items():
        if k not in fc: continue
        names = [n for n, _ in fc[k]]; rest = [n for n in names if n not in first and n not in second]
        plain = np.array([first.get(n) or second.get(n) or 27 / len(rest) for n in names]) / 186
        ours = np.array([p for _, p in fc[k]]); hit = np.array([n == label for n in names], float)
        if hit.sum() != 1: raise SystemExit(f"no such ending: {k} {label!r}")
        st.append(k[0]); x.append(((plain - hit)**2).sum() - ((ours - hit)**2).sum())
    if len(set(st)) < 2: return "UNDETERMINED", (float("nan"),) * 3
    m, lo, hi = interval(st, x)
    lab = "CONFIRMED" if lo > 1e-9 else "FALSIFIED" if hi < -1e-9 else "UNDETERMINED"
    if len(set(st)) < 5 or len(x) < 8: lab = "UNDETERMINED"
    return lab, (m, lo, hi)

if __name__ == "__main__":
    import lock_v0_96 as LOCK
    LOCK.guard()
    if sys.argv[1:] == ["--past"]: got, one = past(rd("prereg/coding_a_v0_96.csv"), rd("prereg/coding_c_v0_96.csv")), json.load(open(S / "data/past_v0_96.json"))["H_Beats_Yes"]; fig = one["difference"]
    elif sys.argv[1:] == ["--next"]: got, one = nxt({(r["study"], r["test"]): r["label"] for r in rd("data/outcomes_next_v0_96.csv")}), json.load(open(S / "data/next_v0_96.json"))["H_Next"]; fig = one["gain"]
    else: raise SystemExit(__doc__)
    same = got[0] == one["label"] and all((a != a and b != b) or abs(a - b) < .001 for a, b in zip(got[1], fig))
    print("SAME" if same else "DIFFERENT", got[0], [round(float(v), 4) for v in got[1]]); sys.exit(not same)
