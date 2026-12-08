"""AIAS v1.33: the run script, written after the lock as a new file (pre-registration
`osf/methodology/v1_33/prereg/PRE_REGISTRATION_v1_33.md`, tag v1.33-prereg-r1; section 7, "Code written after the
lock", and section 14.1 item 5). The frozen scorer `score_v1_33.py` is imported unchanged; `--run` refuses unless its
SHA-256 equals the lock manifest's. The post-lock modules are `io_v1_33.py` (loader of v1.21's outputs, run
condition, PG0, PG1, PG2, PG4, PG5, added-window merge, exactly-once guard) and `crossq_v1_33.py` (R_X's folds).

Modes (run from the repository root):
    python3 osf/methodology/v1_33/scripts/run_v1_33.py --fixture <name>|all [--check]
        v1.21's synthetic fixtures through the real loading path (v1.21's unit-outcome reader; each answer's channel
        from the question in its answer id); --check compares with dryrun/expected_v1_33.json (tolerance 1e-9).
    python3 osf/methodology/v1_33/scripts/run_v1_33.py --run [--decision-entry N]
        [--added-units F --added-outcomes F --added-pins F]
        The study, exactly once (section 7). Refuses unless the tags v1.33-prereg-r1 and v1.33-kit-complete are on
        origin, the scorer's SHA-256 equals the manifest's, v1.21's gate record reads PASS (or Pablo's decision is
        recorded in DEVIATIONS), and neither outputs/SCORED_ONCE_v1_33.json nor the verdict file exists.

READINGS (where the locked text leaves a choice to the code; each is reported in the verdict file):
  R1 S-RAWLEAN and S_prior refit the two nulls with the same draw order as the scorer's label_null_p and
     shuffle_null_p (one generator; per draw t4 then t5, categories sorted); with lambda = 1 and ranks they are the
     scorer's functions themselves (unit test: the local loop equals the scorer's).
  R2 S-TIE replaces the 9-decimal step by the identity, so v1.10's own 12-decimal rounding is the only one.
  R3 S-RAWSTRUCT replaces the within-category z-scores of section 4.3 by the 9-decimal-rounded TONE coordinates.
  R4 S-CAP5: v1.11's cap_windows on the F-block rows of t5's unit table; a t5 row (stored or added) enters only if
     its unit_id is kept, so added windows, which are not in t5's unit table, leave S-CAP5 at t5.
  R5 The tone and Presence map: "above" is strictly above the category median of the units mapped; at or below is
     "below". Units: rated in whole-wave TONE at t5 (v1.21's measure, floor 6) with P_t5_S0.
  R6 MC_Cap is computed over the F-block windows of t4's unit table (judged = kept by v1.15's cap), per channel,
     for all units and for the units of U; the flag uses the shares over U.
  R7 The v1.32 60-window judge-run check is reported only when v1.32's pinned record carries it (choice 7); this
     code reads no v1.32 file beyond the pinned added-window tables.
"""
from __future__ import annotations

import argparse
import contextlib
import csv
import io
import json
import math
import subprocess
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence, Tuple

import numpy as np

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import score_v1_33 as M  # noqa: E402  frozen at the lock
import io_v1_33 as IO  # noqa: E402
import crossq_v1_33 as X  # noqa: E402

WAVES = ("t4", "t5")
N_DRAWS = 10_000
TOL = 1e-9
Halt = M.Halt
EXPECTED = M.ROOT / M.V133 / "dryrun/expected_v1_33.json"
FIX_DIR = M.ROOT / "osf/methodology/v1_21/tests/fixtures"
FIXTURES = ("confirmed", "falsified", "judge_noise", "marginal", "retest_fail", "two_cats")
FIXTURE_DRAWS = {"label": 199, "shuffle": 199, "structure_nulls": 199, "gap_refs": 50}
Q_OF = {"q1": "Q", "q2": "Q", "q3": "Q", "q4": "C", "q5": "C", "q6": "C"}
V45_CODED_T5 = "osf/v45/sensitivity/out/coded_t5"
V45_TAG = "v0.45-scored"
V115_UNITS = ("e50a8d1", "osf/methodology/v1_15/prereg/units_v1_15.csv")
CAP_ORACLE_EXPECTED = {"f_block_windows": 1644, "kept": 1547, "kept_not_judged": 0, "judged_not_kept": 0}
CAP_ORACLE_COLS = ("set", "wave", "brand", "unit_id", "model", "judged")


def _v121():
    return M._v121()


def _v111():
    sys.path.insert(0, str(M.ROOT / "scripts"))
    import score_v1_11 as S11  # noqa: E402  pinned in v1.21's CODE_PINS (PG0)
    return S11


def finite(*xs) -> bool:
    return M._finite(*xs)


# ======================================================================================
# Variant switches (S-TIE, S-RAWSTRUCT, SU)
# ======================================================================================
@contextlib.contextmanager
def patched(tie12: bool = False, rawstruct: bool = False, uncentred: bool = False):
    """Temporarily swaps the scorer's module-level helpers for a sensitivity; restored on exit."""
    saved = (M.round9, M.zscore_within)
    with contextlib.ExitStack() as st:
        try:
            if tie12:
                M.round9 = lambda x: np.asarray(x, float)                         # READING R2
            if rawstruct:
                M.zscore_within = lambda values, groups: M.round9(values)          # READING R3
            if uncentred:
                st.enter_context(M.V.uncentred())                                  # v1.21 section 10, SU
            yield
        finally:
            M.round9, M.zscore_within = saved


def restrict(U, keep=None):
    return X.restrict(U, keep)


# ======================================================================================
# Nulls with a prior other than 1 or on the fitted scale (READING R1)
# ======================================================================================
def _vals_banks(B, U, u_by_cat=None, lab_by_cat=None, prior: float = M.PRIOR):
    out = {}
    for c in sorted({c for c, _ in U}):
        for ch in M.CHANNELS:
            th = B[c].theta(ch, None if u_by_cat is None else u_by_cat[c],
                            None if lab_by_cat is None else lab_by_cat[c], prior)
            for b, v in th.items():
                out[(c, ch, b)] = {"value": v, "rated": True}
    return out


def null_p(kind: str, B4, B5, U, obs: float, seed: int, n: int, disattenuate: bool = True, raw: bool = False,
           prior: float = M.PRIOR, force_local: bool = False) -> Tuple[float, float]:
    if not raw and prior == M.PRIOR and not force_local:
        f = M.label_null_p if kind == "label" else M.shuffle_null_p
        return f(B4, B5, U, obs, seed, n, disattenuate)
    rng = np.random.default_rng(seed)
    cats = sorted({c for c, _ in U})
    hits, vals = 0, []
    for _ in range(n):
        if kind == "label":
            l4 = {c: B4[c].lab[rng.permutation(len(B4[c].lab))] for c in cats}
            l5 = {c: B5[c].lab[rng.permutation(len(B5[c].lab))] for c in cats}
            v4, v5 = _vals_banks(B4, U, lab_by_cat=l4, prior=prior), _vals_banks(B5, U, lab_by_cat=l5, prior=prior)
        else:
            u4 = {c: B4[c].C.shuffled_u(rng) for c in cats}
            u5 = {c: B5[c].C.shuffled_u(rng) for c in cats}
            v4, v5 = _vals_banks(B4, U, u_by_cat=u4, prior=prior), _vals_banks(B5, U, u_by_cat=u5, prior=prior)
        r = M.r_t(v4, v5, U, raw=raw, disattenuate=disattenuate)["R_T"]
        vals.append(r)
        hits += finite(r) and r >= obs - 1e-12
    return (hits + 1) / (n + 1), float(np.nanmean(vals)) if vals else math.nan


