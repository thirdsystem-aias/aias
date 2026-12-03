#!/usr/bin/env python3
"""
score_v1_26.py -- AIAS(TM) v1.26 (#33, Coverage Paper B: stability across question wording). DRAFT r1 kit.

IMPORTED, not forked: Paper A's locked scorer score_v1_12.py (tag v1.12-prereg-r1) supplies the answer index, the
probe design, beta / Cov* (Rasch-type null, floors), pi_cov, rho_w (centred), the permutation p, the bootstrap, the
n floor, MC_Situation and the separability and replication verdict functions. This file adds only what section 4 of
the v1.26 pre-registration defines: the three wording arms, the retest benchmark against Paper A's answers, the
wording verdicts, the overall verdict, the parity gates W-P0 to W-P3 and the exactly-once rule.

THE PRE-REGISTRATION PROSE IS AUTHORITATIVE; where it is silent the simplest faithful option is taken (SCORER_NOTES).

SCORER_NOTES
 W1 Answers of every arm are indexed by Paper A's CEP probe ID (paper_a_probe_id), so CEP j is the same situation in
    Paper A, W0, W1 and W2. One answer per (substrate, model, CEP, run) per arm.
 W2 Cov* per arm and panel = Paper A's coverage_table + cov_star_map on that arm's answers alone (floor 14, at least
    2 of 3 panel models naming); pi_cov likewise.
 W3 Retest benchmark rho_T = rho_w(Cov*_PaperA, Cov*_W0) on N3 (Paper A's answers of 2026-11-14/15 against this
    collection's W0 answers); one-sided permutation p, seed 125001.
 W4 Wording statistic rho_k = rho_w(Cov*_W0, Cov*_Wk) on the same panel, same session; one-sided p (seeds below).
 W5 Exactly once: --run refuses if outputs/SCORED_ONCE_v1_26.json or the verdict file exists; it writes the
    SCORED_ONCE record (commit, start time, input SHA-256) before any statistic. A crash after that is a DEVIATIONS
    entry, never a silent re-run.
 W6 No model API is called here. --run refuses before tag v1.26-prereg-r1 is on origin.
 W7 (r1) Coding: --code runs Paper A's own CLI (score_v1_12.py --code) on the v1.26 raw file in a subprocess, so the
    coder, its Phase B path and URL removal are Paper A's, unchanged; the output keeps Paper A's file names. For the
    real record the pinned coder blob must first equal the coder at tag v0.42-prereg-r1.
 W8 (r1) Drop rule (section 7): a model with fewer than 90% of an arm's 225 calls answered leaves every test that uses
    that arm; a test whose panel loses a model is capped at MARGINAL (Paper A section 7.3), and one left with fewer
    than 2 models is UNDETERMINED (no unit can be rated). For H33_Retest the same reduced panel is applied to Paper A's
    answers, so both sides use the same models.
 W9 (r1) MC_Situation (section 4.3) is computed per arm on N3; an arm Wk that fails makes H33_Wk UNDETERMINED. A W0
    failure is reported and changes no verdict (section 4.3; proposed at r1, locked as written).
 W10 (r1) Sensitivities S1 to S7 are computed with permutation p (10,000 draws) and no bootstrap (verdicts use point
    estimates). S6 uses raw Cov (k = 2) on the units Cov* rates in each arm.
 W11 (lock) Per-W occupancy (a section 7 descriptive) is computed by per_w_occupancy: per arm on N3, pooled over models
    and runs, a unit occupies cue type W if any answer to a CEP of W names it; per W the answers, mean registry
    brands per answer and units occupying W; over units named at least once, the number of W occupied (mean, median,
    count at 1 to 7). Descriptive only.
"""
import argparse
import collections
import hashlib
import json
import math
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
A_SCRIPTS = ROOT / "osf/methodology/v1_12/scripts"
sys.path.insert(0, str(A_SCRIPTS))
import score_v1_12 as A  # noqa: E402  (Paper A's locked scorer, imported unchanged)

PHASE_ID = "v1.26"
PREREG_TAG = "v1.26-prereg-r1"
V125 = ROOT / "osf/methodology/v1_26"
PROBES_PATH = V125 / "prereg/probes_v1_26.jsonl"
RAW_PATH = V125 / "data/v126_raw.jsonl"
CODED_DIR = V125 / "data/coded"
OUT_DIR = V125 / "outputs"
VERDICTS_PATH = OUT_DIR / "v126_verdicts.json"
SCORED_ONCE_PATH = OUT_DIR / "SCORED_ONCE_v1_26.json"
A_MANIFEST = ROOT / "osf/methodology/v1_12/prereg/LOCK_MANIFEST_v1_12.sha256"
A_UNIT_TABLE = ROOT / "osf/methodology/v1_12/v112_unit_table.csv"
A_CODED = ROOT / "osf/methodology/v1_12/data/coded"

