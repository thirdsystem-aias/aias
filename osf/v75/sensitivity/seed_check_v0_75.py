"""How far does H_Typical's label depend on the seed? Fast version of the locked six_against_bank: same draws, same numbers.
  seed_check_v0_75.py CODED.csv PREREG_DIR        AFTER the result: 200 other seeds on the coded file. Prints how many give each label. Changes nothing."""
import csv
import json
import sys
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.stats import rankdata


def fast(six, bank, draws, seed):
    g, Y = np.random.default_rng(seed), [b.mean((2, 3)) for b in bank]
    ix = [np.empty((draws, y.shape[1]), int) for y in Y]
    for d in range(draws):
        for i, y in zip(ix, Y):
            i[d] = g.permutation(y.shape[1])
    cen = lambda x: (lambda r: r - r.mean(1, keepdims=True))(rankdata(np.round(x, 9), axis=1))
    P = np.concatenate([cen(y[:, i[:, :6]].mean(2).T) for y, i in zip(Y, ix)], 1)
    R = np.concatenate([cen(y[:, i[:, 6:]].mean(2).T) for y, i in zip(Y, ix)], 1)
    s = np.concatenate([cen(x.mean((1, 2, 3))[None]) for x in six], 1)
    n = lambda x: np.sqrt((x * x).sum(1))
    A, B = (P * R).sum(1) / (n(P) * n(R)), (s * R).sum(1) / (n(s) * n(R))
    return float(np.median(A) - np.median(B)), float((A < B - 1e-12).mean() + .5 * (np.abs(A - B) <= 1e-12).mean())


label = lambda loss, p: "C" if loss <= .05 and p >= .1 else "F" if loss > .05 and p < .025 else "M"


def spread(six, bank, n, first=297010):
    v = [fast(six, bank, 5000, s) for s in [first, *range(1, n)]]
    L, P, lab = [x[0] for x in v], [x[1] for x in v], [label(*x) for x in v]
    return {"loss": round(L[0], 4), "p": round(P[0], 4), "sd_loss": round(float(np.std(L)), 5), "sd_p": round(float(np.std(P)), 5), "mean_loss": round(float(np.mean(L)), 5), "mean_p": round(float(np.mean(P)), 5), "registered_seed": lab[0], "labels": dict(Counter(lab))}


if __name__ == "__main__":
    rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
    br = [b for b in csv.DictReader(open(Path(sys.argv[2]) / "brands_v0_75.csv", encoding="utf-8")) if b["judged"] == "1"]
    M, six, bank = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"), [], []
    for c in ("HOT", "INS"):
        us, cell = [b["unit"] for b in br if b["category"] == c], {}
        for r in rows:
            if r["category"] == c:
                nm = set(r["named"].split("|"))
                cell.setdefault((r["question"], r["kind"]), {}).setdefault(r["model"], []).append([float(u in nm) for u in us])
        got = {"bank": [], "six": []}
        for (q, k), d in sorted(cell.items()):
            if all(len(d.get(m, [])) >= 2 for m in M):
                got[k].append(np.stack([np.repeat(np.mean(d[m], 0)[:, None], 3, 1) for m in M], 1))
        six.append(np.stack(got["six"], 1)), bank.append(np.stack(got["bank"], 1))
    o = spread(six, bank, 200)
    print(json.dumps(o, indent=1))
    print("the registered seed gives", o["registered_seed"], "|", o["labels"].get(o["registered_seed"], 0), "of 200 seeds agree")
