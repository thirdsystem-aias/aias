#!/usr/bin/env python3
"""
score_v0_47.py -- AIAS(TM) v0.47 (provisional number): t6 wave scorer, DRAFT for pre-registration r2 (NOT LOCKED).
t4 -> t6 three-month stability, the t4/t5/t6 series, the extra-arm descriptives and the Google-slot descriptives
(t6 r2 sections 2 and 5).

Google's slot (r2 section 4.3): gemini-4-argon (t4, t5) is deprecated and requests to it route to gemini-4-carbon
from 2026-12-15, so t6's third N3 model is gemini-4-carbon. Under v0.45 section 4.3 rule 3 the replacement enters no
t4 -> t6 test: v0.42's MODELS (imported unchanged) still name Argon, so every test runs on the models common to the
waves (Claude Fable 5.2 and GPT-6 Astra, "reduced panel"), H_Stab3m_Consistency is UNDETERMINED (phi needs all three
models), and Carbon's answers are described: provider continuity with Argon at t4 and t5, run-pair reliability, and a
labelled provider-slot reading of Presence and Consistency ("model changed"; no verdict).

A fork by import: osf/v45/scripts/score_v0_45.py (t5's locked scorer, and through it v0.42's functions) is imported
UNCHANGED and never edited. What is re-stated here, and why:
  * the hypothesis wrappers (presence, consistency, component legs): v0.45 hard-codes its seeds (450041...) inside
    them; t6 uses 470041... (r1 section 2.1). The bodies are v0.45's line for line with the seed passed in;
    tests/test_score_v0_47.py checks that with v0.45's seeds they return v0.45's output exactly.
  * MC_Gap: t6's ranges (75-110 days from t4, 55-90 days from t5; r1 section 2.8).
  * H_Series_Presence, gate G4 (t5 parity), the extra-arm descriptives and the wave labels: new in t6.
Reused unchanged: Wave, common_models, verdict_* rules and thresholds, h_stab_drift (no seed), presence_P,
mc_probe_parity, t4_parity (G3), descriptives (relabelled t4/t5 -> the waves compared), served_change.

Tests (r1 section 2; thresholds = t5's):
  H_Stab3m_Presence         PRIMARY    rho_pw(pi_t4, pi_t6), N3 S0, 112 brands; seed 470041
  H_Stab3m_Consistency      SECONDARY  rho_pw(phi_t4, phi_t6), seed 470043 (UNDETERMINED n < 40)
  H_Stab3m_Drift            SECONDARY  v0.45's exact split test, t4 vs t6 runs
  H_Stab3m_Search_Presence  SECONDARY  as the primary on S1, seed 470044
  H_Series_Presence         SECONDARY  rho45 (carried from v0.45 when its common panel equals this one, else
                                       recomputed, seed 470047), rho46 (from H_Stab3m_Presence), rho56 (seed 470047);
                                       CONFIRMED all >= 0.70 and all p < 0.05; FALSIFIED any < 0.50; UNDETERMINED
                                       without t5 or with < 2 models common to all three waves. Decay rho45 - rho46,
                                       paired bootstrap (seed 470045), descriptive.
  Component legs            seed 470046, v0.45's rules; Ranking: NOT RETESTED at t6 (S0 answers stored).
Modes: --synthetic T4DIR T6DIR [--t5-dir T5DIR] (output T6DIR/_score) | --run (refuses unless tags v0.47-prereg-r1
and v0.47-acquisition-locked are on origin). [T5-PENDING]: the t5 inputs (carried H_Stab_Presence, unit table for G4)
are supplied by path once v0.45 is scored.
"""
import argparse
import collections
import csv
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
V45_SCRIPTS = HERE.parents[1] / "v45" / "scripts"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(V45_SCRIPTS))
import score_v0_45 as V        # noqa: E402  (t5's locked scorer, unchanged)
import budget_v0_47 as BG      # noqa: E402  (prices GPT-6.2 Astra; v0.45's table would cost it at $0)
import numpy as np             # noqa: E402