FABLE, GPT6, GPT62, GEM4 = "claude-fable-5-2", "gpt-6-astra", "gpt-6.2-astra", "gemini-4-argon"
MODELS = [FABLE, GPT62, GEM4, GPT6]
PANELS = {"N3": [FABLE, GPT6, GEM4], "NF": [FABLE, GPT62, GEM4]}
PRIMARY_PANEL = "N3"
ARMS, VARIANTS = ["W0", "W1", "W2"], ["W1", "W2"]
SEEDS = {"H33_Retest": 125001, "H33_W1": 125002, "H33_W2": 125003, "H33_Sep_W1": 125004, "H33_Sep_W2": 125005,
         "H33_NF_W1": 125006, "H33_NF_W2": 125007}
RET_CONF, RET_FALS = 0.50, 0.30             # H33_Retest: Paper A's H4 reliability bands (section 4.2)
BENCH_MIN = 0.30                            # below it the benchmark cannot test wording: UNDETERMINED (section 4.3)
GAP_CONF, GAP_FALS = 0.10, 0.25             # Delta_k = rho_T - rho_k (section 4.3)
ALPHA = 0.05
MC_COMPLETE_MIN, MC_MODEL_MIN, MC_TRUNC_FLAG = 0.98, 0.90, 0.05   # section 4.3
EXPECTED_TOTAL = 2700
NAN = float("nan")


class Refused(RuntimeError):
    pass


def _finite(v):
    return v is not None and isinstance(v, (int, float)) and math.isfinite(v)


# ------------------------------------------------------------------ answers and Cov*
def index_arm(rows, design_ceps, arm=None):
    """rows: {substrate, model, paper_a_probe_id (or probe_id), run, brands}; CEP answers only (W1)."""
    cep_ids = {p for v in design_ceps.values() for p in v}
    out = {}
    for r in rows:
        if arm is not None and r.get("arm") != arm:
            continue
        pid = r.get("paper_a_probe_id", r.get("probe_id"))
        if pid not in cep_ids:
            continue
        k = (r["substrate"], r["model"], pid, int(r["run"]))
        if k in out:
            raise ValueError(f"duplicate answer {k} in arm {arm}")
        out[k] = frozenset(r["brands"])
    return out


def cov_maps(ans, brands_by_sub, ceps_by_sub, panel, null="rasch", floor=None):
    tab = A.coverage_table(ans, brands_by_sub, ceps_by_sub, panel, null)
    floor = A.FLOOR_FULL if floor is None else floor
    units = sorted({(s, b) for (s, b, _m) in tab})
    cs = {u: A.cov_star(tab, u[0], u[1], panel, floor)["cov_star"] for u in units}
    return cs, A.pi_cov_map(tab, panel)


def rho_stat(xd, yd, seed, sided="one", n_perm=A.N_PERM, n_boot=A.N_BOOT, centred=True):
    """Paper A's rho_test; with n_boot = 0 (power simulation, sensitivities) the bootstrap is skipped."""
    if n_boot > 0:
        return A.rho_test(xd, yd, seed, sided, n_perm=n_perm, n_boot=n_boot, centred=centred)
    keys, x, y, g, info = A.paired(xd, yd)
    out = dict(info, sided=sided, seed=seed, below_n_floor=A.below_n_floor(info), centred=centred)
    rho = A.rho_w(x, y, g, centred) if info["n"] >= 3 else NAN
    out["rho_w"] = rho
    out["p_perm"] = A.perm_p(x, y, g, rho, seed, sided, n_perm, centred) if _finite(rho) and n_perm > 0 else NAN
    return out


# ------------------------------------------------------------------ verdicts (section 4)
def verdict_retest(t):
    """H33_Retest (section 4.2), Paper A's H4 bands applied to rho_T: CONFIRMED iff rho_T >= 0.50 and one-sided
    p < 0.05; FALSIFIED iff rho_T < 0.30 or p >= 0.05; MARGINAL otherwise; UNDETERMINED below the n floor."""
    r, p = t.get("rho_w", NAN), t.get("p_perm", NAN)
    if t.get("below_n_floor", True) or not (_finite(r) and _finite(p)):
        return "UNDETERMINED"
    if r >= RET_CONF and p < ALPHA:
        return "CONFIRMED"
    if r < RET_FALS or p >= ALPHA:
        return "FALSIFIED"
    return "MARGINAL"


def verdict_wording(tk, tT):
    """H33_Wk (section 4.3). Delta_k = rho_T - rho_k. UNDETERMINED if either test misses the n floor or the benchmark
    rho_T < 0.30. Else CONFIRMED iff Delta_k <= 0.10 and one-sided p_k < 0.05; FALSIFIED iff Delta_k >= 0.25 or
    p_k >= 0.05; MARGINAL otherwise."""
    rk, p, rT = tk.get("rho_w", NAN), tk.get("p_perm", NAN), tT.get("rho_w", NAN)
    if tk.get("below_n_floor", True) or tT.get("below_n_floor", True):
        return "UNDETERMINED"
    if not (_finite(rk) and _finite(p) and _finite(rT)) or rT < BENCH_MIN:
        return "UNDETERMINED"
    delta = rT - rk
    if delta <= GAP_CONF and p < ALPHA:
        return "CONFIRMED"
    if delta >= GAP_FALS or p >= ALPHA:
        return "FALSIFIED"
    return "MARGINAL"


