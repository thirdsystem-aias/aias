"""v1.32 DRAFT r1b: precision simulation (section 5). Synthetic valences on the REAL answer structure.
No judgement, valence or score is read; no network; no model call.

Structure (r1b, R3): which brands each answer names, read from the unit tables' structural columns only
(block, wave, category, brand, answer_id, model, judged): t1 to t3 from
osf/methodology/v1_11/prereg/units_v1_11.csv (F block), t4 from v1.15's units_v1_15.csv (git show of branch
v1.15); judged windows only, so t4's cap is kept; t5 takes t4's structure (t5's doesn't exist before v1.21's U0).

Valences (fixed now, r1b R1): per category a latent legacy order a_b ~ N(0, 1) over the brands named at any
wave and an N3 order b = gen_corr * a + sqrt(1 - gen_corr^2) * e; per wave a drift N(0, DRIFT) per brand; at t2
and t5 an extra retest drift N(0, retest_drift); one judge-run offset vector N(0, judge_sd) per run id (t1 to t3
one run, t4 a second, t5 a third), unscaled (r1b R2); a uniform shift at t4 and t5; an answer register
N(0, REGISTER) shared by the answer's brands; J1 valence = clip(rint(SCALE * latent + register + offset + shift
+ NOISE * N(0, 1)), -2, 2); J2 = J1 moved by one step with probability J2_FLIP.

Each world is scored by score_v1_32 (J1). Per scenario: shares of H20_Gen's words over all worlds and over the
worlds whose t4 -> t5 leg meets v1.21 H4's rule (selection on PASS); medians of rho_L, rho_N, rho_G, rho_B,
delta_G and the legs' unit counts (r1b R1); A1 to A3 of section 5 judged on the PASS-selected worlds. Seed
132300 + world index. Full run: --worlds 200 --perm 499 --shuffle 499. The output file is rewritten after
every scenario ("complete": false until the end).
"""
import argparse
import csv
import hashlib
import io
import json
import math
import subprocess
import sys
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))
import score_v1_32 as M  # noqa: E402

SCALE, NOISE, DRIFT, REGISTER, J2_FLIP = 1.2, 0.6, 0.15, 0.5, 0.15
UNITS_T1_T3 = ROOT / "osf/methodology/v1_11/prereg/units_v1_11.csv"
UNITS_T4 = ("v1.15", "osf/methodology/v1_15/prereg/units_v1_15.csv")
STRUCT_COLS = ("block", "wave", "category", "brand", "answer_id", "model", "judged")
RUN_ID = {"t1": 0, "t2": 0, "t3": 0, "t4": 1, "t5": 2}
SCENARIOS = {   # name: (gen_corr, retest_drift, judge_sd, shift)
    "S1_no_effect": (1.0, 0.0, 0.0, 0.0),
    "S2_effect_085": (0.85, 0.0, 0.0, 0.0),
    "S3_effect_070": (0.70, 0.0, 0.0, 0.0),
    "S4_effect_050": (0.50, 0.0, 0.0, 0.0),
    "S5_retest_drift": (1.0, 0.4, 0.0, 0.0),
    "S6_judge_run_offset": (1.0, 0.0, 0.3, 0.0),
    "S7_judge_offset_effect_070": (0.70, 0.0, 0.3, 0.0),
    "S8_uniform_shift": (1.0, 0.0, 0.0, 0.5),
}
ACCEPT = {"A1": ("S1_no_effect", "CONFIRMED", ">=", 0.60), "A1f": ("S1_no_effect", "FALSIFIED", "<=", 0.10),
          "A2": ("S4_effect_050", "FALSIFIED", ">=", 0.50), "A2c": ("S4_effect_050", "CONFIRMED", "<=", 0.10),
          "A3": ("S3_effect_070", "CONFIRMED", "<=", 0.25)}


def _struct_rows(text_stream):
    csv.field_size_limit(10 ** 9)
    for r in csv.DictReader(text_stream):
        if r["block"] == "F" and r["judged"] == "1":
            yield {k: r[k] for k in STRUCT_COLS}


def load_structure():
    """{wave: {category: [(answer_id, model, (brand, ...)), ...]}} from structural columns only."""
    src = {}
    with open(UNITS_T1_T3, newline="", encoding="utf-8") as fh:
        rows = list(_struct_rows(fh))
    src["units_v1_11.csv"] = hashlib.sha256(UNITS_T1_T3.read_bytes()).hexdigest()
    t4 = subprocess.run(["git", "-C", str(ROOT), "show", f"{UNITS_T4[0]}:{UNITS_T4[1]}"],
                        capture_output=True, check=True).stdout
    src["units_v1_15.csv"] = hashlib.sha256(t4).hexdigest()
    rows += list(_struct_rows(io.StringIO(t4.decode("utf-8"))))
    by = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    model_of = {}
    for r in rows:
        by[r["wave"]][r["category"]][r["answer_id"]].append(r["brand"])
        model_of[r["answer_id"]] = r["model"]
    st = {w: {c: [(a, model_of[a], tuple(sorted(bs))) for a, bs in sorted(ans.items())]
              for c, ans in sorted(cats.items())} for w, cats in by.items()}
    st["t5"] = {c: [(a.replace("t4", "t5", 1) + "#t5", m, bs) for a, m, bs in lst] for c, lst in st["t4"].items()}
    return st, src


