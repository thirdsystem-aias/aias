#!/usr/bin/env python3
"""score_v1_28.py -- AIAS(TM) v1.28 scorer, KIT r2 (draft r1, lane C3b; r2, lane C8; Thu 2026-12-03). NOT LOCKED.

What r1 holds: the v1.28-specific rules as code, each tested on synthetic data only (--dry-run): identity load in exact
rational arithmetic (B1), Presence P_N3 in exact arithmetic, the identity-load reliability label (S3), the drop and
replacement rule (B2), the missing-cell rules of the MC checks (S10), the v1.26-conditional label (S8), the S-COI keys
(S6), and the verdicts through v1.19's locked h35() imported unchanged. Added at r2 (review R34): the cap on the
robust cell and the two-model rules for P and the reliability check (NS2), S-IL-float (NS3), the Cov* near-tie count,
the S-Cov-ties sensitivity, the environment record with numpy's build configuration and the fixed reproduction
tolerance (NS4), the alias audit summary and S-Alias (NS5), the odd-character flag (N9) and the two-model FALSIFIED
note (N1). Still open (pre-registration section 13): the loader that builds Paper A's answer index from v1.28's coded
answers and calls Paper A's coverage_table / cov_star_map / mc_situation, with its end-to-end test on synthetic
answers. No real v0.44 category row is read here.

--run refuses (no lock). --dry-run writes dryrun/dry_run_score_v1_28.json. Nothing here calls a model.
"""
import argparse
import collections
import csv
import hashlib
import io
import json
import platform
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from pathlib import Path

import numpy as np
import scipy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "osf/methodology/v1_12/scripts"))
sys.path.insert(0, str(ROOT / "osf/methodology/v1_19/scripts"))
import score_v1_12 as A   # noqa: E402  Paper A's locked scorer, imported unchanged
import score_v1_19 as B   # noqa: E402  v1.19's locked scorer, imported unchanged

PHASE_ID, PREREG_TAG = "v1.28", "v1.28-prereg-r1"
A_SHA256 = "f7689898fdc68715f207ffc0c1e335a0264aefcce0b2836d1fd5e79624709d20"   # G-P0
B_SHA256 = "7bbf6b1cc22aa26ed2892c07cab930c4497515c06b54261c5b3365c19b2c4242"   # G-P1
CODER_SHA256 = "ffe8ca7afa2cc675ce4a75253beb82bd723ff0e285319099bb7af18302e65126"  # G-P4 (v0.44-prereg-r1)
INDUSTRIES = ("INS", "HOT", "GRO", "QSR", "APR", "PHA", "CVF", "FAS")
N3 = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-argon")
G_P2_TOL = 1e-12
IL_REL_FLOOR = 0.50          # S3 [proposed]: Spearman-Brown run reliability of identity load, pooled within industry
S_COI_UNITS = ("GRO01", "HOT03", "HOT05", "INS13", "PHA06", "QSR02", "QSR06", "QSR08", "QSR09", "QSR10", "QSR13",
               "QSR14")   # coi_screen_v1_28.py
CAP_WORDS = ("CONFIRMED", "CONFIRMED_REVERSED", "FALSIFIED")
OUT = HERE.parent / "outputs"
DRY = HERE.parent / "dryrun/dry_run_score_v1_28.json"
GATES = HERE.parent / "dryrun/gates_prelock_v1_28.json"


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ------------------------------------------------------------------ identity load (B1: exact arithmetic)
def il_counts(rows, channel_of_probe, units, models, cats, runs=None, excluded=()):
    """Counts per (category, unit): answered calls per channel (n_cat, n_cult) and calls naming the unit (k_cat,
    k_cult), on N3 S0 Phase B rows, exactly as v1.19's il_from_t4 counts them, with the category set as a parameter
    and an optional run filter (S3)."""
    calls, named = collections.defaultdict(set), collections.defaultdict(set)
    excluded = set(excluded)
    for r in rows:
        if r["model"] not in models or (r.get("condition") or "S0") != "S0" or r["substrate"] not in cats:
            continue
        if r["call_id"] in excluded or (runs is not None and int(r["run"]) not in runs):
            continue
        ch = channel_of_probe.get((r["substrate"], r["probe_id"]), channel_of_probe.get(r["probe_id"]))
        if ch not in ("R_cat", "R_cult"):
            continue
        calls[(r["substrate"], ch)].add(r["call_id"])
        if str(r["mentioned"]) in ("1", "True", "true"):
            named[(r["substrate"], r["brand"], ch)].add(r["call_id"])
    out = {}
    for (s, b) in units:
        if s not in cats:
            continue
        nc, nu = len(calls[(s, "R_cat")]), len(calls[(s, "R_cult")])
        if nc and nu:
            out[(s, b)] = (len(named[(s, b, "R_cat")]), nc, len(named[(s, b, "R_cult")]), nu)
    return out


def il_exact(rows, channel_of_probe, units, models, cats, runs=None, excluded=()):
    """IL_b = k_cult/n_cult - k_cat/n_cat as the exact rational (k_cult*n_cat - k_cat*n_cult)/(n_cult*n_cat), converted
    to the nearest double once; pi_hat = (k_cat + k_cult)/(n_cat + n_cult), likewise. Equal identity loads therefore
    get bit-identical doubles (they tie in the rank step); different ones keep their order. The only stated difference
    from v1.19's il_from_t4 (section 4.1, change C1)."""
    out = {}
    for key, (kc, nc, ku, nu) in il_counts(rows, channel_of_probe, units, models, cats, runs, excluded).items():
        out[key] = {"il": float(Fraction(ku * nc - kc * nu, nu * nc)), "pi_hat": float(Fraction(kc + ku, nc + nu))}
    return out


def gate_p2(il_locked, il_new, expect=None):
    """G-P2 (r1 wording): same keys, same eligible set (0 < pi_hat < 1), every value within 1e-12; optional counts."""
    if set(il_locked) != set(il_new):
        return {"gate": "G-P2", "passed": False, "reason": "different unit sets"}
    el = {k for k, v in il_locked.items() if 0 < v["pi_hat"] < 1}
    en = {k for k, v in il_new.items() if 0 < v["pi_hat"] < 1}
    bad = [list(k) for k in il_locked if abs(il_locked[k]["il"] - il_new[k]["il"]) > G_P2_TOL
           or abs(il_locked[k]["pi_hat"] - il_new[k]["pi_hat"]) > G_P2_TOL]
    ok = el == en and not bad and (expect is None or len(en) == expect)
    return {"gate": "G-P2", "passed": ok, "eligible": len(en), "differing_keys": bad[:20]}   # no value written


def p_exact(c_recognized, k, n, n_models=3):
    """Paper A's P_N3 = 100 (C_P/3 + 2 pi_hat)/3 with C_P = models recognizing (0-3) and pi_hat = k/n, exact, one rounding.
    On a two-model panel (section 9) the recognition share is over the remaining models (C_P/2) and pi_hat is computed
    on their category answers; the formula is otherwise unchanged (review R34 NS2)."""
    return float(Fraction(100) * (Fraction(c_recognized, n_models) + 2 * Fraction(k, n)) / 3)


def il_float(rows, channel_of_probe, units, models, cats, runs=None, excluded=()):
    """S-IL-float (review R34 NS3): v1.19's il_from_t4 arithmetic, ku / nu - kc / nc and (kc + ku) / (nc + nu) in floating
    point, on the same counts, with the category set as a parameter. Reported beside; never changes a verdict."""
    out = {}
    for key, (kc, nc, ku, nu) in il_counts(rows, channel_of_probe, units, models, cats, runs, excluded).items():
        out[key] = {"il": ku / nu - kc / nc, "pi_hat": (kc + ku) / (nc + nu)}
    return out


# ------------------------------------------------------------------ S3: identity-load reliability (never touches Cov*)
def il_reliability(rows, channel_of_probe, units, models, cats, runs=(1, 2, 3)):
    """Per run r, IL on that run's answers; mean of the three pairwise rho_w (centred within-industry ranks, units
    eligible on the full data and defined in both runs), stepped up to three runs by Spearman-Brown. Label fixed now."""
    full = il_exact(rows, channel_of_probe, units, models, cats)
    elig = {k for k, v in full.items() if 0 < v["pi_hat"] < 1}
    per = {r: il_exact(rows, channel_of_probe, units, models, cats, runs=(r,)) for r in runs}
    rs = []
    for i, a in enumerate(runs):
        for b in runs[i + 1:]:
            xd = {k: per[a][k]["il"] for k in elig if k in per[a]}
            yd = {k: per[b][k]["il"] for k in elig if k in per[b]}
            keys, x, y, g, info = A.paired(xd, yd)
            if info["n"] >= 3:
                rs.append(float(A.rho_w(x, y, g)))
    if not rs:
        return {"reliability": None, "label": "identity load reliability not computable"}
    rbar = float(np.mean(rs))
    sb = 3 * rbar / (1 + 2 * rbar) if rbar > -0.5 else float("nan")
    ok = bool(np.isfinite(sb) and sb >= IL_REL_FLOOR)
    return {"pairwise_rho_w": rs, "mean": rbar, "spearman_brown_3": sb, "floor": IL_REL_FLOOR,
            "label": None if ok else "identity load below the reliability floor in these industries: not interpretable"}


# ------------------------------------------------------------------ B2: drop and replacement rule
def panel_after_checks(answered_share, replaced=()):
    """answered_share: {model: share of its 360 calls answered after retries (missing cells excluded)}.
    Returns the primary panel, the cap and the labels (pre-registration r1, section 9)."""
    keep = [m for m in N3 if answered_share.get(m, 0.0) >= 0.90 and m not in replaced]
    out = {"panel": keep, "dropped": [m for m in N3 if m not in keep], "replaced": list(replaced)}
    if len(keep) == 3:
        out.update(cap=None, label=None, min_models_naming=2)
    elif len(keep) == 2:
        out.update(cap="MARGINAL", label="two-model panel (Coverage and identity load both on the two models)",
                   min_models_naming=2)
    else:
        out.update(cap="UNDETERMINED", label="fewer than two models", min_models_naming=None)
    return out