def verdict_overall(v1, v2):
    """Study verdict on the two primaries: FALSIFIED if either is FALSIFIED; else UNDETERMINED if either is; else
    CONFIRMED if both are; else MARGINAL."""
    vs = (v1, v2)
    if "FALSIFIED" in vs:
        return "FALSIFIED"
    if "UNDETERMINED" in vs:
        return "UNDETERMINED"
    if vs == ("CONFIRMED", "CONFIRMED"):
        return "CONFIRMED"
    return "MARGINAL"


def cap_reduced_panel(v, n_models, n_full):
    """Section 7 drop rule (Paper A section 7.3): a two-model panel gives at most MARGINAL; fewer than two models
    cannot rate a unit (at least 2 of the panel's models must name it), so UNDETERMINED (SCORER_NOTES W8)."""
    if n_models >= n_full:
        return v
    if n_models < 2:
        return "UNDETERMINED"
    return "MARGINAL" if v == "CONFIRMED" else v


# ------------------------------------------------------------------ analysis (pure; real, dry run and simulation)
def _panel(name, dropped, *arms):
    out = set()
    for a in arms:
        out |= set(dropped.get(a, ()))
    return [m for m in PANELS[name] if m not in out]


def analyse(arm_ans, paper_a_ans, brands_by_sub, ceps_by_sub, arm_ctl=None, n_perm=A.N_PERM, n_boot=A.N_BOOT,
            with_mc=True, dropped=None):
    """arm_ans: {arm: answer index}; paper_a_ans: Paper A's CEP answer index (N3 models at least).
    dropped: {arm: models below 90% answered in that arm} (section 7 drop rule; None in the simulation).
    With with_mc and arm_ctl, MC_Situation is computed per arm on N3 and an arm Wk that fails it makes H33_Wk
    UNDETERMINED (section 4.3)."""
    dropped = dropped or {}
    doc = {"phase": PHASE_ID, "primary_panel": PRIMARY_PANEL, "panels": PANELS, "tests": {}, "verdicts": {},
           "panels_used": {}}
    cache = {}

    def cs_of(models, arm):
        key = (tuple(models), arm)
        if key not in cache:
            ans = paper_a_ans if arm == "PaperA" else arm_ans[arm]
            cache[key] = cov_maps(ans, brands_by_sub, ceps_by_sub, list(models))
        return cache[key]

    T, V, U = doc["tests"], doc["verdicts"], doc["panels_used"]
    pT = _panel("N3", dropped, "W0")
    U["H33_Retest"] = pT
    T["H33_Retest"] = rho_stat(cs_of(pT, "PaperA")[0], cs_of(pT, "W0")[0], SEEDS["H33_Retest"], "one", n_perm, n_boot)
    V["H33_Retest"] = cap_reduced_panel(verdict_retest(T["H33_Retest"]), len(pT), 3)
    for k in VARIANTS:
        pk = _panel("N3", dropped, "W0", k)
        U[f"H33_{k}"] = pk
        T[f"H33_{k}"] = rho_stat(cs_of(pk, "W0")[0], cs_of(pk, k)[0], SEEDS[f"H33_{k}"], "one", n_perm, n_boot)
        V[f"H33_{k}"] = cap_reduced_panel(verdict_wording(T[f"H33_{k}"], T["H33_Retest"]), len(pk), 3)
        ps = _panel("N3", dropped, k)
        U[f"H33_Sep_{k}"] = ps
        cs_k, pi_k = cs_of(ps, k)
        T[f"H33_Sep_{k}"] = rho_stat(cs_k, pi_k, SEEDS[f"H33_Sep_{k}"], "two", n_perm, n_boot)
        V[f"H33_Sep_{k}"] = cap_reduced_panel(A.verdict_separability(T[f"H33_Sep_{k}"]), len(ps), 3)
        pn = _panel("NF", dropped, "W0", k)
        U[f"H33_NF_{k}"] = pn
        T[f"H33_NF_{k}"] = rho_stat(cs_of(pn, "W0")[0], cs_of(pn, k)[0], SEEDS[f"H33_NF_{k}"], "one", n_perm, n_boot)
        V[f"H33_NF_{k}"] = cap_reduced_panel(verdict_wording(T[f"H33_NF_{k}"], T["H33_Retest"]), len(pn), 3)
    if with_mc and arm_ctl is not None:
        doc["MC_Situation"] = {arm: A.mc_situation(arm_ans[arm], arm_ctl.get(arm, {}), _panel("N3", dropped, arm))
                               for arm in ARMS}
        for k in VARIANTS:
            if not doc["MC_Situation"][k]["passed"]:
                V[f"H33_{k}"] = "UNDETERMINED"
    V["overall"] = verdict_overall(V["H33_W1"], V["H33_W2"])
    doc["rated"] = {f"{pan}/{a}": sum(v is not None for v in cs_of(PANELS[pan], a)[0].values())
                    for pan in PANELS for a in ARMS}
    doc["rated"]["N3/PaperA"] = sum(v is not None for v in cs_of(PANELS["N3"], "PaperA")[0].values())
    doc["_cs"] = cache          # Cov* maps for the unit table and sensitivities (removed before writing)
    return doc


