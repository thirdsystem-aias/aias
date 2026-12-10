#!/usr/bin/env python3
"""
score_v0_64.py -- AIAS(TM) v0.64 "Muse Spark" scorer (r2). Runs ONCE; refuses if its output exists.

Part 1 (sections 2.2-2.4): Muse's recall Presence against the v0.45 N3 panel at t5 (S0), by v0.42's scorer functions
unchanged (Data, pi_hat, rho_pw, presence_test, rel1_of ...); known-but-not-named; concentration.
Part 2 (sections 2.5-2.6): v0.46's tests with one chooser, through score_core_v0_64.py (generated from v0.46's scorer).
Gates (section 5.3): G1 probe parity, G2 code parity (g2_parity_v0_64.py), G3 R* orientation. A failed gate HALTs.
The panel's frozen values are read from git objects (tag v0.45-scoring-locked; commit 33e3fbb0), never the working tree.

Modes
  --run                         the lock tag (config PREREG_TAG) and v0.64-acquisition-locked must be on origin and the lock
                                manifest must verify; reads osf/v64/data; writes osf/v64/v64_verdicts.json (once).
  --rehearse --data-dir D --out-dir O
                                offline rehearsal on a fake collection; O must lie outside osf/v64; same gates.
  --draws S                     rehearsal only: scale the 10,000 permutation/bootstrap draws.
"""
import argparse
import collections
import hashlib
import json
import math
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "v45/scripts"))
import score_v0_45 as S45            # noqa: E402  (imports v0.42's coder first; may re-exec under a HOME shim)
import numpy as np                   # noqa: E402
import config_v0_64 as CFG           # noqa: E402
import score_core_v0_64 as CORE      # noqa: E402

S, C = S45.S, S45.C
REPO = HERE.parents[2]
V64 = HERE.parent
PREREG_TAG, ACQ_TAG = CFG.PREREG_TAG, "v0.64-acquisition-locked"
REF45, REF46 = "v0.45-scoring-locked", "33e3fbb0"
NAN = float("nan")
RUNS = (1, 2, 3)
# Section 5.5 (S-COI) and section 11 item 5: Part 1 leaves out the five units with Cheil Worldwide or Iris agency work
# (Chevrolet, BMW, Bentley in v0.22; Jack Daniel's, which is unit S03 of the v0.23 registry; Eucerin in v0.20) and Denon.
PART1_SCOI_DROP = {("v0.22", "Chevrolet"), ("v0.22", "BMW"), ("v0.22", "Bentley"), ("v0.23", "S03"), ("v0.20", "Eucerin"),
                   ("v0.19", "Denon")}


class Halt(RuntimeError):
    pass


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ------------------------------------------------------------------------------------------------ frozen inputs
def archive(ref, paths, dest):
    p = subprocess.run(["git", "-C", str(REPO), "archive", ref, *paths], capture_output=True, timeout=300)
    if p.returncode:
        raise Halt(f"git archive {ref}: {p.stderr.decode()[:300]}")
    subprocess.run(["tar", "-x", "-C", str(dest)], input=p.stdout, check=True, timeout=300)


def load_panel(tmp):
    """The panel's t5 waves: S-Q (primary here; osf/v45/sensitivity/out/coded_t5 at tag v0.45-scored) and the locked primary
    tables (S-Q0 comparator; osf/v45/data/coded at v0.45-scoring-locked), both over the same raw file."""
    archive(REF45, ["osf/v45/data/t5_raw.jsonl", "osf/v45/data/coded"], tmp)
    archive("v0.45-scored", ["osf/v45/sensitivity/out/coded_t5"], tmp)
    archive(REF46, ["osf/v46/data/coded/v46_predictors.csv", "osf/v46/data/v46_results.json"], tmp)
    d = Path(tmp) / "osf/v45/data"
    raw = C.read_raw(d / "t5_raw.jsonl")
    brands = S45.brands_list()
    waves = []
    for sub in (Path(tmp) / "osf/v45/sensitivity/out/coded_t5", d / "coded"):
        A, B = C.read_tables(sub)
        w = S45.Wave(raw, A, B, brands, "t5")
        if w.excl:
            raise Halt(f"panel t5 has excluded model x condition cells: {sorted(w.excl)}")
        waves.append(w)
    sq_files = {f.name: sha256_file(f) for f in sorted((Path(tmp) / "osf/v45/sensitivity/out/coded_t5").glob("*.csv"))}
    return waves[0], waves[1], {"t5_raw_sha256": sha256_file(d / "t5_raw.jsonl"), "panel_S_Q_tables_sha256": sq_files,
                                "v46_predictors_sha256": sha256_file(Path(tmp) / "osf/v46/data/coded/v46_predictors.csv"),
                                "v46_results_sha256": sha256_file(Path(tmp) / "osf/v46/data/v46_results.json")}