def apply_cap(verdict, cap):
    if cap == "UNDETERMINED":
        return "UNDETERMINED"
    if cap == "MARGINAL" and verdict in CAP_WORDS:
        return "MARGINAL"
    return verdict


def apply_cap_cell(cell, cap):
    """Section 9 rule 4 for the robust cell (review R34 NS2): under the two-model cap every cell that follows from a
    CONFIRMED, CONFIRMED_REVERSED or FALSIFIED primary ("moderation ...", "CLEAN NULL", "null on the raw arm ...") is
    reported as MARGINAL; MARGINAL and UNDETERMINED stay. With fewer than two models: UNDETERMINED."""
    if cap == "UNDETERMINED":
        return "UNDETERMINED"
    if cap == "MARGINAL" and cell not in ("MARGINAL", "UNDETERMINED", None):
        return "MARGINAL"
    return cell


TWO_MODEL_NULL_NOTE = "On a two-model panel the estimate fell in the null band; reported as MARGINAL (two-model panel)."


# ------------------------------------------------------------------ S10: missing-cell rules of the MC checks
def call_is_cell(rec, window_ok, settings_ok, served_ok):
    """A call enters the data only if answered, inside the window and 72 hours, with the recorded default settings and
    a served ID equal to the requested ID or a dated snapshot of it. Truncation and MC_Complete's 98% only flag."""
    return bool(rec.get("status") == "ok" and (rec.get("text") or "").strip() and window_ok and settings_ok and served_ok)


# ------------------------------------------------------------------ S8: conditional label
def v126_label(v126_study_verdict):
    if v126_study_verdict in ("FALSIFIED", "UNDETERMINED"):
        return f"conditional on v1.26's {v126_study_verdict} study verdict (Coverage wording and retest)"
    if v126_study_verdict is None:
        return "v1.26 not scored when v1.28 was scored"
    return None


# ------------------------------------------------------------------ verdicts
def verdicts(cov, il, P, se, panel_rec, rel, v126=None, n_perm=B.N_PERM, exclude_industries=()):
    """The four tests through v1.19's h35 (unchanged); an industry that failed MC_Situation is removed first (D8)."""
    keep = lambda d: {k: v for k, v in d.items() if k[0] not in exclude_industries}   # noqa: E731
    h = B.h35(keep(cov), keep(il), keep(P), keep(se), n_perm)
    raw = {"primary": h["primary"].get("verdict"), "robust_cell": (h.get("robust") or {}).get("cell",
           (h.get("robust") or {}).get("verdict")), "cue_type": (h.get("cue_type") or {}).get("verdict")}
    labels = [x for x in (panel_rec.get("label"), rel.get("label"), v126_label(v126)) if x]
    cap = panel_rec.get("cap")
    final = {k: (apply_cap(v, cap) if k != "robust_cell" else apply_cap_cell(v, cap)) for k, v in raw.items()}
    notes = {k: TWO_MODEL_NULL_NOTE for k, v in raw.items() if cap == "MARGINAL" and v == "FALSIFIED"}
    return {"h35": h, "verdicts_before_cap": raw, "verdicts": final, "labels": labels, "notes": notes}


# ------------------------------------------------------------------ NS4: Cov* near ties, S-Cov-ties, environment, tolerance
COV_TIE_TOL = 1e-9
REPRO_TOL = 0.01      # fixed now (review R34 NS4): v1.19 DEVIATIONS Entry 3's rule (labels exact, numbers |diff| < 0.01)


def cov_near_pairs(cov, tol=COV_TIE_TOL):
    """Within-category pairs of Cov* values that are exactly equal, and pairs closer than tol but not equal."""
    by = collections.defaultdict(list)
    for k, v in cov.items():
        by[k[0]].append(float(v))
    exact = near = 0
    for vs in by.values():
        vs.sort()
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                d = vs[j] - vs[i]
                if d >= tol:
                    break
                exact += d == 0
                near += d != 0
    return {"exact_equal_pairs": exact, "pairs_closer_than_tol_not_equal": near, "tol": tol}


def cov_tied(cov, tol=COV_TIE_TOL):
    """S-Cov-ties: within each category, Cov* values that chain within tol of each other are set to the chain's
    smallest value, so they tie in the rank step. Reported beside each verdict; never changes one."""
    out = {}
    by = collections.defaultdict(list)
    for k, v in cov.items():
        by[k[0]].append((float(v), k))
    for items in by.values():
        items.sort()
        base = prev = None
        for v, k in items:
            if prev is None or v - prev >= tol:
                base = v
            out[k] = base
            prev = v
    return out


def env_record():
    """Written to SCORED_ONCE before any statistic: versions plus numpy's build configuration (BLAS and LAPACK)."""
    rec = {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__}
    try:
        cfg = np.show_config(mode="dicts")
        bd = cfg.get("Build Dependencies", {})
        rec["blas"] = {k: (bd.get("blas") or {}).get(k) for k in ("name", "version", "found")}
        rec["lapack"] = {k: (bd.get("lapack") or {}).get(k) for k in ("name", "version", "found")}
        rec["numpy_show_config"] = cfg
    except Exception as e:      # an older numpy without mode="dicts"
        rec["numpy_show_config"] = f"unavailable: {type(e).__name__}"
    return rec


def reproduces(published, rerun, tol=REPRO_TOL):
    """v1.28's reproduction rule, fixed before any v1.28 value exists (v1.19 DEVIATIONS Entry 3, option (i)): every label
    (any non-numeric leaf, and any leaf, key or list entry present on one side only) identical, and every number
    |published - reproduced| < tol (strict). Returns the differing paths; never changes a published value."""
    d = {"labels": [], "numbers_over_tol": [], "max_abs_diff": 0.0}

    def num(x):
        return isinstance(x, (int, float)) and not isinstance(x, bool)

    def walk(a, b, path):
        if isinstance(a, dict) and isinstance(b, dict):
            for k in sorted(set(a) | set(b), key=str):
                if k in a and k in b:
                    walk(a[k], b[k], f"{path}.{k}")
                else:
                    d["labels"].append(f"{path}.{k} (one side only)")
        elif isinstance(a, list) and isinstance(b, list):
            if len(a) != len(b):
                d["labels"].append(f"{path} (length)")
            for i, (x, y) in enumerate(zip(a, b)):
                walk(x, y, f"{path}.{i}")
        elif num(a) and num(b):
            fa, fb = float(a), float(b)
            if fa != fa or fb != fb:
                if not (fa != fa and fb != fb):
                    d["labels"].append(f"{path} (nan on one side)")
                return
            diff = abs(fa - fb)
            d["max_abs_diff"] = max(d["max_abs_diff"], diff)
            if not diff < tol:
                d["numbers_over_tol"].append(path)
        elif a != b:
            d["labels"].append(path)
    walk(published, rerun, "")
    return {"reproduces": not d["labels"] and not d["numbers_over_tol"], "tol": tol, **d}


# ------------------------------------------------------------------ NS5: alias audit, S-Alias; N9: odd characters
# Case-sensitive units whose alias is also an ordinary English word an answer may use without naming the brand. Fixed
# at r2 (lane C8), before any v1.28 answer exists, from the registries' aliases (review R34 NS5 examples included).
COMMON_WORD_UNITS = ("INS02", "INS06", "INS08", "INS13", "INS15", "GRO11", "QSR07", "QSR09", "APR06", "FAS16")
ALIAS_SHARE = 0.25
LIST_MARK = re.compile(r"\s*(?:[-*•+]|#{1,6}|\d+[.)]|[A-Za-z][.)])\s+")
ODD = str.maketrans({"–": "-", "′": "'", "`": "'", "´": "'"})


def cs_match_contexts(text, unit, coder):
    """Each case-sensitive alias match of `unit` in `text` (normalised as v0.44's coder does), and whether it is
    prose-initial: it begins a sentence (nothing before it on its line, or the text before it on the line ends with
    '.', '!' or '?' and a space and is not only a list marker such as '1. ' or '- '), and the alias is followed by a
    space and a lower-case letter (running prose, as in 'Nationwide availability matters')."""
    t = coder.normalize(text)
    out = []
    for alias, pat in coder.compile_unit(unit):
        for m in pat.finditer(t):
            before = t[t.rfind("\n", 0, m.start()) + 1:m.start()]
            begins = before.strip() == "" or (re.search(r"[.!?][\"')\]]?\s+$", before) is not None
                                             and not LIST_MARK.fullmatch(before))
            prose = re.match(r" [a-z]", t[m.end():m.end() + 2]) is not None
            out.append({"alias": alias, "prose_initial": bool(begins and prose)})
    return out


def alias_audit_summary(answers, registry, coder):
    """answers: [(industry, URL-stripped text)]. Per case-sensitive unit: its matches and its prose-initial matches.
    Reported in MC_Alias beside v0.44's audit rows (alias and sentence of every case-sensitive match)."""
    out = {}
    for ind, text in answers:
        for u in registry.get(ind, []):
            if u["match_rule"] != "cs":
                continue
            ctx = cs_match_contexts(text, u, coder)
            d = out.setdefault(u["unit_id"], {"matches": 0, "prose_initial": 0})
            d["matches"] += len(ctx)
            d["prose_initial"] += sum(c["prose_initial"] for c in ctx)
    return out


def s_alias_units(summary, share=ALIAS_SHARE, common=COMMON_WORD_UNITS):
    """S-Alias: the common-word units more than `share` of whose case-sensitive matches are prose-initial."""
    return sorted(u for u, d in summary.items() if u in common and d["matches"] and d["prose_initial"] / d["matches"] > share)


