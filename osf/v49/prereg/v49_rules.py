"""v0.49 DRAFT r1: the discriminant-family statistics and verdict rule (section 6 and 7.2).

Pure functions, numpy and scipy only, no file or network access. The scorer
(not yet written) imports these; the simulation (simulate_v49_rules.py) and the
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
