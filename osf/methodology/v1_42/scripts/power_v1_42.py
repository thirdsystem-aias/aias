#!/usr/bin/env python3
"""power_v1_42.py -- what the bars mean for this sample, on made-up readers. Uses the program's codes as the frame of a made-up truth.

World: the program misses a share `miss` of true mentions and adds a share `add` of false ones. Misses come in clusters: half of
them fall on a tenth of the answers. The reader slips on a share `slip` of the mentions he sees and marks a stray brand at a tenth of that rate.
Needs the key. Writes prereg/power_v1_42.csv: how often each result comes out, for the whole sample and for each manuscript's part.
"""
import csv, sys
import numpy as np
import config_v1_42 as C
import score_v1_42 as S

K = S.load_key()
ids = [i for i, k in K["items"].items() if not k["repeat_of"]]
rng, SIMS, DRAWS = np.random.default_rng(C.SEED_POWER), int(sys.argv[1]) if len(sys.argv) > 1 else 300, 1000
prog = [len(S.norm(K["items"][i]["codes"]["printed"])) for i in ids]
size = [len(S.universe(K["items"][i], K["lists"])) for i in ids]
one = np.array([K["items"][i]["study"] == "v69" for i in ids])
W = np.array([K["items"][i]["weight"] for i in ids])
G = np.array([K["items"][i]["stratum"] for i in ids])
study = np.array([K["items"][i]["study"] for i in ids])


def world(miss, add, slip):
    X = np.zeros((len(ids), 4))
    bad = rng.random(len(ids)) < 0.1
    for j, (m, u) in enumerate(zip(prog, size)):
        q = min(1, miss * (5 if bad[j] else 0.5 / 0.9))
        if one[j]:                                      # one name: a miss or a slip is one mark on each side
            wrong = rng.random() < q + add * 0.2 + slip * 0.3
            X[j] = [0, 1, 1, u - 2] if wrong else [1, 0, 0, u - 1]
            continue
        false = rng.binomial(m, add)
        true = m - false
        lost = rng.binomial(max(true, 1), q / max(1e-9, 1 - q)) if q < 0.5 else rng.binomial(max(true, 1), 0.5)
        lost = min(lost, u - m)
        a = true - rng.binomial(true, slip)
        b = lost - rng.binomial(lost, slip) + (rng.random() < slip * 0.1 * m)
        c = m - a
        X[j] = [a, b, c, u - a - b - c]
    return X


rows = []
for miss, add, slip in [(0, 0, 0.01), (0.01, 0.005, 0.01), (0.02, 0.005, 0.01), (0.02, 0.01, 0.03), (0.035, 0.01, 0.01), (0.05, 0.01, 0.01), (0.08, 0.01, 0.01), (0.12, 0.01, 0.01), (0.2, 0.02, 0.01), (0.02, 0.01, 0.08)]:
    n = {p: dict.fromkeys(("MET", "BETWEEN", "NOT MET"), 0) for p in ("all", *S.PAPERS)}
    wide = []
    for s in range(SIMS):
        X = world(miss, add, slip)
        for p, ss in {"all": tuple(S.STUDY), **S.PAPERS}.items():
            i = np.isin(study, ss)
            r = S.compare(X[i], W[i], G[i], DRAWS, seed=s)
            n[p][S.verdict(r)] += 1
            if p == "all":
                wide.append(r["missed"]["hi"] - r["missed"]["lo"])
    for p in n:
        rows.append({"program_misses": miss, "program_adds": add, "reader_slips": slip, "part": p, **{k: round(v / SIMS, 3) for k, v in n[p].items()}, "median_width_missed": round(float(np.median(wide)), 3) if p == "all" else ""})
        print(rows[-1])
with open(C.PREREG / "power_v1_42.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
