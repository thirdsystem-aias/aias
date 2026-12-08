#!/usr/bin/env python3
"""v0.49 persona simulation (PRE_REGISTRATION section 7.4 and 8, open item 6; seed 490300). No model call, no money.

What it opens: v0.40's recorded answers to the 12 generic probes (AG1..AG6, BG1..BG6) of the three current-arm
models (slots C1 to C3, condition S0, 3 runs each = 108 answers), file osf/v40/data/v40_raw.jsonl at git tag
v0.40-acquisition-locked, SHA-256 checked (c43535e3...947f), coded with v0.40's coder under the r1 rule (v49_coding).
It opens nothing else: no BRAND value, no PA count, no v0.49 answer exists. Recorded in DEVIATIONS Entry 0, Part E.

World (a parametric bootstrap in the manner of v1.26 section 5): for each (unit, model, probe) cell with k of 3 runs
naming the unit, latent logit theta = c * log((k + 0.5) / (3.5 - k)); the naming probability is sigmoid(theta). The
sharpness c is chosen from C_GRID so that the share of cells with all-or-none naming in 3 simulated runs is closest to the
share observed in v0.40. Rank of a named unit in an answer = order among the named units of its category by
score s(unit, model, probe) + N(0, SIGMA_RANK^2) noise, s = the cell's mean observed first-mention order (cells never named
get the model's category mean order + 2), SIGMA_RANK = pooled within-cell SD of the observed order.
Persona effects are injected on the logit of naming (delta ~ N(0, tau_tier), one draw per persona, unit and model) and
on the rank score (shift ~ N(0, rho_tier)), by tier: leaders (American, Delta, United; Chase, Bank of America, Wells
Fargo, Citi) and challengers.

Scenarios (each REPS simulated collections, DRAWS permutation draws per test, both baselines P0 and Q0):
  null            no effect
  all(tau)        persona-specific shift on the logit, both tiers, tau in TAUS
  challengers(tau) same, challengers only
  ceiling(tau)    leaders only, downward only (leaders cannot rise above their ceiling)
  opening(tau)    one shift shared by Q0 and all four personas (any first-person opening moves the unit), no
                  persona-specific part: the P0 baseline should detect it, the Q0 baseline should not
  rank(rho)       persona-specific shift of the rank score, both tiers, rho in RHOS, no change in naming

Rule for the floors (written before the run; not tuned on any collected data, none exists):
  F_P = the mean T_P of the two baselines at the smallest tau in `all` where H49_Persona_P would have p < 0.05 against
        BOTH baselines in at least 80% of collections (the minimum effect the design reliably detects), rounded to
        0.01, and not below the 99th percentile of T_P under `null` (both baselines) rounded up to 0.01.
  F_L = the mean T_L (excess shift on the logit scale) at that same tau, rounded to 0.05, with the same noise bound.
  F_R = the mean T_R at the smallest rho in `rank` that reaches 80% power against both baselines, rounded to 0.05
        positions, with the same noise bound.
One floor per scale applies to the persona tests and to the tier tests of that scale (section 7.4, 7.5).
"""
import argparse
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import v49_persona as P  # noqa: E402

SEED = 490300
RAW_SHA256 = "c43535e3d9f67e2686ea5d3b41f25e7bdc7bc4f980a350d51d06137c4f2d947f"
TAG = "v0.40-acquisition-locked"
RAW_GIT_PATH = "osf/v40/data/v40_raw.jsonl"
C_GRID = [0.75, 1.0, 1.5, 2.0, 3.0]
TAUS = [0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0]
RHOS = [0.25, 0.5, 0.75, 1.0, 1.5, 2.0]
LEADERS = {"airline": ["AA", "DL", "UA"], "bank": ["1039502", "1073757", "1120754", "1951350"]}
MODELS = ["C1", "C2", "C3"]
GENERIC = {"airline": [f"AG{i}" for i in range(1, 7)], "bank": [f"BG{i}" for i in range(1, 7)]}
N_RUNS_V40, N_RUNS = 3, 5
SMALL_TAU = 1.0
BIG_TAU = 2.0


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def load_raw(path=None):
    if path:
        b = Path(path).read_bytes()
    else:
        root = subprocess.check_output(["git", "-C", str(HERE), "rev-parse", "--show-toplevel"], text=True).strip()
        b = subprocess.check_output(["git", "-C", root, "show", f"{TAG}:{RAW_GIT_PATH}"])
    if sha256_bytes(b) != RAW_SHA256:
        raise SystemExit("REFUSED: v0.40 raw answer file does not match its pinned SHA-256")
    return [json.loads(l) for l in b.decode("utf-8").splitlines() if l.strip()]


