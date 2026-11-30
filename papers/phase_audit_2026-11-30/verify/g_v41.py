"""Lane G independent recompute: v0.41 phi statistics (and v1.8 two-wave figure, v0.37 t2 tertiary)
with float phi vs exact-fraction phi. Source: osf/v41/v41_three_wave_table.csv (k_per_model per wave).
Rules: v0.41-prereg-r1 (H_Phi_LongHorizon pooled Spearman t2-t3; H_Horizon_Decay D = rho12 - rho13 on
units defined in all three waves; H_Drift on within-substrate percentile-rank deltas)."""
import csv, ast, sys
from fractions import Fraction as Fr
import numpy as np
from scipy import stats

F = 6
W = {}
mism = 0
for r in csv.DictReader(open(sys.argv[1])):
    k = ast.literal_eval(r["k_per_model"]) if r["k_per_model"] else None
    phi_ex = phi_fl = None
    if k:
        m = len(k); K = sum(k)
        if 0 < K < m * F:
            pi = Fr(K, m * F)
            phi_ex = sum((Fr(x) - F * pi) ** 2 for x in k) / (F * pi * (1 - pi)) / (m - 1)
            kf = np.asarray(k, float); pf = float(kf.sum() / (m * F))
            phi_fl = float(((kf - F * pf) ** 2).sum() / (F * pf * (1.0 - pf)) / (m - 1))
    tab = float(r["phi"]) if r["phi"] not in ("", "None", "nan") else None
    if (tab is None) != (phi_fl is None) or (tab is not None and tab != phi_fl):
        mism += 1
    W.setdefault(r["wave"], {})[(r["substrate"], r["brand"])] = dict(
        ex=phi_ex, fl=tab, pi=float(r["pi_hat"]) if r["pi_hat"] else None)
print("rows per wave", {w: len(v) for w, v in W.items()}, "float phi != table:", mism)

def sp(x, y):
    return float(np.corrcoef(stats.rankdata(x), stats.rankdata(y))[0, 1])

def wr(v, g):
    v = np.asarray(v, dtype=object); g = np.asarray(g); out = np.empty(len(v))
    for s in dict.fromkeys(g):
        i = np.where(g == s)[0]; out[i] = stats.rankdata(list(v[i]))
    return out

def pct(v, g):
    g = np.asarray(g); return wr(v, g) / np.array([np.sum(g == s) for s in g], float)

def pairs(a, b, key, subs=None):
    ks = [u for u in W[a] if u in W[b] and W[a][u][key] is not None and W[b][u][key] is not None
          and (subs is None or u[0] in subs)]
    return ks, [W[a][u][key] for u in ks], [W[b][u][key] for u in ks], [u[0] for u in ks]

def rk(v):
    return stats.rankdata(list(v))

for key in ("fl", "ex"):
    print(f"===== phi {key}")
    ks, x, y, g = pairs("t2", "t3", key)
    print(f"H_Phi_LongHorizon t2-t3 pooled rho {np.corrcoef(rk(x), rk(y))[0,1]:.5f} n {len(ks)}"
          f"  within-substrate {np.corrcoef(wr(x,g), wr(y,g))[0,1]:.5f}")
    loso = {s: np.corrcoef(rk([a for a, gg in zip(x, g) if gg != s]), rk([b for b, gg in zip(y, g) if gg != s]))[0, 1]
            for s in dict.fromkeys(g)}
    print("   LOSO", {s: round(v, 4) for s, v in loso.items()})
    ks1, x1, y1, g1 = pairs("t1", "t2", key)
    print(f"t1-t2 pooled rho (v1.8 two-wave / gate P2) {np.corrcoef(rk(x1), rk(y1))[0,1]:.5f} n {len(ks1)}")
    trio = {"v0.20", "v0.21", "v0.22"}
    kt, xt, yt, _ = pairs("t1", "t2", key, trio)
    print(f"t1-t2 trio (v0.37 tertiary) rho {np.corrcoef(rk(xt), rk(yt))[0,1]:.5f} n {len(kt)}")
    three = [u for u in W["t1"] if all(u in W[w] and W[w][u][key] is not None for w in ("t1", "t2", "t3"))]
    v1 = [W["t1"][u][key] for u in three]; v2 = [W["t2"][u][key] for u in three]; v3 = [W["t3"][u][key] for u in three]
    r12 = np.corrcoef(rk(v1), rk(v2))[0, 1]; r13 = np.corrcoef(rk(v1), rk(v3))[0, 1]
    print(f"Decay: n {len(three)} rho12 {r12:.5f} rho13 {r13:.5f} D {r12-r13:+.5f}")
    phi2 = x; phi3 = y
    pi2 = [W["t2"][u]["pi"] for u in ks]; pi3 = [W["t3"][u]["pi"] for u in ks]
    dphi = pct(phi3, g) - pct(phi2, g); dpi = pct(pi3, g) - pct(pi2, g)
    print(f"Drift rho {sp(dphi, dpi):+.5f}  baseline t2 coupling {sp(pct(phi2,g), pct(pi2,g)):+.5f}")

