#!/usr/bin/env python3
"""
score_v48.py - scorer for the Option B panel-overlap study (B1), v0.48. Computes sections 4 and 5 of
osf/v48/prereg/PRE_REGISTRATION_v0_48.md (locked, tag v0.48-prereg-r1). THE PRE-REGISTRATION IS AUTHORITATIVE; each
choice it leaves open is listed in CHOICES in osf/v48/postlock/DEVIATIONS_continued_v48.md (Entry 1), written before
any L5 answer was read.

Code reused unchanged (section 4.1, section 10 (iii)):
  osf/v42/scripts/score_v0_42.py  rho_pw, pi_hat, phi_panel, pair_arrays, perm_p_within, bootstrap, presence_test,
                                  verdict_gen, parity_p1 (gate G3), load_t3_table, write_outputs
  osf/v45/scripts/score_v0_45.py  Wave (t5 raw + coded tables, t5's own drop rule and served-ID exclusions),
                                  presence_P / recognition_share (N3 P), verdict_stab, verdict_phi, _median_time
  osf/v41/scripts/score_v41.py    load_wave (t3's certified extraction: v0.19 to v0.23 counts and recognition),
                                  phi_m, spearman, mc_completeness, TRUNC_REASONS
  osf/v48/scripts/mc_served_v48.py, run_acquisition_v48.hash_gate (locked kit)
  scripts/score_v0_23.py, osf/v19/acquire_v0_19.py (S-Q re-coding of L5 Phase B, as t3's coder runs them)

Modes:
  --run                     the real scoring, ONCE. Refuses unless tags v0.48-prereg-r1 and
                            v0.48-L5-acquisition-locked are on origin, the SHA-256 of code_v48.py and this file are
                            recorded in the postlock DEVIATIONS file, the coded L5 files and a "done" coding record
                            exist, and no earlier scoring started (marker osf/v48/_scoring_started_v48). Writes
                            osf/v48/v48_verdicts.json and osf/v48/v48_brand_table.csv.
  --synthetic L5DIR T5DIR OUT   tests on fakes (T5DIR: t5_raw.jsonl, coded/, optional coded_sq/); same run-once rule.
Python: the system python3 (numpy, scipy), as v0.42 and v0.45 scored.
"""
import argparse
import contextlib
import csv
import hashlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "v45" / "scripts"))
import score_v0_45 as S45     # noqa: E402  (bootstraps ROOT / HOME shim; imports v0.42's scorer unchanged)

S = S45.S
C = S45.C
ROOT = S45.ROOT
sv = S.sv
import numpy as np            # noqa: E402
from scipy import stats       # noqa: E402

sys.path.insert(0, str(HERE))
import mc_served_v48 as MC    # noqa: E402
import run_acquisition_v48 as R48   # noqa: E402

PHASE_ID = "v0.48"
PREREG = "osf/v48/prereg/PRE_REGISTRATION_v0_48.md"
PREREG_TAG = "v0.48-prereg-r1"
ACQ_TAG = "v0.48-L5-acquisition-locked"
SEEDS = {"H_Overlap_Presence": 480041, "H_Overlap_Index_Presence": 480041, "H_Overlap_Consistency": 480043,
         "C_Legacy_Continuity": 480044, "descriptives": 480045}
OMNI = list(sv.OMNI)
L6 = list(S.L6)
M2 = "claude-sonnet-4-5"
L5 = [m for m in L6 if m != M2]
N3 = list(S45.MODELS)
EXPECTED_PER_MODEL = 142
EXPECTED_TOTAL = 710
DROP_MIN_ANSWERED = 128            # section 5.3: fewer than 90% of 142 answered (i.e. fewer than 128) -> dropped
GAP_FLAG_DAYS = 14                 # section 5.1 MC_Gap
SERIES_BREAK_RHO = 0.30            # section 4.6 last paragraph
# section 4.5 S-COI: the five Cheil-touched brands and Denon (section 11; v0.62 DEVIATIONS Entry 0, Part F)
COI = {("v0.19", "Denon"), ("v0.20", "Eucerin"), ("v0.22", "BMW"), ("v0.22", "Bentley"), ("v0.22", "Chevrolet"),
       ("v0.23", "S03")}
COI_V23_NAME = {"S03": "Jack Daniel's"}
QUOTE_MAP = str.maketrans({"’": "'", "‘": "'"})   # S-Q, v0.45 DEVIATIONS Entry 2
NAN = float("nan")
T5_RAW = ROOT / "osf/v45/data/t5_raw.jsonl"
T5_CODED = ROOT / "osf/v45/data/coded"
T5_CODED_SQ = ROOT / "osf/v45/sensitivity/out/coded_t5"
L5_DATA = ROOT / "osf/v48/data"
DEST = ROOT / "osf/v48"
POSTLOCK = ROOT / "osf/v48/postlock/DEVIATIONS_continued_v48.md"
LOCK_MANIFEST = ROOT / "osf/v48/prereg/LOCK_MANIFEST_v0_48.sha256"
MARKER = "_scoring_started_v48"


class Halt(RuntimeError):
    pass


class Refused(RuntimeError):
    pass


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def brand_names():
    sc = _load(ROOT / "scripts/score_v0_23.py", "sc23_names")
    return {("v0.23", r["id"]): r["brand"] for r in sc.REGISTRY}


def name_of(key, names):
    return names.get(key, key[1])


