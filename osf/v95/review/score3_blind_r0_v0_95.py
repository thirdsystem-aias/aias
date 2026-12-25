"""Third scorer of v0.95, written from the registration text alone (sections 4 and 5) before any
other script of the kit was opened. It shares no code with them.

  python3 score3_v0_95.py --made-up 7     made-up figures (seeded), prints JSON
Reading fixed here where the text left room:
 - a larger number in the column size means a bigger brand;
 - in "sets in studies" the Hartung-Knapp factor is the weighted residual sum over (sets - 1),
   never below 1, on the variance of the generalized least squares average;
 - the range is average +- t * sqrt(variance of the average + spreads), with the same variance.
"""
import json, math, sys
import numpy as np
from scipy import stats, optimize

STUDY = {**{s: "v0.40" for s in ("airlines", "banks")},
         **{s: "v0.67" for s in ("car makes", "fast food")},
         **{s: "v0.44" for s in ("car insurance", "grocery", "pharmacies")},
         **{s: "v0.73" for s in ("clothing", "stores", "furniture", "investing")},
         **{s: "v0.72" for s in ("vodka", "bourbon", "scotch", "tequila", "gin", "brandy")},
         **{s: "v0.26" for s in ("kitchen knives", "headphones", "skincare", "cosmetics")}}
N = dict(zip(STUDY, (10, 25, 44, 47, 22, 19, 13, 22, 13, 11, 11, 25, 25, 25, 25, 25, 18, 18, 10, 19, 17)))


def rho(named, size):
    a, b = stats.rankdata(np.round(named, 10)), stats.rankdata(np.round(size, 10))
    a, b = a - a.mean(), b - b.mean()
    return float(a @ b / math.sqrt((a @ a) * (b @ b)))


def z_and_var(r, n):
    return math.atanh(r), (1 + r * r / 2) / (n - 3)


def fit(z, v, study=None):
    z, v = np.asarray(z, float), np.asarray(v, float)
    k, one = len(z), np.ones(len(z))
    same = np.zeros((k, k)) if study is None else np.array([[float(a == b) for b in study] for a in study])

    def parts(p):
        V = np.diag(v + p[0]) + (p[1] if study is not None else 0.0) * same
        W = np.linalg.inv(V)
        s = one @ W @ one
        m = one @ W @ z / s
        e = z - m
        return V, W, s, m, e @ W @ e

    def loss(p):
        V, W, s, m, q = parts(p)
        return 0.5 * (np.linalg.slogdet(V)[1] + math.log(s) + q)

    dim = 1 if study is None else 2
    best = None
    for start in ([0.0] * dim, [0.02] * dim, [0.1] * dim, [0.2, 0.0][:dim], [0.0, 0.2][-dim:]):
        o = optimize.minimize(loss, start, method="L-BFGS-B", bounds=[(0, 5)] * dim,
                              options=dict(ftol=1e-15, gtol=1e-10, maxiter=2000))
        o = optimize.minimize(loss, o.x, method="Nelder-Mead", bounds=[(0, 5)] * dim,
                              options=dict(xatol=1e-10, fatol=1e-14, maxiter=5000))
        if best is None or o.fun < best.fun:
            best = o
    _, _, s, m, q = parts(best.x)
    var = max(1.0, q / (k - 1)) / s
    return m, var, best.x


def pool(z, v, study):
    k, g = len(z), len(set(study))
    out = {}
    for name, st, dm, dn in (("sets", None, k - 1, k - 2), ("studies", study, g - 1, g - 1)):
        m, var, t = fit(z, v, st)
        h = stats.t.ppf(.975, dm) * math.sqrt(var)
        w = stats.t.ppf(.975, dn) * math.sqrt(var + sum(t))
        out[name] = dict(average=math.tanh(m), interval=[math.tanh(m - h), math.tanh(m + h)],
                         next=[math.tanh(m - w), math.tanh(m + w)], sd=[math.sqrt(x) for x in t])
    lo = [out[a]["interval"][0] for a in out]; hi = [out[a]["interval"][1] for a in out]
    few = k < 10 or g < 5
    out["part1"] = "UNDETERMINED" if few else "CONFIRMED" if min(lo) > .3 else "FALSIFIED" if max(hi) < .3 else "UNDETERMINED"
    out["part2"] = "NOT READ" if few else "ABOVE ZERO" if min(out[a]["next"][0] for a in ("sets", "studies")) > 0 else "ZERO IS INSIDE"
    return out


if __name__ == "__main__":
    if "--made-up" not in sys.argv:
        sys.exit("made-up figures only")
    g = np.random.default_rng(int(sys.argv[-1]))
    shift = {s: g.normal(0, .15) for s in dict.fromkeys(STUDY.values())}
    r = {s: math.tanh(.45 + shift[STUDY[s]] + g.normal(0, .12) + g.normal(0, 1 / math.sqrt(N[s] - 3))) for s in STUDY}
    zv = [z_and_var(r[s], N[s]) for s in STUDY]
    print(json.dumps(pool([a for a, _ in zv], [b for _, b in zv], list(STUDY.values())), indent=1))
