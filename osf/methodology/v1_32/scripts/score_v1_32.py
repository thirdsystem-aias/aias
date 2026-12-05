"""AIAS v1.32 (proposed) scorer, DRAFT r1 KIT (not locked): stability of co-mention tone across model versions.

Holds (pre-registration r1 sections 2, 3.1, 4.1 to 4.4): TONE per wave through v1.21's own functions
(`Comps`, `cat_values`, `wave_values`; v1.16's `fit_bt` and v1.10's correlation code imported unchanged),
the 9-decimal tie step on every ranked input and in every permutation, shuffle and bootstrap draw, the
three legs (rho_G, rho_L, rho_N) with their permutation and within-answer shuffle nulls and MQ7 means,
the split-half benchmark (S-SPLIT), H20_Change_Naming's rank changes, every verdict rule (H20_Gen with
r1's FALSIFIED and chance paths, the guard on both p values of either leg, the J2 guard on J2's own legs,
the by-design path of section 5, the lenient-benchmark flag), the study matrix and the exactly-once guard.
Not yet held (section 14.1): the re-coding and PG2, PG3, the loaders for the archived files, U0-add and the
judge fork (ex ante entries after the lock), the precision simulation, S-CAP5's rule and the lock manifest.
`--run` refuses until the lock. No model call, no network, no data read; tests and the dry run use
synthetic rows only.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import math
import sys
from collections import defaultdict
from pathlib import Path
from typing import Dict, Iterable, Optional, Sequence

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]                     # osf/methodology/v1_32/scripts -> repository root
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))


def _load_v121():
    p = ROOT / "osf/methodology/v1_21/scripts/score_v1_21.py"
    spec = importlib.util.spec_from_file_location("score_v1_21", p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["score_v1_21"] = mod
    spec.loader.exec_module(mod)          # checks v1.16's blob and loads fit_bt (git show of the tag)
    return mod


T = _load_v121()                          # v1.21's locked scorer (tag v1.21-prereg-r1)
V = T.V                                   # v1.10's locked correlation machinery

PHASE_ID = "v1.32"
PREREG_TAG = "v1.32-prereg-r1"
STATUS = "DRAFT r1 kit, not locked"
V110_SHA256 = "651cb8c240e914e2a82f9b31aa5e46eb5d9d61dbb7a8b4d7072b91d2997975a5"
OUT_DIR = ROOT / "osf/methodology/v1_32/outputs"

ROUND_DECIMALS = 9
FLOOR, SPLIT_FLOOR, PRIOR = 6, 3, 1.0
CAT_MIN_UNITS, POOLED_MIN, MIN_CATS = 4, 20, 3
ALPHA = 0.05
DELTA_CONF, DELTA_FALS, BENCH_FLOOR, LENIENT = 0.10, 0.25, 0.30, -0.10
STAB_CONF, STAB_FALS = 0.50, 0.30
SEP_CONF, SEP_FALS = 0.30, 0.50
DRIFT_MIN_EXACT = 0.90                    # v1.21's self-consistency line, used by MC_JudgeRun
SEEDS = {"perm_G": 132001, "perm_L": 132002, "perm_N": 132003,
         "shuffle_G": 132011, "shuffle_L": 132012, "shuffle_N": 132013,
         "boot": 132020, "boot_delta": 132021, "judge_order": 132030, "selfcon": 132031,
         "drift_sample": 132032, "split": 132040, "precision_sim": 132300}
WORDS = ("CONFIRMED", "MARGINAL", "FALSIFIED", "UNDETERMINED")
NAN = float("nan")


class Draws:
    def __init__(self, perm: int = 10_000, shuffle: int = 10_000, boot: int = 10_000):
        self.perm, self.shuffle, self.boot = int(perm), int(shuffle), int(boot)

    def as_dict(self) -> dict:
        return {"perm": self.perm, "shuffle": self.shuffle, "boot": self.boot,
                "preregistered": (self.perm, self.shuffle, self.boot) == (10_000, 10_000, 10_000)}


def _finite(*xs) -> bool:
    return all(x is not None and isinstance(x, (int, float)) and math.isfinite(x) for x in xs)


def round9(values: Iterable[float]) -> np.ndarray:
    return np.round(np.asarray(list(values), dtype=float), ROUND_DECIMALS)


def floors(groups: Sequence[str]) -> dict:
    g = np.asarray(list(groups))
    counts = {c: int((g == c).sum()) for c in dict.fromkeys(g.tolist())}
    entering = {c: n for c, n in counts.items() if n >= CAT_MIN_UNITS}
    n_pooled = sum(entering.values())
    return {"entering": sorted(entering), "n_pooled": n_pooled,
            "determinable": n_pooled >= POOLED_MIN and len(entering) >= MIN_CATS}


def pooled_rho9(x, y, groups) -> dict:
    fl = floors(groups)
    g = np.asarray(list(groups))
    keep = np.isin(g, fl["entering"])
    xs, ys = round9(np.asarray(x, float)[keep]), round9(np.asarray(y, float)[keep])
    rho = float(V.pooled_within_rho(xs, ys, g[keep])) if keep.sum() >= 3 else NAN
    return {"rho": rho, **fl, "determinable": fl["determinable"] and math.isfinite(rho)}


# ---------------------------------------------------------------- the legs (sections 3.1, 4.1)
def pair_test(wa, wb, role: str, perm_seed: int, shuffle_seed: int, draws: Draws, floor: int = FLOOR,
              prior: float = PRIOR, excl=frozenset(), boot: bool = True) -> dict:
    """rho_w(TONE_a, TONE_b) over units rated at both waves (categories with >= 4 such units), after the
    9-decimal step; one-sided permutation p (b permuted within category) and within-answer shuffle p (both
    waves shuffled, TONE refitted, every category's generator draw taken in sorted order as v1.21's retest
    does); MQ7 = mean shuffled rho; bootstrap 95% interval (seed 132020, reported only)."""
    ca, cb = wa.comps(role), wb.comps(role)
    ua, ub = T.wave_values(ca, "TONE", floor, prior), T.wave_values(cb, "TONE", floor, prior)
    ks = sorted(k for k in ua if ua[k]["rated"] and k in ub and ub[k]["rated"] and k not in excl)
    g = np.asarray([k[0] for k in ks])
    m = V.keep_categories(g, CAT_MIN_UNITS) if len(g) else np.zeros(0, bool)
    ks = [k for k, ok in zip(ks, m) if ok]
    g = np.asarray([k[0] for k in ks])
    x, y = round9([ua[k]["value"] for k in ks]), round9([ub[k]["value"] for k in ks])
    n, ng = len(ks), len(set(g.tolist()))
    rho = float(V.pooled_within_rho(x, y, g)) if n >= 3 else NAN
    out = {"rho": rho, "n": n, "categories": ng, "units": [list(k) for k in ks],
           "determinable": bool(n >= POOLED_MIN and ng >= MIN_CATS and math.isfinite(rho)),
           "perm_seed": perm_seed, "shuffle_seed": shuffle_seed}
    if n < 3 or not math.isfinite(rho):
        return {**out, "p_perm": NAN, "p_shuffle": NAN, "mq7_mean": NAN, "ci95": None}
    out["p_perm"] = float(V.perm_p(x, y, g, rho, perm_seed, "one", draws.perm))
    out["ci95"] = list(V.boot_ci(x, y, g, SEEDS["boot"], n_draws=draws.boot, level=0.95)) if boot else None
    rng = np.random.default_rng(shuffle_seed)
    gidx = V._group_index(g)
    cats = sorted(set(g.tolist()))
    hits, vals = 0, []
    for _ in range(draws.shuffle):
        sh = {}
        for side, C in (("a", ca), ("b", cb)):
            for cat in sorted(C):
                uu = C[cat].shuffled_u(rng)
                if cat not in cats:
                    continue
                for b, v in T.cat_values(C[cat], "TONE", floor, prior, uu).items():
                    sh[(side, cat, b)] = v["value"]
        xs = round9([sh[("a",) + tuple(k)] for k in ks])
        ys = round9([sh[("b",) + tuple(k)] for k in ks])
        r = V._pearson(V._within_ranks_idx(xs, gidx), V._within_ranks_idx(ys, gidx))
        vals.append(r)
        hits += r >= rho - 1e-12
    out["p_shuffle"] = (hits + 1) / (draws.shuffle + 1)
    out["mq7_mean"] = float(np.nanmean(vals)) if vals else NAN
    return out


def legs(waves: Dict[str, object], role: str, draws: Draws, excl=frozenset()) -> dict:
    return {"L": pair_test(waves["t1"], waves["t2"], role, SEEDS["perm_L"], SEEDS["shuffle_L"], draws, excl=excl),
            "G": pair_test(waves["t3"], waves["t4"], role, SEEDS["perm_G"], SEEDS["shuffle_G"], draws, excl=excl),
            "N": pair_test(waves["t4"], waves["t5"], role, SEEDS["perm_N"], SEEDS["shuffle_N"], draws, excl=excl)}


def split_halves(wave, seed: int, role: str = "J1") -> tuple:
    """S-SPLIT: answers halved by a seeded draw within category x answering model."""
    by = defaultdict(list)
    for r in wave.rows:
        by[(r["category"], r.get("model", ""), r["answer_id"])].append(r)
    per_cell = defaultdict(list)
    for (cat, model, aid) in sorted(by):
        per_cell[(cat, model)].append(aid)
    rng = np.random.default_rng(seed)
    half = {}
    for cell in sorted(per_cell):
        aids = per_cell[cell]
        order = rng.permutation(len(aids))
        for j, i in enumerate(order):
            half[aids[i]] = j % 2
    rows = [[], []]
    for r in wave.rows:
        rows[half[r["answer_id"]]].append({**r, "wave": wave.name + f"h{half[r['answer_id']]}"})
    return T.Wave(wave.name + "h0", rows[0]), T.Wave(wave.name + "h1", rows[1])


def split_reliability(wave, seed: int, draws: Draws, role: str = "J1") -> dict:
    h0, h1 = split_halves(wave, seed, role)
    res = pair_test(h0, h1, role, seed + 1, seed + 2, Draws(draws.perm, 0, 0), floor=SPLIT_FLOOR, boot=False)
    r = res["rho"]
    res["spearman_brown"] = (2 * r / (1 + r)) if _finite(r) and r > -1 else NAN
    return res


def n_named(wave, misses: Optional[Dict[tuple, int]] = None) -> Dict[tuple, int]:
    """Answers naming the brand: a window row in the wave's table, any judge outcome (t4's capped windows
    count), plus that brand's extraction misses."""
    seen = defaultdict(set)
    for r in wave.rows:
        seen[(r["category"], r["brand"])].add(r["answer_id"])
    out = {k: len(v) for k, v in seen.items()}
    for k, v in (misses or {}).items():
        out[k] = out.get(k, 0) + int(v)
    return out


