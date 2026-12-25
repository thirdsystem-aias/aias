#!/usr/bin/env python3
"""The reviewer's v0.68 figures, computed again from the committed answers with code of its own (nothing imported from the study).
Post hoc, no verdict. Usage: recompute_68.py REPO OUT.json"""
import csv, io, json, re, subprocess, sys, unicodedata
from collections import defaultdict
import numpy as np
from scipy.stats import rankdata

REPO, OUT = sys.argv[1:3]
REF = "7c775196"
show = lambda p: subprocess.run(["git", "-C", REPO, "show", f"{REF}:{p}"], capture_output=True, check=True).stdout.decode("utf-8")
rows = list(csv.DictReader(io.StringIO(show("osf/v68/data/v68_coded.csv"))))
raw = {r["call_id"]: r for r in map(json.loads, show("osf/v68/data/v68_raw.jsonl").splitlines()) if r["status"] == "ok"}
OLD = ["claude-opus-4-5", "gpt-4o", "gemini-2.5-flash-lite"]
NEW = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
MINI = "gpt-4o-mini"
brands = sorted({(r["substrate"], r["brand"]) for r in rows})
bi = {b: i for i, b in enumerate(brands)}
cat = np.array([b[0] for b in brands])
frames = {s: sorted({r["frame_id"] for r in rows if r["substrate"] == s}) for s in set(cat)}


def cube(rs):
    c = {m: np.full((len(brands), 12, 6), -1, int) for m in OLD + NEW + [MINI]}
    for r in rs:
        c[r["model"]][bi[r["substrate"], r["brand"]], int(r["run"]) - 1, frames[r["substrate"]].index(r["frame_id"])] = int(r["mentioned"])
    assert all((x >= 0).all() for x in c.values())
    return c


def score_of(X):
    """X: brand x 3 models x 3 runs x 6 questions, 0 or 1. The published score: 100(1 - phi/9); six mentions; two runs with a ratio."""
    k = X.sum(3).astype(float)                      # brand x model x run
    p = k.sum(1) / 18                               # brand x run
    with np.errstate(all="ignore"):
        phi = ((k - 6 * p[:, None]) ** 2).sum(1) / (6 * p * (1 - p)) / 2
    phi[(p == 0) | (p == 1)] = np.nan
    n = np.isfinite(phi).sum(1)
    mean = np.where(n >= 2, np.nansum(phi, 1) / np.maximum(n, 1), np.nan)
    tot = X.sum((1, 2, 3))
    s = np.where(tot == 54, 100.0, 100 * (1 - mean / 9))
    return np.where(tot >= 6, s, np.nan)


rate_of = lambda X: X.mean((1, 2, 3))
def rounds(c, models, f):
    X = np.stack([c[m] for m in models], 1)
    return [f(X[:, :, 3 * r:3 * r + 3]) for r in range(4)]


def cors(V, W, g_rows, same_round):
    """Pooled within-category rank correlations of every column of V with every column of W, for each draw. g_rows: {cat: draws x n}."""
    A = V + W
    n = len(next(iter(g_rows.values())))
    S = np.zeros((len(A), len(A), n))
    for ix in g_rows.values():
        R = []
        for v in A:
            r = rankdata(np.round(v, 9)[ix], axis=1)
            R.append(r - r.mean(1, keepdims=True))
        for i in range(len(A)):
            for j in range(len(A)):
                S[i, j] += (R[i] * R[j]).sum(1)
    with np.errstate(all="ignore"):
        c = S / np.sqrt(np.einsum("iik->ik", S)[:, None] * np.einsum("jjk->jk", S)[None])
    a = np.mean([c[i, 4 + j] for i in range(4) for j in range(4) if same_round or i != j], 0)
    ro = np.mean([c[i, j] for i in range(4) for j in range(i + 1, 4)], 0)
    rn = np.mean([c[4 + i, 4 + j] for i in range(4) for j in range(i + 1, 4)], 0)
    rep = np.sqrt(np.maximum(ro, 0) * np.maximum(rn, 0))
    return rep, a, rep - a


def draws(ok, n, seed):
    rng, out = np.random.default_rng(seed), {}
    for s in sorted(set(cat[ok])):
        q = np.where(ok & (cat == s))[0]
        out[s] = np.vstack([q, q[rng.integers(0, len(q), (n, len(q)))]])       # row 0: the brands as they are
    return out


def result(V, W, ok, n=10000, seed=349, same_round=True):
    rep, a, d = cors(V, W, draws(ok, n, seed), same_round)
    ci = lambda x: [round(float(z), 4) for z in np.nanpercentile(x[1:], [2.5, 97.5])]
    return {"brands": int(ok.sum()), "repeat": round(float(rep[0]), 4), "repeat_ci": ci(rep), "across": round(float(a[0]), 4), "across_ci": ci(a), "drop": round(float(d[0]), 4), "drop_ci": ci(d)}, d


fin = lambda *VV: np.all([np.isfinite(v) for V in VV for v in V], 0)
c = cube(rows)
so, sn = rounds(c, OLD, score_of), rounds(c, NEW, score_of)
h1 = fin(so, sn)
out = {"source": f"commit {REF}", "seed": 349, "draws": 10000}
out["score, the 51 brands of H1 (registered, 0.4274)"] = result(so, sn, h1)[0]
io_, in_ = rounds(c, OLD, rate_of), rounds(c, NEW, rate_of)
out["naming, the 51 brands of H1"] = result(io_, in_, h1)[0]
out["naming, 112 brands (registered, 0.1507)"] = result(io_, in_, np.ones(len(brands), bool))[0]

