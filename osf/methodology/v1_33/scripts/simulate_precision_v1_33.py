"""v1.33 DRAFT r1: precision and structure simulation on synthetic scores laid on t4's real answer structure.

Run from the repository root:
    nice -n 10 python3 osf/methodology/v1_33/scripts/simulate_precision_v1_33.py OUT.json [--quick]

Structure only from real data: the columns set, brand, answer_id, frame and judged of v1.15's t4 unit table
(`git show v1.15:osf/methodology/v1_15/prereg/units_v1_15.csv`, SHA-256 checked), so each synthetic answer names
the brands the real t4 answer named and was judged for. No text, question or judge column is read. t5's unit
table doesn't exist yet (v1.21's U0), so t4's structure stands in for both waves, with independent synthetic
scores at each wave. Scores: valence = clip(round(level + s * lean / 2 + noise_ch * e), -2, 2), s = +1 on the
culture channel and -1 on the quality channel. Seeds: world w of scenario k uses 133300 + 1000 * k + w.
Draws are lowered (recorded): 199 label-null and 99 shuffle draws, 199 structure nulls, 50 gap references.
The label null is drawn only when the guard passes and R_T >= 0.20, and the shuffle only when the label p is
below .05, because otherwise the verdict can't be CONFIRMED (the verdict is unchanged by the shortcut).
"""
import csv
import hashlib
import io
import json
import math
import subprocess
import sys
import time
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score_v1_33 as M  # noqa: E402

UNITS_REF, UNITS_PATH = "v1.15", "osf/methodology/v1_15/prereg/units_v1_15.csv"
UNITS_SHA = "2fb080fb982256265657244938a0c9c3e2eda09115f20ea3394b1b03bfa6e1ce"
N_LABEL, N_SHUFFLE, N_NULL_STRUCT, GAP_REFS_SIM = 199, 99, 199, 50
KEEP = ("set", "brand", "answer_id", "frame", "judged")


def load_structure():
    data = subprocess.run(["git", "-C", str(M.ROOT), "show", f"{UNITS_REF}:{UNITS_PATH}"],
                          capture_output=True, check=True).stdout
    if hashlib.sha256(data).hexdigest() != UNITS_SHA:
        raise M.Halt("units_v1_15.csv SHA-256 differs")
    csv.field_size_limit(10**9)
    cmap = M.load_channel_map()
    answers = defaultdict(lambda: defaultdict(list))        # cat -> answer_id -> [brands judged]
    channel, frame = {}, {}
    for r in csv.DictReader(io.StringIO(data.decode("utf-8"))):
        r = {k: r[k] for k in KEEP}                          # structural columns only
        if r["judged"] not in ("1", "True", "true"):
            continue
        cat = r["set"].split()[-1]
        answers[cat][r["answer_id"]].append(r["brand"])
        channel[r["answer_id"]] = M.channel_of(cmap, cat, r["frame"])
        frame[r["answer_id"]] = r["frame"]
    return {c: dict(a) for c, a in answers.items()}, channel, frame


STRUCT = None


def _init():
    global STRUCT
    STRUCT = load_structure()
    M._v121()


def make_wave(seed, wave, level, lean, nq, nc):
    T = M._v121()
    answers, channel, _ = STRUCT
    rng = np.random.default_rng(seed)
    rows, ach = [], {}
    for cat in sorted(answers):
        for aid in sorted(answers[cat]):
            ch = channel[aid]
            sid = f"{wave}|{aid}"
            ach[sid] = ch
            s, nz = (0.5, nc) if ch == "C" else (-0.5, nq)
            for b in sorted(set(answers[cat][aid])):
                x = level[(cat, b)] + s * lean[(cat, b)] + nz * rng.standard_normal()
                rows.append({"unit_id": f"{sid}|{b}", "wave": wave, "category": cat, "brand": b, "answer_id": sid,
                             "model": "m", "provider": "p",
                             "J1": {"status": T.VALID, "valence": int(np.clip(np.rint(x), -2, 2)),
                                    "evaluative": True, "refers": True}})
    return rows, ach