def odd_char_flag(answers, matcher):
    """N9: answers whose coding would change if the en dash (U+2013), prime (U+2032), backtick or acute accent (U+00B4)
    were read as v0.44's coder reads hyphens and apostrophes. A flag only; codes never change."""
    units, n = set(), 0
    for ind, text in answers:
        if not any(c in text for c in "–′`´"):
            continue
        a, b = matcher.mentions(ind, text), matcher.mentions(ind, text.translate(ODD))
        diff = {u for u in a if a[u] != b[u]}
        n += bool(diff)
        units |= diff
    return {"answers_flagged": n, "units": sorted(units)}


def load_pinned_coder():
    """v0.44's coder and registries by git blob at v0.44-prereg-r1, SHA-256 checked (build_probes_v1_28.stage_v44)."""
    sys.path.insert(0, str(HERE.parent / "prereg"))
    import build_probes_v1_28 as BP   # noqa: E402
    mod, _inds, reg = BP.stage_v44()
    if sha256(Path(mod.__file__)) != CODER_SHA256:
        raise SystemExit("the staged coder is not v0.44's locked file")
    return mod, reg


# ------------------------------------------------------------------ r2b: the loader and the scoring of the new units
# Pre-registration section 13 item 4. v1.28's raw records (Paper A's record layout, written by acquire_v1_28.py) are
# coded by v0.44's coder (unchanged; its Phase B path, URLs removed), put into Paper A's answer index, and scored with
# Paper A's and v1.19's imported functions (coverage_table / cov_star_map through v1.19's cov_map_for, mc_situation,
# pi_cov_map, excess_profiles, h35 through verdicts()). Tested on synthetic answers only (dry run).
SETTINGS_PAPER_A = {"temperature": "provider default (not sent)", "top_p": "provider default (not sent)",
                    "top_k": "provider default (not sent)", "reasoning_effort": "provider default (not sent)",
                    "max_output_tokens": 16384, "system_prompt": None, "tools": None, "condition": "S0"}
BOOT_SEED, BOOT_N = 128950, 10_000


def _acq():
    sys.path.insert(0, str(HERE))
    import acquire_v1_28 as Q   # noqa: E402  windows and the 72-hour rule (no network code at import)
    return Q


def design_of(probes):
    d = {"w": {}, "ceps": {}, "half": {"A": {}, "B": {}}, "role": {}}
    for p in probes:
        d["role"][p["probe_id"]] = p["role"]
        if p["role"] == "CEP":
            d["w"][p["probe_id"]] = p["w"]
            d["ceps"].setdefault(p["substrate"], []).append(p["probe_id"])
            d["half"][p["half"]].setdefault(p["substrate"], []).append(p["probe_id"])
    return d


def cell_ok(rec, first_call):
    """Section 6.1's missing-cell rules (S10): answered; served ID the requested one or a dated snapshot; the settings
    Paper A's call code records; started inside a window, outside t6's, within 72 hours of the first call."""
    if not (rec.get("status") == "ok" and (rec.get("text") or "").strip() and not rec.get("error")):
        return False
    if not rec.get("served_ok") or rec.get("settings") != SETTINGS_PAPER_A or not rec.get("started_utc"):
        return False
    return _acq().window_state(datetime.fromisoformat(rec["started_utc"]), first_call)[0]


def load_new(raw, probes, coder, registry, models=N3):
    """v1.28 raw records -> v0.44's coder -> Paper A's answer index ({(industry, model, probe_id, run): unit_ids}),
    the C0 control sets, the design, the brands, v0.44's alias audit rows and the URL-stripped texts."""
    starts = [datetime.fromisoformat(r["started_utc"]) for r in raw if r.get("started_utc")]
    first = min(starts) if starts else None
    calls = coder.dedupe_calls([dict(r, phase="B", frame_id=r["probe_id"]) for r in raw])
    cells = [c for c in calls if c["model_requested"] in models and cell_ok(c, first)]
    _pa, rows, audit = coder.code_calls(cells, registry, probes=None, strip=True)
    named, keys = collections.defaultdict(set), set()
    for row in rows:
        k = (row["substrate"], row["model"], row["probe_id"], int(row["run"]))
        keys.add(k)
        if int(row["mentioned"]) == 1:
            named[k].add(row["brand"])
    design = design_of(probes)
    ans = A.index_answers([{"substrate": k[0], "model": k[1], "probe_id": k[2], "run": k[3], "brands": named[k]}
                           for k in sorted(keys) if design["role"].get(k[2]) == "CEP"])
    control = {(k[0], k[1], k[3]): set(named[k]) for k in keys if design["role"].get(k[2]) == "CONTROL"}
    texts = [(c["substrate"], coder.strip_urls(c["text"])) for c in cells]
    return {"ans": ans, "control": control, "design": design,
            "brands": {ind: [u["unit_id"] for u in registry[ind]] for ind in registry}, "audit": audit,
            "texts": texts, "calls": len(calls), "cells": len(cells),
            "cells_per_model": dict(collections.Counter(c["model_requested"] for c in cells))}


def registry_share(inp):
    """MC_RegistryShare per industry: share of CEP answers naming at least one registry unit (flag below 0.50)."""
    out = {}
    for ind in inp["design"]["ceps"]:
        ks = [k for k in inp["ans"] if k[0] == ind]
        out[ind] = {"share": (sum(1 for k in ks if inp["ans"][k]) / len(ks)) if ks else None, "answers": len(ks)}
        out[ind]["flag"] = out[ind]["share"] is not None and out[ind]["share"] < 0.50
    return out


def boot_ci(cov, il, P, n_boot=BOOT_N, seed=BOOT_SEED):
    """Section 5's descriptive: within-category bootstrap 95% interval of rho_w and of the partial rho given P."""
    elig = {k: v["il"] for k, v in il.items() if 0 < v["pi_hat"] < 1}
    keys, x, y, g, info = A.paired(elig, cov)
    if info["n"] < 3:
        return {"n": info["n"], "rho_w": None, "partial": None}
    z = np.array([float(P.get(k, float("nan"))) for k in keys])
    fz = np.isfinite(z).all()

    def fn(idx):
        r = {"rho_w": float(A.rho_w(x[idx], y[idx], g[idx]))}
        if fz:
            r["partial"] = float(B.partial_rho(x[idx], y[idx], z[idx], g[idx]))
        return r
    return {"n": info["n"], **A.bootstrap(g, seed, n_boot, fn)}


def score_new(inp, il, P, panel_rec, rel, v126=None, n_perm=B.N_PERM, n_boot=BOOT_N, il_float_map=None,
              il_noq5=None, alias_units=(), floor=A.FLOOR_FULL):
    """MC checks, Cov*, the excess profile, the verdicts with labels (verdicts()), the bootstrap intervals and the
    sensitivities of the new units. Returns the document (no file written here)."""
    panel = panel_rec["panel"]
    mcs = {ind: A.mc_situation({k: set(v) for k, v in inp["ans"].items() if k[0] == ind},
                               {k: v for k, v in inp["control"].items() if k[0] == ind}, panel)
           for ind in inp["design"]["ceps"]}
    failed = sorted(i for i, r in mcs.items() if not r["passed"])
    tab, cov = B.cov_map_for(inp["ans"], inp["brands"], inp["design"]["ceps"], panel, floor)
    prof = B.excess_profiles(inp["ans"], inp["brands"], inp["design"]["ceps"], inp["design"], panel)
    se_idx = [B.W.index(w) for w in B.SE_CUES]
    se = {k: float(v[0][se_idx].sum()) for k, v in prof.items() if v[1] > 0 and B._f(cov.get(k))}
    keep = lambda d: {k: v for k, v in d.items() if k[0] not in failed}   # noqa: E731  D8
    rated = {k: v for k, v in keep(cov).items() if B._f(v)}
    _k, xr, yr, gr, ir = A.paired(rated, A.pi_cov_map(tab, panel))
    doc = {"panel": panel_rec, "mc_situation": {i: {k: r[k] for k in ("passed", "pooled_mean_J_within_minus_J_between",
                                                                      "pooled_mean_J_between", "cells_used")}
                                                for i, r in mcs.items()},
           "industries_failing_mc_situation": failed, "mc_registry_share": registry_share(inp),
           "mc_naming_rate": {"rho_w": float(A.rho_w(xr, yr, gr)) if ir["n"] >= 3 else None, "n": ir["n"]},
           "mc_cov_ties": cov_near_pairs(rated), "rated_units": len(rated)}
    main = verdicts(cov, il, P, se, panel_rec, rel, v126, n_perm, exclude_industries=failed)
    doc["primary"] = main
    doc["bootstrap"] = boot_ci(keep(cov), keep(il), P, n_boot)
    sens = {"S-COI": dict(cov={k: v for k, v in cov.items() if k[1] not in S_COI_UNITS}),
            "S-Floor6": dict(cov=B.cov_map_for(inp["ans"], inp["brands"], inp["design"]["ceps"], panel, 6)[1]),
            "S-Cov-ties": dict(cov=cov_tied(rated))}
    for ind in INDUSTRIES:
        sens[f"S-LOCO-{ind}"] = dict(cov={k: v for k, v in cov.items() if k[0] != ind})
    if il_float_map is not None:
        sens["S-IL-float"] = dict(il=il_float_map)
    if il_noq5 is not None:
        sens["S-IL-noq5"] = dict(il=il_noq5)
    if alias_units:
        sens["S-Alias"] = dict(cov={k: v for k, v in cov.items() if k[1] not in set(alias_units)})
    doc["sensitivities"] = {}
    for name, s in sens.items():
        o = verdicts(s.get("cov", cov), s.get("il", il), P, se, panel_rec, rel, v126, n_perm, exclude_industries=failed)
        doc["sensitivities"][name] = {"verdicts": o["verdicts"], "n": o["h35"]["n"],
                                      "note": ("S-COI not computable below the floor" if name == "S-COI" and
                                               o["verdicts"]["primary"] == "UNDETERMINED" else None)}
    return doc, {"cov": keep(cov), "se": keep(se)}


