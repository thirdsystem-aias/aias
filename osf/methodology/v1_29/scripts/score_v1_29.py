#!/usr/bin/env python3
"""
score_v1_29.py -- AIAS(TM) v1.29 (#32b, Coverage Paper B: an AI-written parallel situation set under Paper A's rules and
cue types). DRAFT r2 kit, forked from score_v1_26.py (tag v1.26-prereg-r1) under the phase-copy pattern. No model API is
called here; --run refuses before tag v1.29-prereg-r1 is on origin.

IMPORTED, not forked:
 * Paper A's locked scorer score_v1_12.py (tag v1.12-prereg-r1): answer index, probe design, beta / Cov* (Rasch-type
   null, leave-b-out delta, floors), pi_cov, rho_w (centred), paired, the n floor, perm_p, the bootstrap, MC_Situation,
   MC_RegistryShare, MC_Defunct, MC_Positive, raw Cov, the coder and its --code path.
 * v1.19's locked scorer score_v1_19.py (tag v1.19-prereg-r1, vendored at its tag path, SHA-256 pinned below):
   split_codes, split_parts, cov_map_for and h32_set_sampling (the 64 balanced splits).
This file adds only what the v1.29 pre-registration defines: the arms P0 / P1 / C0, the tie rule, the per-arm
within-set reliability with the tie rule, Delta_A and its bootstrap, the verdicts and the reading cell, the VOID
checks, the parity gates W-P0 to W-P4, MC checks, sensitivities S1 to S12, descriptives and the exactly-once rule.

THE PRE-REGISTRATION PROSE IS AUTHORITATIVE; where it is silent the simplest faithful option is taken (SCORER_NOTES).

SCORER_NOTES
 X1 Arms. P0 = Paper A's 70 CEP probes re-asked (answers keyed by Paper A's probe ID, design = Paper A's); P1 = the 70
    S_B probes (answers keyed by the S_B CEP ID, design built from the anchored probe file: W, label A/B, category);
    C0 = Paper A's 5 control probes, asked once per run and model and shared by both arms (MC_Situation only).
 X2 Cov* and pi_cov per arm: Paper A's coverage_table + cov_star on that arm's answers and that set's 14 CEPs per
    category (own delta fit, floor 14, at least 2 of the panel's models naming).
 X3 Tie rule (pre-registration section 2, B4 of the r0 review). Before any rank is taken for a v1.29 statistic, the
    values of each variable are grouped within category among the units that enter that test: sorted, a new group
    starts where the gap to the previous value exceeds TIE_TOL = 1e-9 (single linkage); every member of a group takes
    the group's smallest value. Paper A's rankdata then gives tied values their average rank. Applied to Cov*, pi_cov,
    P and every split half. Paper A's and v1.19's functions run unchanged on the snapped values; the same functions on
    unsnapped values are the parity gates and sensitivity S10 ("as-locked ranking").
 X4 Band comparisons use the value rounded to 10 decimals (BAND_DECIMALS), so floating-point noise below 1e-10 cannot
    move a label. Every value is reported unrounded beside it.
 X5 rel~ per arm (H32b_SameUniverse): v1.19's 64 balanced splits (split_codes, split_parts imported), Paper A's Cov* per
    half (cov_map_for, floor 7), the tie rule on each pair, rho_w; the median r over splits meeting Paper A's n floor;
    rel~ = 2r/(1 + r). v1.19's h32_set_sampling, unchanged (as-locked ranking), is also run per arm and reported with
    its own permutation p (seed 129002); it decides nothing here.
 X6 Delta_A = sqrt(rel~_P0 * rel~_P1) - rho_S. Its 90% interval (reported only): within each category the registry
    units are drawn with replacement (2,000 draws, seed 129006); every statistic (rho_S and each split r of each arm)
    is recomputed on the drawn units it rates, with each unit's per-arm and per-half Cov* held fixed (no new delta fit);
    a split counts in a draw when its drawn units meet the n floor.
 X7 Drop rule (section 7): a model with fewer than 90% of an arm's 210 CEP calls answered leaves every test that uses
    that arm. A test whose panel lost a model: CONFIRMED becomes MARGINAL, FALSIFIED and MARGINAL stand; with fewer than
    two models it is UNDETERMINED. The "at least 2 of the panel's models name the brand" rule is Paper A's, unchanged
    (with two models: both). For H32b_Retest the reduced panel is applied to Paper A's answers too.
 X8 MC_Situation per arm on the panel the drop rule leaves, with the shared C0 answers. A failure in P0 or P1 makes
    H32b_Parallel (and so H32b_SameUniverse) UNDETERMINED.
 X9 Exactly once: --run refuses if outputs/SCORED_ONCE_v1_29.json or the verdict file exists; it writes the SCORED_ONCE
    record (commit, start time, raw SHA-256, Python / numpy / scipy versions) before any statistic.
 X10 Coding: --code runs Paper A's CLI (score_v1_12.py --code) on the v1.29 raw file in a subprocess (Paper A's coder,
    Phase B path and URL removal, unchanged). S8 (S-Q) codes a copy of the raw file whose answer text has U+2019 and
    U+2018 replaced by U+0027 (AIAS 3.0 section 10.2's map, both arms), through the same CLI, into data/coded_SQ.
 X11 H32b_SameUniverse keeps a verdict only if the r1 simulation met the acceptance test of section 5
    (SAME_UNIVERSE_MODE below, set from dryrun/sim_v1_29.json before the lock); otherwise it is reported as Delta_A
    with its interval and the reading cell uses the primary's row only.
"""
import argparse
import collections
import csv
import hashlib
import json
import math
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import scipy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
A_SCRIPTS = ROOT / "osf/methodology/v1_12/scripts"
B_SCRIPTS = ROOT / "osf/methodology/v1_19/scripts"
for _p in (A_SCRIPTS, B_SCRIPTS):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
import score_v1_12 as A  # noqa: E402  (Paper A's locked scorer, imported unchanged)
import score_v1_19 as B  # noqa: E402  (v1.19's locked scorer, vendored from its tag, imported unchanged)

PHASE_ID = "v1.29"
PREREG_TAG = "v1.29-prereg-r1"
V129 = ROOT / "osf/methodology/v1_29"
PROBES_PATH = V129 / "postlock/probes_v1_29.jsonl"
SET_PATH = V129 / "postlock/parallel_set_v1_29.json"
RAW_PATH = V129 / "data/v129_raw.jsonl"
CODED_DIR = V129 / "data/coded"
CODED_SQ_DIR = V129 / "data/coded_SQ"
OUT_DIR = V129 / "outputs"
VERDICTS_PATH = OUT_DIR / "v129_verdicts.json"
SCORED_ONCE_PATH = OUT_DIR / "SCORED_ONCE_v1_29.json"
SIM_PATH = V129 / "dryrun/sim_v1_29.json"
A_MANIFEST = ROOT / "osf/methodology/v1_12/prereg/LOCK_MANIFEST_v1_12.sha256"
A_UNIT_TABLE = ROOT / "osf/methodology/v1_12/v112_unit_table.csv"
A_CODED = ROOT / "osf/methodology/v1_12/data/coded"
A_SQ_DIR = ROOT / "osf/methodology/v1_12/sensitivity"          # vendored from aias-3.0-final (14b16e4)
B_VERDICTS = ROOT / "osf/methodology/v1_19/outputs/v119_verdicts.json"   # vendored from origin/v1.19 (23ba3cd)
B_SCORER_SHA256 = "7bbf6b1cc22aa26ed2892c07cab930c4497515c06b54261c5b3365c19b2c4242"   # tag v1.19-prereg-r1
VENDOR_MANIFEST = V129 / "prereg/VENDORED_v1_29.json"

FABLE, GPT6, GEM4 = "claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"
MODELS = [FABLE, GPT6, GEM4]
PANEL_N3 = [FABLE, GPT6, GEM4]
# Entry PL-4: gemini-4-argon is redirected to gemini-4-carbon from 2026-12-15 (Entry PL-3). Records requested under the
# replacement ID are analysed in Google's slot (keyed under GEM4, the slot key); the served-ID check runs on the ID
# that was requested. When such records exist the slot is a replacement: Paper A's recorded Argon answers are not
# compared with Carbon's, so the Retest blocks run on the other two models (reduced panel).
GEM4_REPL = "gemini-4-carbon"
REQUESTED_IDS = MODELS + [GEM4_REPL]
GOOGLE_SLOT_FLAG = "filled by replacement"


def slot(model_id):
    """The panel slot an ID fills: the replacement's answers are keyed under Google's slot key."""
    return GEM4 if model_id == GEM4_REPL else model_id
ARMS = ["P0", "P1"]
CALLS_PER_ARM_MODEL = 210                    # 70 CEP probes x 3 runs
EXPECTED_TOTAL = 1305
SEEDS = {"H32b_Parallel": 129001, "H32b_SameUniverse": 129002, "H32b_Retest": 129003, "H32b_Sep_Naming": 129004,
         "H32b_Sep_Presence": 129005, "DeltaA_bootstrap": 129006}
