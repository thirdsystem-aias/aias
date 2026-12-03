#!/usr/bin/env python3
"""score_v1_28.py -- AIAS(TM) v1.28 scorer, KIT r1 (draft r1, lane C3b, Thu 2026-12-03). NOT LOCKED.

What r1 holds: the v1.28-specific rules as code, each tested on synthetic data only (--dry-run): identity load in exact
rational arithmetic (B1), Presence P_N3 in exact arithmetic, the identity-load reliability label (S3), the drop and
replacement rule (B2), the missing-cell rules of the MC checks (S10), the v1.26-conditional label (S8), the S-COI keys
(S6), and the verdicts through v1.19's locked h35() imported unchanged. What r2 adds (pre-registration section 13):
the loader that builds Paper A's answer index from v1.28's coded answers and calls Paper A's coverage_table /
cov_star_map / mc_situation, with its end-to-end test on synthetic answers. No real v0.44 category row is read here.

--run refuses in r1. --dry-run writes dryrun/dry_run_score_v1_28.json. Nothing here calls a model.
"""
import argparse
import collections
import hashlib
import json
import platform
import sys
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


def p_exact(c_recognized, k, n):
    """Paper A's P_N3 = 100 (C_P/3 + 2 pi_hat)/3 with C_P = models recognizing (0-3) and pi_hat = k/n, exact, one rounding."""
    return float(Fraction(100) * (Fraction(c_recognized, 3) + 2 * Fraction(k, n)) / 3)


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
    final = {k: (apply_cap(v, panel_rec.get("cap")) if k != "robust_cell" else v) for k, v in raw.items()}
    return {"h35": h, "verdicts_before_cap": raw, "verdicts": final, "labels": labels}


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
    rec = {"phase": PHASE_ID, "draft": "r1", "mode": "dry-run, synthetic data only (no v0.44 row, no model call)",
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
    DRY.parent.mkdir(parents=True, exist_ok=True)
    DRY.write_text(json.dumps(rec, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps(rec, indent=1, default=str))
    return rec


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--run", action="store_true")
    ap.add_argument("--n-perm", type=int, default=1000)
    ap.add_argument("--worlds", type=int, default=10)
    a = ap.parse_args()
    if a.run:
        sys.exit("r1 kit: --run is refused (no lock, no tag, no data; the real loader is an r2 step)")
    dry_run(a.n_perm, a.worlds)


if __name__ == "__main__":
    main()
