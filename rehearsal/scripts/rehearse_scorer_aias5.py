"""AIAS 5.0 rehearsal, step 1: a SYNTHETIC stand-in for the release scorer. SYNTHETIC inputs only.

There is no AIAS 5.0 release pre-registration yet (STILL_NEEDS_aias_5_0.md row 13: "not drafted"; draft ~Mon 12/21,
lock ~Tue 1/5, proposed) and so no release scorer. This script is NOT that scorer and its rules are NOT the release's
rules. It exists so the rest of the ship chain (data lock -> charts -> paper -> report -> site) can be rehearsed on
outputs with a plausible shape. Every rule below that a pre-registration will fix is marked STAND-IN; the 5.0
pre-registration replaces all of them, and the 5.0 scorer is then forked from osf/aias_4_0/scripts/score_aias_4_0.py
(the 4.0 scorer's calibration and dissociation are the N -> N+1 pattern 5.0 repeats with one more part).

Values: generated from a seed. The 112 unit KEYS (substrate, brand) are the real registry keys, read from the v1.22
rehearsal's synthetic G*_t5 file (as rehearse_scorer_aias4.py does); every score is generated. Nothing reads a
programme score.

Cases (AIAS 4.0 outcome x the third part), one per branch the release can take:
  G5  GB = PASS, 4.0 = Grounding; v1.21 PASS -> 5.0 adds Sentiment            (five scores: P C Cov G S)
  G4  GB = PASS, 4.0 = Grounding; v1.21 not PASS -> no third part               (four scores: P C Cov G)
  F5  GB not PASS, 4.0 = Sentiment (Feb 19 slot); Grounding passes later        (five scores: P C Cov S G)
  F4  GB not PASS, 4.0 = Sentiment; Grounding never passes -> no third part     (four scores: P C Cov S)
  N3  neither passes: no AIAS 4.0 at all                                        (three scores: P C Cov)

  python3 rehearse_scorer_aias5.py CASE OUT_DIR [--seed N] [--share S] [--perms N]
"""
import argparse
import csv
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

HERE = Path(__file__).resolve()
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "papers/aias_5_0"))
import sources_aias5 as SRC  # noqa: E402

V122_REH = HERE.parents[3] / "v1.22-pipeline/osf/methodology/v1_22/rehearsal/out"
NAMES = {"P": "Presence", "C": "Consistency", "Cov": "Coverage", "G": "Grounding", "S": "Sentiment"}
CASES = {
    "G5": {"aias4": "G", "part5": "S", "gb": "PASS", "v121": "PASS"},
    "G4": {"aias4": "G", "part5": None, "gb": "PASS", "v121": "FAIL"},
    "F5": {"aias4": "S", "part5": "G", "gb": "FAIL at Stage 1; PASS later [OPEN: no later Grounding gate is "
                                            "registered]", "v121": "PASS"},
    "F4": {"aias4": "S", "part5": None, "gb": "FAIL", "v121": "PASS"},
    "N3": {"aias4": None, "part5": None, "gb": "FAIL", "v121": "FAIL"},
}
RATED_SHARE = {"P": 1.0, "C": 0.97, "Cov": 0.9, "G": 0.75, "S": 0.85}     # STAND-IN shares of brands rated
LOAD = {"P": 1.0, "C": 0.6, "Cov": 0.3, "G": 0.25, "S": 0.15}            # STAND-IN loading on the size factor
CONF = float(SRC.resolve("cov.band.conf"))                                 # 0.30, Paper A band (separate)
FALS = 0.50                                                                # STAND-IN (4.0 reads a.band.fals)
BAR_CONF, BAR_FALS = float(SRC.resolve("t5.bar.conf")), float(SRC.resolve("t5.bar.fals"))
K2 = float(SRC.resolve("z.nocomp.k2"))                                     # AIAS 2.0 no-composite line


def real_keys():
    with open(V122_REH / "PASS/stage1/g_star_t5_v1_22.csv", newline="", encoding="utf-8") as f:
        return [(r["substrate"], r["brand"]) for r in csv.DictReader(f)]


