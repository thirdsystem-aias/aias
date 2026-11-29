#!/usr/bin/env python3
"""descriptives_exploratory_v0_46_entry10.py -- AIAS(TM) v0.46 (#76), DEVIATIONS Entry 10.

POST-SCORING. DEVIATIONS ENTRY 10. DESCRIPTIVE / EXPLORATORY ONLY.
NOT PART OF THE LOCKED CONFIRMATORY ANALYSIS: no hypothesis, verdict, label or threshold is computed or changed here.
NO MODEL CALLS. NO NETWORK. NO NEW DATA. The locked scorer (score_v0_46.py) is imported for its functions only;
it is not run and not edited (its score() / run_tests() / sensitivities() are never called).

Author decision: Pablo, Sat 2026-11-28, 9:21 pm CT ("Ok" to all seven recommended answers).

Computes, from archived / locked files only, what the single scoring run (commit 33e3fbb) did not produce:

Five pre-registered descriptive statistics missing from v46_results.json
  D1  Descriptive 5 (Section 5.7): own-model link, Ū per chooser with its own recall π̂_m, LIST and OPEN
      (the locked scorer's own descriptives() code path, given the per-model π̂ that predictors_v0_46.compute
      returns and that the scoring run did not pass).
  D2  90% bootstrap interval of H4's OR_R (Section 5.1: an interval "reported beside every statistic").
  D3  90% bootstrap interval of S-Pos-b's OR_P per SD (Sections 5.1, 5.5).
  D4  90% bootstrap interval of H5's primacy ratio PR1 (Section 5.2).
  D5  90% bootstrap intervals of H5's shares by position tercile (Section 5.2: "with bootstrap intervals").
  Bootstrap as Section 5.1: 10,000 resamples of calls within (category, model) strata, 90% percentile interval,
  seed 460005 started fresh for every interval (the scorer's own bootstrap_mean convention). For D2 and D3 the
  conditional logit is refitted on each resample with the scorer's clogit_fit (features fixed at their full-sample
  values, start at the full-sample estimate).

Two exploratory analyses declared in Section 5.9
  E1  Stability of P and R* between t4 (v0.42) and this collection, within-category Spearman, "where the models are
      the same": the one model in both panels (Claude Fable 5.2), P and R* computed from that model's answers
      alone in each wave with the unchanged predictor functions. Context only: the same Spearman for the two
      full panels (t4's N3 against this panel; two of three models differ).
  E2  Ū_P with t4's P in place of the re-measured P (LIST as H1, OPEN as H2; the scorer's u_test, seeds 460001 /
      460002), to show how much a predictor measured weeks earlier loses.

Rank check for one sentence of the report (author decision 7): within-category Spearman, over live units, of
P against recall π̂ (do P and π̂ order the brands the same way?), and of π̂ and of the recognition count against
each unit's number of valid LIST choices.

Inputs (read only): osf/v46/data/v46_results.json (SHA-256 checked), coded/v46_choices_coded.jsonl,
coded/v46_predictors.csv, v46_raw.jsonl and the v0.42-coder tables in osf/v46/data/coded (predictor part);
t4 files read from git at tag v0.42-scoring-locked exactly as the G1/G2 gates read them (gates_v0_46.load_t4).
Output: osf/v46/data/v46_entry10_outputs.json (deterministic: no timestamps; re-running gives identical bytes).

Usage: python3 osf/v46/scripts/descriptives_exploratory_v0_46_entry10.py [--draws 10000] [--out PATH]
"""
import argparse
import csv
import hashlib
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_v0_46 as S  # noqa: E402  (functions only; the scorer is not run)
import predictors_v0_46 as PR  # noqa: E402
import gates_v0_46 as G  # noqa: E402
import build_probes_v0_46 as B  # noqa: E402

