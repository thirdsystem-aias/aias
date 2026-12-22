#!/usr/bin/env python3
"""score_v1_37.py -- rival sets: which brands AI names together, and whether brand size explains it.

  --synthetic N [--kind K]   run the scorer on made-up worlds (tests, power table). Reads no archived answer.
  --gates                    pins, answer counts, brands at the naming floor. Forms no pair of brands.
  --run                      the one confirmatory run, after the lock only (see lock_v1_37.py). No model, no network
                             except the read of the tag on origin, no cost.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
OUT = HERE.parent / "outputs" / "v137_results.json"

FLOOR = 0.10            # a brand enters if it is named in at least 10% of the answers (of each set, for H2)
MIN_BRANDS, MIN_CATS = 5, 9
R2_CONFIRM, R2_FALSIFY = 0.70, 0.40
CL_CONFIRM, CL_FALSIFY, CL_SAME = 0.50, 0.30, 0.50
TIER_CONFIRM, TIER_FALSIFY = 1.5, 1.2
N_PERM, N_BOOT, N_PERM_SENS = 10_000, 500, 2_000
SEEDS = {"clubs_perm": 137001, "tier_perm": 137002, "boot": 137003}


# ---------------------------------------------------------------- building blocks
def matrix(answers, brands):
    Y = np.array([[b in a["named"] for b in brands] for a in answers], float).reshape(len(answers), len(brands))
    return Y, np.array([a["model"] for a in answers]), np.array([a["probe"] for a in answers]), \
        np.array([a["run"] for a in answers])


def rated(answers, floor=FLOOR, both=False):
    """Brands named in at least `floor` of the answers (both=True: of each situation set)."""
    names = sorted({b for a in answers for b in a["named"]})
    sets = [[a for a in answers if a["half"] == h] for h in "AB"] if both else [answers]
    return [b for b in names if all(s and sum(b in a["named"] for a in s) >= floor * len(s) - 1e-9 for s in sets)]


def counts(Y, models, stratify=True):
    """Observed co-naming counts O and size-only expected counts E (one constant D per category, as in the
    Duplication law). With stratify, brand size is the brand's naming rate within each model, so that two brands do
    not look like rivals only because one model names both of them more than the others do."""
    O = Y.T @ Y
    E = np.zeros_like(O)
    for m in (np.unique(models) if stratify else [None]):
        S = Y if m is None else Y[models == m]
        p = S.mean(0)
        E += len(S) * np.outer(p, p)
    iu = np.triu_indices(len(O), 1)
    D = O[iu].sum() / E[iu].sum() if E[iu].sum() > 0 else np.nan
    return O, D * E, D


def size_law_r2(Y, models, stratify=True):
    """R2 of p(j named | i named) on the size-only prediction, over ordered pairs i != j. Can be negative."""
    O, E, D = counts(Y, models, stratify)
    n = np.diag(O)
    off = ~np.eye(len(O), dtype=bool)
    obs, pred = (O / n[:, None])[off], (E / n[:, None])[off]
    sst = ((obs - obs.mean()) ** 2).sum()
    return (1 - ((obs - pred) ** 2).sum() / sst if sst > 1e-12 else np.nan), D


def pull(Y, models, stratify=True):
    """Log ratio of observed to size-expected co-naming, one value per pair (0.5 added to both counts)."""
    O, E, _ = counts(Y, models, stratify)
    L = np.log((O + 0.5) / (E + 0.5))
    np.fill_diagonal(L, 0.0)
    return L


def adjust(L):
    """Remove each brand's own general tendency to be named in company (additive row and column effects)."""
    k = len(L)
    iu = np.triu_indices(k, 1)
    X = np.zeros((len(iu[0]), k + 1))
    X[:, 0] = 1
    X[np.arange(len(iu[0])), iu[0] + 1] = 1
    X[np.arange(len(iu[0])), iu[1] + 1] = 1
    beta = np.linalg.lstsq(X, L[iu], rcond=None)[0]
    R = np.zeros_like(L)
    R[iu] = L[iu] - X @ beta
    return R + R.T


def pooled_rho(As, Bs):
    """Pairs pooled over categories after centring ranks within category (the program's rho_w, on pairs)."""
    x, y = [], []
    for A, B in zip(As, Bs):
        iu = np.triu_indices(len(A), 1)
        a, b = rankdata(np.round(A[iu], 10)), rankdata(np.round(B[iu], 10))
        x.append((a - a.mean()) / len(a))
        y.append((b - b.mean()) / len(b))
    x, y = np.concatenate(x), np.concatenate(y)
    d = np.sqrt((x @ x) * (y @ y))
    return float(x @ y / d) if d > 0 else np.nan