def change_naming(w3, w4, leg_g: dict, role: str = "J1") -> dict:
    """H20_Change_Naming: d_T and d_N over the units of rho_G; |rho_w(d_T, d_N)|."""
    ks = [tuple(k) for k in leg_g["units"]]
    if not ks:
        return {"abs_rho": NAN, "determinable": False, "n": 0}
    g = np.asarray([k[0] for k in ks])
    u3 = T.wave_values(w3.comps(role), "TONE", FLOOR, PRIOR)
    u4 = T.wave_values(w4.comps(role), "TONE", FLOOR, PRIOR)
    n3, n4 = n_named(w3), n_named(w4)
    c = lambda vals: V.within_ranks(round9(vals), g)  # noqa: E731
    d_t = c([u4[k]["value"] for k in ks]) - c([u3[k]["value"] for k in ks])
    d_n = c([n4.get(k, 0) for k in ks]) - c([n3.get(k, 0) for k in ks])
    res = pooled_rho9(d_t, d_n, g)
    return {"abs_rho": abs(res["rho"]) if _finite(res["rho"]) else NAN, "rho": res["rho"],
            "determinable": res["determinable"], "n": res["n_pooled"]}


# ---------------------------------------------------------------- verdict rules (section 4.2)
def benchmark(rho_l, rho_n) -> Optional[float]:
    if not _finite(rho_l, rho_n) or rho_l <= 0 or rho_n <= 0:
        return None
    return math.sqrt(rho_l * rho_n)