# ------------------------------------------------------------------ sensitivities (section 7; never change a verdict)
COI_UNITS = {"v0.19": ["Denon"], "v0.20": ["Eucerin"], "v0.22": ["Bentley", "BMW", "Chevrolet"],
             "v0.23": ["Jack Daniel's"]}      # S4: Denon and the five Cheil/Iris brands (section 10), by display name


def coi_unit_keys(registry):
    """Unit keys (substrate, registry key) of S4's six brands; raises unless all six are found."""
    keys = []
    for sub, names in COI_UNITS.items():
        inv = {v: k for k, v in registry[sub].items()}
        for n in names:
            if n not in inv:
                raise Refused(f"S4: {n} not in the {sub} registry")
            keys.append((sub, inv[n]))
    return sorted(keys)


def _primary(csA, cs0, cs1, cs2, n_perm, centred=True):
    t = {"H33_Retest": rho_stat(csA, cs0, SEEDS["H33_Retest"], "one", n_perm, 0, centred),
         "H33_W1": rho_stat(cs0, cs1, SEEDS["H33_W1"], "one", n_perm, 0, centred),
         "H33_W2": rho_stat(cs0, cs2, SEEDS["H33_W2"], "one", n_perm, 0, centred)}
    v = {"H33_Retest": verdict_retest(t["H33_Retest"]), "H33_W1": verdict_wording(t["H33_W1"], t["H33_Retest"]),
         "H33_W2": verdict_wording(t["H33_W2"], t["H33_Retest"])}
    v["overall"] = verdict_overall(v["H33_W1"], v["H33_W2"])
    return {"rho": {k: x.get("rho_w") for k, x in t.items()}, "n": {k: x.get("n") for k, x in t.items()},
            "p": {k: x.get("p_perm") for k, x in t.items()}, "verdicts": v}


def sensitivities(arm_ans, paper_a_ans, brands_by_sub, ceps_by_sub, panel, main_verdicts, coi_keys,
                  n_perm=A.N_PERM):
    """S1 to S7 on the primary tests (N3, or the panel the drop rule left); verdicts by the primary rules, reported
    only. A verdict that differs from the main one is listed under 'changed'."""
    def maps(**kw):
        return [cov_maps(paper_a_ans if a == "PaperA" else arm_ans[a], brands_by_sub, ceps_by_sub, panel, **kw)[0]
                for a in ("PaperA", "W0", "W1", "W2")]
    base = maps()
    out = {}
    for f in A.FLOOR_SENS:
        out[f"S1_floor_{f}"] = _primary(*maps(floor=f), n_perm)
    out["S2_equal_weight_null"] = _primary(*maps(null="equal"), n_perm)
    out["S3_uncentred"] = _primary(*base, n_perm, centred=False)
    drop = set(coi_keys)
    out["S4_without_COI_brands"] = _primary(*[{u: v for u, v in m.items() if u not in drop} for m in base], n_perm)
    s5 = {}
    for cat in A.CATS:
        r = _primary(*[{u: v for u, v in m.items() if u[0] != cat} for m in base], n_perm)
        s5[cat] = r["rho"]
    out["S5_leave_one_category_out"] = {
        "per_left_out_category": s5,
        "range": {k: [min(s5[c][k] for c in s5 if _finite(s5[c][k])) if any(_finite(s5[c][k]) for c in s5) else None,
                      max(s5[c][k] for c in s5 if _finite(s5[c][k])) if any(_finite(s5[c][k]) for c in s5) else None]
                  for k in ("H33_Retest", "H33_W1", "H33_W2")}}
    raw = []
    for a, m in zip(("PaperA", "W0", "W1", "W2"), base):
        ans = paper_a_ans if a == "PaperA" else arm_ans[a]
        raw.append({u: A.raw_cov(ans, u[0], u[1], panel, ceps_by_sub[u[0]], k=2) for u, v in m.items()
                    if v is not None})
    out["S6_raw_cov_k2"] = _primary(*raw, n_perm)
    common = set.intersection(*[{u for u, v in m.items() if v is not None} for m in base])
    out["S7_units_rated_in_all_four"] = dict(_primary(*[{u: m[u] for u in common} for m in base], n_perm),
                                             units=len(common))
    changed = []
    for name, r in out.items():
        for k, v in (r.get("verdicts") or {}).items():
            if v != main_verdicts.get(k):
                changed.append({"sensitivity": name, "test": k, "main": main_verdicts.get(k), "here": v})
    out["changed"] = changed
    out["panel"] = panel
    return out