S, C, ROOT = V.S, V.C, V.ROOT
NAN = float("nan")
PHASE_ID = "v0.47"
PREREG_TAG = "v0.47-prereg-r1"          # provisional number
ACQ_TAG = "v0.47-acquisition-locked"
MODELS = list(V.MODELS)
EXTRA_ARMS = ["gpt-6.2-astra", "claude-opus-5-5"]
ARM_PARTNER = {"gpt-6.2-astra": "gpt-6-astra", "claude-opus-5-5": "claude-fable-5-2"}   # r1 section 2.9 item 2
ARM_EXPECTED_CALLS = 90                  # Phase B x S0 x 3 runs
SLOT_REPLACEMENT = {"gemini-4-carbon": "gemini-4-argon"}      # r2 section 4.3: t6's Google slot and the model it replaces
REPLACED_BY = {old: new for new, old in SLOT_REPLACEMENT.items()}
T6_N3 = [REPLACED_BY.get(m, m) for m in MODELS]               # t6's own series panel, in v0.42's order
SLOT_EXPECTED_CALLS = 292                # 90 (B S0) + 112 (A S0) + 90 (B S1)
SLOT_LABEL = ("reduced panel: Google's slot changed (gemini-4-argon at t4 and t5, gemini-4-carbon at t6); the replacement "
              "enters no t4 -> t6 test (v0.45 section 4.3 rule 3; r2 section 4.3)")
SEEDS = {"H_Stab3m_Presence": 470041, "H_Stab3m_Consistency": 470043, "H_Stab3m_Search_Presence": 470044,
         "descriptives": 470045, "components": 470046, "H_Series_Presence": 470047}
GAP_DAYS = {"t4": (75, 110), "t5": (55, 90)}


class Halt(RuntimeError):
    pass


# =========================================================================== v0.45 bodies with the seed passed in
def h_presence(wa, wb, cfg, seed, cond="S0", tier="PRIMARY"):
    """= score_v0_45.h_stab_presence with `seed` in place of SEEDS[name]."""
    models = V.common_models(wa, wb, cond)
    out = {"tier": tier, "condition": cond, "seed": seed, "models": models}
    if len(models) < 2:
        return {**out, "verdict": "UNDETERMINED", "reason": "fewer than 2 N3 models retained at both waves (section 5.4)"}
    out["panel"] = "N3" if len(models) == 3 else "reduced panel"
    x, y = S.pi_hat(wa.D, models, cond), S.pi_hat(wb.D, models, cond)
    res = S.presence_test(x, y, seed, cfg)
    out.update(res)
    out["verdict"] = V.verdict_stab(res.get("rho", NAN), res.get("p_perm"))
    per_model = {}
    for m in models:
        keys, a, b, g = S.pair_arrays(S.pi_hat(wa.D, [m], cond), S.pi_hat(wb.D, [m], cond))
        per_model[m] = {"rho": S.rho_pw(a, b, g), "n": len(keys)}
    out["per_model"] = per_model
    return out


def h_consistency(wa, wb, cfg, seed):
    """= score_v0_45.h_stab_consistency with `seed`; partition labels use the two waves' names."""
    models = V.common_models(wa, wb, "S0")
    out = {"tier": "SECONDARY", "condition": "S0", "seed": seed}
    if len(models) < 3:
        return {**out, "verdict": "UNDETERMINED", "reason": "phi needs all three N3 models at both waves (section 5.4)"}
    pa, pb = S.phi_panel(wa.D, models, "S0"), S.phi_panel(wb.D, models, "S0")
    x = {k: v[0] for k, v in pa.items() if v[1] == "defined"}
    y = {k: v[0] for k, v in pb.items() if v[1] == "defined"}
    res = S.presence_test(x, y, seed, cfg)
    out.update(res)
    out["verdict"] = V.verdict_phi(res["n"], res.get("rho", NAN), res.get("p_perm"))
    out["partitions"] = {w.name: dict(collections.Counter(v[1] for v in p.values())) for w, p in ((wa, pa), (wb, pb))}
    cx = {k: (100 * (1 - v[0] / 9) if v[1] == "defined" else (100.0 if v[1] == "saturated" else None)) for k, v in pa.items()}
    cy = {k: (100 * (1 - v[0] / 9) if v[1] == "defined" else (100.0 if v[1] == "saturated" else None)) for k, v in pb.items()}
    keys, a, b, g = S.pair_arrays(cx, cy)
    out["C_star_alongside"] = {"n": len(keys), "rho": S.rho_pw(a, b, g) if len(keys) >= 3 else NAN,
                               "note": "C* = 100(1 - phi/9), saturated = 100; rating floor not applied here (descriptive)"}
    return out


