"""AIAS v1.33 (proposed), DRAFT r0 STUB: Sentiment Paper B #24, tone types (two-channel co-mention tone).

Status: DRAFT r0 stub for the pre-registration `osf/methodology/v1_33/prereg/PRE_REGISTRATION_v1_33_DRAFT_r0.md`.
Not locked. It holds the rules the draft fixes (channel map, per-channel TONE through v1.21's own functions,
the 9-decimal tie step, the lean, the verdict rules, the structure criteria, the typology matrix and the study
verdict) so they can be tested on synthetic data. It has no `--run`: loading v1.21's real outputs, the nulls at
10,000 draws, R_X's folds, sensitivities, descriptives, parity gates and the exactly-once guard are kit items
before the lock (pre-registration section 14.1). It reads no real judgement, TONE or Presence value.

v1.21's scorer (tag v1.21-prereg-r1) is imported unchanged, and through it v1.16's fit_bt (blob-checked) and
v1.10's correlation machinery; nothing is forked.
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
from collections import defaultdict
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]                     # osf/methodology/v1_33/scripts -> repository root
V133 = "osf/methodology/v1_33"
for p in (ROOT / "scripts", ROOT / "osf/methodology/v1_21/scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
import score_v1_10 as V    # noqa: E402  v1.10's locked correlation machinery (pinned below)

PHASE_ID = "v1.33"
STATUS = "DRAFT r0 stub (not locked)"
CHANNEL_MAP_FILE = ROOT / V133 / "prereg/channel_map_v1_33.json"
V110_SHA256 = "651cb8c240e914e2a82f9b31aa5e46eb5d9d61dbb7a8b4d7072b91d2997975a5"   # as v1.21's CODE_PINS
V121_SCORER_SHA256 = "2792f429952f5db78475bb1b8079ca397bd4e8381daee7ebbd3151fe4394c3e4"  # LOCK_MANIFEST_v1_21

CHANNELS = ("Q", "C")
FLOOR_CHANNEL = 3                          # section 2, choice 5
FLOOR_SENS = (2, 6)                        # S_floor
FOLD_FLOOR_IN, FOLD_FLOOR_OUT = 2, 4       # section 4.1, R_X
PRIOR = 1.0                                # v1.21 section 3.2
TIE_DECIMALS = 9                           # section 2, ranking rule for ties
MIN_UNITS_PER_GROUP, MIN_UNITS_POOLED, MIN_GROUPS = 4, 20, 3   # v1.11 section 5 floors, as v1.21 section 6
LEAN_CONF, LEAN_FALS = 0.20, 0.10          # v1.19 section 7.2 bands (D9)
LEVEL_GUARD = 0.30                         # section 3.3
SEP_CONF, SEP_FALS = 0.30, 0.50            # v1.21's separability bands
ALPHA, ALPHA_INHERIT = 0.05, 0.01
SIL_MIN, ARI_LINE = 0.25, 0.30             # v1.19 section 7.3 / v0.36
K_MAX, GAP_REFS = 8, 500
MQ7_LEAN_FLAG = 0.10
SEEDS = {"R_T_perm": 133001, "R_T_shuffle": 133011, "R_X_perm": 133002, "sil_full": 133003,
         "sil_resid": 133004, "ari": 133005, "gap": 133006, "boot": 133020, "precision": 133300}

VERDICTS = ("CONFIRMED", "MARGINAL", "FALSIFIED", "UNDETERMINED")
CELLS = ("LAYERED", "BORROWED", "AUTONOMOUS", "PRESENCE-DEPENDENT", "RESIDUAL-ONLY", "UNSTRUCTURED")


class Halt(RuntimeError):
    pass


def sha256_file(p) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check_pins() -> Dict[str, str]:
    """PG0 (part): the imported v1.10 and v1.21 scorers match their pinned SHA-256."""
    got = {"scripts/score_v1_10.py": sha256_file(ROOT / "scripts/score_v1_10.py"),
           "osf/methodology/v1_21/scripts/score_v1_21.py": sha256_file(ROOT / "osf/methodology/v1_21/scripts/score_v1_21.py")}
    want = {"scripts/score_v1_10.py": V110_SHA256, "osf/methodology/v1_21/scripts/score_v1_21.py": V121_SCORER_SHA256}
    bad = [k for k in want if got[k] != want[k]]
    if bad:
        raise Halt(f"PG0: pinned file differs: {bad}")
    return got


# --------------------------------------------------------------------------------------
# Channel map (section 2)
# --------------------------------------------------------------------------------------
def load_channel_map(path: Path = CHANNEL_MAP_FILE) -> Dict[str, Dict[str, str]]:
    rec = json.loads(Path(path).read_text(encoding="utf-8"))
    m = rec["map"]
    for s, frames in m.items():
        vals = list(frames.values())
        if sorted(vals) != ["C", "C", "C", "Q", "Q", "Q"]:
            raise Halt(f"MC_Channel: {s} does not have 3 Q and 3 C questions")
    return m


def channel_of(cmap: Dict[str, Dict[str, str]], category: str, frame: str) -> str:
    """The channel of one answer, from its category and question id. An id outside the map halts (VOID)."""
    try:
        return cmap[category][frame]
    except KeyError as e:
        raise Halt(f"MC_Channel: frame {frame!r} of {category!r} is not in the channel map") from e


def fold_of(cmap: Dict[str, Dict[str, str]], category: str, frame: str) -> int:
    """Fold f (1, 2, 3) of a question: its position within its channel, in the map's sorted order of
    positions (q1/q4 -> 1, q2/q5 -> 2, q3/q6 -> 3; EA-1/CC-1 -> 1 ...)."""
    ch = channel_of(cmap, category, frame)
    same = sorted(f for f, c in cmap[category].items() if c == ch)
    return same.index(frame) + 1


# --------------------------------------------------------------------------------------
# Ranks, ties and the lean (section 2)
# --------------------------------------------------------------------------------------
def round9(x) -> np.ndarray:
    return np.round(np.asarray(x, float), TIE_DECIMALS)


def centred_ranks(values: Sequence[float], groups: Sequence[str]) -> np.ndarray:
    """Within-category average ranks centred on each category's mean rank, after the 9-decimal step,
    through v1.10's own within_ranks (imported unchanged)."""
    return np.asarray(V.within_ranks(round9(values), np.asarray([str(g) for g in groups])), float)