REL_CONF, REL_FALS, ALPHA = 0.50, 0.30, 0.05            # Paper A's H4 bands (H32b_Parallel, H32b_Retest)
SEP_CONF, SEP_FALS = 0.30, 0.50                          # Paper A's H3 / H1 bands
GAP_CONF = 0.10                                          # H32b_SameUniverse CONFIRMED edge
GAP_FALS = 0.25                                          # FALSIFIED edge; may be set at r1 by the section 5 rule
GAP_LOW_FLAG = -0.10                                     # flag: more agreement than within-set sampling predicts
BENCH_MIN, MIN_SPLITS = 0.30, 32
SAME_UNIVERSE_MODE = "descriptive"                       # X11: set at r1 from dryrun/sim_v1_29.json (acceptance failed)
TIE_TOL = 1e-9
BAND_DECIMALS = 10
N_BOOT_DELTA, DELTA_CI = 2000, (5.0, 95.0)
MC_COMPLETE_MIN, MC_MODEL_MIN, MC_TRUNC_FLAG = 0.98, 0.90, 0.05
SINGLE_RUN_FLOOR = 5                                     # run-split descriptive: ceil(14 / 3)
QUOTE_MAP = {"’": "'", "‘": "'"}               # S8 (AIAS 3.0 section 10.2, both arms)
NAN = float("nan")


class Refused(RuntimeError):
    pass


def _finite(v):
    return A._finite(v)


def _r(v):
    return round(float(v), BAND_DECIMALS)


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def environment():
    return {"python": sys.version, "implementation": platform.python_implementation(), "platform": platform.platform(),
            "machine": platform.machine(), "numpy": np.__version__, "scipy": scipy.__version__,
            "numpy_config": _np_build()}


def _np_build():
    try:
        cfg = np.show_config(mode="dicts")
        return {"blas": (cfg.get("Build Dependencies") or {}).get("blas", {}).get("name"),
                "lapack": (cfg.get("Build Dependencies") or {}).get("lapack", {}).get("name")}
    except Exception as e:      # older numpy: record that the build could not be read
        return {"error": type(e).__name__}


# ------------------------------------------------------------------ tie rule (X3)
def snap_ties(values, groups, tol=TIE_TOL):
    """Within each group: sort, chain values whose gap to the previous is <= tol, give each chain its smallest value."""
    v = np.asarray(values, float)
    g = np.asarray(groups)
    out = v.copy()
    for cat in dict.fromkeys(g.tolist()):
        idx = np.where(g == cat)[0]
        order = idx[np.argsort(v[idx], kind="mergesort")]
        start = 0
        for k in range(1, len(order) + 1):
            if k == len(order) or v[order[k]] - v[order[k - 1]] > tol:
                grp = order[start:k]
                out[grp] = v[grp].min()
                start = k
    return out


def tie_pair(xd, yd, tol=TIE_TOL):
    """The units that enter the test (Paper A's paired), each variable snapped within category (X3)."""
    keys, x, y, g, info = A.paired(xd, yd)
    if not keys:
        return {}, {}, {"snapped_x": 0, "snapped_y": 0}
    xs, ys = snap_ties(x, g, tol), snap_ties(y, g, tol)
    return ({k: float(xs[i]) for i, k in enumerate(keys)}, {k: float(ys[i]) for i, k in enumerate(keys)},
            {"snapped_x": int(np.sum(xs != x)), "snapped_y": int(np.sum(ys != y))})


def rho_t(xd, yd, seed, sided="one", n_perm=A.N_PERM, n_boot=A.N_BOOT, centred=True, tie=True):
    """Paper A's rho_test (n floor, permutation p, bootstrap 112020) after the tie rule; tie=False: as locked (S10).
    With n_boot = 0 the bootstrap is skipped (simulation, sensitivities)."""
    snapped = {"snapped_x": 0, "snapped_y": 0}
    if tie:
        xd, yd, snapped = tie_pair(xd, yd)
    if n_boot > 0:
        out = A.rho_test(xd, yd, seed, sided, n_perm=n_perm, n_boot=n_boot, centred=centred)
    else:
        keys, x, y, g, info = A.paired(xd, yd)
        out = dict(info, sided=sided, seed=seed, below_n_floor=A.below_n_floor(info), centred=centred)
        rho = A.rho_w(x, y, g, centred) if info["n"] >= 3 else NAN
        out["rho_w"] = rho
        out["p_perm"] = A.perm_p(x, y, g, rho, seed, sided, n_perm, centred) if _finite(rho) and n_perm > 0 else NAN
    out["tie_rule"] = {"tol": TIE_TOL if tie else None, **snapped}
    return out


# ------------------------------------------------------------------ designs and Cov* maps
def design_from_ceps(cep_rows):
    """A design dict shaped like Paper A's probe_design (ceps, half, w, sub, role) for a set of CEP rows with keys
    cep_id, substrate, w, half ('A' / 'B'). Order inside a category: Paper A's W order, then A before B."""
    worder = {w: i for i, w in enumerate(A.W_TYPES)}
    rows = sorted(cep_rows, key=lambda r: (A.CATS.index(r["substrate"]), worder[r["w"]], r["half"]))
    d = {"ceps": collections.defaultdict(list), "half": {"A": collections.defaultdict(list),
                                                          "B": collections.defaultdict(list)},
         "w": {}, "sub": {}, "role": {}}
    for r in rows:
        cid, sub = r["cep_id"], r["substrate"]
        d["ceps"][sub].append(cid)
        d["half"][r["half"]][sub].append(cid)
        d["w"][cid], d["sub"][cid], d["role"][cid] = r["w"], sub, "CEP"
    for sub in d["ceps"]:
        if len(d["ceps"][sub]) != 14 or sorted(collections.Counter(d["w"][c] for c in d["ceps"][sub]).values()) != [2] * 7:
            raise Refused(f"design: {sub} does not hold 2 CEPs per W (R2)")
    return {"ceps": dict(d["ceps"]), "half": {h: dict(v) for h, v in d["half"].items()}, "w": d["w"], "sub": d["sub"],
            "role": d["role"]}


def paper_a_design():
    d = A.probe_design(A.load_probes())
    return d


def cov_maps(ans, brands_by_sub, ceps_by_sub, panel, null="rasch", floor=None):
    """Cov* and pi_cov for one arm and panel (Paper A's functions; as score_v1_26.cov_maps)."""
    tab = A.coverage_table(ans, brands_by_sub, ceps_by_sub, panel, null)
    floor = A.FLOOR_FULL if floor is None else floor
    units = sorted({(s, b) for (s, b, _m) in tab})
    cs = {u: A.cov_star(tab, u[0], u[1], panel, floor)["cov_star"] for u in units}
    return cs, A.pi_cov_map(tab, panel)


# ------------------------------------------------------------------ within-set reliability with the tie rule (X5)
def split_rel(ans, brands, design, panel, tie=True, codes=None, null="rasch", keep=None):
    """Per split: Cov* of each half (floor 7), the tie rule, rho_w; median r over splits meeting the n floor."""
    codes = B.split_codes() if codes is None else codes
    per, prepared, rs = {}, {}, []
    for code in codes:
        p1, p2 = B.split_parts(design, code)
        c1 = B.cov_map_for(ans, brands, p1, panel, A.FLOOR_HALF, null)[1]
        c2 = B.cov_map_for(ans, brands, p2, panel, A.FLOOR_HALF, null)[1]
        if keep is not None:
            c1 = {u: v for u, v in c1.items() if u in keep}
            c2 = {u: v for u, v in c2.items() if u in keep}
        if tie:
            c1, c2, _s = tie_pair(c1, c2)
        keys, x, y, g, info = A.paired(c1, c2)
        r = A.rho_w(x, y, g) if info["n"] >= 3 else NAN
        ok = (not A.below_n_floor(info)) and _finite(r)
        per[code] = {"r": r, "n": info["n"], "n_categories": info["n_categories"], "meets_n_floor": ok}
        if ok:
            rs.append(r)
            prepared[code] = (c1, c2)
    out = {"splits": len(per), "splits_meeting_n_floor": len(rs), "per_split": {str(k): v for k, v in per.items()},
           "tie_rule": TIE_TOL if tie else None}
    if rs:
        med = float(np.median(rs))
        out.update(median_r=med, rel=A.spearman_brown_half(med),
                   rel_p10=float(np.percentile([A.spearman_brown_half(r) for r in rs], 10)),
                   split0_r=per.get(0, {}).get("r"), split0_rel=A.spearman_brown_half(per.get(0, {}).get("r", NAN)))
    else:
        out.update(median_r=NAN, rel=NAN, rel_p10=NAN, split0_r=NAN, split0_rel=NAN)
    out["_prepared"] = prepared
    return out


def delta_a(rho_s, rel0, rel1):
    if not (_finite(rho_s) and _finite(rel0) and _finite(rel1)) or rel0 < 0 or rel1 < 0:
        return NAN, NAN
    exp = math.sqrt(rel0 * rel1)
    return exp, exp - rho_s


def _rho_on(xd, yd, units_drawn):
    """rho_w on the drawn units (with repeats) that both maps rate; categories as in the observed test."""
    keys = [u for u in units_drawn if u in xd and u in yd]
    if not keys:
        return NAN, {"n": 0, "n_categories": 0}
    per = collections.Counter(k[0] for k in keys)
    keys = [k for k in keys if per[k[0]] >= A.MIN_UNITS_PER_CAT]
    g = np.array([k[0] for k in keys])
    info = {"n": len(keys), "n_categories": len(set(g.tolist()))}
    if len(keys) < 3:
        return NAN, info
    return A.rho_w(np.array([xd[k] for k in keys]), np.array([yd[k] for k in keys]), g), info