def latent(seed, level_sd, lean_sd, types=None):
    rng = np.random.default_rng(seed)
    answers = STRUCT[0]
    keys = sorted({(c, b) for c in answers for a in answers[c].values() for b in a})
    level = {k: float(level_sd * rng.standard_normal()) for k in keys}
    if types is not None:
        lean = {k: float(rng.choice(types)) for k in keys}
    else:
        lean = {k: float(lean_sd * rng.standard_normal()) for k in keys}
    return level, lean


def primary_world(args):
    k, w, sc = args
    seed = 133300 + 1000 * k + w
    level, lean = latent(seed, sc["level_sd"], sc["lean_sd"])
    lean5 = lean if sc.get("stable", True) else latent(seed + 500, sc["level_sd"], sc["lean_sd"])[1]
    r4, a4 = make_wave(seed + 1, "t4", level, lean, sc["nq"], sc["nc"])
    r5, a5 = make_wave(seed + 2, "t5", level, lean5, sc["nq"], sc["nc"])
    v4, v5 = M.channel_values(M.channel_comps(r4, a4)), M.channel_values(M.channel_comps(r5, a5))
    U = M.analysis_set({"t4": v4, "t5": v5}, ["t4", "t5"])
    st = M.r_t(v4, v5, U)
    p_lab = p_sh = math.nan
    guard = M._finite(st["rho_Q"], st["rho_C"]) and st["rho_Q"] >= M.LEVEL_GUARD and st["rho_C"] >= M.LEVEL_GUARD
    if st["determinable"] and guard and M._finite(st["R_T"]) and st["R_T"] >= M.LEAN_CONF:
        B4, B5 = M.banks(r4, a4), M.banks(r5, a5)
        p_lab, _ = M.label_null_p(B4, B5, U, st["R_T"], M.SEEDS["R_T_label"], N_LABEL)
        if p_lab < M.ALPHA:
            p_sh, _ = M.shuffle_null_p(B4, B5, U, st["R_T"], M.SEEDS["R_T_shuffle"], N_SHUFFLE)
    v = M.lean_replication_verdict(st["R_T"], p_lab, p_sh, st["rho_Q"], st["rho_C"], st["determinable"])
    # the same rule on r0's plain lean (no reliability weights), with the same two nulls, for comparison
    pl_lab = pl_sh = math.nan
    if st["determinable"] and guard and M._finite(st["R_T_plain"]) and st["R_T_plain"] >= M.LEAN_CONF:
        B4, B5 = M.banks(r4, a4), M.banks(r5, a5)
        pl_lab, _ = M.label_null_p(B4, B5, U, st["R_T_plain"], M.SEEDS["R_T_label"], N_LABEL, disattenuate=False)
        if pl_lab < M.ALPHA:
            pl_sh, _ = M.shuffle_null_p(B4, B5, U, st["R_T_plain"], M.SEEDS["R_T_shuffle"], N_SHUFFLE,
                                        disattenuate=False)
    v_plain = M.lean_replication_verdict(st["R_T_plain"], pl_lab, pl_sh, st["rho_Q"], st["rho_C"], st["determinable"])
    out = {"n": st["n"], "k_cats": st["n_categories"], "R_T": st["R_T"], "R_T_plain": st["R_T_plain"],
           "rho_Q": st["rho_Q"], "rho_C": st["rho_C"], "p_label": p_lab, "p_shuffle": p_sh, "verdict": v,
           "verdict_plain_lean": v_plain}
    if sc.get("floors"):
        for fl in (2, 6):
            v4f = M.channel_values(M.channel_comps(r4, a4), floor=fl)
            v5f = M.channel_values(M.channel_comps(r5, a5), floor=fl)
            out[f"n_floor{fl}"] = len(M.analysis_set({"t4": v4f, "t5": v5f}, ["t4", "t5"]))
    return k, out