def leans(tone_q: Sequence[float], tone_c: Sequence[float], groups: Sequence[str]) -> np.ndarray:
    """L = r^C - r^Q, ranks within category over the units given (the analysis set)."""
    return centred_ranks(tone_c, groups) - centred_ranks(tone_q, groups)


def keep_categories(groups: Sequence[str], min_units: int = MIN_UNITS_PER_GROUP) -> np.ndarray:
    g = np.asarray([str(x) for x in groups])
    cats, counts = np.unique(g, return_counts=True)
    ok = {c for c, n in zip(cats, counts) if n >= min_units}
    return np.asarray([x in ok for x in g], bool)


def determinable(groups: Sequence[str]) -> bool:
    g = [str(x) for x in groups]
    return len(g) >= MIN_UNITS_POOLED and len(set(g)) >= MIN_GROUPS


def rho_w(x, y, groups) -> float:
    """v1.10's pooled_within_rho on the 9-decimal-rounded inputs."""
    return float(V.pooled_within_rho(round9(x), round9(y), np.asarray([str(g) for g in groups])))

# --------------------------------------------------------------------------------------
# Per-channel TONE through v1.21's own functions (section 2)
# --------------------------------------------------------------------------------------
def _v121():
    """v1.21's locked scorer, imported unchanged (lazy: importing it loads v1.16's fit_bt from its tag)."""
    import score_v1_21 as T   # noqa: E402
    return T