def delta_bootstrap(units_by_cat, pair_s, prep0, prep1, n_boot=N_BOOT_DELTA, seed=SEEDS["DeltaA_bootstrap"]):
    """X6: joint unit bootstrap of rho_S and of every split r of both arms (values held fixed, tie rule applied)."""
    rng = np.random.default_rng(seed)
    cats = sorted(units_by_cat)
    deltas, exps, rhos = [], [], []
    for _ in range(n_boot):
        drawn = []
        for c in cats:
            us = units_by_cat[c]
            drawn += [us[i] for i in rng.integers(0, len(us), size=len(us))]
        rs, _info = _rho_on(pair_s[0], pair_s[1], drawn)
        rels = []
        for prep in (prep0, prep1):
            vals = []
            for (c1, c2) in prep.values():
                r, info = _rho_on(c1, c2, drawn)
                if _finite(r) and not A.below_n_floor(info):
                    vals.append(r)
            rels.append(A.spearman_brown_half(float(np.median(vals))) if vals else NAN)
        e, d = delta_a(rs, rels[0], rels[1])
        if _finite(d):
            deltas.append(d)
            exps.append(e)
            rhos.append(rs)
    if not deltas:
        return {"ci90_delta_a": None, "draws": 0}
    q = lambda v: [float(x) for x in np.percentile(v, DELTA_CI)]   # noqa: E731
    return {"ci90_delta_a": q(deltas), "ci90_rho_exp": q(exps), "ci90_rho_s": q(rhos), "draws": len(deltas),
            "draws_requested": n_boot, "seed": seed}


# ------------------------------------------------------------------ verdicts (section 4)
def verdict_h4_bands(t, mc_ok=True):
    """H32b_Parallel and H32b_Retest: Paper A's H4 bands. UNDETERMINED below the n floor (or MC_Situation failed for
    H32b_Parallel); CONFIRMED iff rho >= 0.50 and p < 0.05; FALSIFIED iff rho < 0.30 or p >= 0.05; else MARGINAL."""
    r, p = t.get("rho_w", NAN), t.get("p_perm", NAN)
    if not mc_ok or t.get("below_n_floor", True) or not (_finite(r) and _finite(p)):
        return "UNDETERMINED"
    if _r(r) >= REL_CONF and p < ALPHA:
        return "CONFIRMED"
    if _r(r) < REL_FALS or p >= ALPHA:
        return "FALSIFIED"
    return "MARGINAL"


def verdict_sep(t):
    """Paper A's H3 / H1 bands on |rho|: CONFIRMED iff <= 0.30; FALSIFIED iff >= 0.50; else MARGINAL."""
    r = t.get("rho_w", NAN)
    if t.get("below_n_floor", True) or not _finite(r):
        return "UNDETERMINED"
    a = _r(abs(r))
    if a <= SEP_CONF:
        return "CONFIRMED"
    if a >= SEP_FALS:
        return "FALSIFIED"
    return "MARGINAL"


def verdict_same_universe(v_parallel, su, gap_fals=None):
    """H32b_SameUniverse (section 4.2). UNDETERMINED if H32b_Parallel is UNDETERMINED, fewer than 32 of the 64 splits
    meet the n floor in either arm, either rel~ < 0.30 or not finite. Else CONFIRMED iff Delta_A <= 0.10; FALSIFIED iff
    Delta_A >= the FALSIFIED edge; MARGINAL otherwise."""
    gap_fals = GAP_FALS if gap_fals is None else gap_fals
    if v_parallel == "UNDETERMINED":
        return "UNDETERMINED"
    r0, r1 = su["P0"], su["P1"]
    if min(r0["splits_meeting_n_floor"], r1["splits_meeting_n_floor"]) < MIN_SPLITS:
        return "UNDETERMINED"
    if not (_finite(r0["rel"]) and _finite(r1["rel"])) or _r(r0["rel"]) < BENCH_MIN or _r(r1["rel"]) < BENCH_MIN:
        return "UNDETERMINED"
    d = su["delta_a"]
    if not _finite(d):
        return "UNDETERMINED"
    if _r(d) <= GAP_CONF:
        return "CONFIRMED"
    if _r(d) >= gap_fals:
        return "FALSIFIED"
    return "MARGINAL"


def cap_reduced_panel(v, n_models, n_full=3):
    """X7 drop rule."""
    if n_models >= n_full:
        return v
    if n_models < 2:
        return "UNDETERMINED"
    return "MARGINAL" if v == "CONFIRMED" else v


def reading_cell(v_par, v_su, mode=SAME_UNIVERSE_MODE):
    """The section 4.3 cell: 'row|column'; in descriptive mode only the primary's row is used."""
    if mode != "verdict":
        return f"{v_par}|descriptive"
    return f"{v_par}|{v_su}"


# ------------------------------------------------------------------ analysis (pure; real run, synthetic tests, simulation)
def _panel(dropped, *arms):
    out = set()
    for a in arms:
        out |= set(dropped.get(a, ()))
    return [m for m in PANEL_N3 if m not in out]


def analyse(arm_ans, designs, brands, paper_a_ans=None, P_map=None, ctl=None, n_perm=A.N_PERM, n_boot=A.N_BOOT,
            dropped=None, tie=True, codes=None, with_boot=True, locked_h32=False, n_perm_h32=None, gap_fals=None,
            mode=SAME_UNIVERSE_MODE, google_replaced=False):
    """arm_ans: {'P0': answers keyed (sub, model, Paper A CEP ID, run), 'P1': keyed by S_B CEP ID}; designs: {'P0':
    Paper A's design, 'P1': S_B's design}; paper_a_ans: Paper A's answers (H32b_Retest; None skips it); P_map: Paper A's
    P_comparator (H32b_Sep_Presence; None skips it); ctl: the shared C0 answers (MC_Situation; None skips it)."""
    dropped = dropped or {}
    doc = {"phase": PHASE_ID, "panel_full": PANEL_N3, "tests": {}, "verdicts": {}, "panels_used": {}, "tie_rule": tie,
           "same_universe_mode": mode, "gap_edges": {"confirmed": GAP_CONF, "falsified": GAP_FALS
                                                     if gap_fals is None else gap_fals}}
    if google_replaced:                                  # Entry PL-4
        doc["google_slot"] = GOOGLE_SLOT_FLAG
        doc["google_slot_note"] = (f"The slot key {GEM4} in panels and per-model blocks holds the answers requested "
                                   f"under {GEM4_REPL}. Paper A's recorded {GEM4} answers are compared only on the "
                                   "reduced panel (the other two models): H32b_Retest and the Paper A columns of the "
                                   "sensitivities.")
    cache = {}

    def cs_of(models, arm):
        key = (tuple(models), arm)
        if key not in cache:
            ans = paper_a_ans if arm == "PaperA" else arm_ans[arm]
            ceps = designs["P0"]["ceps"] if arm == "PaperA" else designs[arm]["ceps"]
            cache[key] = cov_maps(ans, brands, ceps, list(models))
        return cache[key]

    T, V, U = doc["tests"], doc["verdicts"], doc["panels_used"]
    mc_ok = True
    if ctl is not None:
        doc["MC_Situation"] = {a: A.mc_situation(arm_ans[a], ctl, _panel(dropped, a)) for a in ARMS}
        mc_ok = all(doc["MC_Situation"][a]["passed"] for a in ARMS)
    pS = _panel(dropped, "P0", "P1")
    U["H32b_Parallel"] = U["H32b_SameUniverse"] = pS
    cs0, cs1 = cs_of(pS, "P0")[0], cs_of(pS, "P1")[0]
    T["H32b_Parallel"] = rho_t(cs0, cs1, SEEDS["H32b_Parallel"], "one", n_perm, n_boot, tie=tie)
    V["H32b_Parallel"] = cap_reduced_panel(verdict_h4_bands(T["H32b_Parallel"], mc_ok), len(pS))
    if not mc_ok:
        T["H32b_Parallel"]["undetermined_by"] = "MC_Situation failed in P0 or P1"
    su = {a: split_rel(arm_ans[a], brands, designs[a], pS, tie, codes) for a in ARMS}
    exp, d = delta_a(T["H32b_Parallel"]["rho_w"], su["P0"]["rel"], su["P1"]["rel"])
    sud = {"P0": {k: v for k, v in su["P0"].items() if k != "_prepared"},
           "P1": {k: v for k, v in su["P1"].items() if k != "_prepared"}, "rho_exp": exp, "delta_a": d,
           "flag_below_minus_0_10": bool(_finite(d) and _r(d) < GAP_LOW_FLAG)}
    if with_boot and _finite(d):
        x, y, _s = tie_pair(cs0, cs1) if tie else (cs0, cs1, None)
        units = {c: [(c, b) for b in brands[c]] for c in brands}
        sud["bootstrap"] = delta_bootstrap(units, (x, y), su["P0"]["_prepared"], su["P1"]["_prepared"])
    T["H32b_SameUniverse"] = sud
    v_su = cap_reduced_panel(verdict_same_universe(V["H32b_Parallel"], sud, gap_fals), len(pS))
    V["H32b_SameUniverse"] = v_su if mode == "verdict" else "DESCRIPTIVE"
    if mode != "verdict":
        sud["label_not_a_verdict"] = v_su            # the rule written for the record (section 4.2), not a verdict
    doc["_split_prepared"] = {a: su[a]["_prepared"] for a in ARMS}
    if locked_h32:
        doc["v119_h32_as_locked"] = {}
        for a in ARMS:
            h = B.h32_set_sampling(arm_ans[a], brands, designs[a], pS, n_perm=n_perm_h32 or B.N_PERM,
                                   seed=SEEDS["H32b_SameUniverse"])
            doc["v119_h32_as_locked"][a] = {k: h.get(k) for k in ("splits_meeting_n_floor", "median_r", "rel_median",
                                                                  "rel_p10", "p_perm_one_sided", "verdict")}
    if paper_a_ans is not None:
        pT = [m for m in _panel(dropped, "P0") if not (google_replaced and m == GEM4)]
        U["H32b_Retest"] = pT
        T["H32b_Retest"] = rho_t(cs_of(pT, "PaperA")[0], cs_of(pT, "P0")[0], SEEDS["H32b_Retest"], "one", n_perm,
                                 n_boot, tie=tie)
        V["H32b_Retest"] = cap_reduced_panel(verdict_h4_bands(T["H32b_Retest"]), len(pT))
        if google_replaced:
            T["H32b_Retest"]["reduced_panel"] = ("reduced panel: Google slot filled by replacement; Paper A's "
                                                 "recorded Argon answers are not compared with the replacement's")
    p1 = _panel(dropped, "P1")
    U["H32b_Sep_Naming"] = p1
    c1, pi1 = cs_of(p1, "P1")
    T["H32b_Sep_Naming"] = rho_t(c1, pi1, SEEDS["H32b_Sep_Naming"], "two", n_perm, n_boot, tie=tie)
    V["H32b_Sep_Naming"] = cap_reduced_panel(verdict_sep(T["H32b_Sep_Naming"]), len(p1))
    if P_map is not None:
        U["H32b_Sep_Presence"] = p1
        T["H32b_Sep_Presence"] = rho_t(c1, P_map, SEEDS["H32b_Sep_Presence"], "two", n_perm, n_boot, tie=tie)
        V["H32b_Sep_Presence"] = cap_reduced_panel(verdict_sep(T["H32b_Sep_Presence"]), len(p1))
    V["study"] = V["H32b_Parallel"]
    doc["reading_cell"] = reading_cell(V["H32b_Parallel"], V["H32b_SameUniverse"], mode)
    doc["headline"] = {"rho_S": T["H32b_Parallel"].get("rho_w"), "ci95_rho_S": T["H32b_Parallel"].get("ci95_rho_w"),
                       "n": T["H32b_Parallel"].get("n"), "label": V["H32b_Parallel"]}
    doc["rated"] = {a: sum(v is not None for v in cs_of(pS, a)[0].values()) for a in ARMS}
    doc["_cs"] = cache
    return doc