def generate(keys, parts, rng, share, t6_noise=0.55, new_load=None):
    """t4, t5, t6 scores per unit and part (None = not rated), plus a v0.43-like search change. SYNTHETIC."""
    n = len(keys)
    z = rng.normal(size=n)
    base = {}
    for p in parts:
        lam = min(LOAD[p] * share, 0.98) if p != "P" else 1.0
        if new_load is not None and p == parts[-1]:
            lam = new_load
        base[p] = lam * z + np.sqrt(max(1 - lam ** 2, 0.05)) * rng.normal(size=n)
    rated = {p: rng.uniform(size=n) < RATED_SHARE[p] for p in parts}
    waves = {}
    for w, noise in (("t4", 0.0), ("t5", 0.30), ("t6", t6_noise)):
        waves[w] = {}
        for p in parts:
            x = base[p] + noise * rng.normal(size=n)
            sc = np.clip(50 + 18 * x, 0, 100)
            waves[w][p] = [float(round(v, 4)) if r else None for v, r in zip(sc, rated[p])]
    search = (0.25 * z + rng.normal(size=n)).round(4).tolist()
    return waves, search


def rho_w(keys, x, y, min_n=4):
    """STAND-IN: within-category Spearman, weighted by n (the programme's rho_w shape, not its locked code)."""
    by = {}
    for (c, _), a, b in zip(keys, x, y):
        if a is not None and b is not None:
            by.setdefault(c, []).append((a, b))
    num = den = 0
    per = {}
    for c, ab in sorted(by.items()):
        if len(ab) < min_n:
            continue
        r = spearmanr([a for a, _ in ab], [b for _, b in ab]).statistic
        if np.isfinite(r):
            per[c] = {"rho": round(float(r), 4), "n": len(ab)}
            num += len(ab) * r
            den += len(ab)
    return {"rho": round(num / den, 4) if den else None, "n": den, "by_category": per}


def cat_rank(keys, x):
    """Within-category percentile rank (0..1); None stays None."""
    out = [None] * len(x)
    by = {}
    for i, ((c, _), v) in enumerate(zip(keys, x)):
        if v is not None:
            by.setdefault(c, []).append(i)
    for c, idx in by.items():
        vals = np.array([x[i] for i in idx])
        rk = (np.argsort(np.argsort(vals)) + 0.5) / len(idx)
        for i, r in zip(idx, rk):
            out[i] = float(r)
    return out


def shrink(keys, x, k=0.7):
    by = {}
    for (c, _), v in zip(keys, x):
        if v is not None:
            by.setdefault(c, []).append(v)
    m = {c: float(np.mean(v)) for c, v in by.items()}
    return [None if v is None else k * v + (1 - k) * m[c] for (c, _), v in zip(keys, x)]


def composite(keys, sc, parts, new, rule, form):
    x = dict(sc)
    if rule == "SHRINK":
        x[new] = shrink(keys, sc[new])
    r = {p: cat_rank(keys, x[p]) for p in parts}
    out = []
    for i in range(len(keys)):
        vals = [r[p][i] for p in parts]
        if any(v is None for v in vals):
            out.append(None)
        elif form == "ADD":
            out.append(float(np.mean(vals)))
        else:
            out.append(float(vals[0] * np.mean(vals[1:])))
    return out


def calibration(keys, waves, parts):
    new = parts[-1]
    rows = []
    for rule in ("FLOOR", "SHRINK"):
        for form in ("ADD", "MOD"):
            name = f"{form}{len(parts)} | {NAMES[new]} {rule}"
            d = {w: rho_w(keys, composite(keys, waves[w], parts, new, rule, form), waves[w]["P"])
                 for w in ("t4", "t5", "t6")}
            rows.append({"candidate": name, "rho_A_P_t4": d["t4"]["rho"], "rho_A_P_t5": d["t5"]["rho"],
                         "rho_A_P_t6": d["t6"]["rho"], "n_t4": d["t4"]["n"],
                         "below_line_discovery": bool(d["t4"]["rho"] < K2 and d["t5"]["rho"] < K2),
                         "below_line_confirmation": bool(d["t6"]["rho"] < K2)})
    ok = [r for r in rows if r["below_line_discovery"] and r["below_line_confirmation"]]
    sel = min(ok, key=lambda r: r["rho_A_P_t4"]) if ok else None
    return {"SYNTHETIC": True, "rule": "STAND-IN: adopted iff a candidate stays below the AIAS 2.0 line on t4, t5 "
            "(discovery) and t6 (confirmation); lowest t4 value selected. The 5.0 pre-registration fixes the real rule.",
            "line_K2": K2, "candidates": rows,
            "composite": {"verdict": "ADOPTED" if sel else "NOT ADOPTED", "selected": sel["candidate"] if sel else None,
                          "rho_A_P": sel["rho_A_P_t4"] if sel else min(r["rho_A_P_t4"] for r in rows)}}