# ======================================================================================
# H24_Lean_Replication / H24_Lean_J2 (sections 2, 4.1, 4.2, 4.5)
# ======================================================================================
def lean_stats(rows, ach, role: str = "J1", n_label: int = N_DRAWS, n_shuffle: int = N_DRAWS,
               n_perm: int = N_DRAWS, floor: int = M.FLOOR_CHANNEL, prior: float = M.PRIOR,
               weighting: str = "pairs", nv: bool = False, keep=None, disattenuate: bool = True,
               raw: bool = False) -> dict:
    comps = {w: M.channel_comps(rows[w], ach[w], role, weighting, nv) for w in WAVES}
    vals = {w: M.channel_values(comps[w], floor, prior) for w in WAVES}
    U = restrict(M.analysis_set(vals, list(WAVES)), keep)
    st = M.r_t(vals["t4"], vals["t5"], U, raw=raw, disattenuate=disattenuate)
    g = [c for c, _ in U]
    res = {"role": role, **st, "units_per_category": dict(sorted(Counter(g).items())),
           "p_label": math.nan, "p_shuffle": math.nan, "p_perm_reported": math.nan,
           "label_null_mean_R_T": math.nan, "MQ7_lean_mean_shuffled_R_T": math.nan,
           "settings": {"floor": floor, "prior": prior, "weighting": weighting, "nv": nv,
                        "weighted_lean": disattenuate, "raw": raw}}
    if len(U) >= 3 and finite(st["R_T"]):
        B = {w: M.banks(rows[w], ach[w], role, weighting, nv) for w in WAVES}
        if n_label:
            res["p_label"], res["label_null_mean_R_T"] = null_p("label", B["t4"], B["t5"], U, st["R_T"],
                                                               M.SEEDS["R_T_label"], n_label, disattenuate, raw, prior)
        if n_shuffle:
            res["p_shuffle"], res["MQ7_lean_mean_shuffled_R_T"] = null_p(
                "shuffle", B["t4"], B["t5"], U, st["R_T"], M.SEEDS["R_T_shuffle"], n_shuffle, disattenuate, raw, prior)
        if n_perm:
            L4 = M.lean_table(vals["t4"], U, raw, st["w_Q"], st["w_C"])
            L5 = M.lean_table(vals["t5"], U, raw, st["w_Q"], st["w_C"])
            res["p_perm_reported"] = M.perm_p_lean(L4, L5, g, st["R_T"], M.SEEDS["R_T_perm_reported"], n_perm)
    v = M.lean_replication_verdict(st["R_T"], res["p_label"], res["p_shuffle"], st["rho_Q"], st["rho_C"],
                                   st["determinable"])
    beyond = bool(finite(res["p_label"], res["p_shuffle"]) and res["p_label"] < M.ALPHA
                  and res["p_shuffle"] < M.ALPHA)
    res.update({"verdict": v, "beyond_chance": beyond,
                "marginal_reason": M.marginal_reason(st["R_T"], res["p_label"], res["p_shuffle"])
                if v == "MARGINAL" else None,
                "MQ7_lean_flag": bool(finite(res["MQ7_lean_mean_shuffled_R_T"])
                                      and res["MQ7_lean_mean_shuffled_R_T"] >= M.MQ7_LEAN_FLAG),
                "_vals": vals, "_U": U, "_comps": comps})
    return res


def both_rated(vals, P=None, keep=None) -> List[Tuple[str, str]]:
    ks = sorted({(c, b) for (c, ch, b), v in vals.items() if v["rated"]
                 and all(vals.get((c, x, b), {}).get("rated") for x in M.CHANNELS)
                 and (P is None or (P.get((c, b)) is not None and math.isfinite(P[(c, b)])))})
    return restrict(ks, keep) if keep else restrict(ks, lambda k: True)


def lean_presence(vals5, P5, w_q, w_c, primary_word, beyond, keep=None) -> dict:
    """H24_Lean_Presence: rho_w(L_t5, P_t5_S0) over the units rated in both channels at t5 that have P (categories
    with at least 4), the lean built within that set with U's weights; v1.21's bands with the noise guard."""
    ks = both_rated(vals5, P5, keep)
    g = [c for c, _ in ks]
    floors = M.determinable(g)
    rho = math.nan
    if len(ks) >= 3:
        rho = M.rho_w(M.lean_table(vals5, ks, w_q=w_q, w_c=w_c), [P5[k] for k in ks], g)
    a = abs(rho) if finite(rho) else math.nan
    return {"n": len(ks), "rho": rho, "abs_rho": a, "determinable": floors,
            "verdict": M.sep_verdict(a, floors, primary_word, beyond)}


def _profile(vals5, ks):
    g = [c for c, _ in ks]
    return np.column_stack([M.zscore_within([vals5[(c, ch, b)]["value"] for c, b in ks], g) for ch in M.CHANNELS]), g


def structure(vals5, P5, primary_word, beyond, n_null: int = N_DRAWS, refs: int = M.GAP_REFS,
              machineries: Sequence[str] = M.MACHINERIES, keep=None, curves: bool = False) -> dict:
    """H24_Structure (section 4.3) in each machinery (pc_gauss primary, v119 = S-V119NULL, pc_perm = S-PCPERM),
    each with its cell; with curves=True also the gap curves, the primary's types and v1.19's tiers."""
    P = {k: v for k, v in P5.items() if keep is None or keep(k)}
    out = {}
    for mach in machineries:
        sa = M.structure_arm(vals5, P, n_null=n_null, refs=refs, machinery=mach)
        f = sa.get("flags", {"I": False, "A": False, "R": False})
        sa["cell"] = M.typology_cell(primary_word, f["I"], f["A"], f["R"], sa["determinable"], beyond)
        out[mach] = sa
    if not curves:
        return out
    ks = both_rated(vals5, P)
    desc = {"types": {}, "type_profiles": {}, "tiers": {}, "gap_curves": {}}
    if len(ks) and out.get("pc_gauss", {}).get("determinable"):
        Xp, g = _profile(vals5, ks)
        for name, pc in (("pc_reference", True), ("v119_raw_box", False)):
            k_, gaps = M.gap_k(Xp, M.SEEDS["gap"], refs=refs, pc=pc)
            desc["gap_curves"][name] = {"k": k_, "gap": gaps}
        k = out["pc_gauss"]["k"]
        if k >= 2:
            lab = M.ward_labels(Xp, k)
            desc["types"] = {f"{c}|{b}": int(t) for (c, b), t in zip(ks, lab)}
            for t in sorted(set(lab.tolist())):
                ii = np.where(lab == t)[0]
                desc["type_profiles"][str(t)] = {
                    "size": int(len(ii)), "mean_z_Q": float(Xp[ii, 0].mean()), "mean_z_C": float(Xp[ii, 1].mean()),
                    "units_per_category": dict(sorted(Counter(g[i] for i in ii).items()))}
        desc["tiers"] = {f"{c}|{b}": str(t) for (c, b), t in zip(ks, M.tiers_v119([P[x] for x in ks], g))}
    out["_desc"] = desc
    return out


