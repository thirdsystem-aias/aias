#!/usr/bin/env python3
"""
score_v0_47.py -- AIAS(TM) v0.47 (provisional number): t6 wave scorer, DRAFT for pre-registration r4 (NOT LOCKED).
t4 -> t6 three-month stability, the t4/t5/t6 series, the extra-arm descriptives and the Google-slot descriptives
(t6 r4 sections 2 and 5).

Google's slot (r3 sections 2.1 and 4.3, decision of 2026-12-12): gemini-4-argon (t4, t5) is deprecated and requests
to it route to gemini-4-carbon from 2026-12-15, so t6's third N3 model is gemini-4-carbon. r3 reads the PROVIDER SLOT
as the model of the test (the rule of study v1.34's D3 and v1.22's HB45): Google's slot is compared across waves
(Argon at t4 and t5, Carbon at t6) and every verdict that includes it carries the label "model changed (Google slot)".
Implementation: `slot_view` relabels t6's Carbon records to the slot's model ID (gemini-4-argon, v0.42's MODELS) after
checking that the served ID is Carbon's own (a served ID that is not Carbon's keeps its own value, so v0.42's served-ID
rule excludes it as a mismatch); the original IDs stay in `slot_actual_*` fields and in the descriptives. Google's
search-on (S1) calls are not made at t6 (budget decision R2-D), so (gemini-4-argon, S1) is short at t6 and v0.42's 90%
drop rule retains Claude Fable 5.2 and GPT-6 Astra for every S1 test (label "reduced panel"). Presence S0, Consistency
and the series run on the three slots. A sensitivity without the slot (two models) is descriptive. The Grounding leg is
not computed here: v1.22's HB45_t4t6 is the same test and its verdict is carried (v0.45 section 2.6 precedent), labelled
with the panel it was computed on, from v1.22's `v122_stage2.json` only, with its SHA-256 stored.
r4 additions: the brand table (`v47_brand_table.csv`, the file v1.13 reads), S-COI (the six disclosed-relationship units
left out, descriptive), the series sensitivity on the two unchanged models, the legacy t1-t3 descriptive, `--j1`,
`--component`, and the availability record is REQUIRED by --run.

A fork by import: osf/v45/scripts/score_v0_45.py (t5's locked scorer, and through it v0.42's functions) is imported
UNCHANGED and never edited. What is re-stated here, and why:
  * the hypothesis wrappers (presence, consistency, component legs): v0.45 hard-codes its seeds (450041...) inside
    them; t6 uses 470041... (r1 section 2.1). The bodies are v0.45's line for line with the seed passed in;
    tests/test_score_v0_47.py checks that with v0.45's seeds they return v0.45's output exactly.
  * MC_Gap: t6's ranges (75-110 days from t4, 55-90 days from t5; r1 section 2.8).
  * H_Series_Presence, gate G4 (t5 parity), the extra-arm descriptives, the slot view and the wave labels: new in t6.
Reused unchanged: Wave, common_models, verdict_* rules and thresholds, h_stab_drift (no seed), presence_P,
mc_probe_parity, t4_parity (G3), descriptives (relabelled t4/t5 -> the waves compared), served_change.

Tests (r1 section 2; thresholds = t5's):
  H_Stab3m_Presence         PRIMARY    rho_pw(pi_t4, pi_t6), N3 slots, S0, 112 brands; seed 470041
  H_Stab3m_Consistency      SECONDARY  rho_pw(phi_t4, phi_t6), seed 470043 (UNDETERMINED n < 40)
  H_Stab3m_Drift            SECONDARY  v0.45's exact split test, t4 vs t6 runs
  H_Stab3m_Search_Presence  SECONDARY  as the primary on S1 (Fable and GPT-6 Astra only), seed 470044
  H_Series_Presence         SECONDARY  rho45 (carried from v0.45 when its common panel equals this one, else
                                       recomputed, seed 470047), rho46 (from H_Stab3m_Presence), rho56 (seed 470047);
                                       CONFIRMED all >= 0.70 and all p < 0.05; FALSIFIED any < 0.50; UNDETERMINED
                                       without t5 or with < 2 models common to all three waves. Decay rho45 - rho46,
                                       paired bootstrap (seed 470045), descriptive.
  Component legs            seed 470046 (Coverage, Sentiment: NOT MEASURED without locked scores); Grounding: PENDING at
                            t6's single run, carried afterwards from v1.22 Stage 2 HB45_t4t6 by lock/carry_grounding_v0_47.py (the only route); Ranking: NOT RETESTED at t6.
Modes: --synthetic T4DIR T6DIR [--t5-dir T5DIR] (output T6DIR/_score) | --run (refuses unless the lock tag
and v0.47-acquisition-locked are on origin). The t5 inputs (carried H_Stab_Presence, unit table for G4)
are supplied by path; --run requires all of them, the J1 record included.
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
import budget_v0_47 as BG      # noqa: E402  (prices GPT-6.3 Astra; v0.45's table would cost it at $0)
import numpy as np             # noqa: E402
import acquire_v0_47 as AQ     # noqa: E402  (the one place the lock tag is written)

S, C, ROOT = V.S, V.C, V.ROOT
NAN = float("nan")
PHASE_ID = "v0.47"
PREREG_TAG = AQ.PREREG_TAG                # the lock tag, as acquire_v0_47.py names it (one constant)
PREREG_TEXT = "osf/v47/prereg/PRE_REGISTRATION_v0_47.md"
ACQ_TAG = "v0.47-acquisition-locked"
MODELS = list(V.MODELS)
EXTRA_ARMS = ["gpt-6.3-astra", "claude-opus-5-5"]
ARM_PARTNER = {"gpt-6.3-astra": "gpt-6-astra", "claude-opus-5-5": "claude-fable-5-2"}   # section 2.9 item 2
ARM_EXPECTED_CALLS = 90                  # Phase B x S0 x 3 runs
SLOT_REPLACEMENT = {"gemini-4-carbon": "gemini-4-argon"}      # r3 section 4.3: t6's Google slot and the model it replaces
REPLACED_BY = {old: new for new, old in SLOT_REPLACEMENT.items()}
T6_N3 = [REPLACED_BY.get(m, m) for m in MODELS]               # t6's own series panel, in v0.42's order (Carbon in the slot)
SLOT_ID = "gemini-4-argon"                                    # the slot's model ID in v0.42's MODELS
SLOT_EXPECTED_CALLS = 202                # 90 (B S0) + 112 (A S0); Google's S1 calls are not made (R2-D)
T6_EXPECTED_CALLS = 3 * 202 + 2 * 90     # 786: three slots in S0, two models in S1
SLOT_LABEL = ("model changed (Google slot): gemini-4-argon at t4 and t5, gemini-4-carbon at t6; the slot is compared "
              "across waves as the provider slot (study v1.34 D3; sections 2.1 and 4.3)")
COI_BRANDS = ("chevrolet", "bmw", "bentley", "jack daniel", "eucerin", "denon")   # S-COI: disclosed relationships (section 8)
COI_KEYS = {("v0.23", "S03")}          # Jack Daniel's is registry unit S03 (v0.23); its probes name it in the prompt text
PRIMARY_V122 = "v122_stage2.json"       # the only file accepted as the carried Grounding verdict
SEEDS = {"H_Stab3m_Presence": 470041, "H_Stab3m_Consistency": 470043, "H_Stab3m_Search_Presence": 470044,
         "descriptives": 470045, "components": 470046, "H_Series_Presence": 470047}
GAP_DAYS = {"t4": (75, 110), "t5": (55, 90)}
PING_COST_USD = 0.000984                 # the three S0 pings of the GPT-6.3 Astra interface check (section 4.5), reported in MC_Budget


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


def served_with_slot(w4, w6, raw6):
    """v0.45's served_change for t4 -> t6, with Google's slot read from t6's ORIGINAL records (the slot view shows the slot
    ID): the slot's t6 served IDs are Carbon's, so its flag is changed by construction (the model changed)."""
    out = V.served_change(w4, w6)
    if SLOT_ID in out:
        s6 = slot_served_ids(raw6)
        out[SLOT_ID] = {**out[SLOT_ID], "t5": s6, "flag_changed": True, "model_changed": SLOT_LABEL}
    return out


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
    """Gate G4 (r1 section 5.3): pi (common t4/t5 panel, S0 and S1) and phi (N3, S0) recomputed here from
    v0.45's coded t5 tables equal v0.45's scored unit table (v45_unit_table.csv) exactly."""
    if unit_table is None:
        return {"pass": None, "note": "v0.45 unit table not supplied"}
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
    with its N3 partner at t6 (and, for GPT-6.3 Astra, with GPT-6 Astra at t4); the replacement with the model it replaces at t4 and t5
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
            compare = [w6, w4] if arm == "gpt-6.3-astra" else [w6]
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


def slot_view(t6):
    """t6 = (raw, A, B). Returns the same triple with Gemini 4 Carbon's records relabelled to the slot's model ID
    (gemini-4-argon, v0.42's MODELS), so v0.42's functions read the three slots. The served ID becomes the slot ID only
    if it is Carbon's own (served_ok); any other served ID is kept and v0.42's served-ID rule excludes the call. The
    original IDs are kept in slot_actual_model and slot_actual_served."""
    car, slot = next(iter(SLOT_REPLACEMENT)), SLOT_ID

    def fix(r, raw):
        if r.get("model_requested") != car and r.get("model") != car:
            return r
        o = dict(r)
        o["slot_actual_model"] = car
        for k in ("model", "model_requested"):
            if o.get(k) == car:
                o[k] = slot
        if raw:
            o["slot_actual_served"] = r.get("served_model")
            if r.get("served_model") and S.served_ok(car, r["served_model"]):
                o["served_model"] = slot
        return o
    return ([fix(r, True) for r in t6[0]], [fix(r, False) for r in t6[1]], [fix(r, False) for r in t6[2]])


def slot_served_ids(raw6):
    """Served IDs of Google's slot at t6, from the original records (the view above hides them)."""
    car = next(iter(SLOT_REPLACEMENT))
    return sorted({str(r.get("served_model")) for r in C.dedupe_calls(raw6)
                   if r.get("model_requested") == car and C.is_answered(r)})


def slot_reading(w4, w6, cfg):
    """Descriptive, no verdict (r3 section 2.9 item 4): sensitivity without Google's slot. Presence (S0) on the two
    models that did not change (Claude Fable 5.2 and GPT-6 Astra) at t4 and t6, seed 470045; Consistency needs all three
    models and is not recomputed. Carbon's continuity with Argon is in extra_arms."""
    ms = [m for m in V.common_models(w4, w6, "S0") if m != SLOT_ID]
    out = {"label": "sensitivity: Google's slot left out (the two models that did not change)", "seed": SEEDS["descriptives"],
           "models": ms, "note": "descriptive; enters no verdict"}
    if len(ms) < 2:
        return {**out, "note": out["note"] + "; fewer than two models retained: not computed"}
    out["presence"] = S.presence_test(S.pi_hat(w4.D, ms, "S0"), S.pi_hat(w6.D, ms, "S0"), SEEDS["descriptives"], cfg)
    return out


def mc_complete_t6_panel(raw6):
    """MC_Complete_t6_panel (r3 section 2.8): the share of t6's own series panel (T6_N3) answered; 786 calls are expected
    (Carbon S0 only: Google's search-on calls are not made, R2-D).
    v0.42's MC_Complete counts v0.42's MODELS (Argon), so on t6 it reads about two thirds by construction; this is the
    reading on t6's panel. Reported with the same 0.98 flag."""
    calls = [r for r in C.dedupe_calls(raw6) if r.get("model_requested") in T6_N3]
    n = sum(1 for r in calls if C.is_answered(r) and S.served_ok(r["model_requested"], r.get("served_model") or r["model_requested"]))
    expected = T6_EXPECTED_CALLS
    return {"answered": n, "expected": expected, "share": n / expected, "pass": n / expected >= S.COMPLETE_SHARE,
            "panel": T6_N3, "rule": f"share >= {S.COMPLETE_SHARE}, flag only"}


def _find_key(o, key):
    if isinstance(o, dict):
        if key in o:
            return o[key]
        for v in o.values():
            r = _find_key(v, key)
            if r is not None:
                return r
    elif isinstance(o, list):
        for v in o:
            r = _find_key(v, key)
            if r is not None:
                return r
    return None


def grounding_carried(path, commit=None):
    """Grounding leg (section 2.7): study v1.22's HB45_t4t6 is the same test (t4 -> t6, G*), and t6 carries v1.22's
    verdict (v0.45 section 2.6 sets the same rule). Only v1.22's `v122_stage2.json` is accepted (any other file name
    is refused); its SHA-256 and the commit it was read at are stored. When the carried object's t6 panel holds two
    models the carried verdict is labelled "reduced panel at t6" (r4, S2). The scorer itself always calls this without a
    file, so it writes PENDING (r5): lock/carry_grounding_v0_47.py is the only route to a carried record, and it
    uses this function for the label only, after its own tag, commit and byte checks."""
    if not path:
        return {"verdict": "PENDING", "reason": "carried from study v1.22 Stage 2 (HB45_t4t6) after t6's single scoring run: "
                "Stage 2 needs t6's scored outputs, so the verdict cannot exist when t6 scores; t6 computes no Grounding test",
                "owner": "study v1.22 Stage 2, HB45_t4t6 (seed 122452)"}
    if Path(path).name != PRIMARY_V122:
        raise Halt(f"the carried Grounding verdict must be v1.22's {PRIMARY_V122}, not {Path(path).name}")
    raw = Path(path).read_bytes()
    obj = json.loads(raw.decode("utf-8"))
    panel = _find_key(obj, "t6_panel")
    out = {"verdict": "CARRIED", "owner": "study v1.22 Stage 2, HB45_t4t6 (seed 122452)", "carried": obj,
           "inputs_sha256": hashlib.sha256(raw).hexdigest(), "read_at_commit": commit,
           "rule": "one test, one owner (v0.45 section 2.6 precedent; section 2.7); no t6 seed is used"}
    if isinstance(panel, list) and len(panel) == 2:
        out["panel_label"] = ("reduced panel at t6: G*_t6 on Claude Fable 5.2 and GPT-6 Astra, G*_t4 on three models; "
                              "a like-for-like two-model retest is requested of study v1.34")
    elif isinstance(panel, list):
        out["panel_label"] = f"t6 panel of the carried test: {panel}"
    return out


def availability_check(record):
    """MC_Available / MC_Judge (r1 section 2.8) from the availability record written on 2027-02-11; r3 adds the check that
    study v1.34's pre-registration tag and whether it is on origin are RECORDED (v1.34 decision D4; record only, r4 decision D1)."""
    if not record:
        return {"pass": None, "note": "availability record not supplied"}
    models = record.get("models") or {}
    need = T6_N3 + EXTRA_ARMS
    missing = [m for m in need if not (models.get(m) or {}).get("available")]
    judge = (models.get("claude-sonnet-5-5") or {}).get("available")
    dep = record.get("v1_34_prereg") or {}
    return {"pass": not [m for m in T6_N3 if m in missing], "not_available": missing,
            "v1_34_prereg": {"tag": dep.get("tag"), "on_origin": dep.get("on_origin"),
                             "note": "record only (D1): t6 collected on schedule whatever this field says"},
            "v1_34_tag_on_origin": bool(dep.get("tag") and dep.get("on_origin") is True),
            "extra_arms_dropped": [m for m in EXTRA_ARMS if m in missing], "MC_Judge_active": judge}


def coi_units(brands):
    """The units whose brand has a disclosed relationship (section 8): Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin, Denon."""
    return [k for k in brands if k in COI_KEYS or any(s in k[1].lower() for s in COI_BRANDS)]


def _drop(d, units):
    return {k: v for k, v in d.items() if k not in set(units)}


def s_coi(w4, w5, w6, cfg, brands):
    """S-COI (descriptive, section 2.9 item 5): every Presence result also without the disclosed-relationship units
    (112 - 6 = 106). Same models, seeds and tests as the primary results; no verdict; the primary result stays primary."""
    drop = coi_units(brands)
    out = {"label": "sensitivity S-COI: units with a disclosed relationship left out (section 8); descriptive, no verdict",
           "units_left_out": [list(k) for k in drop], "n_units": len(brands) - len(drop)}
    for name, cond in (("H_Stab3m_Presence", "S0"), ("H_Stab3m_Search_Presence", "S1")):
        ms = V.common_models(w4, w6, cond)
        if len(ms) < 2:
            out[name] = {"note": "fewer than two models retained"}
            continue
        x, y = _drop(S.pi_hat(w4.D, ms, cond), drop), _drop(S.pi_hat(w6.D, ms, cond), drop)
        r = S.presence_test(x, y, SEEDS[name], cfg)
        out[name] = {"models": ms, "seed": SEEDS[name], **{k: r.get(k) for k in ("n", "rho", "p_perm", "ci95_rho") if k in r}}
    if w5 is not None:
        ms = common3((w4, w5, w6), "S0")
        if len(ms) >= 2:
            ps = [_drop(S.pi_hat(w.D, ms, "S0"), drop) for w in (w4, w5, w6)]
            seed = SEEDS["H_Series_Presence"]
            out["H_Series_Presence"] = {"models": ms, "seed": seed,
                                        "rho45": S.presence_test(ps[0], ps[1], seed, cfg).get("rho"),
                                        "rho46": S.presence_test(ps[0], ps[2], seed, cfg).get("rho"),
                                        "rho56": S.presence_test(ps[1], ps[2], seed, cfg).get("rho")}
    return out


def series_sensitivity(w4, w5, w6, cfg):
    """Section 2.9 item 4 (S3): the series on the two models that did not change (Claude Fable 5.2, GPT-6 Astra): rho45,
    rho46, rho56 and the decay (seed 470045), and rho45 in S1 on the same two models. Descriptive."""
    ms = [m for m in common3((w4, w5, w6), "S0") if m != SLOT_ID] if w5 is not None else []
    out = {"label": "sensitivity: Google's slot left out (the two models that did not change); descriptive, no verdict",
           "seed": SEEDS["descriptives"], "models": ms}
    if w5 is None or len(ms) < 2:
        return {**out, "note": "t5 not supplied or fewer than two models: not computed"}
    ps = [S.pi_hat(w.D, ms, "S0") for w in (w4, w5, w6)]
    sd = SEEDS["descriptives"]
    r = {n: S.presence_test(a, b, sd, cfg).get("rho") for n, a, b in
         (("rho45", ps[0], ps[1]), ("rho46", ps[0], ps[2]), ("rho56", ps[1], ps[2]))}
    out["S0"] = {**r, "decay_rho45_minus_rho46": r["rho45"] - r["rho46"]}
    s1 = [m for m in ms if (m, "S1") not in w4.excl and (m, "S1") not in w5.excl]
    if len(s1) >= 2:
        out["S1"] = {"models": s1, "rho45": S.presence_test(S.pi_hat(w4.D, s1, "S1"), S.pi_hat(w5.D, s1, "S1"), sd, cfg).get("rho")}
    return out


def legacy_descriptive(w4, w6, models=None, table=None):
    """Section 2.9 item 3: rho_pw of pi (S0) at t6 with the legacy panel's pi at t1, t2 and t3 (osf/v41/v41_three_wave_table.csv),
    beside the t3 -> t4 generation contrast. Different models: descriptive only."""
    table = Path(table or ROOT / "osf/v41/v41_three_wave_table.csv")
    leg = {}
    for r in csv.DictReader(open(table, newline="", encoding="utf-8")):
        leg.setdefault(r["wave"], {})[(r["substrate"], r["brand"])] = float(r["pi_hat"]) if r["pi_hat"] not in ("", "nan") else NAN
    ms = models or V.common_models(w4, w6, "S0")
    p6, p4 = S.pi_hat(w6.D, ms, "S0"), S.pi_hat(w4.D, ms, "S0")
    out = {"label": "legacy waves t1-t3 (different models; descriptive only)", "models_t6": ms}
    for w in ("t1", "t2", "t3"):
        if w not in leg:
            out[f"t6_vs_{w}"] = {"note": "wave not in the table"}
            continue
        keys, a, b, g = S.pair_arrays(p6, leg[w])
        out[f"t6_vs_{w}"] = {"n": len(keys), "rho_pw": S.rho_pw(a, b, g) if len(keys) >= 3 else NAN}
    if "t3" in leg:
        keys, a, b, g = S.pair_arrays(leg["t3"], p4)
        out["t3_vs_t4_generation_contrast"] = {"n": len(keys), "rho_pw": S.rho_pw(a, b, g) if len(keys) >= 3 else NAN}
    return out


def brand_rows_t6(w6, t3):
    """The brand table (B8): v0.42's brand_rows on the slot view of t6, so v1.13's N3 comparator inputs
    (pi_N3_<c>, phi_N3_<c>, phi_partition_N3_<c>) read t6 as they read t4. Google's slot has no S1 calls, so the S1 N3
    columns are computed on the two models that were asked (Fable and GPT-6 Astra); the S0 columns hold all three."""
    rows = S.brand_rows(w6.D, t3, w6.excl)
    s1 = [m for m in S.PANELS["N3"] if m != SLOT_ID]
    p, ph = S.pi_hat(w6.D, s1, "S1"), S.phi_panel(w6.D, s1, "S1")
    for r in rows:
        k = (r["substrate"], r["brand"])
        r["pi_N3_S1"], r["phi_N3_S1"], r["phi_partition_N3_S1"] = p[k], ph[k][0], ph[k][1]
    return rows


def load_dir_hashed(d, raw_name, label, sink):
    """V.load_dir, and the SHA-256 of every file it reads (the raw file and each coded table that exists) into `sink`
    under "<label>/<relative path>" (section 5.2)."""
    out = V.load_dir(d, raw_name)
    d = Path(d)
    files = [d / raw_name] + [d / "coded" / f"{raw}_phase_{ph}.csv" for raw in C.SUB_MAP for ph in ("a", "b")]
    for f in files:
        if f.exists():
            sink[f"{label}/{f.relative_to(d).as_posix()}"] = hashlib.sha256(f.read_bytes()).hexdigest()
    return out


def file_at_tag_equal(path, tag, rel):
    """True if the file on disk equals `rel` at git tag `tag` (read-only)."""
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{tag}:{rel}"], capture_output=True)
    return r.returncode == 0 and r.stdout == Path(path).read_bytes()


# =========================================================================== orchestration
def score(t4, t6, cfg, t5=None, extras=None, enforce=True, brand=False, require_availability=False):
    """t4, t6, t5: (raw, A, B); t5 may be None. extras: t4_brand_table (G3), t5_unit_table (G4), carried45 (v0.45's
    H_Stab_Presence dict), components {name: (f4, f6, gate)}, v23_t4_successor, availability."""
    extras = extras or {}
    brands = V.brands_list()
    if require_availability:
        av = availability_check(extras.get("availability"))
        if av.get("pass") is not True:
            raise Halt(f"the availability record is required and must show every N3 model available: {av}")
    w4, w6 = V.Wave(*t4, brands, "t4"), V.Wave(*slot_view(t6), brands, "t6")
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
        for name, h in hyps.items():               # "model changed (Google slot)" on every verdict the slot is part of (N11)
            ms = h.get("models") or V.common_models(w4, w6, h.get("condition", "S0"))
            if SLOT_ID in ms:
                h["slot_label"] = SLOT_LABEL
    parts = {"Presence": {"verdict_from": "H_Stab3m_Presence"}, "Consistency": {"verdict_from": "H_Stab3m_Consistency"},
             "Ranking": {"verdict": "NOT RETESTED", "reason": "v1.14's H3 used t5; t6 stores the S0 category answers (section 2.7)"}}
    parts["Grounding"] = grounding_carried(None)            # always PENDING here; the carry script is the only route (section 2.7)
    for name in ("Coverage", "Sentiment"):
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
                           "from_t5": mc_gap(w5, w6, GAP_DAYS["t5"]) if w5 is not None else {"days": None, "pass": None},
                           # study v1.34's request: the median S1 (search-on) call time of each wave (t6: Fable and GPT-6 Astra)
                           "S1_median_call_time_utc": {w.name: (lambda t: t.isoformat() if t else None)(V._median_time(w.calls, "S1"))
                                                       for w in (w4, w5, w6) if w is not None}},
                "MC_Available": availability_check(extras.get("availability")),
                "MC_Complete_t6_panel": mc_complete_t6_panel(t6[0]),
                "MC_Served_change": {"t4_t6": relabel(served_with_slot(w4, w6, t6[0]), {"t5": "t6"}),
                                     "t5_t6": relabel(served_with_slot(w5, w6, t6[0]), {"t4": "t5", "t5": "t6"}) if w5 is not None else None},
                "MC_Budget": {"t6_calls_usd": round(sum(BG.record_cost(r) for r in t6[0]), 4),
                              "judge_reserve_usd": BG.JUDGE_RESERVE_USD, "cap_usd": BG.BUDGET_CAP_USD,
                              "interface_ping_usd": PING_COST_USD,
                              "interface_ping_note": "GPT-6.3 Astra interface ping of 2026-12-12 (record gpt63_interface_ping_v0_47.json), paid before the lock; not part of t6_calls_usd"}})
    d46 = V.descriptives(w4, w6)
    desc = {"t4_t6": relabel(d46, {"t5": "t6"})}
    if w5 is not None:
        desc["t5_t6"] = relabel(V.descriptives(w5, w6), {"t4": "t5", "t5": "t6"})
    desc["cost_usd_recorded_t6_all_arms"] = round(sum(BG.record_cost(r) for r in t6[0]), 4)
    desc["extra_arms"] = extra_arms(t6[0], t6[1], t6[2], brands, w4, w6, w5)
    desc["slot_reading"] = slot_reading(w4, w6, cfg) if slot_changed else {
        "note": "Google's slot is unchanged at t6 (the series panel's own model); no slot reading"}
    desc["S_COI"] = s_coi(w4, w5, w6, cfg, brands)
    desc["series_sensitivity"] = series_sensitivity(w4, w5, w6, cfg)
    desc["legacy_t1_t3"] = legacy_descriptive(w4, w6)
    desc["disattenuated_rho_S0"] = relabel(V.disattenuated(hyps["H_Stab3m_Presence"], d46), {"t5": "t6"})
    out = {"phase": PHASE_ID, "status": "DRAFT scorer (r4); not locked",
           "prereg": PREREG_TEXT, "prereg_tag": PREREG_TAG, "inputs_sha256": extras.get("inputs_sha256") or {},
           "seeds": SEEDS, "draws": {"permutation": cfg.n_perm, "bootstrap": cfg.n_boot},
           "models_excluded": {w.name: sorted(f"{m}|{c}" for m, c in w.excl) for w in (w4, w5, w6) if w is not None},
           "manipulation_checks_t6": mcs, "verdicts": hyps, "parts": parts, "descriptives": desc}
    rows = []
    waves = [w for w in (w4, w5, w6) if w is not None]
    pis = {f"pi_{w.name}_{c}": S.pi_hat(w.D, V.common_models(w4, w6, c) or MODELS, c) for w in waves for c in ("S0", "S1")}
    phis = {f"phi_{w.name}_S0": S.phi_panel(w.D, MODELS, "S0") for w in waves}
    for k in brands:
        r = {"substrate": k[0], "brand": k[1], **{n: v[k] for n, v in pis.items()}}
        for n, v in phis.items():
            r[n], r[n.replace("phi_", "phi_partition_")] = v[k][0], v[k][1]
        r["P_t4_S0"], r["P_t6_S0"] = P4.get(k), P6.get(k)
        rows.append(r)
    if brand:
        return out, rows, brand_rows_t6(w6, extras.get("t3_table") or S.load_t3_table())
    return out, rows