# ------------------------------------------------------------------ Paper A inputs
def answers_from_coded(coded_dir, design, ids_key="probe_id"):
    rows, registry = A.read_coded(coded_dir)
    named, keys = collections.defaultdict(set), set()
    for r in rows:
        if design["role"].get(r["probe_id"]) != "CEP":
            continue
        k = (r["substrate"], r["model"], r["probe_id"], r["run"])
        keys.add(k)
        if r["mentioned"]:
            named[k].add(r["brand"])
    return {k: frozenset(named[k]) for k in keys}, registry


def paper_a_inputs(coded_dir=A_CODED):
    design = paper_a_design()
    ans, registry = answers_from_coded(coded_dir, design)
    brands = {s: sorted(registry[s]) for s in registry}
    return ans, brands, design


def p_map(unit_table=A_UNIT_TABLE, col="P_comparator"):
    with open(unit_table, encoding="utf-8") as f:
        return {(r["substrate"], r["brand"]): float(r[col]) for r in csv.DictReader(f) if r.get(col) not in (None, "")}


# ------------------------------------------------------------------ parity gates (section 8)
def parity_w_p0():
    """W-P0: score_v1_12.py equals Paper A's lock-manifest line; score_v1_19.py equals its tag blob's SHA-256; every
    vendored file equals the SHA-256 in VENDORED_v1_29.json."""
    got_a = sha256_file(A_SCRIPTS / "score_v1_12.py")
    listed = [ln.split()[0] for ln in A_MANIFEST.read_text().splitlines()
              if ln.strip().endswith("osf/methodology/v1_12/scripts/score_v1_12.py")]
    got_b = sha256_file(B_SCRIPTS / "score_v1_19.py")
    vend = json.loads(VENDOR_MANIFEST.read_text(encoding="utf-8")) if VENDOR_MANIFEST.exists() else {"files": []}
    bad = [f["path"] for f in vend["files"] if sha256_file(ROOT / f["path"]) != f["sha256"]]
    ok = bool(listed) and got_a == listed[0] and got_b == B_SCORER_SHA256 and bool(vend["files"]) and not bad
    return {"gate": "W-P0", "score_v1_12": got_a, "manifest": listed, "score_v1_19": got_b,
            "score_v1_19_expected": B_SCORER_SHA256, "vendored_mismatch": bad, "vendored_files": len(vend["files"]),
            "pass": ok}


def parity_w_p1():
    """W-P1: Paper A's N3 Cov*, recomputed through the import, equals v112_unit_table.csv for all 112 units."""
    ans, brands, design = paper_a_inputs()
    cs, _ = cov_maps(ans, brands, design["ceps"], PANEL_N3)
    with open(A_UNIT_TABLE, encoding="utf-8") as f:
        ut = {(r["substrate"], r["brand"]): r["cov_star_N3"] for r in csv.DictReader(f)}
    bad = []
    for u in sorted(set(cs) | set(ut)):
        a, b = cs.get(u), ut.get(u)
        b = float(b) if b not in (None, "") else None
        if (a is None) != (b is None) or (a is not None and abs(a - b) > 1e-9):
            bad.append({"unit": list(u), "recomputed": a, "unit_table": b})
    return {"gate": "W-P1", "units": len(ut), "rated": sum(v is not None for v in cs.values()), "mismatches": bad,
            "pass": not bad}


def parity_w_p2(n_perm=None):
    """W-P2: v1.19's h32_set_sampling, unchanged, on Paper A's answers reproduces v119_verdicts.json's median_r and
    rel_median to 1e-9 (per-split leaves are not compared: they differ by up to 0.006 on this machine, v1.19 Entry 3).
    Also reported (not a gate): the same statistic with the tie rule (X3), which is what this study's rel~ uses."""
    ans, brands, design = paper_a_inputs()
    pub = json.loads(B_VERDICTS.read_text(encoding="utf-8"))["H32_SetSampling"]
    h = B.h32_set_sampling(ans, brands, design, PANEL_N3, n_perm=n_perm or 200, seed=B.SEEDS["H32_SetSampling"])
    t = split_rel(ans, brands, design, PANEL_N3, tie=True)
    dm, dr = abs(h["median_r"] - pub["median_r"]), abs(h["rel_median"] - pub["rel_median"])
    return {"gate": "W-P2", "published": {"median_r": pub["median_r"], "rel_median": pub["rel_median"]},
            "reproduced": {"median_r": h["median_r"], "rel_median": h["rel_median"],
                           "splits_meeting_n_floor": h["splits_meeting_n_floor"]},
            "abs_diff": {"median_r": dm, "rel_median": dr}, "pass": dm <= 1e-9 and dr <= 1e-9,
            "with_tie_rule_not_a_gate": {"median_r": t["median_r"], "rel": t["rel"],
                                         "splits_meeting_n_floor": t["splits_meeting_n_floor"]}}


def parity_w_p3(coded_dir=None):
    """W-P3: the coder is Paper A's pinned copy of v0.42's (verify_coder); with coded_dir, the coding record names it and
    the coded registry equals Paper A's."""
    v = A.verify_coder()
    out = {"gate": "W-P3", "coder": v, "pass": bool(v["match"])}
    if coded_dir is not None:
        rec = json.loads((Path(coded_dir) / "coding_record_v1_29.json").read_text(encoding="utf-8"))
        _rows, reg = A.read_coded(coded_dir)
        _a, reg_a = A.read_coded(A_CODED)
        out["coding_record_coder_match"] = bool(rec["paper_a_record"]["coder"]["match"])
        out["registry_equals_paper_a"] = reg == reg_a
        out["pass"] = out["pass"] and out["coding_record_coder_match"] and out["registry_equals_paper_a"]
    return out


def parity_w_p4(raw_records, probes_path=PROBES_PATH, anchored_sha=None):
    """W-P4: every record's prompt equals the anchored probe file's prompt for its probe ID; every record names the file's
    SHA-256 (and, with anchored_sha, that equals the set anchor's value); P0 prompts equal Paper A's byte for byte.
    Records failing it are listed; the scorer drops them (section 4.4 (d) when that leaves a probe unanswered)."""
    sha = sha256_file(probes_path)
    probes = {p["probe_id"]: p for p in load_probes(probes_path)}
    pa = {p["probe_id"]: p["prompt"] for p in A.load_probes()}
    bad_prompt = [r["call_id"] for r in raw_records if r.get("probe_id") not in probes
                  or r.get("prompt") != probes[r["probe_id"]]["prompt"]]
    bad_sha = [r["call_id"] for r in raw_records if r.get("probes_sha256") != sha]
    bad_p0 = [p["probe_id"] for p in probes.values() if p["arm"] == "P0" and p["prompt"] != pa.get(p["paper_a_probe_id"])]
    anchor_ok = anchored_sha is None or anchored_sha == sha
    return {"gate": "W-P4", "probes_sha256": sha, "anchored_sha256": anchored_sha, "records": len(raw_records),
            "prompt_mismatches": bad_prompt[:20], "n_prompt_mismatches": len(bad_prompt), "sha_mismatches": len(bad_sha),
            "p0_not_paper_a": bad_p0, "pass": not bad_prompt and not bad_sha and not bad_p0 and anchor_ok,
            "drop_call_ids": sorted(set(bad_prompt) | set(bad_sha))}


