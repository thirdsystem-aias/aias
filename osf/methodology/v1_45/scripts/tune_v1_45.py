"""tune_v1_45.py -- what v0.75's published answers say about recipes of questions. All of them had been seen. Writes prereg/tune_v1_45.json.

A miss is the expected distance between a brand's share under a recipe of n questions and its true share under the writer left out: the squared
distance of the two sets' means, less the chance in both, plus the chance in n questions of the recipe. No random draw.
"""
import csv
import hashlib
import io
import json
import subprocess
from collections import defaultdict
from itertools import combinations

import numpy as np

import config_v1_45 as K
import stats_v1_45 as S

NAMES = {"grid": "grid (a rule on a Claude model's words)", "sit_claude": "situations by a Claude model", "sit_openai": "situations by an OpenAI model", "six": "the six in use (a Claude model)"}


def blobs():
    out = {f: subprocess.run(["git", "-C", str(K.ROOT), "show", f"{K.TUNE_COMMIT}:{f}"], capture_output=True, check=True).stdout for f in K.TUNE_FILES}
    return out, {f: hashlib.sha256(b).hexdigest() for f, b in out.items()}


def load(run=None):
    """-> {category: {set: brand x question}}, levels of the grid's questions. Hotels and car insurance use the two models that both sets share."""
    b, _ = blobs()
    coded, other, brands = (list(csv.DictReader(io.StringIO(b[f].decode("utf-8")))) for f in K.TUNE_FILES[:3])
    level = {p["probe_id"]: p.get("levels") for p in map(json.loads, b[K.TUNE_FILES[3]].decode().splitlines())}
    Y, L = {}, {}
    for c in K.TUNE_CATEGORIES:
        units = [r["unit"] for r in brands if r["category"] == c and r["judged"] == "1"]
        service, cell = not c.startswith("v"), defaultdict(lambda: defaultdict(list))
        for r in coded:
            if r["category"] == c and run in (None, r["run"]) and not (service and r["model"].startswith("gemini")):
                named = set(r["named"].split("|"))
                cell[{"bank": "grid"}.get(r["kind"], r["kind"])][r["question"]].append([u in named for u in units])
        old = defaultdict(lambda: defaultdict(list))
        for r in other:
            if r["category"] == c:
                old[r["question"]][r["unit"]].append(float(r["rate"]))
        for q, d in old.items():
            cell["sit_openai" if q.startswith("P1-") else "sit_claude"][q].append([np.mean(d[u]) for u in units])
        Y[c] = {s: np.array([np.mean(d[q], axis=0) for q in sorted(d)]).T for s, d in cell.items()}
        L[c] = [level[q] for q in sorted(cell["grid"])]
    return Y, L


def kept(x):
    return np.mean([y.mean(axis=1) for y in x.values()], axis=0) >= K.FLOOR - 1e-9


def moments(y):
    return y.mean(axis=1), y.var(axis=1, ddof=1), y.shape[1]


def miss2(parts, target, n, k):
    """parts and target: arrays brand x question. Mean over the kept brands."""
    P, (t, tv, tn), w = [moments(y) for y in parts], moments(target), len(parts)
    e = (np.mean([m for m, _, _ in P], axis=0) - t) ** 2 - tv / tn
    e = e + sum(v / (n * w) - v / (q * w * w) for _, v, q in P)
    return float(e[k].mean())


def root(x):
    return round(100 * float(np.sqrt(max(np.mean(x), 0))), 1)


def main():
    Y, L = load()
    cons = [c for c in Y if c.startswith("v")]
    out = {"pins": blobs()[1], "recipes": {}, "each": {}, "kinds": {}}
    for tag, pool in (("three sets, without the six in use", ["grid", "sit_claude", "sit_openai"]), ("four sets", ["grid", "sit_claude", "sit_openai", "six"])):
        for n in (6, 12, 24):
            for r in range(1, len(pool)):
                by = {c: np.mean([miss2([Y[c][s] for s in W], Y[c][t], n, kept(Y[c])) for t in pool for W in combinations([s for s in pool if s != t], r)]) for c in cons}
                out["recipes"][f"{tag}; {n} questions from {r}"] = {"miss": root(list(by.values())), **{K.TUNE_CATEGORIES[c]: root([v]) for c, v in by.items()}}
    pool = ["grid", "sit_claude", "sit_openai"]
    for t in pool:
        for r in (1, 2):
            for W in combinations([s for s in pool if s != t], r):
                out["each"][f"{' + '.join(NAMES[s] for s in W)} -> {NAMES[t]}"] = {str(n): root([miss2([Y[c][s] for s in W], Y[c][t], n, kept(Y[c])) for c in cons]) for n in (6, 12, 24)}
    for part in ("need", "budget", "occasion", "buyer", "form"):
        one, spread = [], []
        for c in Y:
            g = np.array([x[part] for x in L[c]])
            cut = [Y[c]["grid"][:, g == v] for v in sorted(set(g))]
            for t in ("sit_claude", "sit_openai"):
                if t in Y[c]:
                    one.append(np.mean([miss2([y], Y[c][t], 12, kept(Y[c])) for y in cut]))
                    spread.append(miss2(cut, Y[c][t], 12, kept(Y[c])))
        out["kinds"][part] = {"12 questions of one level": root(one), "12 spread over its levels": root(spread)}
    z = {K.TUNE_CATEGORIES[c]: S.sizes([{s: y for s, y in Y[c].items() if s != "six"}]) for c in Y}
    out["style and kappa by category"] = {c: [round(float(a), 3) for a in v] for c, v in z.items()}
    pooled = S.sizes([{s: y for s, y in Y[c].items() if s != "six"} for c in Y])
    out["style and kappa, all"] = [round(float(a), 3) for a in pooled]
    out["style, five of the program's categories, bar of the main test"] = {"style / kappa": round(float(pooled[0] / pooled[1]), 3), "bar": 1 / 16}
    out["smallest gap between two brands near one half"] = {f"{n} questions": {f"{w} writer(s)": round(S.gap(K.KAPPA, K.STYLE, n, w)) for w in (1, 2, 3, 4)} for n in (6, 12, 24, 36, 48)}
    one = S.sizes([{"grid": Y[c]["grid"], "again": Y[c]["grid"]} for c in Y])[1]
    single = float(np.mean([S.sizes([{"grid": y[c]["grid"], "again": y[c]["grid"]} for c in Y])[1] for y in (load(r)[0] for r in ("1", "2", "3"))]))
    k1 = K.KAPPA * single / one
    out["kappa of the grid with three runs, and with one"] = [round(float(one), 3), round(single, 3)]
    out["what 36 answers a model buy, calculated"] = {"6 questions, 6 runs, one writer": round(S.gap(K.KAPPA, K.STYLE, 6, 1)), "36 questions, one run, one writer": round(S.gap(k1, K.STYLE, 36, 1)),
                                                     "36 questions, one run, three writers": round(S.gap(k1, K.STYLE, 36, 3)), "24 questions, one run, three writers (two thirds of the calls)": round(S.gap(k1, K.STYLE, 24, 3)),
                                                     "12 questions, one run, three writers (one third)": round(S.gap(k1, K.STYLE, 12, 3))}
    out["the same with this file's style"] = {f"{n} questions": {f"{w} writer(s)": round(S.gap(K.KAPPA, pooled[0], n, w)) for w in (1, 2, 3, 4)} for n in (6, 12, 24, 36, 48)}
    (K.PREREG / "tune_v1_45.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "pins"}, indent=0, ensure_ascii=False))


if __name__ == "__main__":
    main()