def build_world(recs, coder):
    """Tables from v0.40's coded generic-probe answers. Returns a dict of per-category arrays."""
    gen = [r for r in recs if r.get("arm") == "C" and r.get("condition") == "S0" and r.get("status") == "ok"
           and r.get("slot") in MODELS and r.get("probe_id") in sum(GENERIC.values(), [])]
    world = {"n_answers": len(gen), "cat": {}}
    for cat in ("airline", "bank"):
        uids = [u["id"] for u in coder.units if u["category"] == cat]
        ui = {u: i for i, u in enumerate(uids)}
        probes = GENERIC[cat]
        k = np.zeros((len(uids), 3, 6))
        rsum = np.zeros((len(uids), 3, 6))
        for r in gen:
            if r["category"] != cat:
                continue
            m, j = MODELS.index(r["slot"]), probes.index(r["probe_id"])
            for order, u in enumerate(coder.units_named(r["text"], cat), start=1):
                k[ui[u], m, j] += 1
                rsum[ui[u], m, j] += order
        with np.errstate(invalid="ignore", divide="ignore"):
            mean_rank = np.where(k > 0, rsum / np.where(k > 0, k, 1), np.nan)
        # within-cell SD of the order, pooled (cells named in >= 2 runs)
        world["cat"][cat] = {"uids": uids, "k": k, "mean_rank": mean_rank,
                             "leader": np.array([u in LEADERS[cat] for u in uids])}
    # pooled within-cell SD of order
    by_cell = {}
    for r in gen:
        cat = r["category"]
        uids = world["cat"][cat]["uids"]
        for order, u in enumerate(coder.units_named(r["text"], cat), start=1):
            by_cell.setdefault((cat, u, r["slot"], r["probe_id"]), []).append(order)
    ss, df = 0.0, 0
    for v in by_cell.values():
        if len(v) >= 2:
            a = np.array(v, float)
            ss += float(((a - a.mean()) ** 2).sum())
            df += len(v) - 1
    world["sigma_rank"] = float(np.sqrt(ss / df)) if df else 1.0
    world["sigma_df"] = df
    # fallback score for cells never named
    for cat, d in world["cat"].items():
        mr = d["mean_rank"]
        fb = np.nanmean(np.where(np.isnan(mr), np.nan, mr), axis=(0, 2)) if np.isfinite(mr).any() else np.full(3, 3.0)
        d["fallback"] = np.where(np.isnan(fb), 3.0, fb) + 2.0
    return world


def theta_from_k(k, c):
    return c * np.log((k + 0.5) / (N_RUNS_V40 + 0.5 - k))


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


def aon_share_observed(world):
    ks = np.concatenate([d["k"].ravel() for d in world["cat"].values()])
    return float(np.mean((ks == 0) | (ks == N_RUNS_V40)))


def aon_share_simulated(world, c, rng, reps=40):
    out = []
    for _ in range(reps):
        tot, n = 0, 0
        for d in world["cat"].values():
            p = sigmoid(theta_from_k(d["k"], c))
            kk = (rng.random((N_RUNS_V40,) + p.shape) < p).sum(axis=0)
            tot += int(((kk == 0) | (kk == N_RUNS_V40)).sum())
            n += kk.size
        out.append(tot / n)
    return float(np.mean(out))