# ------------------------------------------------------------------------------------------------ Muse wave
class MuseWave:
    def __init__(self, raw, coded_dir, brands):
        part1 = [r for r in raw if r.get("part") == "predictor"]
        self.calls = C.dedupe_calls(part1)
        self.excl = {r["call_id"] for r in self.calls
                     if C.is_answered(r) and r.get("served_model") and not S.served_ok(r["model_requested"], r["served_model"])}
        A, B = C.read_tables(Path(coded_dir))
        models = sorted({r["model"] for r in B})
        if len(models) != 1:
            raise Halt(f"coded Part 1 tables name {len(models)} models, expected 1: {models}")
        self.model = models[0]
        self.D = S.Data(brands, A, B, excluded=self.excl)
        self.A = [r for r in A if r["call_id"] not in self.excl]
        self.B = [r for r in B if r["call_id"] not in self.excl]
        self.answered_B = sum(1 for r in self.calls if C.is_answered(r) and r["phase"] == "B" and r["call_id"] not in self.excl)
        self.answered_A = sum(1 for r in self.calls if C.is_answered(r) and r["phase"] == "A" and r["call_id"] not in self.excl)


# ------------------------------------------------------------------------------------------------ gates
def gate_g1(raw, data_dir, probes=None):
    """G1: the probe file hashes to its recorded SHA-256; its first 142 lines are v0.45's file line by line (source SHA-256
    asserted); every sent prompt equals the probe row's prompt."""
    import probe_rows_v0_64 as PR1
    probes = Path(probes) if probes else REPO / "osf/v64/prereg" / CFG.PROBES_NAME
    want = (probes.with_suffix(".sha256")).read_text().split()[0]
    body = probes.read_bytes()
    got = hashlib.sha256(body).hexdigest()
    lines = [l for l in body.split(b"\n") if l.strip()]
    src_path = REPO / "osf/v45/prereg/probes_v0_45.jsonl"
    sha45 = sha256_file(src_path)
    src_lines = [l for l in src_path.read_bytes().split(b"\n") if l.strip()]
    identical = lines[:142] == src_lines and len(src_lines) == 142
    rows = PR1.expand_part1([json.loads(l) for l in lines[:142]]) + [json.loads(l) for l in lines[142:]]
    index = {(d["substrate"], d["phase"], d["probe_id"], str(d.get("run"))): d for d in rows}
    sent = [r for r in raw if r.get("status") == "ok"]
    bad = [r["call_id"] for r in sent
           if (index.get((r["substrate"], r["phase"], r["probe_id"], str(r.get("run")))) or {}).get("prompt") != r["prompt"]]
    ok = got == want and identical and not bad and sha45 == CFG.PROBES_V45_SHA256 and len(rows) == CFG.EXPECTED_TOTAL
    return {"probe_file_sha256": got, "recorded": want, "v45_probe_sha256": sha45, "first_142_lines_equal_v45": identical,
            "prompts_checked": len(sent), "prompt_mismatches": bad[:10], "pass": bool(ok)}


def gate_g2(tmpdir):
    out = Path(tmpdir) / "g2.json"
    p = subprocess.run([sys.executable, str(HERE / "g2_parity_v0_64.py"), "--out", str(out)],
                       capture_output=True, text=True, timeout=1800, cwd=str(HERE))
    if not out.exists():
        return {"pass": False, "error": (p.stderr or p.stdout)[-400:]}
    rec = json.load(open(out, encoding="utf-8"))
    return {"pass": bool(rec["pass"]), "part_a": rec["part_a_v0_45"]["pass"], "part_b": rec["part_b_v0_46"]["pass"],
            "pi_max_abs_diff": rec["part_a_v0_45"]["pi_t5_S0"]["max_abs_diff"],
            "phi_max_abs_diff": rec["part_a_v0_45"]["phi_t5_S0"]["max_abs_diff"],
            "U_pooled": rec["part_b_v0_46"]["locked"]["pooled"]}


