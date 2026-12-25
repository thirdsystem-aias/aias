"""score_v0_96.py -- the first scorer.

--past   H_Beats_Yes, from the tests on which the two readings (prereg/coding_a, prereg/coding_c) give the same label. Refuses before the lock.
--again  the same count in January 2027, with data/corrections_january_v0_96.csv (id,outcome) laid over coding_a; the first label stays
--next   H_Next, from data/outcomes_next_v0_96.csv (study,test,label), once the seven studies are in; the second set of forecasts beside it.
"""
import csv, json, math, sys
from collections import defaultdict
from pathlib import Path
S = Path(__file__).resolve().parents[1]
YES, BETWEEN, NO, CANT = "YES", "BETWEEN", "NO", "CAN'T TELL"
T975 = {1: 12.706205, 2: 4.302653, 3: 3.182446, 4: 2.776445, 5: 2.570582, 6: 2.446912, 7: 2.364624, 8: 2.306004, 9: 2.262157, 10: 2.228139}

def t975(d):
    if d in T975: return T975[d]
    z = 1.959963985; a = z**3 + z; b = 5*z**5 + 16*z**3 + 3*z; c = 3*z**7 + 19*z**5 + 17*z**3 - 15*z
    return z + a/(4*d) + b/(96*d*d) + c/(384*d**3)

def jack(rows):
    """rows: (study, value). Mean over tests, 95% interval that leaves out one study at a time."""
    if not rows: return float("nan"), float("nan"), float("nan"), 0, 0
    n = len(rows); m = sum(v for _, v in rows) / n
    by = defaultdict(list)
    for s, v in rows: by[s].append(v)
    g = len(by)
    if g < 2: return m, float("nan"), float("nan"), n, g
    tot = sum(v for _, v in rows)
    lo = [(tot - sum(x)) / (n - len(x)) for x in by.values()]
    c = sum(lo) / g; se = math.sqrt((g - 1) / g * sum((x - c)**2 for x in lo)); h = t975(g - 1) * se
    return round(m, 9), round(m - h, 9), round(m + h, 9), n, g

def credit(expected, outcome):
    ls = expected.split(" or ")
    return (outcome in ls) / len(ls)

def has(r): return r["expected"] not in ("NONE", "DIRECTION", "SPLIT", "")

def same(a, b): return sorted(a.split(" or ")) == sorted(b.split(" or "))

def joined(A, C):
    """The rule of section 3: a test on which the two readings differ gets no expectation. Matched by id."""
    c = {r["id"]: r["expected"] for r in C}
    if len(c) != len(C) or sorted(c) != sorted(r["id"] for r in A): raise SystemExit("the two readings don't hold the same tests, each once")
    return [{**r, "expected": r["expected"] if same(r["expected"], c[r["id"]]) else "SPLIT"} for r in A]

def main_set(rows): return [r for r in rows if r["scope"] == "in" and has(r) and r["known"] != "KNOWN"]

def label_past(lo, hi): return "CONFIRMED" if lo > 0 else "FALSIFIED" if hi < 0.10 else "UNDETERMINED"

def beats_yes(rows):
    m = main_set(rows)
    for r in rows:
        if r["scope"] == "in" and r["outcome"] not in (YES, BETWEEN, NO, CANT): raise SystemExit(f"no such outcome: {r['id']} {r['outcome']!r}")
    d = jack([(r["study"], credit(r["expected"], r["outcome"]) - (r["outcome"] == YES)) for r in m])
    f = jack([(r["study"], credit(r["expected"], r["outcome"])) for r in m]); y = jack([(r["study"], float(r["outcome"] == YES)) for r in m])
    return {"label": label_past(d[1], d[2]) if d[3] >= 40 and d[4] >= 15 else "UNDETERMINED", "difference": d[:3], "tests": d[3], "studies": d[4], "forecast_right": f[:3], "yes_right": y[:3]}