# ------------------------------------------------------------------ Paper A inputs and parity gates
def paper_a_inputs():
    rows, registry = A.read_coded(A_CODED)
    design = A.probe_design(A.load_probes())
    named, keys = collections.defaultdict(set), set()
    for r in rows:
        if design["role"][r["probe_id"]] != "CEP":
            continue
        k = (r["substrate"], r["model"], r["probe_id"], r["run"])
        keys.add(k)
        if r["mentioned"]:
            named[k].add(r["brand"])
    ans = {k: frozenset(named[k]) for k in keys}
    brands = {s: sorted(registry[s]) for s in registry}
    return ans, brands, design


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def parity_w_p0():
    """W-P0: the imported Paper A scorer is the file listed in Paper A's lock manifest."""
    got = sha256_file(A_SCRIPTS / "score_v1_12.py")
    listed = [ln.split()[0] for ln in A_MANIFEST.read_text().splitlines()
              if ln.strip().endswith("osf/methodology/v1_12/scripts/score_v1_12.py")]
    return {"gate": "W-P0", "imported": got, "manifest": listed, "pass": bool(listed) and got == listed[0]}


def parity_w_p1():
    """W-P1: Paper A's Cov* on N3, recomputed through the import, equals Paper A's unit table for every unit."""
    import csv
    ans, brands, design = paper_a_inputs()
    cs, _ = cov_maps(ans, brands, design["ceps"], PANELS["N3"])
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


def parity_w_p2(coded_dir=None):
    """W-P2: the coder is Paper A's pinned copy of v0.42's (blob and SHA-256 checked by Paper A's own verify_coder);
    with coded_dir, the coding record names that coder and the coded registry equals Paper A's."""
    v = A.verify_coder()
    out = {"gate": "W-P2", "coder": v, "pass": bool(v["match"])}
    if coded_dir is not None:
        rec = json.loads((Path(coded_dir) / "coding_record_v1_26.json").read_text(encoding="utf-8"))
        _rows, reg = A.read_coded(coded_dir)
        _a_rows, reg_a = A.read_coded(A_CODED)
        out["coding_record_coder_match"] = bool(rec["paper_a_record"]["coder"]["match"])
        out["registry_equals_paper_a"] = reg == reg_a
        out["pass"] = out["pass"] and out["coding_record_coder_match"] and out["registry_equals_paper_a"]
    return out


def parity_w_p3(raw_records, probes_path=PROBES_PATH):
    """W-P3: every v1.26 record's prompt equals probes_v1_26.jsonl byte for byte for its probe ID, and every record
    names the probe file's SHA-256."""
    sha = sha256_file(probes_path)
    probes = {p["probe_id"]: p for p in load_v126_probes(probes_path)}
    bad_prompt = [r["call_id"] for r in raw_records if r.get("probe_id") not in probes
                  or r.get("prompt") != probes[r["probe_id"]]["prompt"]]
    bad_sha = [r["call_id"] for r in raw_records if r.get("probes_sha256") != sha]
    return {"gate": "W-P3", "probes_sha256": sha, "records": len(raw_records), "prompt_mismatches": bad_prompt[:20],
            "n_prompt_mismatches": len(bad_prompt), "sha_mismatches": len(bad_sha),
            "pass": not bad_prompt and not bad_sha}


# ------------------------------------------------------------------ coding (section 7 step 1)
def load_v126_probes(path=PROBES_PATH):
    return [json.loads(x) for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip()]


def run_code(raw_path=RAW_PATH, coded_dir=CODED_DIR):
    """--code: Paper A's coder through Paper A's own Phase B path, unchanged: Paper A's CLI `score_v1_12.py --code`
    runs in a subprocess (the coder's HOME shim re-executes its entry script). For the real record the pinned coder
    blob must equal the coder at tag v0.42-prereg-r1 first (Paper A section 2.3). No model API is called. Writes
    Paper A's files (v112_mentions.csv, registry_v1_12.json, coding_record_v1_12.json: Paper A's names, kept) and
    coding_record_v1_26.json."""
    raw_path, coded_dir = Path(raw_path), Path(coded_dir)
    if raw_path.resolve() == RAW_PATH.resolve():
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
    (coded_dir / "coding_record_v1_26.json").write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    return rec


# ------------------------------------------------------------------ analysis set and MC checks (sections 4.3, 7)
def build_arms(raw_records, mention_rows, probes):
    """Analysis set, as Paper A's build_analysis: deduplicated calls (Paper A's dedupe_calls), in the design, answered,
    served ID accepted, coded. Answers are keyed by Paper A's CEP probe ID (SCORER_NOTES W1)."""
    pmap = {p["probe_id"]: p for p in probes}
    coded, named = set(), collections.defaultdict(set)
    for r in mention_rows:
        coded.add(r["call_id"])
        if int(r["mentioned"]):
            named[r["call_id"]].add(r["brand"])
    calls = A.dedupe_calls(raw_records)
    out = {"cep": {a: {} for a in ARMS}, "ctl": {a: {} for a in ARMS}, "answered": collections.Counter(),
           "outside_design": [], "served_mismatch": [], "answered_not_coded": [], "design_calls": []}
    for r in calls:
        cid, p = r["call_id"], pmap.get(r.get("probe_id"))
        if (p is None or r.get("model_requested") not in MODELS or r.get("run") not in (1, 2, 3)
                or (r.get("condition") or "S0") != "S0" or p["substrate"] != r.get("substrate")):
            out["outside_design"].append(cid)
            continue
        out["design_calls"].append(r)
        if not A.is_answered(r):
            continue
        if not A.served_ok(r["model_requested"], r.get("served_model")):
            out["served_mismatch"].append({"call_id": cid, "requested": r["model_requested"],
                                           "served": r.get("served_model")})
            continue
        if cid not in coded:
            out["answered_not_coded"].append(cid)
            continue
        arm, m, run, sub = p["arm"], r["model_requested"], int(r["run"]), p["substrate"]
        out["answered"][(m, arm)] += 1
        if p["role"] == "CEP":
            out["cep"][arm][(sub, m, p["paper_a_probe_id"], run)] = frozenset(named[cid])
        else:
            out["ctl"][arm][(sub, m, run)] = frozenset(named[cid])
    return out