def structure_world(args):
    k, w, sc = args
    seed = 133500 + 1000 * k + w
    level, lean = latent(seed, sc["level_sd"], sc["lean_sd"], sc.get("types"))
    r5, a5 = make_wave(seed + 2, "t5", level, lean, sc["nq"], sc["nc"])
    v5 = M.channel_values(M.channel_comps(r5, a5))
    rng = np.random.default_rng(seed + 99)
    P = {kk: level[kk] + 0.5 * float(rng.standard_normal()) for kk in level}
    out = {}
    for mach in M.MACHINERIES:
        sa = M.structure_arm(v5, P, n_null=N_NULL_STRUCT, refs=GAP_REFS_SIM, machinery=mach)
        f = sa.get("flags", {"I": False, "A": False, "R": False})
        out[mach] = {"n": sa["n"], "k": sa.get("k"), "cell": M.typology_cell("CONFIRMED", f["I"], f["A"], f["R"],
                                                                          sa["determinable"])}
    return k, out


def fold_entry_counts():
    """R_X: units per fold rated in both channels in both parts (t4's structure counted twice for the pooled
    waves; every judged window treated as valid; component condition ignored), with v1.11's entry floors."""
    answers, channel, frame = STRUCT
    cmap = M.load_channel_map()
    res = {}
    for f in (1, 2, 3):
        units = []
        for cat in sorted(answers):
            cnt = defaultdict(lambda: {"inQ": 0, "inC": 0, "outQ": 0, "outC": 0})
            for aid, brands in answers[cat].items():
                bs = set(brands)
                if len(bs) < 2:
                    continue
                part = "in" if M.fold_of(cmap, cat, frame[aid]) == f else "out"
                for b in bs:
                    cnt[b][part + channel[aid]] += 2                 # t4 and its t5 stand-in
            ok = [b for b, c in cnt.items() if c["inQ"] >= M.FOLD_FLOOR_IN and c["inC"] >= M.FOLD_FLOOR_IN
                  and c["outQ"] >= M.FOLD_FLOOR_OUT and c["outC"] >= M.FOLD_FLOOR_OUT]
            if len(ok) >= M.MIN_UNITS_PER_GROUP:
                units += [(cat, b) for b in ok]
        g = [c for c, _ in units]
        res[f"fold_{f}"] = {"units": len(units), "categories": len(set(g)),
                            "per_category": dict(sorted(Counter(g).items())), "enters": M.determinable(g)}
    return res


SCEN_PRIMARY = [
    ("N0_no_lean_equal_noise", {"level_sd": 1.0, "lean_sd": 0.0, "nq": 0.7, "nc": 0.7, "floors": True}, 1000),
    ("N1_no_lean_Q2.0_C0.4", {"level_sd": 1.0, "lean_sd": 0.0, "nq": 2.0, "nc": 0.4}, 1000),
    ("N2_no_lean_Q3.0_C0.3", {"level_sd": 1.0, "lean_sd": 0.0, "nq": 3.0, "nc": 0.3}, 1000),
    ("L1_lean_0.25", {"level_sd": 1.0, "lean_sd": 0.25, "nq": 0.7, "nc": 0.7}, 200),
    ("L2_lean_0.40", {"level_sd": 1.0, "lean_sd": 0.40, "nq": 0.7, "nc": 0.7}, 200),
    ("L3_lean_0.60", {"level_sd": 1.0, "lean_sd": 0.60, "nq": 0.7, "nc": 0.7}, 200),
    ("L2u_lean_0.40_Q2.0_C0.4", {"level_sd": 1.0, "lean_sd": 0.40, "nq": 2.0, "nc": 0.4}, 200),
]
SCEN_STRUCT = [
    ("S_continuous_lean", {"level_sd": 1.0, "lean_sd": 1.2, "nq": 0.7, "nc": 0.7}, 50),
    ("S_three_types", {"level_sd": 0.3, "lean_sd": 0.0, "types": [-2.4, 0.0, 2.4], "nq": 0.7, "nc": 0.7}, 50),
]