# ======================================================================================
# Descriptive yardsticks: S-SPLIT and the bootstrap (sections 2 and 7)
# ======================================================================================
def split_halves(rows5: List[dict], ach5: Dict[str, str], seed: int = M.SEEDS["split"]) -> Dict[str, str]:
    """S-SPLIT's halves (exact at r2): strata (category, answering model, channel) in sorted order; within a
    stratum the answer ids sorted, then shuffled once with rng.permutation(n) from one generator
    default_rng(133030) used across all strata in that order; the first half, rounded up, is half A."""
    rng = np.random.default_rng(seed)
    strata = defaultdict(set)
    for r in rows5:
        strata[(r["category"], r["model"], ach5[r["answer_id"]])].add(r["answer_id"])
    half = {}
    for key in sorted(strata):
        ans = sorted(strata[key])
        perm = [ans[i] for i in rng.permutation(len(ans))]
        cut = (len(ans) + 1) // 2
        for i, a in enumerate(perm):
            half[a] = "A" if i < cut else "B"
    return half


def s_split(rows5, ach5, w_q, w_c, role: str = "J1") -> dict:
    half = split_halves(rows5, ach5)
    vals = {}
    for h in ("A", "B"):
        rows = [r for r in rows5 if half[r["answer_id"]] == h]
        vals[h] = M.channel_values(M.channel_comps(rows, ach5, role), floor=2) if rows else {}
    U = M.analysis_set(vals, ["A", "B"])
    g = [c for c, _ in U]
    rho = (M.rho_w(M.lean_table(vals["A"], U, w_q=w_q, w_c=w_c), M.lean_table(vals["B"], U, w_q=w_q, w_c=w_c), g)
           if len(U) >= 3 else math.nan)
    sb = 2 * rho / (1 + rho) if finite(rho) and rho != -1 else math.nan
    return {"n": len(U), "n_categories": len(set(g)), "rho_half": rho, "rho_spearman_brown": sb,
            "determinable": M.determinable(g), "seed": M.SEEDS["split"],
            "answers": dict(Counter(half.values())), "role": "descriptive"}


def bootstrap_rt(vals4, vals5, U, n: int = N_DRAWS, seed: int = M.SEEDS["boot"]) -> dict:
    """Section 2 (exact at r2): categories of U in sorted order each draw as many units as they hold, with
    replacement (rng.integers(0, n_c, n_c) on the category's units in sorted brand order); TONE as fitted; rho_Q,
    rho_C, weights, ranks, leans and R_T recomputed; undefined R_T dropped and counted; numpy's linear 2.5th and
    97.5th percentiles (reported, never in a verdict)."""
    rng = np.random.default_rng(seed)
    by = defaultdict(list)
    for c, b in U:
        by[c].append((c, b))
    cats = sorted(by)
    for c in cats:
        by[c].sort(key=lambda k: k[1])
    vals, dropped = [], 0
    for _ in range(n):
        keys = []
        for c in cats:
            units = by[c]
            keys.extend(units[i] for i in rng.integers(0, len(units), len(units)))
        r = M.r_t(vals4, vals5, keys)["R_T"]
        if finite(r):
            vals.append(r)
        else:
            dropped += 1
    lo, hi = (float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))) if vals else (math.nan, math.nan)
    return {"n": n, "seed": seed, "dropped_undefined": dropped, "ci95": [lo, hi]}


# ======================================================================================
# PG1b, MC_JudgeFail per channel, MQ9 per channel, MC_Cap, MC_Added (sections 4.5 and 8)
# ======================================================================================
def pg1b(rows_by_wave, ach_by_wave, role: str = "J1") -> dict:
    """Per category and wave: every answer has exactly one channel; Q's win matrix plus C's equals the whole-wave
    win matrix of PG1 entry by entry; each unit's contributing answers in the two channels add up to its
    whole-wave count. A failure halts (VOID)."""
    T = _v121()
    rec, ok = {}, True
    for wn in WAVES:
        by = defaultdict(list)
        for r in rows_by_wave[wn]:
            by[r["category"]].append(r)
        for cat, rows in sorted(by.items()):
            missing = sorted({r["answer_id"] for r in rows if ach_by_wave[wn].get(r["answer_id"]) not in M.CHANNELS})
            whole = T.Comps(rows, role)
            n = len(whole.brands)
            W = whole.win_matrix()
            S, NC = np.zeros((n, n)), np.zeros(n, int)
            for ch in M.CHANNELS:
                part = [r for r in rows if ach_by_wave[wn].get(r["answer_id"]) == ch]
                if not part:
                    continue
                c = T.Comps(part, role)
                Wc = c.win_matrix()
                ix = np.asarray([whole.idx[b] for b in c.brands], int)
                if len(ix):
                    S[np.ix_(ix, ix)] += Wc
                    NC[ix] += c.n_contrib
            w_ok = bool(np.array_equal(S, W))
            n_ok = bool(np.array_equal(NC, whole.n_contrib))
            good = not missing and w_ok and n_ok
            rec[f"{wn}|{cat}"] = {"answers_without_one_channel": missing, "win_matrices_add_up": w_ok,
                                  "contributing_answers_add_up": n_ok, "passes": good}
            ok &= good
    return {"per_wave_category": rec, "passes": bool(ok)}


def mc_judgefail_per_channel(rows_by_wave, ach_by_wave) -> dict:
    T = _v121()
    out = {}
    for ch in M.CHANNELS:
        waves = {wn: T.Wave(wn, [r for r in rows_by_wave[wn] if ach_by_wave[wn].get(r["answer_id"]) == ch])
                 for wn in WAVES}
        out[ch] = T.judge_fail_check(waves)
    return {"per_channel": out, "halt": sorted(f"{ch}: {k}" for ch, v in out.items() for k in v["halt"])}


def mq9_per_channel(comps_by_wave, floor: int = M.FLOOR_CHANNEL) -> dict:
    out = {}
    for wn, comps in comps_by_wave.items():
        for ch in M.CHANNELS:
            at, outside = 0, []
            for (cat, c2), c in comps.items():
                if c2 != ch:
                    continue
                mc = c.main_component()
                for b, i in c.idx.items():
                    if c.n_contrib[i] >= floor:
                        at += 1
                        if not mc[i]:
                            outside.append(f"{cat}|{b}")
            share = len(outside) / at if at else 0.0
            out[f"{wn}|{ch}"] = {"units_at_floor": at, "outside_main_component": len(outside), "units": outside,
                                 "share": share, "flag": share > 0.10}
    return out