def gate_g3(pred):
    first, last = CORE.modal_position([1, 1, 1]), CORE.modal_position([6, 6, 6])
    rated = [v["R_star"] for v in pred.values() if v.get("R_star") is not None]
    ok = first > last and all(x <= -1 for x in rated)
    return {"modal_position_first": first, "modal_position_last": last, "rated_units": len(rated),
            "all_R_star_le_minus_1": all(x <= -1 for x in rated), "pass": bool(ok)}


# ------------------------------------------------------------------------------------------------ Part 1
def _finite(x):
    return x is not None and bool(np.isfinite(x))


def _restrict(d, drop):
    return {k: v for k, v in d.items() if k not in drop}


def loo_values(w5, cfg, seed, drop=()):
    """LOO_j = rho_pw of model j's pi_hat with the mean pi_hat of the other two (the panel's own agreement)."""
    PAN, out = list(S.MODELS), {}
    for m in PAN:
        others = [o for o in PAN if o != m]
        out[m] = S.presence_test(_restrict(S.pi_hat(w5.D, [m], "S0"), drop), _restrict(S.pi_hat(w5.D, others, "S0"), drop),
                                 seed, cfg, with_p=False).get("rho")
    return out


def level_shift_x_minus_y(res):
    """The text defines the level shift as Delta = mean(x - y). v0.42's presence_test reports mean(y - x) with its bootstrap
    interval, so the value and the interval are both turned round. -> (delta, [lo, hi]) or (None, None)."""
    if "delta" not in res:
        return None, None
    ci = res.get("ci95_delta")
    return -res["delta"], ([-ci[1], -ci[0]] if ci is not None else None)


def order_agreement(mw, w5, cfg, drop=()):
    """Review W36 item 3. CONFIRMED if rho >= 0.70, p < 0.05 AND rho >= min_j LOO_j - 0.05; FALSIFIED if rho < 0.50;
    MARGINAL otherwise; UNDETERMINED as drafted and if rho_pw is undefined. Bootstrap = 95% percentile."""
    M, PAN = mw.model, list(S.MODELS)
    seed = CFG.SEEDS_PART1["H_Muse_Order_Agreement"]
    x, y = _restrict(S.pi_hat(mw.D, [M], "S0"), drop), _restrict(S.pi_hat(w5.D, PAN, "S0"), drop)
    res = S.presence_test(x, y, seed, cfg)
    keys = [k for k in mw.D.brands if k not in drop]
    g = np.array([k[0] for k in keys])
    K, Nn = S.model_arrays(mw.D, M, "S0", keys)
    rel1 = S.rel1_of(K, Nn, g)
    loo = loo_values(w5, cfg, seed, drop)
    min_loo = min(v for v in loo.values() if _finite(v)) if any(_finite(v) for v in loo.values()) else float("nan")
    rho, p = res.get("rho", NAN), res.get("p_perm", NAN)
    out = {"seed": seed, "model": M, "panel": PAN, "answered_phase_b": mw.answered_B, "mean_within_run_pair_rho_pw": rel1,
           "bootstrap_interval": "95% percentile", "panel_LOO_rho_pw": loo, "min_LOO": min_loo,
           "confirm_floor_min_LOO_minus_0.05": min_loo - 0.05, **res}
    out.pop("delta", None)
    out.pop("ci95_delta", None)                    # these are y - x; the reported pair is x - y (section 2.2)
    out["delta_x_minus_y"], out["ci95_delta_x_minus_y"] = level_shift_x_minus_y(res)
    if mw.answered_B < CFG.ORDER_MIN_PHASE_B_ANSWERED:
        v, why = "UNDETERMINED", f"fewer than {CFG.ORDER_MIN_PHASE_B_ANSWERED} of 90 Phase B calls answered"
    elif not (rel1 >= CFG.ORDER_MIN_RUN_PAIR_RHO):
        v, why = "UNDETERMINED", "mean within-run pair rho_pw below 0.30 (or undefined)"
    elif not _finite(rho):
        v, why = "UNDETERMINED", "rho_pw is undefined (x constant within every substrate)"
    elif rho >= CFG.ORDER_CONF and p < CFG.ALPHA and rho >= min_loo - 0.05:
        v, why = "CONFIRMED", None
    elif rho < CFG.ORDER_FALS:
        v, why = "FALSIFIED", None
    else:
        v, why = "MARGINAL", None
    out.update(verdict=v, reason=why)
    per_model, pair = {}, {}
    for m in PAN:
        per_model[m] = S.presence_test(x, _restrict(S.pi_hat(w5.D, [m], "S0"), drop), seed, cfg, with_p=False).get("rho")
        others = [o for o in PAN if o != m]
        pair["+".join(others)] = S.presence_test(x, _restrict(S.pi_hat(w5.D, others, "S0"), drop), seed, cfg, with_p=False).get("rho")
    out["rho_pw_with_each_panel_model"], out["rho_pw_with_each_two_model_mean"] = per_model, pair
    Kp = sum(S.model_arrays(w5.D, m, "S0", keys)[0] for m in PAN)
    Np = sum(S.model_arrays(w5.D, m, "S0", keys)[1] for m in PAN)
    r3m, r3p = S.rel3_of(rel1), S.rel3_of(S.rel1_of(Kp, Np, g))
    out["rel3_M"], out["rel3_panel"] = r3m, r3p
    out["disattenuated_rho_star"] = (rho / math.sqrt(r3m * r3p)) if _finite(rho) and r3m > 0 and r3p > 0 else None
    return out