def component_leg(name, fa, fb, gate, cfg, brands, seed, labels=("t4", "t6")):
    """= score_v0_45.component_leg with `seed` and wave labels."""
    if not fa or not fb:
        return {"verdict": "NOT MEASURED", "reason": "no locked score at both waves (section 2.7)"}
    x, y = V.read_component(fa), V.read_component(fb)
    keys = [k for k in brands if x.get(k) is not None and y.get(k) is not None]
    out = {"gate": gate, "inputs_sha256": {w: hashlib.sha256(Path(f).read_bytes()).hexdigest() for w, f in zip(labels, (fa, fb))}}
    xv, yv = np.array([x[k] for k in keys]), np.array([y[k] for k in keys])
    g = np.array([k[0] for k in keys])
    n = len(keys)
    rho = S.rho_pw(xv, yv, g) if n >= 3 else NAN
    p = S.perm_p_within(xv, yv, g, rho, seed, cfg.n_perm) if n >= 3 else NAN
    out.update({"n": n, "rho": rho, "p_perm": p})
    if n >= 3:
        b = S.bootstrap(g, seed, cfg.n_boot, lambda i: {"rho": S.rho_pw(xv[i], yv[i], g[i])})
        out["ci95_rho"] = b["rho"]["ci95"]
    if gate not in ("PASS", "MARGINAL"):
        out["verdict"] = "DESCRIPTIVE"
        out["reason"] = f"{name} gate is {gate}: computed and reported, no verdict (section 2.7)"
    else:
        out["verdict"] = V.verdict_component(n, rho, p)
    return out


# =========================================================================== t6 additions
_WAVE_KEY = re.compile(r"(?<![A-Za-z0-9])t([0-9])(?![0-9])")


def relabel(obj, mapping):
    """Rename wave tokens (t4, t5, ...) in dict KEYS (recursively): v0.45's descriptives call its waves t4 and t5."""
    if isinstance(obj, dict):
        return {(_WAVE_KEY.sub(lambda m: mapping.get("t" + m.group(1), m.group(0)), k) if isinstance(k, str) else k):
                relabel(v, mapping) for k, v in obj.items()}
    if isinstance(obj, list):
        return [relabel(v, mapping) for v in obj]
    return obj


def mc_gap(wa, wb, rng):
    a, b = V._median_time(wa.calls, "S0"), V._median_time(wb.calls, "S0")
    if not a or not b:
        return {"days": None, "pass": False}
    d = (b - a).total_seconds() / 86400
    return {f"{wa.name}_median_utc": a.isoformat(), f"{wb.name}_median_utc": b.isoformat(), "days": d,
            "pass": rng[0] <= d <= rng[1], "rule": f"{rng[0]}-{rng[1]} days, else flagged"}


def common3(ws, cond):
    return [m for m in MODELS if all((m, cond) not in w.excl for w in ws)]


def _pair(wa, wb, models, cond, seed, cfg):
    x, y = S.pi_hat(wa.D, models, cond), S.pi_hat(wb.D, models, cond)
    res = S.presence_test(x, y, seed, cfg)
    return {"rho": res.get("rho", NAN), "p_perm": res.get("p_perm"), "n": res.get("n"), "models": models, "seed": seed}


def verdict_series(pairs):
    rs = [p["rho"] for p in pairs]
    ps = [p["p_perm"] for p in pairs]
    if not all(np.isfinite(r) for r in rs) or any(p is None or not np.isfinite(p) for p in ps):
        return "UNDETERMINED"
    if all(r >= V.STAB_CONF for r in rs) and all(p < V.ALPHA for p in ps):
        return "CONFIRMED"
    if any(r < V.STAB_FALS for r in rs):
        return "FALSIFIED"
    return "PARTIAL"