def write_outputs(out, rows, dest, brand_rows=None):
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    S.write_outputs(out, rows, dest / "v47_verdicts.json", dest / "v47_unit_table.csv")
    if brand_rows is not None:
        tmp = dest / "_unused_verdicts.json"
        S.write_outputs({}, brand_rows, tmp, dest / "v47_brand_table.csv")
        tmp.unlink()


def main():
    ap = argparse.ArgumentParser(description="AIAS v0.47 (provisional) t6 scorer, DRAFT")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--synthetic", nargs=2, metavar=("T4DIR", "T6DIR"))
    g.add_argument("--run", action="store_true")
    ap.add_argument("--t5-dir", help="t5_raw.jsonl + coded/ (synthetic, or v0.45's locked outputs); REQUIRED by --run")
    ap.add_argument("--t5-unit-table", help="v0.45's v45_unit_table.csv (gate G4); REQUIRED by --run")
    ap.add_argument("--t5-verdicts", help="v0.45's v45_verdicts.json (carried rho45); REQUIRED by --run")
    ap.add_argument("--t4-dir")
    ap.add_argument("--t6-dir", help="--run: t6_raw.jsonl + coded/")
    ap.add_argument("--t4-brand-table")
    ap.add_argument("--availability", help="the availability record; REQUIRED by --run (section 5.2)")
    ap.add_argument("--j1", help="the J1 record of the successor v0.23 judge (judge_parity_J1_v0_45.json): its t4 codes keep the judge constant; REQUIRED by --run, which refuses a record whose verdict.pass is not true")
    ap.add_argument("--component", action="append", default=[], metavar="NAME=T4CSV,T6CSV,GATE",
                    help="Coverage or Sentiment component files and gate; without one the leg is NOT MEASURED")
    ap.add_argument("--draws", type=int, default=None, help="tests only")
    a = ap.parse_args()
    cfg = S.Cfg(*(a.draws,) * 2) if a.draws else S.Cfg()
    if a.run:
        need = {"--t4-dir": a.t4_dir, "--t6-dir": a.t6_dir, "--t4-brand-table": a.t4_brand_table, "--availability": a.availability,
                "--j1": a.j1, "--t5-dir": a.t5_dir, "--t5-unit-table": a.t5_unit_table, "--t5-verdicts": a.t5_verdicts}
        missing = [k for k, v in need.items() if not v]
        if missing:
            ap.error("--run needs " + ", ".join(need) + " (missing: " + ", ".join(missing) + ")")
        try:
            j1_pass = bool(json.load(open(a.j1, encoding="utf-8")).get("verdict", {}).get("pass"))
        except (OSError, ValueError) as e:
            print(f"[v47] REFUSED: the J1 record cannot be read ({e})", file=sys.stderr)
            return 3
        if not j1_pass:
            print("[v47] REFUSED: the J1 record does not show verdict.pass true; t4's v0.23 codes would come from two judges",
                  file=sys.stderr)
            return 3
    extras = {"t5_unit_table": a.t5_unit_table, "t4_brand_table": a.t4_brand_table, "inputs_sha256": {}}
    sha = lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest()
    if a.t5_verdicts:
        extras["carried45"] = json.load(open(a.t5_verdicts, encoding="utf-8"))["verdicts"]["H_Stab_Presence"]
        extras["inputs_sha256"]["v45_verdicts"] = sha(a.t5_verdicts)
    if a.t5_unit_table:
        extras["inputs_sha256"]["v45_unit_table"] = sha(a.t5_unit_table)
    if a.availability:
        extras["availability"] = json.load(open(a.availability, encoding="utf-8"))
        extras["inputs_sha256"]["availability"] = sha(a.availability)
    j1_ok = None
    if a.j1:
        j1 = json.load(open(a.j1, encoding="utf-8"))
        j1_ok = bool(j1.get("verdict", {}).get("pass"))
        extras["v23_t4_successor"] = j1.get("t4_codes") if j1_ok else None
        extras["inputs_sha256"]["j1"] = sha(a.j1)
    comps = {}
    for spec in a.component:
        name, rest = spec.split("=", 1)
        f4, f6, gate = rest.split(",")
        comps[name] = (f4, f6, gate)
    extras["components"] = comps
    t5 = load_dir_hashed(a.t5_dir, "t5_raw.jsonl", "t5", extras["inputs_sha256"]) if a.t5_dir else None
    if a.t4_brand_table:
        extras["inputs_sha256"]["t4_brand_table"] = sha(a.t4_brand_table)
    if a.run:
        if a.draws:
            ap.error("--draws is for tests only")
        r = subprocess.run(["git", "-C", str(ROOT), "ls-remote", "--tags", "origin", PREREG_TAG, ACQ_TAG],
                           capture_output=True, text=True, timeout=60)
        if f"refs/tags/{PREREG_TAG}" not in r.stdout or f"refs/tags/{ACQ_TAG}" not in r.stdout:
            print(f"[v47] REFUSED: {PREREG_TAG} and {ACQ_TAG} must be on origin", file=sys.stderr)
            return 3
        if a.t5_verdicts and not file_at_tag_equal(a.t5_verdicts, "v0.45-scoring-locked", "osf/v45/v45_verdicts.json"):
            print("[v47] REFUSED: --t5-verdicts is not v45_verdicts.json at v0.45-scoring-locked", file=sys.stderr)
            return 3
        dest = ROOT / "osf/v47"
        if (dest / "v47_verdicts.json").exists():
            print("[v47] REFUSED: scored once already (osf/v47/v47_verdicts.json exists)", file=sys.stderr)
            return 3
        d4, d6 = Path(a.t4_dir), Path(a.t6_dir)
    else:
        d4, d6 = Path(a.synthetic[0]).resolve(), Path(a.synthetic[1]).resolve()
        dest = d6 / "_score"
    try:
        out, rows, brand_rows = score(load_dir_hashed(d4, "t4_raw.jsonl", "t4", extras["inputs_sha256"]),
                                      load_dir_hashed(d6, "t6_raw.jsonl", "t6", extras["inputs_sha256"]), cfg, t5=t5,
                                      extras=extras, brand=True, require_availability=a.run)
    except Halt as e:
        print(f"[v47] HALT: {e}", file=sys.stderr)
        return 4
    write_outputs(out, rows, dest, brand_rows)
    for k, v in out["verdicts"].items():
        print(f"  {k}: {v['verdict']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