def _knn_arrays(D, model, brands, ambiguous_missing=False, A_rows=None):
    codes = S.recognition_codes(D, model, "S0")
    amb = set()
    if ambiguous_missing and A_rows is not None:
        amb = {(r["substrate"], r["brand"]) for r in A_rows if r["model"] == model and r["condition"] == "S0"
               and str(r.get("label")) == "ambiguous"}
    rec, named = [], []
    for (s, b) in brands:
        c = codes.get((s, b))
        rec.append(-1 if (not c or (s, b) in amb) else int(sum(c) / len(c) > 0.5))
        named.append(int(any(D.kk("S0", model, r, s, b) > 0 for r in RUNS)))
    return np.array(rec), np.array(named)


def _knn(rec, named):
    n = int((rec == 1).sum())
    return float(((rec == 1) & (named == 0)).sum() / n) if n else NAN


def known_not_named(mw, w5, n_boot, drop=()):
    """Review W36 item 4: a pre-registered DESCRIPTIVE (no verdict). Paired bootstrap over brands within substrate (M and the
    panel together, one resample per draw), 90% percentile interval. Ambiguous Phase A answers (the locked parser's label)
    count as not recognised; their number is counted and flagged above 5%; a sensitivity treats them as missing."""
    M, PAN = mw.model, list(S.MODELS)
    seed = CFG.SEEDS_PART1["H_Muse_KnownNotNamed"]
    brands = [k for k in mw.D.brands if k not in drop]

    def arrays(amb_missing):
        arr = {M: _knn_arrays(mw.D, M, brands, amb_missing, mw.A), **{m: _knn_arrays(w5.D, m, brands) for m in PAN}}
        sp_out = bool((arr[M][0][[i for i, k in enumerate(brands) if k[0] == "v0.23"]] == -1).all())
        keep = np.array([not (sp_out and k[0] == "v0.23") for k in brands])
        return {m: (r[keep], n[keep]) for m, (r, n) in arr.items()}, np.array([k[0] for k in brands])[keep], sp_out, keep

    def one(amb_missing):
        arr, sub, sp_out, keep = arrays(amb_missing)
        knn = {m: _knn(*arr[m]) for m in arr}
        d = knn[M] - float(np.mean([knn[m] for m in PAN]))
        rng = np.random.default_rng(seed)
        gidx = [np.flatnonzero(sub == s) for s in sorted(set(sub))]
        ds = []
        for _ in range(n_boot):
            idx = np.concatenate([rng.choice(g, size=len(g), replace=True) for g in gidx])
            v = {m: _knn(arr[m][0][idx], arr[m][1][idx]) for m in arr}
            dd = v[M] - np.mean([v[m] for m in PAN])
            if np.isfinite(dd):
                ds.append(dd)
        ci = [float(x) for x in np.percentile(ds, [5, 95])] if ds else None
        return {"KNN": knn, "d": d, "ci90": ci, "recognised_by_M": int((arr[M][0] == 1).sum()),
                "spirits_left_out": sp_out,
                "per_substrate": {s: {m: _knn(arr[m][0][sub == s], arr[m][1][sub == s]) for m in arr} for s in sorted(set(sub))}}, arr, keep

    prim, arr, keep = one(False)
    if prim["recognised_by_M"] < CFG.KNN_MIN_RECOGNISED:      # section 2.7 item 3: not computed below 30 recognised brands
        return {"descriptive": True, "verdict": "DESCRIPTIVE (no verdict)", "computed": False, "seed": seed,
                "recognised_by_M": prim["recognised_by_M"],
                "reason": f"M recognises {prim['recognised_by_M']} brands, fewer than {CFG.KNN_MIN_RECOGNISED}"}
    sens, _a, _k = one(True)
    n_amb = sum(1 for r in mw.A if r["condition"] == "S0" and str(r.get("label")) == "ambiguous")
    n_a = max(1, sum(1 for r in mw.A if r["condition"] == "S0"))
    kb = [b for b, kp in zip(brands, keep) if kp]
    never = [{"substrate": k[0], "brand": k[1]} for k, r, nm in zip(kb, *arr[M]) if r == 1 and nm == 0]
    return {"descriptive": True, "verdict": "DESCRIPTIVE (no verdict)", "seed": seed, "n_boot": n_boot, "bootstrap": "paired, brands within substrate, 90% percentile",
            **prim, "ambiguous_phase_a_answers": n_amb, "ambiguous_share": n_amb / n_a, "ambiguous_flag_above_5pct": n_amb / n_a > 0.05,
            "sensitivity_ambiguous_as_missing": sens, "recognised_never_named_by_M": never}