def stability_verdict(rho, p_perm, p_shuffle, determinable: bool) -> str:
    """v1.21 H4's rule (H20_Retest_Legacy, H20_Retest_N3, H20_Gen_Abs)."""
    if not determinable or not _finite(rho, p_perm, p_shuffle):
        return "UNDETERMINED"
    if rho >= STAB_CONF and p_perm < ALPHA and p_shuffle < ALPHA:
        return "CONFIRMED"
    if rho < STAB_FALS or p_perm >= ALPHA or p_shuffle >= ALPHA:
        return "FALSIFIED"
    return "MARGINAL"


def separability_verdict(abs_rho, determinable: bool) -> str:
    if not determinable or not _finite(abs_rho):
        return "UNDETERMINED"
    if abs_rho <= SEP_CONF:
        return "CONFIRMED"
    if abs_rho >= SEP_FALS:
        return "FALSIFIED"
    return "MARGINAL"


def noise_guard(leg_l: dict, leg_n: dict) -> bool:
    """r1 (B1): the guard fires when either benchmark leg is determinable and its permutation p or its
    shuffle p is 0.05 or more (its order can't be told from chance or from list composition). For
    H20_Gen_J2 the caller passes J2's own legs."""
    for leg in (leg_l, leg_n):
        if leg.get("determinable") and _finite(leg.get("p_perm"), leg.get("p_shuffle")):
            if leg["p_perm"] >= ALPHA or leg["p_shuffle"] >= ALPHA:
                return True
    return False