def period(month): return "May to July" if month.split()[0] in ("May", "Jun", "Jul") else "November" if month.startswith("Nov") else "December"


def table(rows, key):
    out = {}
    for k in sorted({key(r) for r in rows}):
        g = [r for r in rows if key(r) == k]; m = main_set(g)
        inn = [r for r in g if r["scope"] == "in" and r["known"] != "KNOWN"]
        out[k] = {"tests": len(inn), **{l: sum(r["outcome"] == l for r in inn) for l in (YES, BETWEEN, NO, CANT)},
                  "with_a_forecast": len(m), "forecast_right": sum(credit(r["expected"], r["outcome"]) for r in m), "yes_right": sum(r["outcome"] == YES for r in m)}
    return out

def said(rows):
    out = defaultdict(lambda: defaultdict(int))
    for r in main_set(rows): out[r["expected"]][r["outcome"]] += 1
    return {k: dict(v) for k, v in out.items()}

def past(first, C, B, month):
    first = [{**r, "month": month[r["id"]]} for r in first]
    A = joined(first, C); c = {r["id"]: r["expected"] for r in C}; kb = {r["id"]: r["expected"] for r in B}
    three = [r for r in A if has(r) and same(r["expected"], kb[r["id"]])]
    ms = main_set(A)
    res = {"H_Beats_Yes": beats_yes(A)}
    res["beside"] = {
        "new answers only": beats_yes([r for r in A if r["known"] == "NEW"]),
        "the first reading alone": beats_yes(first),
        "the second reading alone": beats_yes([{**r, "expected": c[r["id"]]} for r in first]),
        "both readings and the program give the same label": beats_yes(three),
        "the program's coding alone": beats_yes(B),
        "without CAN'T TELL results": beats_yes([r for r in A if r["outcome"] != CANT]),
        "against always BETWEEN": jack([(r["study"], credit(r["expected"], r["outcome"]) - (r["outcome"] == BETWEEN)) for r in ms])[:3],
        "right or one step off": jack([(r["study"], float(near(r))) for r in ms])[:3],
        "forecasts that aren't a plain yes": jack([(r["study"], credit(r["expected"], r["outcome"]) - (r["outcome"] == YES)) for r in ms if r["expected"] != YES]),
    }
    res["by kind"] = table(A, lambda r: r["kind"]); res["by time"] = table(A, lambda r: period(r["month"]))
    res["by known"] = table(A, lambda r: r["known"]); res["by how sure"] = table([r for r in A if has(r)], lambda r: r["sure"])
    res["said and came"] = said(A)
    return res

def near(r):
    pos = {YES: 0, BETWEEN: 1, NO: 2}
    ls = r["expected"].split(" or ")
    if r["outcome"] in ls: return True
    return r["outcome"] in pos and any(l in pos and abs(pos[l] - pos[r["outcome"]]) == 1 for l in ls)

# ---- the forecasts of December 25, 2026
def forecasts(name="forecasts_v0_96.csv"):
    f = defaultdict(dict); meta = {}
    for r in csv.DictReader(open(S / "prereg" / name)):
        f[(r["study"], r["test"])][r["label"]] = float(r["chance"]) / 100; meta[(r["study"], r["test"])] = r["counts"]
    return f, meta

BASE = {"y": 118 / 186, "n": 41 / 186, "c": 27 / 186}  # published list, December 25, 2026, without BETWEEN
ROLE = {"CONFIRMED": "y", "KNOWN": "y", "MORE": "y", "FALSIFIED": "n", "SEARCHES": "n", "NO": "n"}

def base(labels):
    role = [ROLE.get(l, "c") for l in labels]
    return {l: BASE[r] / role.count(r) for l, r in zip(labels, role)}

def brier(p, came): return sum((v - (l == came))**2 for l, v in p.items())

NOT_FORESEEN = {("v0.89", "check with a complaint", "NO ROOM")}  # a registered ending of a side line that the first set forgot: chance 0, printed