def _top3_share(counts_by_brand):
    tot = sum(counts_by_brand)
    return (sum(sorted(counts_by_brand, reverse=True)[:3]) / tot) if tot else NAN


def concentration_of(B_rows, brands_by_sub):
    per = {s: collections.Counter() for s in brands_by_sub}
    for r in B_rows:
        if r["condition"] == "S0" and r["substrate"] in per:
            per[r["substrate"]][r["brand"]] += int(r["mentioned"])
    shares = {s: _top3_share([per[s].get(b, 0) for b in bs]) for s, bs in brands_by_sub.items()}
    hhi = {s: (sum((per[s].get(b, 0) / sum(per[s].values())) ** 2 for b in bs) if sum(per[s].values()) else NAN)
           for s, bs in brands_by_sub.items()}
    fin = [v for v in shares.values() if np.isfinite(v)]
    return (float(np.mean(fin)) if fin else NAN), shares, hhi, {s: int(sum(c.values())) for s, c in per.items()}


def panel_concentration(w5, brands_by_sub):
    """C_m of each panel model (section 2.3): the mean over substrates of the top-3 share of that substrate's brand mentions."""
    panel = {}
    for m in S.MODELS:
        c, sh, hh, mt = concentration_of([r for r in w5.B if r["model"] == m], brands_by_sub)
        panel[m] = {"C": c, "top3_by_substrate": sh, "HHI_mean": float(np.nanmean(list(hh.values()))), "mentions_by_substrate": mt}
    return panel


def brands_by_substrate(D, drop=()):
    out = collections.OrderedDict()
    for s, b in D.brands:
        if (s, b) not in drop:
            out.setdefault(s, []).append(b)
    return out