# ---- fully exact drift: percentile ranks as Fractions (average ranks are k/2), deltas exact ----
def wr_ex(v, g):
    g = list(g); out = [None] * len(v)
    for s in dict.fromkeys(g):
        i = [j for j, gg in enumerate(g) if gg == s]
        r = stats.rankdata([v[j] for j in i])
        n = len(i)
        for j, rr in zip(i, r):
            out[j] = Fr(int(round(2 * rr)), 2 * n)
    return out

for key in ("fl", "ex"):
    ks, x, y, g = pairs("t2", "t3", key)
    pi2 = [W["t2"][u]["pi"] for u in ks]; pi3 = [W["t3"][u]["pi"] for u in ks]
    a3, a2, b3, b2 = wr_ex(y, g), wr_ex(x, g), wr_ex(pi3, g), wr_ex(pi2, g)
    dphi = [p - q for p, q in zip(a3, a2)]; dpi = [p - q for p, q in zip(b3, b2)]
    print(f"Drift with exact percentile deltas, phi {key}: rho {sp(dphi, dpi):+.5f}")

# ---- exact-tie inference for D (bootstrap within substrate, 10,000, seed 410042) and drift p (seed 410044) ----
def rk_f(v):
    return stats.rankdata(v)
for key in ("fl", "ex"):
    three = [u for u in W["t1"] if all(u in W[w] and W[w][u][key] is not None for w in ("t1", "t2", "t3"))]
    g = np.array([u[0] for u in three])
    v1 = np.array([float(W["t1"][u][key]) for u in three]); v2 = np.array([float(W["t2"][u][key]) for u in three])
    v3 = np.array([float(W["t3"][u][key]) for u in three])
    rng = np.random.default_rng(410042)
    gidx = [np.where(g == s)[0] for s in dict.fromkeys(g)]
    boots = []
    for _ in range(10000):
        idx = np.concatenate([rng.choice(gi, size=len(gi), replace=True) for gi in gidx])
        a, b, c = v1[idx], v2[idx], v3[idx]
        d = np.corrcoef(rk_f(a), rk_f(b))[0, 1] - np.corrcoef(rk_f(a), rk_f(c))[0, 1]
        if np.isfinite(d):
            boots.append(d)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    print(f"D bootstrap 95% ({key}): [{lo:+.3f}, {hi:+.3f}]")
    ks, x, y, gg = pairs("t2", "t3", key)
    pi2 = [W["t2"][u]["pi"] for u in ks]; pi3 = [W["t3"][u]["pi"] for u in ks]
    dphi = np.array([float(p - q) for p, q in zip(wr_ex(y, gg), wr_ex(x, gg))])
    dpi = np.array([float(p - q) for p, q in zip(wr_ex(pi3, gg), wr_ex(pi2, gg))])
    rx, ry = rk_f(dphi), rk_f(dpi)
    obs = np.corrcoef(rx, ry)[0, 1]
    rng = np.random.default_rng(410044); gi2 = [np.where(np.array(gg) == s)[0] for s in dict.fromkeys(gg)]
    idx = np.arange(len(ry)); hits = 0
    for _ in range(10000):
        for gi in gi2:
            idx[gi] = rng.permutation(gi)
        hits += abs(np.corrcoef(rx, ry[idx])[0, 1]) >= abs(obs) - 1e-12
    print(f"drift ({key}, exact deltas) rho {obs:+.4f} two-sided p {(hits+1)/10001:.3f}")
