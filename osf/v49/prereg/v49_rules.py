"""v0.49 (written in DRAFT r1, frozen in r6): the discriminant-family statistics and verdict rule (section 6 and 7.2).

Pure functions, numpy and scipy only, no file or network access. The scorer
(score_v0_49.py) imports these; the simulation (simulate_v49_rules.py) and the
tests (test_v49_rules.py) use the same code, so the rule that is simulated is the
rule that gets scored.

Conventions (section 6): values are ranked within category (average ranks) and
centred on the category's mean rank; rho_w is Pearson r over all pooled units;
alpha_P is Cronbach's alpha with the providers as items.
"""
import numpy as np
from scipy.stats import rankdata

BOUND = 0.85          # redundancy bound, this study's own pre-set value (r1: not labelled HTMT)
ALPHA_FLOOR = 0.80    # gate G4 (r1; was 0.50 in r0)
R_X_FLOOR = 0.70      # gate G3 (r1; was 0.50 in r0)


def _blocks(cat):
    cat = np.asarray(cat)
    return [np.flatnonzero(cat == c) for c in np.unique(cat)]


def centred_ranks(x, cat):
    """Average ranks within category, centred on the category mean rank.
    x may be (n,) or (B, n); ranks are taken along the last axis."""
    x = np.asarray(x, dtype=float)
    out = np.empty_like(x)
    for idx in _blocks(cat):
        r = rankdata(x[..., idx], axis=-1)
        out[..., idx] = r - (len(idx) + 1) / 2.0
    return out


def _pearson(a, b):
    a = a - a.mean(axis=-1, keepdims=True)
    b = b - b.mean(axis=-1, keepdims=True)
    den = np.sqrt((a * a).sum(-1) * (b * b).sum(-1))
    with np.errstate(divide="ignore", invalid="ignore"):
        return (a * b).sum(-1) / den


def rho_w(x, y, cat):
    return _pearson(centred_ranks(x, cat), centred_ranks(y, cat))