def concentration(mw, w5, n_boot, drop=()):
    """Review W36 item 5. UNDETERMINED if < 90% of Phase B answered or fewer than 10 registry mentions (brand-answer pairs coded
    mentioned, summed over runs and questions) in any substrate; CONFIRMED if min-0.05 <= C_M <= max+0.05; FALSIFIED if
    C_M < min-0.10 or C_M > max+0.10; MARGINAL otherwise. The panel's min and max are computed and printed."""
    M, PAN = mw.model, list(S.MODELS)
    seed = CFG.SEEDS_PART1["H_Muse_Concentration"]
    brands_by_sub = brands_by_substrate(mw.D, drop)
    cm, shares_m, hhi_m, ment_m = concentration_of(mw.B, brands_by_sub)
    panel = panel_concentration(w5, brands_by_sub)
    calls = collections.defaultdict(lambda: collections.defaultdict(dict))
    for r in mw.B:
        if r["condition"] == "S0" and r["substrate"] in brands_by_sub:
            calls[r["substrate"]][r["call_id"]][r["brand"]] = int(r["mentioned"])
    mats = {s: np.array([[c.get(b, 0) for b in brands_by_sub[s]] for c in calls[s].values()], float)
            for s in brands_by_sub if calls[s]}
    rng = np.random.default_rng(seed)
    draws = []
    for _ in range(n_boot):
        vals = []
        for s, m in mats.items():
            tot = m[rng.integers(0, len(m), len(m))].sum(axis=0)
            vals.append(np.sort(tot)[::-1][:3].sum() / tot.sum() if tot.sum() else NAN)
        v = np.nanmean(vals) if np.isfinite(vals).any() else NAN
        if np.isfinite(v):
            draws.append(v)
    ci = [float(x) for x in np.percentile(draws, [5, 95])] if draws else None
    lo, hi = min(p["C"] for p in panel.values()), max(p["C"] for p in panel.values())
    share_ans = mw.answered_B / 90.0
    few = sorted(s for s, n in ment_m.items() if n < 10)
    if share_ans < CFG.CONC_MIN_ANSWERED_SHARE or few:
        v, why = "UNDETERMINED", ("fewer than 90% of Phase B answered" if share_ans < CFG.CONC_MIN_ANSWERED_SHARE
                                  else f"fewer than 10 registry mentions in {few}")
    elif not _finite(cm):
        v, why = "UNDETERMINED", "C_M undefined"
    elif lo - CFG.CONC_MARGIN_CONF <= cm <= hi + CFG.CONC_MARGIN_CONF:
        v, why = "CONFIRMED", None
    elif cm < lo - CFG.CONC_MARGIN_FALS or cm > hi + CFG.CONC_MARGIN_FALS:
        v, why = "FALSIFIED", None
    else:
        v, why = "MARGINAL", None
    return {"seed": seed, "n_boot": n_boot, "C_M": cm, "top3_by_substrate_M": shares_m, "HHI_mean_M": float(np.nanmean(list(hhi_m.values()))),
            "mentions_by_substrate_M": ment_m, "ci90_C_M": ci, "panel": panel, "panel_min": lo, "panel_max": hi,
            "confirmed_band": [lo - CFG.CONC_MARGIN_CONF, hi + CFG.CONC_MARGIN_CONF],
            "falsified_outside": [lo - CFG.CONC_MARGIN_FALS, hi + CFG.CONC_MARGIN_FALS],
            "answered_share": share_ans, "verdict": v, "reason": why}


def part1(mw, w5, n_boot, cfg, drop=()):
    return {"H_Muse_Order_Agreement": order_agreement(mw, w5, cfg, drop),
            "H_Muse_KnownNotNamed": known_not_named(mw, w5, n_boot, drop),
            "H_Muse_Concentration": concentration(mw, w5, n_boot, drop)}


def replay_check(mw, w5, replay_model):
    """Rehearsal only: Muse's replayed answers are the panel model's own; pi_hat must equal the panel's recorded one exactly."""
    a, b = S.pi_hat(mw.D, [mw.model], "S0"), S.pi_hat(w5.D, [replay_model], "S0")
    diffs = [abs(a[k] - b[k]) for k in b if np.isfinite(a[k]) and np.isfinite(b[k])]
    mism = [k for k in b if not (a[k] == b[k] or (not np.isfinite(a[k]) and not np.isfinite(b[k])))]
    return {"replay_model": replay_model, "n_units": len(b), "n_compared": len(diffs), "max_abs_diff": max(diffs) if diffs else None,
            "exact_matches": len(b) - len(mism), "mismatching_units": [list(k) for k in mism[:20]]}


