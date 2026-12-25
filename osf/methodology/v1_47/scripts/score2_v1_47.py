"""score2_v1_47.py -- a second scorer, written from the registration's sections 1, 3, 4 and 5 in plain Python: no numpy, no scipy, and nothing taken from model_v1_47.py or score_v1_47.py.
It reads the same public files and says SAME or DIFFERENT. Same author and session as the first one."""
import csv
import json
import math
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parents[1]
AIS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
ASKS = ("low_price", "pay_more", "trusted_name", "any_state", "unlike_others", "sixty_plus")


def solve(a, b):
    """Gauss with the largest pivot"""
    n = len(a)
    m = [list(map(float, a[i])) + [float(b[i])] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        for r in range(n):
            if r != i:
                f = m[r][i] / m[i][i]
                m[r] = [u - f * v for u, v in zip(m[r], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]


def level_and_parts(x, y):
    """Minimizes the sum of squares + 1 x the squares of the six parts; the level (first) goes free."""
    w = [[1.0] + r for r in x]
    a = [[sum(r[i] * r[j] for r in w) + (1.0 if i == j and i else 0.0) for j in range(7)] for i in range(7)]
    return solve(a, [sum(r[i] * v for r, v in zip(w, y)) for i in range(7)])


def t975(df):
    """The 97.5% point of Student's t: Simpson's rule and halving."""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)

    def upto(q, n=2000):
        h = q / n
        s = sum((1 if i in (0, n) else 4 if i % 2 else 2) * (1 + (i * h) ** 2 / df) ** (-(df + 1) / 2) for i in range(n + 1))
        return 0.5 + c * s * h / 3
    lo, hi = 0.0, 50.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if upto(mid) < 0.975 else (lo, mid)
    return (lo + hi) / 2


def avg(v):
    return sum(v) / len(v)


def spread(items, f):
    n, v = len(items), f(items)
    d = [f([x for j, x in enumerate(items) if j != i]) for i in range(n)]
    e = t975(n - 1) * math.sqrt((n - 1) / n * sum((x - avg(d)) ** 2 for x in d))
    return v, v - e, v + e


def score(coded, joins, traits):
    join = {}
    for r in joins:
        join[(r["category"], r["name"].lstrip("~"))] = r["brand"]
    said = {}
    for r in coded:
        s = set()
        for b in r["brands"].split("|"):
            if b.startswith("~") and (r["category"], b[1:]) in join:
                b = join[(r["category"], b[1:])]
            if b:
                s.add(b)
        said[(r["question"], r["model"])] = s
    per = []
    for c in sorted({r["category"] for r in traits}):
        ours, others = [], []
        for r in traits:
            if r["category"] == c and all((r["question"], m) in said for m in AIS):
                (ours if r["set"] in ("grid", "claude") else others).append(([float(r[k]) for k in ASKS], [said[(r["question"], m)] for m in AIS]))
        if len(ours) < 20:
            continue

        def share(b, qs):
            return [sum(b in s for s in three) / 3 for _, three in qs]
        judged = [b for b in {b for _, three in ours for s in three for b in s} if sum(b in s for _, three in ours for s in three) / (3 * len(ours)) >= 0.10 - 5e-10]
        if not judged:
            continue
        usual = {b: avg(share(b, ours)) for b in judged}
        flat = avg(list(usual.values()))
        got = {"model": [], "average": [], "category": [], "same_kind": []}
        inside, off, half = [], [], []
        coef = {b: level_and_parts([x for x, _ in ours], share(b, ours)) for b in judged}
        for k in (0, 1):
            g, like = [q for q in others if q[0][k] == 1], [q for q in ours if q[0][k] == 1]
            if len(g) < 3:
                continue
            miss = {w: [] for w in got}
            for b in judged:
                seen = avg(share(b, g))
                p = avg([min(1.0, max(0.0, coef[b][0] + sum(u * v for u, v in zip(coef[b][1:], x)))) for x, _ in g])
                for w, v in (("model", p), ("average", usual[b]), ("category", flat), ("same_kind", avg(share(b, like)))):
                    miss[w].append(abs(v - seen))
                q = min(0.9, max(0.1, p))
                h = 1.658 * math.sqrt(q * (1 - q) * (0.287 + 0.078 / len(g)))
                half.append(h)
                off.append(abs(p - seen))
                inside.append(abs(p - seen) <= h + 1e-9)
            for w in got:
                got[w].append(avg(miss[w]))
        if inside:
            per.append(({w: avg(v) for w, v in got.items()}, avg(inside), off))
    if len(per) < 12:
        return {"categories": len(per), "H_Traits_Help": "UNDETERMINED", "H_Beats_Same_Kind": "UNDETERMINED", "H_Margin": "UNDETERMINED"}
    cuts = {w: spread([m for m, _, _ in per], lambda v, w=w: 1 - sum(m["model"] for m in v) / sum(m[w] for m in v)) for w in ("average", "category", "same_kind")}
    held = spread([i for _, i, _ in per], avg)
    a, k, s = cuts["average"], cuts["category"], cuts["same_kind"]

    def word(yes, no):
        return "CONFIRMED" if yes else "FALSIFIED" if no else "UNDETERMINED"
    off = sorted(x for _, _, o in per for x in o)
    return {"categories": len(per), "H_Traits_Help": word(a[1] > 0.10 and k[1] > 0, a[2] < 0.10 or k[2] < 0), "H_Beats_Same_Kind": word(s[1] > 0, s[2] < 0), "H_Margin": word(held[1] > 0.80, held[2] < 0.80),
            "cut_against": cuts, "inside_margin": held, "needed": 100 * off[math.ceil(0.9 * len(off)) - 1], "miss_points": {w: 100 * avg([m[w] for m, _, _ in per]) for w in ("model", "average", "category", "same_kind")}}


def differences(one, two):
    bad = [k for k in ("categories", "H_Traits_Help", "H_Beats_Same_Kind", "H_Margin") if one[k] != two[k]]
    if "cut_against" in two and "cut_against" in one:
        bad += [f"cut {w}" for w, v in two["cut_against"].items() if any(abs(p - q) > 1e-6 for p, q in zip(v, one["cut_against"][w].values()))]
        bad += ["inside"] if any(abs(p - q) > 1e-6 for p, q in zip(two["inside_margin"], one["inside_margin"].values())) else []
        bad += ["needed"] if abs(two["needed"] - one["needed_for_90_points"]) > 0.051 else []
        bad += [f"miss {w}" for w, v in two["miss_points"].items() if abs(v - one["miss_points"][w]) > 0.0051]
    elif ("cut_against" in two) != ("cut_against" in one):
        bad.append("one has no figures")
    return bad


def main():
    one = json.loads((HERE / "data" / "v147_verdicts.json").read_text(encoding="utf-8"))

    def git(name):
        r = subprocess.run(["git", "show", f"{one['source_commit']}:osf/v80/data/{name}"], cwd=HERE, capture_output=True)
        return list(csv.DictReader(r.stdout.decode("utf-8").splitlines())) if r.returncode == 0 else []
    with open(HERE / "prereg" / "traits_v1_47.csv", encoding="utf-8", newline="") as f:
        two = score(git("v80_coded.csv"), git("joins_v0_80.csv"), list(csv.DictReader(f)))
    bad = differences(one, two)
    print("DIFFERENT: " + ", ".join(bad) if bad else "SAME")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