def perm_p(As, Bs, obs, n, seed):
    """Brand labels of the second set are shuffled within category, rows and columns together."""
    rng = np.random.default_rng(seed)
    hit = 0
    for _ in range(n):
        P = []
        for B in Bs:
            o = rng.permutation(len(B))
            P.append(B[np.ix_(o, o)])
        hit += pooled_rho(As, P) >= obs - 1e-12
    return (1 + hit) / (n + 1)


def band(v, hi, lo):
    return "CONFIRMED" if v >= hi else ("FALSIFIED" if v < lo else "MARGINAL")


# ---------------------------------------------------------------- the tests
def h_size(data, stratify=True, floor=FLOOR):
    cats = {}
    for c, ans in data.items():
        br = rated(ans, floor)
        if len(br) >= MIN_BRANDS:
            Y, m, _, _ = matrix(ans, br)
            r2, D = size_law_r2(Y, m, stratify)
            if np.isfinite(r2):
                q = np.percentile(Y.mean(0), [25, 50, 75])
                cats[c] = {"r2": float(r2), "D": float(D), "brands": len(br), "naming_rate_quartiles": [float(x) for x in q]}
    if len(cats) < MIN_CATS:
        return {"verdict": "UNDETERMINED", "why": "fewer than nine categories", "categories": cats}
    med = float(np.median([v["r2"] for v in cats.values()]))
    v = "CONFIRMED" if med >= R2_CONFIRM else ("FALSIFIED" if med <= R2_FALSIFY else "MARGINAL")
    return {"verdict": v, "median_r2": med, "categories": cats}