def channel_comps(rows: List[dict], answer_channel: Dict[str, str], role: str = "J1",
                  weighting: str = "pairs", nv: bool = False) -> Dict[Tuple[str, str], object]:
    """{(category, channel): v1.21 Comps} from v1.21-format rows of ONE wave. answer_channel maps
    answer_id -> 'Q' or 'C' (built from the unit table's frame through the channel map)."""
    T = _v121()
    by = defaultdict(list)
    for r in rows:
        ch = answer_channel.get(r["answer_id"])
        if ch not in CHANNELS:
            raise Halt(f"MC_Channel: answer {r['answer_id']} has no channel")
        by[(r["category"], ch)].append(r)
    return {k: T.Comps(v, role, weighting, nv) for k, v in sorted(by.items())}


def channel_values(comps: Dict[Tuple[str, str], object], floor: int = FLOOR_CHANNEL, prior: float = PRIOR,
                   u_by_key: Optional[Dict[Tuple[str, str], np.ndarray]] = None) -> Dict[Tuple[str, str, str], dict]:
    """{(category, channel, brand): {value, rated, n_contrib, ...}} with v1.21's cat_values('TONE')."""
    T = _v121()
    out = {}
    for (cat, ch), c in comps.items():
        u = None if u_by_key is None else u_by_key[(cat, ch)]
        for b, v in T.cat_values(c, "TONE", floor, prior, u).items():
            out[(cat, ch, b)] = v
    return out


def analysis_set(vals_by_wave: Dict[str, Dict[Tuple[str, str, str], dict]], waves: Sequence[str]) -> List[Tuple[str, str]]:
    """U: units rated in both channels at every listed wave, in categories with >= 4 such units."""
    cands = None
    for w in waves:
        vals = vals_by_wave[w]
        ok = {(cat, b) for (cat, ch, b), v in vals.items()
              if v["rated"] and all(vals.get((cat, c2, b), {}).get("rated") for c2 in CHANNELS)}
        cands = ok if cands is None else cands & ok
    ks = sorted(cands or [])
    m = keep_categories([k[0] for k in ks])
    return [k for k, keep in zip(ks, m) if keep]


def lean_table(vals: Dict[Tuple[str, str, str], dict], U: Sequence[Tuple[str, str]], raw: bool = False) -> np.ndarray:
    tq = [vals[(c, "Q", b)]["value"] for c, b in U]
    tc = [vals[(c, "C", b)]["value"] for c, b in U]
    if raw:                                            # S-RAWLEAN
        return round9(tc) - round9(tq)
    return leans(tq, tc, [c for c, _ in U])


def r_t(vals4, vals5, U, raw: bool = False) -> Dict[str, float]:
    """R_T, rho_Q and rho_C over U (section 4.1)."""
    g = [c for c, _ in U]
    out = {"n": len(U), "n_categories": len(set(g)), "determinable": determinable(g)}
    if len(U) < 3:
        out.update(R_T=math.nan, rho_Q=math.nan, rho_C=math.nan)
        return out
    out["R_T"] = rho_w(lean_table(vals4, U, raw), lean_table(vals5, U, raw), g)
    for ch in CHANNELS:
        out[f"rho_{ch}"] = rho_w([vals4[(c, ch, b)]["value"] for c, b in U],
                                 [vals5[(c, ch, b)]["value"] for c, b in U], g)
    return out


def perm_p_lean(L4: np.ndarray, L5: np.ndarray, groups: Sequence[str], obs: float, seed: int, n_draws: int) -> float:
    """One-sided within-category permutation p for R_T: L_t5 permuted within category."""
    rng = np.random.default_rng(seed)
    g = np.asarray([str(x) for x in groups])
    idx = [np.where(g == c)[0] for c in dict.fromkeys(g.tolist())]
    hits = 0
    for _ in range(n_draws):
        y = L5.copy()
        for ii in idx:
            y[ii] = y[ii][rng.permutation(len(ii))]
        hits += rho_w(L4, y, g) >= obs - 1e-12
    return (hits + 1) / (n_draws + 1)