# ------------------------------------------------------------------ probes, coding and the analysis set
def load_probes(path=PROBES_PATH):
    return [json.loads(x) for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip()]


def designs_from_probes(probes):
    p1 = [{"cep_id": p["cep_id"], "substrate": p["substrate"], "w": p["w"], "half": p["half"]}
          for p in probes if p["arm"] == "P1" and p["role"] == "CEP"]
    return {"P0": paper_a_design(), "P1": design_from_ceps(p1)}


def quote_mapped_copy(raw_path, out_path):
    """S8: the raw file with U+2019 / U+2018 mapped to U+0027 in the answer text only; other apostrophe-like characters
    are counted, not mapped (AIAS 3.0 section 10.2)."""
    others = {"ʼ": 0, "′": 0, "＇": 0, "‛": 0}
    mapped = 0
    lines = []
    for line in Path(raw_path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        t = r.get("text") or ""
        for ch in others:
            others[ch] += t.count(ch)
        n = sum(t.count(c) for c in QUOTE_MAP)
        if n:
            mapped += n
            for c, rep in QUOTE_MAP.items():
                t = t.replace(c, rep)
            r["text"] = t
        lines.append(json.dumps(r, ensure_ascii=False))
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"mapped_characters": mapped, "other_apostrophe_like_not_mapped": others}


def run_code(raw_path=RAW_PATH, coded_dir=CODED_DIR, check_tag=True):
    """--code: Paper A's coder through Paper A's own CLI (score_v1_12.py --code) in a subprocess, unchanged (X10)."""
    raw_path, coded_dir = Path(raw_path), Path(coded_dir)
    if check_tag and raw_path.resolve() == RAW_PATH.resolve():
        tag = A.coder_blob_at_tag()
        if not tag["match"]:
            raise Refused(f"coder blob at tag differs from the pinned blob: {tag}; DEVIATIONS entry first")
    r = subprocess.run([sys.executable, str(A_SCRIPTS / "score_v1_12.py"), "--code", "--raw", str(raw_path),
                        "--coded", str(coded_dir)], capture_output=True, text=True, cwd=str(ROOT), timeout=3600)
    if r.returncode != 0:
        raise Refused(f"Paper A's --code failed: {r.stderr[-2000:]}")
    a_rec = json.loads((coded_dir / "coding_record_v1_12.json").read_text(encoding="utf-8"))
    rec = {"phase": PHASE_ID, "step": "coding (section 7 step 1) through Paper A's --code, unchanged",
           "raw": str(raw_path), "raw_sha256": sha256_file(raw_path), "paper_a_record": a_rec,
           "coded_utc": datetime.now(timezone.utc).isoformat()}
    (coded_dir / "coding_record_v1_29.json").write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    return rec


def build_arms(raw_records, mention_rows, probes, drop_ids=()):
    """Analysis set, as Paper A's build_analysis: deduplicated calls (Paper A's dedupe_calls), in the design, answered,
    served ID accepted, coded. P0 keyed by Paper A's CEP ID, P1 by the S_B CEP ID; C0 shared."""
    pmap = {p["probe_id"]: p for p in probes}
    coded, named = set(), collections.defaultdict(set)
    for r in mention_rows:
        coded.add(r["call_id"])
        if int(r["mentioned"]):
            named[r["call_id"]].add(r["brand"])
    calls = A.dedupe_calls([r for r in raw_records if r.get("call_id") not in set(drop_ids)])
    out = {"cep": {a: {} for a in ARMS}, "ctl": {}, "answered": collections.Counter(), "outside_design": [],
           "served_mismatch": [], "answered_not_coded": [], "design_calls": [], "google_replaced": False}
    for r in calls:
        cid, p = r["call_id"], pmap.get(r.get("probe_id"))
        if (p is None or r.get("model_requested") not in REQUESTED_IDS or r.get("run") not in (1, 2, 3)
                or (r.get("condition") or "S0") != "S0" or p["substrate"] != r.get("substrate")):
            out["outside_design"].append(cid)
            continue
        out["design_calls"].append(r)
        if r["model_requested"] == GEM4_REPL:
            out["google_replaced"] = True                 # Entry PL-4: records requested under the replacement exist
        if not A.is_answered(r):
            continue
        if not A.served_ok(r["model_requested"], r.get("served_model")):
            out["served_mismatch"].append({"call_id": cid, "requested": r["model_requested"],
                                           "served": r.get("served_model")})
            continue
        if cid not in coded:
            out["answered_not_coded"].append(cid)
            continue
        m, run, sub = slot(r["model_requested"]), int(r["run"]), p["substrate"]
        out["answered"][(m, p["arm"])] += 1
        if p["role"] == "CEP":
            key = p["paper_a_probe_id"] if p["arm"] == "P0" else p["cep_id"]
            out["cep"][p["arm"]][(sub, m, key, run)] = frozenset(named[cid])
        else:
            out["ctl"][(sub, m, run)] = frozenset(named[cid])
    return out


# ------------------------------------------------------------------ MC checks (section 4.5)
def mc_checks(arms, brands, designs, panel_of):
    per_model_arm = {f"{m}/{a}": arms["answered"][(m, a)] / CALLS_PER_ARM_MODEL for m in MODELS for a in ARMS}
    dropped = {a: sorted(m for m in MODELS if arms["answered"][(m, a)] / CALLS_PER_ARM_MODEL < MC_MODEL_MIN)
               for a in ARMS}
    total = sum(arms["answered"].values())            # every answered call of P0, P1 and C0 (C0 counted once)
    settings = A._acquire().SETTINGS
    dc = arms["design_calls"]
    trunc = {}
    for m in MODELS:
        mine = [r for r in dc if slot(r["model_requested"]) == m and A.is_answered(r)]
        k = sum(A._truncated(r) for r in mine)
        trunc[m] = {"answered": len(mine), "at_cap": k, "share": k / len(mine) if mine else NAN,
                    "flagged": bool(mine) and k / len(mine) > MC_TRUNC_FLAG}
    out = {"MC_Complete": {"answered": total, "expected": EXPECTED_TOTAL, "share": total / EXPECTED_TOTAL,
                           "passed": total / EXPECTED_TOTAL >= MC_COMPLETE_MIN, "per_model_arm": per_model_arm,
                           "dropped_per_arm": dropped,
                           "rule": "below 98% is reported and changes no verdict; a model below 90% of an arm's 210 "
                                   "CEP calls leaves every test of that arm (section 7)"},
           "MC_Served": {"excluded": len(arms["served_mismatch"]), "examples": arms["served_mismatch"][:10]},
           "MC_Settings": {"design_calls": len(dc), "with_recorded_settings": sum(r.get("settings") == settings for r in dc),
                           "passed": bool(dc) and all(r.get("settings") == settings for r in dc)},
           "MC_Truncation": trunc, "outside_design": len(arms["outside_design"]),
           "answered_not_coded": len(arms["answered_not_coded"]), "per_arm": {}}
    for a in ARMS:
        panel = panel_of(a)
        sizes = [len(v) for v in arms["cep"][a].values()]
        raw = {}
        cs, pi = cov_maps(arms["cep"][a], brands, designs[a]["ceps"], panel)
        for u, v in cs.items():
            if v is not None:
                raw[u] = A.raw_cov(arms["cep"][a], u[0], u[1], panel, designs[a]["ceps"][u[0]], k=2)
        out["per_arm"][a] = {
            "MC_ListLength": {"answers": len(sizes), "mean_registry_brands": float(np.mean(sizes)) if sizes else NAN,
                              "words_per_answer": _words(dc, a)},
            "MC_RegistryShare": A.mc_registry_share({"cep": arms["cep"][a]}, panel),
            "MC_Defunct": A.mc_defunct({"cep": arms["cep"][a]}, panel),
            "MC_Positive": A.mc_positive(raw, pi)}
    return out


def _words(design_calls, arm):
    w = [len((r.get("text") or "").split()) for r in design_calls if str(r.get("probe_id", "")).startswith(arm + "-")
         and A.is_answered(r)]
    return float(np.mean(w)) if w else NAN


# ------------------------------------------------------------------ sensitivities (section 7; never change a verdict)
COI_DISPLAY = {"v0.19": ["Denon"], "v0.20": ["Eucerin"], "v0.22": ["Bentley", "BMW", "Chevrolet"],
               "v0.23": ["Jack Daniel's"]}                                   # S4: Denon and the five agency-tie brands
SUPPLY_DISPLAY = {"v0.22": ["Tesla", "Hyundai"]}                          # S12 adds the two supply ties of section 10