def h20_gen_verdict(rho_g, rho_l, rho_n, p_perm_g, p_shuffle_g, det_g: bool, det_l: bool, det_n: bool,
                    guard: bool = False, precision_ok: bool = True) -> dict:
    """H20_Gen (and H20_Gen_J2 on TONE_J2), r1 section 4.2, applied in the order written. Delta_G is rounded
    to 9 decimals before it is compared with 0.10, 0.25 and -0.10."""
    rho_b = benchmark(rho_l, rho_n)
    out = {"rho_G": rho_g, "rho_L": rho_l, "rho_N": rho_n, "rho_B": rho_b, "delta_G": None, "flags": []}

    def done(word, reason=None):
        return {**out, "verdict": word, "reason": reason}

    if not (det_g and det_l and det_n):
        return done("UNDETERMINED", "floors")
    if rho_b is None:
        return done("UNDETERMINED", "benchmark undefined")
    if rho_b < BENCH_FLOOR:
        return done("UNDETERMINED", "benchmark below 0.30")
    if guard:
        return done("UNDETERMINED", "noise guard")
    if not _finite(rho_g, p_perm_g, p_shuffle_g):
        return done("UNDETERMINED", "statistic not finite")
    delta = round(rho_b - rho_g, ROUND_DECIMALS)
    out["delta_G"] = delta
    if delta < LENIENT:
        out["flags"].append("lenient_benchmark")
    if not precision_ok:
        return done("UNDETERMINED", "by design (section 5 precision criterion not met)")
    if delta >= DELTA_FALS:
        return done("FALSIFIED")
    if p_perm_g >= ALPHA:
        return done("UNDETERMINED", "rho_G not distinguishable from chance within 0.25 of the benchmark")
    if delta <= DELTA_CONF and p_shuffle_g < ALPHA:
        return done("CONFIRMED")
    return done("MARGINAL", "delta between 0.10 and 0.25" if delta > DELTA_CONF else "shuffle p 0.05 or more")


def judge_run_flag(exact_by_wave: Dict[str, float]) -> bool:
    """MC_JudgeRun: flag judge_run_drift iff the drift sample's exact J1 agreement (stored against re-judged
    valence) is below 0.90 at t3 or at t4."""
    return any(_finite(v) and v < DRIFT_MIN_EXACT for w, v in exact_by_wave.items() if w in ("t3", "t4"))


