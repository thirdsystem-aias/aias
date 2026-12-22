#!/usr/bin/env python3
"""Scorer for the brand-size study (PRE_REGISTRATION_v0_67.md). Runs once, after the lock.

  inclusion   coded here from archived answers with the locked aliases (no model is called)
  size        registries/*.csv
  search      data/search_interest.csv from acquire_search.py: category,unit_id,search_4w,search_52w

Statistics. Within each category every variable is ranked (average ranks for ties) and centered.
rho = Pearson r of the centered ranks pooled over categories. The partial is computed from the three
pooled correlations, and the primary partial is corrected for a size measure of reliability 0.80.
Interval: percentile bootstrap, units resampled within category, ranks recomputed.
p: Freedman-Lane permutation within category (one-sided for a positive association).
"""
import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
TAG = "v0.67-prereg-r1"
SEEDS = {"size": 960001, "beyond": 960002, "secondary": 960003}
RAW = {  # sha256 of the archived answers, by role
    "cars_wave4": "f3109091f51af7899098d83a1d7b2080a26a06824caa5f6fc0486f3d6196d4bf",
    "cars_wave5": "457ba68b4918670b2dee9a508c2e83bf5b2dad18477dd638aa0a1037b682a3eb",
    "chains": "4b4f06b5e653d0216d06a40212affd66f027ff1900a9fbeabc9777572c95825e",
}
EXPECTED = {"CAR": 108, "QSR": 54}          # answered calls: 6 questions x 3 models x 3 runs (x 2 waves for cars)
REL_INCLUSION, REL_INCLUSION_ALT = 0.72, (0.60, 1.0)
REL_SIZE = 0.80                              # chosen by rule_tradeoff.py; see the registration, section 6
REL_FIRM = 0.70                              # a pass is firm when it also holds here
REL_SIZE_GRID = tuple(round(1 - 0.05 * i, 2) for i in range(11))      # 1.00 down to 0.50
MIN_N, MIN_PER_CAT, MIN_CARS = 80, 35, 40


LOCKED = ["prereg/PRE_REGISTRATION_v0_67.md", "prereg/SIZE_DATA_AUDIT.md", "prereg/rule_tradeoff.json",
          "prereg/operating_characteristics.json", "registries/cars.csv", "registries/fast_food_chains.csv",
          "scripts/make_registries.py", "scripts/score_brand_size.py", "scripts/acquire_search.py",
          "scripts/trends_common_v0_43.py", "scripts/rule_tradeoff.py", "scripts/operating_characteristics.py",
          "scripts/make_manifest.py", "scripts/tests/test_score_brand_size.py", "scripts/tests/test_acquire_search.py"]


# ----------------------------------------------------------------- coding
MD_LINK_RE = re.compile(
    r"\[([^\]]*)\]\(\s*(?:<[^>]*>|(?:[^()\s]|\([^()\s]*\))+)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)")
URL_RE = re.compile(r"https?://[^\s<>\"'\])]+", re.I)
_TRANS = str.maketrans({"\u2018": "'", "\u2019": "'", "\u02bc": "'", "\u2010": "-", "\u2011": "-",
                        "\u2012": "-", "\u00a0": " ", "\u202f": " "})


def normalize(t):
    return unicodedata.normalize("NFC", t or "").translate(_TRANS)


def clean(t):
    return normalize(URL_RE.sub(" ", MD_LINK_RE.sub(r"\1", t or "")))


def compile_unit(u):
    fl = 0 if u["match_rule"] == "cs" else re.I
    alts = "|".join(re.escape(normalize(a)) for a in sorted(u["aliases"].split("|"), key=len, reverse=True))
    return re.compile(r"(?<![^\W_])(?:" + alts + r")(?![^\W_])", fl)


def read_answers(path, substrate):
    """Last answered attempt per call; category questions, web search off."""
    best = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            if r["phase"] != "B" or r["substrate"] != substrate or r["condition"] != "S0":
                continue
            if r.get("status") == "ok" and (r.get("text") or "").strip() and not r.get("error"):
                best[r["call_id"]] = r
    return list(best.values())


def inclusion(units, answers):
    """{unit_id: {all, standing, popularity}}: share of answers that name the unit."""
    q = [int(str(a["frame_id"])[1]) for a in answers]
    txt = [clean(a["text"]) for a in answers]
    out = {}
    for u in units:
        p = compile_unit(u)
        hit = np.array([bool(p.search(t)) for t in txt], float)
        st = np.array(q) <= 3
        out[u["unit_id"]] = {"all": hit.mean(), "standing": hit[st].mean(), "other_three": hit[~st].mean()}
    return out


# ----------------------------------------------------------------- statistics
def cranks(a):
    """Centered ranks along the last axis."""
    r = rankdata(a, axis=-1)
    return r - r.mean(axis=-1, keepdims=True)