def unit_keys(registry, names_by_sub):
    keys = []
    for sub, names in names_by_sub.items():
        inv = {v: k for k, v in registry[sub].items()}
        for n in names:
            if n not in inv:
                raise Refused(f"{n} not in the {sub} registry")
            keys.append((sub, inv[n]))
    return sorted(keys)


def _prim(cs0, cs1, rel0, rel1, csA=None, n_perm=A.N_PERM, centred=True, tie=True, gap_fals=None, cs0T=None,
          nT=None):
    """cs0T, nT (Entry PL-4): P0's map on the reduced panel and the models on it, when the Google slot is a
    replacement; the Retest column then compares Paper A with P0 on that panel and takes the drop rule's cap."""
    t = rho_t(cs0, cs1, SEEDS["H32b_Parallel"], "one", n_perm, 0, centred, tie)
    out = {"rho_S": t["rho_w"], "n": t["n"], "p": t.get("p_perm"), "H32b_Parallel": verdict_h4_bands(t)}
    e, d = delta_a(t["rho_w"], rel0, rel1)
    out.update(rel_P0=rel0, rel_P1=rel1, rho_exp=e, delta_a=d)
    su = {"P0": {"splits_meeting_n_floor": 64, "rel": rel0}, "P1": {"splits_meeting_n_floor": 64, "rel": rel1},
          "delta_a": d}
    out["H32b_SameUniverse"] = verdict_same_universe(out["H32b_Parallel"], su, gap_fals)
    if csA is not None:
        tt = rho_t(csA, cs0 if cs0T is None else cs0T, SEEDS["H32b_Retest"], "one", n_perm, 0, centred, tie)
        vT = verdict_h4_bands(tt)
        out.update(rho_T=tt["rho_w"], n_T=tt["n"], H32b_Retest=vT if nT is None else cap_reduced_panel(vT, nT))
    return out


def sensitivities(arm_ans, designs, brands, paper_a_ans, panel, doc, registry, flagged_ceps=(), sq=None,
                  n_perm=A.N_PERM, gap_fals=None, google_replaced=False):
    """S1 to S12 on the panel the drop rule left. Each block reports statistics and labels by the primary rules; a label
    differing from the main one is listed under 'changed'. rel~ is recomputed where the sensitivity changes the half
    maps (S2, S4, S5, S8, S10, S11, S12) and kept from the main analysis otherwise (S1, S3, S6, S7: section 7)."""
    rp = [m for m in panel if not (google_replaced and m == GEM4)]      # Entry PL-4: the Paper A columns' panel

    def maps(arm, pnl=None, **kw):
        ans = paper_a_ans if arm == "PaperA" else arm_ans[arm]
        ceps = designs["P0"]["ceps"] if arm == "PaperA" else designs[arm]["ceps"]
        return cov_maps(ans, brands, ceps, pnl or panel, **kw)[0]

    def rt_of(mm, **kw):
        """(Paper A's map, P0's map on the same panel, models on it) for a Retest column; unchanged unless the Google
        slot is a replacement."""
        if not google_replaced:
            return mm["PaperA"], None, None
        return maps("PaperA", rp, **kw), maps("P0", rp, **kw), len(rp)

    def keep_u(d, pred):
        return None if d is None else {u: v for u, v in d.items() if pred(u)}
    base = {a: maps(a) for a in ("P0", "P1", "PaperA")}
    baseRT = rt_of(base)
    baseRT_maps = {"P0": baseRT[1], "PaperA": baseRT[0]}
    su = doc["tests"]["H32b_SameUniverse"]
    rel0, rel1 = su["P0"]["rel"], su["P1"]["rel"]
    out = {}
    for f in A.FLOOR_SENS:
        m = {a: maps(a, floor=f) for a in base}
        rt = rt_of(m, floor=f)
        out[f"S1_floor_{f}"] = _prim(m["P0"], m["P1"], rel0, rel1, rt[0], n_perm, gap_fals=gap_fals, cs0T=rt[1],
                                     nT=rt[2])
    m = {a: maps(a, null="equal") for a in base}
    rt = rt_of(m, null="equal")
    r = [split_rel(arm_ans[a], brands, designs[a], panel, True, null="equal")["rel"] for a in ARMS]
    out["S2_equal_weight_null"] = _prim(m["P0"], m["P1"], r[0], r[1], rt[0], n_perm, gap_fals=gap_fals, cs0T=rt[1],
                                        nT=rt[2])
    out["S3_uncentred"] = _prim(base["P0"], base["P1"], rel0, rel1, baseRT[0], n_perm, centred=False,
                                gap_fals=gap_fals, cs0T=baseRT[1], nT=baseRT[2])

    def without(keys, name):
        drop = set(keys)
        keep = {(c, b) for c in brands for b in brands[c]} - drop
        rr = [split_rel(arm_ans[a], brands, designs[a], panel, True, keep=keep)["rel"] for a in ARMS]
        out[name] = dict(_prim(*[{u: v for u, v in base[a].items() if u not in drop} for a in ("P0", "P1")], rr[0], rr[1],
                               keep_u(baseRT[0], lambda u: u not in drop), n_perm, gap_fals=gap_fals,
                               cs0T=keep_u(baseRT[1], lambda u: u not in drop), nT=baseRT[2]),
                         units_removed=[list(k) for k in sorted(drop)])
    coi = unit_keys(registry, COI_DISPLAY)
    without(coi, "S4_without_COI_brands")
    s5 = {}
    for cat in A.CATS:
        keys = [(cat, b) for b in brands.get(cat, [])]
        drop = set(keys)
        keep = {(c, b) for c in brands for b in brands[c]} - drop
        rr = [split_rel(arm_ans[a], brands, designs[a], panel, True, keep=keep)["rel"] for a in ARMS]
        s5[cat] = _prim(*[{u: v for u, v in base[a].items() if u[0] != cat} for a in ("P0", "P1")], rr[0], rr[1],
                        keep_u(baseRT[0], lambda u: u[0] != cat), n_perm, gap_fals=gap_fals,
                        cs0T=keep_u(baseRT[1], lambda u: u[0] != cat), nT=baseRT[2])
    out["S5_leave_one_category_out"] = {"per_left_out_category": s5, "range": {
        k: [min(v[k] for v in s5.values() if _finite(v[k])), max(v[k] for v in s5.values() if _finite(v[k]))]
        if any(_finite(v[k]) for v in s5.values()) else None for k in ("rho_S", "rho_T", "delta_a")}}
    raw = {}
    for a in ("P0", "P1", "PaperA"):
        ans = paper_a_ans if a == "PaperA" else arm_ans[a]
        ceps = designs["P0"]["ceps"] if a == "PaperA" else designs[a]["ceps"]
        raw[a] = {u: A.raw_cov(ans, u[0], u[1], panel, ceps[u[0]], k=2) for u, v in base[a].items() if v is not None}
    rawT = None
    if google_replaced:
        rawT = {a: {u: A.raw_cov(paper_a_ans if a == "PaperA" else arm_ans[a], u[0], u[1], rp,
                                 (designs["P0"] if a == "PaperA" else designs[a])["ceps"][u[0]], k=2)
                    for u, v in baseRT_maps[a].items() if v is not None} for a in ("P0", "PaperA")}
    out["S6_raw_cov_k2"] = _prim(raw["P0"], raw["P1"], rel0, rel1, raw["PaperA"] if rawT is None else rawT["PaperA"],
                                 n_perm, gap_fals=gap_fals, cs0T=None if rawT is None else rawT["P0"],
                                 nT=baseRT[2])
    if flagged_ceps:
        ceps1 = {s: [c for c in designs["P1"]["ceps"][s] if c not in set(flagged_ceps)] for s in designs["P1"]["ceps"]}
        tab = A.coverage_table(arm_ans["P1"], brands, ceps1, panel, "rasch")
        cs1 = {u: A.cov_star(tab, u[0], u[1], panel, len(ceps1[u[0]]))["cov_star"]
               for u in sorted({(s, b) for (s, b, _m) in tab})}
        out["S7_without_flagged_SB_CEPs"] = dict(_prim(base["P0"], cs1, rel0, rel1, None, n_perm, gap_fals=gap_fals),
                                                 removed=sorted(flagged_ceps),
                                                 floors={s: len(v) for s, v in ceps1.items()})
    else:
        out["S7_without_flagged_SB_CEPs"] = {"removed": [], "note": "no S_B CEP flagged; same as the main analysis"}
    if sq is not None:
        out["S8_SQ_both_sides"] = dict(sq, **sq["verdicts"])      # labels at top level, so 'changed' sees them
    out["S9_split0_only"] = _prim(base["P0"], base["P1"], su["P0"]["split0_rel"], su["P1"]["split0_rel"], None, n_perm,
                                  gap_fals=gap_fals)
    rl = [split_rel(arm_ans[a], brands, designs[a], panel, False)["rel"] for a in ARMS]
    s10 = _prim(base["P0"], base["P1"], rl[0], rl[1], baseRT[0], n_perm, tie=False, gap_fals=gap_fals, cs0T=baseRT[1],
                nT=baseRT[2])
    out["S10_as_locked_ranking"] = s10
    keepS = set(tie_pair(base["P0"], base["P1"])[0])
    rr = [split_rel(arm_ans[a], brands, designs[a], panel, True, keep=keepS)["rel"] for a in ARMS]
    out["S11_rel_on_rho_S_units"] = dict(_prim(base["P0"], base["P1"], rr[0], rr[1], None, n_perm, gap_fals=gap_fals),
                                         units=len(keepS))
    without(coi + unit_keys(registry, SUPPLY_DISPLAY), "S12_without_section10_brands")
    main = doc["verdicts"]
    changed, tie_sensitive, coding_sensitive = [], [], []
    for name, r in out.items():
        blocks = r.get("per_left_out_category", {}).items() if name.startswith("S5") else [(None, r)]
        for sub, rr_ in blocks:
            for k in ("H32b_Parallel", "H32b_SameUniverse", "H32b_Retest", "H32b_Sep_Naming", "H32b_Sep_Presence"):
                if k in rr_ and rr_[k] != main.get(k) and not (k == "H32b_SameUniverse" and main.get(k) == "DESCRIPTIVE"):
                    changed.append({"sensitivity": name if sub is None else f"{name}/{sub}", "test": k,
                                    "main": main.get(k), "here": rr_[k]})
                    if name.startswith("S10"):
                        tie_sensitive.append(k)
                    if name.startswith("S8"):
                        coding_sensitive.append(k)
    out["changed"] = changed
    out["tie_sensitive"] = sorted(set(tie_sensitive))
    out["coding_sensitive"] = sorted(set(coding_sensitive))
    out["panel"] = panel
    return out