def mc_cap(units_t4: Dict[str, dict], cmap, U) -> dict:
    """MC_Cap (READING R6): share of t4's F-block windows that v1.15's cap removed (judged = 0), per channel."""
    Uset = set(U)
    cnt = {scope: {ch: Counter() for ch in M.CHANNELS} for scope in ("all_units", "units_of_U")}
    for u in units_t4.values():
        if u.get("block") != "F" or u["frame"] not in cmap.get(u["category"], {}):
            continue
        ch = cmap[u["category"]][u["frame"]]
        kept = str(u.get("judged", "")).strip() in ("1", "True", "true")
        for scope in cnt:
            if scope == "units_of_U" and (u["category"], u["brand"]) not in Uset:
                continue
            cnt[scope][ch]["windows"] += 1
            cnt[scope][ch]["removed"] += 0 if kept else 1
    out = {}
    for scope, d in cnt.items():
        out[scope] = {ch: {"windows": int(v["windows"]), "removed": int(v["removed"]),
                           "share_removed": v["removed"] / v["windows"] if v["windows"] else math.nan}
                      for ch, v in d.items()}
    sq, sc = out["units_of_U"]["Q"]["share_removed"], out["units_of_U"]["C"]["share_removed"]
    out["flag_cap_unbalanced"] = bool(finite(sq, sc) and abs(sq - sc) > 0.05)
    return out


def mc_added(added: Optional[dict], reader: Callable[[str, str], bytes]) -> dict:
    """MC_Added: the added windows per wave and cell (v0.45's flips files, searched-off Phase B cells), how many a
    pinned record judged, how many stay UNJUDGED."""
    files = {"t4": "osf/v45/sensitivity/t4_SQ/flips_t4_SQ.json", "t5": "osf/v45/sensitivity/out/flips_t5_SQ.json"}
    out = {}
    for wn, rel in files.items():
        d = json.loads(reader(V45_TAG, rel).decode("utf-8"))
        cells = {k: int(v) for k, v in d["by_cell"].items() if k.startswith("B|") and k.endswith("|S0")}
        n = sum(cells.values())
        judged = len(added["rows"][wn]) if added else 0
        out[wn] = {"by_cell": cells, "added": n, "judged_in_pinned_record": judged,
                   "unjudged": max(n - judged, 0),
                   "source_sha256": IO.sha256_bytes(reader(V45_TAG, rel))}
        if added:   # per channel, brand and model: only a pinned record carries the added windows' frames
            c = Counter((added["answer_channel"][wn][r["answer_id"]], r["brand"], r["model"]) for r in added["rows"][wn])
            out[wn]["judged_by_channel_brand_model"] = {"|".join(k): v for k, v in sorted(c.items())}
    out["outside_map"] = added.get("outside_map", 0) if added else 0
    return out


# ======================================================================================
# S-CAP5 (section 7) and its oracle
# ======================================================================================
def cap5_keep(units_t5: Dict[str, dict]) -> set:
    S11 = _v111()
    if S11.K_CAP_PER_BRAND != 36 or S11.SEEDS["window_cap"] != 111001:
        raise Halt("S-CAP5: v1.11's cap constants differ from the locked text")
    F = [dict(u) for u in units_t5.values() if u.get("block") == "F"]
    return {u["unit_id"] for u in S11.cap_windows(F)}


def cap_oracle(units_csv: bytes) -> dict:
    """Section 7, S-CAP5's oracle: cap_windows on the F-block windows of v1.15's t4 unit table keeps exactly the
    windows the table marks judged. Reads the columns set, wave, brand, unit_id, model and judged only (and block
    to select the F block)."""
    S11 = _v111()
    csv.field_size_limit(10**9)
    F = []
    for r in csv.DictReader(io.StringIO(units_csv.decode("utf-8"))):
        if r["block"] != "F":
            continue
        F.append({c: r[c] for c in CAP_ORACLE_COLS})
    kept = {u["unit_id"] for u in S11.cap_windows([dict(u) for u in F])}
    judged = {u["unit_id"] for u in F if u["judged"].strip() in ("1", "True", "true")}
    rec = {"f_block_windows": len(F), "kept": len(kept), "kept_not_judged": len(kept - judged),
           "judged_not_kept": len(judged - kept)}
    rec["passes"] = rec == CAP_ORACLE_EXPECTED
    return rec


# ======================================================================================
# Descriptives (section 7, no verdicts)
# ======================================================================================
def _dist(v):
    v = np.asarray([x for x in v if x is not None and math.isfinite(x)], float)
    if not len(v):
        return None
    return {"n": int(len(v)), "mean": float(v.mean()), "sd": float(v.std()), "min": float(v.min()),
            "q25": float(np.percentile(v, 25)), "median": float(np.median(v)), "q75": float(np.percentile(v, 75)),
            "max": float(v.max())}


def per_channel_counts(rows_by_wave, ach_by_wave, afr_by_wave, comps_by_wave, vals_by_wave, n_added_by_wave,
                       role: str = "J1") -> dict:
    T = _v121()
    out = {}
    for wn in WAVES:
        rows = rows_by_wave[wn]
        added_ids = n_added_by_wave.get(wn, set())
        for ch in M.CHANNELS:
            rr = [r for r in rows if ach_by_wave[wn].get(r["answer_id"]) == ch]
            valid = [r for r in rr if r[role]["status"] == T.VALID and r[role]["refers"]]
            cs = {k: c for k, c in comps_by_wave[wn].items() if k[1] == ch}
            ncomp = sum(len(c.ra) for c in cs.values())
            ties = sum(float(np.sum(c.u[c.ra] == c.u[c.rb])) for c in cs.values() if len(c.ra))
            vals = {k: v for k, v in vals_by_wave[wn].items() if k[1] == ch}
            by_model = defaultdict(list)
            for r in valid:
                by_model[r["model"]].append(25.0 * (r[role]["valence"] + 2))
            q = Counter(afr_by_wave[wn][r["answer_id"]] for r in rr)
            out[f"{wn}|{ch}"] = {
                "answers": len({r["answer_id"] for r in rr}),
                "windows_stored": sum(1 for r in rr if r["unit_id"] not in added_ids),
                "windows_added_judged": sum(1 for r in rr if r["unit_id"] in added_ids),
                "windows_unjudged": sum(1 for r in rr if r[role]["status"] == T.UNJUDGED),
                "comparisons": ncomp, "tied_pair_share": ties / ncomp if ncomp else None,
                "rated_units": sum(1 for v in vals.values() if v["rated"]),
                "tone_by_category": {c: _dist([v["value"] for (c2, _, _), v in vals.items() if c2 == c and v["rated"]])
                                     for c in sorted({k[0] for k in vals})},
                "mean_u_by_model": {m: float(np.mean(v)) for m, v in sorted(by_model.items())},
                "question_share_of_windows": {f: n / len(rr) for f, n in sorted(q.items())} if rr else {}}
    return out


def per_category_rt(vals4, vals5, U, w_q, w_c) -> dict:
    out = {}
    for c in sorted({c for c, _ in U}):
        ks = [k for k in U if k[0] == c]
        g = [c] * len(ks)
        out[c] = (M.rho_w(M.lean_table(vals4, ks, w_q=w_q, w_c=w_c), M.lean_table(vals5, ks, w_q=w_q, w_c=w_c), g)
                  if len(ks) >= 3 else math.nan)
    return out