def pooled(parts):
    """parts: list over categories of arrays (3,B,n) in the order y, x, z. Returns r_yx, r_yz, r_xz."""
    R = np.concatenate([cranks(np.round(p, 10)) for p in parts], axis=-1)
    y, x, z = R
    with np.errstate(invalid="ignore", divide="ignore"):
        c = lambda a, b: (a * b).sum(-1) / np.sqrt((a * a).sum(-1) * (b * b).sum(-1))
        return c(y, x), c(y, z), c(x, z)


def partial(ryx, ryz, rxz, rel=1.0):
    """Partial r of y and x given z; z's correlations are divided by sqrt(rel) for error in z."""
    ryz, rxz = ryz / np.sqrt(rel), rxz / np.sqrt(rel)
    d = (1 - ryz ** 2) * (1 - rxz ** 2)
    ok = (np.abs(ryz) < 1) & (np.abs(rxz) < 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(ok, (ryx - ryz * rxz) / np.sqrt(np.where(ok, d, np.nan)), np.nan)


def strata(rows, y, x, z):
    out = []
    for c in sorted({r["category"] for r in rows}):
        rs = [r for r in rows if r["category"] == c]
        out.append(np.array([[r[k] for r in rs] for k in (y, x, z)], float))
    return out


def boot(parts, B, rng):
    res = []
    for p in parts:
        idx = rng.integers(0, p.shape[1], size=(B, p.shape[1]))
        res.append(p[:, idx])
    return pooled(res)


def pct(a, q=(2.5, 97.5)):
    a = a[~np.isnan(a)]
    return [float(v) for v in np.percentile(a, q)] if len(a) else [None, None]


def perm_partial(parts, B, rng):
    """Freedman-Lane: residual ranks of y given z, shuffled within category, plus the fitted part."""
    R = [cranks(np.round(p, 10)) for p in parts]
    zz = sum((r[2] ** 2).sum() for r in R)
    b = sum((r[0] * r[2]).sum() for r in R) / zz
    Y, X, Z = [], [], []
    for r in R:
        fit = b * r[2]
        e = r[0] - fit
        i = np.argsort(rng.random((B, e.size)), axis=1)
        Y.append(fit + e[i])
        X.append(np.broadcast_to(r[1], (B, e.size)))
        Z.append(np.broadcast_to(r[2], (B, e.size)))
    y, x, z = (np.concatenate(v, axis=1) for v in (Y, X, Z))
    c = lambda a, bb: (a * bb).sum(-1) / np.sqrt((a * a).sum(-1) * (bb * bb).sum(-1))
    return partial(c(y, x), c(y, z), c(x, z))


# ----------------------------------------------------------------- decision rules
def rule_size(rho, lo):
    if rho >= 0.40 and lo > 0:
        return "met"
    return "failed" if rho < 0.20 else "between"


def rule_share(lo, hi):
    if lo > 0.50:
        return "size explains most of it"
    return "size explains less than half" if hi < 0.50 else "unresolved"


def rule_beyond(lo, hi):
    """Read on the partial corrected for a size measure of reliability 0.80."""
    if lo is None or hi is None:
        return "inconclusive"
    return "passed" if lo > 0 else ("ruled out at 0.20" if hi < 0.20 else "inconclusive")


def grade_beyond(result, lo_firm):
    """A pass is firm when the interval also lies above zero at an assumed reliability of 0.70."""
    if result != "passed":
        return None
    return "firm" if lo_firm is not None and lo_firm > 0 else "holds only if sales measure size well"


def share(rho, rel):
    return float(min(1.0, max(rho, 0.0) ** 2 / rel))


def share_interval(lo, hi, rel_inc=REL_INCLUSION):
    """Lower end as if sales measured size without error, upper end as if with reliability 0.80."""
    return [share(lo, rel_inc), share(hi, rel_inc * REL_SIZE)]


def corrected_interval(triple, rel):
    d = partial(*triple, rel)
    bad = np.isnan(d).mean() > 0.05
    return ([None, None] if bad else pct(d)), int(np.isnan(d).sum())


def analyze(rows, y="inc_all", x="search_4w", z="size", B=10000, rng_size=None, rng_beyond=None):
    parts = strata(rows, y, x, z)
    r1 = rng_size or np.random.default_rng(SEEDS["size"])
    r2 = rng_beyond or np.random.default_rng(SEEDS["beyond"])
    ryx, ryz, rxz = (float(v[0]) for v in pooled([p[:, None, :] for p in parts]))
    cats = sorted({r["category"] for r in rows})
    s_ci = pct(boot(parts, B, r1)[1])
    sh = {str(rel): {"estimate_if_sales_are_size": share(ryz, rel), "interval": share_interval(*s_ci, rel)}
          for rel in (REL_INCLUSION, *REL_INCLUSION_ALT)}
    out = {"n": len(rows), "n_by_category": {c: sum(r["category"] == c for r in rows) for c in cats},
           "share_at_zero": {c: float(np.mean([r[y] == 0 for r in rows if r["category"] == c])) for c in cats},
           "size": {"rho": ryz, "ci95": s_ci, "result": rule_size(ryz, s_ci[0]), "share_of_rank_variance": sh,
                    "share_result": rule_share(*sh[str(REL_INCLUSION)]["interval"])},
           "search_and_inclusion": ryx, "search_and_size": rxz}
    perm = perm_partial(parts, B, r2)
    draws = boot(parts, B, r2)
    grid = {}
    for rel in REL_SIZE_GRID:
        est = float(partial(ryx, ryz, rxz, rel))
        ci, bad = corrected_interval(draws, rel)
        grid[str(rel)] = {"partial": None if np.isnan(est) else est, "ci95": ci if not np.isnan(est) else [None, None],
                          "undefined_draws": bad}
    holds = []
    for rel in REL_SIZE_GRID:                 # from 1.00 downward, stopping at the first failure
        lo = grid[str(rel)]["ci95"][0]
        if lo is None or lo <= 0:
            break
        holds.append(rel)
    g, ps = grid[str(REL_SIZE)], perm[~np.isnan(perm)]
    raw = grid["1.0"]["partial"]
    out["beyond_size"] = {"partial": g["partial"], "ci95": g["ci95"], "result": rule_beyond(*g["ci95"]),
                          "grade": grade_beyond(rule_beyond(*g["ci95"]), grid[str(REL_FIRM)]["ci95"][0]),
                          "uncorrected": grid["1.0"], "above_zero_down_to_reliability": min(holds) if holds else None,
                          "p_one_sided_uncorrected": float((1 + (ps >= raw - 1e-12).sum()) / (len(ps) + 1)),
                          "by_reliability_of_size": grid}
    return out


def flagged(rows):
    """Units whose mean weekly index in the main window is 3 or lower, where rounding hides the order."""
    return {c: [r["unit_id"] for r in rows if r["category"] == c and (r.get("index_4w") or 0) <= 3]
            for c in ("CAR", "QSR")}


def leave_one_out(rows, **kw):
    y, x, z = kw.get("y", "inc_all"), kw.get("x", "search_4w"), kw.get("z", "size")
    v = {}
    for i, r in enumerate(rows):
        p = pooled([q[:, None, :] for q in strata(rows[:i] + rows[i + 1:], y, x, z)])
        v[r["unit_id"]] = float(partial(*p, REL_SIZE)[0])
    v = {k: q for k, q in v.items() if not np.isnan(q)}
    k = sorted(v, key=v.get)
    if not k:
        return None
    return {"min": [k[0], v[k[0]]], "max": [k[-1], v[k[-1]]]}


def complete(rows):
    need = ("inc_all", "inc_standing", "inc_other", "size", "search_52w", "search_4w")
    return [r for r in rows if all(r.get(k) is not None for k in need)]


def score(rows, B=10000):
    ok = complete(rows)
    cars = [r for r in ok if r["category"] == "CAR"]
    n_cat = {c: sum(r["category"] == c for r in ok) for c in ("CAR", "QSR")}
    lab = lambda good: "registered test" if good else "exploratory: too few complete units"
    q1, q2 = analyze(cars, B=B), analyze(ok, B=B)
    out = {"dropped_units": sorted(set(r["unit_id"] for r in rows) - set(r["unit_id"] for r in ok)),
           "question_1_cars": {"label": lab(len(cars) >= MIN_CARS), "n": len(cars), **q1["size"]},
           "question_2_all": {"label": lab(len(ok) >= MIN_N and min(n_cat.values()) >= MIN_PER_CAT), "n": len(ok),
                              **q2["beyond_size"]},
           "low_search_index": flagged(ok), "all_units": q2, "leave_one_out_partial": leave_one_out(ok)}
    rng = np.random.default_rng(SEEDS["secondary"])
    sec = {
        "units_never_scored_before": ([r for r in ok if not r["scored_before"]], {}),
        "cars_only": (cars, {}),
        "chains_only": ([r for r in ok if r["category"] == "QSR"], {}),
        "standing_questions": (ok, {"y": "inc_standing"}),
        "other_three_questions": (ok, {"y": "inc_other"}),
        "search_over_52_weeks": (ok, {"x": "search_52w"}),
        "without_estimated_sales": ([r for r in ok if not r["estimate"]], {}),
        "without_low_search_index": ([r for r in ok if (r.get("index_4w") or 0) > 3], {}),
        "without_agency_ties": ([r for r in ok if not r["agency_tie"]], {}),
    }
    out["secondary"] = {k: analyze(rs, B=B, rng_size=rng, rng_beyond=rng, **kw) if len(rs) >= 10 else None
                        for k, (rs, kw) in sec.items()}
    return out


# ----------------------------------------------------------------- real data, guarded
def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def guard():
    """Refuse real data until the tag is on origin, the anchor exists and every locked file is unchanged."""
    r = subprocess.run(["git", "-C", str(ROOT), "ls-remote", "--tags", "origin", TAG],
                       capture_output=True, text=True, timeout=60)
    if r.returncode or f"refs/tags/{TAG}" not in r.stdout:
        raise SystemExit(f"refused: tag {TAG} is not on origin")
    if not (HERE / "anchor/osf_anchor.json").exists():
        raise SystemExit("refused: no registry anchor file")
    man = HERE / "prereg/LOCK_MANIFEST.sha256"
    if not man.exists():
        raise SystemExit("refused: no lock manifest")
    def tagged(f):
        g = subprocess.run(["git", "-C", str(ROOT), "show", f"{TAG}:osf/v67/{f}"], capture_output=True, timeout=60)
        return g.stdout if g.returncode == 0 else None
    local = subprocess.run(["git", "-C", str(ROOT), "rev-parse", TAG], capture_output=True, text=True, timeout=60)
    if local.stdout.strip() != r.stdout.split()[0]:
        raise SystemExit("refused: the local tag is not the tag on origin")
    if tagged("prereg/LOCK_MANIFEST.sha256") != man.read_bytes():
        raise SystemExit("refused: the lock manifest differs from the tagged one")
    listed = dict(reversed(line.split(maxsplit=1)) for line in man.read_text().splitlines())
    if not set(LOCKED) <= set(listed):
        raise SystemExit("refused: the lock manifest does not list every locked file")
    for f, h in listed.items():
        if sha256(HERE / f) != h:
            raise SystemExit(f"refused: {f} differs from the lock manifest")


def load_units():
    u = []
    for f in ("cars.csv", "fast_food_chains.csv"):
        with open(HERE / "registries" / f, encoding="utf-8", newline="") as fh:
            u += list(csv.DictReader(fh))
    return u


def assemble(units, answers_by_cat, search):
    rows = []
    for cat in ("CAR", "QSR"):
        us = [u for u in units if u["category"] == cat]
        inc = inclusion(us, answers_by_cat[cat])
        for u in us:
            s = search.get((cat, u["unit_id"]), {})
            rows.append({"category": cat, "unit_id": u["unit_id"], "size": -float(u["size_rank"]),
                         "estimate": u["estimate"] == "1", "scored_before": u["scored_before"] == "1",
                         "agency_tie": u["agency_tie"] == "1",
                         "inc_all": inc[u["unit_id"]]["all"], "inc_standing": inc[u["unit_id"]]["standing"],
                         "inc_other": inc[u["unit_id"]]["other_three"],
                         "search_52w": s.get("search_52w"), "search_4w": s.get("search_4w"),
                         "index_4w": s.get("index_4w")})
    return rows


def main():
    ap = argparse.ArgumentParser()
    for k in RAW:
        ap.add_argument("--" + k.replace("_", "-"), required=True)
    ap.add_argument("--search", required=True)
    a = ap.parse_args()
    a.out = str(HERE / "v67_results.json")
    guard()
    if Path(a.out).exists():
        raise SystemExit(f"refused: {a.out} exists; the scoring runs once")
    for k, h in RAW.items():
        if sha256(getattr(a, k)) != h:
            raise SystemExit(f"refused: {k} is not the archived file")
    ans = {"CAR": read_answers(a.cars_wave4, "v22") + read_answers(a.cars_wave5, "v22"),
           "QSR": read_answers(a.chains, "QSR")}
    for c, n in EXPECTED.items():
        if len(ans[c]) != n:
            raise SystemExit(f"refused: {c} has {len(ans[c])} answers, expected {n}")
    with open(a.search, encoding="utf-8", newline="") as fh:
        num = lambda v: float(v) if v not in ("", None) else None
        search = {(r["category"], r["unit_id"]): {k: num(r[k]) for k in ("search_52w", "search_4w", "index_4w")}
                  for r in csv.DictReader(fh)}
    rows = assemble(load_units(), ans, search)
    res = score(rows)
    res["unit_table"] = rows
    Path(a.out).write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    a, b = res["question_1_cars"], res["question_2_all"]
    print("1 |", a["label"], "|", a["result"], "|", a["share_result"])
    print("2 |", b["label"], "|", b["result"], "|", b["grade"], "| above zero down to reliability",
          b["above_zero_down_to_reliability"])


if __name__ == "__main__":
    sys.exit(main())