# ------------------------------------------------------------------------------------------------ Part 2
def part2(coded, pred, model, draws, raw_choice, panel_p_path, with_sens, cascade_reason):
    """v0.46's tests with one chooser (score_core_v0_64). Review W36 items 8, 9: if Phase B (90) or Phase A (112) is below 90%
    answered every Part 2 test is UNDETERMINED; H4 is UNDETERMINED too if the conditional logit did not converge."""
    res = CORE.score(coded, pred, models=[model], draws=draws, with_sens=with_sens, raw=raw_choice if with_sens else None)
    if with_sens and panel_p_path:
        panel_p = CORE.read_predictors(str(panel_p_path))
        cfg = CORE.make_cfg(pred, [model])
        swapped = {u: dict(v, P=(panel_p.get(u) or {}).get("P")) for u, v in pred.items()}
        kw = dict(draws=draws, apply_minimum=False, drops={"LIST": {}, "OPEN": {}})
        res["sensitivities"]["S-PanelP"] = CORE.run_tests(coded, dict(cfg, pred=swapped), **kw)
    h4 = res["tests"].get("H4", {})
    if h4.get("converged") is False and h4.get("verdict") != "UNDETERMINED":
        h4["verdict_before_convergence_rule"], h4["verdict"] = h4.get("verdict"), "UNDETERMINED"
        h4["reason"] = "the conditional logit did not converge (review W36 item 9)"
    if cascade_reason:
        for k, t in res["tests"].items():
            if k == "H5":
                t["label_before_cascade"], t["label"] = t.get("label"), "UNDETERMINED (predictor blocks below 90% answered)"
            else:
                t["verdict_before_cascade"], t["verdict"] = t.get("verdict"), "UNDETERMINED"
            t["reason"] = cascade_reason
    return res


def locked_v46(tmp):
    r = json.load(open(Path(tmp) / "osf/v46/data/v46_results.json", encoding="utf-8"))
    return {"pooled_U": r["tests"]["H1"]["U"],
            "per_chooser_U": {k[len("S-Model-"):]: v["H1"]["U"] for k, v in r["sensitivities"].items() if k.startswith("S-Model-")}}


def mc_truncation(raw):
    """MC_Truncation (review W36 item 10): share of calls per condition ending at the output cap; flag above 5%."""
    by = collections.defaultdict(lambda: [0, 0])
    for r in raw:
        if r.get("status") == "ok":
            by[r["condition"]][0] += 1
            by[r["condition"]][1] += int(r.get("finish_reason") in CFG.LENGTH_STOPS)
    return {c: {"calls": a, "at_cap": b, "share": b / a if a else None, "flag_above_5pct": bool(a and b / a > 0.05)}
            for c, (a, b) in sorted(by.items())}


def curly_counts_raw(raw):
    """Answers (final attempt per call) holding U+2018 or U+2019, per block."""
    final = {}
    for r in raw:
        if r.get("status") == "ok" and (r.get("text") or "").strip():
            final[r["call_id"]] = r
    c = collections.Counter(r.get("block") for r in final.values() if any(ch in r["text"] for ch in "‘’"))
    return {b: c.get(b, 0) for b in CFG.BLOCK_ORDER}


def summary_table(sq, q0):
    rows = []
    for k in ("H_Muse_Order_Agreement", "H_Muse_KnownNotNamed", "H_Muse_Concentration"):
        a, b = sq["part1"][k]["verdict"], q0["part1"][k]["verdict"]
        rows.append({"test": k, "S-Q (primary)": a, "S-Q0 (unmapped vs v0.45 primary tables)": b, "same": a == b})
    for k, t in sq["part2"]["tests"].items():
        a = t.get("verdict", t.get("label"))
        t0 = q0["part2"]["tests"][k]
        b = t0.get("verdict", t0.get("label"))
        rows.append({"test": f"Part2 {k}", "S-Q (primary)": a, "S-Q0 (unmapped vs v0.45 primary tables)": b, "same": a == b})
    return rows