def shuffle_p_lean(comps4, comps5, U, obs: float, seed: int, n_draws: int, floor: int = FLOOR_CHANNEL,
                   raw: bool = False) -> Tuple[float, float]:
    """Within-answer shuffle null (v1.21 H4's, per channel): every answer's valid unit scores shuffled among
    the brands it names at both waves (v1.21's Comps.shuffled_u), TONE refitted in every channel, U kept
    (ratings don't change under the shuffle), leans and R_T recomputed. Returns (p, mean shuffled R_T)."""
    rng = np.random.default_rng(seed)
    g = [c for c, _ in U]
    hits, vals = 0, []
    for _ in range(n_draws):
        sh = {}
        for side, C in (("t4", comps4), ("t5", comps5)):
            u = {k: c.shuffled_u(rng) for k, c in C.items()}
            sh[side] = channel_values(C, floor, PRIOR, u)
        r = rho_w(lean_table(sh["t4"], U, raw), lean_table(sh["t5"], U, raw), g)
        vals.append(r)
        hits += r >= obs - 1e-12
    return (hits + 1) / (n_draws + 1), float(np.nanmean(vals)) if vals else math.nan

# --------------------------------------------------------------------------------------
# Verdict rules (section 4.2)
# --------------------------------------------------------------------------------------
def _finite(*xs) -> bool:
    return all(x is not None and isinstance(x, (int, float)) and math.isfinite(x) for x in xs)


def lean_replication_verdict(R: float, p_perm: float, p_shuffle: float, rho_q: float, rho_c: float,
                             floors_met: bool) -> str:
    """H24_Lean_Replication (and H24_Lean_J2): UNDETERMINED below the floors or under the level guard
    (rho_Q or rho_C < 0.30); else CONFIRMED iff R >= 0.20 AND p_perm < .05 AND p_shuffle < .05;
    FALSIFIED iff R < 0.10 OR p_perm >= .05 OR p_shuffle >= .05; MARGINAL otherwise."""
    if not floors_met or not _finite(R, p_perm, p_shuffle, rho_q, rho_c):
        return "UNDETERMINED"
    if rho_q < LEVEL_GUARD or rho_c < LEVEL_GUARD:
        return "UNDETERMINED"
    if R >= LEAN_CONF and p_perm < ALPHA and p_shuffle < ALPHA:
        return "CONFIRMED"
    if R < LEAN_FALS or p_perm >= ALPHA or p_shuffle >= ALPHA:
        return "FALSIFIED"
    return "MARGINAL"


def crossq_verdict(R_X: float, p: float, n_folds_entering: int) -> str:
    """H24_Lean_CrossQuestion, v1.19 section 7.2's rule; UNDETERMINED with fewer than 2 folds entering."""
    if n_folds_entering < 2 or not _finite(R_X, p):
        return "UNDETERMINED"
    if R_X >= LEAN_CONF and p < ALPHA:
        return "CONFIRMED"
    if R_X < LEAN_FALS or p >= ALPHA:
        return "FALSIFIED"
    return "MARGINAL"


def sep_verdict(abs_rho: float, floors_met: bool) -> str:
    """H24_Lean_Presence: v1.21's bands on |rho_w| (<= 0.30 CONFIRMED, >= 0.50 FALSIFIED), unrounded."""
    if not floors_met or not _finite(abs_rho):
        return "UNDETERMINED"
    if abs_rho <= SEP_CONF:
        return "CONFIRMED"
    if abs_rho >= SEP_FALS:
        return "FALSIFIED"
    return "MARGINAL"


# --------------------------------------------------------------------------------------
# Structure (section 4.3): Ward, gap statistic, silhouette, ARI, criteria and the matrix
# --------------------------------------------------------------------------------------
def ward_labels(X: np.ndarray, k: int) -> np.ndarray:
    from scipy.cluster.hierarchy import fcluster, linkage
    X = np.asarray(X, float)
    if k <= 1 or len(X) < 2:
        return np.ones(len(X), int)
    return fcluster(linkage(X, method="ward", metric="euclidean"), t=k, criterion="maxclust").astype(int)


def _log_wk(X: np.ndarray, labels: np.ndarray) -> float:
    w = 0.0
    for lab in np.unique(labels):
        P = X[labels == lab]
        if len(P) > 1:
            w += float(((P - P.mean(0)) ** 2).sum())     # = sum of pairwise squared distances / (2 n_r)
    return math.log(w) if w > 0 else -math.inf


