"""Lane G independent recompute of v0.37 (IL-Direct x phi) with float and exact phi.
Source: osf/methodology/v1_7/data/v1_7_cpc.csv (r_per_model = k vector, reconciled bit-for-bit by the
v0.37 Stage-0 gate), R_cult_total - R_cat_total = IL-Direct, C_P, mean_r. Rules: v0.37-prereg-r2
(pooled within-substrate Spearman = Pearson on concatenated within-substrate average ranks;
within-substrate permutation of IL; 4-var precision-matrix partial; LOSO)."""
import csv, ast, sys
from fractions import Fraction as Fr
import numpy as np
from scipy import stats

SRC = sys.argv[1]
TRIO = ["v0.20", "v0.21", "v0.22"]
M = F = 6
rows = []
for r in csv.DictReader(open(SRC)):
    if r["substrate"] not in TRIO:
        continue
    k = ast.literal_eval(r["r_per_model"])
    assert len(k) == M
    K = sum(k)
    if K == 0 or K == M * F:
        continue
    pi = Fr(K, M * F)
    phi_ex = sum((Fr(x) - F * pi) ** 2 for x in k) / (F * pi * (1 - pi)) / (M - 1)
    kf = np.asarray(k, float); pf = kf.sum() / 36
    phi_fl = float(((kf - F * pf) ** 2).sum() / (F * pf * (1 - pf)) / (M - 1))
    rows.append(dict(sub=r["substrate"], brand=r["brand"], k=k, phi_ex=phi_ex, phi_fl=phi_fl,
                     il=float(r["R_cult_total"]) - float(r["R_cat_total"]),
                     cp=float(r["C_P"]), rm=float(r["mean_r"])))
print("n", len(rows), {s: sum(r["sub"] == s for r in rows) for s in TRIO})
for s in TRIO:
    sr = [r for r in rows if r["sub"] == s]
    print(s, "distinct float phi", len({r["phi_fl"] for r in sr}), "exact", len({r["phi_ex"] for r in sr}))

def wranks(rr, key):
    out = []
    for s in TRIO:
        v = [r[key] for r in rr if r["sub"] == s]
        if len(v) >= 2:
            out.append(stats.rankdata(v, method="average"))
    return np.concatenate(out)

def rho(rr, phikey, ilkey="il"):
    return float(np.corrcoef(wranks(rr, ilkey), wranks(rr, phikey))[0, 1])

def partial(rr, phikey):
    R = np.vstack([wranks(rr, k) for k in ["il", phikey, "cp", "rm"]])
    P = np.linalg.inv(np.corrcoef(R))
    return float(-P[0, 1] / np.sqrt(P[0, 0] * P[1, 1]))

def perm(rr, fn, obs, seed=370037, draws=10000):
    rng = np.random.default_rng(seed)
    idx = {s: [i for i, r in enumerate(rr) if r["sub"] == s] for s in TRIO}
    il = np.array([r["il"] for r in rr]); ge = 0
    for _ in range(draws):
        p = il.copy()
        for ii in idx.values():
            p[ii] = rng.permutation(p[ii])
        pr = [dict(r, il=p[i]) for i, r in enumerate(rr)]
        if abs(fn(pr)) >= abs(obs):
            ge += 1
    return ge / draws

for key in ["phi_fl", "phi_ex"]:
    for r in rows:
        r["_phi"] = float(r[key]) if key == "phi_fl" else r[key]  # Fraction ranks exactly
    p0 = rho(rows, "_phi"); pp = partial(rows, "_phi")
    print(f"== {key}: pooled rho {p0:+.5f}  partial {pp:+.5f}")
    print("   LOSO", [f"drop {d}: {rho([r for r in rows if r['sub'] != d], '_phi'):+.4f}" for d in TRIO])
    print("   per-sub", [f"{s}: {stats.spearmanr([r['il'] for r in rows if r['sub']==s],[float(r['_phi']) if key=='phi_fl' else r['_phi'] for r in rows if r['sub']==s])[0]:+.4f}" if key=='phi_fl' else s for s in TRIO])
    if key == "phi_ex":
        for s in TRIO:
            sr = [r for r in rows if r["sub"] == s]
            x = stats.rankdata([r["il"] for r in sr]); y = stats.rankdata([r["phi_ex"] for r in sr])
            print("   per-sub exact", s, f"{np.corrcoef(x, y)[0,1]:+.4f}")
    print("   perm p (seed 370037, 10k)", perm(rows, lambda rr: rho(rr, "_phi"), p0),
          " partial perm p", perm(rows, lambda rr: partial(rr, "_phi"), pp))
    # centred (B3)
    def centred(rr, key2):
        out = []
        for s in TRIO:
            v = [r[key2] for r in rr if r["sub"] == s]
            rk = stats.rankdata(v); out.append(rk - rk.mean())
        return np.concatenate(out)
    print("   centred pooled", f"{np.corrcoef(centred(rows,'il'), centred(rows,'_phi'))[0,1]:+.4f}")