def choose_c(world, seed=SEED):
    rng = np.random.default_rng([seed, 1])
    obs = aon_share_observed(world)
    sims = {c: aon_share_simulated(world, c, rng) for c in C_GRID}
    best = min(C_GRID, key=lambda c: abs(sims[c] - obs))
    return best, obs, sims


def simulate_block(d, world, c, scen, rng):
    """One category's data [U,3,6,5,6] (named, rank). scen: dict(kind, tau, rho)."""
    U = len(d["uids"])
    th = theta_from_k(d["k"], c)[:, :, :, None, None]                    # [U,3,6,1,1]
    th = np.broadcast_to(th, (U, 3, 6, N_RUNS, 6)).copy()
    lead = d["leader"][:, None, None]                                    # [U,1,1]
    kind, tau, rho = scen["kind"], scen.get("tau", 0.0), scen.get("rho", 0.0)

    def draw(scale):
        return rng.standard_normal((U, 3, 4)) * scale
    shift = np.zeros((U, 3, 6))
    rshift = np.zeros((U, 3, 6))
    if kind in ("all", "challengers", "ceiling"):
        raw = draw(tau)
        if kind == "challengers":
            raw = raw * (~lead)
        elif kind == "ceiling":
            raw = -np.abs(raw) * lead
        shift[:, :, 2:] = raw
    elif kind == "opening":
        common = rng.standard_normal((U, 3)) * tau
        shift[:, :, 1:] = common[:, :, None]
    elif kind == "rank":
        rshift[:, :, 2:] = draw(rho)
    th = th + shift[:, :, None, None, :]
    named = rng.random(th.shape) < sigmoid(th)
    base = np.where(np.isnan(d["mean_rank"]), d["fallback"][None, :, None], d["mean_rank"])   # [U,3,6]
    score = base[:, :, :, None, None] + world["sigma_rank"] * rng.standard_normal(th.shape) + rshift[:, :, None, None, :]
    sc = np.where(named, score, np.inf)
    order = np.argsort(np.argsort(sc, axis=0), axis=0) + 1.0          # rank among the category's units in the answer
    rank = np.where(named, order, np.nan)
    return named, rank


def one_collection(world, c, scen, rng, draws):
    nm, rk = [], []
    for cat in ("airline", "bank"):
        n, r = simulate_block(world["cat"][cat], world, c, scen, rng)
        nm.append(n)
        rk.append(r)
    is_leader = np.concatenate([world["cat"][cat]["leader"] for cat in ("airline", "bank")])
    cat_id = np.concatenate([np.full(len(world["cat"][cat]["uids"]), i) for i, cat in enumerate(("airline", "bank"))])
    out = {}
    for base in ("P0", "Q0"):
        st = P.persona_stats(nm, rk, base, draws, rng)
        tp = P.tier_contrast(st["XS"], st["E"], is_leader, cat_id, rng, max(draws, 199))
        tl = P.tier_contrast(st["XSL"], st["E"], is_leader, cat_id, rng, max(draws, 199))
        tr = P.tier_contrast(np.nan_to_num(st["XR"], nan=0.0), st["unit_has_R"], is_leader, cat_id, rng, max(draws, 199))
        out[base] = {"T_P": st["T_P"], "T_L": st["T_L"], "T_R": st["T_R"], "p_P": st["p_P"], "p_L": st["p_L"],
                     "p_R": st["p_R"], "n_E": st["n_E"], "n_RS_pairs": st["n_RS_pairs"],
                     "D_P": tp["D"], "pD_P": tp["p"], "D_L": tl["D"], "pD_L": tl["p"], "D_R": tr["D"], "pD_R": tr["p"],
                     "n_lead_E": tp["n_leaders"], "n_chal_E": tp["n_challengers"],
                     "n_lead_R": tr["n_leaders"], "n_chal_R": tr["n_challengers"]}
    return out


def run_scenario(world, c, scen, reps, draws, seed_key):
    rng = np.random.default_rng([SEED, seed_key])
    return [one_collection(world, c, scen, rng, draws) for _ in range(reps)]


