#!/usr/bin/env python3
"""
score_aias_4_0.py - AIAS(TM) 4.0 release scorer: calibration of four scores (section 4), four-score dissociation
(section 5), the mechanical class (section 6.2), sensitivities and S-Q (section 10), checks (section 11.2).

STATUS: written BEFORE the lock against pre-registration r0 (osf/aias_4_0/prereg/PRE_REGISTRATION_aias_4_0.md at
1f4f107, DRAFT) and TESTED ON SYNTHETIC DATA ONLY. No statistic of the release has been computed on real data.
Refs and paths marked [r1] are fixed at r1 (section 16); until then they name the expected locations.
The pre-registration prose is authoritative; where it is silent the choice is listed in SCORER_NOTES.

Modes (section 11.3; each runs once and refuses to overwrite its output):
  --calibration   -> osf/aias_4_0/outputs/aias_4_0_calibration.json   (section 4: 8 candidates, K1_4-K3_4, selection)
  --dissociation  -> osf/aias_4_0/outputs/aias_4_0_dissociation.json  (section 5 primary, G4 rows, class,
                     section 10.1 sensitivities, section 10.2 S-Q, descriptives D1-D4: one run)
  --class         -> osf/aias_4_0/outputs/aias_4_0_class.json         (section 6.2 / 11.4: class, HEADLINE,
                     REPORT_HEADLINE and W1 from the two outputs above; no new statistic)
Every mode first runs MQ_Lock, MQ_Gate (GB from v1.22's Stage 1 output must equal PASS), the AIAS 3.0 data-lock
check (G5), MQ_Inputs (every input via `git show`, logged with commit, blob and SHA-256), MQ_Join and MQ_Parity;
MQ_Blind labels, never halts.

LOCKED CODE (imported unchanged; nothing vendored). Each module is read with `git show REF:PATH` from this
repository, its git blob checked against the pin below, and executed as a module (load_locked):
  score_v1_12.py            v1.12-prereg-r1   blob 11cded95  rho_w (centred), paired, perm_p, bootstrap, bands, floor
  score_v1_13.py            07d0e6c           blob 7ac062d9  G* (brand_stats, build_answers, ...), H6's rho_w
  score_aias_6_0_preview.py aias-6-0-preview-prereg-r1 blob 2fdc2205  i_test (R_adj form), ORDER, Reader,
                                              verify_manifest, git helpers
  score_v1_10.py, score_v1_14.py  (v1.10-prereg-r2, v1.14-prereg-r2): the Preview's own imports
v1.9 (score_v1_9.py): its K1-K3 rules and FLOOR/SHRINK/ADD/MOD forms are transcribed (N3), not imported.

SCORER_NOTES (choices where r0 is silent; none changes a test, band, floor, seed or rule; each is listed for r1)
 N1  Unit key = (substrate "v0.19".."v0.23", brand) as v1.12's unit table writes it; v1.13 units mapped through the
     coder_key column of its brand_domains file at 07d0e6c (as the Preview, its N1).
 N2  rho_w = score_v1_12.rho_w (centred) on score_v1_12.paired (categories with < 5 units dropped); n floor =
     score_v1_12.below_n_floor (30 units, 3 categories); permutation = score_v1_12.perm_p (second variable
     permuted within category, two-sided); bootstrap = score_v1_12.bootstrap (95% percentile, 10,000 draws).
 N3  v1.9's constraints() is not imported: it uses v0.41's uncentred rho without the >= 5 rule and tests one pair.
     K1_4/K3_4 are transcribed with r0 section 2's rho_w. A constraint whose rho is not finite fails (v1.9's rule).
     No n floor is applied to K1_4-K3_4 (v1.9 had none).
 N4  K1_4's "AIAS 3.0's K1_3 for the Coverage member": |rho_w(Cov_cand, P)| <= 0.50 and |rho_w(Cov_cand, C*)| <= 0.50.
 N5  "Cov* as AIAS 3.0 selected": the low-count member (FLOOR or SHRINK) of AIAS 3.0's selected candidate when
     3.0's calibration selected one, else FLOOR (v1.12's rated Cov*, 3.0 section 4.2). Cov*_mid is not used.
 N6  SHRINK for G*: G*_u = 100 o/g for units with a D_b and g >= 1; G_bar_c = 100 sum(o)/sum(g) over the category's
     units with a D_b (g = 0 adds nothing); w = g/(g + 6). Units without a D_b or with g = 0: NOT RATED. At t5 the
     same with t5's g and o and t5's G_bar_c.
 N7  Selection criterion rho_w(A_t4, A_t5+) on the pairwise-complete set of the 112 units (A_t5+ is undefined where
     P_t5 is). C*_t5 = 100 (1 - phi_t5_S0 / 9) when the partition is "defined", 100 when "saturated", else NOT RATED,
     rated only with >= 6 t5 N3 S0 mentions (v1.13 N13/N16 rule). A passing candidate whose criterion is not finite
     cannot be selected; if no passing candidate has a finite criterion, the outcome is CANDIDATE COMPOSITE with
     selected = null and the reason.
 N8  Seed 404010 (calibration bootstrap) bootstraps K2_4's rho_w(A, P) for each candidate; 404011 bootstraps the
     selection criterion; 404020 bootstraps the three U4 pairwise rows. All report-only.
 N9  H4_G_Joint = the Preview's i_test (target G, predecessors [P, C, Cov]) with its seed table patched to 404001
     for the call only. The I-test is always on centred ranks (the Preview's own rule), so SB changes only the
     pairwise rows.
 N10 H4_G_Cov_U4 is carried from v1.13 H6 when U4's entering units equal H6's (v1.13's paired set of G* and
     Cov*_N3): the release's rho_w must equal H6's within 1e-9 (else halt) and the verdict is H6's.
 N11 G4 rows: the Preview's results `descriptive_marginal_pairs` with G; if the Preview put G into K, its S-tests
     with G (and I_tests.G, status.G) are read instead (r0 section 5.4 [OPEN]). Only rows against P, C, Cov enter
     the class rule.
 N12 Sensitivities recompute H4_G_Joint and the three U4 rows themselves (no carried verdict; no bootstrap) with
     their seed (404030-404038 in section 10.1's order; 404039 unused) and print the class under each; SC uses
     404033 for every category; SI uses 404036 for both floors. An input a sensitivity needs that does not exist
     is reported "not computed" with the reason.
 N13 S-Q (section 10.2): G*_t4 is recomputed with v1.13's functions from v0.45's t4 S-Q coded tables (they hold
     S1 rows: read-only row count at 47f1748, 2026-11-26); P, C*, Cov* S-Q from AIAS 3.0's S-Q profile [r1].
     The dissociation is recomputed on the S-Q set with the primary seeds; a changed label is "coding-sensitive".
     The fallback count (S1 answers naming Paula's Choice or L'Oreal Paris only with U+2019/U+2018) is always
     printed.
 N14 MQ_Parity (c): AIAS 3.0's P, C*, Cov* (FLOOR) equal v1.12's unit table (P_comparator, C_star_comparator,
     cov_star) within 1e-9, rated flags identical. Halts write a record to outputs/halts/ before exiting.
 N15 G5: AIAS 3.0's class is read from its dissociation output [r1]; class C refuses every mode.
 N16 MQ_Blind: every file under outputs/ committed at HEAD must first appear after the tag's date; else the
     run's statistics carry "exploratory (MQ_Blind)" and the run says a DEVIATIONS entry is due (no halt).
"""
from __future__ import annotations

import argparse
import contextlib
import copy
import csv
import hashlib
import io
import json
import math
import re
import subprocess
import sys
import tempfile
import types
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
PHASE_ID = "AIAS 4.0"
PREREG_TAG = "aias-4-0-prereg-r1"
NAN = float("nan")


class Halt(RuntimeError):
    """A check of section 11.2 failed (exit 2)."""


class Refused(Halt):
    """The run may not start: gate, lock, data-lock order or overwrite (exit 3)."""


# ===========================================================================
# Locked code, imported from git at pinned blobs (nothing vendored)
# ===========================================================================
LOCKED_CODE = {
    "score_v1_10": {"ref": "v1.10-prereg-r2", "path": "scripts/score_v1_10.py",
                    "blob": "0f8b981b2895a325b50629c85f8e0e6ce8e876f5"},
    "score_v1_14": {"ref": "v1.14-prereg-r2", "path": "scripts/score_v1_14.py",
                    "blob": "7aeb18316a23c699a0a6a4358e52ab09f9546ca9", "deps": ("score_v1_10",)},
    "score_aias_6_0_preview": {"ref": "aias-6-0-preview-prereg-r1",
                               "path": "osf/aias_6_0_preview/scripts/score_aias_6_0_preview.py",
                               "blob": "2fdc2205e0865d2eb6c6710dbea446ba9bfd7cc1",
                               "deps": ("score_v1_10", "score_v1_14")},
    "score_v1_12": {"ref": "v1.12-prereg-r1", "path": "osf/methodology/v1_12/scripts/score_v1_12.py",
                    "blob": "11cded95437fd2ed30c1cdf1120b23a5a3cebe2d"},
    "score_v1_13": {"ref": "07d0e6c", "path": "osf/methodology/v1_13/scripts/score_v1_13.py",
                    "blob": "7ac062d998fb7f3c3c38d8138af7bab041b2ab58"},
}
LOADED: dict = {}


