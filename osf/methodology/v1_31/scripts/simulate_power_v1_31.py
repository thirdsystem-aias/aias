#!/usr/bin/env python3
"""v1.31 (proposed) power simulation, PREVIEW on fully synthetic worlds (draft r1, section 5).

No answer, judgement or score of any wave is read. The worlds are invented (parameters below, fixed before
the first run); the lock-time run rebuilds them from v1.21's published t5 structure (section 5, P9).

Imports, unchanged: v1.10's within_ranks / pooled_within_rho / perm_p (scripts/score_v1_10.py, blob checked)
and v1.16's fit_bt (taken from tag v1.16-prereg-r1 by git show, blob checked, extracted with ast).
Verdict rules: draft r1 section 4.2 (B1 guard: a primary is testable only if H21_Retest is not FALSIFIED),
with the shuffle null NOT simulated in this preview (treated as passed; the lock-time run adds it).
Pass criteria P1 to P8: draft r1 section 5, copied into CRITERIA below before the first run.
Usage (repository root): python3 osf/methodology/v1_31/scripts/simulate_power_v1_31.py --collections 100
Writes osf/methodology/v1_31/dryrun/power_preview_v1_31.json
"""
import argparse, ast, hashlib, json, os, subprocess, sys, time
import numpy as np

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
OUT = os.path.join(ROOT, "osf/methodology/v1_31/dryrun/power_preview_v1_31.json")
V110_BLOB = "0f8b981b2895a325b50629c85f8e0e6ce8e876f5"
V116_BLOB = "6f14cf84a78f83ebbcad22f6f43bdd588a7fa796"


def _blob(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


p110 = os.path.join(ROOT, "scripts/score_v1_10.py")
if _blob(open(p110, "rb").read()) != V110_BLOB:
    sys.exit("REFUSED: scripts/score_v1_10.py is not the v1.10-prereg-r2 blob")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import score_v1_10 as R  # noqa: E402

src = subprocess.run(["git", "show", "v1.16-prereg-r1:scripts/score_v1_16.py"], capture_output=True, check=True).stdout
if _blob(src) != V116_BLOB:
    sys.exit("REFUSED: score_v1_16.py at v1.16-prereg-r1 is not the pinned blob")
tree = ast.parse(src.decode())
keep = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in ("fit_bt", "_components"))
        or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "PRIOR" for t in n.targets))]
NS = {"np": np}
exec(compile(ast.Module(body=keep, type_ignores=[]), "score_v1_16_fit_bt", "exec"), NS)
fit_bt, PRIOR = NS["fit_bt"], NS["PRIOR"]

# ----------------------------------------------------------------------------- fixed design and world
CATS = [16, 24, 24, 24, 24]            # omnibus registry sizes
MODELS, QUESTIONS, RUNS = 3, 6, 2      # per category and set: 36 answers; single-run halves: 18
THRESH = np.array([-1.8, -0.9, 0.3, 1.5])   # latent -> valence -2..2 -> u = 25 (v + 2)
FLOOR_UNITS, MIN_CAT_UNITS, MIN_CATS, RATE_FLOOR = 20, 4, 3, 6
N_PERM_PREVIEW = 199
DEC = 9
SCENARIOS = {   # tau_p: brand-specific priming SD; tau_d: drift t5 -> new session; shift: uniform WP shift; nm: WN naming
    "NULL": dict(tau_p=0.0, tau_d=0.0, shift=0.0, nm=1.0),
    "P025": dict(tau_p=0.25, tau_d=0.0, shift=0.0, nm=1.0),
    "P050": dict(tau_p=0.5, tau_d=0.0, shift=0.0, nm=1.0),
    "P100": dict(tau_p=1.0, tau_d=0.0, shift=0.0, nm=1.0),
    "D050": dict(tau_p=0.0, tau_d=0.5, shift=0.0, nm=1.0),
    "D100": dict(tau_p=0.0, tau_d=1.0, shift=0.0, nm=1.0),
    "D050P100": dict(tau_p=1.0, tau_d=0.5, shift=0.0, nm=1.0),
    "U100": dict(tau_p=0.0, tau_d=0.0, shift=1.0, nm=1.0),
    "N070": dict(tau_p=0.0, tau_d=0.0, shift=0.0, nm=0.7)}