ROOT = HERE.parents[2]
D = ROOT / "osf/v46/data"
RES = D / "v46_results.json"
RES_SHA = "2ca4d9af5920046f5061bfb1dcc52b8b9f2340cc90bcbd9ac383e2508f3cb9e9"
CODED = D / "coded/v46_choices_coded.jsonl"
PRED = D / "coded/v46_predictors.csv"
RAW = D / "v46_raw.jsonl"
OUT = D / "v46_entry10_outputs.json"
PANEL_ORDER = ["claude-fable-5-2", "gpt-6.2-astra", "gemini-4-carbon"]   # as run at 88342fb (predictors_v0_46 --models)


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rho(x, y):
    """Spearman rho (average ranks for ties); None when undefined (fewer than 3 pairs or a constant variable)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    if len(x) < 3 or np.all(x == x[0]) or np.all(y == y[0]):
        return None
    r = spearmanr(x, y).statistic
    return None if not np.isfinite(r) else float(r)


# =========================================================================== choice records, as the scorer filters them
def list_valid(coded, cfg):
    """run_tests' valid LIST records (scorer lines 'ok' and 'lst'), as (cat, unit, model, brief, order)."""
    ok = [r for r in coded if r["code"] == "VALID" and r["category"] in cfg["cats"] and S.mkey(r) in cfg["models"]
          and (r["category"], r["unit"]) not in cfg["drop_units"] and r["unit"] in cfg["live"][r["category"]]
          and not S.samsung_group(r)]
    return ([(r["category"], r["unit"], S.mkey(r), r["brief"], r["order"]) for r in ok if r["condition"] == "LIST"],
            [(r["category"], r["unit"], S.mkey(r)) for r in ok if r["condition"] == "OPEN"])


def spos_b_list(coded, cfg):
    """sensitivities()' S-Pos-b input, exactly as the scorer selects it."""
    return [(r["category"], r["unit"], S.mkey(r), r["order"]) for r in coded if r["code"] == "VALID"
            and r["condition"] == "LIST" and r["category"] in cfg["cats"] and S.mkey(r) in cfg["models"]
            and not S.samsung_group(r)]


# =========================================================================== bootstrap of a conditional-logit coefficient
def h4_design(cfg, lv):
    """h4_test's choice sets and features (rated live units, z within category), plus each call's stratum."""
    uP, uR = S.utable(cfg, "P"), S.utable(cfg, "R_star")
    cats = [c for c in cfg["cats"] if len(uR.get(c, {})) >= S.MIN_RATED_UNITS]
    zP, zR = {}, {}
    for c in cats:
        rated = sorted(uR[c])
        zP[c] = S.zscore({b: uP[c][b] for b in rated if b in uP[c]})
        zR[c] = S.zscore({b: uR[c][b] for b in rated})
    keep = [(c, b, m, o) for c, b, m, o in lv if c in cats and b in zR[c] and b in zP[c]]
    feats = {c: {b: [zP[c][b], zR[c][b]] for b in zR[c] if b in zP[c]} for c in cats}
    X, mask, y = S._design([(c, b, o) for c, b, _m, o in keep], feats)
    return X, mask, y, [(c, m) for c, _b, m, _o in keep]


def pos_design(cfg, lv):
    """position_logit's choice sets and features (P only + position terms, full list), plus strata."""
    uP = S.utable(cfg, "P")
    feats = {c: {b: [v] for b, v in S.zscore(uP[c]).items()} for c in cfg["cats"] if uP.get(c)}
    keep = [(c, b, m, o) for c, b, m, o in lv if c in feats and b in feats[c]]
    X, mask, y = S._design([(c, b, o) for c, b, _m, o in keep], feats)
    return X, mask, y, [(c, m) for c, _b, m, _o in keep]


def boot_clogit(X, mask, y, strata, j, n_boot, seed=S.SEEDS["BOOT"]):
    """Point estimate of coefficient j and its 90% percentile interval from n_boot resamples of calls within strata
    (sorted stratum order, one fresh generator at `seed`). Returns exp() of both (an odds ratio)."""
    with np.errstate(all="ignore"):
        beta, _se, conv = S.clogit_fit(X, mask, y)
    groups = defaultdict(list)
    for i, s in enumerate(strata):
        groups[s].append(i)
    keys = sorted(groups)
    rng = np.random.default_rng(seed)
    est = np.empty(n_boot)
    nonconv = 0
    for d in range(n_boot):
        ii = np.concatenate([np.asarray(groups[k])[rng.integers(0, len(groups[k]), len(groups[k]))] for k in keys])
        with np.errstate(all="ignore"):
            b, _s, cv = S.clogit_fit(X[ii], mask[ii], y[ii], beta0=beta)
        est[d] = b[j]
        nonconv += int(not cv)
    fin = est[np.isfinite(est)]
    lo, hi = (float(np.percentile(fin, S.CI[0])), float(np.percentile(fin, S.CI[1]))) if len(fin) else (None, None)
    return {"n": int(len(y)), "converged": bool(conv), "coef": float(beta[j]), "OR": float(math.exp(beta[j])),
            "coef_ci90": [lo, hi], "OR_ci90": [math.exp(lo), math.exp(hi)] if lo is not None else None,
            "draws": n_boot, "draws_not_converged": nonconv, "draws_not_finite": int(n_boot - len(fin)),
            "strata": len(keys)}