def h_series(w4, w5, w6, cfg, h46, carried45=None):
    """H_Series_Presence (r1 section 2.6). carried45: v0.45's H_Stab_Presence output ({rho, p_perm, models, ...})."""
    seed = SEEDS["H_Series_Presence"]
    out = {"tier": "SECONDARY", "condition": "S0", "seed": seed}
    if w5 is None:
        return {**out, "verdict": "UNDETERMINED", "reason": "t5 not collected or not scored (section 2.6)"}
    models = common3((w4, w5, w6), "S0")
    out["models"] = models
    if len(models) < 2:
        return {**out, "verdict": "UNDETERMINED", "reason": "fewer than 2 N3 models retained in S0 at all three waves"}
    if carried45 and list(carried45.get("models") or []) == models and carried45.get("rho") is not None:
        r45 = {"rho": float(carried45["rho"]), "p_perm": carried45.get("p_perm"), "n": carried45.get("n"),
               "models": models, "source": "carried from v0.45 H_Stab_Presence (one test, one owner)"}
    else:
        r45 = {**_pair(w4, w5, models, "S0", seed, cfg),
               "source": "recomputed here (v0.45 output not supplied or its common panel differs)"}
    if h46.get("models") == models and "rho" in h46:
        r46 = {"rho": h46["rho"], "p_perm": h46.get("p_perm"), "n": h46.get("n"), "models": models,
               "source": "H_Stab3m_Presence"}
    else:
        r46 = {**_pair(w4, w6, models, "S0", seed, cfg), "source": "recomputed on the three-wave common panel"}
    r56 = {**_pair(w5, w6, models, "S0", seed, cfg), "source": "computed here"}
    out.update({"rho45": r45, "rho46": r46, "rho56": r56, "verdict": verdict_series([r45, r46, r56])})
    p4, p5, p6 = (S.pi_hat(w.D, models, "S0") for w in (w4, w5, w6))
    keys = [k for k in w4.D.brands if all(np.isfinite(p[k]) for p in (p4, p5, p6))]
    x4, x5, x6 = (np.array([p[k] for k in keys]) for p in (p4, p5, p6))
    g = np.array([k[0] for k in keys])
    decay = S.rho_pw(x4, x5, g) - S.rho_pw(x4, x6, g) if len(keys) >= 3 else NAN
    dec = {"value": decay, "n": len(keys), "seed": SEEDS["descriptives"], "note": "descriptive (section 2.6)"}
    if len(keys) >= 3:
        b = S.bootstrap(g, SEEDS["descriptives"], cfg.n_boot,
                        lambda i: {"decay": S.rho_pw(x4[i], x5[i], g[i]) - S.rho_pw(x4[i], x6[i], g[i])})
        dec["ci95"] = b["decay"]["ci95"]
    out["decay_rho45_minus_rho46"] = dec
    return out


def _num_eq(want, got):
    if want in ("", "nan", "NaN", None):
        return got is None or (isinstance(got, float) and not np.isfinite(got))
    return got is not None and np.isfinite(got) and float(want) == got


def t5_parity(w4, w5, unit_table):
    """Gate G4 [T5-PENDING] (r1 section 5.3): pi (common t4/t5 panel, S0 and S1) and phi (N3, S0) recomputed here from
    v0.45's coded t5 tables equal v0.45's scored unit table (v45_unit_table.csv) exactly."""
    if unit_table is None:
        return {"pass": None, "note": "v0.45 unit table not supplied [T5-PENDING]"}
    rows = {(r["substrate"], r["brand"]): r for r in csv.DictReader(open(unit_table, newline="", encoding="utf-8"))}
    bad = []
    for c in ("S0", "S1"):
        pi = S.pi_hat(w5.D, V.common_models(w4, w5, c) or MODELS, c)
        for k in w5.D.brands:
            if not _num_eq(rows.get(k, {}).get(f"pi_t5_{c}", ""), pi[k]):
                bad.append(f"{k} pi_t5_{c}")
    ph = S.phi_panel(w5.D, MODELS, "S0")
    for k in w5.D.brands:
        r = rows.get(k, {})
        if r.get("phi_partition_t5_S0", "") != ph[k][1] or not _num_eq(r.get("phi_t5_S0", ""), ph[k][0]):
            bad.append(f"{k} phi_t5_S0")
    return {"pass": not bad, "mismatches": len(bad), "examples": bad[:10],
            "sha256": hashlib.sha256(Path(unit_table).read_bytes()).hexdigest()}