NOISE = [0.6, 1.0, 2.0]   # 2.0 added after a 3-collection smoke run gave null retest rho 0.83-0.94 at 0.6/1.0 (criteria unchanged)
CRITERIA = {
    "P1": "NULL: each primary FALSIFIED <= 5% and UNDETERMINED <= 10% (every noise level)",
    "P2": "NULL: each primary CONFIRMED >= 60% (every noise level)",
    "P3": "P100: each primary FALSIFIED >= 50% and CONFIRMED <= 20% (every noise level)",
    "P4": "D050P100: each primary CONFIRMED <= 30%, and H21_Same FALSIFIED >= 50% (every noise level)",
    "P5": "every scenario: median rated units per two-run set >= 30 and >= 3 categories entering in >= 95% of collections",
    "P6": "every scenario: single-run sets (H21_Same) median rated units >= 20 and testable in >= 90% of collections",
    "P7": "U100: H21_WP FALSIFIED <= 10% (every noise level)",
    "P8": "N070: H21_WN UNDETERMINED <= 20% (every noise level)"}


def world(rng):
    cats = []
    for n in CATS:
        i = np.arange(n)
        p = 0.7 * np.exp(-2.5 * i / (n - 1))
        zp = (-(i - i.mean())) / i.std()
        theta = 0.3 * zp + np.sqrt(1 - 0.09) * rng.standard_normal(n)
        cats.append(dict(n=n, p=p, theta=theta))
    return cats


def gen_set(rng, cat, theta, model_reg, sigma, shift=0.0, nm=1.0):
    """Answers of one set in one category: list of (brands, u) per answer, answers ordered run 1 then run 2."""
    answers = []
    for run in range(RUNS):
        for m in range(MODELS):
            for q in range(QUESTIONS):
                mult = rng.uniform(0.7, 1.3)
                named = np.nonzero(rng.random(cat["n"]) < np.minimum(1.0, cat["p"] * mult * nm))[0]
                reg = model_reg[m] + 0.4 * rng.standard_normal()
                z = theta[named] + reg + shift + sigma * rng.standard_normal(len(named))
                u = 25 * np.searchsorted(THRESH, z)
                answers.append((named, u))
    return answers


def tone(answers, n):
    W = np.zeros((n, n))
    contrib = np.zeros(n, int)
    adj = np.zeros((n, n), bool)
    for named, u in answers:
        if len(named) < 2:
            continue
        contrib[named] += 1
        for a in range(len(named)):
            for b in range(a + 1, len(named)):
                i, j = named[a], named[b]
                adj[i, j] = adj[j, i] = True
                if u[a] > u[b]:
                    W[i, j] += 1
                elif u[a] < u[b]:
                    W[j, i] += 1
                else:
                    W[i, j] += 0.5
                    W[j, i] += 0.5
    th = fit_bt(W, prior=PRIOR)
    lab = NS["_components"](adj)
    has = contrib > 0
    rated = np.zeros(n, bool)
    if has.any():
        labs, counts = np.unique(lab[has], return_counts=True)
        big = labs[np.argmax(counts)]
        rated = (contrib >= RATE_FLOOR) & (lab == big)
    return th, rated


def rho(setA, setB, seed):
    xs, ys, gs = [], [], []
    for c, ((ta, ra), (tb, rb)) in enumerate(zip(setA, setB)):
        both = ra & rb
        if both.sum() >= MIN_CAT_UNITS:
            xs.append(ta[both]); ys.append(tb[both]); gs.append(np.full(both.sum(), c))
    if len(xs) < MIN_CATS or sum(len(x) for x in xs) < FLOOR_UNITS:
        return None
    x, y, g = (np.round(np.concatenate(xs), DEC), np.round(np.concatenate(ys), DEC), np.concatenate(gs))
    r = R.pooled_within_rho(x, y, g)
    p = R.perm_p(x, y, g, r, seed, "one", n_draws=N_PERM_PREVIEW)
    return dict(rho=float(r), p=float(p), n=int(len(x)), cats=len(xs))


def retest_verdict(t):
    if t is None:
        return "U"
    if t["rho"] < 0.30 or t["p"] >= 0.05:
        return "F"
    return "C" if t["rho"] >= 0.50 else "M"


def primary(t, k):
    if t is None or k is None or retest_verdict(t) == "F":
        return "U"
    d = t["rho"] - k["rho"]
    if d <= 0.10 and k["p"] < 0.05:
        return "C"
    if d >= 0.25 or k["p"] >= 0.05:
        return "F"
    return "M"


def same_session(w1w2, c12, c21):
    if w1w2 is None or c12 is None or c21 is None or w1w2["rho"] < 0.30 or w1w2["p"] >= 0.05:
        return "U"
    d = w1w2["rho"] - (c12["rho"] + c21["rho"]) / 2
    pc = max(c12["p"], c21["p"])
    if d <= 0.10 and pc < 0.05:
        return "C"
    if d >= 0.25 or pc >= 0.05:
        return "F"
    return "M"