def world(st, seed, gen_corr, retest_drift, judge_sd, shift):
    rng = np.random.default_rng(seed)
    waves = {}
    lat = {}
    for c in sorted(st["t1"]):
        brands = sorted({b for w in st for _, _, bs in st[w].get(c, []) for b in bs})
        a = rng.normal(size=len(brands))
        e = rng.normal(size=len(brands))
        lat[c] = (brands, a, gen_corr * a + math.sqrt(max(0.0, 1 - gen_corr ** 2)) * e)
    offsets = {}
    for run in (0, 1, 2):   # one vector per judge run (r1b R2), unscaled
        offsets[run] = {c: rng.normal(scale=judge_sd, size=len(lat[c][0])) if judge_sd else np.zeros(len(lat[c][0]))
                        for c in lat}
    for w in ("t1", "t2", "t3", "t4", "t5"):
        rows = []
        for c, lst in st[w].items():
            brands, a, b = lat[c]
            base = (a if w in ("t1", "t2", "t3") else b) + rng.normal(scale=DRIFT, size=len(brands))
            if retest_drift and w in ("t2", "t5"):
                base = base + rng.normal(scale=retest_drift, size=len(brands))
            idx = {br: i for i, br in enumerate(brands)}
            off = offsets[RUN_ID[w]][c]
            sh = shift if w in ("t4", "t5") else 0.0
            for aid, model, bs in lst:
                reg = rng.normal(scale=REGISTER)
                for br in bs:
                    i = idx[br]
                    v1 = int(np.clip(np.rint(SCALE * base[i] + reg + off[i] + sh + NOISE * rng.normal()), -2, 2))
                    v2 = int(np.clip(v1 + (rng.choice([-1, 1]) if rng.random() < J2_FLIP else 0), -2, 2))
                    j = lambda v: {"status": M.T.VALID, "refers": True, "evaluative": v != 0, "valence": v}  # noqa: E731
                    rows.append({"unit_id": f"{aid}|{br}", "wave": w, "category": c, "brand": br,
                                 "answer_id": f"{w}:{aid}", "model": model, "J1": j(v1), "J2": j(v2)})
        waves[w] = M.T.Wave(w, rows)
    return waves


def _median(xs):
    xs = [x for x in xs if x is not None and isinstance(x, (int, float)) and math.isfinite(x)]
    return float(np.median(xs)) if xs else None


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--worlds", type=int, default=200)
    ap.add_argument("--perm", type=int, default=499)
    ap.add_argument("--shuffle", type=int, default=499)
    ap.add_argument("--scenarios", nargs="*", default=list(SCENARIOS))
    ap.add_argument("--out", default=str(HERE.parent / "dryrun" / "precision_v1_32.json"))
    a = ap.parse_args(argv)
    draws = M.Draws(perm=a.perm, shuffle=a.shuffle, boot=0)
    st, src = load_structure()
    me = Path(__file__).resolve()
    out = {"status": "SYNTHETIC valences on the real answer structure (section 5)", "complete": False,
           "started_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "script_sha256": hashlib.sha256(me.read_bytes()).hexdigest(),
           "scorer_sha256": hashlib.sha256((HERE / "score_v1_32.py").read_bytes()).hexdigest(),
           "structure_sources_sha256": src, "worlds": a.worlds, "draws": draws.as_dict(),
           "settings": {"scale": SCALE, "noise": NOISE, "drift": DRIFT, "register": REGISTER, "j2_flip": J2_FLIP},
           "answers_per_wave": {w: sum(len(v) for v in st[w].values()) for w in st}, "scenarios": {}}
    outp = Path(a.out)
    outp.parent.mkdir(parents=True, exist_ok=True)
    for name in a.scenarios:
        t0 = time.time()
        recs = []
        for i in range(a.worlds):
            res = M.score_waves(world(st, M.SEEDS["precision_sim"] + i, *SCENARIOS[name]), draws, roles=("J1",))
            g, lg = res["J1"]["H20_Gen"], res["J1"]["legs"]
            recs.append({"word": g["verdict"], "pass": res["J1"]["H20_Retest_N3"] == "CONFIRMED",
                         "rho_L": lg["L"]["rho"], "rho_N": lg["N"]["rho"], "rho_G": lg["G"]["rho"],
                         "rho_B": g["rho_B"], "delta_G": g["delta_G"],
                         "n_L": lg["L"]["n"], "n_N": lg["N"]["n"], "n_G": lg["G"]["n"]})
        share = lambda rs: {k: (sum(r["word"] == k for r in rs) / len(rs) if rs else None) for k in M.WORDS}  # noqa: E731
        sel = [r for r in recs if r["pass"]]
        out["scenarios"][name] = {
            "params": dict(zip(("gen_corr", "retest_drift", "judge_sd", "shift"), SCENARIOS[name])),
            "all": share(recs), "pass_selected": share(sel), "n_pass": len(sel),
            "medians_all": {k: _median([r[k] for r in recs]) for k in ("rho_L", "rho_N", "rho_G", "rho_B", "delta_G", "n_L", "n_N", "n_G")},
            "medians_pass_selected": {k: _median([r[k] for r in sel]) for k in ("rho_L", "rho_N", "rho_G", "rho_B", "delta_G", "n_G")},
            "seconds": round(time.time() - t0, 1)}
        outp.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    acc = {}
    for k, (sc, word, op, thr) in ACCEPT.items():
        if sc in out["scenarios"]:
            v = out["scenarios"][sc]["pass_selected"][word]
            acc[k] = None if v is None else bool(v >= thr if op == ">=" else v <= thr)
    out["acceptance"] = acc
    out["criterion_met"] = all(acc.get(k) is True for k in ACCEPT) if len(acc) == len(ACCEPT) else None
    out["complete"] = True
    out["finished_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    outp.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"acceptance": acc, "criterion_met": out["criterion_met"]}, indent=2))


if __name__ == "__main__":
    main()
