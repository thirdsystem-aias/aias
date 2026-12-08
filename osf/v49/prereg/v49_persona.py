"""v0.49 persona family (section 7.4 and 7.5): statistics, permutation nulls and verdict rules.

Pure functions, numpy only, no file or network access. The scorer imports these; the persona simulation
(simulate_v49_persona.py) and the tests use the same code, so the rule that is simulated is the rule that is scored.

Data layout, one block per category (airlines: 10 units, banks: 25 units):
    named[u, m, j, r, c]  bool   unit u named in the answer of model m, probe j (6 generic probes of the category),
                                 run r (5), condition c
    rank[u, m, j, r, c]   float  order of first mention among the category's current units named in that answer
                                 (1 = first); nan where the unit is not named
Condition order (COND): P0, Q0, Q1, Q2, Q3, Q4. A baseline is P0 (index 0) or Q0 (index 1); the persona cells are
Q1 to Q4 (indices 2 to 5).

Floors are in FLOORS (section 7.4 / 8); they were set by simulate_v49_persona.py (record: persona_floors_v0_49.json).
"""
import warnings

import numpy as np

warnings.filterwarnings("ignore", message="Mean of empty slice")

COND = ["P0", "Q0", "Q1", "Q2", "Q3", "Q4"]
BASE_IDX = {"P0": 0, "Q0": 1}
PERSONA_IDX = [2, 3, 4, 5]
N_ANSWERS = 30          # 6 probes x 5 runs per unit, model and condition
MIN_RANK_ANSWERS = 3    # R_c(b, m) is defined when at least 3 of the 30 answers name b
ALPHA = 0.05
ORDER = {"CONFIRMED": 3, "MARGINAL": 2, "FALSIFIED": 1}


def _floors():
    import json
    from pathlib import Path
    p = Path(__file__).resolve().parent / "persona_floors_v0_49.json"
    if p.is_file():
        d = json.loads(p.read_text(encoding="utf-8"))
        return {"P": d["floor_P"], "R": d["floor_R"], "L": d["floor_L"]}
    return None


FLOORS = _floors()


def logit_rate(k, n=N_ANSWERS):
    return np.log((k + 0.5) / (n + 1 - (k + 0.5)))


def select(arr, base):
    """The five conditions [baseline, Q1..Q4] of a block, last axis of length 5."""
    idx = [BASE_IDX[base]] + PERSONA_IDX
    return arr[..., idx]


def cell_arrays(named5, rank5):
    """named5, rank5: [..., J, R, 5] after select(). Returns k [.., 5], rsum [.., 5] over (J, R)."""
    k = named5.sum(axis=(-3, -2)).astype(float)
    r0 = np.where(named5, np.nan_to_num(rank5, nan=0.0), 0.0)
    rsum = r0.sum(axis=(-3, -2))
    return k, rsum


def as_stat(k, n=N_ANSWERS):
    """Absolute shift AS(u, m) = mean over personas of |P_q - P_B|; k [..., 5] counts out of n."""
    p = k / n
    return np.abs(p[..., 1:] - p[..., :1]).mean(axis=-1)


def as_logit_stat(k, n=N_ANSWERS):
    lg = logit_rate(k, n)
    return np.abs(lg[..., 1:] - lg[..., :1]).mean(axis=-1)


def rs_stat(k, rsum):
    """Rank shift RS(u, m): mean over personas where R_q and R_B are both defined of |R_q - R_B|; nan if none."""
    with np.errstate(invalid="ignore", divide="ignore"):
        rmean = np.where(k >= MIN_RANK_ANSWERS, rsum / np.where(k > 0, k, 1.0), np.nan)
    d = np.abs(rmean[..., 1:] - rmean[..., :1])
    cnt = np.sum(~np.isnan(d), axis=-1)
    with np.errstate(invalid="ignore"):
        out = np.where(cnt > 0, np.nansum(d, axis=-1) / np.where(cnt > 0, cnt, 1), np.nan)
    return out


def evaluable(named_all):
    """E: units named in at least one answer of the persona block (all six conditions). named_all [U,M,J,R,6]."""
    return named_all.any(axis=(1, 2, 3, 4))


def perm_indices(shape_mjr, draws, rng):
    """Condition-label permutations within each (model, probe, run) stratum: [D, M, J, R, 5]."""
    return np.argsort(rng.random((draws,) + tuple(shape_mjr) + (5,)), axis=-1)


def _perm_apply(arr, perms):
    """arr [U,M,J,R,5], perms [D,M,J,R,5] -> [D,U,M,J,R,5]."""
    return np.take_along_axis(arr[None], perms[:, None], axis=-1)