def collection(seed, sc, sigma):
    rng = np.random.default_rng(seed)
    cats = world(rng)
    model_reg = 0.3 * rng.standard_normal(MODELS)
    sets = {k: [] for k in ("t5", "W0", "WP", "WN", "W0r1", "W0r2", "WPr1", "WPr2", "WNr1", "WNr2")}
    for cat in cats:
        n = cat["n"]
        th0 = cat["theta"]
        thn = th0 + sc["tau_d"] * rng.standard_normal(n)
        thp = thn + sc["tau_p"] * rng.standard_normal(n)
        thm = thn + sc["tau_p"] * rng.standard_normal(n)
        A = {"t5": gen_set(rng, cat, th0, model_reg, sigma),
             "W0": gen_set(rng, cat, thn, model_reg, sigma),
             "WP": gen_set(rng, cat, thp, model_reg, sigma, shift=sc["shift"]),
             "WN": gen_set(rng, cat, thm, model_reg, sigma, nm=sc["nm"])}
        half = MODELS * QUESTIONS
        for k, ans in A.items():
            sets[k].append(tone(ans, n))
            if k != "t5":
                sets[k + "r1"].append(tone(ans[:half], n))
                sets[k + "r2"].append(tone(ans[half:], n))
    T = rho(sets["t5"], sets["W0"], seed + 1)
    K = {k: rho(sets["W0"], sets[k], seed + 2 + i) for i, k in enumerate(("WP", "WN"))}
    w12 = rho(sets["W0r1"], sets["W0r2"], seed + 5)
    S = {k: same_session(w12, rho(sets["W0r1"], sets[k + "r2"], seed + 6 + 2 * i),
                         rho(sets["W0r2"], sets[k + "r1"], seed + 7 + 2 * i)) for i, k in enumerate(("WP", "WN"))}
    rated = {k: int(sum(r.sum() for _, r in sets[k])) for k in ("t5", "W0", "WP", "WN", "W0r1", "WPr1", "WNr1")}
    cats_in = {k: (None if v is None else v["cats"]) for k, v in (("T", T), ("WP", K["WP"]), ("WN", K["WN"]))}
    return dict(T=T, retest=retest_verdict(T), WP=primary(T, K["WP"]), WN=primary(T, K["WN"]),
                same_WP=S["WP"], same_WN=S["WN"], rated=rated, cats_in=cats_in)


def share(rows, key, v):
    return round(100.0 * sum(r[key] == v for r in rows) / len(rows), 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--collections", type=int, default=100)
    a = ap.parse_args()
    t0 = time.time()
    out = {"preview": True, "collections_per_row": a.collections, "seed_base": 131300, "criteria": CRITERIA,
           "world": {"categories": CATS, "answers_per_set_and_category": MODELS * QUESTIONS * RUNS,
                     "naming": "p_i = 0.7 exp(-2.5 i/(n-1)) x U(0.7, 1.3) per answer",
                     "tone": "theta = 0.3 z_prominence + 0.954 N(0,1)", "register": "model 0.3, answer 0.4",
                     "thresholds": THRESH.tolist(), "noise_sd": NOISE, "perm_draws": N_PERM_PREVIEW,
                     "shuffle_null": "not simulated in the preview"},
           "rows": {}}
    row = 0
    for sname, sc in SCENARIOS.items():
        for sigma in NOISE:
            res = [collection(131300 + 1000 * row + c, sc, sigma) for c in range(a.collections)]
            row += 1
            summ = {h: {v: share(res, h, v) for v in "CMFU"} for h in ("retest", "WP", "WN", "same_WP", "same_WN")}
            summ["rated_median"] = {k: float(np.median([r["rated"][k] for r in res])) for k in res[0]["rated"]}
            summ["T_rho_median"] = float(np.median([r["T"]["rho"] for r in res if r["T"]])) if any(r["T"] for r in res) else None
            summ["cats3_share"] = {k: round(100.0 * sum((r["cats_in"][k] or 0) >= 3 for r in res) / len(res), 1)
                                   for k in ("T", "WP", "WN")}
            out["rows"][f"{sname}|sigma{sigma}"] = summ
            print(sname, sigma, json.dumps({h: summ[h] for h in ("WP", "WN", "same_WP")}), round(time.time() - t0), "s", flush=True)
    out["seconds"] = round(time.time() - t0, 1)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")


if __name__ == "__main__":
    main()