# =========================================================================== legacy waves (t3 extraction)
class Legacy:
    """One legacy wave on the certified t3 extraction (score_v41.load_wave). pi uses answered Phase B calls as the
    denominator (section 4.1); phi needs all 6 Phase B answers of every model of the panel in that substrate.
    Recognition (DEVIATIONS Entry 2): a v0.23 R_ERR code is "not coded" (None), as on the N3 side
    (code_t4_v0_42.r_level_to_binary); it is left out of C_P and of |P| (section 4.4). Every other code is t3's
    extractor's (score_v33.recog_raw / recog_v19 / recog_v23), unchanged."""

    def __init__(self, base, name, v23_dir=None):
        self.name, self.base = name, Path(base)
        self.v23 = Path(v23_dir) if v23_dir else self.base / "v23"
        self.wave = sv.load_wave(sv._layout(self.base, self.v23))
        self.comp = sv.mc_completeness(self.base, self.v23)
        if len(self.comp["short_cells"]) >= 40:
            raise Halt(f"{name}: completeness cells truncated at 40; cannot form denominators")
        self.ans_b = {}
        for sub in OMNI:
            for m in L6:
                self.ans_b[(sub, m)] = sv.F
        for c in self.comp["short_cells"]:
            if c["phase"] == "B":
                self.ans_b[(c["substrate"], c["model"])] = c["ok"]
        self.keys = [(s, b) for s in OMNI for b in self.wave[s]["counts"]]
        self.recog, self.r_err = recog_codes(self.wave, self.keys, self.v23, name)

    def k(self, key, model):
        return int(self.wave[key[0]]["counts"][key[1]][L6.index(model)])

    def pi(self, models):
        out = {}
        for key in self.keys:
            den = sum(self.ans_b[(key[0], m)] for m in models)
            out[key] = sum(self.k(key, m) for m in models) / den if den else NAN
        return out

    def phi(self, models):
        out = {}
        for key in self.keys:
            if any(self.ans_b[(key[0], m)] != sv.F for m in models):
                out[key] = (None, "missing")
                continue
            phi, _pi, part = sv.phi_m([self.k(key, m) for m in models])
            out[key] = (phi, part)
        return out

    def recog_share(self, models):
        """C_P / |P| (section 4.4): retained models coding the brand recognized, over the retained models with a code
        (R_ERR = not coded, out of numerator and denominator; DEVIATIONS Entry 2). None if no model has a code."""
        out = {}
        for key in self.keys:
            vals = [self.recog[key][m] for m in models if self.recog[key][m] is not None]
            out[key] = sum(vals) / len(vals) if vals else None
        return out

    def C_P(self, models):
        """Number of models coding the brand recognized (R_ERR not counted)."""
        return {key: sum(self.recog[key][m] or 0 for m in models) for key in self.keys}

    def P(self, models):
        pi, cp = self.pi(models), self.recog_share(models)
        return {k: (100 * (cp[k] + 2 * pi[k]) / 3 if cp[k] is not None and np.isfinite(pi[k]) else NAN)
                for k in self.keys}

    def answered(self, model):
        return self.comp["per_model"].get(model, {}).get("ok", 0)

    def model_recognition_share(self, model):
        vals = [self.recog[key][model] for key in self.keys if self.recog[key][model] is not None]
        return sum(vals) / len(vals) if vals else None


def recog_codes(wave, keys, v23_dir, name):
    """{(sub, brand): {model: 1 | 0 | None}}. t3's extraction (load_wave recog vectors) for every code, except that a
    v0.23 Phase A row whose r_level is R_ERR becomes None ("not coded"), the N3 rule (code_t4_v0_42.r_level_to_binary).
    Non-R_ERR v0.23 codes are re-derived with that same function and must equal t3's extractor (score_v33.recog_v23),
    or scoring halts. Returns (codes, number of R_ERR rows of the six legacy models)."""
    codes = {}
    for s, b in keys:
        vec = wave[s]["recog"].get(b, [0] * len(L6))
        codes[(s, b)] = {m: int(vec[i]) for i, m in enumerate(L6)}
    n_err = 0
    path = Path(v23_dir) / "v23_phase_a_scored.json"
    for r in json.load(open(path, encoding="utf-8")):
        m, key = r.get("model_id"), ("v0.23", r.get("brand_id"))
        if m not in L6 or key not in codes:
            continue
        c = C.r_level_to_binary(r.get("r_level"))
        if c is None:
            n_err += 1
        elif c != codes[key][m]:
            raise Halt(f"{name}: v0.23 recognition {key} {m}: r_level_to_binary={c} but t3 extractor={codes[key][m]}")
        codes[key][m] = c
    return codes, n_err


