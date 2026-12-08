"""AIAS v1.33 (proposed), code written after the lock: H24_Lean_CrossQuestion's folds (R_X), as section 4.1 of
`prereg/PRE_REGISTRATION_v1_33.md` (locked, tag v1.33-prereg-r1) specifies them. Written after the lock (section 7).

Fold f (f = 1, 2, 3) holds the f-th question of each channel (score_v1_33.fold_of: q1/q4, q2/q5, q3/q6; EA-1/CC-1 ...).
The "in" part is the answers to the fold's two questions at t4 and t5, the "out" part the answers to the other four.
In each part and channel TONE is fitted on that part's comparisons with both waves pooled into one win matrix
(each answer id is prefixed with its wave, so two waves' answers are never merged); a unit is rated there iff it has
at least 2 (in) or 4 (out) contributing answers of the channel and lies in the largest connected component (v1.21's
cat_values). U_f = units rated in both channels in both parts, in categories with at least 4 such units; the leans
are built within U_f with U's weights (score_v1_33.lean_table); rho_f = rho_w(L_in, L_out); a fold enters if rho_f
meets the floors (20 units, 3 categories); R_X = the mean of rho_f over the entering folds; one-sided p from one
within-category permutation of L_out per draw in every entering fold (folds in order, categories in sorted order,
one generator), 10,000 draws, seed 133002; hits are draws with mean >= R_X - 1e-12; p = (hits + 1) / (N + 1).
"""
from __future__ import annotations

import math
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, List, Sequence

import numpy as np

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import score_v1_33 as M  # noqa: E402

FOLDS = (1, 2, 3)
PARTS = ("in", "out")
N_DRAWS = 10_000


def part_rows(rows_by_wave: Dict[str, List[dict]], afr_by_wave: Dict[str, Dict[str, str]],
              ach_by_wave: Dict[str, Dict[str, str]], cmap, fold: int, part: str,
              waves: Sequence[str] = ("t4", "t5")):
    """(rows, answer -> channel) of one part of one fold, both waves pooled, answer ids prefixed with the wave."""
    if part not in PARTS or fold not in FOLDS:
        raise ValueError((fold, part))
    rows, ach = [], {}
    for wn in waves:
        afr, chm = afr_by_wave[wn], ach_by_wave[wn]
        for r in rows_by_wave[wn]:
            f = M.fold_of(cmap, r["category"], afr[r["answer_id"]])
            if (f == fold) != (part == "in"):
                continue
            rr = dict(r)
            rr["answer_id"] = f"{wn}|{r['answer_id']}"
            rows.append(rr)
            ach[rr["answer_id"]] = chm[r["answer_id"]]
    return rows, ach


def part_values(rows_by_wave, afr_by_wave, ach_by_wave, cmap, fold: int, part: str, role: str = "J1",
                prior: float = M.PRIOR, weighting: str = "pairs", nv: bool = False):
    """Per (category, channel, brand): v1.21's TONE on the part's comparisons, rated at the part's floor."""
    rows, ach = part_rows(rows_by_wave, afr_by_wave, ach_by_wave, cmap, fold, part)
    floor = M.FOLD_FLOOR_IN if part == "in" else M.FOLD_FLOOR_OUT
    if not rows:
        return {}
    return M.channel_values(M.channel_comps(rows, ach, role, weighting, nv), floor=floor, prior=prior)


def restrict(U, keep=None):
    """Units of U that `keep` admits (sensitivities S-COI, SD, S-NO19, S-LOCO), categories re-checked (>= 4)."""
    if keep is None:
        return list(U)
    U2 = [k for k in U if keep(k)]
    m = M.keep_categories([c for c, _ in U2])
    return [k for k, ok in zip(U2, m) if ok]


def fold_stats(rows_by_wave, afr_by_wave, ach_by_wave, cmap, fold: int, w_q: float, w_c: float,
               role: str = "J1", prior: float = M.PRIOR, weighting: str = "pairs", nv: bool = False,
               keep=None) -> dict:
    v_in = part_values(rows_by_wave, afr_by_wave, ach_by_wave, cmap, fold, "in", role, prior, weighting, nv)
    v_out = part_values(rows_by_wave, afr_by_wave, ach_by_wave, cmap, fold, "out", role, prior, weighting, nv)
    U = restrict(M.analysis_set({"in": v_in, "out": v_out}, ["in", "out"]), keep)
    g = [c for c, _ in U]
    out = {"fold": fold, "n": len(U), "units_per_category": dict(sorted(Counter(g).items())),
           "determinable": M.determinable(g), "units": U}
    if len(U) >= 3:
        L_in = M.lean_table(v_in, U, w_q=w_q, w_c=w_c)
        L_out = M.lean_table(v_out, U, w_q=w_q, w_c=w_c)
        rho = M.rho_w(L_in, L_out, g)
    else:
        L_in = L_out = np.zeros(0)
        rho = math.nan
    out.update({"rho": rho, "enters": bool(out["determinable"] and math.isfinite(rho)),
                "_L_in": L_in, "_L_out": L_out, "_g": g})
    return out


def r_x(rows_by_wave, afr_by_wave, ach_by_wave, cmap, w_q: float, w_c: float, n_draws: int = N_DRAWS,
        seed: int = M.SEEDS["R_X_perm"], role: str = "J1", prior: float = M.PRIOR, weighting: str = "pairs",
        nv: bool = False, keep=None) -> dict:
    """R_X, its permutation p and H24_Lean_CrossQuestion's verdict (score_v1_33.crossq_verdict)."""
    folds = [fold_stats(rows_by_wave, afr_by_wave, ach_by_wave, cmap, f, w_q, w_c, role, prior, weighting, nv, keep)
             for f in FOLDS]
    ent = [fs for fs in folds if fs["enters"]]
    R = float(np.mean([fs["rho"] for fs in ent])) if ent else math.nan
    p = math.nan
    if len(ent) >= 2:
        rng = np.random.default_rng(seed)
        idx = []
        for fs in ent:
            g = np.asarray(fs["_g"])
            idx.append([np.where(g == c)[0] for c in sorted(set(fs["_g"]))])
        hits = 0
        for _ in range(n_draws):
            vals = []
            for fs, ii in zip(ent, idx):
                y = np.asarray(fs["_L_out"], float).copy()
                for cat_idx in ii:
                    y[cat_idx] = y[cat_idx][rng.permutation(len(cat_idx))]
                vals.append(M.rho_w(fs["_L_in"], y, fs["_g"]))
            hits += float(np.mean(vals)) >= R - 1e-12
        p = (hits + 1) / (n_draws + 1)
    verdict = M.crossq_verdict(R, p, len(ent))
    return {"R_X": R, "p": p, "n_draws": n_draws, "seed": seed, "folds_entering": [fs["fold"] for fs in ent],
            "verdict": verdict,
            "folds": [{k: v for k, v in fs.items() if not k.startswith("_") and k != "units"} for fs in folds]}