def extra_arms(raw6, A6, B6, brands, w4, w6, w5=None):
    """Descriptives (r1 section 2.9 item 2; r2 section 4.3): per extra arm AND per slot replacement (Carbon), completeness,
    served IDs, pi_hat (S0, Phase B), run-pair reliability, and provider continuity rho_pw with its partner: an extra arm
    with its N3 partner at t6 (and, for GPT-6.2 Astra, at t4); the replacement with the model it replaces at t4 and t5
    (v0.45 section 4.3 rule 3)."""
    arms = EXTRA_ARMS + list(SLOT_REPLACEMENT)
    calls = [r for r in C.dedupe_calls(raw6) if r.get("model_requested") in arms]
    mism = {r["call_id"] for r in calls if C.is_answered(r) and r.get("served_model")
            and not S.served_ok(r["model_requested"], r["served_model"])}
    Bx = [r for r in B6 if r.get("model") in arms]
    Ax = [r for r in A6 if r.get("model") in arms]
    D = S.Data(brands, Ax, Bx, excluded=mism)
    keys = list(D.brands)
    g = np.array([k[0] for k in keys])
    out = {}
    for arm in arms:
        mine = [r for r in calls if r["model_requested"] == arm]
        answered = sum(1 for r in mine if C.is_answered(r) and r["call_id"] not in mism)
        expected = SLOT_EXPECTED_CALLS if arm in SLOT_REPLACEMENT else ARM_EXPECTED_CALLS
        d = {"calls": len(mine), "answered": answered, "expected": expected,
             "share_of_expected": answered / expected,
             "role": "slot replacement (N3 at t6)" if arm in SLOT_REPLACEMENT else "extra arm",
             "served": sorted({str(r.get("served_model")) for r in mine if C.is_answered(r)}),
             "served_mismatch": sum(1 for r in mine if r["call_id"] in mism)}
        if not answered:
            out[arm] = {**d, "note": "no answered call (dropped or not collected)"}
            continue
        pa = S.pi_hat(D, [arm], "S0")
        Kk, Nn = S.model_arrays(D, arm, "S0", keys)
        r1 = S.rel1_of(Kk, Nn, g)
        d["reliability"] = {"rel1": r1, "rel3": S.rel3_of(r1)}
        partner = SLOT_REPLACEMENT.get(arm) or ARM_PARTNER[arm]
        if arm in SLOT_REPLACEMENT:
            compare = [w for w in (w4, w5) if w is not None]
        else:
            compare = [w6, w4] if arm == "gpt-6.2-astra" else [w6]
        cont = {}
        for w in compare:
            if (partner, "S0") in w.excl:
                cont[f"{partner}@{w.name}"] = {"rho": NAN, "note": "partner excluded in S0 at this wave"}
                continue
            k2, a, b, gg = S.pair_arrays(pa, S.pi_hat(w.D, [partner], "S0"))
            cont[f"{partner}@{w.name}"] = {"rho": S.rho_pw(a, b, gg) if len(k2) >= 3 else NAN, "n": len(k2)}
        d["continuity_rho_pw"] = cont
        out[arm] = d
    return out


def t6_panel_data(raw6, A6, B6, brands):
    """t6's own series panel (T6_N3, Carbon in Google's slot) as a Data object, with the served-ID mismatches excluded.
    Returns (Data, deduplicated calls of the panel)."""
    calls = [r for r in C.dedupe_calls(raw6) if r.get("model_requested") in T6_N3]
    mism = {r["call_id"] for r in calls if C.is_answered(r) and r.get("served_model")
            and not S.served_ok(r["model_requested"], r["served_model"])}
    D6 = S.Data(brands, [r for r in A6 if r.get("model") in T6_N3], [r for r in B6 if r.get("model") in T6_N3], excluded=mism)
    return D6, [r for r in calls if r["call_id"] not in mism]


def slot_models(calls):
    """Models of T6_N3 with at least 90% of v0.42's per-model S0 calls answered (v0.42 section 5.4 drop rule)."""
    return [m for m in T6_N3 if sum(1 for r in calls if r["model_requested"] == m and r["condition"] == "S0"
                                    and C.is_answered(r)) >= 0.9 * S.EXPECTED_PER_MODEL_COND["S0"]]


def slot_reading(raw6, A6, B6, brands, w4, w6, cfg):
    """Descriptive, no verdict (r2 section 2.9 item 4): the three-model reading of Presence and Consistency with Google's
    slot as t6 collected it (gemini-4-carbon at t6, gemini-4-argon at t4), labelled "model changed". Computed with the
    v0.42 functions on the three models of each wave; seed 470045 (descriptives). It never changes a verdict."""
    D6, calls = t6_panel_data(raw6, A6, B6, brands)
    m4 = [m for m in MODELS if (m, "S0") not in w4.excl]
    m6 = slot_models(calls)
    out = {"label": "model changed (Google slot)", "seed": SEEDS["descriptives"], "t4_models": m4, "t6_models": m6,
           "note": "descriptive; enters no verdict (v0.45 section 4.3 rule 3)"}
    if len(m4) < 3 or len(m6) < 3:
        return {**out, "note": out["note"] + "; fewer than three models retained at a wave: not computed"}
    out["presence"] = S.presence_test(S.pi_hat(w4.D, m4, "S0"), S.pi_hat(D6, m6, "S0"), SEEDS["descriptives"], cfg)
    pa, pb = S.phi_panel(w4.D, m4, "S0"), S.phi_panel(D6, m6, "S0")
    x = {k: v[0] for k, v in pa.items() if v[1] == "defined"}
    y = {k: v[0] for k, v in pb.items() if v[1] == "defined"}
    out["consistency"] = S.presence_test(x, y, SEEDS["descriptives"], cfg)
    return out


