#!/usr/bin/env python3
"""What the design can detect, on simulated data only (46 car makes, 50 chains). No real score is read.

Latent normal variables: true size T, search X = a*T + e, log-odds of inclusion from b*T + c*X + noise.
Observed size Z has reliability `rel`. Inclusion is a binomial share (108 or 54 answers) with many zeros.
The population partial is the pooled rank partial at n = 20,000 per category with size observed without error.
"""
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import score_brand_size as S

N, K = {"CAR": 46, "QSR": 50}, {"CAR": 108, "QSR": 54}


def draw(rng, n, k, a, b, c, rel, shift=-2.2, scale=2.2):
    T = rng.standard_normal(n)
    X = a * T + np.sqrt(1 - a * a) * rng.standard_normal(n)
    noise = np.sqrt(max(1 - (b * b + c * c + 2 * a * b * c), 0.05))
    L = b * T + c * X + noise * rng.standard_normal(n)
    y = rng.binomial(k, 1 / (1 + np.exp(-(shift + scale * L)))) / k
    Z = np.sqrt(rel) * T + np.sqrt(1 - rel) * rng.standard_normal(n)
    return np.array([y, X, Z])


def population(a, b, c, rng, shift):
    p = [draw(rng, 20000, K[g], a, b, c, 1.0, shift)[:, None, :] for g in N]
    r = S.pooled(p)
    return float(r[1][0]), float(S.partial(*r)[0])


def run(a, b, c, rel, sims=1000, B=500, seed=1, shift=-2.2):
    """Question 2 on both categories, question 1 on the cars alone, with the rules of the scorer."""
    rng = np.random.default_rng(seed)
    pop = population(a, b, c, rng, shift)
    cnt, zero = {}, []
    for _ in range(sims):
        parts = [draw(rng, N[g], K[g], a, b, c, rel, shift) for g in N]
        zero.append(np.mean(np.concatenate([p[0] for p in parts]) == 0))
        draws = S.boot(parts, B, rng)
        ci, _ = S.corrected_interval(draws, S.REL_SIZE)
        if S.grade_beyond(S.rule_beyond(*ci), S.corrected_interval(draws, S.REL_FIRM)[0][0]) == "firm":
            cnt["beyond: firm"] = cnt.get("beyond: firm", 0) + 1
        car = parts[0]
        s = S.pct(S.boot([car], B, rng)[1])
        rho = float(S.pooled([car[:, None, :]])[1][0])
        for key in ("beyond: " + S.rule_beyond(*ci), "size: " + S.rule_size(rho, s[0]),
                    "share: " + S.rule_share(*S.share_interval(*s))):
            cnt[key] = cnt.get(key, 0) + 1
    return {"a": a, "b": b, "c": c, "reliability_of_size": rel, "population_rho_size": round(pop[0], 3),
            "population_partial": round(pop[1], 3), "mean_share_at_zero": round(float(np.mean(zero)), 3),
            "sims": sims, "rates": {k: round(v / sims, 3) for k, v in sorted(cnt.items())}}


JOBS = ([dict(a=0.6, b=0.45, c=c, rel=rel) for rel in (0.7, 0.8, 0.9, 1.0) for c in (0.0, 0.15, 0.25, 0.3, 0.35, 0.4, 0.5)] +
        [dict(a=0.6, b=b, c=0.0, rel=0.8) for b in (0.0, 0.2, 0.7, 0.95)] +
        [dict(a=0.6, b=0.45, c=c, rel=0.8, shift=-5.5) for c in (0.0, 0.4)])


def job(kw):
    return run(**kw)


if __name__ == "__main__":
    with ProcessPoolExecutor(8) as ex:
        out = list(ex.map(job, JOBS))
    for r in out:
        print(json.dumps(r))
    p = Path(__file__).resolve().parents[1] / "prereg/operating_characteristics.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