# =========================================================================== H5 position shares with intervals
def tercile(q, L):
    """h5_test's tercile index of 1-based position q in a list of L (0 first, 1 middle, 2 last)."""
    return min(2, int(3 * (q - 1) / L))


def h5_position_intervals(lv, n_boot):
    """PR1 = share at position 1 x mean L; shares by tercile; each with the scorer's bootstrap_mean (strata
    (category, model), seed 460005 fresh per interval). The strata sizes are fixed, so mean L is the same in every
    resample and PR1's interval is the share's interval times mean L."""
    pos = [(c, m, o.index(b) + 1, len(o)) for c, b, m, _br, o in lv]
    meanL = float(np.mean([L for *_x, L in pos]))
    s1 = [(c, m, float(q == 1)) for c, m, q, _L in pos]
    share1 = float(np.mean([v for *_x, v in s1]))
    ci1 = S.bootstrap_mean(s1, n_boot)
    out = {"n": len(pos), "mean_L": meanL, "share_pos1": share1, "share_pos1_ci90": ci1,
           "PR1": share1 * meanL, "PR1_ci90": [ci1[0] * meanL, ci1[1] * meanL], "tercile_shares": {},
           "tercile_ci90": {}}
    for t, name in enumerate(("first", "middle", "last")):
        it = [(c, m, float(tercile(q, L) == t)) for c, m, q, L in pos]
        out["tercile_shares"][name] = float(np.mean([v for *_x, v in it]))
        out["tercile_ci90"][name] = S.bootstrap_mean(it, n_boot)
    return out