def mc_complete_t6_panel(raw6):
    """MC_Complete_t6_panel (r2 section 2.8): the share of t6's own series panel (T6_N3, 876 expected calls) answered.
    v0.42's MC_Complete counts v0.42's MODELS (Argon), so on t6 it reads about two thirds by construction; this is the
    reading on t6's panel. Reported with the same 0.98 flag."""
    calls = [r for r in C.dedupe_calls(raw6) if r.get("model_requested") in T6_N3]
    n = sum(1 for r in calls if C.is_answered(r) and S.served_ok(r["model_requested"], r.get("served_model") or r["model_requested"]))
    expected = 3 * (S.EXPECTED_PER_MODEL_COND["S0"] + S.EXPECTED_PER_MODEL_COND["S1"])
    return {"answered": n, "expected": expected, "share": n / expected, "pass": n / expected >= S.COMPLETE_SHARE,
            "panel": T6_N3, "rule": f"share >= {S.COMPLETE_SHARE}, flag only"}


def availability_check(record):
    """MC_Available / MC_Judge (r1 section 2.8) from the availability record written on 2027-02-11."""
    if not record:
        return {"pass": None, "note": "availability record not supplied"}
    models = record.get("models") or {}
    need = T6_N3 + EXTRA_ARMS
    missing = [m for m in need if not (models.get(m) or {}).get("available")]
    judge = (models.get("claude-sonnet-5-5") or {}).get("available")
    return {"pass": not [m for m in T6_N3 if m in missing], "not_available": missing,
            "extra_arms_dropped": [m for m in EXTRA_ARMS if m in missing], "MC_Judge_active": judge}