def nxt(out, name="forecasts_v0_96.csv"):
    f, meta = forecasts(name); rows = []; yes = []; hit = []; even = []
    for k, came in out.items():
        if k not in f: raise SystemExit(f"no forecast for {k}")
        if came not in f[k] and (*k, came) not in NOT_FORESEEN: raise SystemExit(f"{k}: label {came} isn't one of {list(f[k])}")
        if meta[k] != "test": continue
        ls = list(f[k]); even.append((k[0], brier({l: 1 / len(ls) for l in ls}, came) - brier(f[k], came)))
        rows.append((k[0], brier(base(ls), came) - brier(f[k], came))); hit.append((k[0], brier(f[k], came)))
        yes.append((k[0], brier({l: float(ROLE.get(l) == "y") for l in ls}, came) - brier(f[k], came)))
    d = jack(rows)
    ok = d[4] >= 5 and d[3] >= 8
    lab = "UNDETERMINED" if not ok else "CONFIRMED" if d[1] > 0 else "FALSIFIED" if d[2] < 0 else "UNDETERMINED"
    return {"H_Next": {"label": lab, "gain": d[:3], "tests": d[3], "studies": d[4], "our_mean_score": jack(hit)[:3]}, "gain over always yes": jack(yes)[:3], "gain over equal chances": jack(even)[:3],
            "beside": {f"{k[0]} {k[1]}": {"came": c, "chance_given": f[k].get(c, 0.0)} for k, c in out.items()}}

def duel(out):
    """First set less second set, the same tests: above 0 means that the second set was the better one. No label."""
    f, meta = forecasts(); g, _ = forecasts("forecasts_second_v0_96.csv")
    return jack([(k[0], brier(f[k], c) - brier(g[k], c)) for k, c in out.items() if meta[k] == "test"])[:3]

def load(p):
    """The second reading writes two labels as A/B, the first as A or B."""
    with open(p) as f: return [{k: v.replace("/", " or ") if k == "expected" else v for k, v in r.items()} for r in csv.DictReader(f)]

if __name__ == "__main__":
    import lock_v0_96 as LOCK
    if sys.argv[1:] == ["--past"]:
        LOCK.guard(); mo = {r["id"]: r["month"] for r in load(S / "inputs/tests_v0_96.csv")}
        r = past(load(S / "prereg/coding_a_v0_96.csv"), load(S / "prereg/coding_c_v0_96.csv"), load(S / "prereg/coding_b_v0_96.csv"), mo); out = S / "data/past_v0_96.json"
    elif sys.argv[1:] == ["--again"]:
        LOCK.guard(); mo = {r["id"]: r["month"] for r in load(S / "inputs/tests_v0_96.csv")}; new = {r["id"]: r["outcome"] for r in load(S / "data/corrections_january_v0_96.csv")}
        if set(new) - set(mo): raise SystemExit(f"no such test: {sorted(set(new) - set(mo))}")
        A = [{**r, "outcome": new.get(r["id"], r["outcome"])} for r in load(S / "prereg/coding_a_v0_96.csv")]
        r = past(A, load(S / "prereg/coding_c_v0_96.csv"), load(S / "prereg/coding_b_v0_96.csv"), mo); out = S / "data/past_january_v0_96.json"
    elif sys.argv[1:] == ["--next"]:
        LOCK.guard(); came = {(x["study"], x["test"]): x["label"] for x in load(S / "data/outcomes_next_v0_96.csv")}; r = nxt(came)
        r["second set, no label"] = nxt(came, "forecasts_second_v0_96.csv"); r["second set, no label"]["H_Next"].pop("label"); r["first set less second set"] = duel(came); out = S / "data/next_v0_96.json"
    else: raise SystemExit(__doc__)
    if out.exists(): raise SystemExit(f"REFUSED: {out.name} is there already; this count is made once")
    out.parent.mkdir(exist_ok=True); out.write_text(json.dumps(r, indent=1) + "\n"); print(json.dumps(r, indent=1))