def mc_checks(arms, probes):
    """MC_Complete (and the drop rule), MC_Served, MC_Settings, MC_Truncation, MC_ListLength (section 4.3)."""
    per_arm_model = len(probes) // len(ARMS) * 3          # 75 probes x 3 runs = 225
    total = sum(arms["answered"].values())
    share = {f"{m}/{a}": arms["answered"][(m, a)] / per_arm_model for m in MODELS for a in ARMS}
    dropped = {a: sorted(m for m in MODELS if arms["answered"][(m, a)] / per_arm_model < MC_MODEL_MIN) for a in ARMS}
    settings = A._acquire().SETTINGS
    dc = arms["design_calls"]
    trunc = {}
    for m in MODELS:
        mine = [r for r in dc if r["model_requested"] == m and A.is_answered(r)]
        k = sum(A._truncated(r) for r in mine)
        trunc[m] = {"answered": len(mine), "at_cap": k, "share": k / len(mine) if mine else NAN,
                    "flagged": bool(mine) and k / len(mine) > MC_TRUNC_FLAG}
    ll = {}
    for a in ARMS:
        sizes = [len(v) for v in arms["cep"][a].values()]
        ll[a] = {"answers": len(sizes), "mean_registry_brands": float(sum(sizes) / len(sizes)) if sizes else NAN,
                 "share_at_most_5": (sum(s <= 5 for s in sizes) / len(sizes)) if sizes else NAN}
    return {"MC_Complete": {"answered": total, "expected": EXPECTED_TOTAL, "share": total / EXPECTED_TOTAL,
                            "passed": total / EXPECTED_TOTAL >= MC_COMPLETE_MIN, "per_model_arm": share,
                            "dropped_per_arm": dropped},
            "MC_Served": {"excluded": len(arms["served_mismatch"]), "examples": arms["served_mismatch"][:10]},
            "MC_Settings": {"design_calls": len(dc), "with_recorded_settings": sum(r.get("settings") == settings
                                                                                  for r in dc),
                            "passed": bool(dc) and all(r.get("settings") == settings for r in dc)},
            "MC_Truncation": trunc, "MC_ListLength": ll,
            "outside_design": len(arms["outside_design"]), "answered_not_coded": len(arms["answered_not_coded"])}


def descriptives(arms, doc, design_calls):
    """Section 7 descriptives (no verdicts): words per answer, rho_k per category, Jaccard between arms against the
    within-arm run-to-run Jaccard. (Per-W occupancy: per_w_occupancy, SCORER_NOTES W11.)"""
    out = {"words_per_answer": {}, "rho_k_per_category": {}, "jaccard": {}}
    for a in ARMS:
        w = [len((r.get("text") or "").split()) for r in design_calls if r.get("probe_id", "").startswith(a + "-")
             and A.is_answered(r)]
        out["words_per_answer"][a] = float(sum(w) / len(w)) if w else NAN
    cache = doc["_cs"]
    n3 = tuple(doc["panels_used"]["H33_W1"])
    for k in VARIANTS:
        key0, keyk = (tuple(doc["panels_used"][f"H33_{k}"]), "W0"), (tuple(doc["panels_used"][f"H33_{k}"]), k)
        if key0 not in cache or keyk not in cache:
            continue
        x0, xk = cache[key0][0], cache[keyk][0]
        per = {}
        for cat in A.CATS:
            keys = sorted(u for u in x0 if u[0] == cat and u in xk and _finite(x0[u]) and _finite(xk[u]))
            per[cat] = {"n": len(keys), "rho_w": float(A.rho_w(np.array([x0[u] for u in keys]),
                                                              np.array([xk[u] for u in keys]),
                                                              np.array([cat] * len(keys))))
                        if len(keys) >= 3 else None}
        out["rho_k_per_category"][k] = per
    w0 = arms["cep"]["W0"]
    within = [A.jaccard(w0[k], w0[(k[0], k[1], k[2], r2)]) for k in w0 for r2 in (1, 2, 3)
              if r2 > k[3] and (k[0], k[1], k[2], r2) in w0]
    within = [v for v in within if v is not None]
    out["jaccard"]["W0_run_to_run"] = float(np.mean(within)) if within else NAN
    for k in VARIANTS:
        between = [A.jaccard(v, arms["cep"][k][key]) for key, v in w0.items() if key in arms["cep"][k]]
        between = [v for v in between if v is not None]
        out["jaccard"][f"W0_vs_{k}_same_run"] = float(np.mean(between)) if between else NAN
    out["panel_for_category_rho"] = list(n3)
    return out