def cross_channel(vals) -> dict:
    out = {}
    for wn, v in vals.items():
        ks = both_rated(v)
        g = [c for c, _ in ks]
        out[wn] = {"n": len(ks), "rho": M.rho_w([v[(c, "Q", b)]["value"] for c, b in ks],
                                                [v[(c, "C", b)]["value"] for c, b in ks], g)
                   if len(ks) >= 3 else math.nan}
    return out


def tone_presence_map(tone5_whole: Dict[Tuple[str, str], dict], P5) -> dict:
    """READING R5: boxes by P and whole-wave TONE against the category medians of the units mapped."""
    ks = sorted(k for k, v in tone5_whole.items() if v["rated"] and P5.get(k) is not None and math.isfinite(P5[k]))
    out = {}
    for c in sorted({k[0] for k in ks}):
        kk = [k for k in ks if k[0] == c]
        pm = float(np.median([P5[k] for k in kk]))
        tm = float(np.median([tone5_whole[k]["value"] for k in kk]))
        box = Counter()
        for k in kk:
            hp, ht = P5[k] > pm, tone5_whole[k]["value"] > tm
            box[("warm" if ht else "cool") + " " + ("leaders" if hp else "niche")] += 1
        out[c] = {"n": len(kk), **{b: int(box.get(b, 0)) for b in ("warm leaders", "cool leaders", "warm niche",
                                                                    "cool niche")}}
    return out


def lean_by_tier(vals5, U, P5, w_q, w_c) -> dict:
    ks = [k for k in U if P5.get(k) is not None and math.isfinite(P5[k])]
    if len(ks) < 3:
        return {}
    g = [c for c, _ in ks]
    L = M.lean_table(vals5, ks, w_q=w_q, w_c=w_c)
    tiers = M.tiers_v119([P5[k] for k in ks], g)
    out = defaultdict(list)
    for t, l in zip(tiers, L):
        out[str(t)].append(float(l))
    return {t: {"n": len(v), "mean_lean": float(np.mean(v))} for t, v in sorted(out.items())}


def naming_counts(reader: Callable[[str, str], bytes], cmap, pinned_record: Optional[dict] = None) -> dict:
    """n_ch per (category, brand): t5 answers of channel ch (Phase B, search off, corrected matcher) naming the
    brand, from v0.45's coded tables at v0.45-scored, each checked against PG3's record."""
    files = {"v0.19": "v19", "v0.20": "v20", "v0.21": "v21", "v0.22": "v22", "v0.23": "v23"}
    rec_text = json.dumps(pinned_record) if pinned_record is not None else ""
    n = defaultdict(lambda: Counter())
    shas, unmapped = {}, Counter()
    for cat, stem in files.items():
        rel = f"{V45_CODED_T5}/{stem}_phase_b.csv"
        data = reader(V45_TAG, rel)
        h = IO.sha256_bytes(data)
        if pinned_record is not None and h not in rec_text:
            raise Halt(f"naming balance: {rel} is not the file PG3's record pins")
        shas[rel] = h
        for r in csv.DictReader(io.StringIO(data.decode("utf-8"))):
            if r["condition"] != "S0" or str(r["mentioned"]).strip() not in ("1", "True", "true"):
                continue
            ch = cmap.get(r["substrate"], {}).get(r["frame_id"])
            if ch is None:
                unmapped[r["substrate"]] += 1
                continue
            n[(r["substrate"], r["brand"])][ch] += 1
    return {"counts": {k: dict(v) for k, v in n.items()}, "sha256": shas, "unmapped": dict(unmapped)}


def naming_balance(counts: Dict[Tuple[str, str], dict], vals5, U, w_q, w_c) -> dict:
    ks = [k for k in U if sum(counts.get(k, {}).values()) > 0]
    if len(ks) < 3:
        return {"n": len(ks), "rho": math.nan}
    g = [c for c, _ in ks]
    d = [(counts[k].get("C", 0) - counts[k].get("Q", 0)) / (counts[k].get("C", 0) + counts[k].get("Q", 0))
         for k in ks]
    return {"n": len(ks), "rho": M.rho_w(d, M.lean_table(vals5, ks, w_q=w_q, w_c=w_c), g),
            "delta_n": {f"{c}|{b}": x for (c, b), x in zip(ks, d)}}


# ======================================================================================
# The verdict set of one variant (primary and every sensitivity)
# ======================================================================================
def verdict_set(rows, ach, afr, cmap, P5, draws: int, refs: int, role: str = "J1", keep=None,
                floor: int = M.FLOOR_CHANNEL, prior: float = M.PRIOR, weighting: str = "pairs", nv: bool = False,
                disattenuate: bool = True, raw: bool = False, n_perm: Optional[int] = None,
                with_rx: bool = True, machineries: Sequence[str] = ("pc_gauss",), curves: bool = False) -> dict:
    p = lean_stats(rows, ach, role, draws, draws, draws if n_perm is None else n_perm, floor, prior, weighting, nv,
                   keep, disattenuate, raw)
    v5 = p["_vals"]["t5"]
    rx = (X.r_x(rows, afr, ach, cmap, p["w_Q"], p["w_C"], n_draws=draws, role=role, prior=prior,
                weighting=weighting, nv=nv, keep=keep) if with_rx else None)
    lp = lean_presence(v5, P5, p["w_Q"], p["w_C"], p["verdict"], p["beyond_chance"], keep)
    st = structure(v5, P5, p["verdict"], p["beyond_chance"], draws, refs, machineries, keep, curves)
    return {"lean": p, "R_X": rx, "presence": lp, "structure": st}


def _public(vs: dict) -> dict:
    p = {k: v for k, v in vs["lean"].items() if not k.startswith("_")}
    st = {k: v for k, v in vs["structure"].items() if not k.startswith("_")}
    return {"H24_Lean_Replication": p, "H24_Lean_CrossQuestion": vs["R_X"], "H24_Lean_Presence": vs["presence"],
            "H24_Structure": st, "cell": st.get("pc_gauss", {}).get("cell")}