def r2_adj(y, X):
    X1 = np.column_stack([np.ones(len(y)), X])
    beta, *_ = np.linalg.lstsq(X1, y, rcond=None)
    res = y - X1 @ beta
    r2 = 1 - res.var() / y.var()
    n, k = X.shape
    return 1 - (1 - r2) * (n - 1) / (n - k - 1)


def dissociation(keys, sc, parts, perms, rng):
    new = parts[-1]
    joint = [i for i in range(len(keys)) if all(sc[p][i] is not None for p in parts)]
    jk = [keys[i] for i in joint]
    js = {p: [sc[p][i] for i in joint] for p in parts}
    pairs = []
    for a in range(len(parts)):
        for b in range(a + 1, len(parts)):
            d = rho_w(jk, js[parts[a]], js[parts[b]])
            r = d["rho"]
            word = "CONFIRMED" if abs(r) <= CONF else "FALSIFIED" if abs(r) >= FALS else "MARGINAL"
            pairs.append({"a": parts[a], "b": parts[b], "rho_w": r, "n": d["n"], "separate": word})
    rk = {p: np.array(cat_rank(jk, js[p])) for p in parts}
    y, X = rk[new], np.column_stack([rk[p] for p in parts[:-1]])
    obs = r2_adj(y, X)
    null = np.array([r2_adj(rng.permutation(y), X) for _ in range(perms)])
    p_perm = float((1 + (null >= obs).sum()) / (perms + 1))
    mine = [p for p in pairs if new in (p["a"], p["b"])]
    words = {p["separate"] for p in mine}
    verdict = "FALSIFIED" if "FALSIFIED" in words else "MARGINAL" if "MARGINAL" in words else "CONFIRMED"
    return {"SYNTHETIC": True, "rule": "STAND-IN: the new part is separate when every pair with it sits at |rho_w| <= "
            f"{CONF} (Paper A band); FALSIFIED at >= {FALS}; joint R_adj descriptive. The 5.0 pre-registration fixes "
            "the real rule.", "new_part": new, "n_joint": len(joint), "pairs": pairs,
            "joint": {"R_adj": round(float(obs), 4), "p_perm": round(p_perm, 4), "perms": perms},
            "verdict": verdict}


def stability(keys, waves, parts):
    def word(r):
        return "CONFIRMED" if r >= BAR_CONF else "FALSIFIED" if r < BAR_FALS else "MARGINAL"
    legs = {}
    for p in parts:
        d46, d45 = rho_w(keys, waves["t4"][p], waves["t6"][p]), rho_w(keys, waves["t4"][p], waves["t5"][p])
        legs[p] = {"rho_t4_t6": d46["rho"], "n": d46["n"], "rho_t4_t5": d45["rho"], "verdict": word(d46["rho"])}
    drift = "NOT DETECTED" if all(v["rho_t4_t6"] >= v["rho_t4_t5"] - 0.15 for v in legs.values()) else "DETECTED"
    return {"SYNTHETIC": True, "rule": f"STAND-IN for the t6 scorer: bars {BAR_CONF}/{BAR_FALS} (v0.45); drift = any "
            "leg losing more than 0.15 from t4->t5 to t4->t6. The t6 pre-registration fixes the real rule.",
            "legs": legs, "drift": drift}