def pc_scores(X: np.ndarray) -> np.ndarray:
    """Principal-component scores of the pooled profile (centred, SVD). Euclidean distances, Ward and the
    silhouette are unchanged by the rotation; only the gap references and the silhouette null use it."""
    X = np.asarray(X, float)
    Xc = X - X.mean(0)
    _, _, vt = np.linalg.svd(Xc, full_matrices=False)
    return Xc @ vt.T


def gap_k(X: np.ndarray, seed: int, k_max: int = K_MAX, refs: int = GAP_REFS, pc: bool = True) -> Tuple[int, List[float]]:
    """Tibshirani's gap statistic with Ward clustering; uniform references over the bounding box of the
    principal-component scores (Tibshirani, Walther and Hastie's second reference method; section 4.3;
    pc=False gives v1.19's box over the raw coordinates, sensitivity S-V119NULL); the smallest k with
    gap(k) >= gap(k+1) - s(k+1) (1-SE rule)."""
    X = pc_scores(X) if pc else np.asarray(X, float)
    n = len(X)
    k_max = max(1, min(k_max, n - 1))
    rng = np.random.default_rng(seed)
    lo, hi = X.min(0), X.max(0)
    gaps, sds = [], []
    for k in range(1, k_max + 1):
        lw = _log_wk(X, ward_labels(X, k))
        ref = []
        for _ in range(refs):
            R = rng.uniform(lo, hi, size=X.shape)
            ref.append(_log_wk(R, ward_labels(R, k)))
        ref = np.asarray(ref)
        gaps.append(float(ref.mean() - lw))
        sds.append(float(ref.std() * math.sqrt(1 + 1 / refs)))
    for k in range(1, k_max):
        if gaps[k - 1] >= gaps[k] - sds[k]:
            return k, gaps
    return k_max, gaps


def silhouette(X: np.ndarray, labels: np.ndarray) -> float:
    X, labels = np.asarray(X, float), np.asarray(labels)
    labs = np.unique(labels)
    if len(labs) < 2:
        return math.nan
    D = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(-1))
    s = np.zeros(len(X))
    for i in range(len(X)):
        own = labels == labels[i]
        if own.sum() <= 1:
            s[i] = 0.0
            continue
        a = D[i, own].sum() / (own.sum() - 1)
        b = min(D[i, labels == lab].mean() for lab in labs if lab != labels[i])
        s[i] = (b - a) / max(a, b) if max(a, b) > 0 else 0.0
    return float(s.mean())


def ari(a: Sequence, b: Sequence) -> float:
    """Adjusted Rand index (Hubert and Arabie)."""
    a, b = np.asarray([str(x) for x in a]), np.asarray([str(x) for x in b])
    ua, ia = np.unique(a, return_inverse=True)
    ub, ib = np.unique(b, return_inverse=True)
    M = np.zeros((len(ua), len(ub)))
    np.add.at(M, (ia, ib), 1)
    c2 = lambda x: x * (x - 1) / 2.0  # noqa: E731
    sij, sa, sb, n = c2(M).sum(), c2(M.sum(1)).sum(), c2(M.sum(0)).sum(), c2(len(a))
    exp = sa * sb / n if n else 0.0
    mx = (sa + sb) / 2.0
    return float((sij - exp) / (mx - exp)) if mx != exp else 0.0


def structure_flags(k: int, sil: float, sil_null95: float, ari_obs: float, ari_p: float,
                    k_res: int, sil_res: float, sil_res_null95: float) -> Dict[str, bool]:
    """A, I and R of section 4.3 (v1.19 section 7.3's criteria)."""
    A = bool(k >= 2 and _finite(sil, sil_null95) and sil >= SIL_MIN and sil > sil_null95 and ari_obs < ARI_LINE)
    I = bool(_finite(ari_obs, ari_p) and ari_obs >= ARI_LINE and ari_p < ALPHA_INHERIT)
    R = bool(k_res >= 2 and _finite(sil_res, sil_res_null95) and sil_res >= SIL_MIN and sil_res > sil_res_null95)
    return {"A": A, "I": I, "R": R}