def h_clubs(data, stratify=True, floor=FLOOR, n_perm=N_PERM, min_cats=MIN_CATS):
    A, B, runs, n_br = [], [], {(1, 2): ([], []), (1, 3): ([], []), (2, 3): ([], [])}, {}
    for c, ans in data.items():
        br = rated(ans, floor, both=True)
        if len(br) < MIN_BRANDS:
            continue
        n_br[c] = len(br)
        for h, box in (("A", A), ("B", B)):
            Y, m, _, _ = matrix([a for a in ans if a["half"] == h], br)
            box.append(adjust(pull(Y, m, stratify)))
        for (r1, r2), (x, y) in runs.items():       # the same situations, asked again (whole set, one run each)
            for r, box in ((r1, x), (r2, y)):
                Y, m, _, _ = matrix([a for a in ans if a["run"] == r], br)
                box.append(adjust(pull(Y, m, stratify)))
    if len(A) < min_cats:
        return {"verdict": "UNDETERMINED", "why": "too few categories", "brands": n_br}
    rho = pooled_rho(A, B)
    r1 = float(np.mean([pooled_rho(x, y) for x, y in runs.values()]))
    rel = 2 * rho / (1 + rho)                       # reliability of the map read from both sets (Spearman-Brown)
    same = 3 * r1 / (1 + 2 * r1)                    # the same for the same questions asked again (three runs)
    p = perm_p(A, B, rho, n_perm, SEEDS["clubs_perm"])
    if rel >= CL_CONFIRM and p < 0.05:
        v, label = "CONFIRMED", "stable clubs"
    elif rel < CL_FALSIFY:
        v, label = "FALSIFIED", "clubs made by the question" if same >= CL_SAME else "no repeatable clubs"
    else:
        v, label = "MARGINAL", "partly stable clubs"
    return {"verdict": v, "label": label, "rel": rel, "rho": rho, "p": p, "rel_same_questions": same, "brands": n_br,
            "n_brands": sum(n_br.values()), "pairs": int(sum(k * (k - 1) // 2 for k in n_br.values()))}


def h_tier(data, tier, n_perm=N_PERM, stratify=True):
    """How much more often two brands of the same price tier are named together than size predicts, against two
    brands of different tiers. Four product categories (premium spirits and the services have no price-tier cell)."""
    boxes = []
    for c, ans in data.items():
        br = [b for b in rated(ans) if tier.get((c, b))]
        t = np.array([tier[c, b] for b in br])
        if len(br) < MIN_BRANDS or len(set(t)) < 2:
            continue
        Y, m, _, _ = matrix(ans, br)
        boxes.append((pull(Y, m, stratify), t))

    def stat(ts):
        num = den = 0.0
        for (L, _), t in zip(boxes, ts):
            iu = np.triu_indices(len(L), 1)
            same = (t[:, None] == t[None, :])[iu]
            a, b = same.sum(), (~same).sum()
            if a and b:
                w = a * b / (a + b)
                num += w * (L[iu][same].mean() - L[iu][~same].mean())
                den += w
        return num / den if den else np.nan
    if len(boxes) < 3:
        return {"verdict": "UNDETERMINED", "why": "fewer than three categories"}
    obs = stat([t for _, t in boxes])
    rng = np.random.default_rng(SEEDS["tier_perm"])
    p = (1 + sum(stat([rng.permutation(t) for _, t in boxes]) >= obs - 1e-12 for _ in range(n_perm))) / (n_perm + 1)
    ratio = float(np.exp(obs))
    v = band(ratio, TIER_CONFIRM, TIER_FALSIFY)
    return {"verdict": v if v != "CONFIRMED" or p < 0.05 else "MARGINAL", "ratio": ratio, "p": p,
            "categories": len(boxes)}


READING = {
    ("CONFIRMED", "stable clubs"): "most of the pattern needs nothing beyond how often each brand is named; the departures are clubs that repeat",
    ("CONFIRMED", "no repeatable clubs"): "nothing beyond how often each brand is named is needed, and no strong clubs were found",
    ("CONFIRMED", "clubs made by the question"): "most of the pattern needs nothing beyond how often each brand is named; the departures change with the question",
    ("FALSIFIED", "stable clubs"): "AI keeps its own stable map of rivals, and size is the wrong benchmark for it",
    ("FALSIFIED", "clubs made by the question"): "the question sets the rivals: a rival list read from one set of "
                                                 "questions does not carry to another",
    ("FALSIFIED", "no repeatable clubs"): "neither size nor stable clubs explain who appears together",
}


def reading(size, clubs):
    return READING.get((size["verdict"], clubs.get("label")), "mixed: report the two results separately, no joint claim")


# ---------------------------------------------------------------- descriptives (no verdict)
def within_question(ans, br):
    """Company beyond the question: co-naming in one run against co-naming across different runs of the same model on
    the same question. Near zero for all pairs = the question alone decides who appears together."""
    Y, m, pr, _ = matrix(ans, br)
    O, E = np.zeros((len(br),) * 2), np.zeros((len(br),) * 2)
    for key in {(a, b) for a, b in zip(m, pr)}:
        S = Y[(m == key[0]) & (pr == key[1])]
        if len(S) < 2:
            continue
        o = S.T @ S
        O += o
        E += (np.outer(S.sum(0), S.sum(0)) - o) / (len(S) - 1)
    return np.log((O + 0.5) / (E + 0.5))


def rival_table(ans, name=lambda b: b, stratify=True):
    """For each brand: the pairs whose pull has the same sign in both situation sets, strongest first."""
    br = rated(ans, both=True)
    if len(br) < MIN_BRANDS:
        return {}
    L = [pull(*matrix([a for a in ans if a["half"] == h], br)[:2], stratify) for h in "AB"]
    out = {}
    for i, b in enumerate(br):
        pairs = [(float((L[0][i, j] + L[1][i, j]) / 2), name(o)) for j, o in enumerate(br)
                 if j != i and L[0][i, j] * L[1][i, j] > 0]
        pairs.sort(reverse=True)
        out[name(b)] = {"closer_than_size": [x for x in pairs if x[0] > 0][:3],
                        "further_than_size": [x for x in pairs[::-1] if x[0] < 0][:3]}
    return out


def boot(data, fn, n=N_BOOT, seed=SEEDS["boot"]):
    """95% percentile interval; situations are resampled within category and set, with all their answers."""
    rng, vals = np.random.default_rng(seed), []
    groups = {}
    for c, ans in data.items():
        for a in ans:
            groups.setdefault((c, a["half"]), {}).setdefault(a["probe"], []).append(a)
    for _ in range(n):
        d = {c: [] for c in data}
        for (c, _h), g in groups.items():
            k = list(g)
            for i in rng.integers(0, len(k), len(k)):
                d[c] += g[k[i]]
        v = fn(d)
        if v is not None and np.isfinite(v):
            vals.append(v)
    return [float(x) for x in np.percentile(vals, [2.5, 97.5])] if len(vals) >= 0.9 * n else None


def without(data, drop):
    return {c: [dict(a, named={b for b in a["named"] if (c, b) not in drop}) for a in ans] for c, ans in data.items()}


def evaluate(data, tier, coi=frozenset(), n_perm=N_PERM, full=False, name=lambda c, b: b):
    size, clubs = h_size(data), h_clubs(data, n_perm=n_perm)
    out = {"H1_size": size, "H2_clubs": clubs, "reading": reading(size, clubs), "H3_tier": h_tier(data, tier, n_perm)}
    if not full:
        return out
    products = {c: a for c, a in data.items() if len(a) == 252}
    services = {c: a for c, a in data.items() if len(a) != 252}
    sens = {"coi": without(data, coi)}
    sens.update({f"without_{c}": {k: v for k, v in data.items() if k != c} for c in data})
    fam = lambda a: a["model"].split("-")[0]          # one Gemini version answered the products, another the services
    sens.update({f"only_{m}": {c: [a for a in v if fam(a) == m] for c, v in data.items()}
                 for m in sorted({fam(a) for v in data.values() for a in v})})
    out["sensitivities"] = {k: {"H1_size": h_size(d), "H2_clubs": h_clubs(d, n_perm=N_PERM_SENS)} for k, d in sens.items()}
    out["sensitivities"]["pooled_models"] = {"H1_size": h_size(data, False), "H2_clubs": h_clubs(data, False, n_perm=N_PERM_SENS)}
    out["sensitivities"]["floor_5pct"] = {"H1_size": h_size(data, floor=0.05), "H2_clubs": h_clubs(data, floor=0.05, n_perm=N_PERM_SENS)}
    for d in out["sensitivities"].values():
        d["changed"] = [k for k in ("H1_size", "H2_clubs") if d[k]["verdict"] != out[k]["verdict"]]
    out["split"] = {"products": h_clubs(products, n_perm=N_PERM_SENS, min_cats=3), "services": h_clubs(services, n_perm=N_PERM_SENS, min_cats=3)}
    out["intervals"] = {"H1_median_r2": boot(data, lambda d: h_size(d).get("median_r2")),
                        "H2_rel": boot(data, lambda d: h_clubs(d, n_perm=1).get("rel"))}
    out["within_question"] = {}
    for c, ans in data.items():
        br = rated(ans)
        if len(br) >= MIN_BRANDS:
            iu = np.triu_indices(len(br), 1)
            W, L = within_question(ans, br)[iu], pull(*matrix(ans, br)[:2])[iu]
            out["within_question"][c] = {"median_abs_within": float(np.median(abs(W))),
                                         "median_abs_overall": float(np.median(abs(L)))}
    out["rivals"] = {c: rival_table(a, lambda b, c=c: name(c, b)) for c, a in data.items()}
    return out


# ---------------------------------------------------------------- made-up worlds
def world(kind, seed, n_brands=18, strength=1.8, product=5, service=8, models=3, runs=3, noise=1.2):
    """kind: 'size' (no clubs) | 'clubs' (the same clubs under every situation) | 'question' (who belongs together is
    redrawn for every situation set) | 'models' (no clubs, each model favours its own brands) | 'lists' (no clubs, some
    questions and answers draw longer lists) | 'shelf' (no clubs, each answer names a fixed number of brands) | 'missed'
    (no clubs, but three brands are lost together in half of one model's answers, as short names can be)."""
    rng = np.random.default_rng(seed)
    data, tier = {}, {}
    for g in range(product + service):
        c, per = f"c{g:02d}", 14 if g < product else 7
        base = np.sort(rng.normal(-2.7, 1.7, n_brands))[::-1]
        club = rng.integers(0, 3, n_brands)
        for b in range(n_brands):
            tier[c, f"b{b:02d}"] = "ABC"[club[b]]
        mod = rng.normal(0, 1.5 if kind == "models" else 0.4, (models, n_brands))
        data[c] = []
        for h in "AB":
            k = club if kind == "clubs" else rng.integers(0, 3, n_brands)
            for s in range(per):
                q, shelf = (rng.normal(0, 1.2) if kind == "lists" else 0.0), rng.integers(2, 9)
                lift = strength * rng.normal(0, 1, 3)[k] if kind in ("clubs", "question") else 0.0
                eta = base + lift + q + rng.normal(0, noise, n_brands)
                for m in range(models):
                    p = 1 / (1 + np.exp(-(eta + mod[m])))
                    for r in range(1, runs + 1):
                        if kind == "lists":
                            p = 1 / (1 + np.exp(-(eta + mod[m] + rng.normal(0, 0.8))))
                        y = rng.random(n_brands) < p
                        if kind == "shelf":
                            y = np.zeros(n_brands, bool)
                            y[np.argsort(-(eta + mod[m] + rng.gumbel(size=n_brands)))[:shelf]] = True
                        if kind == "missed" and m == 0 and rng.random() < 0.5:
                            y[[2, 4, 6]] = False
                        data[c].append({"cat": c, "half": h, "model": f"m{m}", "probe": f"{h}{s}", "run": r,
                                        "named": {f"b{b:02d}" for b in np.flatnonzero(y)}})
    return data, tier


WORLDS = {"size": ("size", 0), "models": ("models", 0), "lists": ("lists", 0), "shelf": ("shelf", 0), "missed": ("missed", 0),
          "question": ("question", 1.8), "clubs_weak": ("clubs", 0.9), "clubs_medium": ("clubs", 1.8),
          "clubs_strong": ("clubs", 2.7)}


def synthetic(n_worlds, n_perm, label, out):
    kind, strength = WORLDS[label]
    got = [evaluate(*world(kind, 370000 + i, strength=strength), n_perm=n_perm) for i in range(n_worlds)]

    def tally(k):
        return {v: sum(r[k]["verdict"] == v for r in got) / n_worlds for v in ("CONFIRMED", "MARGINAL", "FALSIFIED", "UNDETERMINED")}

    def med(k, f):
        return float(np.nanmedian([r[k].get(f, np.nan) for r in got]))
    doc = {"synthetic": True, "world": label, "worlds": n_worlds, "permutations": n_perm, "H1": tally("H1_size"),
           "H1_median_r2": med("H1_size", "median_r2"), "H2": tally("H2_clubs"), "H2_rel": med("H2_clubs", "rel"),
           "H2_rel_same_questions": med("H2_clubs", "rel_same_questions"), "brands_in_H2": med("H2_clubs", "n_brands"),
           "H3": tally("H3_tier"), "H3_ratio": med("H3_tier", "ratio")}
    if out:
        Path(out).write_text(json.dumps(doc, indent=1) + "\n")
    print(json.dumps(doc))


# ---------------------------------------------------------------- real inputs
def gates(coding="corrected"):
    import archive_inputs as I
    data = I.naming(coding)
    n = [len(rated(a, both=True)) for a in data.values()]
    print(coding, json.dumps({"brands_H1": sum(len(rated(a)) for a in data.values()), "brands_H2": sum(n),
                              "pairs_H2": sum(k * (k - 1) // 2 for k in n), "namings": sum(len(a["named"]) for v in data.values() for a in v),
                              "per_category": {I.LABEL[c]: [len(a), len(rated(a)), len(rated(a, both=True))] for c, a in data.items()}}))
    return data


def run():
    import archive_inputs as I
    import lock_v1_37 as L
    commit = L.run_guard(OUT)
    reg = I.product_registry()
    tier = {(c, u): d["tier"] for c, us in reg.items() for u, d in us.items() if d["tier"]}
    names = {(c, u): d["name"] for c, us in reg.items() for u, d in us.items()}
    names.update({(c, x["unit_id"]): x["brand"] for c, us in I.service_coder()[1].items() for x in us})
    data = {k: gates(k) for k in I.CODINGS}
    res = evaluate(data["corrected"], tier, I.coi_units(reg), full=True, name=lambda c, b: names.get((c, b), b))
    for k in ("published", "before_apostrophe_fix"):
        r = evaluate(data[k], tier)
        r["changed"] = [h for h in ("H1_size", "H2_clubs", "H3_tier") if r[h]["verdict"] != res[h]["verdict"]]
        res["coding_" + k] = r
    res["coding_published"]["rivals"] = {c: rival_table(a, lambda b, c=c: names.get((c, b), b)) for c, a in data["published"].items()}
    res["lock_commit"] = commit
    res["scorer_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("written once:", OUT.name, {k: res[k]["verdict"] for k in ("H1_size", "H2_clubs", "H3_tier")}, "|", res["reading"])


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--synthetic", type=int, metavar="WORLDS")
    ap.add_argument("--kind", choices=list(WORLDS), default="size")
    ap.add_argument("--perm", type=int, default=199)
    ap.add_argument("--out")
    ap.add_argument("--gates", action="store_true")
    ap.add_argument("--run", action="store_true")
    a = ap.parse_args()
    if a.synthetic:
        synthetic(a.synthetic, a.perm, a.kind, a.out)
    elif a.gates:
        gates("published")
        gates("corrected")
    elif a.run:
        run()
    else:
        ap.print_help()