def cronbach_alpha(pm, cat):
    """pm: (n, k) or (B, n, k) provider values. Alpha on within-category centred ranks."""
    pm = np.asarray(pm, dtype=float)
    k = pm.shape[-1]
    ranks = np.stack([centred_ranks(pm[..., j], cat) for j in range(k)], axis=-1)
    item_var = ranks.var(axis=-2, ddof=1).sum(-1)
    tot_var = ranks.sum(-1).var(axis=-1, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        return k / (k - 1.0) * (1.0 - item_var / tot_var)


def rho_star(rw, alpha, r_x):
    """Correction for attenuation. nan when alpha * r_x <= 0."""
    d = np.asarray(alpha, dtype=float) * r_x
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(d > 0, np.asarray(rw) / np.sqrt(np.where(d > 0, d, 1.0)), np.nan)


def agreement_gap(pm, x, cat):
    """CF statistic: mean provider-pair rho_w minus mean |rho_w(provider, X)|. Works on (n,k) or (B,n,k)."""
    pm = np.asarray(pm, dtype=float)
    k = pm.shape[-1]
    pairs = [rho_w(pm[..., i], pm[..., j], cat) for i in range(k) for j in range(i + 1, k)]
    outer = [np.abs(rho_w(pm[..., m], x, cat)) for m in range(k)]
    return np.mean(pairs, axis=0) - np.mean(outer, axis=0)


def presence(pm):
    return np.asarray(pm, dtype=float).mean(axis=-1)


def bootstrap(pm, x, cat, r_x, B, rng):
    """Units resampled within category; rho_w, alpha_P, rho*, and the CF gap recomputed in each resample.
    Returns dict of arrays of length B (rho_star is nan where alpha*r <= 0)."""
    pm = np.asarray(pm, dtype=float)
    x = np.asarray(x, dtype=float)
    cat = np.asarray(cat)
    n = len(x)
    idx = np.empty((B, n), dtype=int)
    for blk in _blocks(cat):
        idx[:, blk] = blk[rng.integers(0, len(blk), size=(B, len(blk)))]
    pmb, xb = pm[idx], x[idx]           # (B, n, k), (B, n); category labels are unchanged by position
    rw = rho_w(presence(pmb), xb, cat)
    al = cronbach_alpha(pmb, cat)
    return {"rho_w": rw, "alpha": al, "rho_star": rho_star(rw, al, r_x),
            "gap": agreement_gap(pmb, xb, cat)}


def interval(a, level=0.95):
    a = np.asarray(a)
    a = a[~np.isnan(a)]
    lo, hi = np.percentile(a, [100 * (1 - level) / 2, 100 * (1 + level) / 2])
    return float(lo), float(hi), int(len(a))


def verdict_disc(pm, x, cat, r_x, boot, bound=BOUND, alpha_floor=ALPHA_FLOOR, r_floor=R_X_FLOOR):
    """r1 rule, symmetric. UNDETERMINED if G3/G4 fail or more than 1% of resamples are unusable.
    CONFIRMED iff the upper 95% bound of rho* < bound and the CF gap point value > 0.
    FALSIFIED iff the lower 95% bound of rho* >= bound, or CF is reversed (upper 95% bound of the gap < 0).
    MARGINAL otherwise."""
    pm = np.asarray(pm, dtype=float)
    al = float(cronbach_alpha(pm, cat))
    if r_x < r_floor or al < alpha_floor:
        return "UNDETERMINED", {"alpha": al}
    lo, hi, n_ok = interval(boot["rho_star"])
    if n_ok < 0.99 * len(boot["rho_star"]):
        return "UNDETERMINED", {"alpha": al, "usable": n_ok}
    rw = float(rho_w(presence(pm), x, cat))
    point = float(rho_star(rw, al, r_x))
    gap = float(agreement_gap(pm, x, cat))
    g_lo, g_hi, _ = interval(boot["gap"])
    detail = {"alpha": al, "rho_w": rw, "rho_star": point, "lo": lo, "hi": hi, "gap": gap, "gap_hi": g_hi}
    if g_hi < 0 or lo >= bound:
        return "FALSIFIED", detail
    if hi < bound and gap > 0:
        return "CONFIRMED", detail
    return "MARGINAL", detail


def verdict_disc_r0(pm, x, cat, r_x, boot, alpha_floor=0.50, r_floor=0.50):
    """r0 rule, kept only so the simulation can show what r1 changes: CONFIRMED iff upper bound < 0.85 and CF holds;
    FALSIFIED iff point rho* >= 0.90 or CF reversed (point); MARGINAL otherwise."""
    pm = np.asarray(pm, dtype=float)
    al = float(cronbach_alpha(pm, cat))
    if r_x < r_floor or al < alpha_floor:
        return "UNDETERMINED", {}
    lo, hi, _ = interval(boot["rho_star"])
    rw = float(rho_w(presence(pm), x, cat))
    point = float(rho_star(rw, al, r_x))
    gap = float(agreement_gap(pm, x, cat))
    if point >= 0.90 or gap <= 0:
        return "FALSIFIED", {}
    if hi < 0.85:
        return "CONFIRMED", {}
    return "MARGINAL", {}


def joint_r2(pm, predictors, cat, alpha=None):
    """Secondary H49_Joint: share of Presence's reliable variance explained jointly by the predictors
    (MA1, PA, market share), as R2 of centred ranks of Presence on the centred ranks of the predictors,
    divided by alpha_P. Returns (r2, r2_over_alpha). Ordinary least squares, no intercept (ranks are centred)."""
    y = centred_ranks(presence(pm), cat)
    X = np.column_stack([centred_ranks(p, cat) for p in predictors])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    r2 = 1.0 - float((resid ** 2).sum() / (y ** 2).sum())
    a = float(cronbach_alpha(pm, cat)) if alpha is None else alpha
    return r2, r2 / a


# ------------------------------------------------------------------------------------------------ r5 additions
# Everything below was added in r5 (kit freeze): the joint-R2 bootstrap (H49_Joint), the permutation test, and the
# S-v028 / S-v029 readings printed beside each discriminant verdict. The functions above are unchanged from r1.
SEED_JOINT = 490035
SEED_V028 = 490030
V028_CONFIRMED_BELOW = 0.50
V028_FALSIFIED_FROM = 0.74
V029_RHO_BELOW = 0.20
V029_P_FROM = 0.05
MIN_N_V028 = 12


def _resample_idx(cat, B, rng):
    cat = np.asarray(cat)
    n = len(cat)
    idx = np.empty((B, n), dtype=int)
    for blk in _blocks(cat):
        idx[:, blk] = blk[rng.integers(0, len(blk), size=(B, len(blk)))]
    return idx


def joint_r2_bootstrap(pm, predictors, cat, B=10000, rng=None, level=0.95):
    """H49_Joint (descriptive): R2 / alpha_P of Presence's centred ranks on the centred ranks of the predictors, with a
    percentile interval from units resampled within category (seed SEED_JOINT in the scorer). Returns a dict with the
    point value, the interval, and the number of unusable resamples (singular design or alpha <= 0)."""
    rng = np.random.default_rng(SEED_JOINT) if rng is None else rng
    pm = np.asarray(pm, dtype=float)
    preds = [np.asarray(p, dtype=float) for p in predictors]
    r2, r2a = joint_r2(pm, preds, cat)
    idx = _resample_idx(cat, B, rng)
    pmb = pm[idx]
    y = centred_ranks(presence(pmb), cat)                              # (B, n)
    X = np.stack([centred_ranks(p[idx], cat) for p in preds], axis=-1)  # (B, n, p)
    al = cronbach_alpha(pmb, cat)
    beta = np.einsum("bpn,bn->bp", np.linalg.pinv(X), y)
    resid = y - np.einsum("bnp,bp->bn", X, beta)
    with np.errstate(divide="ignore", invalid="ignore"):
        r2b = 1.0 - (resid ** 2).sum(-1) / (y ** 2).sum(-1)
        ratio = np.where(al > 0, r2b / al, np.nan)
    ok = ratio[~np.isnan(ratio)]
    lo, hi = np.percentile(ok, [100 * (1 - level) / 2, 100 * (1 + level) / 2]) if len(ok) else (np.nan, np.nan)
    return {"r2": float(r2), "r2_over_alpha": float(r2a), "lo": float(lo), "hi": float(hi),
            "n_usable": int(len(ok)), "n_resamples": int(B), "n_units": int(len(pm))}


def permutation_p(x, y, cat, draws, rng, two_sided=True):
    """Permutation p value of rho_w: y permuted within category; p = (hits + 1) / (draws + 1)."""
    x, y, cat = np.asarray(x, float), np.asarray(y, float), np.asarray(cat)
    obs = float(rho_w(x, y, cat))
    hits = 0
    perm = np.arange(len(y))
    for _ in range(draws):
        for blk in _blocks(cat):
            perm[blk] = rng.permutation(blk)
        s = float(rho_w(x, y[perm], cat))
        if (abs(s) >= abs(obs) if two_sided else s >= obs):
            hits += 1
    return obs, (hits + 1) / (draws + 1)


def bca_rho_w(x, y, cat, B=10000, rng=None, alpha=0.05):
    """BCa interval for rho_w, units resampled within category (v0.28's BCa rule applied to the pooled within-category
    statistic). Returns (lo, hi) or None."""
    from scipy.stats import norm
    rng = np.random.default_rng(SEED_V028) if rng is None else rng
    x, y, cat = np.asarray(x, float), np.asarray(y, float), np.asarray(cat)
    n = len(x)
    theta = float(rho_w(x, y, cat))
    if not np.isfinite(theta):
        return None
    idx = _resample_idx(cat, B, rng)
    boots = rho_w(x[idx], y[idx], cat)
    boots = boots[np.isfinite(boots)]
    if len(boots) < 100:
        return None
    prop = float(np.mean(boots < theta))
    prop = min(max(prop, 1.0 / (len(boots) + 1)), 1.0 - 1.0 / (len(boots) + 1))
    z0 = norm.ppf(prop)
    jack = np.empty(n)
    for i in range(n):
        keep = np.ones(n, bool)
        keep[i] = False
        jack[i] = float(rho_w(x[keep], y[keep], cat[keep]))
    jbar = np.nanmean(jack)
    den = 6.0 * (np.nansum((jbar - jack) ** 2) ** 1.5)
    a = float(np.nansum((jbar - jack) ** 3) / den) if den != 0 else 0.0
    zlo, zhi = norm.ppf(alpha / 2), norm.ppf(1 - alpha / 2)

    def adj(z):
        return norm.cdf(z0 + (z0 + z) / (1 - a * (z0 + z)))
    return float(np.percentile(boots, 100 * adj(zlo))), float(np.percentile(boots, 100 * adj(zhi)))


def reading_v028(x, y, cat, B=10000, rng=None):
    """S-v028: v0.28's bands on the raw |rho_w| (CONFIRMED below 0.50, PARTIAL 0.50 to 0.74, FALSIFIED at 0.74 or above);
    UNDETERMINED if n < 12 or the BCa interval (mapped to |rho|) spans all three bands."""
    x, y, cat = np.asarray(x, float), np.asarray(y, float), np.asarray(cat)
    n = len(x)
    if n < MIN_N_V028:
        return {"status": "UNDETERMINED", "reason": f"n < {MIN_N_V028}", "n": n}
    rho = float(rho_w(x, y, cat))
    a = abs(rho)
    point = "CONFIRMED" if a < V028_CONFIRMED_BELOW else ("PARTIAL" if a < V028_FALSIFIED_FROM else "FALSIFIED")
    ci = bca_rho_w(x, y, cat, B, rng)
    out = {"status": point, "point_verdict": point, "n": n, "rho_w": rho, "abs_rho": a, "bca_ci_95": None}
    if ci is not None:
        lo, hi = ci
        amin, amax = (0.0, max(abs(lo), abs(hi))) if lo <= 0 <= hi else (min(abs(lo), abs(hi)), max(abs(lo), abs(hi)))
        out["bca_ci_95"] = [float(lo), float(hi)]
        out["abs_interval"] = [float(amin), float(amax)]
        if amin < V028_CONFIRMED_BELOW and amax >= V028_FALSIFIED_FROM:
            out["status"] = "UNDETERMINED"
            out["reason"] = "BCa interval spans all three bands"
    return out


def reading_v029(x, y, cat, draws=10000, rng=None):
    """S-v029: the v0.29-type cell: |rho_w| < 0.20 and permutation p >= 0.05 (printed, never a verdict)."""
    rng = np.random.default_rng(SEED_V028 + 1) if rng is None else rng
    rho, p = permutation_p(x, y, cat, draws, rng)
    return {"rho_w": rho, "p": p, "cell": "CONFIRMED" if (abs(rho) < V029_RHO_BELOW and p >= V029_P_FROM) else "NOT CONFIRMED"}