def _blob_sha1(b: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def load_locked(name: str, root: Path = ROOT):
    """Execute a locked module from `git show REF:PATH` after checking its blob against the pin."""
    if name in LOADED:
        return sys.modules[name]
    spec = LOCKED_CODE[name]
    for dep in spec.get("deps", ()):
        load_locked(dep, root)
    r = subprocess.run(["git", "-C", str(root), "show", f"{spec['ref']}:{spec['path']}"], capture_output=True)
    if r.returncode != 0:
        raise Halt(f"locked code not readable: {spec['ref']}:{spec['path']}")
    b = r.stdout
    if _blob_sha1(b) != spec["blob"]:
        raise Halt(f"locked code {name} at {spec['ref']} is blob {_blob_sha1(b)}, pinned {spec['blob']}")
    mod = types.ModuleType(name)
    mod.__file__ = str(root / spec["path"])
    sys.modules[name] = mod
    try:
        exec(compile(b, f"{spec['ref']}:{spec['path']}", "exec"), mod.__dict__)
    except BaseException:
        sys.modules.pop(name, None)
        raise
    commit = subprocess.run(["git", "-C", str(root), "rev-parse", f"{spec['ref']}^{{commit}}"],
                            capture_output=True, text=True).stdout.strip()
    LOADED[name] = {"ref": spec["ref"], "commit": commit, "path": spec["path"], "git_blob": spec["blob"],
                    "sha256": hashlib.sha256(b).hexdigest()}
    return mod


V12 = load_locked("score_v1_12")
V13 = load_locked("score_v1_13")
P6 = load_locked("score_aias_6_0_preview")

# ===========================================================================
# Constants (section cited)
# ===========================================================================
N_PERM, N_BOOT = 10_000, 10_000                                  # section 2
PARITY_TOL = 1e-9                                                # section 3
SEP_CONF, SEP_FALS = 0.30, 0.50                                  # section 2 bands
KAPPA_G = 6                                                      # section 4.3 SHRINK (the floor's own count)
FLOOR_G = 6                                                      # section 4.2 (v1.13 g_b >= 6)
K1_MAX, K2_MAX, K3_SLACK, TIE = 0.50, 0.95, 5.0, 0.01            # sections 4.4, 4.5 (v1.9)
C_STAR_DIVISOR, C_STAR_MIN_MENTIONS = 9.0, 6                     # N7 (v1.13 N13; v1.9 rule, M = 3)
SEEDS = {"H4_G_Joint": 404001, "H4_G_P_U4": 404002, "H4_G_C_U4": 404003, "H4_G_Cov_U4": 404004,
         "calibration_bootstrap": 404010, "calibration_selection_bootstrap": 404011,
         "dissociation_bootstrap": 404020}                       # section 2
SENS_ORDER = ["SA", "S-COI", "SB", "SC", "SG", "SH", "SI", "SJ", "SK"]   # section 10.1, in order
SENS_SEEDS = {s: 404030 + i for i, s in enumerate(SENS_ORDER)}           # 404030-404038
LOW_RULES, COV_RULES, FORMS = ("FLOOR", "SHRINK"), ("SEL", "ALT"), ("ADD4", "MOD4")
CANDIDATE_ORDER = [(lo, cv, fm) for lo in LOW_RULES for cv in COV_RULES for fm in FORMS]   # 2 x 2 x 2 = 8
SIMPLICITY = {"FLOOR": 0, "SHRINK": 1, "SEL": 0, "ALT": 1, "ADD4": 0, "MOD4": 1}           # section 4.5 ties
GB_PASS = "PASS"
DENON = ("v0.19", "Denon")
COI_UNITS = [DENON, ("v0.22", "Chevrolet"), ("v0.22", "BMW"), ("v0.22", "Bentley"), ("v0.23", "Jack Daniel's"),
             ("v0.20", "Eucerin")]                               # section 15 / S-COI  [r1: keys checked by MQ_Join]
CODER_SUB = {"v19": "v0.19", "v20": "v0.20", "v21": "v0.21", "v22": "v0.22", "v23": "v0.23"}
N_UNITS = 112
GEMINI = "gemini-4-argon"
SQ_NAMES = {"Paula's Choice": re.compile(r"paula[’‘]s choice", re.I),
            "L'Oréal Paris": re.compile(r"l[’‘]or[eé]al paris", re.I)}
SQ_STRAIGHT = {"Paula's Choice": re.compile(r"paula's choice", re.I),
               "L'Oréal Paris": re.compile(r"l'or[eé]al paris", re.I)}

# ===========================================================================
# CONFIG: the one input block. [r1] = fixed at r1 (section 16).
# ===========================================================================
PHASE_DIR = "osf/aias_4_0"
CONFIG = {
    "prereg_tag": PREREG_TAG,
    "manifest": f"{PHASE_DIR}/prereg/LOCK_MANIFEST_aias_4_0.sha256",
    "anchor": f"{PHASE_DIR}/anchor/git_anchor_aias_4_0.json",
    "deviations": f"{PHASE_DIR}/anchor/DEVIATIONS.md",
    "out_dir": f"{PHASE_DIR}/outputs",
    "out_names": {"calibration": "aias_4_0_calibration.json", "dissociation": "aias_4_0_dissociation.json",
                  "class": "aias_4_0_class.json"},
    # MQ_Gate: v1.22 Stage 1 (GB). [r1: the scored commit holding outputs/stage1/]
    "v1.22": {"ref": "v1.22-stage1-scored",                                                     # [r1]
              "lock_tag": "v1.22-prereg-r1",
              "stage1": "osf/methodology/v1_22/outputs/stage1/v122_stage1.json",
              "g_star_t5": "osf/methodology/v1_22/outputs/stage1/g_star_t5_v1_22.csv",          # HB2's file
              "g_stats_t5": None,           # [r1] per-unit g, o at t5 (SHRINK at t5); v1.22 Stage 1 writes none
              "g_star_pool": None},         # [r1] per-unit G*_pool (SG); v1.22 Stage 1 writes none
    # G*_t4 (section 3)
    "v1.13": {"ref": "07d0e6c", "verdicts": "osf/methodology/v1_13/v1_13_verdicts.json",
              "unit_map": "osf/methodology/v1_13/registries/brand_domains_v1_13.csv",
              "classes": "osf/methodology/v1_13/prereg/source_classes_v1_13.md",
              "scorer": "osf/methodology/v1_13/scripts/score_v1_13.py",
              "scorer_blob": "7ac062d998fb7f3c3c38d8138af7bab041b2ab58"},
    # t4 files for MQ_Parity (a): G*_t4 recomputed with v1.13's functions
    "v0.42": {"raw_ref": "v0.42-acquisition-locked", "raw": "osf/v42/data/t4_raw.jsonl",
              "scored_ref": "v0.42-scoring-locked", "coded_dir": "osf/v42/data/coded"},
    # Cov*_N3 for H6's reproduction and the P / C* / Cov* parity (MQ_Parity b, c)
    "v1.12": {"ref": "949be61", "unit_table": "osf/methodology/v1_12/v112_unit_table.csv",
              "scorer": "osf/methodology/v1_12/scripts/score_v1_12.py",
              "scorer_blob": "11cded95437fd2ed30c1cdf1120b23a5a3cebe2d"},
    # P, C*, Cov* (section 3): AIAS 3.0's data lock [r1: paths and columns]
    "aias_3_0": {"ref": "aias-3-0-data-locked",
                 "profile": "osf/aias_3_0/outputs/aias_3_0_profile.csv",                      # [r1]
                 "calibration": "osf/aias_3_0/outputs/aias_3_0_calibration.json",            # [r1]
                 "dissociation": "osf/aias_3_0/outputs/aias_3_0_dissociation.json",          # [r1]
                 "columns": {"P": "P", "C": "C_star", "Cov_FLOOR": "cov_star", "Cov_SHRINK": "cov_star_shr",
                             "mentions": "t4_mentions_N3_S0"},                                # [r1]
                 "sq_profile": "osf/aias_3_0/outputs/aias_3_0_profile_SQ.csv"},               # [r1]
    # t5 P and C* for the selection (section 4.5) [r1: v0.45's scored commit; the mentions column]
    "v0.45": {"ref": "v0.45-scored", "unit_table": "osf/v45/v45_unit_table.csv",              # [r1]
              "columns": {"P": "P_t5_S0", "phi": "phi_t5_S0", "partition": "phi_partition_t5_S0",
                          "mentions": "t5_mentions_N3_S0"}},                                  # [r1: not written]
    # G4 (section 5.4) [r1: the Preview's data-lock ref]
    "preview": {"ref": "aias-6-0-preview-data-locked",                                         # [r1]
                "results": "osf/aias_6_0_preview/outputs/results_aias_6_0_preview.json"},
    # S-Q (section 10.2)
    "sq": {"ref": "47f1748", "coded_dir": "osf/v45/sensitivity/t4_SQ/coded"},
}
SUBSTRATES_V13 = ("v19", "v20", "v21", "v22", "v23")


def _now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _f(v) -> bool:
    return v is not None and not isinstance(v, bool) and isinstance(v, (int, float, np.floating, np.integer)) \
        and math.isfinite(float(v))


def _num(v):
    if v is None or (isinstance(v, str) and not v.strip()):
        return None
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


# ===========================================================================
# rho_w with v1.12's imported functions (section 2; N2)
# ===========================================================================
def rho_pair(xd: dict, yd: dict, seed: int | None = None, n_perm: int = 0, n_boot: int = 0,
             boot_seed: int | None = None, centred: bool = True) -> dict:
    """rho_w(x, y) on the pairwise-complete set (categories < 5 units dropped), bands with the n floor,
    optional two-sided permutation p and 95% bootstrap interval."""
    keys, x, y, g, info = V12.paired(xd, yd)
    out = dict(info, below_n_floor=bool(V12.below_n_floor(info)), centred=centred)
    rho = V12.rho_w(x, y, g, centred) if info["n"] >= 3 else NAN
    out["rho_w"] = rho
    out["verdict"] = V12.verdict_separability(out)
    out["p_perm"] = (V12.perm_p(x, y, g, rho, seed, "two", n_perm, centred)
                     if (n_perm and _f(rho)) else None)
    out["perm_seed"] = seed if n_perm else None
    if n_boot and _f(rho):
        b = V12.bootstrap(g, boot_seed, n_boot, lambda i: {"rho_w": V12.rho_w(x[i], y[i], g[i], centred)})
        out["ci95"], out["boot_seed"], out["n_boot"] = b["rho_w"]["ci95"], boot_seed, n_boot
    out["_keys"] = [tuple(k) for k in keys]
    return out


def _public(d: dict) -> dict:
    return {k: v for k, v in d.items() if not k.startswith("_")}


# ===========================================================================
# Section 4: candidates, constraints, selection
# ===========================================================================
def g_floor_map(units: dict, floor: int = FLOOR_G, wave: str = "t4") -> dict:
    """G* at a floor from g, o (v1.13 section 2.4): 100 o/g, rated iff D_b and g >= floor (SI uses 3 and 10)."""
    gf, of = ("g", "o") if wave == "t4" else ("g5", "o5")
    out = {}
    for k, u in units.items():
        g, o = u.get(gf), u.get(of)
        out[k] = (100.0 * o / g) if (u.get("has_db") and _f(g) and _f(o) and g >= floor and g > 0) else None
    return out


def g_category_means(units: dict, wave: str = "t4") -> dict:
    """G_bar_c = 100 sum(o) / sum(g) over the category's units with a D_b (N6)."""
    gf, of = ("g", "o") if wave == "t4" else ("g5", "o5")
    acc = {}
    for k, u in units.items():
        g, o = u.get(gf), u.get(of)
        if u.get("has_db") and _f(g) and _f(o):
            s = acc.setdefault(k[0], [0.0, 0.0])
            s[0] += o
            s[1] += g
    return {c: (100.0 * s[0] / s[1] if s[1] > 0 else None) for c, s in acc.items()}


def g_shrink_map(units: dict, wave: str = "t4") -> dict:
    """SHRINK (section 4.3): w G*_u + (1 - w) G_bar_c, w = g / (g + 6); defined iff D_b and g >= 1 (N6)."""
    gf, of = ("g", "o") if wave == "t4" else ("g5", "o5")
    gbar = g_category_means(units, wave)
    out = {}
    for k, u in units.items():
        g, o, gb = u.get(gf), u.get(of), gbar.get(k[0])
        if u.get("has_db") and _f(g) and _f(o) and g >= 1 and gb is not None:
            w = g / (g + KAPPA_G)
            out[k] = w * (100.0 * o / g) + (1.0 - w) * gb
        else:
            out[k] = None
    return out


def g_candidate(units: dict, low: str, wave: str = "t4") -> dict:
    if low == "FLOOR":
        f = "G" if wave == "t4" else "G5"
        return {k: (u.get(f) if _f(u.get(f)) else None) for k, u in units.items()}
    return g_shrink_map(units, wave)


def cov_candidate(units: dict, rule: str) -> dict:
    f = "Cov" if rule == "SEL" else "Cov_alt"
    return {k: (u.get(f) if _f(u.get(f)) else None) for k, u in units.items()}


def composite4(P, C, Cov, G, form: str):
    """ADD4: mean of the rated scores among P, C*, Cov*, G* (P always present). MOD4: P x prod over C*, Cov*, G*
    of (0.5 + 0.5 X / 100), factor 0.5 for a part not rated (section 4.3; v1.9's ADD / MOD extended)."""
    if not _f(P):
        return None
    if form == "ADD4":
        vals = [float(v) for v in (P, C, Cov, G) if _f(v)]
        return sum(vals) / len(vals)
    if form != "MOD4":
        raise ValueError(form)
    a = float(P)
    for x in (C, Cov, G):
        a *= (0.5 + 0.5 * float(x) / 100.0) if _f(x) else 0.5
    return a


def composite_map(units: dict, Gc: dict, Covc: dict, form: str, wave: str = "t4") -> dict:
    pf, cf = ("P", "C") if wave == "t4" else ("P5", "C5")
    return {k: composite4(u.get(pf), u.get(cf), Covc.get(k), Gc.get(k), form) for k, u in units.items()}


def _k_pass(t: dict, line: float) -> bool:
    return bool(_f(t["rho_w"]) and abs(t["rho_w"]) <= line)


def constraints4(units: dict, Gc: dict, Covc: dict, A: dict, n_boot: int = 0) -> dict:
    """K1_4, K2_4, K3_4 (section 4.4); N3, N4."""
    P = {k: u.get("P") for k, u in units.items()}
    C = {k: u.get("C") for k, u in units.items()}
    k1 = {"G_P": rho_pair(Gc, P), "G_C": rho_pair(Gc, C), "G_Cov": rho_pair(Gc, Covc),
          "Cov_P (K1_3)": rho_pair(Covc, P), "Cov_C (K1_3)": rho_pair(Covc, C)}
    k1_pass = all(_k_pass(t, K1_MAX) for t in k1.values())
    k2 = rho_pair(A, P, n_boot=n_boot, boot_seed=SEEDS["calibration_bootstrap"])
    mentions = {k: u.get("mentions") for k, u in units.items()}
    low = [k for k in units if _f(mentions.get(k)) and 1 <= mentions[k] <= 2 and _f(A.get(k))]
    zero = [k for k in units if _f(mentions.get(k)) and mentions[k] == 0 and _f(A.get(k))]
    if low and zero:
        dA = float(np.mean([A[k] for k in low]) - np.mean([A[k] for k in zero]))
        dP = float(np.mean([units[k]["P"] for k in low]) - np.mean([units[k]["P"] for k in zero]))
        k3 = {"dA": dA, "dP": dP, "dP_plus_5": dP + K3_SLACK, "pass": bool(dA <= dP + K3_SLACK),
              "n_low": len(low), "n_zero": len(zero)}
    else:   # v1.9's rule when a group is empty
        k3 = {"pass": True, "note": "no units at 1-2 or 0 mentions", "n_low": len(low), "n_zero": len(zero)}
    return {"K1_4": {"pairs": {n: _public(t) for n, t in k1.items()}, "pass": k1_pass},
            "K2_4": dict(_public(k2), **{"pass": _k_pass(k2, K2_MAX)}),
            "K3_4": k3,
            "passes_all": bool(k1_pass and _k_pass(k2, K2_MAX) and k3["pass"])}


def cov_rules_from_3_0(selected_low: str) -> dict:
    """{'SEL': 3.0's rule, 'ALT': the other member of the pair} (section 4.3; N5)."""
    if selected_low not in LOW_RULES:
        raise Halt(f"AIAS 3.0's Coverage rule {selected_low!r} is not FLOOR or SHRINK")
    return {"SEL": selected_low, "ALT": "SHRINK" if selected_low == "FLOOR" else "FLOOR"}


def calibration(units: dict, cov_rules: dict, n_boot: int = N_BOOT) -> dict:
    """Section 4: all eight candidates, K1_4-K3_4, the partial-retest criterion rho_w(A_t4, A_t5+) with Cov* held
    at t4, the selection with ties to the simpler choice, NO COMPOSITE / CANDIDATE COMPOSITE (never adopted)."""
    rows = []
    for spec in CANDIDATE_ORDER:
        low, cov, form = spec
        G4, G5 = g_candidate(units, low, "t4"), g_candidate(units, low, "t5")
        Cv = cov_candidate(units, cov)
        A4 = composite_map(units, G4, Cv, form, "t4")
        A5 = composite_map(units, G5, Cv, form, "t5")      # Cov* held at its t4 value (section 4.5)
        cons = constraints4(units, G4, Cv, A4, n_boot)
        rel = rho_pair(A4, A5, n_boot=n_boot, boot_seed=SEEDS["calibration_selection_bootstrap"])
        rows.append({"candidate": "+".join(spec), "low_count_rule_G": low,
                     "coverage_input": f"{cov} ({cov_rules[cov]})", "form": form,
                     "share_G_rated_112": sum(1 for v in G4.values() if _f(v)) / len(units),
                     **cons, "partial_retest_A_t4_t5": _public(rel)})
    passing = [r for r in rows if r["passes_all"]]
    finite = [r for r in passing if _f(r["partial_retest_A_t4_t5"]["rho_w"])]
    best_ap = min(rows, key=lambda r: abs(r["K2_4"]["rho_w"]) if _f(r["K2_4"]["rho_w"]) else math.inf)
    out = {"candidates": rows, "n_candidates": len(rows),
           "best_rho_A_P": {"candidate": best_ap["candidate"], "rho_w": best_ap["K2_4"]["rho_w"],
                            "against": {"K2_line": K2_MAX, "AIAS_2_0_H_NoComposite_t3": 0.969}},
           "adopted": False}
    if not passing:
        out.update(outcome="NO COMPOSITE", selected=None, selection_note="no candidate passes K1_4-K3_4")
    elif not finite:
        out.update(outcome="CANDIDATE COMPOSITE", selected=None,
                   selection_note="candidates pass K1_4-K3_4 but none has a finite partial-retest criterion (N7)")
    else:
        best = max(r["partial_retest_A_t4_t5"]["rho_w"] for r in finite)
        tied = [r for r in finite if r["partial_retest_A_t4_t5"]["rho_w"] >= best - TIE]
        tied.sort(key=lambda r: (SIMPLICITY[r["low_count_rule_G"]], SIMPLICITY[r["coverage_input"].split()[0]],
                                 SIMPLICITY[r["form"]]))
        out.update(outcome="CANDIDATE COMPOSITE", selected=tied[0]["candidate"],
                   selection_note=(f"best partial retest {best:.3f}; {len(tied)} within {TIE}; simplest selected"
                                   if len(tied) > 1 else f"best partial retest {best:.3f}"))
    out["criterion_note"] = ("Coverage is held at its t4 value in A_t5+, so the criterion overstates reliability for "
                             "candidates that weight Coverage more (section 4.5).")
    return out


W1 = {"NO COMPOSITE": ("No combination of the four scores both adds information to Presence and keeps each part "
                       "separate, so AIAS 4.0 reports four scores side by side."),
      "CANDIDATE COMPOSITE": ("One combined score ([candidate]) passed the calibration's constraints on one week of "
                              "answers; it is reported as a candidate and is not adopted until a wave that "
                              "re-measures every part confirms it.")}


# ===========================================================================
# Section 5: U4, H4_G_Joint, pairwise rows; section 5.4 G4; section 6.2 class
# ===========================================================================
def u4_keys(units: dict) -> list:
    """U4: P defined and C*, Cov*, G* rated (section 5.1)."""
    return sorted(k for k, u in units.items() if all(_f(u.get(f)) for f in ("P", "C", "Cov", "G")))


@contextlib.contextmanager
def _i_seed(seed: int):
    old = P6.I_SEEDS.get("G")
    P6.I_SEEDS["G"] = seed
    try:
        yield
    finally:
        P6.I_SEEDS["G"] = old


def joint_test(units: dict, keys: list, seed: int, n_perm: int) -> dict:
    """H4_G_Joint: the Preview's I-test (section 6.3 there) of G on [P, C, Cov] on U4 (N9)."""
    scores = {k: {"G": units[k]["G"], "P": units[k]["P"], "C": units[k]["C"], "Cov": units[k]["Cov"]}
              for k in keys}
    with _i_seed(seed):
        r = P6.i_test(scores, sorted(keys), "G", ["P", "C", "Cov"], n_perm)
    r = dict(r)
    r["predecessors"] = ["P", "C*", "Cov*"]
    r["j"] = 3
    return r


PAIR_ROWS = (("H4_G_Cov_U4", "Cov"), ("H4_G_P_U4", "P"), ("H4_G_C_U4", "C"))


def dissociation_core(units: dict, seeds: dict, n_perm: int = N_PERM, n_boot: int = 0, centred: bool = True,
                      h6: dict | None = None) -> dict:
    """Section 5.2-5.3 on one score set. seeds: {'joint', 'H4_G_Cov_U4', 'H4_G_P_U4', 'H4_G_C_U4'}.
    h6 (primary run only): {'rho', 'verdict', 'keys'} for the carry rule of section 5.3 (N10)."""
    keys = u4_keys(units)
    per = Counter(k[0] for k in keys)
    joint = joint_test(units, keys, seeds["joint"], n_perm)
    pairs = {}
    for name, part in PAIR_ROWS:
        gd = {k: units[k]["G"] for k in keys}
        xd = {k: units[k][part] for k in keys}
        t = rho_pair(gd, xd, seeds[name], n_perm, n_boot, SEEDS["dissociation_bootstrap"], centred)
        t["source"] = "AIAS 4.0"
        pairs[name] = t
    cov = pairs["H4_G_Cov_U4"]
    if h6 is not None:
        cov["v1_13_H6_printed_beside"] = {"rho_w": h6.get("rho"), "n": h6.get("n"), "verdict": h6.get("verdict")}
        if h6.get("keys") is not None and set(cov["_keys"]) == set(map(tuple, h6["keys"])):
            if not (_f(cov["rho_w"]) and _f(h6.get("rho")) and abs(cov["rho_w"] - h6["rho"]) <= PARITY_TOL):
                raise Halt(f"MQ_Parity: U4 equals H6's set but rho_w {cov['rho_w']!r} != H6 {h6.get('rho')!r}")
            cov["verdict_computed"] = cov["verdict"]
            cov["verdict"] = h6["verdict"]
            cov["source"] = "carried: v1.13 H6_Sep_Coverage (U4 equals H6's set; parity within 1e-9)"
    return {"U4": {"n": len(keys), "per_category": dict(sorted(per.items())), "units": [list(k) for k in keys]},
            "H4_G_Joint": joint, "pairs": {n: _public(t) for n, t in pairs.items()},
            "_pair_keys": {n: t["_keys"] for n, t in pairs.items()}}


def preview_rows(results: dict | None) -> dict:
    """G4 (section 5.4; N11)."""
    if results is None:
        return {"issued": False, "rows": [], "G_in_K": None}
    K = results.get("K") or []
    in_k = "G" in K
    src = (results.get("S_tests") if in_k else results.get("descriptive_marginal_pairs")) or {}
    rows = []
    for key, v in sorted(src.items()):
        parts = key.split("x")
        if len(parts) != 2 or "G" not in parts:
            continue
        partner = parts[0] if parts[1] == "G" else parts[1]
        rows.append({"pair": key, "partner": partner, "rho": _num(v.get("rho")), "n": v.get("n"),
                     "verdict": v.get("verdict"),
                     "label": "Preview S-test (G in K)" if in_k else "descriptive in the Preview"})
    out = {"issued": True, "rows": rows, "G_in_K": in_k}
    if in_k:
        out["I_test_G"] = (results.get("I_tests") or {}).get("G")
        out["status_G"] = (results.get("status") or {}).get("G")
    return out


CLASS_TEXT = {
    "C": {"HEADLINE": None, "REPORT_HEADLINE": None,
          "what_changes": "drafting pauses; Claude writes a one-page options memo; Pablo decides"},
    "U": {"HEADLINE": ("On the newest models, AI Availability is measured on four components; Grounding is separable "
                       "from Presence and Consistency on a second wave of answers, and whether it adds to the three "
                       "released components together could not be determined: [cause]."),
          "REPORT_HEADLINE": ("Grounding adds a fourth reading of a brand; how far it overlaps the other three "
                              "together is not yet known."),
          "what_changes": "Claim 3 rests on GB alone, stated so; G3 printed with its label"},
    "B": {"HEADLINE": ("On the newest models, AI Availability is measured on four components; Grounding is separable "
                       "from Presence and Consistency on a second wave of answers and only partly separable from "
                       "[Coverage (ρ = …) / the three together (R_adj = …)], from one week of answers."),
          "REPORT_HEADLINE": "Grounding adds a fourth reading of a brand, with some overlap with the other three.",
          "what_changes": "the overlap and its size in the abstract; Claim 3 carries \"partly\""},
    "A": {"HEADLINE": ("On the newest models, AI Availability is measured on four separable components — Presence, "
                       "Consistency, Coverage and Grounding — reported side by side, from one week of answers."),
          "REPORT_HEADLINE": ("Being named, being named evenly, being named across buying situations and being found "
                              "on a brand's own website are four different readings of a brand."),
          "what_changes": "full claim set"},
}
SEP_WORDS = ("CONFIRMED", "MARGINAL", "FALSIFIED", "UNDETERMINED")


def classify(g2: str, g3: str, g4_rows: list | None = None) -> dict:
    """Section 6.2, top to bottom: C, U, B, A."""
    for v in (g2, g3):
        if v not in SEP_WORDS:
            raise Halt(f"class rule: unknown verdict {v!r}")
    hits = [r for r in (g4_rows or []) if r.get("partner") in ("P", "C", "Cov") and _f(r.get("rho"))
            and abs(r["rho"]) >= SEP_FALS]
    if g2 == "FALSIFIED" or g3 == "FALSIFIED" or hits:
        cls, why = "C", ("G2 FALSIFIED" if g2 == "FALSIFIED" else "G3 FALSIFIED" if g3 == "FALSIFIED"
                         else f"G4 row(s) at |rho| >= 0.50: {[r['pair'] for r in hits]}")
    elif g2 == "UNDETERMINED":
        cls, why = "U", "G2 UNDETERMINED"
    elif g2 == "MARGINAL" or g3 in ("MARGINAL", "UNDETERMINED"):
        cls, why = "B", f"G2 {g2}, G3 {g3}"
    elif g2 == "CONFIRMED" and g3 == "CONFIRMED":
        cls, why = "A", "G2 CONFIRMED and G3 CONFIRMED"
    else:                                                     # unreachable with the four words
        raise Halt(f"class rule: no row for G2 {g2}, G3 {g3}")
    return {"class": cls, "rule": why, "G2": g2, "G3": g3, "G4_rows_class_C": [r["pair"] for r in hits]}


def headline_fill(cls: str, joint: dict, cov_row: dict) -> dict:
    """The bracketed slots of section 6.2's sentences (values only; the build writes the sentence)."""
    if cls == "U":
        return {"cause": (f"{joint.get('n')} brands in {joint.get('categories')} categories rated on all four "
                          f"scores, against a floor of 30 brands in 3 categories")}
    if cls == "B":
        parts = []
        if cov_row.get("verdict") in ("MARGINAL", "UNDETERMINED"):
            parts.append(f"Coverage (ρ = {cov_row.get('rho_w'):.2f})" if _f(cov_row.get("rho_w"))
                         else "Coverage (ρ not computable)")
        if joint.get("verdict") == "MARGINAL":
            parts.append(f"the three together (R_adj = {joint.get('R_adj'):.2f})")
        return {"overlap": " and ".join(parts)}
    return {}


def class_block(core: dict, g4: dict) -> dict:
    c = classify(core["H4_G_Joint"]["verdict"], core["pairs"]["H4_G_Cov_U4"]["verdict"], g4.get("rows"))
    c.update({k: CLASS_TEXT[c["class"]][k] for k in ("HEADLINE", "REPORT_HEADLINE", "what_changes")})
    c["fill"] = headline_fill(c["class"], core["H4_G_Joint"], core["pairs"]["H4_G_Cov_U4"])
    return c


# ===========================================================================
# Section 10.1 sensitivities, 10.2 S-Q, 10.3 descriptives
# ===========================================================================
def _seed_all(seed: int) -> dict:
    return {"joint": seed, **{n: seed for n, _ in PAIR_ROWS}}


PRIMARY_SEEDS = {"joint": SEEDS["H4_G_Joint"], **{n: SEEDS[n] for n, _ in PAIR_ROWS}}


def _brief(core: dict, g4: dict) -> dict:
    j = core["H4_G_Joint"]
    return {"U4_n": core["U4"]["n"],
            "H4_G_Joint": {"R_adj": j.get("R_adj"), "n": j.get("n"), "categories": j.get("categories"),
                           "p_perm": j.get("p_perm"), "verdict": j.get("verdict")},
            "pairs": {n: {"rho_w": t.get("rho_w"), "n": t.get("n"), "verdict": t.get("verdict")}
                      for n, t in core["pairs"].items()},
            "class": class_block(core, g4)["class"]}


def _with_field(units: dict, field: str, mp: dict) -> dict:
    out = {}
    for k, u in units.items():
        v = dict(u)
        v[field] = mp.get(k)
        out[k] = v
    return out


def sensitivities(units: dict, g4: dict, n_perm: int = N_PERM) -> dict:
    """Section 10.1 (N12). Never changes a verdict or the class; every label change is listed."""
    def run_one(name, us, centred=True):
        return _brief(dissociation_core(us, _seed_all(SENS_SEEDS[name]), n_perm, 0, centred), g4)

    def without(keys):
        ks = set(keys)
        return {k: u for k, u in units.items() if k not in ks}

    out = {"SA": run_one("SA", without([DENON])),
           "S-COI": run_one("S-COI", without(COI_UNITS)),
           "SB": dict(run_one("SB", units, centred=False),
                      note="uncentred ranks in the pairwise rows; the I-test is centred by construction (N9)"),
           "SC": {c: run_one("SC", {k: u for k, u in units.items() if k[0] != c})
                  for c in sorted({k[0] for k in units})}}
    gp = {k: u.get("Gpool") for k, u in units.items()}
    out["SG"] = (run_one("SG", _with_field(units, "G", gp)) if any(_f(v) for v in gp.values())
                 else {"status": "not computed", "reason": "G*_pool per unit not supplied (v1.22 C7) [r1]"})
    gn = {k: u.get("G_noGem") for k, u in units.items()}
    out["SH"] = (run_one("SH", _with_field(units, "G", gn)) if any(_f(v) for v in gn.values())
                 else {"status": "not computed", "reason": "G* without Gemini 4 Argon not computed"})
    out["SI"] = {f"floor_{fl}": run_one("SI", _with_field(units, "G", g_floor_map(units, fl))) for fl in (3, 10)}
    out["SJ"] = run_one("SJ", _with_field(units, "Cov", {k: u.get("Cov_alt") for k, u in units.items()}))
    out["SK"] = run_one("SK", without([k for k, u in units.items() if u.get("house")]))
    out["seeds"] = SENS_SEEDS
    return out


def verdict_changes(primary: dict, sens: dict) -> list:
    """Every label that differs from the primary one under a sensitivity (section 10.1)."""
    ch = []

    def cmp(name, s):
        if not isinstance(s, dict) or "H4_G_Joint" not in s:
            return
        if s["H4_G_Joint"]["verdict"] != primary["H4_G_Joint"]["verdict"]:
            ch.append({"sensitivity": name, "test": "H4_G_Joint", "primary": primary["H4_G_Joint"]["verdict"],
                       "under_sensitivity": s["H4_G_Joint"]["verdict"]})
        for n, t in s["pairs"].items():
            if t["verdict"] != primary["pairs"][n]["verdict"]:
                ch.append({"sensitivity": name, "test": n, "primary": primary["pairs"][n]["verdict"],
                           "under_sensitivity": t["verdict"]})
        if s["class"] != primary["class"]:
            ch.append({"sensitivity": name, "test": "class", "primary": primary["class"],
                       "under_sensitivity": s["class"]})
    for name, s in sens.items():
        if name in ("SC", "SI"):
            for sub, v in s.items():
                cmp(f"{name} {sub}", v)
        else:
            cmp(name, s)
    return ch


def sq_curly_count(records: list, models=("claude-fable-5-2", "gpt-6-astra", GEMINI)) -> dict:
    """Read-only count: S1 category answers naming Paula's Choice or L'Oreal Paris only with U+2019 / U+2018."""
    out = {n: Counter() for n in SQ_NAMES}
    for r in V13.select_calls(V13.dedupe_calls(records), tuple(models), "S1", "B"):
        t = r.get("text") or ""
        for n, rx in SQ_NAMES.items():
            if rx.search(t) and not SQ_STRAIGHT[n].search(t):
                out[n][r.get("model_requested")] += 1
    return {n: {"total": sum(c.values()), "by_model": dict(sorted(c.items()))} for n, c in out.items()}


def sq_block(sq_units: dict | None, primary: dict, g4: dict, n_perm: int, count: dict | None,
             reason: str | None = None) -> dict:
    """Section 10.2 (N13): never replaces a primary verdict, never changes the class."""
    out = {"curly_only_S1_answers": count}
    if sq_units is None:
        out.update(status="not computed", reason=reason or "S-Q inputs not supplied")
        return out
    s = _brief(dissociation_core(sq_units, PRIMARY_SEEDS, n_perm, 0), g4)
    out.update(status="computed", result=s,
               coding_sensitive=[c["test"] for c in verdict_changes(primary, {"S-Q": s})])
    return out


def descriptives(units: dict, keys_u4: list) -> dict:
    """D1, D2, D4 (section 10.3); D3 and D5 are carried / in the calibration output."""
    d1 = [{"substrate": k[0], "brand": k[1], **{f: units[k].get(f) for f in ("P", "C", "Cov", "G")},
           "rated": {f: _f(units[k].get(f)) for f in ("C", "Cov", "G")}, "in_U4": k in set(keys_u4)}
          for k in sorted(units)]
    cats = sorted({k[0] for k in units})
    d2 = {c: {**{f: sum(1 for k, u in units.items() if k[0] == c and _f(u.get(f))) for f in ("P", "C", "Cov", "G")},
              "U4": sum(1 for k in keys_u4 if k[0] == c)} for c in cats}
    d4 = {}
    for c in cats:
        ks = [k for k in keys_u4 if k[0] == c]
        if ks:
            d4[c] = {f: [float(q) for q in np.percentile([units[k][f] for k in ks], [25, 50, 75])]
                     for f in ("P", "C", "Cov", "G")}
    return {"D1_profile": d1, "D2_rated_counts": d2, "D2_share_U4_of_112": len(keys_u4) / max(1, len(units)),
            "D4_U4_quartiles_by_category": d4}


# ===========================================================================
# Readers (MQ_Inputs: every read through P6.Reader = `git show REF:PATH`, logged with commit, blob, SHA-256)
# ===========================================================================
def read_gate(rd, cfg: dict) -> tuple[dict, str | None]:
    s = cfg["v1.22"]
    if not rd.exists(s["ref"], s["stage1"]):
        raise Refused(f"MQ_Gate: v1.22's Stage 1 output {s['ref']}:{s['stage1']} does not exist (GB not issued)")
    doc = rd.json(s["ref"], s["stage1"])
    if doc.get("phase") != "v1.22" or str(doc.get("stage")) != "1":
        raise Halt(f"{s['ref']}:{s['stage1']} is not v1.22's Stage 1 output")
    return doc, (doc.get("verdicts") or {}).get("GB")


def mq_gate(doc: dict, gb, cfg: dict) -> dict:
    """MQ_Gate (section 11.2): GB from v1.22's Stage 1 output equals PASS; otherwise the run refuses."""
    lock = cfg["v1.22"]["lock_tag"]
    if doc.get("status") != "RUN" or doc.get("prereg_tag") != lock:
        raise Refused(f"MQ_Gate: v1.22 Stage 1 output has status {doc.get('status')!r}, prereg_tag "
                      f"{doc.get('prereg_tag')!r} (needs RUN under {lock})")
    if gb != GB_PASS:
        raise Refused(f"MQ_Gate: GB = {gb!r}; AIAS 4.0 (Grounding) runs only on GB = PASS (section 1.4)")
    return {"ok": True, "GB": gb}


def read_3_0_status(rd, cfg: dict) -> dict:
    """G5 (section 5.5): AIAS 3.0's data lock exists and its class is not C; its Coverage rule (N5, N15)."""
    s = cfg["aias_3_0"]
    if not rd.commit(s["ref"]):
        raise Refused(f"AIAS 3.0's data lock {s['ref']} does not exist (section 11.1 item 3)")
    diss = rd.json(s["ref"], s["dissociation"])
    cls = diss.get("class") if isinstance(diss.get("class"), str) else (diss.get("class") or {}).get("class")
    if cls not in ("A", "B", "C", "U"):
        raise Halt(f"AIAS 3.0's class not readable from {s['dissociation']}: {cls!r}")
    if cls == "C":
        raise Refused("G5: AIAS 3.0 is class C (drafting paused); AIAS 4.0 waits for the pre-registrant's decision")
    cal = rd.json(s["ref"], s["calibration"])
    sel = cal.get("selected")
    sel_s = sel if isinstance(sel, str) else (sel or {}).get("candidate") if isinstance(sel, dict) else None
    low = "SHRINK" if (sel_s and "SHRINK" in sel_s.upper()) else "FLOOR"
    return {"class": cls, "selected_candidate": sel_s, "coverage_rule": low}


def read_v113(rd, s: dict) -> dict:
    rd.check_blob(s["ref"], s["scorer"], s["scorer_blob"], "v1.13 scorer")
    doc = rd.json(s["ref"], s["verdicts"])
    if doc.get("phase") != "v1.13":
        raise Halt(f"{s['ref']}:{s['verdicts']} is not v1.13's verdict file")
    map_rows = rd.rows(s["ref"], s["unit_map"])
    umap = {(r["substrate"].strip(), r["brand_id"].strip()): r for r in map_rows}
    units, v13key = {}, {}
    for k, st in (doc.get("units") or {}).items():
        sub, bid = k.split("|", 1)
        r = umap.get((sub, bid))
        if r is None:
            raise Halt(f"v1.13 unit {k} is not in its brand_domains file")
        key = (CODER_SUB[sub], (r.get("coder_key") or "").strip())
        if key in units:
            raise Halt(f"MQ_Join: two v1.13 units map to {key}")
        v13key[key] = (sub, bid)
        units[key] = {"G": _num(st.get("G_star")) if st.get("rated") else None, "g": st.get("g"), "o": st.get("o"),
                      "m": st.get("m"), "rated_v113": bool(st.get("rated")), "G_star_v113": _num(st.get("G_star")),
                      "has_db": (r.get("status") or "").strip().upper() == "RESOLVED",
                      "house": bool(st.get("house_portal_domain"))}
    cov = (doc.get("stage_C2") or {}).get("coverage") or {}
    leg = cov.get("leg") or {}
    return {"doc": doc, "units": units, "v13key": v13key,
            "h6": {"rho": _num(leg.get("rho_w")), "n": leg.get("n"), "verdict": cov.get("H6_Sep_Coverage")},
            "panel_models": doc.get("panel_models") or [], "dropped_models": doc.get("dropped_models") or [],
            "classes_md": rd.text(s["ref"], s["classes"]), "unit_map_csv": rd.text(s["ref"], s["unit_map"])}


def read_v112_table(rd, s: dict) -> dict:
    rd.check_blob(s["ref"], s["scorer"], s["scorer_blob"], "v1.12 scorer")
    rows = rd.rows(s["ref"], s["unit_table"])
    out = {}
    for r in rows:
        k = (r["substrate"], r["brand"])
        if k in out:
            raise Halt(f"MQ_Join: duplicate key {k} in v1.12's unit table")
        out[k] = r
    return out


def read_3_0_profile(rd, s: dict, path: str) -> dict:
    out = {}
    for r in rd.rows(s["ref"], path):
        k = (r["substrate"], r["brand"])
        if k in out:
            raise Halt(f"MQ_Join: duplicate key {k} in {path}")
        out[k] = {f: _num(r.get(col)) for f, col in s["columns"].items()}
    return out


def c_star_t5(phi, partition, mentions):
    """N7: v1.13 N13/N16 rule on t5's columns."""
    if not _f(mentions) or mentions < C_STAR_MIN_MENTIONS:
        return None
    part = (partition or "").strip()
    if part == "saturated":
        return 100.0
    if part == "defined" and _f(phi):
        return 100.0 * (1.0 - phi / C_STAR_DIVISOR)
    return None


def read_t5(rd, cfg: dict) -> dict:
    s45, s22 = cfg["v0.45"], cfg["v1.22"]
    rows = rd.rows(s45["ref"], s45["unit_table"])
    col = s45["columns"]
    if rows and col["mentions"] not in rows[0]:
        raise Halt(f"v0.45's unit table has no column {col['mentions']!r}: C*_t5 needs the t5 mention count [r1]")
    out = {}
    for r in rows:
        k = (r["substrate"], r["brand"])
        out[k] = {"P5": _num(r.get(col["P"])),
                  "C5": c_star_t5(_num(r.get(col["phi"])), r.get(col["partition"]), _num(r.get(col["mentions"])))}
    for r in rd.rows(s22["ref"], s22["g_star_t5"]):
        out.setdefault((r["substrate"], r["brand"]), {})["G5"] = _num(r.get("value"))
    if s22.get("g_stats_t5"):
        for r in rd.rows(s22["ref"], s22["g_stats_t5"]):
            d = out.setdefault((r["substrate"], r["brand"]), {})
            d["g5"], d["o5"] = _num(r.get("g")), _num(r.get("o"))
    return out


def _v13_inputs(v113: dict) -> tuple[dict, dict]:
    """v1.13's own loaders on the blobs read at its ref (written to a scratch directory)."""
    with tempfile.TemporaryDirectory(prefix="aias4_v113_") as d:
        cm, um = Path(d) / "classes.md", Path(d) / "domains.csv"
        cm.write_text(v113["classes_md"], encoding="utf-8")
        um.write_text(v113["unit_map_csv"], encoding="utf-8")
        return V13.load_classes(cm), V13.load_brand_domains(um)


def read_coded_b(rd, ref: str, coded_dir: str) -> list:
    rows = []
    for sub in SUBSTRATES_V13:
        p = f"{coded_dir}/{sub}_phase_b.csv"
        if rd.exists(ref, p):
            rows.extend(rd.rows(ref, p))
    return rows


def g_pipeline(records: list, coded_b: list, units13: dict, classes: dict, models) -> dict:
    """G* per v1.13 unit with v1.13's imported functions, as its Stage C1 builds it."""
    recs = V13.dedupe_calls(records)
    named = V13.named_index(coded_b, units13)
    answers = V13.build_answers(V13.select_calls(recs, tuple(models), "S1", "B"), named, units13, classes)
    return V13.brand_stats(answers, units13)


def _to_coder(stats: dict, v13key: dict, field: str = "G_star", rated_only: bool = True) -> dict:
    inv = {v: k for k, v in v13key.items()}
    return {inv[k]: (v[field] if (v["rated"] or not rated_only) else None) for k, v in stats.items() if k in inv}


# ===========================================================================
# MQ_Join, MQ_Parity (section 11.2, section 3)
# ===========================================================================
def mq_join(p30: dict, v112: dict, v113units: dict, t5: dict | None = None) -> dict:
    """112 keys 1:1 across AIAS 3.0's tables and v1.13's units (and v1.12's, v0.45's tables)."""
    sets = {"aias_3_0_profile": set(p30), "v1_12_unit_table": set(v112), "v1_13_units": set(v113units)}
    if t5 is not None:
        sets["t5_tables"] = set(t5)
    why = [f"{n}: {len(s)} keys (needs {N_UNITS})" for n, s in sets.items() if len(s) != N_UNITS]
    ref = sets["aias_3_0_profile"]
    for n, s in sets.items():
        if s != ref:
            why.append(f"{n} keys differ from AIAS 3.0's: missing {sorted(ref - s)[:5]}, extra {sorted(s - ref)[:5]}")
    miss = [k for k in COI_UNITS if k not in ref]
    if miss:
        why.append(f"COI keys not in the unit set (S-COI, SA) [r1]: {miss}")
    if why:
        raise Halt("MQ_Join: " + "; ".join(why))
    return {"ok": True, "n": len(ref)}


def _same(a, b, tol: float = PARITY_TOL) -> bool:
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol


def mq_parity(v113: dict, stats: dict, v112: dict, p30: dict, cov_rule_floor_col: str = "Cov_FLOOR") -> dict:
    """Section 3: (a) G*_t4 recomputed with v1.13's functions equals units[] for all 112; (b) v1.13's H6 rho_w
    reproduces within 1e-9 from G*_t4 and Cov*_N3; (c) P, C*, Cov* of AIAS 3.0 equal v1.12's unit table (N14)."""
    bad = []
    doc_units = v113["doc"]["units"]
    for k13, st in stats.items():
        d = doc_units.get(f"{k13[0]}|{k13[1]}")
        if d is None:
            bad.append(f"(a) {k13} not in v1.13 units")
            continue
        for f in ("m", "g", "o"):
            if d.get(f) != st.get(f):
                bad.append(f"(a) {k13} {f}: recomputed {st.get(f)!r} vs {d.get(f)!r}")
        if bool(d.get("rated")) != bool(st.get("rated")) or not _same(_num(d.get("G_star")), st.get("G_star")):
            bad.append(f"(a) {k13} G*: recomputed {st.get('G_star')!r}/{st.get('rated')} vs "
                       f"{d.get('G_star')!r}/{d.get('rated')}")
    if len(stats) != len(doc_units):
        bad.append(f"(a) {len(stats)} units recomputed vs {len(doc_units)} in v1.13")
    v13key = v113["v13key"]
    cov13 = {v13key[k]: _num(r.get("cov_star_N3")) for k, r in v112.items() if k in v13key}
    gs = V13.gstar_map(stats)
    keys, x, y, g, info = V13.paired(gs, cov13)
    rho = V13.rho_w(x, y, g) if info["n"] >= 3 else None
    h6 = v113["h6"]
    if not (_f(rho) and _f(h6.get("rho")) and abs(rho - h6["rho"]) <= PARITY_TOL):
        bad.append(f"(b) H6 rho_w recomputed {rho!r} vs v1.13 {h6.get('rho')!r}")
    inv = {v: k for k, v in v13key.items()}
    h6_keys = [list(inv[k]) for k in keys]
    for k, a in p30.items():
        r = v112.get(k) or {}
        for f, col in (("P", "P_comparator"), ("C", "C_star_comparator"), (cov_rule_floor_col, "cov_star")):
            if not _same(a.get(f), _num(r.get(col))):
                bad.append(f"(c) {k} {f}: AIAS 3.0 {a.get(f)!r} vs v1.12 {col} {r.get(col)!r}")
    if bad:
        raise Halt(f"MQ_Parity: {len(bad)} difference(s): " + "; ".join(bad[:20]))
    return {"ok": True, "a_units_equal": len(stats), "b_H6_rho_w": rho, "b_H6_n": info["n"],
            "c_units_equal": len(p30), "_h6_keys": h6_keys}


def build_units(p30: dict, cov_rules: dict, v113units: dict, t5: dict | None = None, extra: dict | None = None) -> dict:
    units = {}
    for k, a in p30.items():
        u = dict(v113units[k])
        u.update(P=a.get("P"), C=a.get("C"), Cov=a.get(f"Cov_{cov_rules['SEL']}"),
                 Cov_alt=a.get(f"Cov_{cov_rules['ALT']}"), mentions=a.get("mentions"))
        if t5 is not None:
            u.update({f: (t5.get(k) or {}).get(f) for f in ("P5", "C5", "G5", "g5", "o5")})
        for name, mp in (extra or {}).items():
            u[name] = mp.get(k)
        units[k] = u
    return units


# ===========================================================================
# Lock, blindness, outputs
# ===========================================================================
def mq_lock(root: Path, cfg: dict) -> dict:
    """MQ_Lock (section 11.2): tag, anchor naming the tag's commit and the manifest, manifest files unchanged
    (DEVIATIONS may only grow): the Preview's verify_manifest, imported."""
    tag, why = cfg["prereg_tag"], []
    if not P6.tag_exists(root, tag):
        why.append(f"git tag {tag} does not exist")
    ap = root / cfg["anchor"]
    if not ap.exists():
        why.append(f"anchor {cfg['anchor']} does not exist")
    if not why:
        a = json.loads(ap.read_text(encoding="utf-8"))
        if a.get("tag") != tag or a.get("commit") != P6._git_ok(root, "rev-parse", f"{tag}^{{commit}}"):
            why.append("the anchor does not name the tag's commit")
        mp = root / cfg["manifest"]
        if not mp.exists() or a.get("lock_manifest_sha256") != P6.sha256_bytes(mp.read_bytes()):
            why.append("the anchor's lock-manifest SHA-256 differs from the manifest")
        why += P6.verify_manifest(root, cfg["manifest"], tag, append_only=(cfg["deviations"],))
    if why:
        raise Refused("MQ_Lock: " + "; ".join(why))
    return {"ok": True, "tag": tag, "commit": P6._git_ok(root, "rev-parse", f"{tag}^{{commit}}")}


def mq_blind(root: Path, cfg: dict) -> dict:
    """MQ_Blind (N16): no halt; a late tag labels the run exploratory."""
    tag = cfg["prereg_tag"]
    td = P6._git_ok(root, "for-each-ref", "--format=%(taggerdate:iso-strict)", f"refs/tags/{tag}")
    if not td:
        td = P6._git_ok(root, "log", "-1", "--format=%cI", f"{tag}^{{commit}}")
    t0 = datetime.fromisoformat(td)
    files = [f for f in P6._git_ok(root, "ls-tree", "-r", "--name-only", "HEAD", "--", cfg["out_dir"]).splitlines()
             if f.strip()]
    early = []
    for f in files:
        d = P6.first_commit_date(root, "HEAD", f)
        if d and datetime.fromisoformat(d) <= t0:
            early.append({"path": f, "first_commit": d})
    late_run = datetime.now(timezone.utc) <= t0
    ok = not early and not late_run
    return {"ok": ok, "tag_date": td, "early_outputs": early,
            "label": None if ok else "exploratory (MQ_Blind): a DEVIATIONS entry is due and Pablo is told"}


def _exists_anywhere(root: Path, rel: str) -> bool:
    return (root / rel).exists() or bool(P6._git_ok(root, "rev-parse", "-q", "--verify", f"HEAD:{rel}"))


def refuse_existing(root: Path, rels: list) -> None:
    for rel in rels:
        if _exists_anywhere(root, rel):
            raise Refused(f"refusing to overwrite {rel}: each run happens once (section 11.3)")


def _write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(P6._jsonable(obj), indent=2, ensure_ascii=False, allow_nan=False) + "\n",
                    encoding="utf-8")