# ------------------------------------------------------------------ descriptives (section 7; no verdicts)
def descriptives(arms, designs, brands, doc, panel, n_perm=A.N_PERM):
    out = {}
    cache = doc["_cs"]
    cs0, cs1 = cache[(tuple(panel), "P0")][0], cache[(tuple(panel), "P1")][0]
    per = {}
    for cat in A.CATS:
        keys = sorted(u for u in cs0 if u[0] == cat and _finite(cs0[u]) and _finite(cs1.get(u)))
        if len(keys) >= 3:
            x, y, _ = tie_pair({k: cs0[k] for k in keys}, {k: cs1[k] for k in keys})
            kk = sorted(x)
            per[cat] = {"n": len(kk), "rho_w": A.rho_w(np.array([x[k] for k in kk]), np.array([y[k] for k in kk]),
                                                       np.array([cat] * len(kk))) if len(kk) >= 3 else None}
        else:
            per[cat] = {"n": len(keys), "rho_w": None}
    out["rho_S_per_category"] = per
    two = [m for m in panel if m != GPT6]
    if len(two) >= 2:
        a0 = cov_maps(arms["cep"]["P0"], brands, designs["P0"]["ceps"], two)[0]
        a1 = cov_maps(arms["cep"]["P1"], brands, designs["P1"]["ceps"], two)[0]
        t = rho_t(a0, a1, SEEDS["H32b_Parallel"], "one", n_perm, 0)
        out["rho_S_without_GPT6_Astra"] = {"panel": two, "rho_w": t["rho_w"], "n": t["n"]}
    pm = {}
    for m in panel:
        maps = []
        for a in ARMS:
            tab = A.coverage_table(arms["cep"][a], brands, designs[a]["ceps"], [m], "rasch")
            maps.append({u: A.cov_star(tab, u[0], u[1], [m], SINGLE_RUN_FLOOR, min_models=1)["cov_star"]
                         for u in sorted({(s, b) for (s, b, _m) in tab})})
        t = rho_t(maps[0], maps[1], SEEDS["H32b_Parallel"], "one", 0, 0)
        pm[m] = {"rho_w_P0_P1": t["rho_w"], "n": t["n"], "floor": SINGLE_RUN_FLOOR}
    out["per_model_rho_P0_P1"] = pm
    rs = {}
    for a in ARMS:
        by_run = {}
        for run in A.RUNS:
            sub_ans = {k: v for k, v in arms["cep"][a].items() if k[3] == run}
            tab = A.coverage_table(sub_ans, brands, designs[a]["ceps"], panel, "rasch")
            by_run[run] = {u: A.cov_star(tab, u[0], u[1], panel, SINGLE_RUN_FLOOR)["cov_star"]
                           for u in sorted({(s, b) for (s, b, _m) in tab})}
        vals = [rho_t(by_run[i], by_run[j], 0, "one", 0, 0)["rho_w"] for i, j in ((1, 2), (1, 3), (2, 3))]
        vals = [v for v in vals if _finite(v)]
        rs[a] = {"pairs": vals, "median": float(np.median(vals)) if vals else None, "floor": SINGLE_RUN_FLOOR}
    out["run_split_reliability"] = rs
    jac = {}
    for a in ARMS:
        d = designs[a]
        vals = collections.defaultdict(list)
        for sub in d["ceps"]:
            for w in A.W_TYPES:
                ca = [c for c in d["half"]["A"][sub] if d["w"][c] == w][0]
                cb = [c for c in d["half"]["B"][sub] if d["w"][c] == w][0]
                for m in panel:
                    for run in A.RUNS:
                        x, y = arms["cep"][a].get((sub, m, ca, run)), arms["cep"][a].get((sub, m, cb, run))
                        if x is not None and y is not None:
                            j = A.jaccard(x, y)
                            if j is not None:
                                vals[w].append(j)
        jac[a] = {w: float(np.mean(v)) if v else None for w, v in vals.items()}
    out["per_w_jaccard_A_vs_B"] = jac
    # r2 (review R43 NB1): the optional comparison with v1.26's W0 is dropped; v1.26 was scored on Dec 5, and whether
    # to vendor its unit table would be a choice made with its result known. No v1.26 output is read by this kit.
    return out


# ------------------------------------------------------------------ VOID checks (section 4.4)
def coverage_of_probes(arms, designs, panel):
    """Per arm: CEPs lacking an answered run from at least two of the panel's models."""
    lacking = {}
    for a in ARMS:
        seen = collections.defaultdict(set)
        for (sub, m, cep, _run) in arms["cep"][a]:
            if m in panel:
                seen[cep].add(m)
        allc = [c for s in designs[a]["ceps"] for c in designs[a]["ceps"][s]]
        lacking[a] = sorted(c for c in allc if len(seen.get(c, ())) < 2)
    return lacking


def void_checks(set_doc, raw, arms, designs, set_anchor=None, guard_log=None, w_p4=None):
    v = {}
    v["a_set_building_failed"] = (set_doc or {}).get("status") != "complete"
    first = min((datetime.fromisoformat(r["started_utc"]) for r in raw if r.get("started_utc")), default=None)
    anchored = (set_anchor or {}).get("osf_verified_utc")
    anchored = datetime.fromisoformat(anchored) if anchored else None
    v["b_call_before_anchors"] = bool(first and (anchored is None or first < anchored))
    v["c_no_collection"] = not raw                     # no collection call was sent in either window
    lacking = coverage_of_probes(arms, designs, PANEL_N3)
    short = any(lacking[a] for a in ARMS)
    v["d_probe_file_mismatch"] = bool(w_p4 and w_p4["drop_call_ids"] and short)
    stops = [e for e in (guard_log or []) if e.get("event") == "stopped" and ("CAP" in str(e.get("reason"))
                                                                              or "PAUSED" in str(e.get("reason")))]
    v["e_stopped_before_coverage"] = bool(stops and short)
    v["probes_lacking_two_models"] = lacking
    v["void"] = any(v[k] for k in ("a_set_building_failed", "b_call_before_anchors", "c_no_collection",
                                   "d_probe_file_mismatch", "e_stopped_before_coverage"))
    v["note"] = "(f) a parity gate W-P0 to W-P3 that cannot be restored stops scoring before this check (Refused)"
    return v


def _clean(o):
    if isinstance(o, dict):
        return {(k if isinstance(k, str) else "|".join(map(str, k))): _clean(v) for k, v in o.items()
                if k not in ("_cs", "_split_prepared", "_prepared")}
    if isinstance(o, (list, tuple)):
        return [_clean(v) for v in o]
    if isinstance(o, float) and not math.isfinite(o):
        return None
    if isinstance(o, np.floating):
        return _clean(float(o))
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    return o


# ------------------------------------------------------------------ scoring (section 7)
def _read_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8")) if p and Path(p).exists() else None