def typology_cell(primary: str, I: bool, A: bool, R: bool, structure_determinable: bool = True) -> str:
    """Section 4.3's exhaustive matrix (v1.19's, unchanged), gated by H24_Lean_Replication."""
    if primary in ("FALSIFIED", "UNDETERMINED"):
        return "NO TYPOLOGY"
    if primary not in ("CONFIRMED", "MARGINAL"):
        raise ValueError(primary)
    if not structure_determinable:
        return "UNDETERMINED (structure)"
    if I and A:
        raise Halt("I and A cannot both hold (ARI >= 0.30 against ARI < 0.30)")
    if I:
        cell = "LAYERED" if R else "BORROWED"
    elif A:
        cell = "AUTONOMOUS" if R else "PRESENCE-DEPENDENT"
    else:
        cell = "RESIDUAL-ONLY" if R else "UNSTRUCTURED"
    return cell + (", provisional" if primary == "MARGINAL" else "")


def tiers_placeholder(P: Sequence[float], groups: Sequence[str]) -> np.ndarray:
    """v0.23's per-brand rule within category (>= q75 Dominant, >= q50 Established, >= q25 Emerging, else
    Absent) with numpy's default quantiles. PLACEHOLDER: the pre-registration imports v1.19's own tier
    function (scorer note B8), pinned before the lock (OPEN, section 14.1 item 5)."""
    P, g = round9(P), np.asarray([str(x) for x in groups])
    out = np.empty(len(P), dtype=object)
    for c in dict.fromkeys(g.tolist()):
        ii = np.where(g == c)[0]
        q25, q50, q75 = np.quantile(P[ii], [0.25, 0.50, 0.75])
        out[ii] = ["Dominant" if x >= q75 else "Established" if x >= q50 else "Emerging" if x >= q25 else "Absent"
                   for x in P[ii]]
    return out


def zscore_within(values: Sequence[float], groups: Sequence[str]) -> np.ndarray:
    v, g = round9(values), np.asarray([str(x) for x in groups])
    out = np.zeros(len(v))
    for c in dict.fromkeys(g.tolist()):
        ii = np.where(g == c)[0]
        sd = v[ii].std()
        out[ii] = (v[ii] - v[ii].mean()) / sd if sd > 0 else 0.0
    return out


def _permute_within(X: np.ndarray, idx: List[np.ndarray], rng) -> np.ndarray:
    Y = X.copy()
    for j in range(X.shape[1]):                      # each coordinate permuted within category
        for ii in idx:
            Y[ii, j] = Y[ii, j][rng.permutation(len(ii))]
    return Y


def _cluster(X: np.ndarray, gap_seed: int, refs: int, pc: bool = True) -> Tuple[int, np.ndarray, float]:
    k, _ = gap_k(X, gap_seed, refs=refs, pc=pc)
    lab = ward_labels(X, k)
    return k, lab, (silhouette(X, lab) if k >= 2 else math.nan)


def _sil_null95(X: np.ndarray, k: int, idx, seed: int, n_draws: int, kind: str = "gaussian") -> float:
    """95th percentile of the silhouette at the observed k under the no-types null (section 4.3).
    'gaussian' (primary): n draws from one normal cloud with the profile's pooled covariance, so a single
    correlated continuous dimension isn't read as types and discrete types along any axis can show.
    'permute' (sensitivity S-V119NULL): v1.19's null, each coordinate permuted within category."""
    if k < 2:
        return math.nan
    X = np.asarray(X, float)
    rng = np.random.default_rng(seed)
    if kind == "gaussian":
        mu, cov = X.mean(0), np.cov(X, rowvar=False)
        draws = (rng.multivariate_normal(mu, cov, size=len(X)) for _ in range(n_draws))
    elif kind == "permute":
        draws = (_permute_within(X, idx, rng) for _ in range(n_draws))
    else:
        raise ValueError(kind)
    vals = [silhouette(Y, ward_labels(Y, k)) for Y in draws]
    return float(np.nanpercentile(vals, 95))