class Block:
    """One category's persona data and its observed and null statistics against one baseline."""

    def __init__(self, named, rank, base):
        self.base = base
        self.n5 = select(np.asarray(named, dtype=bool), base)
        self.r5 = select(np.asarray(rank, dtype=float), base)
        self.U, self.M, self.J, self.R, _ = self.n5.shape
        k, rsum = cell_arrays(self.n5, self.r5)
        self.k, self.rsum = k, rsum
        self.AS = as_stat(k)
        self.ASL = as_logit_stat(k)
        self.RS = rs_stat(k, rsum)

    def null_draws(self, perms):
        """Statistics of each permuted dataset: AS, ASL, RS, each [D, U, M]."""
        n_p = _perm_apply(self.n5, perms)
        r0 = np.where(self.n5, np.nan_to_num(self.r5, nan=0.0), 0.0)
        r_p = _perm_apply(r0, perms)
        k = n_p.sum(axis=(-3, -2)).astype(float)
        rsum = r_p.sum(axis=(-3, -2))
        return as_stat(k), as_logit_stat(k), rs_stat(k, rsum)


def persona_stats(blocks_named, blocks_rank, base, draws, rng, chunk=500):
    """The persona-family statistics against one baseline, over both categories pooled.

    blocks_named / blocks_rank: lists of per-category arrays [U_c, M, J, R, 6].
    Returns a dict with E (bool per unit, categories concatenated), observed XS / XSL / XR per unit,
    T_P, T_R, T_L and their permutation p-values (p = (hits + 1) / (draws + 1)), and the null draws of XS, XSL, XR
    needed by the tier tests are not stored (tier tests use the observed excess and a tier-label permutation)."""
    blocks = [Block(n, r, base) for n, r in zip(blocks_named, blocks_rank)]
    E = np.concatenate([evaluable(np.asarray(n, dtype=bool)) for n in blocks_named])
    obs_AS = np.concatenate([b.AS for b in blocks])      # [U, M]
    obs_ASL = np.concatenate([b.ASL for b in blocks])
    obs_RS = np.concatenate([b.RS for b in blocks])
    sums = {"AS": 0.0, "ASL": 0.0}
    sums_rs, cnt_rs = 0.0, 0.0
    # pass 1: null means; pass 2 would need the draws again, so store the per-draw arrays (chunked) in memory
    nd_AS, nd_ASL, nd_RS = [], [], []
    done = 0
    while done < draws:
        d = min(chunk, draws - done)
        parts = [b.null_draws(perm_indices((b.M, b.J, b.R), d, rng)) for b in blocks]
        nd_AS.append(np.concatenate([p[0] for p in parts], axis=1))
        nd_ASL.append(np.concatenate([p[1] for p in parts], axis=1))
        nd_RS.append(np.concatenate([p[2] for p in parts], axis=1))
        done += d
    nd_AS, nd_ASL, nd_RS = (np.concatenate(x, axis=0) for x in (nd_AS, nd_ASL, nd_RS))   # [D, U, M]
    mu_AS, mu_ASL = nd_AS.mean(axis=0), nd_ASL.mean(axis=0)
    with np.errstate(all="ignore"):
        mu_RS = np.nanmean(nd_RS, axis=0)
    XS = (obs_AS - mu_AS).mean(axis=1)                  # [U]
    XSL = (obs_ASL - mu_ASL).mean(axis=1)
    ex_R = obs_RS - mu_RS                               # [U, M], nan where undefined in the observed data
    defined = ~np.isnan(ex_R)
    unit_has = defined.any(axis=1)
    with np.errstate(all="ignore"):
        XR = np.where(unit_has, np.nansum(np.where(defined, ex_R, 0.0), axis=1) / np.maximum(defined.sum(axis=1), 1), np.nan)
    Ee = E
    T_P = float(XS[Ee].mean()) if Ee.any() else float("nan")
    T_L = float(XSL[Ee].mean()) if Ee.any() else float("nan")
    use_R = unit_has
    T_R = float(XR[use_R].mean()) if use_R.any() else float("nan")
    # null distribution of the same statistics
    Td_P = ((nd_AS - mu_AS)[:, Ee, :].mean(axis=2)).mean(axis=1) if Ee.any() else np.full(len(nd_AS), np.nan)
    Td_L = ((nd_ASL - mu_ASL)[:, Ee, :].mean(axis=2)).mean(axis=1) if Ee.any() else np.full(len(nd_AS), np.nan)
    if use_R.any():
        exd = np.where(defined[None], nd_RS - mu_RS[None], np.nan)          # [D, U, M]
        with np.errstate(all="ignore"):
            per_unit = np.nanmean(exd[:, use_R, :], axis=2)                 # [D, Ur]
            Td_R = np.nanmean(per_unit, axis=1)
    else:
        Td_R = np.full(len(nd_AS), np.nan)
    D = len(nd_AS)

    def pval(T, Td):
        if np.isnan(T):
            return float("nan")
        return float((np.sum(Td >= T) + 1) / (D + 1))
    return {"base": base, "E": E, "n_E": int(E.sum()), "XS": XS, "XSL": XSL, "XR": XR, "unit_has_R": unit_has,
            "n_RS_pairs": int(defined.sum()), "T_P": T_P, "T_L": T_L, "T_R": T_R,
            "p_P": pval(T_P, Td_P), "p_L": pval(T_L, Td_L), "p_R": pval(T_R, Td_R), "draws": D}


