"""Synthetic check for the v1.34 pre-registration (section 8): joint probability that GR reads PASS.
Adapted from the independent review's script (lane W49, 2026-12-12); cells set to the unit counts of L3.
Bivariate/multivariate normal, Pearson r (as v1.22 section 8; a rank statistic on real ranks differs).
No program data are read. Seed 134080. HG1: both |r(G,P_S1)|,|r(G,P_S0)| <= 0.30 (FALSIFIED if any >= 0.50);
HG2: both |r(G,C)| <= 0.30; HG3: r(G5,G6) >= 0.50 (FALSIFIED < 0.30), p<0.05 one-sided is non-binding at
r >= 0.50 for n >= 30 (checked below). Gate: v1.16 order. HG4 ignored (downgrade-only)."""
import numpy as np

rng = np.random.default_rng(134080)
REPS = 20000


def corr_rows(X):
    X = X - X.mean(axis=1, keepdims=True)
    X = X / np.sqrt((X ** 2).sum(axis=1, keepdims=True))
    return X


def r_of(a, b):
    return (corr_rows(a) * corr_rows(b)).sum(axis=1)


def sim(n, n_o, rho_p, rho_c, rho_r, rho_pp=0.85, rho_cc=0.5):
    # variables: G, P1, P0, C1, C0
    S = np.eye(5)
    S[0, 1] = S[1, 0] = rho_p
    S[0, 2] = S[2, 0] = rho_p
    S[1, 2] = S[2, 1] = rho_pp
    S[0, 3] = S[3, 0] = rho_c
    S[0, 4] = S[4, 0] = rho_c
    S[3, 4] = S[4, 3] = rho_cc
    L = np.linalg.cholesky(S)
    Z = rng.standard_normal((REPS, n, 5)) @ L.T
    G, P1, P0, C1, C0 = (Z[:, :, i] for i in range(5))
    rp1, rp0, rc1, rc0 = r_of(G, P1), r_of(G, P0), r_of(G, C1), r_of(G, C0)

    def sep(a, b):
        fal = (np.abs(a) >= 0.50) | (np.abs(b) >= 0.50)
        con = (~fal) & (np.abs(a) <= 0.30) & (np.abs(b) <= 0.30)
        return con, fal
    h1c, h1f = sep(rp1, rp0)
    h2c, h2f = sep(rc1, rc0)
    S2 = np.array([[1, rho_r], [rho_r, 1]])
    L2 = np.linalg.cholesky(S2)
    W = rng.standard_normal((REPS, n_o, 2)) @ L2.T
    rr = r_of(W[:, :, 0], W[:, :, 1])
    h3c, h3f = rr >= 0.50, rr < 0.30
    fail = h1f | h2f | h3f
    pas = (~fail) & h1c & h2c & h3c
    return dict(H1C=h1c.mean(), H2C=h2c.mean(), H3C=h3c.mean(), PASS=pas.mean(), FAIL=fail.mean(),
                MARG=1 - pas.mean() - fail.mean())


print("n_rated n_overlap rho_GP rho_retest | P(HG1 C) P(HG2 C) P(HG3 C) | P(PASS) P(FAIL) P(MARGINAL)")
for n, n_o in ((30, 30), (36, 30), (41, 38), (44, 38)):
    for rho_p in (0.0, 0.10, 0.20, 0.30):
        for rho_r in (0.60, 0.76):
            d = sim(n, n_o, rho_p, 0.0, rho_r)
            print(f"{n:7d} {n_o:9d} {rho_p:6.2f} {rho_r:10.2f} | {d['H1C']:.2f}     {d['H2C']:.2f}     "
                  f"{d['H3C']:.2f}     | {d['PASS']:.2f}    {d['FAIL']:.2f}    {d['MARG']:.2f}")
# p check: smallest r >= 0.50 at n = 30 gives one-sided Fisher-z p
import math
z = math.atanh(0.50) * math.sqrt(30 - 3)
print("one-sided p at r = 0.50, n = 30 (Fisher z):", round(0.5 * math.erfc(z / math.sqrt(2)), 5))