# swaps
sets = {"mini for GPT-4o": [OLD[0], MINI, OLD[2]], "Anthropic newest": [NEW[0], OLD[1], OLD[2]], "OpenAI newest": [OLD[0], NEW[1], OLD[2]], "Google newest": [OLD[0], OLD[1], NEW[2]], "all three newest": NEW}
val = {k: rounds(c, m, score_of) for k, m in sets.items()}
ok = fin(so, *val.values())
out["swaps, one common set of brands, pairs of the same round left out"], D = {}, {}
for k, v in val.items():
    out["swaps, one common set of brands, pairs of the same round left out"][k], D[k] = result(so, v, ok, same_round=False)
diff = {}
for k in list(sets)[1:]:
    x = D[k] - D["mini for GPT-4o"]
    diff[f"{k} minus mini"] = {"est": round(float(x[0]), 4), "ci": [round(float(z), 4) for z in np.nanpercentile(x[1:], [2.5, 97.5])]}
x = D["all three newest"] - np.max([D[k] for k in list(sets)[:4]], 0)
out["swaps, differences"] = diff
out["swaps, each on its own brands"] = {k: result(so, v, fin(so, v), same_round=False)[0] for k, v in val.items()}

# first names of each answer: own finder of positions
def fold(s):
    s = unicodedata.normalize("NFKD", re.sub("[\u2018\u2019\u0060\u00b4\u2032]", "'", re.sub("[\u2010-\u2015]", "-", s)))
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).lower()
    return re.sub("[\u2122\u00ae\u00a9]", " ", re.sub(r"\(?https?://\S+", lambda m: " " * len(m[0]), s))
probes = [json.loads(x) for x in show("osf/v45/prereg/probes_v0_45.jsonl").splitlines()]
full = {}
for p in probes:
    if p["phase"] == "A":
        n = p.get("brand") or p["brand_id"]
        full[p["substrate"], p["brand_id"] if p["substrate"] == "v23" else n] = n
forms = defaultdict(list)
for r in csv.DictReader(io.StringIO(show("osf/v68/prereg/forms_v1_36.csv"))):
    if r["class"] == "2":
        forms[r["substrate"], r["brand"]].append(r["form"])
def pattern(n):
    w = re.findall(r"[a-z0-9]+", fold(n))
    return re.compile(r"(?<![a-z0-9])" + r"[^a-z0-9\n]*".join(map(re.escape, w)) + r"(?:'?s)?(?![a-z0-9])")
pat = {b: [pattern(full[b])] + [pattern(f) for f in forms[b[0], full[b]]] for b in brands}
text = {k: fold(r["text"]) for k, r in raw.items()}
seen, nopos = defaultdict(list), 0
for r in rows:
    if r["mentioned"] == "1":
        p = [m.start() for q in pat[r["substrate"], r["brand"]] for m in [q.search(text[r["call_id"]])] if m]
        nopos += not p
        seen[r["call_id"]].append((min(p) if p else 10 ** 9, r["brand"]))
out["names without a position (own finder)"] = nopos
for n in (3, 4, 5, 6, 7, 8):
    first = {(k, b) for k, v in seen.items() for _, b in sorted(v)[:n]}
    cc = cube([{**r, "mentioned": int((r["call_id"], r["brand"]) in first)} for r in rows])
    a, b = rounds(cc, OLD, score_of), rounds(cc, NEW, score_of)
    ok5 = fin(a, b)
    both = ok5 & h1
    out[f"first {n} names"] = {"cut": result(a, b, ok5)[0], "same brands, every name counted": result(so, sn, both)[0], "brands with a score both ways": int(both.sum())}

# shuffle reference
rng, got = np.random.default_rng(3490), []
Xn, base = np.stack([c[m] for m in NEW], 1), draws(h1, 2000, 3491)
one = {s: v[:1] for s, v in base.items()}
gaps, obs = [], cors(so, sn, base, True)[1]
perms = np.array([[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]])
scored = 0
for d in range(2000):
    Y = Xn.copy()
    for s in frames:
        i = np.where(cat == s)[0]
        P = perms[rng.integers(0, 6, (12, 6))]                               # run x question x seat
        for r in range(12):
            for f in range(6):
                Y[i, :, r, f] = Xn[i][:, P[r, f], r, f]
    w = [score_of(Y[:, :, 3 * r:3 * r + 3]) for r in range(4)]
    k = fin(so, w)
    got.append(float(cors(so, w, {s: np.where(k & (cat == s))[0][None] for s in set(cat[k])}, True)[1][0]))
    if d < 200 and np.all([np.isfinite(x[h1]) for x in w]):
        gaps.append(cors(so, w, base, True)[1])
g = np.mean(gaps, 0) - obs
out["shuffled model names"] = {"deals": len(got), "mean": round(float(np.mean(got)), 4), "p95": round(float(np.percentile(got, 95)), 4), "observed": round(float(obs[0]), 4), "gap": round(float(g[0]), 4), "gap_ci": [round(float(z), 4) for z in np.percentile(g[1:], [2.5, 97.5])], "deals_for_gap": len(gaps)}
out["brands with a score on one side only"] = {"older only": int((fin(so) & ~fin(sn)).sum()), "newest only": int((fin(sn) & ~fin(so)).sum())}
json.dump(out, open(OUT, "w"), indent=1)
print(json.dumps(out, indent=1))
