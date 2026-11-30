"""Lane G: v1.9 Stage 2 correlations (C_phi FLOOR ADD) recomputed from v41_three_wave_table.csv on
three rank bases (raw within-substrate ranks as the scorer; within-substrate percentile ranks as the
paper's section 3.4 says; centred ranks), each with float phi and with exact (tied) phi."""
import csv, ast, sys
from fractions import Fraction as Fr
import numpy as np
from scipy import stats

F = 6
W = {}
for r in csv.DictReader(open(sys.argv[1])):
    k = ast.literal_eval(r["k_per_model"]); m = len(k); K = sum(k)
    P = 100.0 * (float(r["C_P"]) / m + 2.0 * float(r["pi_hat"])) / 3.0
    fl = float(r["phi"]) if r["phi"] not in ("", "None") else None
    ex = None
    if 0 < K < m * F:
        pi = Fr(K, m * F)
        ex = sum((Fr(x) - F * pi) ** 2 for x in k) / (F * pi * (1 - pi)) / (m - 1)
    def cstar(phi):
        if K == m * F:
            return 100.0 if K >= 6 else None
        if phi is None or K < 6:
            return None
        return 100 * (1 - phi / Fr(F * m, m - 1)) if isinstance(phi, Fr) else 100.0 * (1.0 - phi / (F * m / (m - 1)))
    W.setdefault(r["wave"], []).append(dict(s=r["substrate"], b=r["brand"], P=P,
                                            Cfl=cstar(fl), Cex=cstar(ex)))

def ranks(v, g, basis):
    g = np.asarray(g); out = np.empty(len(v))
    for s in dict.fromkeys(g):
        i = np.where(g == s)[0]
        r = stats.rankdata([v[j] for j in i])
        out[i] = r if basis == "raw" else (r / len(i) if basis == "pct" else r - r.mean())
    return out

def rho(x, y, g, basis):
    return float(np.corrcoef(ranks(x, g, basis), ranks(y, g, basis))[0, 1])

for c in ("Cfl", "Cex"):
    t3 = [u for u in W["t3"] if u[c] is not None]
    g = [u["s"] for u in t3]
    print(c, "rated per substrate at t3", {s: g.count(s) for s in dict.fromkeys(g)})
    for basis in ("raw", "pct", "cen"):
        d = rho([u[c] for u in t3], [u["P"] for u in t3], g, basis)
        t2 = {(u["s"], u["b"]): u for u in W["t2"]}
        pr = [(t2[(u["s"], u["b"])][c], u[c], u["s"]) for u in W["t3"]
              if (u["s"], u["b"]) in t2 and u[c] is not None and t2[(u["s"], u["b"])][c] is not None]
        rr = rho([a for a, _, _ in pr], [b for _, b, _ in pr], [s for _, _, s in pr], basis)
        print(f"  {basis}: dissociation |rho(C*t3,Pt3)| {abs(d):.4f} (n {len(t3)});  reliability rho(C*t2,C*t3) {rr:.4f} (n {len(pr)})")

# ---- Table 1, C_phi FLOOR rows (Stage 1, t1/t2), raw within-substrate ranks, float vs exact phi ----
def A(u, c, form):
    C = u[c]; P = u["P"]
    if form == "ADD":
        return P if C is None else (P + C) / 2
    return 0.5 * P if C is None else P * (0.5 + 0.5 * C / 100)

def to_float(v):
    return None if v is None else float(v)

for c in ("Cfl", "Cex"):
    out = []
    for w in ("t1", "t2"):
        rated = [u for u in W[w] if u[c] is not None]
        out.append(("K1 " + w, rho([u[c] for u in rated], [u["P"] for u in rated], [u["s"] for u in rated], "raw")))
    for form in ("ADD", "MOD"):
        for w in ("t1", "t2"):
            us = W[w]
            out.append((f"K2 {form} {w}", rho([to_float(A(u, c, form)) for u in us], [u["P"] for u in us], [u["s"] for u in us], "raw")))
        k2 = {(u["s"], u["b"]): u for u in W["t2"]}
        pr = [(to_float(A(u, c, form)), to_float(A(k2[(u["s"], u["b"])], c, form)), u["s"]) for u in W["t1"]]
        out.append((f"retest A {form}", rho([a for a, _, _ in pr], [b for _, b, _ in pr], [s for _, _, s in pr], "raw")))
    k2 = {(u["s"], u["b"]): u for u in W["t2"]}
    pr = [(u[c], k2[(u["s"], u["b"])][c], u["s"]) for u in W["t1"] if u[c] is not None and k2[(u["s"], u["b"])][c] is not None]
    out.append(("retest C*", rho([a for a, _, _ in pr], [b for _, b, _ in pr], [s for _, _, s in pr], "raw")))
    print(c, " ".join(f"{k}={v:.4f}" for k, v in out))