# =========================================================================== orchestration
def score(t4, t6, cfg, t5=None, extras=None, enforce=True):
    """t4, t6, t5: (raw, A, B); t5 may be None. extras: t4_brand_table (G3), t5_unit_table (G4), carried45 (v0.45's
    H_Stab_Presence dict), components {name: (f4, f6, gate)}, v23_t4_successor, availability."""
    extras = extras or {}
    brands = V.brands_list()
    w4, w6 = V.Wave(*t4, brands, "t4"), V.Wave(*t6, brands, "t6")
    w5 = V.Wave(*t5, brands, "t5") if t5 is not None else None
    parity = V.mc_probe_parity(w6)
    if enforce and not parity["pass"]:
        raise Halt(f"t6 prompts differ from t4's: {parity}")
    g3 = V.t4_parity(w4, extras.get("t4_brand_table"))
    if enforce and g3["pass"] is False:
        raise Halt(f"gate G3: t4 values recomputed here differ from v0.42's brand table: {g3}")
    g4 = t5_parity(w4, w5, extras.get("t5_unit_table")) if w5 is not None else {"pass": None, "note": "t5 not supplied"}
    if enforce and g4["pass"] is False:
        raise Halt(f"gate G4: t5 values recomputed here differ from v0.45's unit table: {g4}")
    hyps = {"H_Stab3m_Presence": h_presence(w4, w6, cfg, SEEDS["H_Stab3m_Presence"]),
            "H_Stab3m_Consistency": h_consistency(w4, w6, cfg, SEEDS["H_Stab3m_Consistency"]),
            "H_Stab3m_Drift": V.h_stab_drift(w4, w6),
            "H_Stab3m_Search_Presence": h_presence(w4, w6, cfg, SEEDS["H_Stab3m_Search_Presence"], "S1", "SECONDARY")}
    hyps["H_Series_Presence"] = h_series(w4, w5, w6, cfg, hyps["H_Stab3m_Presence"], extras.get("carried45"))
    slot_changed = any(r.get("model_requested") in SLOT_REPLACEMENT for r in t6[0])
    if slot_changed:
        for h in hyps.values():                    # the label of section 4.3 rule 3, on every verdict the slot touches
            h["slot_label"] = SLOT_LABEL
    parts = {"Presence": {"verdict_from": "H_Stab3m_Presence"}, "Consistency": {"verdict_from": "H_Stab3m_Consistency"},
             "Ranking": {"verdict": "NOT RETESTED", "reason": "v1.14's H3 used t5; t6 stores the S0 category answers (section 2.7)"}}
    for name in ("Grounding", "Coverage", "Sentiment"):
        f4, f6, gate = (extras.get("components") or {}).get(name, (None, None, None))
        parts[name] = component_leg(name, f4, f6, gate, cfg, brands, SEEDS["components"])
    ms = V.common_models(w4, w6, "S0")
    v23 = extras.get("v23_t4_successor")
    P4, P6 = V.presence_P(w4, ms, v23), V.presence_P(w6, ms)
    keys, a, b, g = S.pair_arrays({k: (NAN if v is None else v) for k, v in P4.items()},
                                  {k: (NAN if v is None else v) for k, v in P6.items()})
    hyps["H_Stab3m_Presence"]["P_alongside"] = {
        "n": len(keys), "rho": S.rho_pw(a, b, g) if len(keys) >= 3 else NAN,
        "v23_t4_codes": "successor judge (held constant)" if v23 is not None else "v0.42 Sonnet 4.5 codes (mixed judges; flagged)"}
    mcs = dict(w6.mcs)
    mcs.update({"MC_Probe_Parity": parity, "G3_t4_parity": g3, "G4_t5_parity": g4,
                "MC_Gap": {"from_t4": mc_gap(w4, w6, GAP_DAYS["t4"]),
                           "from_t5": mc_gap(w5, w6, GAP_DAYS["t5"]) if w5 is not None else {"days": None, "pass": None}},
                "MC_Available": availability_check(extras.get("availability")),
                "MC_Complete_t6_panel": mc_complete_t6_panel(t6[0]),
                "MC_Served_change": {"t4_t6": relabel(V.served_change(w4, w6), {"t5": "t6"}),
                                     "t5_t6": relabel(V.served_change(w5, w6), {"t4": "t5", "t5": "t6"}) if w5 is not None else None},
                "MC_Budget": {"t6_calls_usd": round(sum(BG.record_cost(r) for r in w6.raw), 4),
                              "judge_reserve_usd": BG.JUDGE_RESERVE_USD, "cap_usd": BG.BUDGET_CAP_USD}})
    d46 = V.descriptives(w4, w6)
    desc = {"t4_t6": relabel(d46, {"t5": "t6"})}
    if w5 is not None:
        desc["t5_t6"] = relabel(V.descriptives(w5, w6), {"t4": "t5", "t5": "t6"})
    desc["cost_usd_recorded_t6_all_arms"] = round(sum(BG.record_cost(r) for r in t6[0]), 4)
    desc["extra_arms"] = extra_arms(t6[0], t6[1], t6[2], brands, w4, w6, w5)
    desc["slot_reading"] = slot_reading(t6[0], t6[1], t6[2], brands, w4, w6, cfg) if slot_changed else {
        "note": "Google's slot is unchanged at t6 (the series panel's own model); no slot reading"}
    desc["disattenuated_rho_S0"] = relabel(V.disattenuated(hyps["H_Stab3m_Presence"], d46), {"t5": "t6"})
    out = {"phase": PHASE_ID, "status": "DRAFT scorer (r2); not locked",
           "prereg": "osf/t6_draft/prereg/PRE_REGISTRATION_t6_r2.md", "prereg_tag": PREREG_TAG,
           "seeds": SEEDS, "draws": {"permutation": cfg.n_perm, "bootstrap": cfg.n_boot},
           "models_excluded": {w.name: sorted(f"{m}|{c}" for m, c in w.excl) for w in (w4, w5, w6) if w is not None},
           "manipulation_checks_t6": mcs, "verdicts": hyps, "parts": parts, "descriptives": desc}
    rows = []
    waves = [w for w in (w4, w5, w6) if w is not None]
    pis = {f"pi_{w.name}_{c}": S.pi_hat(w.D, V.common_models(w4, w6, c) or MODELS, c) for w in waves for c in ("S0", "S1")}
    phis = {f"phi_{w.name}_S0": S.phi_panel(w.D, MODELS, "S0") for w in waves}
    slot_cols = {}
    if slot_changed:                      # t6's own panel (Carbon in Google's slot): per-unit values for dependents
        D6, calls6 = t6_panel_data(t6[0], t6[1], t6[2], brands)
        m6 = slot_models(calls6)
        if len(m6) == 3:
            slot_cols = {"pi_t6_slotpanel_S0": S.pi_hat(D6, m6, "S0"), "pi_t6_slotpanel_S1": S.pi_hat(D6, m6, "S1"),
                         "phi_t6_slotpanel_S0": S.phi_panel(D6, m6, "S0")}
    for k in brands:
        r = {"substrate": k[0], "brand": k[1], **{n: v[k] for n, v in pis.items()}}
        for n, v in phis.items():
            r[n], r[n.replace("phi_", "phi_partition_")] = v[k][0], v[k][1]
        r["P_t4_S0"], r["P_t6_S0"] = P4.get(k), P6.get(k)
        for n, v in slot_cols.items():
            if n.startswith("phi_"):
                r[n], r[n.replace("phi_", "phi_partition_")] = v[k][0], v[k][1]
            else:
                r[n] = v[k]
        rows.append(r)
    return out, rows


