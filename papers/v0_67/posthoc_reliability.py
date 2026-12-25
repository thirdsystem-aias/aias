#!/usr/bin/env python3
"""After the result, without a verdict: where the registered reliability of naming (0.72) comes from, what it is for the brands of this study,
and what the share of the order would be at other values. Also the earlier link of naming and search, for the averaged score and for the naming rate.
posthoc_reliability.py STUDY_FOLDER --cars-wave4 F --cars-wave5 F --chains F --coded4 DIR --coded5 DIR --v043 VERDICTS.json
--coded4 is osf/v45/sensitivity/t4_SQ/coded (the corrected coding of v0.42, commit 47f17481), --coded5 is osf/v45/data/coded.
Writes posthoc_reliability.json beside this file.

The reliability is the relative generalizability coefficient of a brand's naming rate: brand variance over brand variance plus error, with the
models and the questions taken as samples. Variance components come from an analysis of variance on named / not named, runs within cells,
negative values set to zero."""
import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

sys.dont_write_bytecode = True
a = argparse.ArgumentParser()
a.add_argument("folder", type=Path)
for k in ("--cars-wave4", "--cars-wave5", "--chains", "--coded4", "--coded5", "--v043"):
    a.add_argument(k, required=True)
a = a.parse_args()
sys.path.insert(0, str(a.folder / "scripts"))
import score_brand_size as S  # noqa: E402

for k, f in (("cars_wave4", a.cars_wave4), ("cars_wave5", a.cars_wave5), ("chains", a.chains)):
    if S.sha256(f) != S.RAW[k]:
        sys.exit(f"refused: {k} is not the archived file")
CATS = {"v19": "headphones", "v20": "skincare", "v21": "cosmetics", "v22": "cars", "v23": "premium spirits"}


def coef(y, nr=None):
    """y: brands x models x questions x runs, 0 or 1. The mean squares come from projections, one axis at a time."""
    B, M, Q, N = y.shape
    c = y.mean(3)

    def part(keep):
        z = c
        for ax in range(3):
            m = z.mean(ax, keepdims=True)
            z = z - m if ax in keep else np.broadcast_to(m, z.shape)
        df = np.prod([(B, M, Q)[ax] - 1 for ax in keep])
        return N * float((z ** 2).sum()) / df
    e = float(((y - c[..., None]) ** 2).sum()) / (B * M * Q * (N - 1))
    b, bm, bq, bmq = part((0,)), part((0, 1)), part((0, 2)), part((0, 1, 2))
    pos = lambda v: max(0.0, v)      # noqa: E731
    vb, vbm, vbq, vbmq = pos((b - bm - bq + bmq) / (M * Q * N)), pos((bm - bmq) / (Q * N)), pos((bq - bmq) / (M * N)), pos((bmq - e) / N)
    err = vbm / M + vbq / Q + vbmq / (M * Q) + e / (M * Q * (nr or N))
    return vb / (vb + err) if vb + err else 0.0


def boot(y, seed=460001, n=4000):
    g = np.random.default_rng(seed)
    return S.pct(np.array([coef(y[g.integers(0, len(y), len(y))]) for _ in range(n)]))


def coded(folder, s):
    d = [r for r in csv.DictReader(open(Path(folder) / f"{s}_phase_b.csv", encoding="utf-8")) if r["condition"] == "S0"]
    ix = [sorted({r[k] for r in d}) for k in ("brand", "model", "probe_id", "run")]
    y = np.full([len(z) for z in ix], np.nan)
    for r in d:
        y[tuple(z.index(r[k]) for z, k in zip(ix, ("brand", "model", "probe_id", "run")))] = float(r["mentioned"])
    if np.isnan(y).any() or y.shape[1:] != (3, 6, 3):
        sys.exit(f"refused: {s} is not a full design")
    return y