def sensitivities(ctx: dict, draws: int, refs: int) -> dict:
    """Section 7's sensitivities, each reported beside the verdicts; none changes one."""
    T = _v121()
    rows, ach, afr, cmap, P5 = ctx["rows"], ctx["ach"], ctx["afr"], ctx["cmap"], ctx["P5"]
    out = {}
    run = lambda **kw: _public(verdict_set(**{"rows": rows, "ach": ach, "afr": afr, "cmap": cmap, "P5": P5,  # noqa
                                              "draws": draws, "refs": refs, **kw}))
    L = ctx["loaded"]
    out["S-APOS"] = _public(verdict_set(L["rows"], L["answer_channel"], L["answer_frame"], cmap, ctx["P5_locked"],
                                        draws, refs))
    with patched(tie12=True):
        out["S-TIE"] = run()
    coi, den = set(T.COI), {T.DENON}
    out["S-COI"] = run(keep=lambda k: k not in coi)
    out["SD"] = run(keep=lambda k: k not in den)
    out["S-NO19"] = run(keep=lambda k: k[0] != "v0.19")
    out["S-PLAINLEAN"] = run(disattenuate=False)
    out["S-RAWLEAN"] = run(raw=True)
    out["S-PERM"] = {"p_perm_reported": ctx["primary"]["lean"]["p_perm_reported"],
                     "beside": "channel-label p of the primary"}
    for f in M.FLOOR_SENS:
        out[f"S_floor_{f}"] = run(floor=f)
    out["S_w"] = run(weighting="per_answer")
    for lam in (0.1, 10.0):
        out[f"S_prior_{lam:g}"] = run(prior=lam)
    out["TONE_NV"] = run(nv=True)
    with patched(uncentred=True):
        out["SU"] = run()
    keep5 = ctx["cap5_keep"]
    rows_c = {"t4": rows["t4"], "t5": [r for r in rows["t5"] if r["unit_id"] in keep5]}
    ach_c = {"t4": ach["t4"], "t5": {a: c for a, c in ach["t5"].items()
                                     if a in {r["answer_id"] for r in rows_c["t5"]}}}
    afr_c = {"t4": afr["t4"], "t5": {a: f for a, f in afr["t5"].items() if a in ach_c["t5"]}}
    out["S-CAP5"] = _public(verdict_set(rows_c, ach_c, afr_c, cmap, P5, draws, refs))
    out["S-CAP5"]["t5_windows_kept"] = len(rows_c["t5"])
    pr = ctx["primary"]["lean"]
    out["S-T4STRUCT"] = {k: v for k, v in structure(pr["_vals"]["t4"], ctx["P4"], pr["verdict"], pr["beyond_chance"],
                                                    draws, refs, ("pc_gauss",)).items() if not k.startswith("_")}
    with patched(rawstruct=True):
        out["S-RAWSTRUCT"] = {k: v for k, v in structure(pr["_vals"]["t5"], P5, pr["verdict"], pr["beyond_chance"],
                                                         draws, refs, ("pc_gauss",)).items() if not k.startswith("_")}
    out["S-V119NULL"] = {"cell": ctx["primary"]["structure"]["v119"]["cell"], "see": "H24_Structure.v119"}
    out["S-PCPERM"] = {"cell": ctx["primary"]["structure"]["pc_perm"]["cell"], "see": "H24_Structure.pc_perm"}
    loco = {}
    for c in sorted({c for c, _ in pr["_U"]}):
        r = run(keep=lambda k, c=c: k[0] != c)
        loco[c] = {"R_T": r["H24_Lean_Replication"]["R_T"], "rho_Q": r["H24_Lean_Replication"]["rho_Q"],
                   "rho_C": r["H24_Lean_Replication"]["rho_C"], "R_X": r["H24_Lean_CrossQuestion"]["R_X"],
                   "verdict": r["H24_Lean_Replication"]["verdict"], "cell": r["cell"]}
    rng = lambda key: [min((v[key] for v in loco.values() if finite(v[key])), default=math.nan),  # noqa: E731
                       max((v[key] for v in loco.values() if finite(v[key])), default=math.nan)]
    out["S-LOCO"] = {"per_category_left_out": loco, **{f"range_{k}": rng(k) for k in ("R_T", "rho_Q", "rho_C", "R_X")}}
    return out


# ======================================================================================
# Fixture mode: the oracle of dryrun/expected_v1_33.json
# ======================================================================================
def channel_of_fixture_answer(answer_id: str) -> str:
    return Q_OF[answer_id.split("::", 1)[1].split("|")[1]]