# ------------------------------------------------------------------------------------------------ main
def score(data_dir, out_path, draws, rehearse, replay_model=None):
    data_dir, out_path = Path(data_dir), Path(out_path)
    if out_path.exists():
        raise Halt(f"scored once already: {out_path} exists")
    raw = [json.loads(l) for l in open(data_dir / "v64_raw.jsonl", encoding="utf-8") if l.strip()]
    coded_dir = data_dir / "coded"
    n_perm, n_boot = max(10, int(CFG.N_PERM * draws)), max(10, int(CFG.N_BOOT * draws))
    cfg = S.Cfg(n_perm, n_boot)
    with tempfile.TemporaryDirectory() as tmp:
        w5s, w5p, pin = load_panel(tmp)
        panel_p = Path(tmp) / "osf/v46/data/coded/v46_predictors.csv"
        gates = {"G1": gate_g1(raw, data_dir), "G2": gate_g2(tmp)}
        pred = CORE.read_predictors(str(coded_dir / "v64_predictors.csv"))
        gates["G3"] = gate_g3(pred)
        bad = [k for k, v in gates.items() if not v["pass"]]
        if bad:
            raise Halt(f"gate(s) failed: {bad}: " + json.dumps({k: gates[k] for k in bad})[:800])
        brands = S45.brands_list()
        mw, mw0 = MuseWave(raw, coded_dir, brands), MuseWave(raw, coded_dir / "q0", brands)
        cascade = None
        if mw.answered_B < 81 or mw.answered_A < 101:
            cascade = (f"Muse's Phase B ({mw.answered_B}/90) or Phase A ({mw.answered_A}/112) is below 90% answered: "
                       f"no predictors, every Part 2 test UNDETERMINED (v0.46 section 5.4)")
        choice_raw = [r for r in raw if r.get("part") == "choice"]
        res_sq = {"part1": part1(mw, w5s, n_boot, cfg),
                  "part2": part2(CORE.read_jsonl(str(coded_dir / "v64_choices_coded.jsonl")), pred, mw.model, draws, choice_raw, panel_p, True, cascade)}
        pred0 = CORE.read_predictors(str(coded_dir / "q0" / "v64_predictors.csv"))
        res_q0 = {"part1": part1(mw0, w5p, n_boot, cfg),
                  "part2": part2(CORE.read_jsonl(str(coded_dir / "q0" / "v64_choices_coded.jsonl")), pred0, mw.model, draws, choice_raw, None, False, cascade)}
        scoi = part1(mw, w5s, n_boot, cfg, drop=PART1_SCOI_DROP)
        out = {"phase": CFG.PHASE, "prereg_tag": PREREG_TAG, "model": mw.model, "rehearsal": bool(rehearse), "draws_scale": draws,
               "pins": pin, "gates": gates, "excluded_served_mismatch": sorted(mw.excl),
               "answers_with_U2018_U2019_per_block": curly_counts_raw(raw), "mc_truncation": mc_truncation(raw),
               "S-Q": res_sq, "S-Q0": res_q0, "part1_S-COI": scoi, "summary": summary_table(res_sq, res_q0),
               "v46_locked_for_comparison": locked_v46(tmp)}
        if rehearse and replay_model:
            out["rehearsal_replay_check"] = {"S-Q": replay_check(mw, w5s, replay_model), "S-Q0": replay_check(mw0, w5p, replay_model)}
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    return out


def tags_on_origin():
    r = subprocess.run(["git", "-C", str(REPO), "ls-remote", "--tags", "origin", PREREG_TAG, ACQ_TAG],
                       capture_output=True, text=True, timeout=60)
    return all(f"refs/tags/{t}" in r.stdout for t in (PREREG_TAG, ACQ_TAG))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--run", action="store_true")
    g.add_argument("--rehearse", action="store_true")
    ap.add_argument("--data-dir")
    ap.add_argument("--out-dir")
    ap.add_argument("--draws", type=float, default=1.0)
    ap.add_argument("--replay-model", help="rehearsal: panel model whose answers were replayed (exact-match check)")
    a = ap.parse_args()
    try:
        if a.run:
            if a.draws != 1.0:
                ap.error("--draws is for rehearsal only")
            if not tags_on_origin():
                print(f"[v64] REFUSED: {PREREG_TAG} and {ACQ_TAG} must be on origin", file=sys.stderr)
                return 3
            ok = subprocess.run([sys.executable, str(HERE / "lock_manifest_v0_64.py"), "--check"], capture_output=True).returncode == 0
            if not ok:
                print("[v64] REFUSED: lock manifest does not verify", file=sys.stderr)
                return 3
            out = score(V64 / "data", V64 / "v64_verdicts.json", 1.0, False)
        else:
            if not (a.data_dir and a.out_dir):
                ap.error("--rehearse needs --data-dir and --out-dir")
            if Path(a.out_dir).resolve().is_relative_to(V64.resolve()):
                print("[v64] REFUSED: a rehearsal must write outside osf/v64", file=sys.stderr)
                return 3
            out = score(a.data_dir, Path(a.out_dir) / "v64_verdicts.json", a.draws, True, a.replay_model)
    except Halt as e:
        print(f"[v64] HALT: {e}", file=sys.stderr)
        return 4
    for r in out["summary"]:
        print(f"  {r['test']}: S-Q {r['S-Q (primary)']} | S-Q0 {r['S-Q0 (unmapped vs v0.45 primary tables)']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
