"""A second scorer for v0.75, written from the registration's text (sections 3 and 4) without the study's functions. It reads a coded file and the locked
files of prereg/, writes nothing and gives the three labels. Use after the result, as a check. Usage: own_score.py CODED.csv PREREG_DIR [VERDICTS.json]"""
import csv
import json
import math
import sys
from pathlib import Path
import numpy as np

MODELS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
CATS, CONS, SERV, Z = ("v0.20", "v0.21", "v0.23", "HOT", "INS"), ("v0.20", "v0.21", "v0.23"), ("HOT", "INS"), 1.959964


def read(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def rank(v):
    v = np.round(np.asarray(v, float), 9)
    return np.array([(v < x).sum() + ((v == x).sum() + 1) / 2 for x in v])


def rel6(a):
    """Reliability of six questions with three fixed models and three runs. a: brand, question, model, run."""
    B, Q, M, R = a.shape
    y = a.mean((2, 3))
    y = y - y.mean(0)                                  # the question's own level doesn't matter
    d = y - y.mean(1, keepdims=True)
    e = (d ** 2).sum() / ((B - 1) * (Q - 1))           # error of one question's mean over the panel, runs included
    t = y.mean(1).var(ddof=1) - e / Q
    return t / (t + e / 6)


def kap(ys):
    s = sum(y.var(1, ddof=1).sum() for y in ys)
    m = sum((y.mean(1) * (1 - y.mean(1)) + y.var(1, ddof=1) / y.shape[1]).sum() for y in ys)
    return s / m


def own(coded, prereg, draws=2000, seed=75328):
    rows, br = read(coded), [b for b in read(Path(prereg) / "brands_v0_75.csv") if b["judged"] == "1"]
    n = {m: sum(r["model"] == m for r in rows) for m in MODELS}
    if min(n.values()) < 0.9 * 630:
        return {"labels": "UUU", "why": n}
    A = {}
    for c in CATS:
        us = [b["unit"] for b in br if b["category"] == c]
        cell = {}
        for r in rows:
            if r["category"] == c:
                s = set(r["named"].split("|"))
                cell.setdefault((r["kind"], r["question"]), {}).setdefault(r["model"], {})[int(r["run"])] = np.array([u in s for u in us], float)
        got = {"bank": [], "six": []}
        for (k, q), d in sorted(cell.items()):
            if all(len(d.get(m, {})) >= 2 for m in MODELS):
                got[k].append(np.stack([np.stack([d[m].get(i, np.mean(list(d[m].values()), 0)) for i in (1, 2, 3)], 1) for m in MODELS], 1))
        if len(got["bank"]) >= 30 and len(got["six"]) == 6:
            A[c] = (us, np.stack(got["bank"], 1), np.stack(got["six"], 1))
    if len(A) < 4:
        return {"labels": "UUU", "why": "categories"}
    bank = [A[c][1] for c in A]
    # H_Six: delete-one jackknife over brands and questions on the logit scale
    r0 = [rel6(a) for a in bank]
    logit, v, val = lambda x: math.log(min(max(x, 1e-3), 1 - 1e-3) / (1 - min(max(x, 1e-3), 1 - 1e-3))), 0.0, float(np.mean(r0))
    for i, a in enumerate(bank):
        for ax in (0, 1):
            z = np.array([logit((sum(r0) - r0[i] + rel6(np.delete(a, j, ax))) / len(r0)) for j in range(a.shape[ax])])
            v += (len(z) - 1) / len(z) * ((z - z.mean()) ** 2).sum()
    ex = lambda z: 1 / (1 + math.exp(-z))
    lo, hi = ex(logit(val) - Z * v ** .5), ex(logit(val) + Z * v ** .5)
    six = "C" if val >= .7 and lo > .5 else "F" if hi < .7 else "M"
    # H_Transfer
    k, oth = kap([a.mean((2, 3)) for a in bank]), {}
    for r in read(Path(prereg) / "other_questions_v0_75.csv"):
        oth.setdefault((r["category"], r["unit"]), []).append(float(r["rate"]))
    inside, d2, pq, ex2, sizes = [], 0, 0, 0, []
    for c in CONS:
        if c in A:
            nq = A[c][1].shape[1]
            for u, x in zip(A[c][0], A[c][1].mean((1, 2, 3))):
                y = float(np.mean(oth[(c, u)]))
                p = (nq * x + 28 * y) / (nq + 28)
                if 1e-12 < p < 1 - 1e-12:
                    var = k * p * (1 - p) * (1 / nq + 1 / 28)
                    inside.append(abs(x - y) <= Z * var ** .5 + 1e-12)
                    sizes.append(p)
                    d2, pq, ex2 = d2 + (x - y) ** 2, pq + p * (1 - p), ex2 + var
    h, t = sum(inside), len(inside)
    tr = "C" if 10 * h >= 9 * t else "F" if 10 * h < 8 * t else "M"
    bins = {f"{int(100 * a)} to {int(100 * b)}%": [int(sum(i for i, p in zip(inside, sizes) if a <= p < b)), int(sum(a <= p < b for p in sizes))] for a, b in ((0, .1), (.1, .2), (.2, .8), (.8, 1.01))}
    ce = lambda x: rank(x) - (len(x) + 1) / 2
    r1 = np.concatenate([ce(A[c][1].mean((1, 2, 3))) for c in CONS if c in A])
    r2 = np.concatenate([ce([float(np.mean(oth[(c, u)])) for u in A[c][0]]) for c in CONS if c in A])
    order = float(r1 @ r2 / math.sqrt((r1 @ r1) * (r2 @ r2)))
    out = {"held_by_rate_inside_of": bins, "order_of_brands_bank_with_the_28": order, "held": h / t, "inside": h, "brands": t, "style": max(0.0, (d2 - ex2) / (2 * pq)), "kappa": k, "rel6": val, "rel_lo": lo, "rel_hi": hi}
    if all(c in A for c in SERV):
        g, S6, Y, a_, b_ = np.random.default_rng(seed), [A[c][2].mean((1, 2, 3)) for c in SERV], [A[c][1].mean((2, 3)) for c in SERV], [], []
        cen = lambda xs: np.concatenate([rank(x) - (len(x) + 1) / 2 for x in xs])
        rho = lambda x, y: float(x @ y / math.sqrt((x @ x) * (y @ y)))
        s6 = cen(S6)
        for _ in range(draws):
            ix = [g.permutation(y.shape[1]) for y in Y]
            rest = cen([y[:, i[6:]].mean(1) for y, i in zip(Y, ix)])
            a_.append(rho(cen([y[:, i[:6]].mean(1) for y, i in zip(Y, ix)]), rest))
            b_.append(rho(s6, rest))
        a_, b_ = np.array(a_), np.array(b_)
        loss, p = float(np.median(a_) - np.median(b_)), float((a_ < b_ - 1e-12).mean() + .5 * (np.abs(a_ - b_) <= 1e-12).mean())
        out.update(loss=loss, p=p)
        ty = "C" if loss <= .05 and p >= .1 else "F" if loss > .05 and p < .025 else "M"
    else:
        ty = "U"
    return {**out, "labels": tr + ty + six}


if __name__ == "__main__":
    o = own(sys.argv[1], sys.argv[2])
    print(json.dumps(o, indent=1, default=float))
    if len(sys.argv) > 3:
        v = json.loads(Path(sys.argv[3]).read_text())
        lab = "".join(v[h]["verdict"][0] for h in ("H_Transfer", "H_Typical", "H_Six"))
        print("the study's labels", lab, "| mine", o["labels"], "|", "THE SAME" if lab == o["labels"] else "DIFFERENT: stop and look")
