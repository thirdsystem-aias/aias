#!/usr/bin/env python3
"""Choose the primary rule for question 2 from simulated data only. No real score is read.

A candidate rule has two numbers: the reliability R assumed for the size measure when the partial is
corrected for error, and the bar the corrected estimate must reach. It passes when the corrected estimate
is at or above the bar and the lower end of its 95% bootstrap interval is above zero.

Null worlds: search adds nothing once true size is held constant. True reliability of sales is 0.80.
Selection rule, stated before the run: keep the candidates whose highest false-pass rate over all null
worlds has an upper 95% limit at or under 10%; among those take the highest mean power over the worlds
with a real link at a true reliability of 0.80; on a tie within one point take the lower bar.
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path

import numpy as np
import operating_characteristics as O
import score_brand_size as S

RELS, BARS = (1.0, 0.9, 0.8, 0.7), (0.0, 0.1, 0.2, 0.3, 0.4)
B = 500


def world(args):
    a, b, c, rel, shift, sims, seed = args
    rng = np.random.default_rng(seed)
    pop = O.population(a, b, c, rng, shift)
    ok = {**{f"{r}|{k}": 0 for r in RELS for k in BARS}, "firm": 0}
    for _ in range(sims):
        parts = [O.draw(rng, O.N[g], O.K[g], a, b, c, rel, shift) for g in O.N]
        r = [float(v[0]) for v in S.pooled([p[:, None, :] for p in parts])]
        bo = S.boot(parts, B, rng)
        above = {}
        for R in RELS:
            est = float(S.partial(*r, rel=R))
            d = S.partial(*bo, rel=R)
            bad = np.isnan(d).mean() > 0.05 or np.isnan(est)
            lo = -1.0 if bad else S.pct(d)[0]
            above[R] = not bad and lo > 0
            for k in BARS:
                ok[f"{R}|{k}"] += bool(not bad and est >= k and lo > 0)
        ok["firm"] += above[0.8] and above[0.7]
    return {"a": a, "b": b, "c": c, "true_reliability": rel, "shift": shift, "sims": sims,
            "population_rho_size": round(pop[0], 3), "population_partial": round(pop[1], 3),
            "pass": {k: v / sims for k, v in ok.items()}}


def upper(p, n):
    z = 1.96
    return (p + z * z / (2 * n) + z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / (1 + z * z / n)


def main():
    nulls = [(a, b, 0.0, 0.8, s) for a, b, s in product((0.4, 0.6, 0.8), (0.3, 0.6, 0.8, 0.95), (-2.2, -5.5))]
    # real links; b is lowered where needed so that the latent variance stays at one
    real = [(a, b, c, rel, -2.2) for a, b in ((0.6, 0.45), (0.6, 0.2)) for c in (0.3, 0.4, 0.5)
            for rel in (0.8, 0.9)]
    # sales measure size worse than assumed
    worse = [(a, b, 0.0, 0.7, s) for a, b, s in product((0.4, 0.6, 0.8), (0.3, 0.6, 0.8, 0.95), (-2.2, -5.5))]
    jobs = [(*w, n, 7000 + i) for i, (w, n) in enumerate([(w, 2000) for w in nulls] + [(w, 1000) for w in real] +
                                                          [(w, 2000) for w in worse])]
    with ProcessPoolExecutor(8) as ex:
        res = list(ex.map(world, jobs))
    N0, N1 = len(nulls), len(real)
    table = {}
    for k in res[0]["pass"]:
        fp = [r["pass"][k] for r in res[:N0]]
        table[k] = {"max_false_pass": max(fp), "upper95": float(upper(max(fp), 2000)),
                    "mean_power_at_0.80": float(np.mean([r["pass"][k] for r in res[N0:N0 + N1]
                                                          if r["true_reliability"] == 0.8])),
                    "max_false_pass_if_0.70": max(r["pass"][k] for r in res[N0 + N1:])}
    firm = table.pop("firm")                   # the grade of a pass; it takes no part in the choice of the rule
    keep = {k: v for k, v in table.items() if v["upper95"] <= 0.10}
    best = None
    if keep:
        top = max(v["mean_power_at_0.80"] for v in keep.values())
        best = min((k for k, v in keep.items() if v["mean_power_at_0.80"] >= top - 0.01),
                   key=lambda k: float(k.split("|")[1]))
    out = {"selection": best, "firm_grade": firm, "candidates": table, "null_worlds": res[:N0], "real_worlds": res[N0:N0 + N1],
           "worse_worlds": res[N0 + N1:]}
    Path(__file__).resolve().parents[1].joinpath("prereg/rule_tradeoff.json").write_text(json.dumps(out, indent=1) + "\n")
    for k, v in table.items():
        print(k, {a: round(b, 3) for a, b in v.items()}, "<== chosen" if k == best else "")
    print("firm", {a: round(b, 3) for a, b in firm.items()})
    for r in res[N0 + N1:]:
        print("true 0.70:", r["a"], r["b"], r["shift"], "rule", r["pass"]["0.8|0.0"], "firm", r["pass"]["firm"])
    for r in res[N0:N0 + N1]:
        print(r["b"], r["c"], r["true_reliability"], "partial", r["population_partial"], "rho_size", r["population_rho_size"],
              {k: round(r["pass"][k], 2) for k in ("0.8|0.0", "firm")})


if __name__ == "__main__":
    sys.exit(main())