W10 = ("Grounding's first gate was MARGINAL (Presence between the bands; reliability not computable) and was "
       "completed on a second wave of answers by a rule fixed in advance")


# ===========================================================================
# Orchestration
# ===========================================================================
def load_bundle(rd, cfg: dict, mode: str, s30: dict) -> dict:
    """Read every input of the mode, then MQ_Join and MQ_Parity (before any release statistic)."""
    v113 = read_v113(rd, cfg["v1.13"])
    v112 = read_v112_table(rd, cfg["v1.12"])
    p30 = read_3_0_profile(rd, cfg["aias_3_0"], cfg["aias_3_0"]["profile"])
    t5 = read_t5(rd, cfg) if mode == "calibration" else None
    join = mq_join(p30, v112, v113["units"], t5)
    s42 = cfg["v0.42"]
    raw = rd.text(s42["raw_ref"], s42["raw"])
    records = [json.loads(line) for line in raw.splitlines() if line.strip()]
    coded_b = read_coded_b(rd, s42["scored_ref"], s42["coded_dir"])
    classes, units13 = _v13_inputs(v113)
    models = [m for m in v113["panel_models"] if m not in v113["dropped_models"]]
    stats = g_pipeline(records, coded_b, units13, classes, models)
    parity = mq_parity(v113, stats, v112, p30)
    cov_rules = cov_rules_from_3_0(s30["coverage_rule"])
    extra = {}
    if mode == "dissociation":
        no_gem = [m for m in models if m != GEMINI]
        extra["G_noGem"] = _to_coder(g_pipeline(records, coded_b, units13, classes, no_gem), v113["v13key"])
        sp = cfg["v1.22"].get("g_star_pool")
        if sp:
            extra["Gpool"] = {(r["substrate"], r["brand"]): _num(r.get("value"))
                              for r in rd.rows(cfg["v1.22"]["ref"], sp)}
    units = build_units(p30, cov_rules, v113["units"], t5, extra)
    b = {"units": units, "cov_rules": cov_rules, "v113": v113, "join": join,
         "parity": {k: v for k, v in parity.items() if not k.startswith("_")},
         "h6": dict(v113["h6"], keys=parity["_h6_keys"]), "records": records,
         "units13": units13, "classes": classes, "models": models}
    if mode == "dissociation":
        sp = cfg["preview"]
        b["preview"] = rd.json(sp["ref"], sp["results"]) if rd.exists(sp["ref"], sp["results"]) else None
        sq = cfg["sq"]
        s30p = cfg["aias_3_0"]["sq_profile"]
        if rd.exists(cfg["aias_3_0"]["ref"], s30p):
            sq_p = read_3_0_profile(rd, cfg["aias_3_0"], s30p)
            sq_coded = read_coded_b(rd, sq["ref"], sq["coded_dir"])
            g_sq = _to_coder(g_pipeline(records, sq_coded, units13, classes, models), v113["v13key"])
            b["sq_units"] = build_units(sq_p, cov_rules, {k: dict(u, G=g_sq.get(k)) for k, u in v113["units"].items()})
            b["sq_reason"] = None
        else:
            b["sq_units"], b["sq_reason"] = None, f"AIAS 3.0's S-Q profile {s30p} does not exist at its data lock"
    return b