def score(raw_path, coded_dir, out_dir, n_perm=A.N_PERM, n_boot=A.N_BOOT, probes_path=PROBES_PATH, set_path=SET_PATH,
          coded_sq_dir=None, guard_log_path=None, set_anchor_path=None, locked_h32=True, n_boot_delta=N_BOOT_DELTA):
    raw_path, coded_dir, out_dir = Path(raw_path), Path(coded_dir), Path(out_dir)
    raw = A.read_jsonl(raw_path)
    rec = json.loads((coded_dir / "coding_record_v1_29.json").read_text(encoding="utf-8"))
    if rec["raw_sha256"] != sha256_file(raw_path):
        raise Refused("the coded files were made from a different raw file (SHA-256 differs): code again first")
    set_doc = _read_json(set_path)
    g3 = parity_w_p3(coded_dir)
    if not g3["pass"]:
        raise Refused(f"W-P3 failed: {json.dumps(_clean(g3))[:1500]}")
    w4 = parity_w_p4(raw, probes_path, (set_doc or {}).get("probes_sha256"))
    probes = load_probes(probes_path)
    designs = designs_from_probes(probes)
    rows, registry = A.read_coded(coded_dir)
    pa_ans, brands, _ = paper_a_inputs()
    arms = build_arms(raw, rows, probes, drop_ids=w4["drop_call_ids"])
    panel_of = lambda a: _panel(dropped, a)   # noqa: E731
    dropped = {}
    mc = mc_checks(arms, brands, designs, lambda a: PANEL_N3)
    dropped = mc["MC_Complete"]["dropped_per_arm"]
    gap_fals = GAP_FALS
    doc = analyse(arms["cep"], designs, brands, pa_ans, p_map(), arms["ctl"], n_perm, n_boot, dropped, True,
                  locked_h32=locked_h32, gap_fals=gap_fals, mode=SAME_UNIVERSE_MODE,
                  google_replaced=arms["google_replaced"])
    doc["simulation_acceptance"] = ((_read_json(SIM_PATH) or {}).get("acceptance") or {}).get("mode")
    if n_boot_delta != N_BOOT_DELTA and "bootstrap" in doc["tests"]["H32b_SameUniverse"]:
        doc["tests"]["H32b_SameUniverse"]["bootstrap_note"] = f"draws reduced to {n_boot_delta} (tests only)"
    doc["parity_gates"] = {"W-P3": g3, "W-P4": w4}
    doc["MC"] = mc
    flagged = sorted(set((set_doc or {}).get("mc_overlap_flagged", [])) | set((set_doc or {}).get("mc_leak_flagged", []))
                     | set((set_doc or {}).get("same_situation_flagged", [])))
    sq = None
    if coded_sq_dir is not None and Path(coded_sq_dir).exists():
        sq = sq_block(raw_path, coded_sq_dir, probes, designs, panel_of("P1"), n_perm, gap_fals)
    pan = doc["panels_used"]["H32b_Parallel"]
    doc["sensitivities"] = sensitivities(arms["cep"], designs, brands, pa_ans, pan, doc, registry, flagged, sq, n_perm,
                                         gap_fals, google_replaced=arms["google_replaced"])
    doc["descriptives"] = descriptives(arms, designs, brands, doc, pan, n_perm)
    doc["descriptives"]["set_record"] = {k: (set_doc or {}).get(k) for k in
                                         ("mc_setrules_agreement", "mc_overlap", "mc_leak", "same_situation",
                                          "automotive_supply_tie_flags", "calls", "rounds")}
    doc["VOID"] = void_checks(set_doc, raw, arms, designs, _read_json(set_anchor_path),
                              A.read_jsonl(guard_log_path) if guard_log_path and Path(guard_log_path).exists() else [], w4)
    if doc["VOID"]["void"]:
        doc["verdicts"]["study"] = "VOID"
    doc["environment"] = environment()
    doc["inputs"] = {"raw": str(raw_path), "raw_sha256": sha256_file(raw_path), "raw_lines": len(raw),
                     "probes_sha256": sha256_file(probes_path), "n_perm": n_perm, "n_boot": n_boot,
                     "scorer_sha256": sha256_file(Path(__file__))}
    out_dir.mkdir(parents=True, exist_ok=True)
    units = sorted({u for (_p, _a), (cs, _pi) in doc["_cs"].items() for u in cs})
    cols = [(tuple(pan), "P0"), (tuple(pan), "P1"), (tuple(doc["panels_used"].get("H32b_Retest", pan)), "PaperA")]
    with open(out_dir / "v129_unit_table.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["substrate", "brand", "cov_star_P0", "cov_star_P1", "cov_star_PaperA", "P1_minus_P0"])
        for u in units:
            vals = [doc["_cs"].get(c, ({}, {}))[0].get(u) for c in cols]
            diff = vals[1] - vals[0] if vals[0] is not None and vals[1] is not None else None
            w.writerow(list(u) + ["" if v is None else f"{v:.10g}" for v in vals + [diff]])
    clean = _clean(doc)
    (out_dir / "v129_verdicts.json").write_text(json.dumps(clean, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return clean


def _sim_edge():
    d = _read_json(SIM_PATH)
    e = ((d or {}).get("acceptance") or {}).get("chosen_falsified_edge")
    return float(e) if e is not None else GAP_FALS


def _sim_mode():
    d = _read_json(SIM_PATH)
    return ((d or {}).get("acceptance") or {}).get("mode") or SAME_UNIVERSE_MODE


def sq_block(raw_path, coded_sq_dir, probes, designs, panel, n_perm, gap_fals):
    """S8: both sides corrected (S-Q coded P0 / P1, Paper A's S-Q coded answers, S-Q P); benchmark v1.19 S-Q 0.429."""
    rows, _reg = A.read_coded(coded_sq_dir)
    raw = A.read_jsonl(raw_path)
    arms = build_arms(raw, rows, probes)
    pa_sq, brands, _ = paper_a_inputs(A_SQ_DIR / "coded_SQ")
    d = analyse(arms["cep"], designs, brands, pa_sq, p_map(A_SQ_DIR / "v112_unit_table_SQ.csv"), arms["ctl"], n_perm, 0,
                None, True, with_boot=False, gap_fals=gap_fals, mode=SAME_UNIVERSE_MODE,
                google_replaced=arms["google_replaced"])
    bench = json.loads((A_SQ_DIR / "v119_verdicts_SQ.json").read_text(encoding="utf-8"))["H32_SetSampling"]
    return {"verdicts": d["verdicts"], "rho": {k: (v.get("rho_w") if isinstance(v, dict) and "rho_w" in v else None)
                                               for k, v in d["tests"].items()},
            "delta_a": d["tests"]["H32b_SameUniverse"]["delta_a"], "benchmark_v119_SQ_rel": bench["rel_median"],
            "benchmark_v119_rel": 0.4591821036556353}


# ------------------------------------------------------------------ real run (refuses before the lock)
def _git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True).stdout.strip()


def exactly_once_guard():
    for p in (SCORED_ONCE_PATH, VERDICTS_PATH):
        if p.exists():
            raise Refused(f"{p.name} exists: v1.29 is scored exactly once (X9); any re-run needs a DEVIATIONS entry")


def prereg_tag_guard():
    if PREREG_TAG not in _git("ls-remote", "--tags", "origin", PREREG_TAG):
        raise Refused(f"tag {PREREG_TAG} is not on origin: nothing is scored before the lock")


def run_real():
    prereg_tag_guard()
    exactly_once_guard()
    for g in (parity_w_p0(), parity_w_p1(), parity_w_p2()):
        if not g["pass"]:
            raise Refused(f"{g['gate']} failed: {g}")
    if not (CODED_DIR / "coding_record_v1_29.json").exists():
        raise Refused("code the raw file first (--code)")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    SCORED_ONCE_PATH.write_text(json.dumps({"phase": PHASE_ID, "commit": _git("rev-parse", "HEAD"),
                                            "started_utc": datetime.now(timezone.utc).isoformat(),
                                            "raw_sha256": sha256_file(RAW_PATH), "environment": environment()},
                                           indent=2) + "\n")
    return score(RAW_PATH, CODED_DIR, OUT_DIR, coded_sq_dir=CODED_SQ_DIR,
                 guard_log_path=V129 / "data/v129_guard_log.jsonl", set_anchor_path=V129 / "postlock/set_anchor_v1_29.json")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parity", metavar="OUT", help="W-P0 to W-P2 on Paper A's locked data (no new data), written to OUT")
    ap.add_argument("--code", action="store_true", help="code the raw file (and its S-Q copy) with Paper A's coder")
    ap.add_argument("--synthetic", metavar="DIR", help="score DIR/v129_raw.jsonl with DIR/coded and DIR/probes_v1_29.jsonl "
                    "into DIR/_score (tests; never the real record)")
    ap.add_argument("--run", action="store_true", help="the one real scoring run (refuses before the lock)")
    ap.add_argument("--draws", type=int, default=None, help="permutation/bootstrap draws (tests only)")
    a = ap.parse_args()
    if a.parity:
        doc = {"phase": PHASE_ID, "utc": datetime.now(timezone.utc).isoformat(), "environment": environment(),
               "gates": [parity_w_p0(), {k: v for k, v in parity_w_p1().items()}, parity_w_p2(), parity_w_p3()]}
        Path(a.parity).write_text(json.dumps(_clean(doc), indent=1) + "\n", encoding="utf-8")
        print(json.dumps([{"gate": g["gate"], "pass": g["pass"]} for g in doc["gates"]]))
    elif a.code:
        rec = run_code(RAW_PATH, CODED_DIR)
        sq = quote_mapped_copy(RAW_PATH, V129 / "data/v129_raw_SQ.jsonl")
        run_code(V129 / "data/v129_raw_SQ.jsonl", CODED_SQ_DIR, check_tag=False)
        print(json.dumps({"coded": rec["paper_a_record"].get("answered_calls_coded"), "sq": sq}))
    elif a.synthetic:
        d = Path(a.synthetic)
        if (d / "v129_raw.jsonl").resolve() == RAW_PATH.resolve():
            raise Refused("--synthetic never scores the real record")
        n = a.draws or A.N_PERM
        doc = score(d / "v129_raw.jsonl", d / "coded", d / "_score", n_perm=n, n_boot=n, probes_path=d / "probes_v1_29.jsonl",
                    set_path=d / "parallel_set_v1_29.json", coded_sq_dir=(d / "coded_SQ") if (d / "coded_SQ").exists() else None,
                    locked_h32=False)
        print(json.dumps(doc["verdicts"]))
    elif a.run:
        doc = run_real()
        print(json.dumps(doc["verdicts"]))
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