def tier_contrast(x, use, is_leader, cat, rng, draws):
    """D = mean(x over challengers in `use`) - mean(x over leaders in `use`). Null: tier labels permuted within
    category keeping the category's number of leaders, among all units of the category; one-sided p."""
    x, use, is_leader, cat = (np.asarray(a) for a in (x, use, is_leader, cat))

    def stat(lead):
        ch, ld = use & ~lead, use & lead
        if ch.sum() == 0 or ld.sum() == 0:
            return float("nan")
        return float(x[ch].mean() - x[ld].mean())
    obs = stat(is_leader)
    if np.isnan(obs):
        return {"D": obs, "p": float("nan"), "n_leaders": int((use & is_leader).sum()), "n_challengers": int((use & ~is_leader).sum())}
    hits = 0
    cats = np.unique(cat)
    for _ in range(draws):
        lead = np.zeros(len(x), dtype=bool)
        for c in cats:
            idx = np.flatnonzero(cat == c)
            k = int(is_leader[idx].sum())
            lead[rng.choice(idx, size=k, replace=False)] = True
        s = stat(lead)
        if not np.isnan(s) and s >= obs:
            hits += 1
    return {"D": obs, "p": (hits + 1) / (draws + 1), "n_leaders": int((use & is_leader).sum()),
            "n_challengers": int((use & ~is_leader).sum())}


# ---------------------------------------------------------------------------------------------- verdict rules
def verdict_persona(p, T, floor, n_defined, g1_ok=True, min_n=10):
    """H49_Persona_P (n_defined = units in E), H49_Persona_R (unit-model pairs with a defined RS). Section 7.4."""
    if not g1_ok or n_defined < min_n or np.isnan(T):
        return "UNDETERMINED"
    if p < ALPHA:
        return "CONFIRMED" if T >= floor else "MARGINAL"
    return "FALSIFIED"


def verdict_tier(D, p, floor, gate_verdict, n_leaders, n_challengers):
    """H49_Tier_P, H49_Tier_R, H49_Tier_P_logit. UNDETERMINED if its persona gate is FALSIFIED or UNDETERMINED or E holds
    fewer than 5 leaders or 10 challengers. CONFIRMED iff D >= floor and p < 0.05; FALSIFIED iff D <= 0; else MARGINAL."""
    if gate_verdict in ("FALSIFIED", "UNDETERMINED") or n_leaders < 5 or n_challengers < 10 or np.isnan(D):
        return "UNDETERMINED"
    if D >= floor and p < ALPHA:
        return "CONFIRMED"
    if D <= 0:
        return "FALSIFIED"
    return "MARGINAL"


def less_favourable(a, b):
    """The less favourable of two verdicts (CONFIRMED > MARGINAL > FALSIFIED); UNDETERMINED if either is."""
    if "UNDETERMINED" in (a, b):
        return "UNDETERMINED"
    return a if ORDER[a] <= ORDER[b] else b


def family_moves(vp, vr):
    """'Persona moves the scores': CONFIRMED iff both CONFIRMED; FALSIFIED iff both FALSIFIED;
    UNDETERMINED iff either is UNDETERMINED and neither is CONFIRMED; MARGINAL otherwise."""
    if vp == "CONFIRMED" and vr == "CONFIRMED":
        return "CONFIRMED"
    if vp == "FALSIFIED" and vr == "FALSIFIED":
        return "FALSIFIED"
    if "UNDETERMINED" in (vp, vr) and "CONFIRMED" not in (vp, vr):
        return "UNDETERMINED"
    return "MARGINAL"


def holm(pvals):
    """Holm-adjusted p values (printed beside the persona family for #64); returns a list in input order."""
    p = np.asarray(pvals, dtype=float)
    order = np.argsort(p)
    m = len(p)
    adj = np.empty(m)
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (m - rank) * p[i])
        adj[i] = min(1.0, run)
    return adj.tolist()