def write_outputs(out, rows, dest):
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    S.write_outputs(out, rows, dest / "v47_verdicts.json", dest / "v47_unit_table.csv")


def main():
    ap = argparse.ArgumentParser(description="AIAS v0.47 (provisional) t6 scorer, DRAFT")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--synthetic", nargs=2, metavar=("T4DIR", "T6DIR"))
    g.add_argument("--run", action="store_true")
    ap.add_argument("--t5-dir", help="t5_raw.jsonl + coded/ (synthetic, or v0.45's locked outputs) [T5-PENDING]")
    ap.add_argument("--t5-unit-table", help="v0.45's v45_unit_table.csv (gate G4) [T5-PENDING]")
    ap.add_argument("--t5-verdicts", help="v0.45's v45_verdicts.json (carried rho45) [T5-PENDING]")
    ap.add_argument("--t4-dir")
    ap.add_argument("--t6-dir", help="--run: t6_raw.jsonl + coded/")
    ap.add_argument("--t4-brand-table")
    ap.add_argument("--availability")
    ap.add_argument("--draws", type=int, default=None, help="tests only")
    a = ap.parse_args()
    cfg = S.Cfg(*(a.draws,) * 2) if a.draws else S.Cfg()
    extras = {"t5_unit_table": a.t5_unit_table, "t4_brand_table": a.t4_brand_table}
    if a.t5_verdicts:
        extras["carried45"] = json.load(open(a.t5_verdicts, encoding="utf-8"))["verdicts"]["H_Stab_Presence"]
    if a.availability:
        extras["availability"] = json.load(open(a.availability, encoding="utf-8"))
    t5 = V.load_dir(a.t5_dir, "t5_raw.jsonl") if a.t5_dir else None
    if a.run:
        if a.draws:
            ap.error("--draws is for tests only")
        r = subprocess.run(["git", "-C", str(ROOT), "ls-remote", "--tags", "origin", PREREG_TAG, ACQ_TAG],
                           capture_output=True, text=True, timeout=60)
        if f"refs/tags/{PREREG_TAG}" not in r.stdout or f"refs/tags/{ACQ_TAG}" not in r.stdout:
            print(f"[v47] REFUSED: {PREREG_TAG} and {ACQ_TAG} must be on origin", file=sys.stderr)
            return 3
        if not (a.t4_dir and a.t6_dir and a.t4_brand_table):
            ap.error("--run needs --t4-dir, --t6-dir and --t4-brand-table")
        dest = ROOT / "osf/v47"
        if (dest / "v47_verdicts.json").exists():
            print("[v47] REFUSED: scored once already (osf/v47/v47_verdicts.json exists)", file=sys.stderr)
            return 3
        d4, d6 = Path(a.t4_dir), Path(a.t6_dir)
    else:
        d4, d6 = Path(a.synthetic[0]).resolve(), Path(a.synthetic[1]).resolve()
        dest = d6 / "_score"
    try:
        out, rows = score(V.load_dir(d4, "t4_raw.jsonl"), V.load_dir(d6, "t6_raw.jsonl"), cfg, t5=t5, extras=extras)
    except Halt as e:
        print(f"[v47] HALT: {e}", file=sys.stderr)
        return 4
    write_outputs(out, rows, dest)
    for k, v in out["verdicts"].items():
        print(f"  {k}: {v['verdict']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