def per_w_occupancy(cep_arms, probes, models=None):
    """Per-W occupancy (section 7 descriptive; added at the lock, SCORER_NOTES W11). Per arm, on the N3 panel, pooled
    over models and runs. A unit occupies cue type W in an arm if at least one answer to a CEP of W (any N3 model, any
    run) names it. Reports, per arm: for each W the answers, the mean registry brands per answer and the units that
    occupy W; and over units named at least once in the arm, the number of W occupied (of 7): mean, median and the
    count of units at each value 1 to 7. Descriptive only; no verdict uses it."""
    models = set(models or PANELS["N3"])
    w_of = {p["paper_a_probe_id"]: p["w"] for p in probes if p["role"] == "CEP"}
    ws = sorted(set(w_of.values()))
    out = {}
    for a in ARMS:
        per_w = {w: {"answers": 0, "brands_named": 0, "units": set()} for w in ws}
        occ = collections.defaultdict(set)
        for (sub, m, pid, _run), named in cep_arms.get(a, {}).items():
            if m not in models or pid not in w_of:
                continue
            w = w_of[pid]
            per_w[w]["answers"] += 1
            per_w[w]["brands_named"] += len(named)
            for b in named:
                per_w[w]["units"].add((sub, b))
                occ[(sub, b)].add(w)
        counts = sorted(len(v) for v in occ.values())
        hist = {str(k): sum(c == k for c in counts) for k in range(1, len(ws) + 1)}
        out[a] = {"per_w": {w: {"answers": d["answers"],
                                "mean_registry_brands": d["brands_named"] / d["answers"] if d["answers"] else NAN,
                                "units_occupying": len(d["units"])} for w, d in per_w.items()},
                  "units_named": len(counts),
                  "mean_w_occupied": float(np.mean(counts)) if counts else NAN,
                  "median_w_occupied": float(np.median(counts)) if counts else NAN,
                  "units_by_w_occupied": hist}
    out["panel"] = sorted(models)
    out["n_w"] = len(ws)
    return out


def _clean(o):
    if isinstance(o, dict):
        return {(k if isinstance(k, str) else "|".join(map(str, k))): _clean(v) for k, v in o.items() if k != "_cs"}
    if isinstance(o, (list, tuple)):
        return [_clean(v) for v in o]
    if isinstance(o, float) and not math.isfinite(o):
        return None
    if isinstance(o, (np.floating,)):
        return _clean(float(o))
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    return o


def score(raw_path, coded_dir, out_dir, n_perm=A.N_PERM, n_boot=A.N_BOOT, probes_path=PROBES_PATH):
    """Section 7 steps 2 to 4 on a coded raw file: parity gates W-P2 and W-P3, the analysis set, MC checks, the drop
    rule, Cov* per arm and panel, the tests and verdicts, sensitivities and descriptives. Writes v126_verdicts.json and
    v126_unit_table.csv in out_dir. Used by --run (real record, after the guards) and --synthetic (tests)."""
    raw_path, coded_dir, out_dir = Path(raw_path), Path(coded_dir), Path(out_dir)
    raw = A.read_jsonl(raw_path)
    rec = json.loads((coded_dir / "coding_record_v1_26.json").read_text(encoding="utf-8"))
    if rec["raw_sha256"] != sha256_file(raw_path):
        raise Refused("the coded files were made from a different raw file (SHA-256 differs): code again first")
    gates = {"W-P2": parity_w_p2(coded_dir), "W-P3": parity_w_p3(raw, probes_path)}
    for g in gates.values():
        if not g["pass"]:
            raise Refused(f"{g['gate']} failed: {json.dumps(_clean(g))[:1500]}")
    probes = load_v126_probes(probes_path)
    rows, registry = A.read_coded(coded_dir)
    pa_ans, brands, design = paper_a_inputs()
    arms = build_arms(raw, rows, probes)
    mc = mc_checks(arms, probes)
    dropped = mc["MC_Complete"]["dropped_per_arm"]
    doc = analyse(arms["cep"], pa_ans, brands, design["ceps"], arm_ctl=arms["ctl"], n_perm=n_perm, n_boot=n_boot,
                  dropped=dropped)
    doc["parity_gates"] = gates
    doc["MC"] = mc
    doc["sensitivities"] = sensitivities(arms["cep"], pa_ans, brands, design["ceps"], doc["panels_used"]["H33_W1"],
                                         {k: doc["verdicts"][k] for k in ("H33_Retest", "H33_W1", "H33_W2",
                                                                          "overall")},
                                         coi_unit_keys(registry), n_perm)
    doc["descriptives"] = descriptives(arms, doc, arms["design_calls"])
    doc["descriptives"]["per_w_occupancy"] = per_w_occupancy(arms["cep"], probes)
    doc["inputs"] = {"raw": str(raw_path), "raw_sha256": sha256_file(raw_path), "raw_lines": len(raw),
                     "coded_record": rec["paper_a_record"].get("mention_rows"), "probes_sha256": sha256_file(probes_path),
                     "n_perm": n_perm, "n_boot": n_boot}
    out_dir.mkdir(parents=True, exist_ok=True)
    units = sorted({u for (_p, _a), (cs, _pi) in doc["_cs"].items() for u in cs})
    cols = [(pan, a) for pan in PANELS for a in ARMS] + [("N3", "PaperA")]
    with open(out_dir / "v126_unit_table.csv", "w", newline="", encoding="utf-8") as f:
        import csv
        w = csv.writer(f)
        w.writerow(["substrate", "brand"] + [f"cov_star_{p}_{a}" for p, a in cols])
        for u in units:
            vals = []
            for p, a in cols:
                v = doc["_cs"].get((tuple(PANELS[p]), a), ({}, {}))[0].get(u)
                vals.append("" if v is None else f"{v:.10g}")
            w.writerow(list(u) + vals)
    (out_dir / "v126_verdicts.json").write_text(json.dumps(_clean(doc), indent=1, ensure_ascii=False) + "\n",
                                                encoding="utf-8")
    return _clean(doc)