out = {"status": "computed after the result, no verdict", "statistic": "relative generalizability coefficient of the naming rate, models and questions as samples; 95% interval from 4,000 draws of brands, seed 460001"}
for name, folder in (("v0.42, fourth wave", a.coded4), ("v0.45, fifth wave", a.coded5)):
    Y = {s: coded(folder, s) for s in CATS}
    g = {CATS[s]: {"n": len(y), "coefficient": coef(y), "ci95": boot(y)} for s, y in Y.items()}
    n = sum(q["n"] for q in g.values())
    out[name] = {"categories": g, "n": n, "pooled": sum(q["n"] * q["coefficient"] for q in g.values()) / n}

# the brands of this study, coded with its locked name lists
rows, units = S.complete(json.loads((a.folder / "v67_results.json").read_text())["unit_table"]), {u["unit_id"]: u for u in S.load_units()}


def cube(c, files, sub):
    ids = [r["unit_id"] for r in rows if r["category"] == c]
    A = [(w, q) for w, f in enumerate(files) for q in S.read_answers(f, sub)]
    m, fr = sorted({q["model_requested"] for _, q in A}), sorted({q["frame_id"] for _, q in A})
    R = sorted({(w, q["run"]) for w, q in A})
    y = np.full((len(ids), len(m), len(fr), len(R)), np.nan)
    for w, q in A:
        inc = S.inclusion([units[i] for i in ids], [q])
        y[:, m.index(q["model_requested"]), fr.index(q["frame_id"]), R.index((w, q["run"]))] = [inc[i]["all"] for i in ids]
    if np.isnan(y).any():
        sys.exit(f"refused: {c} is not a full design")
    own = {r["unit_id"]: r["inc_all"] for r in rows}
    if max(abs(y.mean((1, 2, 3)) - [own[i] for i in ids])) > 1e-9:
        sys.exit(f"refused: {c} does not give the naming rates of the results file")
    return ids, y


ids, car = cube("CAR", (a.cars_wave4, a.cars_wave5), "v22")
_, qsr = cube("QSR", (a.chains,), "QSR")
old = np.array([units[i]["scored_before"] == "1" for i in ids])
own = lambda y: {"n": len(y), "answers": int(np.prod(y.shape[1:])), "coefficient": coef(y), "ci95": boot(y)}      # noqa: E731
out["this study"] = {"cars": own(car), "cars, first collection": own(car[..., :3]), "cars, second collection": own(car[..., 3:]), "cars scored before": own(car[old]), "chains": own(qsr)}

# the share at other values. Sales at the registered 0.80 for the upper end.
r = json.loads((a.folder / "v67_results.json").read_text())


def share(z, rel):
    lo, hi = S.share_interval(*z["ci95"], rel)
    return {"estimate": min(1.0, z["rho"] ** 2 / rel), "interval": [lo, hi], "reading": S.rule_share(lo, hi)}


GRID = [round(.60 + .05 * i, 2) for i in range(7)] + [.72, .77]
out["share"] = {n: {f"{g:.2f}": share(z, g) for g in sorted(GRID)} for n, z in (("cars", r["question_1_cars"]), ("all brands", r["all_units"]["size"]))}
out["share"]["cars"]["lowest reliability that keeps the reading"] = r["question_1_cars"]["ci95"][1] ** 2 / (.5 * S.REL_SIZE)

# the earlier link of naming and search (v0.43): June 2026, ranks within category, pooled
u = json.loads(Path(a.v043).read_text())["unit_table"]
u = [q for q in u if q["L"] is not None and q["P"] is not None and q["pi"] is not None]


def link(k):
    A, B = [], []
    for s in sorted({q["sub"] for q in u}):
        g = [q for q in u if q["sub"] == s]
        for z, key in ((A, k), (B, "L")):
            v = rankdata([round(q[key], 9) for q in g])
            z.extend(v - v.mean())
    return float(np.dot(A, B) / (np.dot(A, A) * np.dot(B, B)) ** .5)


out["earlier link with search"] = {"n": len(u), "averaged score": link("P"), "naming rate": link("pi")}
(Path(__file__).resolve().parent / "posthoc_reliability.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(json.dumps(out, indent=1))