def ceil_grid(x, g):
    return float(np.ceil(x / g - 1e-9) * g)


def round_grid(x, g):
    return float(np.round(x / g) * g)


def power_both(rows, key):
    return float(np.mean([(r["P0"][key] < P.ALPHA) and (r["Q0"][key] < P.ALPHA) for r in rows]))


def mean_T(rows, key):
    return float(np.mean([(r["P0"][key] + r["Q0"][key]) / 2 for r in rows]))


def set_floors(res, taus=None, rhos=None):
    taus, rhos = taus or TAUS, rhos or RHOS
    null = res["null"]
    noise = {k: float(np.nanpercentile([r[b][k] for r in null for b in ("P0", "Q0")], 99)) for k in ("T_P", "T_L", "T_R")}
    # presence scan
    pw = [(tau, power_both(res[f"all_{tau}"], "p_P")) for tau in taus]
    tau_star = next((t for t, p in pw if p >= 0.8), taus[-1])
    F_P = max(round_grid(mean_T(res[f"all_{tau_star}"], "T_P"), 0.01), ceil_grid(max(noise["T_P"], 0.0), 0.01))
    F_L = max(round_grid(mean_T(res[f"all_{tau_star}"], "T_L"), 0.05), ceil_grid(max(noise["T_L"], 0.0), 0.05))
    pr = [(rho, power_both(res[f"rank_{rho}"], "p_R")) for rho in rhos]
    rho_star = next((r for r, p in pr if p >= 0.8), rhos[-1])
    F_R = max(round_grid(mean_T(res[f"rank_{rho_star}"], "T_R"), 0.05), ceil_grid(max(noise["T_R"], 0.0), 0.05))
    return {"floor_P": F_P, "floor_R": F_R, "floor_L": F_L, "tau_star": tau_star, "rho_star": rho_star,
            "power_presence_scan": pw, "power_rank_scan": pr, "null_p99": noise}