# =========================================================================== predictors recomputed from archived answers
def predictor_rows():
    with open(PRED, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def by_name(pred, names):
    """{(substrate, unit key): v} -> {(category, brand): v}."""
    return {names[u]: v for u, v in pred.items() if u in names}


def check_against_csv(pred_named, rows):
    """The recomputed panel P, pi_hat and R* equal the deposited predictor table (88342fb) for every row."""
    bad = []
    for r in rows:
        v = pred_named.get((r["category"], r["brand"]))
        for k in ("P", "pi_hat", "R_star"):
            want = None if r[k] == "" else float(r[k])
            got = None if v is None else v[k]
            if not ((want is None and got is None) or (want is not None and got is not None
                                                       and abs(want - got) <= 1e-12)):
                bad.append([r["category"], r["brand"], k, want, got])
    return {"rows": len(rows), "mismatches": len(bad), "examples": bad[:5], "equal": not bad}


def spearman_table(a, b, live, key):
    """Within-category Spearman of a[key] against b[key] over live units with both values."""
    out = {}
    for c, units in live.items():
        us = [u for u in units if (a.get((c, u)) or {}).get(key) is not None
              and (b.get((c, u)) or {}).get(key) is not None]
        out[c] = {"rho": rho([a[(c, u)][key] for u in us], [b[(c, u)][key] for u in us]), "units": len(us)}
    return out


# =========================================================================== everything
def compute(n_boot=S.N_BOOT, log=print):
    if sha256(RES) != RES_SHA:
        raise SystemExit("v46_results.json differs from the scored file of 33e3fbb (SHA-256)")
    R = json.loads(RES.read_text(encoding="utf-8"))
    coded = S.read_jsonl(CODED)
    pred = S.read_predictors(PRED)
    rows = predictor_rows()
    models = sorted({S.mkey(r) for r in coded})                      # as score() does
    cfg = S.make_cfg(pred, models)
    live = {c: list(v) for c, v in cfg["live"].items() if c in cfg["cats"]}
    lv, ov = list_valid(coded, cfg)
    out = {"script": "osf/v46/scripts/descriptives_exploratory_v0_46_entry10.py",
           "status": "POST-SCORING, DEVIATIONS Entry 10, descriptive/exploratory, not part of the locked "
                     "confirmatory analysis, no model calls",
           "inputs_sha256": {str(p.relative_to(ROOT)): sha256(p) for p in (RES, CODED, PRED, RAW)},
           "draws": n_boot, "seed_bootstrap": S.SEEDS["BOOT"], "models": models, "categories": cfg["cats"],
           "n_list_valid": len(lv), "n_open_valid": len(ov)}

    # ---- predictors recomputed from the archived predictor answers (needed for D1; checked against the table)
    regs = PR.load_registries()
    names = PR.unit_names(regs)
    raw46 = PR.V114.read_jsonl_text(RAW.read_text(encoding="utf-8"))
    ca, cb = PR.read_coded_dir(D / "coded")
    p46, _m = PR.compute(raw46, ca, cb, PANEL_ORDER, registries=regs)
    p46n = by_name(p46, names)
    out["predictors_recomputed_vs_table"] = check_against_csv(p46n, rows)
    if not out["predictors_recomputed_vs_table"]["equal"]:
        raise SystemExit("recomputed predictors differ from coded/v46_predictors.csv: " + json.dumps(out[
            "predictors_recomputed_vs_table"]["examples"]))
    log("[entry10] predictors recomputed = deposited table")

    # ---- D1 descriptive 5: the locked scorer's own code path, with per-model pi_hat supplied
    own = {m: {cb_: v["pi_hat_by_model"][m] for cb_, v in p46n.items()} for m in models}
    d5 = S.descriptives(coded, S.make_cfg(pred, models, pi_hat_by_model=own))["5_own_model_link"]
    out["D1_own_model_link"] = {"U_own_pi": d5,
                                "U_panel_P_same_choices": {
                                    f"{m}/{cond}": R["sensitivities"][f"S-Model-{m}"][h]["U"]
                                    for m in models for cond, h in (("LIST", "H1"), ("OPEN", "H2"))}}
    log(f"[entry10] D1 {d5}")

    # ---- D2 H4 OR_R interval; D3 S-Pos-b OR_P interval
    X, mask, y, st = h4_design(cfg, [(c, b, m, o) for c, b, m, _br, o in lv])
    d2 = boot_clogit(X, mask, y, st, 1, n_boot)
    if abs(d2["coef"] - R["tests"]["H4"]["beta_R"]) > 1e-9 or d2["n"] != R["tests"]["H4"]["n"]:
        raise SystemExit(f"H4 point estimate not reproduced: {d2['coef']} vs {R['tests']['H4']['beta_R']}")
    out["D2_H4_OR_R"] = d2
    log(f"[entry10] D2 {d2}")
    X, mask, y, st = pos_design(cfg, spos_b_list(coded, cfg))
    d3 = boot_clogit(X, mask, y, st, 0, n_boot)
    if abs(d3["OR"] - R["sensitivities"]["S-Pos-b"]["OR_P_per_SD"]) > 1e-9:
        raise SystemExit("S-Pos-b point estimate not reproduced")
    out["D3_SPosb_OR_P"] = d3
    log(f"[entry10] D3 {d3}")

    # ---- D4, D5 H5 PR1 and terciles with intervals
    h5 = h5_position_intervals(lv, n_boot)
    T5 = R["tests"]["H5"]
    if abs(h5["PR1"] - T5["PR1"]) > 1e-12 or any(abs(h5["tercile_shares"][k] - T5["tercile_shares"][k]) > 1e-12
                                                 for k in T5["tercile_shares"]):
        raise SystemExit("H5 PR1 / tercile point estimates not reproduced")
    out["D4_D5_H5_position"] = h5
    log(f"[entry10] D4/D5 {h5}")


    # ---- t4 (v0.42) files from git, as the G1/G2 gates read them
    raw4, ca4, cb4, stage1, reads = G.load_t4()
    regs_all = PR.load_registries(G.ALL_SUBS)
    names_all = PR.unit_names(regs_all)
    pt4, _m = PR.compute(raw4, ca4, cb4, G.N3, subs=G.ALL_SUBS, registries=regs_all, wave="t4")
    g1 = G.g1(pt4, stage1["units"], PR.V46_SUBS)
    if not g1["passes"]:
        raise SystemExit("t4 P not reproduced (G1 on the v0.46 subset fails)")
    pt4n = by_name(pt4, names_all)
    out["t4_inputs"] = {"read_from_git": sorted(reads), "panel": list(G.N3),
                        "G1_v46_subset": {k: g1[k] for k in ("units_compared", "with_P", "mismatches", "passes")}}

    # ---- E1 stability, the model in both panels; full panels as context
    shared = [m for m in G.N3 if m in models]
    e1 = {"models_in_both_panels": shared, "same_model": {}}
    for m in shared:
        a, _x = PR.compute(raw4, ca4, cb4, [m], subs=G.ALL_SUBS, registries=regs_all, wave="t4")
        b, _x = PR.compute(raw46, ca, cb, [m], registries=regs)
        a, b = by_name(a, names_all), by_name(b, names)
        e1["same_model"][m] = {"P": spearman_table(a, b, live, "P"), "R_star": spearman_table(a, b, live, "R_star")}
    e1["full_panels_context"] = {"P": spearman_table(pt4n, pred, live, "P"),
                                 "R_star": spearman_table(pt4n, pred, live, "R_star")}
    out["E1_stability_t4_vs_v46"] = e1
    log(f"[entry10] E1 {e1}")

    # ---- E2 U_P with t4's P in place of the re-measured P
    pred4 = {cb_: {"P": v["P"], "R_star": v["R_star"], "pi_hat": v["pi_hat"]} for cb_, v in pt4n.items()}
    cfg4 = S.make_cfg(pred4, models)
    lv4, ov4 = list_valid(coded, cfg4)
    uP4 = S.utable(cfg4, "P")
    e2 = {"live_units_without_t4_P": sorted(f"{c}/{u}" for c, us in live.items() for u in us
                                            if (pred4.get((c, u)) or {}).get("P") is None)}
    e2["LIST_as_H1"] = S.u_test([(c, b, m) for c, b, m, _br, _o in lv4], uP4, S.SEEDS["H1"], S.N_PERM, n_boot)
    e2["OPEN_as_H2"] = S.u_test(ov4, uP4, S.SEEDS["H2"], S.N_PERM, n_boot)
    e2["re_measured_P_for_comparison"] = {"H1_U": R["tests"]["H1"]["U"], "H2_U": R["tests"]["H2"]["U"]}
    out["E2_U_P_with_t4_P"] = e2
    log(f"[entry10] E2 {e2}")

    # ---- rank check (author decision 7)
    rec = {(r["category"], r["brand"]): (None if r["recognized"] == "" else float(r["recognized"])) for r in rows}
    nch = Counter((c, b) for c, b, _m, _br, _o in lv)
    rc = {}
    for c, us in live.items():
        P = [pred[(c, u)]["P"] for u in us]
        pi = [pred[(c, u)]["pi_hat"] for u in us]
        rg = [rec.get((c, u)) for u in us]
        n = [nch.get((c, u), 0) for u in us]
        rc[c] = {"units": len(us), "rho_P_pi": rho(P, pi),
                 "same_order_P_pi": bool(np.array_equal(S.rankdata(P), S.rankdata(pi))),
                 "recognition_distinct_values": len(set(rg)),
                 "rho_pi_LISTchoices": rho(pi, n), "rho_recognition_LISTchoices": rho(rg, n),
                 "rho_P_LISTchoices": rho(P, n)}
    out["rank_check_recall"] = rc
    log(f"[entry10] rank check {rc}")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--draws", type=int, default=S.N_BOOT, help="bootstrap resamples (pre-registered 10,000)")
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args(argv)
    res = compute(a.draws)
    txt = json.dumps(res, indent=1, sort_keys=True, ensure_ascii=False) + "\n"
    Path(a.out).write_text(txt, encoding="utf-8")
    print(f"[entry10] wrote {a.out} sha256 {hashlib.sha256(txt.encode('utf-8')).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
