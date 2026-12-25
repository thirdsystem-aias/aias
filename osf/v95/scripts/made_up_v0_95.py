"""made_up_v0_95.py -- what the rules do on made-up studies with the real numbers of sets, brands and never-named brands.

--write   prereg/power_v0_95.json. Opens the counts of the inputs, and no naming beside a size.
"""
import csv
import json
import sys
from collections import Counter

import numpy as np

import config_v0_95 as K
import pool_v0_95 as P


def shape():
    """(study, brands, ever named) of the main sets that count."""
    b = list(csv.DictReader((K.INPUTS / "brands_v0_95.csv").open(encoding="utf-8")))
    n, y = Counter(r["set"] for r in b), Counter(r["set"] for r in b if float(r["named"]) > 0)
    for r in csv.DictReader((K.INPUTS / "printed_v0_95.csv").open(encoding="utf-8")):
        n[r["set"]], y[r["set"]] = int(r["brands"]), int(r["ever_named"])
    return [(v[0], n[s], y[s]) for s, v in K.SETS.items() if v[5] == "main" and n[s] >= K.MIN_BRANDS and y[s] >= K.MIN_NAMED]


def draw(rng, sh, mean, between, within):
    """One made-up record. The naming follows size with a strength of its own in each study and set; brands under the cut are never named and tie."""
    st = {s: rng.normal(0, between) for s in sorted({x[0] for x in sh})}
    r = []
    for s, n, y in sh:
        c = np.tanh(np.arctanh(mean) + st[s] + rng.normal(0, within))
        x = rng.normal(size=n)
        a = c * x + np.sqrt(1 - c * c) * rng.normal(size=n)
        a = np.where(a >= np.sort(a)[n - y], a, -9.0)
        r.append(P.rho(a, x))
    return np.array(r)


def truth(rng, sh, mean, between, within):
    """What the average (z) is without chance in the draw of brands: the ties at zero pull it under the strength of the opinion."""
    z = []
    for _ in range(300):
        for s, n, y in sh:
            c = np.tanh(np.arctanh(mean) + rng.normal(0, np.hypot(between, within)))
            x = rng.normal(size=1500)
            a = c * x + np.sqrt(1 - c * c) * rng.normal(size=1500)
            cut = np.quantile(a, 1 - y / n)
            z.append(np.arctanh(P.rho(np.where(a >= cut, a, -9.0), x)))
    return float(np.tanh(np.mean(z)))


def newcomer(rng, sh, mean, between, within):
    """The true figure (z) of one new category in a new study, with the ties at zero of one of the real sets."""
    _, n, y = sh[rng.integers(len(sh))]
    c = np.tanh(np.arctanh(mean) + rng.normal(0, between) + rng.normal(0, within))
    x = rng.normal(size=1500)
    a = c * x + np.sqrt(1 - c * c) * rng.normal(size=1500)
    return float(P.rho(np.where(a >= np.quantile(a, 1 - y / n), a, -9.0), x))


def main(a):
    if a[:1] != ["--write"]:
        sys.exit(__doc__)
    draws = int(a[1]) if len(a) > 1 else 400
    sh = shape()
    n, g = [x[1] for x in sh], [x[0] for x in sh]
    out = {"sets": len(sh), "studies": len(set(g)), "brands": sum(n), "draws": draws, "worlds": []}
    for mean, between, within in [(0, 0, 0), (0, .15, .15), (.15, .1, .1), (.3, 0, 0), (.33, .1, .1), (.33, .2, .15), (.45, 0, 0), (.45, .1, .1), (.45, .2, .15), (.55, 0, 0), (.55, .1, .1), (.55, .2, .15), (.55, .1, .25), (.65, .05, .05), (.65, .1, .1), (.65, .2, .15)]:
        rng = np.random.default_rng(K.SEED)
        tr = truth(rng, sh, mean, between, within)
        one_out, nx, cov, half, new = 0, 0, [0, 0], [[], []], [0, 0]
        r2 = np.random.default_rng(K.SEED + 1)
        for _ in range(draws):
            r = draw(rng, sh, mean, between, within)
            al, ne = P.pool(r, n), P.pool(r, n, g)
            one, two = P.reading(al, ne)
            one_out += one == "ABOVE ZERO"
            z = [newcomer(r2, sh, mean, between, within) for _ in range(4)]
            nx += two == "ABOVE ZERO"
            for i, q in enumerate((al, ne)):
                cov[i] += q["low"] <= tr <= q["high"]
                new[i] += sum(q["next_low"] <= x <= q["next_high"] for x in z)
                half[i].append((q["high"] - q["low"]) / 2)
        f = lambda c: round(c / draws, 3)      # noqa: E731
        row = {"strength": mean, "between_studies": between, "within_studies": within, "true_average": round(tr, 3), "average_above_zero": f(one_out), "next_above_zero": f(nx),
               "range_holds_new_alone": f(new[0] / 4), "range_holds_new_nested": f(new[1] / 4), "covers_alone": f(cov[0]), "covers_nested": f(cov[1]), "half_width_alone": round(float(np.mean(half[0])), 3), "half_width_nested": round(float(np.mean(half[1])), 3)}
        out["worlds"].append(row)
        print(json.dumps(row), flush=True)
    (K.PREREG / "power_v0_95.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
