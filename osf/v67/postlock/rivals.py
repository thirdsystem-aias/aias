"""Made-up AIs with simpler explanations, put through the registered test of v0.67. No real data is read.

44 car makes and 47 chains (the units left after Entry 2). Every world draws latent normal variables, then
answers (108 or 54 per unit), and applies the locked functions and rules of score_brand_size.py.
S  true size      Z  sales as measured (reliability rel)      F  fame      X  search      L  how readily AI names it
"""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in (HERE.parent / "scripts", HERE / "repo/osf/v67/scripts") if p.exists())))
import score_brand_size as S  # noqa: E402

N, K = {"CAR": 44, "QSR": 47}, {"CAR": 108, "QSR": 54}
SIMS, B = int(os.environ.get("SIMS", 1000)), 500


def mix(g, r, a):
    return r * a + np.sqrt(1 - r * r) * g.standard_normal(a.size)


def count(g, L, k, shift, scale=2.2):
    return g.binomial(k, 1 / (1 + np.exp(-(shift + scale * L)))) / k


def draw(g, w, cat, n):
    kind, k, sh = w["kind"], K[cat], w.get("shift", -2.2)
    T = g.standard_normal(n)
    if kind == "size":                       # AI and search follow true size only
        X, L = mix(g, w["xs"], T), mix(g, w["ls"], T)
    elif kind == "fame":                     # both follow fame; fame follows size in part
        F = mix(g, w["fs"], T)
        X, L = mix(g, w["xf"], F), mix(g, w["lf"], F)
    elif kind == "cutoff":                   # AI names only brands above a cutoff of fame, all of them equally
        F = mix(g, w["fs"], T)
        X = mix(g, w["xf"], F)
        cut = np.quantile(F, w["never"])
        y = g.binomial(k, np.where(F > cut, .35, 0.0)) / k
        return np.array([y, X, T])
    elif kind == "cutoff_size":              # the same cutoff on size: little-known names are the small ones
        X = mix(g, w["xs"], T)
        y = g.binomial(k, np.where(T > np.quantile(T, w["never"]), .35, 0.0)) / k
        Z = mix(g, np.sqrt(w["rel"]), T)
        return np.array([y, X, Z])
    elif kind == "price":                    # cars: both follow sales value, sales are counted in units
        X, L = mix(g, w["xs"], T), mix(g, w["ls"], T)
        r = w["uv"] if cat == "CAR" else np.sqrt(.8)
        return np.array([count(g, L, k, sh), X, mix(g, r, T)])
    elif kind == "real":                     # what the study hopes for: AI follows search itself
        X = mix(g, .6, T)
        c, b = w["c"], .45
        L = b * T + c * X + np.sqrt(1 - (b * b + c * c + 1.2 * b * c)) * g.standard_normal(n)
    elif kind == "none":
        X, L = mix(g, .6, T), g.standard_normal(n)
    return np.array([count(g, L, k, sh), X, mix(g, np.sqrt(w.get("rel", 1.0)), T)])


def run(a):
    w, seed = a
    g = np.random.default_rng(seed)
    n = {"passed": 0, "firm": 0, "ruled out at 0.20": 0, "inconclusive": 0, "met": 0, "failed": 0}
    est, flip, zero = [], [], []
    for _ in range(SIMS):
        parts = [draw(g, w, c, N[c]) for c in N]
        zero.append(np.mean([np.mean(p[0] == 0) for p in parts]))
        r = [float(v[0]) for v in S.pooled([p[:, None, :] for p in parts])]
        d = S.boot(parts, B, g)
        ci = S.corrected_interval(d, S.REL_SIZE)[0]
        res = S.rule_beyond(*ci)
        n[res] += 1
        est.append(float(S.partial(*r, S.REL_SIZE)))
        if res == "passed":
            n["firm"] += S.grade_beyond(res, S.corrected_interval(d, S.REL_FIRM)[0][0]) == "firm"
            hold = []
            for rel in S.REL_SIZE_GRID:
                lo = S.corrected_interval(d, rel)[0][0]
                if lo is None or lo <= 0:
                    break
                hold.append(rel)
            if hold:
                flip.append(min(hold))
        car = parts[0]
        rho = float(S.pooled([car[:, None, :]])[1][0])
        q1 = S.rule_size(rho, S.pct(S.boot([car], B, g)[1])[0])
        if q1 in n:
            n[q1] += 1
    return {**w, "never_named": round(float(np.mean(zero)), 2), "sims": SIMS,
            **{k: round(v / SIMS, 3) for k, v in n.items()}, "median_estimate": round(float(np.nanmedian(est)), 2),
            "median_flip_point_of_passes": float(np.median(flip)) if len(flip) > 20 else None}


W = [dict(kind="none")]
W += [dict(kind="size", xs=xs, ls=ls, rel=rel) for rel in (1.0, .9, .8, .7, .62) for xs, ls in ((.6, .6), (.8, .8), (.8, .95))]
W += [dict(kind="fame", fs=fs, xf=f, lf=f, rel=rel) for rel in (1.0, .8) for fs in (.9, .75, .6) for f in (.95, .8, .65)]
W += [dict(kind="fame", fs=.75, xf=.8, lf=.8, rel=.8, shift=-5.5)]
W += [dict(kind="cutoff", fs=fs, xf=.8, never=nv) for fs in (.9, .75) for nv in (.3, .6)]
W += [dict(kind="cutoff_size", xs=xs, never=nv, rel=rel) for rel in (1.0, .8, .7) for xs in (.6, .8) for nv in (.3, .6)]
W += [dict(kind="price", xs=.8, ls=.8, uv=uv) for uv in (.8, .6, .4)]
W += [dict(kind="real", c=c, rel=.8) for c in (.3, .4, .5)]

if __name__ == "__main__":
    with ProcessPoolExecutor(2) as ex:
        out = []
        for r in ex.map(run, [(w, 327000 + i) for i, w in enumerate(W)]):
            out.append(r)
            print(json.dumps(r), flush=True)
    (HERE / ("rivals.json" if SIMS == 1000 else "rivals_small.json")).write_text(json.dumps(out, indent=1) + "\n")