def clean(x):
    if isinstance(x, dict):
        return {str(k): clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [clean(v) for v in x]
    if isinstance(x, (bool, np.bool_)):
        return bool(x)
    if isinstance(x, (int, np.integer)):
        return int(x)
    if isinstance(x, (float, np.floating)):
        return float(x) if math.isfinite(x) else None
    if isinstance(x, np.ndarray):
        return clean(x.tolist())
    return x


def fixture_record(name: str, draws: Optional[dict] = None) -> dict:
    """One fixture through v1.21's reader and this file's own functions (lean_stats, structure)."""
    D = draws or FIXTURE_DRAWS
    T = _v121()
    d = FIX_DIR / name
    _, rows, P, _ = T.read_fixture(d)
    ach = {w: {r["answer_id"]: channel_of_fixture_answer(r["answer_id"]) for r in rows[w]} for w in WAVES}
    p = lean_stats(rows, ach, "J1", D["label"], D["shuffle"], 0)
    st = structure(p["_vals"]["t5"], P["t5"], p["verdict"], p["beyond_chance"], D["structure_nulls"], D["gap_refs"])
    files = ("fixture.json", "unit_outcomes_t4.csv", "unit_outcomes_t5.csv", "presence.csv")
    return {"files_sha256": {f: M.sha256_file(d / f) for f in files},
            "answers_per_channel": {w: {ch: sum(1 for c in ach[w].values() if c == ch) for ch in M.CHANNELS}
                                    for w in WAVES},
            "U": [f"{c}|{b}" for c, b in p["_U"]],
            **{k: p[k] for k in ("n", "n_categories", "determinable", "rho_Q", "rho_C", "w_Q", "w_C", "R_T",
                                 "R_T_plain")},
            "p_label": p["p_label"], "p_shuffle": p["p_shuffle"], "label_null_mean_R_T": p["label_null_mean_R_T"],
            "shuffle_null_mean_R_T": p["MQ7_lean_mean_shuffled_R_T"],
            "verdict": p["verdict"], "beyond_chance": p["beyond_chance"], "marginal_reason": p["marginal_reason"],
            "structure": st,
            "tone_rated": {w: {f"{c}|{ch}|{b}": v["value"] for (c, ch, b), v in sorted(p["_vals"][w].items())
                               if v["rated"]} for w in WAVES}}


def compare(exp, got, path: str = "", acc: Optional[dict] = None) -> dict:
    """Every value of `exp` against `got`: numbers to TOL (absolute), everything else exactly, same keys."""
    acc = acc if acc is not None else {"n_numbers": 0, "n_other": 0, "max_abs_diff": 0.0, "mismatches": []}
    if isinstance(exp, dict):
        if not isinstance(got, dict) or set(exp) != set(got):
            acc["mismatches"].append(f"{path}: keys differ "
                                     f"{sorted(set(exp) ^ set(got)) if isinstance(got, dict) else type(got)}")
            return acc
        for k in exp:
            compare(exp[k], got[k], f"{path}.{k}", acc)
    elif isinstance(exp, list):
        if not isinstance(got, list) or len(exp) != len(got):
            acc["mismatches"].append(f"{path}: list length differs")
            return acc
        for i, (a, b) in enumerate(zip(exp, got)):
            compare(a, b, f"{path}[{i}]", acc)
    elif isinstance(exp, bool) or exp is None or isinstance(exp, str):
        acc["n_other"] += 1
        if exp != got or type(exp) is not type(got):
            acc["mismatches"].append(f"{path}: {exp!r} != {got!r}")
    elif isinstance(exp, (int, float)):
        acc["n_numbers"] += 1
        if isinstance(got, bool) or not isinstance(got, (int, float)):
            acc["mismatches"].append(f"{path}: {exp!r} != {got!r}")
            return acc
        dlt = abs(float(exp) - float(got))
        acc["max_abs_diff"] = max(acc["max_abs_diff"], dlt)
        if not dlt <= TOL:
            acc["mismatches"].append(f"{path}: |{exp} - {got}| = {dlt}")
    else:
        acc["mismatches"].append(f"{path}: unexpected type {type(exp)}")
    return acc


def check_expected(names: Sequence[str] = FIXTURES, workers: int = 1) -> dict:
    exp = json.loads(EXPECTED.read_text(encoding="utf-8"))
    if exp["draws"] != FIXTURE_DRAWS or exp["tolerance"] != TOL:
        raise Halt("expected record's draws or tolerance differ from this code's")
    if exp["scorer_sha256"] != M.sha256_file(HERE / "score_v1_33.py"):
        raise Halt("expected record was built with another scorer")
    if workers > 1:
        from multiprocessing import Pool
        with Pool(workers) as pool:
            got = dict(zip(names, pool.map(fixture_record, names)))
    else:
        got = {n: fixture_record(n) for n in names}
    acc = None
    per = {}
    for n in names:
        a = compare(exp["fixtures"][n], clean(got[n]), n)
        per[n] = {"n_numbers": a["n_numbers"], "n_other": a["n_other"], "max_abs_diff": a["max_abs_diff"],
                  "mismatches": a["mismatches"]}
        if acc is None:
            acc = {"n_numbers": 0, "n_other": 0, "max_abs_diff": 0.0, "mismatches": []}
        acc["n_numbers"] += a["n_numbers"]
        acc["n_other"] += a["n_other"]
        acc["max_abs_diff"] = max(acc["max_abs_diff"], a["max_abs_diff"])
        acc["mismatches"] += a["mismatches"]
    acc["per_fixture"] = per
    acc["passes"] = not acc["mismatches"]
    acc["expected_sha256"] = M.sha256_file(EXPECTED)
    return acc


# ======================================================================================
# The study (sections 4.4 and 7)
# ======================================================================================
def presence_from_table(data: bytes, column: str) -> Dict[Tuple[str, str], float]:
    out = {}
    for r in csv.DictReader(io.StringIO(data.decode("utf-8"))):
        v = (r.get(column) or "").strip()
        if v not in ("", "None", "nan"):
            out[(r["substrate"], r["brand"])] = float(v)
    return out


def unit_table_bytes(prim: dict) -> bytes:
    p, desc = prim["lean"], prim["structure"].get("_desc", {})
    U = p["_U"]
    leans = {w: dict(zip(U, M.lean_table(p["_vals"][w], U, w_q=p["w_Q"], w_c=p["w_C"]))) if len(U) else {}
             for w in WAVES}
    buf = io.StringIO()
    wr = csv.writer(buf, lineterminator="\n")
    wr.writerow(["wave", "category", "brand", "TONE_Q", "TONE_C", "rated_Q", "rated_C", "n_contrib_Q", "n_contrib_C",
                 "lean", "type_t5", "tier_t5"])
    for wn in WAVES:
        vals = p["_vals"][wn]
        for (c, b) in sorted({(c, b) for (c, ch, b) in vals}):
            q, cc = vals.get((c, "Q", b), {}), vals.get((c, "C", b), {})
            key = f"{c}|{b}"
            wr.writerow([wn, c, b, q.get("value", ""), cc.get("value", ""), q.get("rated", False),
                         cc.get("rated", False), q.get("n_contrib", 0), cc.get("n_contrib", 0),
                         leans[wn].get((c, b), ""), desc.get("types", {}).get(key, "") if wn == "t5" else "",
                         desc.get("tiers", {}).get(key, "") if wn == "t5" else ""])
    return buf.getvalue().encode("utf-8")


def run_study(v121_out: Path, reader: Callable[[str, str], bytes], out_dir: Path = IO.OUT_V133,
              added: Optional[dict] = None, decision_entry: Optional[str] = None, draws: int = N_DRAWS,
              refs: int = M.GAP_REFS, tag_check: Callable[[str], bool] = IO.tag_on_origin,
              scorer_check=IO.scorer_matches_manifest, unit_dirs: Optional[Dict[str, Path]] = None,
              t4_units_pin: Optional[str] = None, deviations_text: Optional[str] = None,
              pg0: Optional[Callable[[], dict]] = None, pg3_record: Optional[dict] = None,
              with_sensitivities: bool = True) -> dict:
    """Section 7 in order: PG0; v1.21's outputs and the run condition (NOT RUN record otherwise); the exactly-once
    record; PG1, PG1b, PG2, PG4 and PG5; MC checks; the merge of pinned added windows; the statistics; the
    sensitivities and descriptives; the verdict and unit files. A gate failure writes VOID."""
    t0 = time.time()
    out_dir = Path(out_dir)
    if (out_dir / IO.SCORED_ONCE_NAME).exists() or (out_dir / IO.VERDICTS_V133).exists():
        raise Halt("REFUSED: v1.33 has been scored once already")
    for tag in IO.REQUIRED_TAGS:
        if not tag_check(tag):
            raise Halt(f"REFUSED: tag {tag} is not on origin")
    s_ok, s_got, s_want = scorer_check()
    if not s_ok:
        raise Halt(f"REFUSED: scorer SHA-256 {s_got[:12]}... differs from the manifest's {s_want[:12]}...")
    gates = {"PG0": (pg0 or IO.pg0)()}
    loaded = IO.load_v121_outputs(v121_out, unit_dirs, t4_units_pin=t4_units_pin)
    dev = deviations_text if deviations_text is not None else (IO.ROOT / IO.DEVIATIONS_REL).read_text(encoding="utf-8")
    cond = IO.run_condition(loaded["verdicts"], dev, decision_entry)
    map_rec = json.loads((IO.ROOT / IO.CHANNEL_MAP_REL).read_text(encoding="utf-8"))
    cmap = M.load_channel_map()
    locked, sq = reader(V45_TAG, IO.V45_LOCKED_REL), reader(V45_TAG, IO.V45_SQ_REL)
    inputs = {**{k: v for k, v in loaded["files"].items() if isinstance(v, str)},
              "unit_outcomes_t4_sha256": loaded["files"]["unit_outcomes_sha256"]["t4"],
              "unit_outcomes_t5_sha256": loaded["files"]["unit_outcomes_sha256"]["t5"],
              "channel_map_sha256": M.sha256_file(IO.ROOT / IO.CHANNEL_MAP_REL),
              "presence_locked_sha256": IO.sha256_bytes(locked), "presence_sq_sha256": IO.sha256_bytes(sq),
              "scorer_sha256": s_got, "run_script_sha256": M.sha256_file(Path(__file__).resolve()),
              "io_sha256": M.sha256_file(HERE / "io_v1_33.py"), "crossq_sha256": M.sha256_file(HERE / "crossq_v1_33.py")}
    if added:
        inputs.update({f"added_{k}": v for k, v in added["files"].items()})
    if not cond[0]:
        return {"STUDY_VERDICT": "NOT RUN", "record": IO.write_not_run(out_dir, cond[1], inputs)}
    IO.begin_scoring(out_dir, inputs, cond, tag_check=tag_check, scorer_check=scorer_check)
    gates.update({"PG1": IO.pg1(loaded),
                  "PG1b": pg1b(loaded["rows"], loaded["answer_channel"]),
                  "PG2": IO.pg2(map_rec, loaded["units"]),
                  "PG4": IO.pg4(loaded["verdicts"], locked, sq),
                  "PG5": IO.pg5(map_rec, inputs, added["files"] if added else None)})
    gates["PG3"] = {"record": M.V133 + "/prereg/pg3_matcher_v1_33.json", "passed_before_lock": True}
    mc = {"MC_Channel": loaded["MC_Channel"],
          "MC_JudgeFail": mc_judgefail_per_channel(loaded["rows"], loaded["answer_channel"])}
    failed = [k for k in ("PG1", "PG1b", "PG2", "PG4", "PG5") if not gates[k]["passes"]]
    mc_ok = not any(loaded["MC_Channel"][w].get("halted") for w in WAVES) and not mc["MC_JudgeFail"]["halt"]
    if failed or not mc_ok:
        doc = {"phase": M.PHASE_ID, "STUDY_VERDICT": "VOID",
               "reason": f"parity gate failed: {failed}" if failed else "MC_Channel or MC_JudgeFail halted",
               "gates": gates, "checks": mc, "inputs": inputs}
        (out_dir / IO.VERDICTS_V133).write_text(json.dumps(clean(doc), indent=2, default=str) + "\n", encoding="utf-8")
        return doc
    merged = IO.merge_added(loaded, added)
    rows, ach, afr = merged["rows"], merged["answer_channel"], merged["answer_frame"]
    P5, P4 = presence_from_table(sq, "P_t5_S0"), presence_from_table(sq, "P_t4_S0")
    P5_locked = presence_from_table(locked, "P_t5_S0")
    prim = verdict_set(rows, ach, afr, cmap, P5, draws, refs, machineries=M.MACHINERIES, curves=True)
    j2 = verdict_set(rows, ach, afr, cmap, P5, draws, refs, role="J2", with_rx=False)
    p = prim["lean"]
    word, why = M.study_verdict(loaded["verdicts"].get("GATE"), cond[0], True, True, True, p["verdict"])
    added_ids = {wn: {r["unit_id"] for r in (added["rows"][wn] if added else [])} for wn in WAVES}
    mc.update({"MC_Added": mc_added(added, reader),
               "MC_Cap": mc_cap(loaded["units"]["t4"], cmap, p["_U"]),
               "MQ7_lean": {"mean_shuffled_R_T": p["MQ7_lean_mean_shuffled_R_T"], "flag": p["MQ7_lean_flag"],
                            "mean_channel_label_R_T": p["label_null_mean_R_T"]},
               "MQ9": mq9_per_channel(p["_comps"])})
    ctx = {"rows": rows, "ach": ach, "afr": afr, "cmap": cmap, "P5": P5, "P4": P4, "P5_locked": P5_locked,
           "loaded": loaded, "primary": prim, "cap5_keep": cap5_keep(loaded["units"]["t5"])}
    sens = sensitivities(ctx, draws, refs) if with_sensitivities else {"skipped": "test run"}
    T = _v121()
    tone5_whole = T.measure(loaded["waves"]["t5"], "TONE")
    vals = p["_vals"]
    nc = naming_counts(reader, cmap, pg3_record)
    desc = {"per_wave_channel": per_channel_counts(rows, ach, afr, p["_comps"], vals, added_ids),
            "rho_Q": p["rho_Q"], "rho_C": p["rho_C"],
            "per_category_R_T": per_category_rt(vals["t4"], vals["t5"], p["_U"], p["w_Q"], p["w_C"]),
            "per_fold_rho": [{"fold": f["fold"], "rho": f["rho"], "n": f["n"], "enters": f["enters"]}
                             for f in prim["R_X"]["folds"]],
            "cross_channel_rho": cross_channel(vals),
            "tone_presence_map_t5": tone_presence_map(tone5_whole, P5),
            "lean_by_presence_tier_t5": lean_by_tier(vals["t5"], p["_U"], P5, p["w_Q"], p["w_C"]),
            "naming_balance": {**naming_balance({tuple(k): v for k, v in nc["counts"].items()}, vals["t5"], p["_U"],
                                                p["w_Q"], p["w_C"]), "sources_sha256": nc["sha256"],
                               "unmapped": nc["unmapped"]},
            "structure": prim["structure"].get("_desc", {}),
            "S_SPLIT": s_split(rows["t5"], ach["t5"], p["w_Q"], p["w_C"]),
            "bootstrap_R_T": bootstrap_rt(vals["t4"], vals["t5"], p["_U"], draws),
            "v1_32_judge_run_check": "not reported here (READING R7)"}
    pub = _public(prim)
    doc = {"phase": M.PHASE_ID, "STUDY_VERDICT": word, "verdict_from": why,
           "typology_cell": pub["cell"], "typology_cell_S_V119NULL": prim["structure"]["v119"]["cell"],
           "run_condition": cond[1], "n_added": merged["n_added"], "inputs": inputs, "draws": draws,
           "gap_refs": refs, "seeds": M.SEEDS, "gates": gates, "checks": mc,
           **{k: v for k, v in pub.items() if k != "cell"},
           "H24_Lean_J2": {k: v for k, v in j2["lean"].items() if not k.startswith("_")},
           "H24_Lean_J2_presence": j2["presence"], "sensitivities": sens, "descriptives": desc,
           "seconds": round(time.time() - t0, 1)}
    (out_dir / IO.UNIT_TABLE_V133).write_bytes(unit_table_bytes(prim))
    (out_dir / IO.VERDICTS_V133).write_text(json.dumps(clean(doc), indent=2, default=str) + "\n", encoding="utf-8")
    return doc


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="AIAS v1.33 run script (section 7)")
    ap.add_argument("--fixture", help="a fixture name or 'all'")
    ap.add_argument("--check", action="store_true", help="compare with dryrun/expected_v1_33.json")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--v121-out", type=Path, default=IO.ROOT / "osf/methodology/v1_21/outputs")
    ap.add_argument("--added-units", type=Path)
    ap.add_argument("--added-outcomes", type=Path)
    ap.add_argument("--added-pins", type=Path)
    ap.add_argument("--decision-entry")
    a = ap.parse_args(argv)
    if a.fixture:
        names = FIXTURES if a.fixture == "all" else (a.fixture,)
        if a.check:
            res = check_expected(names, a.workers)
            print(json.dumps({k: v for k, v in res.items() if k != "per_fixture"}, indent=1))
            return 0 if res["passes"] else 1
        for n in names:
            print(json.dumps(clean(fixture_record(n)))[:2000])
        return 0
    if not a.run:
        ap.print_help()
        return 0
    added = None
    if a.added_units:
        added = IO.read_canonical_added(a.added_units.read_bytes(), a.added_outcomes.read_bytes(),
                                        json.loads(a.added_pins.read_text()), M.load_channel_map())
    pg3 = json.loads((IO.ROOT / M.V133 / "prereg/pg3_matcher_v1_33.json").read_text(encoding="utf-8"))
    doc = run_study(a.v121_out, lambda ref, rel: IO.git_show(ref, rel), added=added,
                    decision_entry=a.decision_entry, pg3_record=pg3)
    print(json.dumps({"STUDY_VERDICT": doc.get("STUDY_VERDICT"), "typology_cell": doc.get("typology_cell")}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