def verdict_rows(rows, floors, prefix_gate=True):
    """Verdict shares for one scenario under the floors (less favourable of two baselines)."""
    names = ["H49_Persona_P", "H49_Persona_R", "H49_Tier_P", "H49_Tier_R", "H49_Tier_P_logit"]
    cnt = {n: {} for n in names}
    for r in rows:
        v = {}
        for b in ("P0", "Q0"):
            x = r[b]
            vp = P.verdict_persona(x["p_P"], x["T_P"], floors["floor_P"], x["n_E"])
            vr = P.verdict_persona(x["p_R"], x["T_R"], floors["floor_R"], x["n_RS_pairs"])
            vt = P.verdict_tier(x["D_P"], x["pD_P"], floors["floor_P"], vp, x["n_lead_E"], x["n_chal_E"])
            vtr = P.verdict_tier(x["D_R"], x["pD_R"], floors["floor_R"], vr, x["n_lead_R"], x["n_chal_R"])
            vtl = P.verdict_tier(x["D_L"], x["pD_L"], floors["floor_L"], vp, x["n_lead_E"], x["n_chal_E"])
            v[b] = {"H49_Persona_P": vp, "H49_Persona_R": vr, "H49_Tier_P": vt, "H49_Tier_R": vtr, "H49_Tier_P_logit": vtl}
        for n in names:
            w = P.less_favourable(v["P0"][n], v["Q0"][n])
            cnt[n][w] = cnt[n].get(w, 0) + 1
    tot = len(rows)
    return {n: {k: round(c / tot, 3) for k, c in sorted(cnt[n].items())} for n in names}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=100)
    ap.add_argument("--draws", type=int, default=199)
    ap.add_argument("--raw", help="v40_raw.jsonl (default: git show from the tag; SHA-256 checked)")
    ap.add_argument("--out-dir", default=str(HERE))
    ap.add_argument("--quick", action="store_true", help="2 scan points per scenario (smoke test)")
    a = ap.parse_args(argv)
    t0 = time.time()
    import v49_coding as C
    coder = C.get_coder()
    world = build_world(load_raw(a.raw), coder)
    c, obs_aon, sims = choose_c(world)
    taus = [0.5, 2.0] if a.quick else TAUS
    rhos = [0.5, 1.5] if a.quick else RHOS
    res, key = {}, 10
    scen_list = [("null", {"kind": "null"})]
    scen_list += [(f"all_{t}", {"kind": "all", "tau": t}) for t in taus]
    scen_list += [(f"challengers_{SMALL_TAU}", {"kind": "challengers", "tau": SMALL_TAU}),
                  (f"challengers_{BIG_TAU}", {"kind": "challengers", "tau": BIG_TAU}),
                  (f"ceiling_{SMALL_TAU}", {"kind": "ceiling", "tau": SMALL_TAU}),
                  (f"ceiling_{BIG_TAU}", {"kind": "ceiling", "tau": BIG_TAU}),
                  (f"opening_{SMALL_TAU}", {"kind": "opening", "tau": SMALL_TAU})]
    scen_list += [(f"rank_{r}", {"kind": "rank", "rho": r}) for r in rhos]
    for name, scen in scen_list:
        key += 1
        res[name] = run_scenario(world, c, scen, a.reps, a.draws, key)
        print(f"{name}: done ({time.time() - t0:.0f}s)", flush=True)
    floors = set_floors(res, taus, rhos)
    shares = {name: verdict_rows(rows, floors) for name, rows in res.items()}
    # gate checks under the r1 coding rule: units in E and unit-model pairs with a defined RS (observed worlds)
    gate = {name: {"n_E_median": float(np.median([r["P0"]["n_E"] for r in rows])),
                   "n_RS_pairs_median_P0": float(np.median([r["P0"]["n_RS_pairs"] for r in rows])),
                   "n_RS_pairs_min_P0": int(np.min([r["P0"]["n_RS_pairs"] for r in rows])),
                   "n_RS_pairs_median_Q0": float(np.median([r["Q0"]["n_RS_pairs"] for r in rows]))}
            for name, rows in res.items() if name in ("null", f"all_{taus[-1]}")}
    summary = {"kind": "v0_49_persona_simulation", "seed": SEED, "reps": a.reps, "draws": a.draws,
               "raw_sha256": RAW_SHA256, "raw_answers_used": world["n_answers"], "sigma_rank": world["sigma_rank"],
               "sigma_rank_df": world["sigma_df"], "c": c, "all_or_none_share_observed": obs_aon,
               "all_or_none_share_simulated": sims, "floors": floors, "verdict_shares": shares, "gate_checks": gate,
               "power_at_floor_note": "power_presence_scan lists (tau, share of collections with p<0.05 against both baselines)",
               "script_sha256": sha256_bytes(Path(__file__).read_bytes()),
               "persona_module_sha256": sha256_bytes((HERE / "v49_persona.py").read_bytes()),
               "coding_module_sha256": sha256_bytes((HERE / "v49_coding.py").read_bytes()),
               "elapsed_seconds": round(time.time() - t0, 1)}
    out = Path(a.out_dir)
    name = "persona_simulation_v0_49_quick_out.json" if a.quick else "persona_simulation_v0_49_out.json"
    (out / name).write_text(json.dumps(summary, indent=2, default=float) + "\n", encoding="utf-8")
    if not a.quick:
        fl = {"kind": "v0_49_persona_floors", "floor_P": floors["floor_P"], "floor_R": floors["floor_R"],
              "floor_L": floors["floor_L"], "unit_P": "share of answers (excess shift)", "unit_R": "rank positions",
              "unit_L": "logits", "simulation_out": "persona_simulation_v0_49_out.json",
              "simulation_out_sha256": sha256_bytes((out / name).read_bytes()), "seed": SEED,
              "rule": "see simulate_v49_persona.py docstring"}
        (out / "persona_floors_v0_49.json").write_text(json.dumps(fl, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"c": c, "floors": {k: floors[k] for k in ("floor_P", "floor_R", "floor_L", "tau_star", "rho_star")}}, default=float))
    return 0


if __name__ == "__main__":
    sys.exit(main())