def predictive(keys, sc, search, perms, rng):
    d = rho_w(keys, sc["P"], search)
    null = []
    for _ in range(min(perms, 500)):
        null.append(rho_w(keys, sc["P"], list(rng.permutation(search)))["rho"])
    p = float((1 + sum(x >= d["rho"] for x in null)) / (len(null) + 1))
    v = "CONFIRMED" if d["rho"] > 0 and p < 0.05 else "NOT CONFIRMED"
    return {"SYNTHETIC": True, "rule": "STAND-IN for v0.43 Stage 2 (its own locked scorer runs on the day)",
            "presence": {"rho_w": d["rho"], "n": d["n"], "p_perm": round(p, 4), "verdict": v},
            "points": [{"substrate": c, "brand": b, "P": x, "search_change": s}
                       for (c, b), x, s in zip(keys, sc["P"], search) if x is not None]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("case", choices=sorted(CASES))
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--seed", type=int, default=5)
    ap.add_argument("--share", type=float, default=1.0, help="STAND-IN: scales every part's load on size")
    ap.add_argument("--perms", type=int, default=2000)
    ap.add_argument("--new-load", type=float, default=None, help="STAND-IN: the new part's load on size")
    ap.add_argument("--t6-noise", type=float, default=0.55, help="STAND-IN: extra noise at t6 (drift scenarios)")
    a = ap.parse_args()
    case = CASES[a.case]
    parts = ["P", "C", "Cov"] + [p for p in (case["aias4"], case["part5"]) if p]
    rng = np.random.default_rng(a.seed)
    t0 = time.time()
    keys = real_keys()
    waves, search = generate(keys, parts, rng, a.share, a.t6_noise, a.new_load)
    od = a.out_dir / "outputs"
    od.mkdir(parents=True, exist_ok=True)
    meta = {"SYNTHETIC": True, "case": a.case, "seed": a.seed, "share": a.share, "parts": parts,
            "part_names": [NAMES[p] for p in parts], "aias4_part": NAMES.get(case["aias4"]),
            "part5": NAMES.get(case["part5"]), "gb": case["gb"], "v121_gate": case["v121"],
            "note": "SYNTHETIC rehearsal outputs (AIAS 5.0 lane, Mon 2026-11-30); NOT results; rules are STAND-INs"}
    docs = {"aias_5_0_meta.json": meta,
            "aias_5_0_calibration.json": calibration(keys, waves, parts) if len(parts) > 3 else
            {"SYNTHETIC": True, "skipped": "three scores: AIAS 3.0's calibration stands; nothing new to calibrate"},
            "aias_5_0_dissociation.json": dissociation(keys, waves["t4"], parts, a.perms, rng),
            "t6_stability_SYNTHETIC.json": stability(keys, waves, parts),
            "v43_stage2_SYNTHETIC.json": predictive(keys, waves["t4"], search, a.perms, rng)}
    for name, d in docs.items():
        (od / name).write_text(json.dumps(d, indent=1))
    with open(od / "units_SYNTHETIC.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["substrate", "brand"] + [f"{p}_{t}" for t in ("t4", "t5", "t6") for p in parts])
        for i, k in enumerate(keys):
            w.writerow(list(k) + ["" if waves[t][p][i] is None else waves[t][p][i]
                                  for t in ("t4", "t5", "t6") for p in parts])
    rec = {"case": a.case, "SYNTHETIC": True, "seconds": round(time.time() - t0, 1), "parts": parts,
           "composite": docs["aias_5_0_calibration.json"].get("composite"),
           "dissociation": docs["aias_5_0_dissociation.json"]["verdict"],
           "n_joint": docs["aias_5_0_dissociation.json"]["n_joint"],
           "stability": {p: v["verdict"] for p, v in docs["t6_stability_SYNTHETIC.json"]["legs"].items()},
           "predictive": docs["v43_stage2_SYNTHETIC.json"]["presence"]["verdict"]}
    (a.out_dir / "scorer_run.json").write_text(json.dumps(rec, indent=1))
    print(json.dumps(rec))


if __name__ == "__main__":
    main()