# =========================================================================== S-Q copy of a legacy data folder
def sq_copy(src, dst):
    """Section 4.5 S-Q on a legacy folder: U+2019 and U+2018 -> U+0027 in every Phase B answer, then Phase B is
    re-coded by the locked t3 functions (v0.20-v0.22: load_wave reads response_text; v0.19: acquire_v0_19.parse_phase_b;
    v0.23: score_v0_23.score_phase_b with dry_run=True, i.e. mentions only, no judge). Phase A files are copied
    unchanged (no LLM label is re-requested). Returns the number of Phase B answers holding either quote."""
    src, dst = Path(src), Path(dst)
    n_curly = 0
    for sub in ("v20", "v21", "v22"):
        (dst / sub).mkdir(parents=True, exist_ok=True)
        shutil.copy(src / sub / "phase_a_results.csv", dst / sub / "phase_a_results.csv")
        rows = list(csv.DictReader(open(src / sub / "phase_b_results.csv", newline="", encoding="utf-8")))
        for r in rows:
            t = r.get("response_text") or ""
            n_curly += int(t != t.translate(QUOTE_MAP))
            r["response_text"] = t.translate(QUOTE_MAP)
        with open(dst / sub / "phase_b_results.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["model"])
            w.writeheader()
            w.writerows(rows)
    (dst / "v19").mkdir(parents=True, exist_ok=True)
    shutil.copy(src / "v19/phase_a_results.csv", dst / "v19/phase_a_results.csv")
    with open(src / "v19/phase_b_responses.jsonl", encoding="utf-8") as fi, \
            open(dst / "v19/phase_b_responses.jsonl", "w", encoding="utf-8") as fo:
        for line in fi:
            if line.strip():
                o = json.loads(line)
                t = o.get("response") or ""
                n_curly += int(t != t.translate(QUOTE_MAP))
                o["response"] = t.translate(QUOTE_MAP) if o.get("response") is not None else o.get("response")
                fo.write(json.dumps(o, ensure_ascii=False) + "\n")
    a19 = _load(ROOT / "osf/v19/acquire_v0_19.py", "acq19_sq")
    a19.PHASE_B_RESULTS = dst / "v19/phase_b_results.csv"
    with contextlib.redirect_stdout(io.StringIO()):
        a19.parse_phase_b(dst / "v19/phase_b_responses.jsonl")
    (dst / "v23").mkdir(parents=True, exist_ok=True)
    shutil.copy(src / "v23/v23_phase_a_scored.json", dst / "v23/v23_phase_a_scored.json")
    braw = json.load(open(src / "v23/v23_phase_b_raw.json", encoding="utf-8"))
    for r in braw:
        t = r.get("response") or ""
        n_curly += int(t != t.translate(QUOTE_MAP))
        if r.get("response") is not None:
            r["response"] = t.translate(QUOTE_MAP)
    json.dump(braw, open(dst / "v23/v23_phase_b_raw.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sc = _load(ROOT / "scripts/score_v0_23.py", "sc23_sq")
    sc.DATA_DIR = dst / "v23"
    sc.PHASE_B_RAW = dst / "v23/v23_phase_b_raw.json"
    sc.PHASE_B_SCORED = dst / "v23/v23_phase_b_scored.json"
    with contextlib.redirect_stdout(io.StringIO()):
        sc.score_phase_b(None, dry_run=True)
    return n_curly


# =========================================================================== checks
def provenance_rows(path):
    return list(csv.DictReader(open(path, newline="", encoding="utf-8")))


def qtype(sub, phase):
    if phase == "A":
        return "open (v0.23)" if sub == "v23" else "yes/no"
    return "category (v0.23)" if sub == "v23" else "category"


def _trunc(fr):
    fr = (fr or "").strip()
    return fr in sv.TRUNC_REASONS or fr.split(".")[-1] in sv.TRUNC_REASONS


def mc_truncation(rows_l5, rows_t3):
    out = {}
    for wave, rows in (("L5", rows_l5), ("t3", rows_t3)):
        for r in rows:
            if r["phase"] not in ("A", "B"):
                continue
            a = sv._norm_alias(r["alias"])
            if a == M2:
                continue
            d = out.setdefault(f"{wave}|{a}|{qtype(r['substrate'], r['phase'])}", {"calls": 0, "truncated": 0})
            d["calls"] += 1
            d["truncated"] += int(_trunc(r.get("finish_reason")))
    for d in out.values():
        d["share"] = d["truncated"] / d["calls"] if d["calls"] else None
    return {"status": "DESCRIPTIVE", "rule": "finish reason in score_v41.TRUNC_REASONS (provider calls, retries "
            "included; Gemini 2.5 Flash's counts are a floor); share = truncated / calls, so waves with different "
            "call counts (t3's 46 v0.23 open calls per model, an interrupted pass included, vs L5's 24) compare "
            "(DEVIATIONS Entry 2)", "cells": out}


def _median_ts(rows):
    from datetime import datetime
    ts = sorted(datetime.fromisoformat(r["timestamp"]) for r in rows
                if r["phase"] in ("A", "B") and r.get("timestamp") and r.get("returned_model_id"))
    return ts[len(ts) // 2] if ts else None


def mc_gap(rows_l5, w5):
    a, b = S45._median_time(w5.calls, "S0"), _median_ts(rows_l5)
    if not a or not b:
        return {"days": None, "flag": True, "note": "a median time is missing"}
    d = (b - a).total_seconds() / 86400
    return {"t5_S0_median_utc": a.isoformat(), "L5_median_utc": b.isoformat(), "days": d,
            "flag": not (0 <= d <= GAP_FLAG_DAYS), "rule": f"expected <= {GAP_FLAG_DAYS} days; outside, flagged"}


def gate_g1(l5_dir):
    ok, hashes = R48.hash_gate()
    rec_path = Path(l5_dir) / "probe_hash_check_v48.json"
    rec = json.load(open(rec_path)) if rec_path.exists() else None
    rec_ok = rec is not None and all(v.get("match") for v in rec.values()) and len(rec) == 8
    return {"gate": "G1", "passed": bool(ok and rec_ok), "now": f"{sum(v['match'] for v in hashes.values())}/"
            f"{len(hashes)}", "at_acquisition": None if rec is None else f"{sum(bool(v.get('match')) for v in rec.values())}/{len(rec)}"}


def gate_g2():
    """G2 call parity: the kit's tests (17 of 17 at the lock) and the runners they check are the locked files; every
    file of the v0.48 lock manifest still has its locked SHA-256."""
    bad, n = [], 0
    for line in LOCK_MANIFEST.read_text().splitlines():
        if not line.strip():
            continue
        want, rel = line.split(None, 1)
        n += 1
        if sha256(ROOT / rel.strip()) != want:
            bad.append(rel.strip())
    return {"gate": "G2", "passed": not bad and n > 0, "files": n, "differ": bad}


# =========================================================================== tests
def _undet(name, tier, seed, reason, **kw):
    return {"tier": tier, "seed": seed, "verdict": "UNDETERMINED", "reason": reason, **kw}


def continuity_label(v):
    return {"CONFIRMED": "PASS", "FALSIFIED": "FAIL", "MARGINAL": "MARGINAL"}.get(v, "UNDETERMINED")


def splice_outcome(prim, cont):
    if prim == "UNDETERMINED" or cont == "UNDETERMINED":
        return "Not determined"
    if prim == "FALSIFIED" or cont == "FAIL":
        return "No bridge"
    if prim == "PARTIAL" or cont == "MARGINAL":
        return "Weak bridge"
    return "Splice established"


def places(vals):
    """Index places within one category: 1 + number of brands with a strictly higher P (ties share a place)."""
    v = np.asarray(vals, float)
    return stats.rankdata(-v, method="min").astype(int)


def category_descriptives(pi_x, pi_y, P_x, P_y, names):
    out, pooled_pairs = {}, []
    all_diff, all_within1 = [], []
    jac3, jac5, taus = [], [], []
    for s in OMNI:
        keys = [k for k in pi_x if k[0] == s and np.isfinite(pi_x[k]) and np.isfinite(pi_y.get(k, NAN))
                and np.isfinite(P_x.get(k, NAN)) and np.isfinite(P_y.get(k, NAN))]
        if len(keys) < 3:
            out[s] = {"n": len(keys), "note": "fewer than 3 brands"}
            continue
        x, y = np.array([pi_x[k] for k in keys]), np.array([pi_y[k] for k in keys])
        px, py = np.array([P_x[k] for k in keys]), np.array([P_y[k] for k in keys])
        lx, ly = places(px), places(py)
        diff = np.abs(lx - ly)
        tau = stats.kendalltau(lx, ly, variant="b")
        top = {kk: (set(keys[i] for i in np.where(lx <= kk)[0]), set(keys[i] for i in np.where(ly <= kk)[0]))
               for kk in (3, 5)}
        jac = {kk: (len(a & b) / len(a | b) if (a | b) else None) for kk, (a, b) in top.items()}
        rho_pi = sv.spearman(x, y)
        out[s] = {"n": len(keys), "spearman_pi": rho_pi, "spearman_P": sv.spearman(px, py),
                  "kendall_tau_b_places": float(tau.statistic), "share_place_within_1": float(np.mean(diff <= 1)),
                  "jaccard_top3": jac[3], "jaccard_top5": jac[5], "mean_abs_place_change": float(np.mean(diff)),
                  "brands_moving_3_or_more": [{"brand": name_of(keys[i], names), "place_L5": int(lx[i]),
                                               "place_N3": int(ly[i])} for i in np.where(diff >= 3)[0]],
                  "delta_pi": float(np.mean(y - x)), "delta_P": float(np.mean(py - px)),
                  "series_break_label": bool(np.isfinite(rho_pi) and rho_pi < SERIES_BREAK_RHO)}
        n_pairs = len(keys) * (len(keys) - 1) / 2
        if np.isfinite(tau.statistic):
            taus.append((float(tau.statistic), n_pairs))
        all_diff.extend(diff.tolist())
        jac3.append(jac[3])
        jac5.append(jac[5])
        pooled_pairs.extend(keys)
    keys, x, y, g = S.pair_arrays(pi_x, pi_y, pooled_pairs)
    _, px, py, gp = S.pair_arrays(P_x, P_y, pooled_pairs)
    out["pooled"] = {
        "n": len(keys), "rho_pw_pi": S.rho_pw(x, y, g), "rho_pw_P": S.rho_pw(px, py, gp),
        "kendall_tau_b_places": (sum(t * w for t, w in taus) / sum(w for _, w in taus)) if taus else None,
        "share_place_within_1": float(np.mean(np.array(all_diff) <= 1)) if all_diff else None,
        "jaccard_top3_mean": float(np.mean([j for j in jac3 if j is not None])) if jac3 else None,
        "jaccard_top5_mean": float(np.mean([j for j in jac5 if j is not None])) if jac5 else None,
        "mean_abs_place_change": float(np.mean(all_diff)) if all_diff else None,
        "delta_pi": float(np.mean(y - x)) if len(keys) else None,
        "delta_P": float(np.mean(py - px)) if len(keys) else None,
        "note": "pooled rho = rho_pw (centred within-substrate ranks); pooled tau_b = per-category tau_b weighted by "
                "brand pairs; pooled Jaccard = mean over categories"}
    return out


def sens(x, y, cfg, primary_verdict, keys=None):
    if keys is not None:
        x = {k: v for k, v in x.items() if k in keys}
        y = {k: v for k, v in y.items() if k in keys}
    r = S.presence_test(x, y, SEEDS["descriptives"], cfg)
    v = S45.verdict_stab(r.get("rho", NAN), r.get("p_perm"))
    return {**r, "label_by_primary_rule": v, "same_label_as_primary": v == primary_verdict}


# =========================================================================== scoring
def score(l5_dir, t3_dir, t5_raw, t5_coded, t5_coded_sq, coding_record, cfg, enforce=True, old_layouts=None):
    l5_dir = Path(l5_dir)
    names = brand_names()
    brands = S45.brands_list()
    # ---- gates (section 5.2)
    g1, g2 = gate_g1(l5_dir), gate_g2()
    g3 = S.parity_p1(out_path=None)
    gates = {"G1_probe_parity": g1, "G2_call_parity": g2, "G3_t3_parity": g3}
    if enforce:
        for n, g in gates.items():
            if not g.get("passed"):
                raise Halt(f"gate {n} failed: {json.dumps(sv._clean(g))[:600]}")
    # ---- waves
    ov = Legacy(l5_dir, "L5_overlap")
    t3 = Legacy(t3_dir, "L5_t3")
    for w in (ov, t3):
        if set(w.keys) != set(brands):
            raise Halt(f"{w.name}: brand units differ from v0.41's locked table")
    w5 = S45.Wave(C.read_raw(t5_raw), *C.read_tables(t5_coded), brands, "t5")
    # ---- manipulation checks and drop rule (sections 3.2, 5.1, 5.3, 5.4)
    rows_l5 = provenance_rows(l5_dir / "v48_provenance.csv")
    rows_t3 = [r for r in provenance_rows(Path(t3_dir) / "v41_provenance.csv")]
    served = MC.check([r for r in rows_l5 if r["phase"] in ("A", "B")])
    answered = {m: ov.answered(m) for m in L5}
    dropped = {}
    for m in L5:
        why = []
        if served["models"][m]["verdict"] != "SERVED_AS_T3":
            why.append(f"MC_Served: {served['models'][m]['verdict']} {served['models'][m]['returned_ids']}")
        if answered[m] < DROP_MIN_ANSWERED:
            why.append(f"answered {answered[m]} of {EXPECTED_PER_MODEL} (< {DROP_MIN_ANSWERED})")
        if why:
            dropped[m] = why
    keep = [m for m in L5 if m not in dropped]
    panel_label = {5: "L5", 4: "reduced panel (L4)", 3: "reduced panel (L3)"}.get(len(keep), f"{len(keep)} models")
    n3 = [m for m in N3 if (m, "S0") not in w5.excl]
    mcs = {"MC_Complete": {"answered": sum(answered.values()), "expected": EXPECTED_TOTAL,
                           "per_model": {m: {"answered": answered[m], "expected": EXPECTED_PER_MODEL} for m in L5},
                           "short_cells": [c for c in ov.comp["short_cells"] if c["model"] != M2]},
           "MC_Served": served, "MC_Probe_Parity": g1, "MC_Call_Parity": g2,
           "MC_Truncation": mc_truncation(rows_l5, rows_t3), "MC_Gap": mc_gap(rows_l5, w5),
           "MC_NoOverlap": {"kit_check_at_start": "the kit refuses to start while another paid collection runs; "
                                                  "the acquisition ran (run_summary_v48.json present: "
                                                  f"{(l5_dir / 'run_summary_v48.json').exists()})",
                            "after_run_log_check": "manual (run log), recorded in DEVIATIONS; not checkable here"},
           "MC_Budget": budget_check(l5_dir, coding_record),
           "MC_Judge": {**judge_check(coding_record, l5_dir), "r_err_L5_overlap": ov.r_err, "r_err_t3": t3.r_err}}
    # ---- statistics
    pi_ov, pi_t3 = ov.pi(keep), t3.pi(keep)
    pi_n3 = S.pi_hat(w5.D, n3, "S0") if n3 else {}
    P_ov = ov.P(keep) if keep else {}
    P_n3 = {k: (NAN if v is None else v) for k, v in S45.presence_P(w5, n3).items()} if n3 else {}
    too_few = len(keep) < 3 or len(n3) < 2
    hyps = {}
    seed = SEEDS["H_Overlap_Presence"]
    if too_few:
        hyps["H_Overlap_Presence"] = _undet("H_Overlap_Presence", "PRIMARY", seed,
                                            "fewer than 3 L5 or fewer than 2 N3 models retained (section 4.2, 5.4)")
    else:
        r = S.presence_test(pi_ov, pi_n3, seed, cfg)
        hyps["H_Overlap_Presence"] = {"tier": "PRIMARY", "seed": seed, **r,
                                      "verdict": S45.verdict_stab(r.get("rho", NAN), r.get("p_perm"))}
    seed = SEEDS["C_Legacy_Continuity"]
    if len(keep) < 3:
        hyps["C_Legacy_Continuity"] = _undet("C_Legacy_Continuity", "GATE", seed, "fewer than 3 L5 models retained")
    else:
        r = S.presence_test(pi_t3, pi_ov, seed, cfg)
        hyps["C_Legacy_Continuity"] = {"tier": "GATE", "seed": seed, **r,
                                       "verdict": continuity_label(S.verdict_gen(r.get("rho", NAN), r.get("p_perm")))}
    seed = SEEDS["H_Overlap_Index_Presence"]
    if too_few:
        hyps["H_Overlap_Index_Presence"] = _undet("H_Overlap_Index_Presence", "SECONDARY", seed, "as the primary")
    else:
        r = S.presence_test(P_ov, P_n3, seed, cfg)
        hyps["H_Overlap_Index_Presence"] = {"tier": "SECONDARY", "seed": seed, **r,
                                            "verdict": S45.verdict_stab(r.get("rho", NAN), r.get("p_perm"))}
    seed = SEEDS["H_Overlap_Consistency"]
    phi_ov = ov.phi(keep) if keep else {}
    phi_n3 = S.phi_panel(w5.D, n3, "S0") if n3 else {}
    if len(keep) < 3 or len(n3) < 3:
        hyps["H_Overlap_Consistency"] = _undet("H_Overlap_Consistency", "SECONDARY", seed,
                                               "fewer than 3 L5 or 3 N3 models retained (section 4.4)")
    else:
        x = {k: v[0] for k, v in phi_ov.items() if v[1] == "defined"}
        y = {k: v[0] for k, v in phi_n3.items() if v[1] == "defined"}
        r = S.presence_test(x, y, seed, cfg)
        hyps["H_Overlap_Consistency"] = {"tier": "SECONDARY", "seed": seed, **r,
                                         "verdict": S45.verdict_phi(r["n"], r.get("rho", NAN), r.get("p_perm"))}
    prim, cont = hyps["H_Overlap_Presence"]["verdict"], hyps["C_Legacy_Continuity"]["verdict"]
    outcome = splice_outcome(prim, cont)
    # ---- descriptives (section 4.5)
    desc = {}
    if keep and n3:
        desc["per_category"] = category_descriptives(pi_ov, pi_n3, P_ov, P_n3, names)
        breaks = [s for s in OMNI if desc["per_category"].get(s, {}).get("series_break_label")]
    else:
        breaks = []
    desc["recognition_share_by_model"] = {
        **{f"L5|{m}": ov.model_recognition_share(m) for m in L5},
        **{f"N3|{m}": _n3_recog(w5, m) for m in N3}}
    if keep and n3 and not too_few:
        t3_l6 = {k: v["pi"] for k, v in S.load_t3_table().items()}
        sq = {}
        if t5_coded_sq and Path(t5_coded_sq).exists():
            tmp = Path(tempfile.mkdtemp(prefix="v48_sq_"))
            n_curly = sq_copy(l5_dir, tmp)
            ov_sq = Legacy(tmp, "L5_overlap_SQ")
            w5_sq = S45.Wave(C.read_raw(t5_raw), *C.read_tables(t5_coded_sq), brands, "t5_SQ")
            n3_sq = [m for m in N3 if (m, "S0") not in w5_sq.excl]
            sq = sens(ov_sq.pi(keep), S.pi_hat(w5_sq.D, n3_sq, "S0"), cfg, prim)
            sq["L5_phase_b_answers_with_curly_quotes"] = n_curly
            sq["L5_cells_changed"] = [{"substrate": s, "brand": name_of((s, b), names), "model": m,
                                       "k": ov.k((s, b), m), "k_SQ": ov_sq.k((s, b), m)}
                                      for (s, b) in ov.keys for m in L5 if ov.k((s, b), m) != ov_sq.k((s, b), m)]
            shutil.rmtree(tmp, ignore_errors=True)
        else:
            sq = {"note": "t5 S-Q tables not supplied"}
        desc["sensitivities"] = {
            "N3_run1_only": sens(pi_ov, S.pi_hat(w5.D, n3, "S0", runs=(1,)), cfg, prim),
            "S_COI": {**sens(pi_ov, pi_n3, cfg, prim, keys=[k for k in brands if k not in COI]),
                      "excluded": sorted(f"{s} {name_of((s, b), names)}" for s, b in COI)},
            "S_Q": sq,
            "L5_overlap_vs_published_L6_t3": S.presence_test(t3_l6, pi_ov, SEEDS["descriptives"], cfg),
            "seed": SEEDS["descriptives"]}
    desc["dropped_models"] = {m: dropped_model(m, ov, t3, pi_ov, pi_n3) for m in dropped}
    desc["old_series_L5"], old_rows = old_series(keep, t3, ov, old_layouts)
    out = {"phase": PHASE_ID, "prereg": PREREG, "prereg_tag": PREREG_TAG, "acquisition_tag": ACQ_TAG,
           "seeds": SEEDS, "draws": {"permutation": cfg.n_perm, "bootstrap": cfg.n_boot},
           "gates": gates, "panel": {"L5_retained": keep, "L5_dropped": dropped, "label": panel_label,
                                     "N3_retained": n3, "missing": {M2: "Claude Sonnet 4.5, retired; never imputed"}},
           "manipulation_checks": mcs, "verdicts": hyps,
           "splice": {"outcome": outcome, "takes_brands_off_watch": outcome == "Splice established",
                      "categories_with_series_break_label": breaks,
                      "rule": "section 4.6 (precedence: Not determined > No bridge > Weak bridge > Splice established)"},
           "descriptives": desc,
           "inputs_sha256": inputs_sha(l5_dir, t5_raw, t5_coded, t5_coded_sq)}
    rows = []
    locked_t3 = S.load_t3_table()
    for key in brands:
        r = {"substrate": key[0], "brand": key[1], "brand_name": name_of(key, names),
             "pi_L6_t3_published": locked_t3[key]["pi"], "pi_L5_t3": pi_t3.get(key),
             "pi_L5_overlap": pi_ov.get(key), "pi_N3_S0": pi_n3.get(key),
             "phi_L5_overlap": phi_ov.get(key, (None,))[0], "phi_partition_L5_overlap": phi_ov.get(key, (None, ""))[1],
             "phi_N3_S0": phi_n3.get(key, (None,))[0], "phi_partition_N3_S0": phi_n3.get(key, (None, ""))[1],
             "P_L5_overlap": P_ov.get(key), "P_N3_S0": P_n3.get(key)}
        for m in L5:
            r[f"k_{m}"] = ov.k(key, m)
        r.update(old_rows.get(key, {}))
        rows.append(r)
    return out, rows


OLD_ROUNDS = {"round1_t1": "t1", "round2_t2": "t2"}   # score_v41.LAYOUT (v0.41's certified paths)


def _places_by_cat(P):
    out = {}
    for s in OMNI:
        keys = [k for k in P if k[0] == s and np.isfinite(P[k])]
        if keys:
            for k, pl in zip(keys, places([P[k] for k in keys])):
                out[k] = int(pl)
    return out


def old_series(keep, t3, ov, layouts=None):
    """Section 5.4: the old series for rounds 1 to 3 recomputed on the retained L5 models (descriptive; no test reads
    it). Rounds 1 and 2 come from v0.41's certified layouts (score_v41.LAYOUT t1 and t2), round 3 is t3. Each round's
    L6 pi_hat and C_P recomputed here are compared with v0.41's locked three-wave table (information, not a gate).
    'Places moved' (section 4.7) is reported only between two rounds on the same panel: overlap L5 vs round 3 L5."""
    layouts = layouts if layouts is not None else {n: sv.LAYOUT[w] for n, w in OLD_ROUNDS.items()}
    table = {}
    for r in csv.DictReader(open(S.T3_TABLE, newline="", encoding="utf-8")):
        table[(r["wave"], r["substrate"], r["brand"])] = r
    out = {"rule": "section 5.4: rounds 1 to 3 recomputed on the retained L5 models; section 4.7: places moved only "
                   "between rounds on the same panel", "panel": keep, "rounds": {}}
    per_brand = {}
    rounds = {}
    for name, lay in layouts.items():
        wave = OLD_ROUNDS.get(name, name)
        need = [Path(lay["v23"]) / "v23_phase_a_scored.json", Path(lay["v23"]) / "v23_phase_b_scored.json"] + \
               [Path(lay["base"]) / sv.SUBDIR[s] / f for s in ("v0.19", "v0.20", "v0.21", "v0.22")
                for f in ("phase_a_results.csv", "phase_b_results.csv")]
        missing = [str(p) for p in need if not p.exists()]
        if missing:
            out["rounds"][name] = {"status": "MISSING", "looked_in": {k: str(v) for k, v in lay.items()},
                                   "missing_files": missing}
            continue
        rounds[name] = (wave, Legacy(lay["base"], name, lay["v23"]), need)
    rounds["round3_t3"] = ("t3", t3, [])
    for name, (wave, w, need) in rounds.items():
        pi6, cp6 = w.pi(L6), w.C_P(L6)
        diffs = [k for k in w.keys if (wave, k[0], k[1]) not in table
                 or abs(pi6[k] - float(table[(wave, k[0], k[1])]["pi_hat"])) > 1e-12
                 or cp6[k] != int(table[(wave, k[0], k[1])]["C_P"])]
        pi, P = (w.pi(keep), w.P(keep)) if keep else ({}, {})
        out["rounds"][name] = {
            "status": "RECOMPUTED", "wave": wave, "base": str(w.base), "v23": str(w.v23),
            "completeness": w.comp["status"], "r_err": w.r_err,
            "L6_parity_with_three_wave_table": {"brands": len(w.keys), "differ": [list(k) for k in diffs][:20],
                                                "passed": not diffs},
            "inputs_sha256": {str(p): sha256(p) for p in need}}
        for k in w.keys:
            per_brand.setdefault(k, {})[f"pi_L5_{wave}"] = pi.get(k)
            per_brand[k][f"P_L5_{wave}"] = P.get(k)
    if keep:
        pl3, plo = _places_by_cat(t3.P(keep)), _places_by_cat(ov.P(keep))
        moved = {}
        for s in OMNI:
            d = [abs(plo[k] - pl3[k]) for k in t3.keys if k[0] == s and k in pl3 and k in plo]
            moved[s] = {"n": len(d), "mean_abs_place_change": float(np.mean(d)) if d else None,
                        "moved_3_or_more": int(sum(x >= 3 for x in d))}
        out["places_moved_overlap_vs_round3_L5"] = moved
        for k in t3.keys:
            per_brand.setdefault(k, {})["place_L5_t3"] = pl3.get(k)
            per_brand[k]["place_L5_overlap"] = plo.get(k)
    return out, per_brand


def _n3_recog(w5, m):
    codes = [int(r["recognized"]) for r in w5.A if r["model"] == m and r["condition"] == "S0"
             and r.get("recognized") not in (None, "")]
    return sum(codes) / len(codes) if codes else None


def dropped_model(m, ov, t3, pi_ov, pi_n3):
    """Section 3.2: a dropped model's answers are kept and reported descriptively (no test, no verdict)."""
    own = ov.pi([m])
    out = {"answered": ov.answered(m), "recognition_share": ov.model_recognition_share(m),
           "mean_pi": float(np.nanmean(list(own.values())))}
    for name, other in (("rho_pw_vs_retained_L5_overlap", pi_ov), ("rho_pw_vs_N3_S0", pi_n3),
                        ("rho_pw_vs_own_t3", t3.pi([m]))):
        keys, a, b, g = S.pair_arrays(own, other)
        out[name] = {"n": len(keys), "rho": S.rho_pw(a, b, g) if len(keys) >= 3 else NAN}
    return out


def budget_check(l5_dir, coding_record):
    st = json.load(open(Path(l5_dir) / "budget_state_v48.json"))
    cr = coding_record or {}
    total = cr.get("spend_after_usd", st["spent_usd"])
    return {"acquisition_usd": st["spent_usd"], "coding_usd": cr.get("coding_spend_usd"), "total_usd": total,
            "pause_usd": st["pause_usd"], "hard_stop_usd": st["hard_stop_usd"],
            "pass": total < st["pause_usd"] and cr.get("guard_state_after", "running") == "running"}


def judge_check(coding_record, l5_dir):
    cr = coding_record or {}
    errs = 0
    p = Path(l5_dir) / "v23/v23_phase_a_scored.json"
    if p.exists():
        errs = sum(1 for r in json.load(open(p, encoding="utf-8")) if str(r.get("r_level")).upper() == "R_ERR")
    return {"requests": cr.get("requests"), "probe_returned_model": cr.get("probe_returned_model"),
            "r_err": errs, "flag": errs > 0,
            "note": "R_ERR is 'not coded' (None) on L5 and t3, as on N3 (code_t4_v0_42.r_level_to_binary): left out "
                    "of C_P and of |P| (DEVIATIONS Entry 2)"}


def inputs_sha(l5_dir, t5_raw, t5_coded, t5_coded_sq):
    out = {}
    for p in sorted(Path(l5_dir).rglob("*")):
        if p.is_file() and p.suffix in (".csv", ".json", ".jsonl"):
            out[str(p.relative_to(l5_dir))] = sha256(p)
    out["t5_raw"] = sha256(t5_raw)
    for d, tag in ((t5_coded, "t5_coded"), (t5_coded_sq, "t5_coded_SQ")):
        if d and Path(d).exists():
            for p in sorted(Path(d).glob("*.csv")):
                out[f"{tag}/{p.name}"] = sha256(p)
    return out


# =========================================================================== run once
def coded_present(l5_dir):
    l5_dir = Path(l5_dir)
    need = [l5_dir / "v19/phase_a_results.csv", l5_dir / "v19/phase_b_results.csv",
            l5_dir / "v23/v23_phase_a_scored.json", l5_dir / "v23/v23_phase_b_scored.json",
            l5_dir / "coding/coding_record_v48.json"]
    missing = [str(p) for p in need if not p.exists()]
    rec = None
    if not missing:
        rec = json.load(open(need[-1]))
        if rec.get("status") != "done":
            missing.append(f"coding record status {rec.get('status')!r} (not 'done')")
    return missing, rec


def run_once(dest, l5_dir):
    """Refuse a second scoring or a scoring without the coded files; then create the start marker (O_EXCL)."""
    dest = Path(dest)
    if (dest / MARKER).exists() or (dest / "v48_verdicts.json").exists():
        raise Refused(f"scored once already ({dest / MARKER} or v48_verdicts.json exists)")
    missing, rec = coded_present(l5_dir)
    if missing:
        raise Refused(f"coded L5 files missing: {missing}")
    dest.mkdir(parents=True, exist_ok=True)
    fd = os.open(dest / MARKER, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    os.write(fd, json.dumps({"started_by": "score_v48.py", "sha256": sha256(Path(__file__))}).encode())
    os.close(fd)
    return rec


# Reused code, unchanged since v0.45-scored f6827c7 (SHA-256; checked before the real run). The v0.48 kit files
# (mc_served_v48.py, run_acquisition_v48.py, guard_v48.py, ...) are checked by gate G2 against the lock manifest.
PINS = {
    "osf/v42/scripts/score_v0_42.py": "21ce0c355a428762bd44c90ad39431099a8579557491f8099c5d58fcd2efd545",
    "osf/v42/scripts/code_t4_v0_42.py": "d0e4e685b5e3e1d983190726b5e88ef2b841b4589d5802ba67b86e31e4148220",
    "osf/v42/scripts/budget_v0_42.py": "88fc38f26ae665f4e9082286d1a2823c3f3e49d4d007217660400c079e0dab98",
    "osf/v45/scripts/score_v0_45.py": "6fa26930daf801f05ddb7bc49b76080eb93ab5367783f61e3b2f61067926fd2a",
    "osf/v45/scripts/code_t5_v0_45.py": "4c54fc890b138faa179c70bf9ff6f32b29b4542f34963a4a37da068236b80301",
    "osf/v45/scripts/budget_v0_45.py": "b4524b3cf0dfbab20de7bec1ae2b4f6c940832494242c5d4f1434910d2554eb0",
    "osf/v41/scripts/score_v41.py": "c4231b6805896a077b9b16d8f315bf19ae6297435293deb1de32375d7424dc31",
    "osf/v41/v41_three_wave_table.csv": "dd239926886f24f3c9e5b12c27ea89c9c8e12a222ff7dce4070b51fd49923219",
    "scripts/score_v0_31.py": "193ac0e0c98593d00fe252e4f78674cb212de9124d4e7486a26295880337460b",
    "scripts/score_v33.py": "c6b9720496d8abf78450ce297482c27f6e9b1aba76c3452e7964183c7b7fd866",
    "scripts/score_v0_23.py": "ee348a97e670ef0b602f216c6de72b3a648799ed1723b95c59a7e1b680f79d6e",
    "osf/v19/acquire_v0_19.py": "fe95dfed8a791e2e586bb3ecf2e4f2b2a7f1ea3d0727c258bec3c852d128ef44",
}


def pins_ok():
    return {rel: sha256(ROOT / rel) for rel, want in PINS.items() if sha256(ROOT / rel) != want}


def real_preconditions():
    bad = pins_ok()
    if bad:
        raise Refused(f"reused code changed since the pins: {bad}")
    r = subprocess.run(["git", "-C", str(ROOT), "ls-remote", "--tags", "origin", PREREG_TAG, ACQ_TAG],
                       capture_output=True, text=True, timeout=60)
    if f"refs/tags/{PREREG_TAG}" not in r.stdout or f"refs/tags/{ACQ_TAG}" not in r.stdout:
        raise Refused(f"{PREREG_TAG} and {ACQ_TAG} must be on origin")
    txt = POSTLOCK.read_text(encoding="utf-8") if POSTLOCK.exists() else ""
    missing = [n for n in ("code_v48.py", "score_v48.py") if sha256(HERE / n) not in txt]
    if missing:
        raise Refused(f"SHA-256 of {missing} not recorded in {POSTLOCK}")


def write(out, rows, dest):
    S.write_outputs(out, rows, Path(dest) / "v48_verdicts.json", Path(dest) / "v48_brand_table.csv")


def main(argv=None):
    ap = argparse.ArgumentParser(description="AIAS v0.48 scorer (Option B panel overlap)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--run", action="store_true")
    g.add_argument("--synthetic", nargs=3, metavar=("L5DIR", "T5DIR", "OUT"))
    ap.add_argument("--t3-dir", default=None, help="--synthetic only (default: osf/v41/data)")
    ap.add_argument("--draws", type=int, default=None, help="--synthetic only")
    a = ap.parse_args(argv)
    if a.run and (a.draws or a.t3_dir):
        ap.error("--draws and --t3-dir are for --synthetic only")
    cfg = S.Cfg(a.draws, a.draws) if a.draws else S.Cfg()
    try:
        if a.run:
            real_preconditions()
            rec = run_once(DEST, L5_DATA)
            out, rows = score(L5_DATA, sv.DATA3, T5_RAW, T5_CODED, T5_CODED_SQ, rec, cfg)
            write(out, rows, DEST)
            dest = DEST
        else:
            l5, t5, dest = (Path(x).resolve() for x in a.synthetic)
            if dest == DEST.resolve() or l5 == L5_DATA.resolve():
                ap.error("--synthetic must not use the real L5 folder or osf/v48")
            rec = run_once(dest, l5)
            out, rows = score(l5, Path(a.t3_dir) if a.t3_dir else sv.DATA3, t5 / "t5_raw.jsonl", t5 / "coded",
                              t5 / "coded_sq", rec, cfg)
            write(out, rows, dest)
    except Refused as e:
        print(f"[v48] REFUSED: {e}", file=sys.stderr)
        return 3
    except Halt as e:
        print(f"[v48] HALT: {e}", file=sys.stderr)
        return 4
    print(f"wrote {dest}/v48_verdicts.json")
    for k, v in out["verdicts"].items():
        print(f"  {k}: {v['verdict']} rho={v.get('rho')} p={v.get('p_perm')} n={v.get('n')}")
    print(f"  splice: {out['splice']['outcome']}; panel {out['panel']['label']}; N3 {out['panel']['N3_retained']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