def merge_pooled(new, trio):
    """The pooled secondary's inputs: the new units' and the trio's maps side by side (keys never overlap)."""
    out = {}
    for name in ("cov", "il", "P", "se"):
        a, b = new.get(name, {}), trio.get(name, {})
        if set(a) & set(b):
            raise ValueError(f"pooled {name}: keys overlap")
        out[name] = {**a, **b}
    return out


def synthetic_raw(probes, registry, seed=128990, models=N3):
    """Synthetic answers in Paper A's record layout for the 1,080 calls (no model call): each answer is a numbered
    list of registry aliases whose naming depends on a unit's base rate and its affinity to the situation."""
    rng = np.random.default_rng(seed)
    t0 = datetime(2026, 12, 6, 7, 0, tzinfo=timezone.utc)
    base = {u["unit_id"]: rng.beta(1.2, 3.0) for ind in registry for u in registry[ind]}
    aff = {(u["unit_id"], p["probe_id"]): rng.normal(0, 1.2) for ind in registry for u in registry[ind]
           for p in probes if p["substrate"] == ind}
    out, n = [], 0
    for m in models:
        for r in (1, 2, 3):
            for p in probes:
                units = registry[p["substrate"]]
                lines = []
                for u in units:
                    lo = np.log(base[u["unit_id"]] / (1 - base[u["unit_id"]])) + aff.get((u["unit_id"], p["probe_id"]), 0)
                    if rng.random() < 1 / (1 + np.exp(-lo)):
                        lines.append(f"{len(lines) + 1}. **{u['aliases'][0]}**: a fit for this need.")
                n += 1
                out.append({"phase": "v1.28", "call_id": f"{p['substrate']}|{p['probe_id']}|{m}|S0|{r}",
                            "substrate": p["substrate"], "category": p["category"], "probe_id": p["probe_id"],
                            "role": p["role"], "w": p["w"], "half": p["half"], "model_requested": m,
                            "served_model": m, "served_ok": True, "condition": "S0", "run": r, "pass": 1,
                            "prompt": p["prompt"], "text": "Here are several options:\n" + "\n".join(lines),
                            "status": "ok", "error": None, "settings": SETTINGS_PAPER_A,
                            "started_utc": (t0 + timedelta(seconds=20 * n)).isoformat(), "usd_billed": 0.0})
    return out


def synthetic_il(registry, seed=128991, n=27):
    """Synthetic identity load and P for the new units (exact arithmetic), standing in for v0.44's archived answers."""
    rng = np.random.default_rng(seed)
    il, P = {}, {}
    for ind in registry:
        for u in registry[ind]:
            kc, ku = int(rng.binomial(n, rng.uniform(0, 0.7))), int(rng.binomial(n, rng.uniform(0, 0.7)))
            key = (ind, u["unit_id"])
            il[key] = {"il": float(Fraction(ku * n - kc * n, n * n)), "pi_hat": float(Fraction(kc + ku, 2 * n))}
            P[key] = p_exact(int(rng.integers(0, 4)), kc + ku, 2 * n)
    return il, P


# ------------------------------------------------------------------ r2b: identity load, P and the gates on v0.44's files
V44_PINS = {"osf/v44/data/coded/v44_phase_b.csv": ("306af42", "8df7d49b7d36e141aaff352a181937820346e91bc06b3647b7de3e91a9307519"),
            "osf/v44/data/coded/v44_phase_a.csv": ("306af42", "92f7a377af5347fe9b32626674c4438030140c90dbfe17e81ce2f9ae3c56a128"),
            "osf/v44/v44_unit_table.csv": ("306af42", "ed51d2d3b350af4d88a9d5acc9b53743f411176de5fbeb33c8745f07ab68fb8d"),
            "osf/v44/prereg/probes_v0_44.jsonl": ("v0.44-prereg-r1", "107d9401c18d9ee00ee4d5d717642aaeac7eb812ce843ff559947fe8525c2bb6")}


def blob_pinned(path, pins=V44_PINS):
    """A v0.44 file by git blob at its pinned commit, refused on a SHA-256 mismatch (section 8). Used only by --run."""
    commit, want = pins[path]
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:{path}"], capture_output=True, timeout=120)
    if r.returncode != 0 or hashlib.sha256(r.stdout).hexdigest() != want:
        raise SystemExit(f"REFUSED: {path} at {commit} is missing or not the pinned file")
    return r.stdout.decode("utf-8")


def v44_channels(probe_rows, drop_frames=()):
    """{(industry, Phase B probe_id): R_cat / R_cult} from v0.44's probe file; S-IL-noq5 drops frame q5."""
    return {(p["substrate"], p["probe_id"]): p["channel"] for p in probe_rows
            if p.get("phase") == "B" and p.get("channel") and p.get("frame_id") not in drop_frames}


def p_new(rows_a, rows_b, chan, units, models):
    """P for the new units (section 4.1): 100 (C_P/k + 2 pi_hat)/3 in exact arithmetic, k = the panel's models; C_P
    counts the panel models whose Phase A answer (S0) is coded recognized."""
    rec = collections.defaultdict(set)
    for r in rows_a:
        if r["model"] in models and (r.get("condition") or "S0") == "S0" and str(r["recognized"]) in ("1", "True", "true"):
            rec[(r["substrate"], r["brand"])].add(r["model"])
    out = {}
    for key, (kc, nc, ku, nu) in il_counts(rows_b, chan, units, models, INDUSTRIES).items():
        out[key] = p_exact(len(rec[key]), kc + ku, nc + nu, n_models=len(models))
    return out


def gate_p3(il_full, unit_rows, tol=G_P2_TOL):
    """G-P3: pi_hat from v0.44's coded category rows equals v0.44's published pi_hat for every unit (no value written)."""
    pub = {(r.get("substrate") or r["industry"], r.get("unit_id") or r.get("brand")): float(r["pi_hat"]) for r in unit_rows  # DEVIATIONS Entry 2: v0.44 table names the column industry
           if r.get("pi_hat") not in (None, "")}
    bad = sorted(k for k in pub if k not in il_full or abs(il_full[k]["pi_hat"] - pub[k]) > tol)
    return {"gate": "G-P3", "units": len(pub), "passed": not bad and len(pub) == 159, "differing_keys": [list(k) for k in bad[:20]]}


def gate_p6(units):
    bad = [u for u in S_COI_UNITS if u not in {b for (_s, b) in units}]
    return {"gate": "G-P6", "passed": not bad, "missing": bad}


