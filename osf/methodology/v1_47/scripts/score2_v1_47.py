"""score2_v1_47.py -- a second scorer. A separate session of Claude wrote it from the registration's text alone, before it opened the first scorer (its first form:
sha256 a35dcae9621ed9dbcaced3db9c1050f00e8d50f62998061aeade33e9b990a5e4). Then the review changed the main test, and both programs were changed. It takes nothing
from model_v1_47.py or score_v1_47.py, reads the same public files and says SAME or DIFFERENT."""
import csv
import json
import math
import pathlib
import subprocess
import sys

import numpy as np
from scipy.stats import t as student

HERE = pathlib.Path(__file__).resolve().parents[1]
AIS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
ASKS = ("low_price", "pay_more", "trusted_name", "any_state", "unlike_others", "sixty_plus")
CUTS = {"same_kind, against average": ("kind", "brand"), "same_kind, against category": ("kind", "cat"), "model, against same_kind": ("model", "kind"), "model, against average": ("model", "brand")}
NAMES = {"model": "model", "average": "brand", "category": "cat", "same_kind": "kind"}


def avg(v):
    return sum(v) / len(v)


def leave_one_out(f, n):
    """f(the categories kept) -> a number; the figure and its 95% interval"""
    full, part = f(list(range(n))), [f([j for j in range(n) if j != i]) for i in range(n)]
    h = student.ppf(0.975, n - 1) * math.sqrt((n - 1) / n * sum((v - avg(part)) ** 2 for v in part))
    return full, full - h, full + h


def label(low, high, bar):
    return "CONFIRMED" if low > bar else "FALSIFIED" if high < bar else "UNDETERMINED"


def score(coded, joins, traits):
    join = {(r["category"], r["name"].lstrip("~")): r["brand"] for r in joins}
    said = {}
    for r in coded:
        named = [join.get((r["category"], b[1:]), b) if b.startswith("~") else b for b in r["brands"].split("|")]
        said[(r["question"], r["model"])] = {b for b in named if b}
    cats = []
    for c in sorted({r["category"] for r in traits}):
        full = [r for r in traits if r["category"] == c and all((r["question"], m) in said for m in AIS)]
        ours, others = [r for r in full if r["set"] in ("grid", "claude")], [r for r in full if r["set"] not in ("grid", "claude")]
        if len(ours) < 20:
            continue

        def share(b, qs):
            return avg([sum(b in said[(r["question"], m)] for m in AIS) / 3 for r in qs])
        usual = {b: share(b, ours) for b in sorted({b for r in ours for m in AIS for b in said[(r["question"], m)]})}
        judged = [b for b in usual if round(usual[b], 9) >= 0.10]
        groups = [([r for r in ours if r[k] == "1"], [r for r in others if r[k] == "1"]) for k in ASKS[:2]]
        groups = [(o, t) for o, t in groups if len(o) >= 3 and len(t) >= 3]
        if not judged or not groups:
            continue
        X = np.array([[1.0] + [float(r[k]) for k in ASKS] for r in ours])
        Y = np.array([[sum(b in said[(r["question"], m)] for m in AIS) / 3 for b in judged] for r in ours])
        parts = np.linalg.solve(X.T @ X + np.diag([0.0] + [1.0] * 6), X.T @ Y)
        flat = avg([usual[b] for b in judged])
        miss, inside, off = {w: [] for w in NAMES.values()}, [], []
        for o, t in groups:
            fitted = np.clip(np.array([[1.0] + [float(r[k]) for k in ASKS] for r in t]) @ parts, 0, 1).mean(0)
            e = {w: [] for w in miss}
            for j, b in enumerate(judged):
                seen, kind = share(b, t), share(b, o)
                for w, p in (("kind", kind), ("brand", usual[b]), ("cat", flat), ("model", float(fitted[j]))):
                    e[w].append(abs(p - seen))
                p = min(0.9, max(0.1, kind))
                off.append(abs(kind - seen))
                inside.append(off[-1] <= 0.96 * math.sqrt(p * (1 - p)) + 1e-9)
            for w in miss:
                miss[w].append(avg(e[w]))
        cats.append(({w: avg(v) for w, v in miss.items()}, avg(inside), off))
    n = len(cats)
    if n < 12:
        return {"categories": n, "H_Same_Price": "UNDETERMINED", "H_Model_Adds": "UNDETERMINED", "H_Margin": "UNDETERMINED"}

    def cut(a, b):
        def f(keep):
            rival = sum(cats[i][0][b] for i in keep)
            return 1 - sum(cats[i][0][a] for i in keep) / rival if rival else 0.0
        return leave_one_out(f, n)
    cuts = {k: cut(a, b) for k, (a, b) in CUTS.items()}
    held = leave_one_out(lambda keep: avg([cats[i][1] for i in keep]), n)
    a, k, m, _ = cuts.values()
    off = sorted(x for _, _, o in cats for x in o)
    return {"categories": n, "H_Same_Price": "CONFIRMED" if a[1] > 0.10 and k[1] > 0 else "FALSIFIED" if a[2] < 0.10 or k[2] < 0 else "UNDETERMINED", "H_Model_Adds": label(m[1], m[2], 0), "H_Margin": label(held[1], held[2], 0.80),
            "cut_against": cuts, "inside_margin": held, "needed": 100 * off[math.ceil(0.9 * len(off)) - 1], "miss_points": {w: 100 * avg([m[v] for m, _, _ in cats]) for w, v in NAMES.items()}}


def differences(one, two):
    bad = [k for k in ("categories", "H_Same_Price", "H_Model_Adds", "H_Margin") if one.get(k) != two[k]]
    if ("cut_against" in two) != ("cut_against" in one):
        return bad + ["one has no figures"]
    if "cut_against" in two:
        bad += [f"cut {w}" for w, v in two["cut_against"].items() if any(abs(p - q) > 1e-6 for p, q in zip(v, one["cut_against"][w].values()))]
        bad += ["inside"] if any(abs(p - q) > 1e-6 for p, q in zip(two["inside_margin"], one["inside_margin"].values())) else []
        bad += ["needed"] if abs(two["needed"] - one["needed_for_90_points"]) > 0.051 else []
        bad += [f"miss {w}" for w, v in two["miss_points"].items() if abs(v - one["miss_points"][w]) > 0.0051]
    return bad


def main():
    one = json.loads((HERE / "data" / "v147_verdicts.json").read_text(encoding="utf-8"))

    def git(name):
        r = subprocess.run(["git", "show", f"{one['source_commit']}:osf/v80/data/{name}"], cwd=HERE, capture_output=True)
        return r.stdout.decode("utf-8") if r.returncode == 0 else ""
    own = json.loads(git("v80_verdicts.json"))
    usable = own["usable_categories"] if own.get("tests") else []
    if len(usable) < 14:
        ok = one.get("result") == "NO RESULT"
        print("SAME: no result" if ok else "DIFFERENT: v0.80 has no result")
        sys.exit(not ok)
    with open(HERE / "prereg" / "traits_v1_47.csv", encoding="utf-8", newline="") as f:
        T = [r for r in csv.DictReader(f) if r["category"] in usable]
    bad = differences(one, score(list(csv.DictReader(git("v80_coded.csv").splitlines())), list(csv.DictReader(git("joins_v0_80.csv").splitlines())), T))
    print("DIFFERENT: " + ", ".join(bad) if bad else "SAME")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