def dissociation_doc(b: dict, gdoc: dict, n_perm: int, n_boot: int) -> dict:
    units = b["units"]
    core = dissociation_core(units, PRIMARY_SEEDS, n_perm, n_boot, True, b["h6"])
    g4 = preview_rows(b.get("preview"))
    cls = class_block(core, g4)
    prim = _brief(core, g4)
    sens = sensitivities(units, g4, n_perm)
    res = gdoc.get("results") or {}
    hb2 = res.get("HB2") or {}
    vv = gdoc.get("verdicts") or {}
    return {"U4": core["U4"], "U4_bound": "U4 is a subset of the 33 units of v1.13 H6 (07d0e6c)",
            "verdicts": {"H4_G_Joint": core["H4_G_Joint"]["verdict"],
                         **{n: t["verdict"] for n, t in core["pairs"].items()}},
            "H4_G_Joint": core["H4_G_Joint"], "pairs": core["pairs"], "G4_preview_rows": g4,
            "class": cls, "W10_label": W10,
            "sensitivities": sens, "verdict_changes": verdict_changes(prim, sens),
            "S_Q": sq_block(b.get("sq_units"), prim, g4, n_perm, sq_curly_count(b["records"]), b.get("sq_reason")),
            "descriptives": {**descriptives(units, u4_keys(units)),
                             "D3_G_t4_t5_carried": {"HB2": {"verdict": vv.get("HB2"), "rho_pw": hb2.get("rho_pw"),
                                                            "n": hb2.get("n")}, "HB3": {"verdict": vv.get("HB3")}}},
            "W6_part_retest": {"HB2": vv.get("HB2"), "rho": hb2.get("rho_pw"), "n": hb2.get("n"),
                               "HB3": vv.get("HB3")},
            "seeds": {"primary": PRIMARY_SEEDS, "dissociation_bootstrap": SEEDS["dissociation_bootstrap"]}}