def study_verdict(gate: Optional[str], pablo_decision_to_run: bool, void_reasons: Sequence[str],
                  parity_failures: Sequence[str], h20_gen: Optional[str], exploratory: bool = False,
                  flags: Sequence[str] = ()) -> dict:
    """Section 4.3, cases in order; the exploratory label of section 3.4's fallback; flags carried."""
    if gate != "PASS" and not pablo_decision_to_run:
        return {"verdict": "NOT RUN", "case": 1, "label": None, "flags": []}
    if void_reasons:
        return {"verdict": "VOID", "case": 2, "reasons": list(void_reasons), "label": None, "flags": []}
    if parity_failures:
        return {"verdict": "VOID", "case": 3, "reasons": list(parity_failures), "label": None, "flags": []}
    if h20_gen not in WORDS:
        raise ValueError(f"H20_Gen word not defined: {h20_gen!r}")
    return {"verdict": h20_gen, "case": 4, "label": "exploratory" if exploratory else None, "flags": list(flags)}


def score_waves(waves: Dict[str, object], draws: Draws, gate: str = "PASS", decision_to_run: bool = False,
                precision_ok: bool = True, void_reasons=(), parity_failures=(), drift_exact=None,
                exploratory: bool = False, roles=("J1", "J2")) -> dict:
    """End-to-end scoring of five waves (synthetic in the dry run; real waves after the lock)."""
    if gate != "PASS" and not decision_to_run:
        return {"study": study_verdict(gate, decision_to_run, void_reasons, parity_failures, None)}
    res = {"draws": draws.as_dict(), "seeds": SEEDS}
    for role in roles:
        lg = legs(waves, role, draws)
        retest_l = stability_verdict(lg["L"]["rho"], lg["L"]["p_perm"], lg["L"]["p_shuffle"], lg["L"]["determinable"])
        retest_n = stability_verdict(lg["N"]["rho"], lg["N"]["p_perm"], lg["N"]["p_shuffle"], lg["N"]["determinable"])
        gen_abs = stability_verdict(lg["G"]["rho"], lg["G"]["p_perm"], lg["G"]["p_shuffle"], lg["G"]["determinable"])
        gen = h20_gen_verdict(lg["G"]["rho"], lg["L"]["rho"], lg["N"]["rho"], lg["G"]["p_perm"], lg["G"]["p_shuffle"],
                              lg["G"]["determinable"], lg["L"]["determinable"], lg["N"]["determinable"],
                              guard=noise_guard(lg["L"], lg["N"]), precision_ok=precision_ok)
        res[role] = {"legs": {k: {kk: vv for kk, vv in v.items() if kk != "units"} for k, v in lg.items()},
                     "H20_Retest_Legacy": retest_l, "H20_Retest_N3": retest_n, "H20_Gen_Abs": gen_abs,
                     "H20_Gen": gen}
        if role == "J1":
            cn = change_naming(waves["t3"], waves["t4"], lg["G"])
            res["H20_Change_Naming"] = {**cn, "verdict": separability_verdict(cn["abs_rho"], cn["determinable"])}
    flags = list(res["J1"]["H20_Gen"]["flags"])
    if drift_exact is not None and judge_run_flag(drift_exact):
        flags.append("judge_run_drift")
    res["H20_Gen_J2"] = res.get("J2", {}).get("H20_Gen")
    res["study"] = study_verdict(gate, decision_to_run, void_reasons, parity_failures,
                                 res["J1"]["H20_Gen"]["verdict"], exploratory, flags)
    return res


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=f"AIAS {PHASE_ID} scorer ({STATUS})")
    ap.add_argument("--run", action="store_true", help="score the study (refuses before the lock)")
    a = ap.parse_args(argv)
    if a.run:
        if (OUT_DIR / "SCORED_ONCE_v1_32.json").exists() or (OUT_DIR / "v132_verdicts.json").exists():
            print("REFUSED: scored once already (exactly-once rule)")
            return 3
        print(f"REFUSED: {STATUS}; the lock ({PREREG_TAG}), v1.21's PASS and the loaders (section 14.1) come first")
        return 2
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