def structure_arm(vals5: Dict[Tuple[str, str, str], dict], P: Dict[Tuple[str, str], float],
                  n_null: int = 10_000, refs: int = GAP_REFS, tier_fn=tiers_placeholder,
                  v119_null: bool = False) -> dict:
    """Section 4.3 on t5: units rated in both channels with P (categories >= 4); profile = within-category
    z-scores of (TONE^Q, TONE^C); gap/Ward/silhouette; ARI with the Presence tiers; residual arm."""
    ks = sorted({(c, b) for (c, ch, b), v in vals5.items() if v["rated"]
                 and all(vals5.get((c, x, b), {}).get("rated") for x in CHANNELS) and (c, b) in P
                 and P[(c, b)] is not None and math.isfinite(P[(c, b)])})
    m = keep_categories([k[0] for k in ks])
    ks = [k for k, keep in zip(ks, m) if keep]
    g = [c for c, _ in ks]
    out = {"n": len(ks), "determinable": determinable(g)}
    if not out["determinable"]:
        return out
    gi = np.asarray(g)
    idx = [np.where(gi == c)[0] for c in dict.fromkeys(g)]
    X = np.column_stack([zscore_within([vals5[(c, ch, b)]["value"] for c, b in ks], g) for ch in CHANNELS])
    kind, pc = ("permute", False) if v119_null else ("gaussian", True)
    k, lab, sil = _cluster(X, SEEDS["gap"], refs, pc)
    tiers = tier_fn([P[x] for x in ks], g)
    a_obs = ari(lab, tiers)
    rng = np.random.default_rng(SEEDS["ari"])
    hits = 0
    for _ in range(n_null):
        t = tiers.copy()
        for ii in idx:
            t[ii] = t[ii][rng.permutation(len(ii))]
        hits += ari(lab, t) >= a_obs - 1e-12
    a_p = (hits + 1) / (n_null + 1)
    s95 = _sil_null95(X, k, idx, SEEDS["sil_full"], n_null, kind)
    Pv = round9([P[x] for x in ks])
    Xr = np.empty_like(X)
    for ii in idx:                                    # OLS on P within category, per coordinate
        A = np.column_stack([np.ones(len(ii)), Pv[ii]])
        for j in range(X.shape[1]):
            beta, *_ = np.linalg.lstsq(A, X[ii, j], rcond=None)
            Xr[ii, j] = X[ii, j] - A @ beta
    k_r, lab_r, sil_r = _cluster(Xr, SEEDS["gap"], refs, pc)
    s95_r = _sil_null95(Xr, k_r, idx, SEEDS["sil_resid"], n_null, kind)
    flags = structure_flags(k, sil, s95, a_obs, a_p, k_r, sil_r, s95_r)
    out.update({"k": k, "silhouette": sil, "silhouette_null95": s95, "ari_tiers": a_obs, "ari_p": a_p,
                "k_residual": k_r, "silhouette_residual": sil_r, "silhouette_residual_null95": s95_r,
                "flags": flags, "n_null": n_null, "gap_refs": refs, "null": kind, "pc_reference": pc})
    return out


# --------------------------------------------------------------------------------------
# Study verdict (section 4.4)
# --------------------------------------------------------------------------------------
def study_verdict(v121_gate: str, pablo_decision_to_run: bool, inputs_ok: bool, mc_channel_ok: bool,
                  parity_ok: bool, primary: Optional[str]) -> Tuple[str, str]:
    """Returns (verdict, reason). Case order as section 4.4."""
    if v121_gate != "PASS" and not pablo_decision_to_run:
        return "NOT RUN", f"v1.21 gate is {v121_gate} and no decision to run is recorded"
    if not inputs_ok or not mc_channel_ok:
        return "VOID", "a pinned input is missing or differs, or MC_Channel failed"
    if not parity_ok:
        return "VOID", "a parity gate failed"
    if primary not in VERDICTS:
        raise ValueError(primary)
    return primary, "H24_Lean_Replication"


if __name__ == "__main__":
    print(f"{PHASE_ID} {STATUS}: no --run at r0; see the pre-registration, section 14.1.")