def class_doc(root: Path, cfg: dict) -> dict:
    """--class: the class of section 6.2 from the dissociation output and W1 from the calibration output."""
    od = root / cfg["out_dir"]
    docs = {}
    for m in ("calibration", "dissociation"):
        p = od / cfg["out_names"][m]
        if not p.exists():
            raise Halt(f"--class needs {p.relative_to(root)} (run --{m} first)")
        docs[m] = (json.loads(p.read_text(encoding="utf-8")), P6.sha256_bytes(p.read_bytes()))
    d, c = docs["dissociation"][0], docs["calibration"][0]
    again = classify(d["H4_G_Joint"]["verdict"], d["pairs"]["H4_G_Cov_U4"]["verdict"],
                     (d.get("G4_preview_rows") or {}).get("rows"))
    if again["class"] != d["class"]["class"]:
        raise Halt(f"class recomputed {again['class']} differs from the dissociation output {d['class']['class']}")
    w1 = W1[c["outcome"]]
    if c["outcome"] == "CANDIDATE COMPOSITE" and c.get("selected"):
        w1 = w1.replace("[candidate]", c["selected"])
    return {"class": d["class"], "W1_composite_sentence": w1, "calibration_outcome": c["outcome"],
            "best_rho_A_P": c.get("best_rho_A_P"), "W10_label": W10,
            "sources": {m: {"file": cfg["out_names"][m], "sha256": s} for m, (_, s) in docs.items()}}