# ------------------------------------------------------------------ MC_BrandFree with Paper A's full alias check
def brandfree(out_path):
    """MC_BrandFree (section 4.3): Paper A's brandfree_check (every substrate's certified detector, all registry
    aliases) on the 225 v1.26 probes. Loads the coder in this process (its HOME shim may re-execute this script)."""
    C = A.load_coder()
    probes = load_v126_probes()
    r = A.brandfree_check(probes, C)
    r["probes_sha256"] = sha256_file(PROBES_PATH)        # Paper A's function names its own probe file; replaced
    r["phase"] = PHASE_ID
    r["rule"] = "0 alias matches in all 225 probes; a hit blocks the lock"
    r.pop("registry", None)
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return r


# ------------------------------------------------------------------ real run (refuses before the lock)
def _git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True).stdout.strip()


def exactly_once_guard():
    for p in (SCORED_ONCE_PATH, VERDICTS_PATH):
        if p.exists():
            raise Refused(f"{p.name} exists: v1.26 is scored exactly once (SCORER_NOTES W5); any re-run needs a "
                          "DEVIATIONS entry and a new output name")


def prereg_tag_guard():
    if PREREG_TAG not in _git("ls-remote", "--tags", "origin", PREREG_TAG):
        raise Refused(f"tag {PREREG_TAG} is not on origin: nothing is scored before the lock")


def run_real():
    prereg_tag_guard()
    exactly_once_guard()
    for g in (parity_w_p0(), parity_w_p1()):
        if not g["pass"]:
            raise Refused(f"{g['gate']} failed: {g}")
    if not (CODED_DIR / "coding_record_v1_26.json").exists():
        raise Refused("code the raw file first (--code)")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    SCORED_ONCE_PATH.write_text(json.dumps({"phase": PHASE_ID, "commit": _git("rev-parse", "HEAD"),
                                            "started_utc": datetime.now(timezone.utc).isoformat(),
                                            "raw_sha256": sha256_file(RAW_PATH)}, indent=2) + "\n")
    return score(RAW_PATH, CODED_DIR, OUT_DIR)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parity", action="store_true", help="W-P0 and W-P1 on Paper A's locked data (no new data)")
    ap.add_argument("--code", action="store_true", help="code a raw file with Paper A's coder (section 7 step 1)")
    ap.add_argument("--brandfree", metavar="OUT", help="MC_BrandFree on the 225 probes, written to OUT")
    ap.add_argument("--synthetic", metavar="DIR", help="score DIR/v126_raw.jsonl with DIR/coded into DIR/_score "
                    "(tests; no lock or exactly-once guard; never the real record)")
    ap.add_argument("--run", action="store_true", help="the one real scoring run (refuses before the lock)")
    ap.add_argument("--raw", default=str(RAW_PATH))
    ap.add_argument("--coded", default=str(CODED_DIR))
    ap.add_argument("--draws", type=int, default=None, help="permutation/bootstrap draws (tests only)")
    a = ap.parse_args()
    if a.parity:
        print(json.dumps([parity_w_p0(), {k: v for k, v in parity_w_p1().items() if k != "mismatches"}], indent=1))
    elif a.code:
        rec = run_code(a.raw, a.coded)
        print(f"coded {rec['paper_a_record']['answered_calls_coded']} answered calls, "
              f"{rec['paper_a_record']['mention_rows']} mention rows in {a.coded}")
    elif a.brandfree:
        r = brandfree(a.brandfree)
        print(json.dumps({k: r[k] for k in ("probes", "detector_runs", "hits", "passed")}))
    elif a.synthetic:
        d = Path(a.synthetic)
        if (d / "v126_raw.jsonl").resolve() == RAW_PATH.resolve():
            raise Refused("--synthetic never scores the real record")
        n = a.draws or A.N_PERM
        doc = score(d / "v126_raw.jsonl", d / "coded", d / "_score", n_perm=n, n_boot=n)
        print(json.dumps(doc["verdicts"]))
    elif a.run:
        doc = run_real()
        print(json.dumps(doc["verdicts"]))
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
