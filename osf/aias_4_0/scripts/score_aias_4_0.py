#!/usr/bin/env python3
"""
score_aias_4_0.py - AIAS(TM) 4.0 release scorer: calibration of four scores (section 4), four-score dissociation
(section 5), the mechanical class (section 6.2), sensitivities and S-Q (section 10), checks (section 11.2).

STATUS: written BEFORE the lock; brought from r0 (1f4f107) to pre-registration r1
(osf/aias_4_0/prereg/PRE_REGISTRATION_aias_4_0.md at f6c022a, git blob 218e0135, the text sent to the pre-registrant;
PREREG_IMPLEMENTED below) and TESTED ON SYNTHETIC DATA ONLY. No statistic of the release has been computed on real data.
MQ_Lock refuses unless the pre-registration at tag aias-4-0-prereg-r1 is byte for byte the r1 text this scorer
implements (git blob pinned): a locked text that differs needs the scorer brought to it first.
Refs and paths marked [pre-run] name files that do not exist yet (v1.22 Stage 1, v0.45's scored t5, AIAS 3.0's and
the Preview's data-lock tags); each reader halts if a file or column it needs is missing.
The pre-registration prose is authoritative; where it is silent the choice is listed in SCORER_NOTES.

Modes (section 11.3; each runs once and refuses to overwrite its output):
  --calibration   -> osf/aias_4_0/outputs/aias_4_0_calibration.json   (section 4: 8 candidates, K1_4-K3_4, selection)
  --dissociation  -> osf/aias_4_0/outputs/aias_4_0_dissociation.json  (section 5 primary, G4 rows, class,
                     section 10.1 sensitivities, section 10.2 S-Q, descriptives D1-D4: one run)
  --class         -> osf/aias_4_0/outputs/aias_4_0_class.json         (section 6.2 / 11.4: class, HEADLINE,
                     REPORT_HEADLINE and W1 from the two outputs above; no new statistic)
Every mode first runs MQ_Lock, MQ_Concurrent (section 2.1 R4: refuses to start beside a collection, a paid judge
run, v1.22's re-audit or another release scorer), MQ_Gate (GB from v1.22's Stage 1 output must equal PASS), MQ_PreT5
(section 11.2; records the times, never halts by itself), the AIAS 3.0 data-lock check (G5; its output files equal
their SHA-256 at 776099b), MQ_Inputs (every input via `git show`, logged with commit, blob and SHA-256), MQ_Join and
MQ_Parity under REPRO_RULE_4 (section 2.1 R1); MQ_Blind labels, never halts; MQ_SQ4 refuses the S-Q block only.

LOCKED CODE (imported unchanged; nothing vendored). Each module is read with `git show REF:PATH` from this
repository, its git blob checked against the pin below, and executed as a module (load_locked):
  score_v1_12.py            v1.12-prereg-r1   blob 11cded95  rho_w (centred), paired, perm_p, bootstrap, bands, floor
  score_v1_13.py            07d0e6c           blob 7ac062d9  G* (brand_stats, build_answers, ...), H6's rho_w
  score_aias_6_0_preview.py aias-6-0-preview-prereg-r1 blob 2fdc2205  i_test (R_adj form), ORDER, Reader,
                                              verify_manifest, git helpers
  score_v1_10.py, score_v1_14.py  (v1.10-prereg-r2, v1.14-prereg-r2): the Preview's own imports
  score_aias_3_0.py         776099b (AIAS 3.0's release runs) blob ed3e0739  Cov*_shr (cov_from_table, load_world),
                                              loaded only when Cov*_shr is built (N5)
v1.9 (score_v1_9.py): its K1-K3 rules and FLOOR/SHRINK/ADD/MOD forms are transcribed (N3), not imported.

SCORER_NOTES (choices where the text is silent; none changes a test, band, floor, seed or rule). N1-N16 were written
at r0; N5, N7, N10, N11, N13-N15 were rewritten at r1, N17-N26 added at r1 (section 2.1 R1-R5, MQ_PreT5, MQ_SQ4).
 N1  Unit key = (substrate "v0.19".."v0.23", brand) as v1.12's unit table writes it; v1.13 units mapped through the
     coder_key column of its brand_domains file at 07d0e6c (as the Preview, its N1).
 N2  rho_w = score_v1_12.rho_w (centred) on score_v1_12.paired (categories with < 5 units dropped); n floor =
     score_v1_12.below_n_floor (30 units, 3 categories); permutation = score_v1_12.perm_p (second variable
     permuted within category, two-sided); bootstrap = score_v1_12.bootstrap (95% percentile, 10,000 draws).
 N3  v1.9's constraints() is not imported: it uses v0.41's uncentred rho without the >= 5 rule and tests one pair.
     K1_4/K3_4 are transcribed with r0 section 2's rho_w. A constraint whose rho is not finite fails (v1.9's rule).
     No n floor is applied to K1_4-K3_4 (v1.9 had none).
 N4  K1_4's "AIAS 3.0's K1_3 for the Coverage member": |rho_w(Cov_cand, P)| <= 0.50 and |rho_w(Cov_cand, C*)| <= 0.50.
 N5  (r1, section 4.3) Coverage input = "Cov*" (AIAS 3.0's released Cov*: aias_3_0_profile.csv Cov_star where
     Cov_rated = 1) or "Cov*_shr" (3.0 section 4.3: w = n_b / (n_b + 14), shrunk toward 50), built with AIAS 3.0's
     own cov_from_table / load_world at 776099b (the code that produced the released set), primary coding for the
     primary and its S-Q world (--sq-ref 779da4c) for S-Q; the rebuilt FLOOR Cov* must equal the profile's Cov* under
     R1 (b) or the run halts. Nothing depends on 3.0's selected candidate any more. Cov*_mid only in SJ.
 N6  SHRINK for G*: G*_u = 100 o/g for units with a D_b and g >= 1; G_bar_c = 100 sum(o)/sum(g) over the category's
     units with a D_b (g = 0 adds nothing); w = g/(g + 6). Units without a D_b or with g = 0: NOT RATED. At t5 the
     same with t5's g and o and t5's G_bar_c.
 N7  Selection criterion rho_w(A_t4, A_t5+) on the pairwise-complete set of the 112 units (A_t5+ is undefined where
     P_t5 is). C*_t5 = 100 (1 - phi_t5_S0 / 9) when the partition is "defined", 100 when "saturated", else NOT RATED,
     rated only with >= 6 t5 N3 S0 mentions (v1.13 N13/N16 rule). A passing candidate whose criterion is not finite
     cannot be selected (r1 section 4.5); if no passing candidate has a finite criterion, the outcome is CANDIDATE
     COMPOSITE with composite.selected = null, W1 not written and the reason given (open question Q3 at r1).
     Ties (r1): criterion >= best - 0.01 is tied, inclusive (compared as >= best - 0.01 - 1e-12, as AIAS 3.0's
     select()); then FLOOR over SHRINK (Grounding), Cov* over Cov*_shr, ADD4 over MOD4, lexicographically.
 N8  Seed 404010 (calibration bootstrap) bootstraps K2_4's rho_w(A, P) for each candidate; 404011 bootstraps the
     selection criterion; 404020 bootstraps the three U4 pairwise rows and H4_G_Joint's R_adj (same seed, same
     U4 groups, hence the same within-category resamples; R_adj's interval carries the share of draws at 0, r1 R2
     (iii)). All report-only (R2 (iv)).
 N9  H4_G_Joint = the Preview's i_test (target G, predecessors [P, C, Cov]) with its seed table patched to 404001
     for the call only. The I-test is always on centred ranks (the Preview's own rule), so SB changes only the
     pairwise rows.
 N10 H4_G_Cov_U4 is carried from v1.13 H6 when U4's entering units equal H6's (v1.13's paired set of G* and
     Cov*_N3): the release's rho_w must reproduce H6's under R1 (c) (|diff| < 0.01, n and keys exact; else halt) and
     the verdict is H6's. By r0b's count U4 (32) is not H6's set (33), so the row is expected to be computed.
 N11 (r1, section 5.4) G4: the Preview's `descriptive_marginal_pairs` with G (class C if one against P, C or Cov is at
     |rho| >= 0.50). If the Preview's own record put G into K, its G* I-test and status are read instead of the
     descriptive rows: status NOT DISTINCT counts as class C, PARTLY DISTINCT as class B (after C and U); its S-test
     rows with G are printed, not class-bearing.
 N12 Sensitivities recompute H4_G_Joint and the three U4 rows themselves (no carried verdict; no bootstrap) with
     their seed (404030-404038 in section 10.1's order; 404039 unused) and print the class under each; SC uses
     404033 for every category; SI uses 404036 for both floors. An input a sensitivity needs that does not exist
     is reported "not computed" with the reason.
 N13 (r1, section 10.2) S-Q: P, C*, Cov* (and mentions, Cov*_mid) from v1.12's S-Q unit table
     (osf/methodology/v1_12/sensitivity/v112_unit_table_SQ.csv at 779da4c, the run 3.0 used); Cov*_shr from 3.0's
     S-Q world at 779da4c; G*_t4 with v1.13's functions on v0.45's t4 S-Q coded tables (47f1748), t4's raw answers
     unchanged. The dissociation is recomputed on the S-Q set with the primary seeds; a changed label is
     "coding-sensitive"; U4 under S-Q is reported. In --calibration the eight rows are recomputed under S-Q; the S-Q
     selection needs v0.45's t5 S-Q output (CONFIG v0.45_sq) and is "not computed" without it. The curly-only
     count of S1 answers is always printed.
 N14 (r1) MQ_Parity under REPRO_RULE_4: (a) G*_t4 recomputed: keys, rated flags exact, G*, g, o, m within 1e-9;
     (b) H6's rho_w within 0.01 (strict), n exact; (c) AIAS 3.0's profile equals its pinned SHA-256 and its P, C*,
     Cov* and flags equal v1.12's unit table at 949be61 (P_defined <-> P_comparator defined, C_rated <->
     C_star_comparator defined, Cov_rated <-> rated == 1; values within 1e-9). Every value beyond 1e-9 but within
     tolerance is listed with its path and both values. Halts write a record to outputs/halts/ before exiting.
 N15 (r1) G5: AIAS 3.0's class is CLASS.class of aias_3_0_dissociation.json (the file must equal its SHA-256 at
     776099b, which the data-lock tag must leave unchanged); class C refuses every mode. 3.0's W1 sentence
     (primary.composite.sentence of its calibration file) is printed verbatim beside 4.0's (section 6.3 W1).
 N16 MQ_Blind: every file under outputs/ committed at HEAD must first appear after the tag's date; else the
     run's statistics carry "exploratory (MQ_Blind)" and the run says a DEVIATIONS entry is due (no halt).
 N17 (R1) REPRO_RULE_4 = {exact: keys, flags, n, labels; per-unit scores and counts |diff| <= 1e-9; re-computed
     statistics |diff| < 0.01}. The 3.0 inputs read rather than recomputed are checked by SHA-256 pins.
 N18 (R2) Intervals: V12.bootstrap's percentile on the finite draws is kept only when the finite draws are at least
     95% of the draws (9,500 of 10,000; the same share for test-sized draws); otherwise ci95 = null with the label
     "not computable (k of N draws non-finite)". No output field carries a step-up.
 N19 (R3) No field is named "best". composite.selected = {candidate, rho_A_P, criterion, n} (null under NO
     COMPOSITE); composite.min_abs_rho_A_P = {candidate, value, label "smallest of the eight"}; CAL_RHO_AP and W1
     follow R3; check_sentences() refuses to write if a sentence names a candidate other than the selected one.
 N20 (R4) MQ_Concurrent runs after the overwrite check and MQ_Lock (both read only local files) and before any input
     is read; it reads `ps -axo pid=,ppid=,command=`, ignores this process and its ancestors, and refuses on a match
     of CONCURRENT_PATTERNS. The record (patterns, matches, UTC) is written to outputs/mq_concurrent/ only once the
     lock is verified, so nothing lands in outputs/ before the lock.
 N21 (R5) Below a floor a statistic is still computed and printed (rho_w; R_adj via the Preview's own
     _centred_matrix/_r2 whenever n - c - 3 >= 1), labelled "below the floor, descriptive", verdict UNDETERMINED.
     verdict_changes() marks each change "UNDETERMINED by the floor" or "change of band".
 N22 MQ_PreT5 (section 11.2): tag time vs t5's first recorded call (min started_utc of v0.45's t5_raw.jsonl), the
     first commit adding v0.45's v45_verdicts.json and the first commit adding v1.22's Stage 1 output. Tag before
     the first call: times written, nothing else. Otherwise the run refuses until an entry naming MQ_PreT5 has been
     appended to anchor/DEVIATIONS.md after the lock ("before any release statistic"), then labels every t5-based
     input; if the tag also follows either scored commit, --calibration refuses: the split-half replacement (choice 9's
     alternative) is not defined for four scores in r1 (open question Q1).
 N23 MQ_SQ4: before the S-Q block, G*_t4 recomputed from the primary coded tables must reproduce units[] under
     REPRO_RULE_4; otherwise the S-Q block is "refused (MQ_SQ4)" and the primary is written.
 N24 Section 5.1: a U4 count other than 32 refuses --dissociation until anchor/DEVIATIONS.md carries, after the
     lock, a line containing "U4 = <n>" ("logged ... before any statistic").
 N25 Candidate names: "<form> | <Coverage input> | G* <low-count rule>", e.g. "ADD4 | Cov* | G* FLOOR".
 N26 PREREG_IMPLEMENTED (version, text commit, git blob, SHA-256) is written into every output; MQ_Lock compares the
     pre-registration at the tag with its git blob.
 N27 (after the lock; rehearsal of 2026-11-29) C*_t5's mention count. Section 4.5 reads "C*_S0,t5" and section 3
     defines C* as AIAS 3.0's released C* = v1.12's C_star_comparator (v1.12 section 2.6: rated only with >= 6 N3 S0
     Phase B recall mentions); K3_4 names the same count at t4. v0.45's unit table (score_v0_45.score) writes
     pi_t5_S0, phi_t5_S0 and phi_partition_t5_S0 but no mention count, so the count is derived, not read: v1.12's
     own rule (comparators_t4: S0, the N3 models, runs 1-3, coded Phase B `mentioned`, calls outside the design or
     with another served ID excluded by t4_excluded) applied to v0.45's coded t5 tables and raw calls at v0.45's
     scored ref. Check: pi_hat recomputed from the same counts (V12.pi_hat_t4) must equal v0.45's pi_t5_S0 for
     every unit within 1e-9 (R1 (b)), so the counts come from v0.45's own analysis set; otherwise the run halts.
     No rule, floor or band changes.
 N28 (after the lock; rehearsal of 2026-11-29) MQ_Lock reads the anchor the lock actually wrote: `files[]` with each
     file's SHA-256 (checked against the manifest's lines) and the manifest's git blob (checked against the tag), as
     AIAS 3.0's MQ_Lock does; the anchor has no `lock_manifest_sha256`, which r1's scorer required, so every real
     run refused at MQ_Lock. A run must start from a tree that holds the lock's anchor and manifest (a branch that
     contains 2334c05).
 N29 (after the lock; rehearsal of 2026-11-29) G4 reads the Preview's results file as its --run writes it
     (score_aias_6_0_preview.py at its tag: doc["K"] at the top, and doc["structure"] holding S_tests, I_tests,
     status and descriptive_marginal_pairs). r1's reader looked only at the top level, so a real file gave G4 no
     rows at all and a Grounding row at |rho| >= 0.50 could not set class C. A flat file is still read; a file with
     neither block counts as "no rows issued".
 N30 (after the lock; rehearsal of 2026-11-29) Section 4.5 computes A_t5+ "with P, C*, G* at t5". For the four
     G* SHRINK candidates G*_shr at t5 needs each unit's g and o at t5; v1.22's Stage 1 writes only G*_t5
     (CONFIG g_stats_t5 = None, open question Q4). r1's code then gave every unit G*_shr,t5 = NOT RATED and still
     computed a criterion, so A_t5+ carried no Grounding at all for those four candidates (MOD4: factor 0.5 for
     every unit; ADD4: the mean of the other three) and they could be selected on a retest that never re-measured
     Grounding. Now, with no unit's g and o at t5, a SHRINK row's criterion is "not computable" and, by section
     4.5, it cannot be selected; FLOOR rows are unchanged. Supplying g_stats_t5 restores all eight.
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
import os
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
PREREG_PATH = "osf/aias_4_0/prereg/PRE_REGISTRATION_aias_4_0.md"
# The pre-registration text this scorer implements (N26). PREREG_COMMIT is the lock commit (written in after the lock,
# as AIAS 3.0 scorer pins its own); MQ_Lock checks the tag names it and the locked file is r1 git blob.
PREREG_IMPLEMENTED = {"version": "r1", "path": PREREG_PATH, "branch": "aias-4.0-draft",
                      "text_commit": "f6c022a47b7d6403f1d3806b921142326e5ac6bc",
                      "git_blob": "218e013537b34281fca17610ec060f2c341d5602",
                      "sha256": "caf799185725f905c5de3ecbdaf34ccf5da33478bfe76a46fdf6d5a994ff86de"}
PREREG_COMMIT = "fffb9f860e172361bab3ec415225620e904a76c1"   # tag aias-4-0-prereg-r1 (Sun 2026-11-29 22:30 CT)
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
    # AIAS 3.0's release scorer as it ran at 776099b (N5); loaded lazily, only to build Cov*_shr
    "score_aias_3_0": {"ref": "776099b", "path": "osf/aias_3_0/scripts/score_aias_3_0.py",
                       "blob": "ed3e07396ffda604024fdff7ff149e1a51027659", "deps": ("score_v1_12",)},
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
SCORE_TOL = 1e-9                                                 # section 2.1 R1 (b): per-unit scores and counts
STAT_TOL = 0.01                                                  # section 2.1 R1 (c): |diff| < 0.01, strict
PARITY_TOL = SCORE_TOL
REPRO_RULE_4 = {"exact": ["unit keys", "rated flags", "unit sets", "n per set and per category", "labels",
                          "non-numeric values", "coded cells and registries", "presence of every leaf, row, column"],
                "per_unit_scores_and_counts_abs_diff_le": SCORE_TOL, "statistics_abs_diff_lt": STAT_TOL}
BOOT_MIN_FINITE_SHARE = 0.95                                     # section 2.1 R2 (ii): 9,500 of 10,000
U4_COUNTED = 32                                                  # section 5.1 (r0b's read-only count)
AIAS_3_0_W1_LABEL = "AIAS 3.0's W1 sentence, verbatim (section 6.3 W1)"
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
LOW_RULES, COV_RULES, FORMS = ("FLOOR", "SHRINK"), ("Cov*", "Cov*_shr"), ("ADD4", "MOD4")   # section 4.3 (r1)
CANDIDATE_ORDER = [(lo, cv, fm) for lo in LOW_RULES for cv in COV_RULES for fm in FORMS]   # 2 x 2 x 2 = 8
SIMPLICITY = {"FLOOR": 0, "SHRINK": 1, "Cov*": 0, "Cov*_shr": 1, "ADD4": 0, "MOD4": 1}     # section 4.5 ties
COV_FIELD = {"Cov*": "Cov", "Cov*_shr": "Cov_shr"}
# MQ_Concurrent (section 2.1 R4): collections, paid judge runs, v1.22's re-audit, another release scorer
CONCURRENT_PATTERNS = {
    "collection (acquire_v*.py)": r"acquire_v[0-9][\w.]*\.py",
    "paid judge run (judge*.py)": r"\bjudge\w*\.py",
    "v1.22 brand-site re-audit": r"v1_22\S*(re_?audit|audit)\w*\.py|(re_?audit|audit)\w*v1_22\w*\.py",
    "another release scorer (score_aias_*.py)": r"score_aias_[0-9]+_[0-9]+\w*\.py",
}


def cand_name(spec) -> str:
    """N25: '<form> | <Coverage input> | G* <low-count rule>'."""
    low, cov, form = spec
    return f"{form} | {cov} | G* {low}"


CANDIDATE_NAMES = [cand_name(c) for c in CANDIDATE_ORDER]
GB_PASS = "PASS"
DENON = ("v0.19", "Denon")
COI_UNITS = [DENON, ("v0.22", "Chevrolet"), ("v0.22", "BMW"), ("v0.22", "Bentley"), ("v0.23", "S03"),
             ("v0.20", "Eucerin")]          # section 15 / S-COI; v1.12's unit table keys v0.23 as S01-S24 and
#                                             S03 = Jack Daniel's (= AIAS 3.0's COI_UNITS); MQ_Join checks the keys
CODER_SUB = {"v19": "v0.19", "v20": "v0.20", "v21": "v0.21", "v22": "v0.22", "v23": "v0.23"}
N_UNITS = 112
GEMINI = "gemini-4-argon"
SQ_NAMES = {"Paula's Choice": re.compile(r"paula[’‘]s choice", re.I),
            "L'Oréal Paris": re.compile(r"l[’‘]or[eé]al paris", re.I)}
SQ_STRAIGHT = {"Paula's Choice": re.compile(r"paula's choice", re.I),
               "L'Oréal Paris": re.compile(r"l'or[eé]al paris", re.I)}

# ===========================================================================
# CONFIG: the one input block. [pre-run] = a file that does not exist yet (its reader halts if it is missing).
# ===========================================================================
PHASE_DIR = "osf/aias_4_0"
CONFIG = {
    "prereg_tag": PREREG_TAG,
    "prereg_text": {"path": PREREG_PATH, "git_blob": PREREG_IMPLEMENTED["git_blob"], "lock_commit": PREREG_COMMIT},
    "u4_expected": U4_COUNTED,
    "manifest": f"{PHASE_DIR}/prereg/LOCK_MANIFEST_aias_4_0.sha256",
    "anchor": f"{PHASE_DIR}/anchor/git_anchor_aias_4_0.json",
    "deviations": f"{PHASE_DIR}/anchor/DEVIATIONS.md",
    "out_dir": f"{PHASE_DIR}/outputs",
    "out_names": {"calibration": "aias_4_0_calibration.json", "dissociation": "aias_4_0_dissociation.json",
                  "class": "aias_4_0_class.json"},
    # MQ_Gate: v1.22 Stage 1 (GB). [pre-run: the scored commit holding outputs/stage1/]
    "v1.22": {"ref": "v1.22-stage1-scored",                                                     # [pre-run]
              "lock_tag": "v1.22-prereg-r1",
              "stage1": "osf/methodology/v1_22/outputs/stage1/v122_stage1.json",
              "g_star_t5": "osf/methodology/v1_22/outputs/stage1/g_star_t5_v1_22.csv",          # HB2's file
              "g_stats_t5": None,           # [pre-run] per-unit g, o at t5 (SHRINK at t5); v1.22 Stage 1 writes
              #                               none by its locked text (open question Q4)
              "g_star_pool": None},         # [pre-run] per-unit G*_pool (SG); v1.22 Stage 1 writes none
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
    # mentions (K3) = t4_mentions_N3_S0 and Cov*_mid (SJ) = cov_star_mid_S8, as AIAS 3.0's N1 reads them
    "v1.12": {"ref": "949be61", "unit_table": "osf/methodology/v1_12/v112_unit_table.csv",
              "scorer": "osf/methodology/v1_12/scripts/score_v1_12.py",
              "scorer_blob": "11cded95437fd2ed30c1cdf1120b23a5a3cebe2d",
              "columns": {"P": "P_comparator", "C": "C_star_comparator", "Cov": "cov_star", "rated": "rated",
                          "Cov_N3": "cov_star_N3", "mentions": "t4_mentions_N3_S0", "Cov_mid": "cov_star_mid_S8"}},
    # P, C*, Cov* (section 3, r1): AIAS 3.0's released score set; today at 776099b, the data-lock tag must leave
    # every file below unchanged (SHA-256 pinned, section 2.1 R1)
    "aias_3_0": {"ref": "aias-3-0-data-locked",                                                # [pre-run: tag]
                 "results_commit": "776099b",
                 "profile": "osf/aias_3_0/outputs/aias_3_0_profile.csv",
                 "calibration": "osf/aias_3_0/outputs/aias_3_0_calibration.json",
                 "dissociation": "osf/aias_3_0/outputs/aias_3_0_dissociation.json",
                 "sha256": {"profile": "4dfbc915a229ef3a43313577dd111999c28252385d8db50e2f849e09d7fb77af",
                            "calibration": "5999d31fa3a72716fc9d690fb08ca6dbeae753e31e05f28ec8d710b7c1271935",
                            "dissociation": "1f24985d5fe548ee2d8b681af11f99534da9dfbf636a79585ada6c4ef5ea5458"},
                 "columns": {"P": "P", "C": "C_star", "Cov": "Cov_star"},
                 "flags": {"P": "P_defined", "C": "C_rated", "Cov": "Cov_rated"},
                 "sq_ref": "779da4c"},          # AIAS 3.0's --sq-ref (its S-Q world for Cov*_shr under S-Q)
    # t5 P and C* for the selection (section 4.5) [pre-run: v0.45's scored commit; columns checked at read]
    "v0.45": {"ref": "v0.45-scored", "unit_table": "osf/v45/v45_unit_table.csv",              # [pre-run]
              "verdicts": "osf/v45/v45_verdicts.json", "t5_raw": "osf/v45/data/t5_raw.jsonl",   # MQ_PreT5
              # N27: v0.45 writes no mention count; t5's N3 S0 recall mentions are counted from its coded
              # Phase B tables with v1.12's comparator rule, and checked against its pi_t5_S0
              "coded_dir": "osf/v45/data/coded",                                                  # [pre-run]
              "columns": {"P": "P_t5_S0", "phi": "phi_t5_S0", "partition": "phi_partition_t5_S0",
                          "pi": "pi_t5_S0"}},                                                 # [pre-run]
    # S-Q at t5 for section 4.5 (v0.45 Entry 2, quotes_v0_45.py --t5); None = not supplied -> "not computed"
    "v0.45_sq": None,                                                                          # [pre-run]
    # G4 (section 5.4) [pre-run: the Preview's data-lock ref]
    "preview": {"ref": "aias-6-0-preview-data-locked",                                         # [pre-run]
                "results": "osf/aias_6_0_preview/outputs/results_aias_6_0_preview.json"},
    # S-Q (section 10.2, r1): G* from v0.45's t4 S-Q coded tables; P, C*, Cov* from v1.12's S-Q unit table
    "sq": {"ref": "47f1748", "coded_dir": "osf/v45/sensitivity/t4_SQ/coded",
           "v112_ref": "779da4c", "v112_unit_table": "osf/methodology/v1_12/sensitivity/v112_unit_table_SQ.csv"},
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
    if out["below_n_floor"]:
        out["label"] = BELOW_FLOOR_LABEL                       # section 2.1 R5: printed, verdict UNDETERMINED
    out["p_perm"] = (V12.perm_p(x, y, g, rho, seed, "two", n_perm, centred)
                     if (n_perm and _f(rho)) else None)
    out["perm_seed"] = seed if n_perm else None
    if n_boot and _f(rho):
        b = V12.bootstrap(g, boot_seed, n_boot, lambda i: {"rho_w": V12.rho_w(x[i], y[i], g[i], centred)})
        out["interval"] = interval_r2(b["rho_w"], n_boot, boot_seed)
    out["_keys"] = [tuple(k) for k in keys]
    return out


BELOW_FLOOR_LABEL = "below the floor, descriptive"


def interval_r2(b: dict, n_boot: int, seed: int | None, draws_at_zero: int | None = None) -> dict:
    """Section 2.1 R2: an interval records n_draws (finite) and dropped_nonfinite; the percentile interval (on the
    finite draws, V12.bootstrap) is kept only when at least 95% of the draws are finite (9,500 of 10,000), else
    ci95 = null with the label; an R_adj interval also gives the share of draws at 0; never a verdict input."""
    n_fin, dropped = int(b.get("n_draws", 0)), int(b.get("dropped_nonfinite", 0))
    ok = n_boot > 0 and n_fin >= math.ceil(BOOT_MIN_FINITE_SHARE * n_boot)
    out = {"ci95": b.get("ci95") if ok else None, "n_draws": n_fin, "dropped_nonfinite": dropped,
           "n_boot": n_boot, "seed": seed, "percentile": 95, "report_only": True}
    if not ok:
        out["label"] = f"not computable ({n_boot - n_fin} of {n_boot:,} draws non-finite)"
    if draws_at_zero is not None:
        out["share_of_draws_at_0"] = (draws_at_zero / n_fin) if n_fin else None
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
    """Section 4.3 (r1): 'Cov*' = AIAS 3.0's released Cov*; 'Cov*_shr' = 3.0's SHRINK variant (N5)."""
    f = COV_FIELD[rule]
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


COVERAGE_INPUTS = {"Cov*": "AIAS 3.0's released Cov* (v1.12 section 2.4, floor 14, >= 2 models; section 3)",
                   "Cov*_shr": "AIAS 3.0's SHRINK variant (3.0 section 4.3: w = n_b / (n_b + 14), toward 50)"}
NOT_ADOPTED_REASON = "section 4.6 default (choice 7): not adopted in 4.0"
T5_LABELS = {"after_unscored": "registered after t5's collection began, before any t5 score existed",
             "after_scored": "registered after t5 was scored; t5 selection replaced (MQ_PreT5)"}


T5_SHRINK_NOT_COMPUTABLE = ("not computable (N30): G*_shr at t5 needs each unit's g and o at t5, and v1.22's Stage 1 "
                            "writes only G*_t5 (CONFIG v1.22 g_stats_t5 = None; open question Q4); a candidate whose "
                            "criterion is not finite cannot be selected (section 4.5)")


def select_tied(rows: list) -> tuple[float, list]:
    """Section 4.5 (r1): among rows with a finite criterion, those >= the highest - 0.01 are tied (inclusive; 1e-12
    slack for float as AIAS 3.0's select()), ordered simplest first: FLOOR over SHRINK (Grounding), Cov* over
    Cov*_shr, ADD4 over MOD4."""
    fin = [r for r in rows if _f(r["partial_retest_A_t4_t5"]["rho_w"])]
    top = max(r["partial_retest_A_t4_t5"]["rho_w"] for r in fin)
    tied = [r for r in fin if r["partial_retest_A_t4_t5"]["rho_w"] >= top - TIE - 1e-12]
    tied.sort(key=lambda r: (SIMPLICITY[r["low_count_rule_G"]], SIMPLICITY[r["coverage_input"]],
                             SIMPLICITY[r["form"]]))
    return top, tied


def calibration(units: dict, n_boot: int = N_BOOT, t5: bool = True, t5_label: str | None = None) -> dict:
    """Section 4: all eight candidates, K1_4-K3_4, the partial-retest criterion rho_w(A_t4, A_t5+) with Cov* held
    at t4, the selection with ties to the simpler choice, NO COMPOSITE / CANDIDATE COMPOSITE (never adopted).
    Output fields follow section 2.1 R3 (no 'best'); intervals R2. t5=False: no t5 values (S-Q without v0.45's
    t5 S-Q output): the rows are computed, the selection is 'not computed'."""
    rows = []
    for spec in CANDIDATE_ORDER:
        low, cov, form = spec
        G4 = g_candidate(units, low, "t4")
        Cv = cov_candidate(units, cov)
        A4 = composite_map(units, G4, Cv, form, "t4")
        cons = constraints4(units, G4, Cv, A4, n_boot)
        row = {"candidate": cand_name(spec), "low_count_rule_G": low, "coverage_input": cov,
               "coverage_input_rule": COVERAGE_INPUTS[cov], "form": form,
               "share_G_rated_112": sum(1 for v in G4.values() if _f(v)) / len(units), **cons}
        if t5 and low == "SHRINK" and not any(_f(u.get("g5")) for u in units.values()):
            # N30: G*_shr at t5 needs per-unit g and o at t5; without them A_t5+ would carry no G* at all
            row["partial_retest_A_t4_t5"] = {"rho_w": None, "n": 0, "label": T5_SHRINK_NOT_COMPUTABLE}
        elif t5:
            G5 = g_candidate(units, low, "t5")
            A5 = composite_map(units, G5, Cv, form, "t5")      # Cov* held at its t4 value (section 4.5)
            rel = rho_pair(A4, A5, n_boot=n_boot, boot_seed=SEEDS["calibration_selection_bootstrap"])
            row["partial_retest_A_t4_t5"] = _public(rel)
            if t5_label:
                row["partial_retest_A_t4_t5"]["label"] = t5_label
        rows.append(row)
    fin_ap = [r for r in rows if _f(r["K2_4"]["rho_w"])]
    min_ap = min(fin_ap, key=lambda r: abs(r["K2_4"]["rho_w"])) if fin_ap else None
    comp = {"outcome": None, "selected": None, "tied": [],
            "min_abs_rho_A_P": {"candidate": min_ap["candidate"] if min_ap else None,
                                "value": abs(min_ap["K2_4"]["rho_w"]) if min_ap else None,
                                "label": "smallest of the eight"},
            "adopted": False}
    passing = [r for r in rows if r["passes_all"]]
    if not passing:
        comp.update(outcome="NO COMPOSITE", selection_note="no candidate passes K1_4-K3_4")
    else:
        comp["outcome"] = "CANDIDATE COMPOSITE"
        comp["not_adopted_reason"] = NOT_ADOPTED_REASON
        finite = [r for r in passing if t5 and _f(r["partial_retest_A_t4_t5"]["rho_w"])]
        if not t5:
            comp["selection_note"] = "selection not computed (no t5 values for this coding)"
        elif not finite:
            comp["selection_note"] = ("candidates pass K1_4-K3_4 but none has a finite partial-retest criterion "
                                      "(section 4.5: a candidate whose criterion is not finite cannot be selected)")
        else:
            top, tied = select_tied(finite)
            s = tied[0]
            comp["selected"] = {"candidate": s["candidate"], "rho_A_P": s["K2_4"]["rho_w"],
                                "criterion": s["partial_retest_A_t4_t5"]["rho_w"],
                                "n": s["partial_retest_A_t4_t5"]["n"]}
            comp["tied"] = [r["candidate"] for r in tied]
            comp["selection_note"] = (f"highest partial retest {top:.3f}; {len(tied)} within {TIE} (inclusive); "
                                      "simplest selected" if len(tied) > 1 else f"highest partial retest {top:.3f}")
    out = {"candidates": rows, "n_candidates": len(rows), "composite": comp,
           "CAL_RHO_AP": cal_rho_ap(comp), "W1_composite_sentence": w1_sentence(comp),
           "criterion_note": ("Coverage is held at its t4 value in A_t5+, so the criterion overstates reliability for "
                              "candidates that weight Coverage more (section 4.5).")}
    check_sentences(out)
    return out


W1 = {"NO COMPOSITE": ("No combination of the four scores both adds information to Presence and keeps each part "
                       "separate, so AIAS 4.0 reports four scores side by side."),
      "CANDIDATE COMPOSITE": ("One combined score ([candidate]) passed the calibration's constraints on one week of "
                              "answers; it is reported as a candidate and is not adopted until a wave that "
                              "re-measures every part confirms it.")}
AGAINST = {"K2_line": K2_MAX, "AIAS_2_0_H_NoComposite_t3": 0.969}


def cal_rho_ap(comp: dict) -> dict:
    """Section 2.1 R3 / 6.3 W1: the |rho_w(A, P)| printed against 0.95 and 0.969 is the selected candidate's under
    CANDIDATE COMPOSITE and the smallest of the eight under NO COMPOSITE, each with its candidate named."""
    if comp["outcome"] == "CANDIDATE COMPOSITE":
        s = comp.get("selected")
        if not s:
            return {"value": None, "candidate": None, "basis": "no candidate selected", "against": AGAINST}
        return {"value": abs(s["rho_A_P"]) if _f(s["rho_A_P"]) else None, "candidate": s["candidate"],
                "basis": "the selected candidate", "against": AGAINST}
    m = comp["min_abs_rho_A_P"]
    return {"value": m["value"], "candidate": m["candidate"], "basis": "smallest of the eight", "against": AGAINST}


def w1_sentence(comp: dict) -> str | None:
    if comp["outcome"] == "NO COMPOSITE":
        return W1["NO COMPOSITE"]
    s = comp.get("selected")
    return W1["CANDIDATE COMPOSITE"].replace("[candidate]", s["candidate"]) if s else None


def check_sentences(doc: dict) -> None:
    """Section 2.1 R3: refuse to write if a sentence names a candidate other than composite.selected.candidate
    (under NO COMPOSITE: if it names any candidate)."""
    comp = doc["composite"]
    sel = (comp.get("selected") or {}).get("candidate")
    for field in ("W1_composite_sentence",):
        text = doc.get(field) or ""
        named = [c for c in CANDIDATE_NAMES if c in text]
        if comp["outcome"] == "NO COMPOSITE" and named:
            raise Halt(f"section 2.1 R3: {field} names {named} under NO COMPOSITE")
        if comp["outcome"] == "CANDIDATE COMPOSITE" and any(c != sel for c in named):
            raise Halt(f"section 2.1 R3: {field} names {named}, selected is {sel!r}")
    cr = doc.get("CAL_RHO_AP") or {}
    want = sel if comp["outcome"] == "CANDIDATE COMPOSITE" else comp["min_abs_rho_A_P"]["candidate"]
    if cr.get("candidate") != want:
        raise Halt(f"section 2.1 R3: CAL_RHO_AP names {cr.get('candidate')!r}, expected {want!r}")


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
    if r["verdict"] == "UNDETERMINED" and not _f(r.get("R_adj")):
        r.update(joint_descriptive(scores, sorted(keys)))
    r["precision_note"] = PRECISION_NOTE
    return r


PRECISION_NOTE = ("Synthetic only (prereg/precision_aias_4_0.json, seed 404040): with no true overlap, at 32 brands "
                  "CONFIRMED 0.766, MARGINAL 0.191, FALSIFIED 0.043; R_adj = 0 in 0.504 of replications (section 5.2).")


def joint_descriptive(scores: dict, keys: list, j: int = 3) -> dict:
    """Section 2.1 R5: below the floor R_adj is still computed and printed whenever n - c - 3 >= 1 (the Preview's own
    centred matrix and R^2), labelled descriptive; the verdict stays UNDETERMINED; no permutation."""
    ok, n, c = P6.floor_ok([u[0] for u in keys])
    if n - c - j < 1:
        return {"label": BELOW_FLOOR_LABEL, "descriptive_note": f"R_adj not computable (n - c - {j} = {n - c - j})"}
    mat, _g = P6._centred_matrix(scores, keys, ["G", "P", "C", "Cov"])
    r2 = P6._r2(mat[:, 0], mat[:, 1:])
    r2a = 1.0 - (1.0 - r2) * (n - c) / (n - c - j)
    return {"R2": r2, "R2_adj": r2a, "R_adj": math.sqrt(max(0.0, r2a)) if _f(r2a) else NAN,
            "label": BELOW_FLOOR_LABEL, "p_perm": None}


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
            if not (_f(cov["rho_w"]) and _f(h6.get("rho")) and abs(cov["rho_w"] - h6["rho"]) < STAT_TOL
                    and cov["n"] == h6.get("n", cov["n"])):
                raise Halt(f"MQ_Parity: U4 equals H6's set but rho_w {cov['rho_w']!r} (n {cov['n']}) does not "
                           f"reproduce H6 {h6.get('rho')!r} (n {h6.get('n')}) under REPRO_RULE_4")
            cov["verdict_computed"] = cov["verdict"]
            cov["verdict"] = h6["verdict"]
            cov["source"] = "carried: v1.13 H6_Sep_Coverage (U4 equals H6's set; reproduced under REPRO_RULE_4)"
    out = {"U4": {"n": len(keys), "per_category": dict(sorted(per.items())), "units": [list(k) for k in keys]},
           "H4_G_Joint": joint, "pairs": {n: _public(t) for n, t in pairs.items()},
           "_pair_keys": {n: t["_keys"] for n, t in pairs.items()}}
    if n_boot:
        out["H4_G_Joint"]["interval"] = joint_bootstrap(units, keys, n_boot, SEEDS["dissociation_bootstrap"])
    return out


def joint_bootstrap(units: dict, keys: list, n_boot: int, seed: int) -> dict:
    """R_adj of H4_G_Joint resampled within category (report only; section 2.1 R2 (ii)-(iv)); R_adj per draw with
    the Preview's i_test (no permutation); the share of finite draws at 0 is reported."""
    keys = sorted(keys)
    ok, n, c = P6.floor_ok([u[0] for u in keys])
    if not ok or n - c - 3 <= 0:
        return {"status": "not computed (below the n floor)", "n_boot": n_boot, "seed": seed}
    kept = [u for u in keys if Counter(k[0] for k in keys)[u[0]] >= 5]
    g = np.array([u[0] for u in kept])
    zeros = []

    def fn(idx):
        sc, ks = {}, []
        for j, i in enumerate(idx):
            u = kept[int(i)]
            kk = (u[0], f"{u[1]}#{j}")
            sc[kk] = {f: units[u][f] for f in ("G", "P", "C", "Cov")}
            ks.append(kk)
        r = P6.i_test(sc, ks, "G", ["P", "C", "Cov"], 0)["R_adj"]
        if _f(r):
            zeros.append(r == 0.0)
        return {"R_adj": r}
    b = V12.bootstrap(g, seed, n_boot, fn)
    return interval_r2(b["R_adj"], n_boot, seed, draws_at_zero=sum(zeros))


def preview_rows(results: dict | None) -> dict:
    """G4 (section 5.4; N11)."""
    if results is None:
        return {"issued": False, "rows": [], "G_in_K": None}
    # N29: the Preview's --run writes its tests under "structure" (score_aias_6_0_preview.py, doc["structure"] =
    # structure(...): S_tests, I_tests, status, descriptive_marginal_pairs); "K" is at both levels
    st = results["structure"] if isinstance(results.get("structure"), dict) else results
    K = results.get("K") or st.get("K") or []
    in_k = "G" in K
    if "S_tests" not in st and "descriptive_marginal_pairs" not in st:
        # e.g. the Preview's panel check failed (structure() returns H_Structure only): no rows were issued
        return {"issued": False, "rows": [], "G_in_K": in_k,
                "note": "the Preview's results carry no S_tests and no descriptive_marginal_pairs (no rows issued)"}
    results = st
    src = (results.get("S_tests") if in_k else results.get("descriptive_marginal_pairs")) or {}
    rows = []
    for key, v in sorted(src.items()):
        parts = key.split("x")
        if len(parts) != 2 or "G" not in parts:
            continue
        partner = parts[0] if parts[1] == "G" else parts[1]
        rows.append({"pair": key, "partner": partner, "rho": _num(v.get("rho")), "n": v.get("n"),
                     "verdict": v.get("verdict"),
                     "label": ("Preview S-test (G in K; printed, the status is read)" if in_k
                               else "descriptive in the Preview")})
    out = {"issued": True, "rows": rows, "G_in_K": in_k}
    if in_k:   # r1 section 5.4: the Preview's G* I-test and status are read instead of the descriptive rows
        out["I_test_G"] = (results.get("I_tests") or {}).get("G")
        out["status_G"] = (results.get("status") or {}).get("G")
    return out


PREVIEW_STATUS_CLASS = {"NOT DISTINCT": "C", "PARTLY DISTINCT": "B"}       # r1 section 5.4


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


def classify(g2: str, g3: str, g4_rows: list | None = None, g4_status: str | None = None,
             g4_in_k: bool = False) -> dict:
    """Section 6.2, top to bottom: C, U, B, A. G4: descriptive rows (|rho| >= 0.50 against P, C*, Cov* -> C), or,
    when the Preview put G into K (r1 section 5.4), its status: NOT DISTINCT -> C, PARTLY DISTINCT -> B."""
    for v in (g2, g3):
        if v not in SEP_WORDS:
            raise Halt(f"class rule: unknown verdict {v!r}")
    hits = [] if g4_in_k else [r for r in (g4_rows or []) if r.get("partner") in ("P", "C", "Cov")
                               and _f(r.get("rho")) and abs(r["rho"]) >= SEP_FALS]
    st = PREVIEW_STATUS_CLASS.get(g4_status) if g4_in_k else None
    if g2 == "FALSIFIED" or g3 == "FALSIFIED" or hits or st == "C":
        cls, why = "C", ("G2 FALSIFIED" if g2 == "FALSIFIED" else "G3 FALSIFIED" if g3 == "FALSIFIED"
                         else f"G4 row(s) at |rho| >= 0.50: {[r['pair'] for r in hits]}" if hits
                         else "G4: the Preview's status of G is NOT DISTINCT")
    elif g2 == "UNDETERMINED":
        cls, why = "U", "G2 UNDETERMINED"
    elif g2 == "MARGINAL" or g3 in ("MARGINAL", "UNDETERMINED") or st == "B":
        cls, why = "B", (f"G2 {g2}, G3 {g3}" + ("; G4: the Preview's status of G is PARTLY DISTINCT"
                                                if st == "B" else ""))
    elif g2 == "CONFIRMED" and g3 == "CONFIRMED":
        cls, why = "A", "G2 CONFIRMED and G3 CONFIRMED"
    else:                                                     # unreachable with the four words
        raise Halt(f"class rule: no row for G2 {g2}, G3 {g3}")
    return {"class": cls, "rule": why, "G2": g2, "G3": g3, "G4_rows_class_C": [r["pair"] for r in hits],
            "G4_status": g4_status if g4_in_k else None}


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
    c = classify(core["H4_G_Joint"]["verdict"], core["pairs"]["H4_G_Cov_U4"]["verdict"], g4.get("rows"),
                 g4.get("status_G"), bool(g4.get("G_in_K")))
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
    return {"U4_n": core["U4"]["n"], "U4_per_category": core["U4"]["per_category"],
            "H4_G_Joint": {"R_adj": j.get("R_adj"), "n": j.get("n"), "categories": j.get("categories"),
                           "p_perm": j.get("p_perm"), "verdict": j.get("verdict"),
                           **({"label": j["label"]} if j.get("label") else {})},
            "pairs": {n: {"rho_w": t.get("rho_w"), "n": t.get("n"), "n_categories": t.get("n_categories"),
                          "verdict": t.get("verdict"), "below_n_floor": t.get("below_n_floor"),
                          **({"label": t["label"]} if t.get("label") else {})}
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
                 else {"status": "not computed", "reason": "G*_pool per unit not supplied (v1.22 C7) [pre-run]"})
    gn = {k: u.get("G_noGem") for k, u in units.items()}
    out["SH"] = (run_one("SH", _with_field(units, "G", gn)) if any(_f(v) for v in gn.values())
                 else {"status": "not computed", "reason": "G* without Gemini 4 Argon not computed"})
    out["SI"] = {f"floor_{fl}": run_one("SI", _with_field(units, "G", g_floor_map(units, fl))) for fl in (3, 10)}
    cm = {k: u.get("Cov_mid") for k, u in units.items()}      # r1: Cov*_mid (v1.12 S8, cov_star_mid_S8)
    out["SJ"] = (dict(run_one("SJ", _with_field(units, "Cov", cm)), note="Cov*_mid (cov_star_mid_S8) in place of Cov*")
                 if any(_f(v) for v in cm.values())
                 else {"status": "not computed", "reason": "Cov*_mid (cov_star_mid_S8) not supplied"})
    out["SK"] = run_one("SK", without([k for k, u in units.items() if u.get("house")]))
    out["seeds"] = SENS_SEEDS
    return out


def verdict_changes(primary: dict, sens: dict) -> list:
    """Every label that differs from the primary one under a sensitivity (section 10.1)."""
    ch = []

    def kind(t):   # section 2.1 R5: "UNDETERMINED by the floor" is listed apart from a change of band
        return "UNDETERMINED by the floor" if (t["verdict"] == "UNDETERMINED" and t.get("label") == BELOW_FLOOR_LABEL) \
            else "change of band"

    def cmp(name, s):
        if not isinstance(s, dict) or "H4_G_Joint" not in s:
            return
        if s["H4_G_Joint"]["verdict"] != primary["H4_G_Joint"]["verdict"]:
            ch.append({"sensitivity": name, "test": "H4_G_Joint", "primary": primary["H4_G_Joint"]["verdict"],
                       "under_sensitivity": s["H4_G_Joint"]["verdict"], "kind": kind(s["H4_G_Joint"])})
        for n, t in s["pairs"].items():
            if t["verdict"] != primary["pairs"][n]["verdict"]:
                ch.append({"sensitivity": name, "test": n, "primary": primary["pairs"][n]["verdict"],
                           "under_sensitivity": t["verdict"], "kind": kind(t)})
        if s["class"] != primary["class"]:
            ch.append({"sensitivity": name, "test": "class", "primary": primary["class"],
                       "under_sensitivity": s["class"], "kind": "class"})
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
    out = {"curly_only_S1_answers": count, "both_waves_mapped_together": True}
    if sq_units is None:
        out.update(status=("refused (MQ_SQ4)" if (reason or "").startswith("MQ_SQ4") else "not computed"),
                   reason=reason or "S-Q inputs not supplied")
        return out
    s = _brief(dissociation_core(sq_units, PRIMARY_SEEDS, n_perm, 0), g4)
    out.update(status="computed", result=s, U4_n_SQ=s["U4_n"], U4_n_primary=primary["U4_n"],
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


def read_pinned(rd, ref: str, path: str, pinned: str | None, what: str) -> bytes:
    """Section 2.1 R1: an input read rather than recomputed must equal the file at its commit byte for byte."""
    b = rd.read(ref, path)
    got = hashlib.sha256(b).hexdigest()
    if pinned and got != pinned:
        raise Halt(f"MQ_Inputs / REPRO_RULE_4: {what} {ref}:{path} has SHA-256 {got}, pinned {pinned}")
    return b


def read_3_0_status(rd, cfg: dict) -> dict:
    """G5 (section 5.5, N15): AIAS 3.0's data lock exists, its outputs equal their SHA-256 pins, its class is not C;
    its W1 sentence for section 6.3."""
    s = cfg["aias_3_0"]
    if not rd.commit(s["ref"]):
        raise Refused(f"AIAS 3.0's data lock {s['ref']} does not exist (section 11.1 item 3)")
    diss = json.loads(read_pinned(rd, s["ref"], s["dissociation"], s["sha256"].get("dissociation"), "AIAS 3.0"))
    cl = diss.get("CLASS")
    cls = cl.get("class") if isinstance(cl, dict) else cl
    if cls not in ("A", "B", "C", "U"):
        raise Halt(f"AIAS 3.0's class not readable from {s['dissociation']} (CLASS.class): {cls!r}")
    if cls == "C":
        raise Refused("G5: AIAS 3.0 is class C (drafting paused); AIAS 4.0 waits for the pre-registrant's decision")
    cal = json.loads(read_pinned(rd, s["ref"], s["calibration"], s["sha256"].get("calibration"), "AIAS 3.0"))
    comp = (cal.get("primary") or {}).get("composite") or {}
    if not isinstance(comp.get("sentence"), str):
        raise Halt(f"AIAS 3.0's W1 sentence not readable from {s['calibration']} (primary.composite.sentence)")
    return {"class": cls, "class_record": cl, "calibration_outcome": comp.get("verdict"),
            "calibration_selected_not_adopted": comp.get("selected"), "adopted": comp.get("adopted"),
            "W1_AIAS_3_0": {"sentence": comp["sentence"], "label": AIAS_3_0_W1_LABEL}}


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


def _flag(v) -> bool | None:
    t = (v or "").strip()
    return {"1": True, "0": False}.get(t)


def read_3_0_profile(rd, s: dict) -> dict:
    """Section 3 (r1): P, C*, Cov* as AIAS 3.0 released them (columns P, C_star, Cov_star with P_defined, C_rated,
    Cov_rated); the file must equal its SHA-256 pin. A value is used only where its flag is 1, and a value must be
    present exactly where its flag is 1 (REPRO_RULE_4: flags exact)."""
    b = read_pinned(rd, s["ref"], s["profile"], s["sha256"].get("profile"), "AIAS 3.0 profile")
    rows = list(csv.DictReader(io.StringIO(b.decode("utf-8"))))
    need = list(s["columns"].values()) + list(s["flags"].values()) + ["substrate", "brand"]
    if rows and any(c not in rows[0] for c in need):
        raise Halt(f"AIAS 3.0 profile lacks columns {[c for c in need if c not in rows[0]]}")
    out = {}
    for r in rows:
        k = (r["substrate"], r["brand"])
        if k in out:
            raise Halt(f"MQ_Join: duplicate key {k} in {s['profile']}")
        d = {}
        for f, col in s["columns"].items():
            fl, v = _flag(r.get(s["flags"][f])), _num(r.get(col))
            if fl is None or fl != (v is not None):
                raise Halt(f"MQ_Parity (c): {k} {col} = {r.get(col)!r} with {s['flags'][f]} = "
                           f"{r.get(s['flags'][f])!r}")
            d[f] = v if fl else None
            d[f"{f}_flag"] = fl
        out[k] = d
    return out


def read_v112_extra(v112: dict, cols: dict) -> dict:
    """mentions (K3) and Cov*_mid (SJ) from v1.12's unit table rows (N1 of AIAS 3.0; r1 sections 4.4, 10.1)."""
    out = {}
    for k, r in v112.items():
        m = _num(r.get(cols["mentions"]))
        out[k] = {"mentions": int(m) if m is not None else None, "Cov_mid": _num(r.get(cols["Cov_mid"]))}
    return out


def v112_as_profile(v112: dict, cols: dict) -> dict:
    """v1.12's (or its S-Q) unit table in the profile's shape: P, C*, Cov* (Cov* only where rated == 1)."""
    out = {}
    for k, r in v112.items():
        rated = _flag(r.get(cols["rated"]))
        out[k] = {"P": _num(r.get(cols["P"])), "C": _num(r.get(cols["C"])),
                  "Cov": _num(r.get(cols["Cov"])) if rated else None}
    return out


def cov_shr_from_3_0(root: Path, cfg: dict, coding: str = "primary") -> dict:
    """N5: Cov*_shr per unit with AIAS 3.0's own code at 776099b (load_world + cov_from_table, SHRINK, kappa 14),
    plus its rebuilt FLOOR Cov* for the parity check. coding 'SQ' uses 3.0's S-Q world (--sq-ref)."""
    S30 = load_locked("score_aias_3_0", root)
    rd30 = S30.Reader(root)
    L = S30.load_world(rd30, coding, cfg["aias_3_0"]["sq_ref"] if coding == "SQ" else None)
    units = L["world"]["units"]
    tab = L["world"]["tabs"]["full"]
    shr = S30.cov_from_table(tab, units, "Cov*", "SHRINK", S30.FLOOR, S30.KAPPA_FULL)
    flo = S30.cov_from_table(tab, units, "Cov*", "FLOOR", S30.FLOOR, S30.KAPPA_FULL)
    return {"Cov_shr": {tuple(k): v for k, v in shr.items()}, "Cov_floor_rebuilt": {tuple(k): v for k, v in flo.items()},
            "source": {"code": LOADED.get("score_aias_3_0"), "coding": coding}}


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


def t5_mentions(rd, s45: dict, keys) -> tuple[dict, dict]:
    """N27: t5's N3 S0 recall mentions per unit, by v1.12's comparator rule (score_v1_12.comparators_t4, the rule
    that defines C*'s ">= 6 N3 S0 Phase B mentions"): coded Phase B rows of v0.45's t5 tables, condition S0, the N3
    models (V12.T4_N3), runs 1-3, calls outside the design or with another served ID excluded (V12.t4_excluded on
    t5's raw calls). Returns (mentions, pi_hat) with pi_hat = V12.pi_hat_t4 on the same counts."""
    raw = rd.text(s45["ref"], s45["t5_raw"])
    excl, _window = V12.t4_excluded([json.loads(line) for line in raw.splitlines() if line.strip()])
    coded = read_coded_b(rd, s45["ref"], s45["coded_dir"])
    if not coded:
        raise Halt(f"v0.45's coded t5 Phase B tables {s45['ref']}:{s45['coded_dir']}/v19..v23_phase_b.csv are "
                   "missing (N27: t5's mention count is counted from them) [pre-run]")
    rows = []
    for r in coded:
        r = dict(r)
        r["run"] = int(r["run"])
        rows.append(r)
    ment = Counter()
    for r in rows:
        if r["condition"] == "S0" and r["model"] in V12.T4_N3 and r["call_id"] not in excl and r["run"] in V12.RUNS:
            ment[(r["substrate"], r["brand"])] += int(r["mentioned"])
    k, ans = V12.t4_counts([r for r in rows if r["model"] in V12.T4_N3], excl)
    pi = V12.pi_hat_t4(k, ans, list(keys))
    return {u: int(ment[u]) for u in keys}, pi


def read_t5(rd, cfg: dict) -> dict:
    s45, s22 = cfg["v0.45"], cfg["v1.22"]
    rows = rd.rows(s45["ref"], s45["unit_table"])
    col = s45["columns"]
    miss = [c for c in col.values() if rows and c not in rows[0]]
    if not rows or miss:
        raise Halt(f"v0.45's unit table {s45['ref']}:{s45['unit_table']} lacks columns {miss or list(col.values())} "
                   "(section 4.5 needs P_t5 and C*_t5) [pre-run]")
    keys = [(r["substrate"], r["brand"]) for r in rows]
    ment, pi = t5_mentions(rd, s45, keys)
    bad = []
    for r in rows:     # the count's analysis set must be v0.45's own: its pi_t5_S0 reproduces (R1 (b), 1e-9)
        k = (r["substrate"], r["brand"])
        want, got = _num(r.get(col["pi"])), pi.get(k)
        got = got if _f(got) else None
        if (want is None) != (got is None) or (want is not None and abs(want - got) > SCORE_TOL):
            bad.append(f"{k}: pi_t5_S0 {want} vs counted {got}")
    if bad:
        raise Halt(f"N27: t5 mention counts do not reproduce v0.45's pi_t5_S0 for {len(bad)} units "
                   f"(e.g. {bad[:3]}); the analysis set differs from v0.45's, so C*_t5's rating floor is not read")
    out = {}
    for r in rows:
        k = (r["substrate"], r["brand"])
        out[k] = {"P5": _num(r.get(col["P"])), "mentions5": ment[k],
                  "C5": c_star_t5(_num(r.get(col["phi"])), r.get(col["partition"]), ment[k])}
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
        why.append(f"COI keys not in the unit set (S-COI, SA): {miss}")
    if why:
        raise Halt("MQ_Join: " + "; ".join(why))
    return {"ok": True, "n": len(ref)}


class Repro:
    """Section 2.1 R1 (REPRO_RULE_4) as one comparator: exact / per-unit (<= 1e-9) / statistic (< 0.01). Every value
    beyond 1e-9 but within the tolerance is listed with its path and both values; anything beyond is a failure."""

    def __init__(self):
        self.bad, self.within = [], []

    def exact(self, path: str, published, reproduced):
        if published != reproduced:
            self.bad.append(f"{path}: published {published!r} vs reproduced {reproduced!r} (exact)")

    def score(self, path: str, published, reproduced):
        self._num(path, published, reproduced, lambda d: d <= SCORE_TOL, "<= 1e-9")

    def stat(self, path: str, published, reproduced):
        self._num(path, published, reproduced, lambda d: d < STAT_TOL, "< 0.01")

    def _num(self, path, a, b, ok, rule):
        if a is None or b is None or not (_f(a) and _f(b)):
            if not (a is None and b is None):
                self.bad.append(f"{path}: published {a!r} vs reproduced {b!r} (one side missing or not finite)")
            return
        d = abs(float(a) - float(b))
        if not ok(d):
            self.bad.append(f"{path}: published {a!r} vs reproduced {b!r}, |diff| {d!r} (needs {rule})")
        elif d > SCORE_TOL:
            self.within.append({"path": path, "published": a, "reproduced": b, "abs_diff": d})

    def record(self) -> dict:
        return {"rule": REPRO_RULE_4, "ok": not self.bad, "beyond_tolerance": len(self.bad),
                "within_tolerance_beyond_1e-9": self.within}


def _same(a, b, tol: float = SCORE_TOL) -> bool:
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol


def g_reproduction(rp: Repro, doc_units: dict, stats: dict, tag: str = "(a)") -> None:
    """G*_t4 recomputed with v1.13's functions against v1.13's units[] under REPRO_RULE_4 (MQ_Parity (a), MQ_SQ4)."""
    rp.exact(f"{tag} unit keys", sorted(doc_units), sorted(f"{k[0]}|{k[1]}" for k in stats))
    for k13, st in stats.items():
        d = doc_units.get(f"{k13[0]}|{k13[1]}")
        if d is None:
            continue
        p = f"{tag} units[{k13[0]}|{k13[1]}]"
        rp.exact(f"{p}.rated", bool(d.get("rated")), bool(st.get("rated")))
        for f in ("m", "g", "o"):
            a, b = d.get(f), st.get(f)
            if a is None or b is None:
                rp.exact(f"{p}.{f}", a, b)
            else:
                rp.score(f"{p}.{f}", _num(a), _num(b))
        rp.score(f"{p}.G_star", _num(d.get("G_star")), _num(st.get("G_star")))


def mq_parity(v113: dict, stats: dict, v112: dict, p30: dict, cols: dict | None = None) -> dict:
    """Section 3 (r1), all under REPRO_RULE_4 (section 2.1 R1): (a) G*_t4 recomputed with v1.13's functions equals
    units[] for all 112; (b) v1.13's H6 rho_w reproduces from G*_t4 and Cov*_N3 (n exact, rho < 0.01); (c) AIAS 3.0's
    P, C*, Cov* and flags equal v1.12's unit table at 949be61 (the profile's SHA-256 is checked when it is read)."""
    cols = cols or CONFIG["v1.12"]["columns"]
    rp = Repro()
    g_reproduction(rp, v113["doc"]["units"], stats)
    v13key = v113["v13key"]
    cov13 = {v13key[k]: _num(r.get(cols["Cov_N3"])) for k, r in v112.items() if k in v13key}
    gs = V13.gstar_map(stats)
    keys, x, y, g, info = V13.paired(gs, cov13)
    rho = V13.rho_w(x, y, g) if info["n"] >= 3 else None
    h6 = v113["h6"]
    rp.exact("(b) H6 n", h6.get("n"), info["n"])
    rp.stat("(b) H6 rho_w", h6.get("rho"), rho)
    inv = {v: k for k, v in v13key.items()}
    h6_keys = [list(inv[k]) for k in keys]
    ref = v112_as_profile(v112, cols)
    rp.exact("(c) unit keys", sorted(p30), sorted(ref))
    for k, a in p30.items():
        r = ref.get(k)
        if r is None:
            continue
        for f in ("P", "C", "Cov"):
            rp.exact(f"(c) {k} {f} defined", a.get(f) is not None, r[f] is not None)
            rp.score(f"(c) {k} {f}", r[f], a.get(f))
    rec = rp.record()
    if rp.bad:
        raise Halt(f"MQ_Parity (REPRO_RULE_4): {len(rp.bad)} difference(s): " + "; ".join(rp.bad[:20]))
    return {"ok": True, "a_units_equal": len(stats), "b_H6_rho_w": rho, "b_H6_n": info["n"],
            "c_units_equal": len(p30), "repro": rec, "_h6_keys": h6_keys}


def cov_shr_parity(p30: dict, built: dict) -> dict:
    """N5: 3.0's code at 776099b, rebuilt, must give the released Cov* (FLOOR) for every unit (R1 (b))."""
    rp = Repro()
    fl = built["Cov_floor_rebuilt"]
    rp.exact("Cov*_shr source: unit keys", sorted(p30), sorted(fl))
    for k, a in p30.items():
        if k in fl:
            rp.score(f"Cov* rebuilt {k}", a.get("Cov"), fl[k])
    if rp.bad:
        raise Halt(f"MQ_Parity (Cov*_shr source, REPRO_RULE_4): " + "; ".join(rp.bad[:20]))
    return rp.record()


def build_units(p30: dict, v113units: dict, x112: dict, cov_shr: dict, t5: dict | None = None,
                extra: dict | None = None) -> dict:
    """Per unit: P, C*, Cov* (AIAS 3.0's released set, section 3), Cov*_shr (N5), mentions and Cov*_mid (v1.12's
    unit table), G*, g, o (v1.13), t5 values (section 4.5) and sensitivity inputs. NOT RATED stays None."""
    units = {}
    for k, a in p30.items():
        u = dict(v113units[k])
        u.update(P=a.get("P"), C=a.get("C"), Cov=a.get("Cov"), Cov_shr=cov_shr.get(k),
                 mentions=(x112.get(k) or {}).get("mentions"), Cov_mid=(x112.get(k) or {}).get("Cov_mid"))
        if t5 is not None:
            u.update({f: (t5.get(k) or {}).get(f) for f in ("P5", "C5", "G5", "g5", "o5")})
        for name, mp in (extra or {}).items():
            u[name] = mp.get(k)
        units[k] = u
    return units


# ===========================================================================
# Lock, blindness, outputs
# ===========================================================================
def anchor_vs_manifest(root: Path, cfg: dict, a: dict, tag: str) -> list:
    """The anchor must describe the manifest (N28). The anchor the lock wrote (git_anchor_aias_4_0.json at 2334c05,
    as AIAS 3.0's) lists `files[]` with each file's SHA-256 and the manifest's own git blob, and has no
    `lock_manifest_sha256`: every listed SHA-256 must equal the manifest's line for that path and the manifest's
    git blob at the tag must equal the anchor's. An anchor that carries `lock_manifest_sha256` is checked by it."""
    mp = root / cfg["manifest"]
    if not mp.exists():
        return [f"manifest {cfg['manifest']} does not exist"]
    if "lock_manifest_sha256" in a:
        return ([] if a["lock_manifest_sha256"] == P6.sha256_bytes(mp.read_bytes())
                else ["the anchor's lock-manifest SHA-256 differs from the manifest"])
    man = {}
    for line in mp.read_text(encoding="utf-8").splitlines():
        if line.strip():
            h, p = line.split(None, 1)
            man[p.strip()] = h
    files = a.get("files") or []
    why = []
    if not files:
        why.append("the anchor lists no files and no lock-manifest SHA-256")
    for e in files:
        if e.get("path") == cfg["manifest"]:
            blob = P6._git_ok(root, "rev-parse", "-q", "--verify", f"{tag}:{cfg['manifest']}")
            if e.get("git_blob") != blob:
                why.append(f"the anchor's git blob of the manifest ({e.get('git_blob')}) differs from the tag's ({blob})")
        elif man.get(e.get("path")) != e.get("sha256"):
            why.append(f"anchor SHA-256 of {e.get('path')} differs from the manifest")
    if set(man) - {e.get("path") for e in files}:
        why.append(f"manifest files missing from the anchor: {sorted(set(man) - {e.get('path') for e in files})}")
    return why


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
        why += anchor_vs_manifest(root, cfg, a, tag)
        why += P6.verify_manifest(root, cfg["manifest"], tag, append_only=(cfg["deviations"],))
        pt = cfg["prereg_text"]
        commit = P6._git_ok(root, "rev-parse", f"{tag}^{{commit}}")
        blob = P6._git_ok(root, "rev-parse", "-q", "--verify", f"{tag}:{pt['path']}")
        if blob != pt["git_blob"]:          # N26: the locked text must be the text this scorer implements
            why.append(f"the pre-registration at {tag} is blob {blob or 'absent'}, this scorer implements "
                       f"{pt['git_blob']} ({PREREG_IMPLEMENTED['version']} at "
                       f"{PREREG_IMPLEMENTED['text_commit'][:7]}): bring the scorer to the locked text first")
        if pt.get("lock_commit") and commit != pt["lock_commit"]:
            why.append(f"tag {tag} is commit {commit}, locked {pt['lock_commit']}")
    if why:
        raise Refused("MQ_Lock: " + "; ".join(why))
    return {"ok": True, "tag": tag, "commit": P6._git_ok(root, "rev-parse", f"{tag}^{{commit}}"),
            "prereg_blob": cfg["prereg_text"]["git_blob"]}


def deviations_added(root: Path, cfg: dict) -> str:
    """The text appended to anchor/DEVIATIONS.md after the lock (MQ_Lock has checked the locked bytes are a prefix)."""
    p = root / cfg["deviations"]
    cur = p.read_text(encoding="utf-8") if p.exists() else ""
    locked = P6._git_show(root, cfg["prereg_tag"], cfg["deviations"])
    locked = locked.decode("utf-8") if locked else ""
    return cur[len(locked):] if cur.startswith(locked) else cur


def process_list() -> list[tuple[int, int, str]]:
    """(pid, ppid, command) of every process on the machine (`ps -axo pid=,ppid=,command=`)."""
    r = subprocess.run(["ps", "-axo", "pid=,ppid=,command="], capture_output=True, text=True)
    if r.returncode != 0:
        raise Refused(f"MQ_Concurrent: the process list could not be read ({r.stderr.strip()[:200]})")
    out = []
    for line in r.stdout.splitlines():
        parts = line.strip().split(None, 2)
        if len(parts) >= 2 and parts[0].isdigit() and parts[1].isdigit():
            out.append((int(parts[0]), int(parts[1]), parts[2] if len(parts) > 2 else ""))
    return out


def mq_concurrent(procs: list, own_pid: int | None = None, patterns: dict = CONCURRENT_PATTERNS) -> dict:
    """MQ_Concurrent (section 2.1 R4): refuse to start while a collection, a paid judge run, v1.22's re-audit or
    another release scorer runs. This process and its ancestors (the shell that started it) are not counted."""
    own_pid = os.getpid() if own_pid is None else own_pid
    parent = {p: pp for p, pp, _ in procs}
    mine, p = set(), own_pid
    while p and p not in mine:
        mine.add(p)
        p = parent.get(p)
    matches = []
    for pid, _pp, cmd in procs:
        if pid in mine:
            continue
        for name, rx in patterns.items():
            if re.search(rx, cmd):
                matches.append({"pid": pid, "pattern": name, "command": cmd[:300]})
    return {"check": "MQ_Concurrent", "ok": not matches, "utc": _now(), "patterns": patterns,
            "matches": matches, "n_processes_read": len(procs)}


def git_time(root: Path, *args) -> str | None:
    t = P6._git_ok(root, *args)
    return t.splitlines()[-1] if t else None


def mq_pret5(tag_time: str | None, first_call: str | None, v45_scored: str | None, v122_stage1: str | None) -> dict:
    """MQ_PreT5 (section 11.2; choice 1; never halts by itself): the tag's time against t5's first recorded call,
    v0.45's scored commit and v1.22's Stage 1 commit. case: 'before' (tag before t5's first call or no call
    recorded), 'after_unscored' (after the first call, before both scored commits) or 'after_scored'."""
    def dt(s):
        if not s:
            return None
        d = datetime.fromisoformat(s.replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
    t0, fc = dt(tag_time), dt(first_call)
    rec = {"check": "MQ_PreT5", "tag_time": tag_time, "t5_first_call": first_call,
           "v0_45_scored_commit_time": v45_scored, "v1_22_stage1_commit_time": v122_stage1}
    if t0 is None:
        raise Refused("MQ_PreT5: the lock tag's time is not readable")
    if fc is None or t0 < fc:
        rec.update(case="before", label=None)
        return rec
    scored = [dt(s) for s in (v45_scored, v122_stage1) if s]
    case = "after_scored" if any(t0 >= s for s in scored) else "after_unscored"
    rec.update(case=case, label=T5_LABELS[case])
    return rec


def read_pret5(root: Path, rd, cfg: dict) -> dict:
    tag = cfg["prereg_tag"]
    tag_time = (P6._git_ok(root, "for-each-ref", "--format=%(taggerdate:iso-strict)", f"refs/tags/{tag}")
                or P6._git_ok(root, "log", "-1", "--format=%cI", f"{tag}^{{commit}}"))
    s45, s22 = cfg["v0.45"], cfg["v1.22"]
    first = None
    if rd.commit(s45["ref"]) and rd.exists(s45["ref"], s45["t5_raw"]):
        ts = [json.loads(line).get("started_utc") for line in rd.text(s45["ref"], s45["t5_raw"]).splitlines()
              if line.strip()]
        ts = sorted(t for t in ts if t)
        first = ts[0] if ts else None
    v45 = git_time(root, "log", "--diff-filter=A", "--format=%cI", s45["ref"], "--", s45["verdicts"]) \
        if rd.commit(s45["ref"]) else None
    v122 = git_time(root, "log", "--diff-filter=A", "--format=%cI", s22["ref"], "--", s22["stage1"]) \
        if rd.commit(s22["ref"]) else None
    rec = mq_pret5(tag_time, first, v45, v122)
    if rec["case"] != "before" and "MQ_PreT5" not in deviations_added(root, cfg):
        raise Refused(f"MQ_PreT5: the tag ({tag_time}) follows t5's first call ({first}); a DEVIATIONS entry "
                      "recording the three times must be appended (naming MQ_PreT5) and Pablo told before any "
                      "release statistic (section 11.2)")
    return rec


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
def _sq_t5_status(cfg: dict) -> str | None:
    """Section 10.2: the S-Q selection needs v0.45's t5 S-Q output; r1 does not fix its file or columns (Q5)."""
    if cfg.get("v0.45_sq") is None:
        return "not computed: v0.45's t5 S-Q output (quotes_v0_45.py --t5) not supplied (section 10.2)"
    raise Halt("section 10.2: CONFIG v0.45_sq is set, but r1 fixes neither its file nor how G*_t5 is read under S-Q; "
               "the S-Q selection is not implemented until that is decided (open question Q5)")


def load_bundle(rd, cfg: dict, mode: str, root: Path) -> dict:
    """Read every input of the mode, then MQ_Join and MQ_Parity (before any release statistic)."""
    v113 = read_v113(rd, cfg["v1.13"])
    v112 = read_v112_table(rd, cfg["v1.12"])
    x112 = read_v112_extra(v112, cfg["v1.12"]["columns"])
    p30 = read_3_0_profile(rd, cfg["aias_3_0"])
    t5 = read_t5(rd, cfg) if mode == "calibration" else None
    join = mq_join(p30, v112, v113["units"], t5)
    s42 = cfg["v0.42"]
    raw = rd.text(s42["raw_ref"], s42["raw"])
    records = [json.loads(line) for line in raw.splitlines() if line.strip()]
    coded_b = read_coded_b(rd, s42["scored_ref"], s42["coded_dir"])
    classes, units13 = _v13_inputs(v113)
    models = [m for m in v113["panel_models"] if m not in v113["dropped_models"]]
    stats = g_pipeline(records, coded_b, units13, classes, models)
    parity = mq_parity(v113, stats, v112, p30, cfg["v1.12"]["columns"])
    provider = cfg.get("cov_shr_provider") or cov_shr_from_3_0
    shr = provider(root, cfg, "primary")
    parity["Cov_shr_source"] = dict(cov_shr_parity(p30, shr), source=shr.get("source"))
    extra = {}
    if mode == "dissociation":
        no_gem = [m for m in models if m != GEMINI]
        extra["G_noGem"] = _to_coder(g_pipeline(records, coded_b, units13, classes, no_gem), v113["v13key"])
        sp = cfg["v1.22"].get("g_star_pool")
        if sp:
            extra["Gpool"] = {(r["substrate"], r["brand"]): _num(r.get("value"))
                              for r in rd.rows(cfg["v1.22"]["ref"], sp)}
    units = build_units(p30, v113["units"], x112, shr["Cov_shr"], t5, extra)
    b = {"units": units, "v113": v113, "join": join,
         "parity": {k: v for k, v in parity.items() if not k.startswith("_")},
         "h6": dict(v113["h6"], keys=parity["_h6_keys"]), "records": records}
    if mode == "dissociation":
        sp = cfg["preview"]
        b["preview"] = rd.json(sp["ref"], sp["results"]) if rd.exists(sp["ref"], sp["results"]) else None
    # Section 10.2 (both modes): MQ_SQ4 first, then the S-Q score set (both waves mapped together)
    rp = Repro()
    g_reproduction(rp, v113["doc"]["units"], stats, "MQ_SQ4")
    b["MQ_SQ4"] = dict(rp.record(), check="MQ_SQ4")
    sq = cfg["sq"]
    if rp.bad:
        b["sq_units"], b["sq_reason"] = None, "MQ_SQ4: G*_t4 does not reproduce under REPRO_RULE_4: " + "; ".join(
            rp.bad[:5])
    elif not rd.exists(sq["v112_ref"], sq["v112_unit_table"]):
        b["sq_units"], b["sq_reason"] = None, f"v1.12's S-Q unit table {sq['v112_ref']}:{sq['v112_unit_table']} missing"
    else:
        sq_rows = {(r["substrate"], r["brand"]): r for r in rd.rows(sq["v112_ref"], sq["v112_unit_table"])}
        sq_p = v112_as_profile(sq_rows, cfg["v1.12"]["columns"])
        sq_coded = read_coded_b(rd, sq["ref"], sq["coded_dir"])
        g_sq = _to_coder(g_pipeline(records, sq_coded, units13, classes, models), v113["v13key"])
        shr_sq = provider(root, cfg, "SQ")
        b["sq_units"] = build_units(sq_p, {k: dict(u, G=g_sq.get(k)) for k, u in v113["units"].items()},
                                    read_v112_extra(sq_rows, cfg["v1.12"]["columns"]), shr_sq["Cov_shr"], t5)
        b["sq_reason"] = None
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
    return {"U4": dict(core["U4"], counted_r0b=U4_COUNTED),
            "U4_bound": "U4 is a subset of the 33 units of v1.13 H6 (07d0e6c); r0b counted 32 (9 / 5 / 8 / 5 / 5)",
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


def calibration_doc(b: dict, cfg: dict, n_boot: int, pret5: dict, s30: dict) -> dict:
    if pret5.get("case") == "after_scored":
        raise Refused("MQ_PreT5: the tag follows a t5 scored commit, so section 4.5's t5 selection is to be replaced "
                      "by AIAS 3.0's split-half (choice 9's alternative), which r1 does not define for four scores "
                      "(open question Q1); --calibration does not run until that is decided")
    body = calibration(b["units"], n_boot, t5=True, t5_label=pret5.get("label"))
    body["selected_rule"] = {"CAL_RULE": "G* (v1.13 section 2.4), floor g_b >= 6, D_b recorded",
                             "share_rated_112": sum(1 for u in b["units"].values() if _f(u["G"])) / len(b["units"]),
                             "coverage_inputs": COVERAGE_INPUTS}
    body["W1_AIAS_3_0"] = s30["W1_AIAS_3_0"]
    if b.get("sq_units") is None:
        body["S_Q"] = {"status": ("refused (MQ_SQ4)" if (b.get("sq_reason") or "").startswith("MQ_SQ4")
                                  else "not computed"), "reason": b.get("sq_reason")}
    else:
        t5_reason = _sq_t5_status(cfg)
        sq = calibration(b["sq_units"], 0, t5=False)
        body["S_Q"] = {"status": "computed (rows); selection not computed", "selection_reason": t5_reason,
                       "rows": [{k: r[k] for k in ("candidate", "passes_all")} for r in sq["candidates"]],
                       "composite_outcome": sq["composite"]["outcome"],
                       "min_abs_rho_A_P": sq["composite"]["min_abs_rho_A_P"],
                       "both_waves_mapped_together": True,
                       "never_replaces_a_primary_verdict": True}
    return body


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
    g4 = d.get("G4_preview_rows") or {}
    again = classify(d["H4_G_Joint"]["verdict"], d["pairs"]["H4_G_Cov_U4"]["verdict"], g4.get("rows"),
                     g4.get("status_G"), bool(g4.get("G_in_K")))
    if again["class"] != d["class"]["class"]:
        raise Halt(f"class recomputed {again['class']} differs from the dissociation output {d['class']['class']}")
    out = {"class": d["class"], "composite": c["composite"], "W1_composite_sentence": w1_sentence(c["composite"]),
           "CAL_RHO_AP": cal_rho_ap(c["composite"]), "W1_AIAS_3_0": c.get("W1_AIAS_3_0"), "W10_label": W10,
           "sources": {m: {"file": cfg["out_names"][m], "sha256": s} for m, (_, s) in docs.items()}}
    check_sentences(out)
    return out


def u4_guard(root: Path, cfg: dict, units: dict) -> dict:
    """Section 5.1: a U4 count other than r0b's 32 is logged in anchor/DEVIATIONS.md before any statistic (N24)."""
    keys = u4_keys(units)
    n, exp = len(keys), cfg.get("u4_expected")
    rec = {"n": n, "expected": exp, "per_category": dict(sorted(Counter(k[0] for k in keys).items()))}
    if exp is not None and n != exp:
        if f"U4 = {n}" not in deviations_added(root, cfg):
            raise Refused(f"section 5.1: U4 = {n}, not {exp}; append a dated entry with 'U4 = {n}' to "
                          f"{cfg['deviations']} before any statistic, then run again")
        rec["logged_in_DEVIATIONS"] = True
    return rec


def run(mode: str, root: Path = ROOT, cfg: dict = CONFIG, n_perm: int = N_PERM, n_boot: int = N_BOOT) -> dict:
    if mode not in cfg["out_names"]:
        raise ValueError(mode)
    root = Path(root)
    out_rel = f"{cfg['out_dir']}/{cfg['out_names'][mode]}"
    log_rel = f"{cfg['out_dir']}/inputs_read_aias_4_0_{mode}.json"
    refuse_existing(root, [out_rel, log_rel])
    lock = mq_lock(root, cfg)                       # refuses before the lock: nothing read, nothing written
    conc = mq_concurrent((cfg.get("process_list") or process_list)())
    _write_json(root / cfg["out_dir"] / "mq_concurrent" /
                f"mq_concurrent_{mode}_{datetime.now(timezone.utc):%Y%m%dT%H%M%S%fZ}.json", conc)
    if not conc["ok"]:
        raise Refused("MQ_Concurrent (section 2.1 R4): " + "; ".join(f"{m['pattern']}: pid {m['pid']}"
                                                                      for m in conc["matches"]))
    rd = P6.Reader(root)
    checks = {"MQ_Lock": lock, "MQ_Concurrent": conc}
    try:
        try:
            gdoc, gb = read_gate(rd, cfg)
            checks["MQ_Gate"] = mq_gate(gdoc, gb, cfg)
            checks["MQ_PreT5"] = read_pret5(root, rd, cfg)
            s30 = read_3_0_status(rd, cfg)
            checks["G5_AIAS_3_0"] = s30
            if mode == "class":
                body = class_doc(root, cfg)
            else:
                b = load_bundle(rd, cfg, mode, root)
                checks.update(MQ_Join=b["join"], MQ_Parity=b["parity"], MQ_SQ4=b["MQ_SQ4"])
                if mode == "calibration":
                    body = calibration_doc(b, cfg, n_boot, checks["MQ_PreT5"], s30)
                else:
                    checks["U4_count"] = u4_guard(root, cfg, b["units"])
                    body = dissociation_doc(b, gdoc, n_perm, n_boot)
        except P6.Halt as e:
            raise Halt(str(e)) from e
    except Halt as e:
        if not isinstance(e, Refused):
            _write_json(root / cfg["out_dir"] / "halts" / f"halt_{mode}_{datetime.now(timezone.utc):%Y%m%dT%H%M%S%fZ}.json",
                        {"mode": mode, "halt": str(e), "checks": checks, "inputs_read": rd.log, "utc": _now(),
                         "prereg_implemented": PREREG_IMPLEMENTED})
        raise
    checks["MQ_Inputs"] = {"n_inputs": len(rd.log), "file": log_rel}
    blind = mq_blind(root, cfg)
    checks["MQ_Blind"] = blind
    doc = {"phase": PHASE_ID, "mode": mode, "prereg_tag": cfg["prereg_tag"],
           "prereg_implemented": PREREG_IMPLEMENTED, "repro_rule": REPRO_RULE_4, "written_utc": _now(),
           "label": blind["label"], "checks": checks, "locked_code": LOADED, "draws": {"permutation": n_perm,
                                                                                    "bootstrap": n_boot},
           **body}
    forbidden = forbidden_fields(doc)
    if forbidden:
        raise Halt(f"section 2.1 R2 / R3: output fields {forbidden[:5]} are not allowed ('best', 'stepped_up')")
    _write_json(root / log_rel, {"mode": mode, "inputs": rd.log, "locked_code": LOADED, "utc": doc["written_utc"],
                                 "prereg_implemented": PREREG_IMPLEMENTED})
    _write_json(root / out_rel, doc)
    return doc


FORBIDDEN_KEYS = re.compile(r"(^|_)best($|_)|stepped_up")


def forbidden_fields(obj, path: str = "") -> list:
    """Section 2.1 R3 (no field named 'best') and R2 (i) (no stepped-up field outside a reliability; 4.0 has none)."""
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = f"{path}.{k}" if path else str(k)
            if FORBIDDEN_KEYS.search(str(k)):
                out.append(p)
            out += forbidden_fields(v, p)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out += forbidden_fields(v, f"{path}[{i}]")
    return out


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