def summarise(rows):
    R = np.array([r["R_T"] for r in rows], float)
    Rp = np.array([r["R_T_plain"] for r in rows], float)
    vs = Counter(r["verdict"] for r in rows)
    vp = Counter(r["verdict_plain_lean"] for r in rows)
    fin = R[np.isfinite(R)]
    out = {"worlds": len(rows), "verdicts": dict(sorted(vs.items())),
           "CONFIRMED_share": vs.get("CONFIRMED", 0) / len(rows),
           "verdicts_plain_lean": dict(sorted(vp.items())),
           "CONFIRMED_share_plain_lean": vp.get("CONFIRMED", 0) / len(rows),
           "R_T_mean": float(np.nanmean(R)) if fin.size else None,
           "R_T_p10_p50_p90": [float(x) for x in np.nanpercentile(R, [10, 50, 90])] if fin.size else None,
           "R_T_plain_mean": float(np.nanmean(Rp)),
           "rho_Q_median": float(np.nanmedian([r["rho_Q"] for r in rows])),
           "rho_C_median": float(np.nanmedian([r["rho_C"] for r in rows])),
           "U_p10_p50_p90": [float(x) for x in np.percentile([r["n"] for r in rows], [10, 50, 90])]}
    for fl in (2, 6):
        key = f"n_floor{fl}"
        if key in rows[0]:
            out[f"U_floor{fl}_p10_p50_p90"] = [float(x) for x in np.percentile([r[key] for r in rows], [10, 50, 90])]
    return out


def main(out_path, quick=False):
    t0 = time.time()
    scale = 0.05 if quick else 1.0
    jobs = [(k, w, sc) for k, (_, sc, n) in enumerate(SCEN_PRIMARY) for w in range(max(2, int(n * scale)))]
    sjobs = [(k, w, sc) for k, (_, sc, n) in enumerate(SCEN_STRUCT) for w in range(max(2, int(n * scale)))]
    with Pool(4, initializer=_init) as pool:
        res = pool.map(primary_world, jobs, chunksize=4)
        sres = pool.map(structure_world, sjobs, chunksize=2)
    by = defaultdict(list)
    for k, o in res:
        by[k].append(o)
    sby = defaultdict(list)
    for k, o in sres:
        sby[k].append(o)
    rec = {"phase": M.PHASE_ID, "status": M.STATUS, "quick": quick,
           "scorer_sha256": hashlib.sha256((HERE / "score_v1_33.py").read_bytes()).hexdigest(),
           "simulator_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           "structure_source": {"ref": UNITS_REF, "path": UNITS_PATH, "sha256": UNITS_SHA, "columns": list(KEEP)},
           "draws": {"label": N_LABEL, "shuffle": N_SHUFFLE, "structure_nulls": N_NULL_STRUCT,
                     "gap_refs": GAP_REFS_SIM, "preregistered": False},
           "seeds": "primary world w of scenario k: 133300 + 1000k + w; structure: 133500 + 1000k + w",
           "primary": {}, "structure": {}}
    for k, (name, sc, _) in enumerate(SCEN_PRIMARY):
        rec["primary"][name] = {"params": sc, **summarise(by[k])}
    for k, (name, sc, _) in enumerate(SCEN_STRUCT):
        rows = sby[k]
        rec["structure"][name] = {"params": sc, "worlds": len(rows)}
        for mach in M.MACHINERIES:
            rec["structure"][name][mach] = {
                "k": dict(sorted(Counter(str(r[mach]["k"]) for r in rows).items())),
                "cells": dict(sorted(Counter(r[mach]["cell"] for r in rows).items())),
                "U_median": float(np.median([r[mach]["n"] for r in rows]))}
    _init()
    rec["R_X_folds"] = fold_entry_counts()
    rec["seconds"] = time.time() - t0
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    for name, v in rec["primary"].items():
        print(name, v["verdicts"], "plain:", v["verdicts_plain_lean"], "R_T mean", round(v["R_T_mean"], 3) if v["R_T_mean"] is not None else None,
              "plain", round(v["R_T_plain_mean"], 3), "rhoQ/C", round(v["rho_Q_median"], 3), round(v["rho_C_median"], 3),
              "U", v["U_p10_p50_p90"])
    for name, v in rec["structure"].items():
        print(name, {m: v[m]["cells"] for m in M.MACHINERIES})
    print("R_X folds", rec["R_X_folds"])
    print("seconds", round(rec["seconds"], 1))


if __name__ == "__main__":
    main(sys.argv[1], quick="--quick" in sys.argv)