def run(mode: str, root: Path = ROOT, cfg: dict = CONFIG, n_perm: int = N_PERM, n_boot: int = N_BOOT) -> dict:
    if mode not in cfg["out_names"]:
        raise ValueError(mode)
    root = Path(root)
    out_rel = f"{cfg['out_dir']}/{cfg['out_names'][mode]}"
    log_rel = f"{cfg['out_dir']}/inputs_read_aias_4_0_{mode}.json"
    refuse_existing(root, [out_rel, log_rel])
    lock = mq_lock(root, cfg)
    rd = P6.Reader(root)
    checks = {"MQ_Lock": lock}
    try:
        try:
            gdoc, gb = read_gate(rd, cfg)
            checks["MQ_Gate"] = mq_gate(gdoc, gb, cfg)
            s30 = read_3_0_status(rd, cfg)
            checks["G5_AIAS_3_0"] = s30
            if mode == "class":
                body = class_doc(root, cfg)
            else:
                b = load_bundle(rd, cfg, mode, s30)
                checks.update(MQ_Join=b["join"], MQ_Parity=b["parity"])
                if mode == "calibration":
                    body = calibration(b["units"], b["cov_rules"], n_boot)
                    body["selected_rule"] = {"CAL_RULE": "G* (v1.13 section 2.4), floor g_b >= 6, D_b recorded",
                                             "share_rated_112": sum(1 for u in b["units"].values() if _f(u["G"]))
                                             / len(b["units"]),
                                             "coverage_rules": b["cov_rules"]}
                else:
                    body = dissociation_doc(b, gdoc, n_perm, n_boot)
        except P6.Halt as e:
            raise Halt(str(e)) from e
    except Halt as e:
        if not isinstance(e, Refused):
            _write_json(root / cfg["out_dir"] / "halts" / f"halt_{mode}_{datetime.now(timezone.utc):%Y%m%dT%H%M%S%fZ}.json",
                        {"mode": mode, "halt": str(e), "checks": checks, "inputs_read": rd.log, "utc": _now()})
        raise
    checks["MQ_Inputs"] = {"n_inputs": len(rd.log), "file": log_rel}
    blind = mq_blind(root, cfg)
    checks["MQ_Blind"] = blind
    doc = {"phase": PHASE_ID, "mode": mode, "prereg_tag": cfg["prereg_tag"], "written_utc": _now(),
           "label": blind["label"], "checks": checks, "locked_code": LOADED, "draws": {"permutation": n_perm,
                                                                                    "bootstrap": n_boot},
           **body}
    _write_json(root / log_rel, {"mode": mode, "inputs": rd.log, "locked_code": LOADED, "utc": doc["written_utc"]})
    _write_json(root / out_rel, doc)
    return doc


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="AIAS 4.0 release scorer (written before the lock; run once per mode)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--calibration", action="store_true", help="section 4 -> outputs/aias_4_0_calibration.json")
    g.add_argument("--dissociation", action="store_true",
                   help="section 5 + 10 (sensitivities, S-Q, descriptives) -> outputs/aias_4_0_dissociation.json")
    g.add_argument("--class", dest="cls", action="store_true",
                   help="section 6.2 class from the two outputs -> outputs/aias_4_0_class.json")
    a = ap.parse_args(argv)
    mode = "calibration" if a.calibration else "dissociation" if a.dissociation else "class"
    try:
        doc = run(mode)
    except Refused as e:
        print(f"[AIAS 4.0] REFUSED: {e}", file=sys.stderr)
        return 3
    except Halt as e:
        print(f"[AIAS 4.0] HALT: {e}", file=sys.stderr)
        return 2
    print(f"[AIAS 4.0] --{mode} written: {CONFIG['out_dir']}/{CONFIG['out_names'][mode]}"
          + (f"  ({doc['label']})" if doc.get("label") else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