def run(stage=None, n_perm=B.N_PERM):
    """--run: after the lock only, once. Guards, SCORED_ONCE, the drop decision on cells, gates, loader, scoring, the
    pooled test with its sensitivities and S-Q, S-IL-N3 and S-Replacement when they apply, the MC flags, and the outputs
    (verdicts, unit table, alias audit). Sections 6, 8 and 9."""
    t = subprocess.run(["git", "-C", str(ROOT), "ls-remote", "--tags", "origin", PREREG_TAG], capture_output=True,
                       text=True, timeout=60)
    if f"refs/tags/{PREREG_TAG}" not in t.stdout:
        raise SystemExit(f"REFUSED: tag {PREREG_TAG} is not on origin (no lock)")
    if not (HERE.parent / "anchor/osf_anchor_v1_28.json").exists():
        raise SystemExit("REFUSED: the OSF anchor is missing")
    if OUT.exists() and any(OUT.iterdir()):
        raise SystemExit("REFUSED: outputs/ is not empty (score once)")
    if stage is None or not Path(stage).is_dir():
        raise SystemExit("REFUSED: --stage <folder staged by prereg/b1_stage_v1_28.sh> is needed for the pooled test")
    v126 = v126_study_verdict()                                   # label (c), refused before any statistic if missing
    raw_path = HERE.parent / "data/v128_raw.jsonl"
    OUT.mkdir(parents=True, exist_ok=True)
    once = {"phase": PHASE_ID, "started_utc": datetime.now(timezone.utc).isoformat(),
            "commit": subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
            "raw_sha256": sha256(raw_path), "env": env_record(), "pins": V44_PINS, "v126_pin": V126_PIN,
            "sq_pins": SQ_PINS, "sq_wrapper_pin": SQ_WRAPPER_PIN}
    (OUT / "SCORED_ONCE_v1_28.json").write_text(json.dumps(once, indent=1, default=str) + "\n", encoding="utf-8")
    coder, reg = load_pinned_coder()
    probes = [json.loads(x) for x in (HERE.parent / "prereg/probes_v1_28.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    raw = [json.loads(x) for x in raw_path.read_text(encoding="utf-8").splitlines() if x.strip()]
    rep_file = HERE.parent / "anchor/replacement_v1_28.json"        # written with a DEVIATIONS entry (section 9 rule 5)
    rep = json.loads(rep_file.read_text(encoding="utf-8")) if rep_file.exists() else None
    inp_all = load_new(raw, probes, coder, reg, models=N3)
    panel_rec = drop_decision(inp_all, (rep["replaced"],) if rep else ())
    pm = panel_rec["panel"]
    once["panel"] = panel_rec
    (OUT / "SCORED_ONCE_v1_28.json").write_text(json.dumps(once, indent=1, default=str) + "\n", encoding="utf-8")
    v44p = [json.loads(x) for x in blob_pinned("osf/v44/prereg/probes_v0_44.jsonl").splitlines() if x.strip()]
    rows_b = list(csv.DictReader(io.StringIO(blob_pinned("osf/v44/data/coded/v44_phase_b.csv"))))
    rows_a = list(csv.DictReader(io.StringIO(blob_pinned("osf/v44/data/coded/v44_phase_a.csv"))))
    units_tab = list(csv.DictReader(io.StringIO(blob_pinned("osf/v44/v44_unit_table.csv"))))
    units = [(ind, u["unit_id"]) for ind in reg for u in reg[ind]]
    chan = v44_channels(v44p)
    gates = gates_prelock(stage)
    gates["G-P3"] = gate_p3(il_exact(rows_b, chan, units, N3, INDUSTRIES), units_tab)
    gates["G-P4_probes_sent"] = {"passed": all(r.get("probes_sha256") == sha256(HERE.parent / "prereg/probes_v1_28.jsonl")
                                               for r in raw)}
    if not all(v["passed"] for v in gates.values() if isinstance(v, dict)):
        raise SystemExit(f"STOPPED: a parity gate failed (a DEVIATIONS entry comes first): {json.dumps(gates)[:800]}")
    il = il_exact(rows_b, chan, units, pm, INDUSTRIES)
    il_n3 = il_exact(rows_b, chan, units, list(N3), INDUSTRIES)
    P = p_new(rows_a, rows_b, chan, units, pm)
    rel = il_reliability(rows_b, chan, units, pm, INDUSTRIES)
    inp = load_new(raw, probes, coder, reg, models=pm)
    summ = alias_audit_summary(inp["texts"], reg, coder)
    alias_units = s_alias_units(summ)
    il_fl = il_float(rows_b, chan, units, pm, INDUSTRIES)
    il_q5 = il_exact(rows_b, v44_channels(v44p, ("q5",)), units, pm, INDUSTRIES)
    doc, maps = score_new(inp, il, P, panel_rec, rel, v126, n_perm, il_float_map=il_fl, il_noq5=il_q5,
                          alias_units=alias_units)
    if len(pm) == 2:
        o = verdicts(maps["cov"], il_n3, P, maps["se"], panel_rec, rel, v126, n_perm)
        doc["sensitivities"]["S-IL-N3"] = {"verdicts": o["verdicts"], "n": o["h35"]["n"]}
    if rep:
        doc["sensitivities"]["S-Replacement"] = replacement_sensitivity(raw, probes, coder, reg, panel_rec,
                                                                        rep["replacement"], il_n3, P, rel, v126, n_perm)
    cov6 = B.cov_map_for(inp["ans"], inp["brands"], inp["design"]["ceps"], pm, 6)[1]
    sei = [B.W.index(w) for w in B.SE_CUES]

    def trio_maps(overrides=None):
        tinp, _ur, cb, tchan, excl, tunits = trio_inputs(stage, overrides)
        _t, tcov = B.cov_map_for(tinp["ans"], tinp["brands"], tinp["design"]["ceps"], pm, A.FLOOR_FULL)
        prof = B.excess_profiles(tinp["ans"], tinp["brands"], tinp["design"]["ceps"], tinp["design"], pm)
        return {"cov": tcov, "cov6": B.cov_map_for(tinp["ans"], tinp["brands"], tinp["design"]["ceps"], pm, 6)[1],
                "il": il_exact(cb, tchan, tunits, pm, B.TRIO, excluded=excl),
                "il_float": B.il_from_t4(cb, tchan, tunits, pm, excl), "P": tinp["P"],
                "se": {k: float(v[0][sei].sum()) for k, v in prof.items() if v[1] > 0 and B._f(tcov.get(k))}}
    trio = trio_maps()
    trio_sq = trio_maps(stage_sq(stage))
    failed = set(doc["industries_failing_mc_situation"])
    new = {"cov": maps["cov"], "cov6": {k: v for k, v in cov6.items() if k[0] not in failed}, "il": il, "il_float": il_fl,
           "il_noq5": il_q5, "P": P, "se": maps["se"]}
    doc["pooled"] = pooled_block(new, trio, panel_rec, rel, v126, n_perm, trio_sq=trio_sq, alias_units=alias_units)
    doc.update(gates=gates, mc_flags=mc_flags(raw, inp_all, N3), mc_alias=summ,
               mc_oddchar=odd_char_flag(inp["texts"], coder.Matcher(reg)), il_reliability=rel, v126_study_verdict=v126)
    coded = HERE.parent / "data/coded"
    coded.mkdir(parents=True, exist_ok=True)
    with open(coded / "v128_alias_audit.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=coder.AUDIT_FIELDS)
        w.writeheader()
        w.writerows(inp["audit"])
    write_unit_table(unit_table_rows("new", maps["cov"], il, P, maps["se"], alias_units=alias_units)
                     + unit_table_rows("trio", trio["cov"], trio["il"], trio["P"], trio["se"]), OUT / "v128_unit_table.csv")
    (OUT / "v128_verdicts.json").write_text(json.dumps(doc, indent=1, default=str) + "\n", encoding="utf-8")
    return doc


# ------------------------------------------------------------------ r2b: the trio's inputs and the pre-lock gates
def trio_inputs(stage, overrides=None):
    """v1.19's own trio inputs through v1.19's locked load_real, on a folder staged by prereg/b1_stage_v1_28.sh (the 18
    blobs of v1.19's run log, SHA-256 checked there). Returns the input dict, Paper A's unit rows, t4's coded Phase B
    rows, t4's channel map, t4's exclusions and the trio units."""
    st = str(Path(stage).resolve())
    paths = {k: (Path(str(v).replace(str(B.ROOT), st)) if isinstance(v, (str, Path)) else v)
             for k, v in B.REAL_PATHS.items()}
    paths.update(overrides or {})          # S-Q: Paper A's and t4's S-Q tables in place of the locked coding
    tinp, unit_rows, _rec = B.load_real(paths)
    excl, _w = A.t4_excluded(A.read_jsonl(paths["t4_raw"]))
    _ca, cb = A.read_t4_coded(paths["t4_coded"])
    units = sorted((s, b) for s in tinp["brands"] for b in tinp["brands"][s])
    return tinp, unit_rows, cb, B.load_channels(paths["t4_probes"]), excl, units


def gates_prelock(stage):
    """G-P0, G-P1, G-P2 (t4's trio rows), G-P4's coder pin, G-P5 (Paper A's Cov*) and G-P6 on the staged inputs before
    the lock (section 13 item 4). Writes only pass or the differing keys: no identity-load value, no Cov* value."""
    tinp, unit_rows, cb, chan, excl, units = trio_inputs(stage)
    locked = B.il_from_t4(cb, chan, units, list(A.T4_N3), excl)
    exact = il_exact(cb, chan, units, list(A.T4_N3), B.TRIO, excluded=excl)
    _t, cov = B.cov_map_for(tinp["ans"], tinp["brands"], tinp["design"]["ceps"], tinp["panel"], A.FLOOR_FULL)
    paired_n = A.paired({k: v["il"] for k, v in exact.items() if 0 < v["pi_hat"] < 1}, cov)[4]
    p5 = B.parity_b_p1(cov, unit_rows)
    coder, reg = load_pinned_coder()
    g = {"G-P0": {"passed": sha256(A.__file__) == A_SHA256},
         "G-P1": {"passed": sha256(B.__file__) == B_SHA256},
         "G-P2": {**gate_p2(locked, exact, expect=51), "paired_n": paired_n["n"],
                  "paired_per_category": paired_n["per_category"]},
         "G-P4_coder_pin": {"passed": sha256(Path(coder.__file__)) == CODER_SHA256},
         "G-P5": {"gate": "G-P5", "units": p5["units"], "passed": p5["passed"],
                  "differing_keys": [m["unit"] for m in p5["mismatches"]]},
         "G-P6": gate_p6([(ind, u["unit_id"]) for ind in reg for u in reg[ind]])}
    g["G-P2"]["passed"] = bool(g["G-P2"]["passed"] and paired_n["n"] == 26
                               and paired_n["per_category"] == {"v0.20": 6, "v0.21": 12, "v0.22": 8})
    g["all_passed"] = all(v["passed"] for v in g.values() if isinstance(v, dict))
    return g


# ------------------------------------------------------------------ r2d (review R34 addendum, A2): the rest of the run
V126_PIN = ("400495f", "osf/methodology/v1_26/outputs/v126_verdicts.json",
            "0222950ab7ce914c6a01013c265ceea16d4d3a3bc8bc72ba502a820a04be529e")   # v1.26's single scoring run (section 7)
SQ_PINS = {   # section 8: Paper A's S-Q tables (779da4c) and t4's S-Q coded tables (47f1748); the wrapper is pinned, not run
    "a_coded": ("779da4c", {"osf/methodology/v1_12/sensitivity/coded_SQ/v112_mentions.csv":
                            "c7b8272c3eba0f90753e15903a9f563d957983d387f00f80989d83505333ebf3",
                            "osf/methodology/v1_12/sensitivity/coded_SQ/registry_v1_12.json":
                            "5cb33c898a57a8655ff8f858a0baa6ff981eba835fb7aed7bb6eeb2bce032843",
                            "osf/methodology/v1_12/sensitivity/coded_SQ/coding_record_v1_12.json":
                            "ccaa5471d56237ebfa71180f2639fa6a2b379083b81d4b914be9ba7358cc6c6c"}),
    "a_unit_table": ("779da4c", {"osf/methodology/v1_12/sensitivity/v112_unit_table_SQ.csv":
                                 "7f206a3ced7474720facbc9525b539c65ecbb54445a0dbd6894de909658fcab8"}),
    "a_verdicts": ("779da4c", {"osf/methodology/v1_12/sensitivity/v112_verdicts_SQ.json":
                               "1900ab7a687c3d44048d1afd45219a0ae38ca8292a5dfb2e42e75e28dd4d4471"}),
    "t4_coded": ("47f1748", {f"osf/v45/sensitivity/t4_SQ/coded/{k}.csv": v for k, v in {
        "v19_phase_a": "f88da1797d6df48b423469d7da3eaac4531c31a5d89cd208ed279b47b17703b5",
        "v19_phase_b": "347b740b23526dc6fc57e46e12468df5960a90bcd1fe3de55161d17670b247e0",
        "v20_phase_a": "9193c5fe190ba236e33b64bd9bbb4a1a2cbbf00a905cb4486173a654eb274f5d",
        "v20_phase_b": "cb1ce3e622d0f9f50e28d2eca6348cc3665f269161ade7bb0bdf55ee5242a7ef",
        "v21_phase_a": "d0ec707ccbe8776281e7032ffb27a784b58bed8d2c1e146ec07c1b9d5f3b723d",
        "v21_phase_b": "dce842329236a56d1e62e0ef63758cd3725f0d02ea4c734e585dafd26e5c4028",
        "v22_phase_a": "70895b1e3a149446c59eafbac96f50e4e72ff301726317b15c4729cc14efd19a",
        "v22_phase_b": "eb0eb4ca4997fd8735055f185a4d4b4e10bf73edd3bc19c2893603c443899e68",
        "v23_phase_a": "52a1c9d7a32ab1bd176eb39af68559a3336ec0442bd2ba52a5ef4a464802358e",
        "v23_phase_b": "1cb1b3c204e470be6dbb96d40bab7f90e6ec8be9b21aa2a1f39ba566c7a9f5a2"}.items()})}
SQ_WRAPPER_PIN = ("ea38d62", "osf/methodology/v1_12/sensitivity/quotes_v1_12.py",
                  "c60b41ec8df9e80f241c11ebd4beed421632bd2dc301b7e2226062539316a645")
TRUNC_RE = re.compile(r"max_tokens|max_output_tokens|length", re.I)


def _git_blob(commit, path):
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:{path}"], capture_output=True, timeout=120).stdout


def v126_study_verdict(reader=_git_blob, pin=V126_PIN):
    """Label (c): v1.26's study verdict (doc["verdicts"]["overall"], as v1.26's locked scorer writes it), read by blob at
    the commit of v1.26's single scoring run and SHA-256 checked. Missing or changed: refused, because section 7 records
    that v1.26 was scored, so "v1.26 not scored" would be false."""
    commit, path, want = pin
    data = reader(commit, path)
    if not data or hashlib.sha256(data).hexdigest() != want:
        raise SystemExit(f"REFUSED: v1.26's verdict file at {commit} is missing or not the pinned file (label c)")
    v = (json.loads(data.decode("utf-8")).get("verdicts") or {}).get("overall")
    if v is None:
        raise SystemExit("REFUSED: v1.26's verdict file holds no verdicts.overall")
    return v


def stage_sq(stage, reader=_git_blob):
    """Writes the pinned S-Q tables into <stage>/sq/ (SHA-256 checked) and returns the paths that replace Paper A's coded
    answers, unit table and verdict file and t4's coded tables in v1.19's load_real (section 6.2, S-Q both sides)."""
    root = Path(stage) / "sq"
    out = {}
    for key, (commit, files) in SQ_PINS.items():
        sub = root / key
        sub.mkdir(parents=True, exist_ok=True)
        for path, want in files.items():
            data = reader(commit, path)
            if hashlib.sha256(data).hexdigest() != want:
                raise SystemExit(f"REFUSED: S-Q file {path} at {commit} is not the pinned file")
            name = Path(path).name.replace("_SQ", "") if key in ("a_unit_table", "a_verdicts") else Path(path).name
            (sub / name).write_bytes(data)
            out[key] = sub / name if key in ("a_unit_table", "a_verdicts") else sub
    return out


def mc_flags(raw, inp, models):
    """MC_Complete (98% of the 1,080 calls answered as cells: flag only) and MC_Truncation (a model's share of calls that
    end at the output cap above 5%: flag only), section 6.1."""
    last = {}
    for r in raw:
        last[r["call_id"]] = r
    cells = inp["cells_per_model"]
    share = sum(cells.get(m, 0) for m in models) / (360 * len(models))
    tr = {}
    for m in models:
        rs = [r for r in last.values() if r.get("model_requested") == m]
        k = sum(1 for r in rs if TRUNC_RE.search(str(r.get("finish_reason") or "")))
        tr[m] = {"share": (k / len(rs)) if rs else None, "flag": bool(rs) and k / len(rs) > 0.05}
    return {"MC_Complete": {"share": share, "flag": share < 0.98, "per_model": {m: cells.get(m, 0) / 360 for m in models}},
            "MC_Truncation": tr}


def drop_decision(inp_all, replaced=()):
    """Section 9 rule 1 on cells (missing cells counted as unanswered), then panel_after_checks."""
    return panel_after_checks({m: inp_all["cells_per_model"].get(m, 0) / 360 for m in N3}, replaced=replaced)


def pooled_block(new, trio, panel_rec, rel, v126, n_perm, trio_sq=None, alias_units=()):
    """The pooled secondary and its sensitivities (section 6.2): S-COI (also without v1.19's trio S-COI units), S-Floor6,
    S-LOCO (eleven), S-IL-float, S-Cov-ties, S-Alias, S-IL-noq5 and S-Q (the trio part on the S-Q tables, both sides)."""
    def _pv(n, t, **lab):
        p = merge_pooled(n, t)
        o = verdicts(p["cov"], p["il"], p["P"], p["se"], panel_rec, rel, v126, n_perm)
        return {"verdicts": o["verdicts"], "n": o["h35"]["n"], "labels": o["labels"], **lab}
    pick = lambda d, keys: {k: d[k] for k in ("cov", "il", "P", "se") if k in d} | keys   # noqa: E731
    out = {"primary": _pv(pick(new, {}), pick(trio, {}), label="not blind: 26 of its units have public inputs")}
    trio_coi = {u for u in B.COI_UNITS if u[0] in B.TRIO}
    out["S-COI"] = _pv(pick(new, {"cov": {k: v for k, v in new["cov"].items() if k[1] not in S_COI_UNITS}}),
                       pick(trio, {"cov": {k: v for k, v in trio["cov"].items() if k not in trio_coi}}))
    out["S-Floor6"] = _pv(pick(new, {"cov": new["cov6"]}), pick(trio, {"cov": trio["cov6"]}))
    for c in list(INDUSTRIES) + list(B.TRIO):
        out[f"S-LOCO-{c}"] = _pv(pick(new, {"cov": {k: v for k, v in new["cov"].items() if k[0] != c}}),
                                 pick(trio, {"cov": {k: v for k, v in trio["cov"].items() if k[0] != c}}))
    out["S-IL-float"] = _pv(pick(new, {"il": new["il_float"]}), pick(trio, {"il": trio["il_float"]}))
    both = merge_pooled(pick(new, {}), pick(trio, {}))
    tied = cov_tied({k: v for k, v in both["cov"].items() if B._f(v)})
    out["S-Cov-ties"] = _pv(pick(new, {"cov": {k: v for k, v in tied.items() if k[0] in INDUSTRIES}}),
                            pick(trio, {"cov": {k: v for k, v in tied.items() if k[0] in B.TRIO}}))
    out["S-Alias"] = _pv(pick(new, {"cov": {k: v for k, v in new["cov"].items() if k[1] not in set(alias_units)}}),
                         pick(trio, {}))
    if "il_noq5" in new:
        out["S-IL-noq5"] = _pv(pick(new, {"il": new["il_noq5"]}), pick(trio, {}))
    if trio_sq is not None:
        out["S-Q"] = _pv(pick(new, {}), pick(trio_sq, {}), label="trio part on the S-Q tables, both sides")
    return out


def unit_table_rows(set_name, cov, il, P, se, cov_rated=None, alias_units=()):
    rows = []
    for k in sorted(set(cov) | set(il)):
        v = il.get(k) or {}
        rows.append({"set": set_name, "substrate": k[0], "unit": k[1], "il": v.get("il"), "pi_hat": v.get("pi_hat"),
                     "il_eligible": bool(v) and 0 < v["pi_hat"] < 1, "cov_star": cov.get(k),
                     "rated": B._f(cov.get(k)), "P": P.get(k), "se_excess": se.get(k),
                     "s_coi_unit": k[1] in S_COI_UNITS or k in set(B.COI_UNITS), "s_alias_excluded": k[1] in set(alias_units)})
    return rows


def write_unit_table(rows, path):
    fields = ["set", "substrate", "unit", "il", "pi_hat", "il_eligible", "cov_star", "rated", "P", "se_excess",
              "s_coi_unit", "s_alias_excluded"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: ("" if r.get(k) is None else r.get(k)) for k in fields})
    return len(rows)


def replacement_sensitivity(raw, probes, coder, reg, panel_rec, replacement, il_n3, P, rel, v126, n_perm):
    """S-Replacement (section 9 rule 5): the replacement's Coverage answers in place of the replaced model's, with the
    archived N3 identity load; labelled "mixed models". Never part of the primary."""
    models = tuple(panel_rec["panel"]) + (replacement,)
    inp = load_new(raw, probes, coder, reg, models=models)
    rec = dict(panel_rec, panel=list(models), cap=None, label="mixed models")
    _t, cov = B.cov_map_for(inp["ans"], inp["brands"], inp["design"]["ceps"], list(models), A.FLOOR_FULL)
    prof = B.excess_profiles(inp["ans"], inp["brands"], inp["design"]["ceps"], inp["design"], list(models))
    sei = [B.W.index(w) for w in B.SE_CUES]
    se = {k: float(v[0][sei].sum()) for k, v in prof.items() if v[1] > 0 and B._f(cov.get(k))}
    o = verdicts(cov, il_n3, P, se, rec, rel, v126, n_perm)
    return {"verdicts": o["verdicts"], "n": o["h35"]["n"], "labels": o["labels"], "models": list(models)}


# ------------------------------------------------------------------ dry run (synthetic only)
PROJ = {"INS": 10.4, "HOT": 6.8, "GRO": 4.6, "QSR": 10.2, "APR": 10.2, "PHA": 8.8, "CVF": 8.4, "FAS": 12.5}


def synthetic(total, beta, seed, n=27):
    rng = np.random.default_rng(seed)
    w = np.array([PROJ[i] for i in INDUSTRIES])
    sizes = np.maximum(1, np.round(w / w.sum() * total)).astype(int)
    cov, il, P, se = {}, {}, {}, {}
    for ind, m in zip(INDUSTRIES, sizes):
        kc = rng.binomial(n, rng.uniform(0.05, 0.6, m))
        ku = rng.binomial(n, rng.uniform(0.05, 0.6, m))
        for j in range(m):
            if kc[j] + ku[j] in (0, 2 * n):
                kc[j] = max(1, kc[j])
            key = (ind, f"{ind}{j:02d}")
            il[key] = {"il": float(Fraction(int(ku[j]) * n - int(kc[j]) * n, n * n)),
                       "pi_hat": float(Fraction(int(kc[j] + ku[j]), 2 * n))}
        x = np.array([il[(ind, f"{ind}{j:02d}")]["il"] for j in range(m)])
        z = (x - x.mean()) / (x.std() or 1.0)
        c = -beta * z + np.sqrt(1 - beta ** 2) * rng.standard_normal(m)
        for j in range(m):
            key = (ind, f"{ind}{j:02d}")
            cov[key] = float(50 + 10 * c[j])
            P[key] = p_exact(int(rng.integers(0, 4)), int(kc[j] + ku[j]), 2 * n)
            se[key] = float(rng.standard_normal())
    return cov, il, P, se


def dry_run(n_perm=1000, worlds=10):
    rec = {"phase": PHASE_ID, "draft": "r2", "mode": "dry-run, synthetic data only (no v0.44 row, no model call)",
           "python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
           "imports": {"score_v1_12.py": sha256(A.__file__) == A_SHA256, "score_v1_19.py": sha256(B.__file__) == B_SHA256},
           "n_perm_dry_run": n_perm, "n_perm_real_run": B.N_PERM, "tests": {}}
    t = rec["tests"]
    # B1: float vs exact on a 27/27 grid: ties are kept by the exact form
    flo = {(ku, kc): ku / 27 - kc / 27 for ku in range(28) for kc in range(28)}
    exa = {(ku, kc): float(Fraction(ku * 27 - kc * 27, 729)) for ku in range(28) for kc in range(28)}
    grp = collections.defaultdict(set)
    for (ku, kc), v in exa.items():
        grp[Fraction(ku - kc, 27)].add(v)
    t["exact_one_double_per_value"] = all(len(v) == 1 for v in grp.values())
    t["float_values_with_several_doubles"] = sum(1 for d in grp
                                                  if len({flo[(ku, kc)] for (ku, kc) in flo if Fraction(ku - kc, 27) == d}) > 1)
    # G-P2 on synthetic trio rows: v1.19's il_from_t4 vs il_exact
    rows, chan = [], {}
    rng = np.random.default_rng(128001)
    for s in B.TRIO:
        for q in range(1, 7):
            chan[(s, f"q{q}")] = "R_cat" if q <= 3 else "R_cult"
        for m in N3:
            for r in (1, 2, 3):
                for q in range(1, 7):
                    cid = f"{s}|{m}|q{q}|{r}"
                    for b in range(24):
                        rows.append({"call_id": cid, "substrate": s, "brand": f"b{b}", "model": m, "condition": "S0",
                                     "run": r, "probe_id": f"q{q}", "mentioned": int(rng.random() < 0.3)})
    units = [(s, f"b{b}") for s in B.TRIO for b in range(24)]
    t["G-P2_synthetic"] = gate_p2(B.il_from_t4(rows, chan, units, list(N3)), il_exact(rows, chan, units, N3, B.TRIO))
    t["il_reliability_synthetic"] = {k: v for k, v in il_reliability(rows, chan, units, N3, B.TRIO).items()
                                     if k in ("spearman_brown_3", "label")}
    # B2 cases
    t["drop_rule"] = {"all_ok": panel_after_checks({m: 0.99 for m in N3}),
                      "one_below_90": panel_after_checks({N3[0]: 0.85, N3[1]: 0.99, N3[2]: 0.97}),
                      "one_replaced": panel_after_checks({m: 0.99 for m in N3}, replaced=(N3[1],)),
                      "two_below_90": panel_after_checks({N3[0]: 0.5, N3[1]: 0.6, N3[2]: 0.99})}
    t["cap"] = {w: apply_cap(w, "MARGINAL") for w in ("CONFIRMED", "CONFIRMED_REVERSED", "FALSIFIED", "MARGINAL",
                                                       "UNDETERMINED")}
    t["v126_label"] = {str(v): v126_label(v) for v in ("CONFIRMED", "FALSIFIED", "UNDETERMINED", "MARGINAL", None)}
    t["s_coi_keys_shape"] = all(k[:3] in INDUSTRIES and k[3:].isdigit() for k in S_COI_UNITS)
    # verdict shares on synthetic worlds shaped like the projection (45, 60, 79 units), null / weak / moderate
    shares = {}
    for total in (45, 60, 79):
        for name, beta in (("null", 0.0), ("weak", 0.2), ("moderate", 0.45)):
            c = collections.Counter()
            for wd in range(worlds):
                cov, il, P, se = synthetic(total, beta, 128900 + 1000 * total + 10 * wd + int(beta * 100))
                out = verdicts(cov, il, P, se, panel_after_checks({m: 1.0 for m in N3}), {"label": None},
                               v126="CONFIRMED", n_perm=n_perm)
                c[out["verdicts"]["primary"]] += 1
            shares[f"{total}_{name}"] = dict(c)
    t["primary_verdict_counts"] = shares
    # ---- r2 (review R34): NS2 two-model panel through verdicts, NS3, NS4, NS5, N9
    two = panel_after_checks({N3[0]: 0.85, N3[1]: 0.99, N3[2]: 0.97})
    few = panel_after_checks({N3[0]: 0.5, N3[1]: 0.6, N3[2]: 0.99})
    raw2, fin2, cell2, few_out = (collections.Counter() for _ in range(4))
    n_notes = 0
    for wd in range(5):
        for total, beta in ((79, 0.45), (60, 0.0)):
            cov, il, P, se = synthetic(total, beta, 128700 + 10 * wd + total + int(beta * 100))
            o2 = verdicts(cov, il, P, se, two, {"label": None}, v126="CONFIRMED", n_perm=n_perm)
            o1 = verdicts(cov, il, P, se, few, {"label": None}, v126="CONFIRMED", n_perm=n_perm)
            raw2[o2["verdicts_before_cap"]["primary"]] += 1
            fin2[o2["verdicts"]["primary"]] += 1
            cell2[f'{o2["verdicts_before_cap"]["robust_cell"]} -> {o2["verdicts"]["robust_cell"]}'] += 1
            few_out[json.dumps(o1["verdicts"], sort_keys=True)] += 1
            n_notes += len(o2["notes"])
    t["two_model_panel_through_verdicts"] = {"panel": two, "primary_before_cap": dict(raw2), "primary_after_cap": dict(fin2),
                                             "robust_cell_before_to_after": dict(cell2), "two_model_null_notes": n_notes,
                                             "note_text": TWO_MODEL_NULL_NOTE, "labels_example": o2["labels"],
                                             "fewer_than_two_models": {"panel": few, "verdicts": dict(few_out)}}
    t["p_two_model"] = {"formula_ok": abs(p_exact(2, 10, 36, n_models=2) - 100 * (1 + 2 * 10 / 36) / 3) < 1e-12,
                        "three_model_default_unchanged": p_exact(2, 10, 54) == p_exact(2, 10, 54, n_models=3)}
    fl = il_float(rows, chan, units, N3, B.TRIO)
    lk = B.il_from_t4(rows, chan, units, list(N3))
    t["S_IL_float_bit_identical_to_v119_il_from_t4"] = set(fl) == set(lk) and all(
        fl[k]["il"] == lk[k]["il"] and fl[k]["pi_hat"] == lk[k]["pi_hat"] for k in lk)
    cov_s = {("INS", "a"): 50.0, ("INS", "b"): 50.0, ("INS", "c"): 50.0 + 2e-14, ("INS", "d"): 51.0,
             ("HOT", "a"): 33.59182949952181, ("HOT", "b"): 33.59182949952183, ("HOT", "c"): 40.0}
    t["cov_near_pairs_synthetic"] = cov_near_pairs(cov_s)
    t["S_Cov_ties_synthetic"] = {f"{k[0]}|{k[1]}": v for k, v in sorted(cov_tied(cov_s).items())}
    cw, _il, _P, _se = synthetic(79, 0.2, 128801)
    t["cov_near_pairs_synthetic_world_79"] = cov_near_pairs(cw)
    t["env_record"] = {k: v for k, v in env_record().items() if k != "numpy_show_config"}
    pub = {"H35": {"verdict": "MARGINAL", "rho": 0.2, "n": 50}}
    t["reproduction_rule"] = {"tol": REPRO_TOL, "identical": reproduces(pub, pub)["reproduces"],
                              "number_off_by_0.005": reproduces(pub, {"H35": {**pub["H35"], "rho": 0.205}})["reproduces"],
                              "number_off_by_0.02": reproduces(pub, {"H35": {**pub["H35"], "rho": 0.22}})["reproduces"],
                              "label_differs": reproduces(pub, {"H35": {**pub["H35"], "verdict": "FALSIFIED"}})["reproduces"],
                              "key_missing": reproduces(pub, {"H35": {"verdict": "MARGINAL", "rho": 0.2}})["reproduces"]}
    coder, reg = load_pinned_coder()
    answers = [("INS", "Nationwide availability matters. Look for nationwide coverage."), ("INS", "Progressive discounts."),
               ("INS", "Travelers can save."), ("INS", "Farmers in rural areas often pay less."),
               ("INS", "1. **Nationwide**: strong bundling\n2. Progressive: a good app\n- Travelers (The Travelers)"),
               ("INS", "Nationwide offers bundling. Progressive is cheaper.")]
    summ = alias_audit_summary(answers, reg, coder)
    audit = []
    M = coder.Matcher(reg)
    for i, (ind, text) in enumerate(answers):
        M.mentions(ind, text, audit=audit, call_id=f"synthetic-{i}")
    t["alias_audit_synthetic"] = {"summary": summ, "s_alias_units": s_alias_units(summ),
                                  "v044_audit_rows": len(audit), "v044_audit_fields": list(coder.AUDIT_FIELDS),
                                  "common_word_units": list(COMMON_WORD_UNITS), "share": ALIAS_SHARE}
    t["odd_char_flag_synthetic"] = odd_char_flag([("QSR", "Try Chick\u2013fil\u2013A or McDonald\u2032s."),
                                                  ("QSR", "Try Chick-fil-A.")], M)
    t["hotel_sub_brand_list_units_coded"] = sum(M.mentions(
        "HOT", "Hampton Inn, Holiday Inn Express, La Quinta, Comfort Inn, Residence Inn").values())
    # ---- r2b: the loader end to end on synthetic answers in Paper A's record layout (no v0.44 row, no model call)
    probes128 = [json.loads(x) for x in (HERE.parent / "prereg/probes_v1_28.jsonl").read_text(encoding="utf-8").splitlines()
                 if x.strip()]
    raw = synthetic_raw(probes128, reg)
    for i, upd in enumerate((dict(started_utc="2026-12-20T07:00:00+00:00"), dict(served_ok=False),
                             dict(settings={"temperature": 0.7}), dict(text=""))):
        raw[100 + 50 * i].update(upd)                      # four missing cells: window, served ID, settings, empty
    inp = load_new(raw, probes128, coder, reg)
    il_s, P_s = synthetic_il(reg)
    summ_s = alias_audit_summary(inp["texts"], reg, coder)
    doc, _maps = score_new(inp, il_s, P_s, panel_after_checks({m: 1.0 for m in N3}), {"label": None}, "CONFIRMED",
                           n_perm=n_perm, n_boot=200, alias_units=("INS13",))
    t["loader_end_to_end_synthetic"] = {
        "calls": inp["calls"], "cells": inp["cells"], "cells_per_model": inp["cells_per_model"],
        "cep_answers": len(inp["ans"]), "control_answers": len(inp["control"]),
        "mc_situation_passed": {i: r["passed"] for i, r in doc["mc_situation"].items()},
        "industries_failing_mc_situation": doc["industries_failing_mc_situation"],
        "registry_share_min": min(v["share"] for v in doc["mc_registry_share"].values()),
        "rated_units": doc["rated_units"], "mc_cov_ties": doc["mc_cov_ties"], "naming_rate_n": doc["mc_naming_rate"]["n"],
        "primary_n": doc["primary"]["h35"]["n"], "verdicts": doc["primary"]["verdicts"], "labels": doc["primary"]["labels"],
        "bootstrap_keys": sorted(k for k in doc["bootstrap"] if k != "n"),
        "sensitivities": {k: v["verdicts"]["primary"] for k, v in doc["sensitivities"].items()},
        "alias_audit_rows": len(inp["audit"]), "alias_prose_initial": sum(v["prose_initial"] for v in summ_s.values())}
    pm_ok = merge_pooled({"cov": {("INS", "INS01"): 1.0}}, {"cov": {("v0.20", "X"): 2.0}})
    try:
        merge_pooled({"cov": {("a", "b"): 1.0}}, {"cov": {("a", "b"): 2.0}})
        overlap = "not refused"
    except ValueError as e:
        overlap = str(e)
    t["merge_pooled"] = {"keys": len(pm_ok["cov"]), "overlap_refused": overlap}
    v44p = [{"phase": "B", "substrate": "INS", "probe_id": f"INS_B_q{q}", "frame_id": f"q{q}",
             "channel": "R_cat" if q <= 3 else "R_cult"} for q in range(1, 7)]
    ch, ch5 = v44_channels(v44p), v44_channels(v44p, ("q5",))
    rows_b = [{"call_id": f"INS|{m}|q{q}|{r}", "substrate": "INS", "brand": "INS01", "model": m, "condition": "S0",
               "run": r, "probe_id": f"INS_B_q{q}", "mentioned": int((q + r) % 3 == 0)}
              for m in N3 for r in (1, 2, 3) for q in range(1, 7)]
    rows_a = [{"substrate": "INS", "brand": "INS01", "model": m, "condition": "S0", "recognized": int(m != N3[2])}
              for m in N3]
    kn = sum(x["mentioned"] for x in rows_b)
    kn2 = sum(x["mentioned"] for x in rows_b if x["model"] in N3[:2])
    t["v44_side_synthetic"] = {
        "channels": len(ch), "channels_without_q5": len(ch5),
        "p_new_equals_formula": p_new(rows_a, rows_b, ch, [("INS", "INS01")], N3)[("INS", "INS01")]
        == float(Fraction(100) * (Fraction(2, 3) + 2 * Fraction(kn, 54)) / 3),
        "p_new_two_models": p_new(rows_a, rows_b, ch, [("INS", "INS01")], N3[:2])[("INS", "INS01")]
        == p_exact(2, kn2, 36, n_models=2)}
    il159 = {(ind, u["unit_id"]): {"il": 0.0, "pi_hat": 0.5} for ind in reg for u in reg[ind]}
    tab_ok = [{"substrate": k[0], "unit_id": k[1], "pi_hat": "0.5"} for k in il159]
    tab_bad = [dict(r, pi_hat="0.25") if i == 0 else r for i, r in enumerate(tab_ok)]
    t["gate_p3_synthetic"] = {"pass_case": gate_p3(il159, tab_ok)["passed"],
                              "fail_case": gate_p3(il159, tab_bad)["differing_keys"]}
    # ---- r2d (review R34 addendum A2): label (c), S-Q staging, MC flags, drop on cells, pooled block, S-Replacement
    import tempfile
    fake = json.dumps({"verdicts": {"overall": "FALSIFIED"}}).encode()
    pin = ("c", "p", hashlib.sha256(fake).hexdigest())
    lab = v126_study_verdict(reader=lambda c, q: fake, pin=pin)
    try:
        v126_study_verdict(reader=lambda c, q: b"", pin=pin)
        missing = "not refused"
    except SystemExit as e:
        missing = str(e)
    t["v126_label_from_pinned_file"] = {"verdict": lab, "label": v126_label(lab), "missing_file": missing,
                                        "pin": list(V126_PIN)}
    tmp = Path(tempfile.mkdtemp(prefix="v128_sq_stage_"))
    ov = stage_sq(tmp)
    t["s_q_staging"] = {"overrides": sorted(ov), "files_staged": sum(1 for x in (tmp / "sq").rglob("*") if x.is_file()),
                        "all_pins_checked": True}
    raw_t = [dict(r) for r in raw]
    for r in raw_t[:20]:
        r["finish_reason"] = "max_tokens"
    t["mc_flags_synthetic"] = mc_flags(raw_t, inp, N3)
    raw_d = [dict(r) for r in raw]
    gem = [r for r in raw_d if r["model_requested"] == N3[2]][:40]
    for r in gem:
        r["settings"] = {"temperature": 0.7}
    inp_d = load_new(raw_d, probes128, coder, reg)
    t["drop_decision_on_cells"] = {"full": drop_decision(inp)["panel"], "cells_gemini_after_40_bad_settings":
                                   inp_d["cells_per_model"].get(N3[2]), "after": drop_decision(inp_d)["panel"],
                                   "cap_after": drop_decision(inp_d)["cap"]}
    tw, twil, twP, twse = synthetic(45, 0.2, 128811)
    ren = {"INS": "v0.20", "HOT": "v0.21", "GRO": "v0.22"}
    keep3 = lambda d: {(ren[k[0]], "T" + k[1]): v for k, v in d.items() if k[0] in ren}   # noqa: E731
    trio_s = {"cov": keep3(tw), "cov6": keep3(tw), "il": keep3(twil), "il_float": keep3(twil), "P": keep3(twP),
              "se": keep3(twse)}
    new_s = {"cov": _maps["cov"], "cov6": _maps["cov"], "il": il_s, "il_float": il_s, "il_noq5": il_s, "P": P_s,
             "se": _maps["se"]}
    pb = pooled_block(new_s, trio_s, panel_after_checks({m: 1.0 for m in N3}), {"label": None}, "CONFIRMED", n_perm,
                      trio_sq=trio_s, alias_units=("INS13",))
    t["pooled_block_synthetic"] = {"tests": sorted(pb), "n_primary": pb["primary"]["n"],
                                   "primary": pb["primary"]["verdicts"]["primary"], "s_q": pb["S-Q"]["verdicts"]["primary"]}
    raw_r = synthetic_raw(probes128, reg, models=N3 + ("gpt-6.2-astra",))
    rec_r = panel_after_checks({m: 1.0 for m in N3}, replaced=(N3[1],))
    sr = replacement_sensitivity(raw_r, probes128, coder, reg, rec_r, "gpt-6.2-astra", il_s, P_s, {"label": None},
                                 "CONFIRMED", n_perm)
    t["s_replacement_synthetic"] = {"models": sr["models"], "labels": sr["labels"], "n": sr["n"],
                                    "panel_after_replacement": rec_r["panel"], "cap": rec_r["cap"]}
    ut = tmp / "unit_table.csv"
    t["unit_table_synthetic"] = {"rows": write_unit_table(unit_table_rows("new", _maps["cov"], il_s, P_s, _maps["se"])
                                                          + unit_table_rows("trio", trio_s["cov"], trio_s["il"],
                                                                            trio_s["P"], trio_s["se"]), ut),
                                 "header": ut.read_text(encoding="utf-8").splitlines()[0]}
    DRY.parent.mkdir(parents=True, exist_ok=True)
    DRY.write_text(json.dumps(rec, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps(rec, indent=1, default=str))
    return rec


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--run", action="store_true")
    g.add_argument("--gates", metavar="STAGE", help="pre-lock gates on a folder staged by prereg/b1_stage_v1_28.sh")
    ap.add_argument("--stage", default=None, help="--run: the staged folder for the pooled test's trio inputs")
    ap.add_argument("--n-perm", type=int, default=1000)
    ap.add_argument("--worlds", type=int, default=10)
    a = ap.parse_args()
    if a.run:
        run(a.stage)
        return
    if a.gates:
        out = gates_prelock(a.gates)
        GATES.write_text(json.dumps(out, indent=1, default=str) + "\n", encoding="utf-8")
        print(json.dumps(out, indent=1, default=str))
        return
    dry_run(a.n_perm, a.worlds)


if __name__ == "__main__":
    main()
