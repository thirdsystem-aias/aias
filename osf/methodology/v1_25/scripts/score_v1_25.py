#!/usr/bin/env python3
"""AIAS v1.25 (proposed id; DRAFT r0, not locked): structured-data stability, Part II pass 1 -> pass 3.

Tests (PRE_REGISTRATION_v1_25_DRAFT_r0.md section 3):
  H_SDRI_Retest       PRIMARY    rho_w(SDRI_p1, SDRI_p3), one-sided permutation, seed 125001
  H_SDRI_Retest_site  SECONDARY  same on SDRI_site (indicators 1-5), seed 125002
  H_SDRI_Retest_kg    SECONDARY  same on SDRI_kg (indicators 6-8), seed 125003
  D_Change            descriptive: per-indicator flip shares, AQ4-form change shares, p1_outcome transitions
Bands (programme stability bars, v0.34 / v0.42): CONFIRMED rho >= 0.70 and p < 0.05; FALSIFIED rho < 0.50;
MARGINAL otherwise; UNDETERMINED with n < 30 paired units (after dropping categories with < 5 paired units) or
rho not computable (no variation).
Every statistic uses v1.13's locked scorer (read_sdri, paired, rho_w, perm_p, bootstrap_ci), imported unchanged and
checked against its lock-manifest SHA-256.

Modes
  --stage 1 --pass1 CSV --pass3 CSV   the real run, ONCE: refuses unless tag v1.25-prereg-r1 is on origin, the anchor
                                      names its commit and outputs/stage1/ is empty; refuses before opening any input.
  --dry-run DIR                       synthetic worlds only (no real file is read).
"""
import argparse
import csv
import hashlib
import json
import random
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASE = HERE.parent
REPO = PHASE.parents[2]
V113_SCRIPTS = REPO / "osf/methodology/v1_13/scripts"
V113_SCORER_SHA256 = "fee2e5530030730ca964bb080840db4ca3b66b68b8c1d1ae3bb988dbd17a8641"   # LOCK_MANIFEST_v1_13
sys.path.insert(0, str(V113_SCRIPTS))
import score_v1_13 as A  # noqa: E402  (v1.13's locked scorer, imported unchanged)

PHASE_ID, PREREG_TAG = "v1.25", "v1.25-prereg-r1"
ANCHOR = PHASE / "anchor" / "osf_anchor_v1_25.json"
OUT_DIR = PHASE / "outputs" / "stage1"
SEEDS = {"H_SDRI_Retest": 125001, "H_SDRI_Retest_site": 125002, "H_SDRI_Retest_kg": 125003,
         "bootstrap": 125004, "dry_run": 125090}
CONFIRM, FALSIFY, ALPHA, N_FLOOR = 0.70, 0.50, 0.05, 30
N_PERM, N_BOOT = 10_000, 2_000
INDICATORS = ("i1", "i2", "i3", "i4", "i5", "i6", "i7", "i8")
COI_BRANDS = ("Denon", "Chevrolet", "BMW", "Bentley", "Jack Daniel's", "Eucerin")   # S-COI (programme rule)
TESTS = (("H_SDRI_Retest", "SDRI"), ("H_SDRI_Retest_site", "SDRI_site"), ("H_SDRI_Retest_kg", "SDRI_kg"))


class Refused(SystemExit):
    pass


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def check_import():
    got = sha256(V113_SCRIPTS / "score_v1_13.py")
    if got != V113_SCORER_SHA256:
        raise Refused(f"v1.13 scorer hash {got} != lock manifest {V113_SCORER_SHA256}")
    return got


def verdict(rho, p, n):
    """Bands of section 3.1, in this order."""
    if n < N_FLOOR or rho is None:
        return "UNDETERMINED"
    if rho < FALSIFY:
        return "FALSIFIED"
    if rho >= CONFIRM and p is not None and p < ALPHA:
        return "CONFIRMED"
    return "MARGINAL"


def read_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def table(rows, column, exclude_names=()):
    """{(substrate, brand_id): value} for non-phantom rows (v1.13 read_sdri's rule), any column."""
    out = {}
    for r in rows:
        if str(r.get("phantom", "0")) == "1" or r.get("brand") in exclude_names:
            continue
        out[(r["substrate"], r["brand_id"])] = A._num(r.get(column))
    return out


def retest(p1_rows, p3_rows, column, seed, n_perm=N_PERM, n_boot=N_BOOT, exclude_names=()):
    x, y = table(p1_rows, column, exclude_names), table(p3_rows, column, exclude_names)
    keys, xs, ys, g, info = A.paired(x, y)
    rho = A.rho_w(xs, ys, g) if info["n"] >= 3 else None
    p = A.perm_p(ys, xs, g, rho, seed, "one", n_perm) if rho is not None else None   # pass 3 shuffled within category
    ci = A.bootstrap_ci(xs, ys, g, SEEDS["bootstrap"], n_boot) if rho is not None and n_boot else None
    return dict(info, column=column, seed=seed, rho_w=rho, p_one_sided=p, n_perm=n_perm, ci90=ci,
                verdict=verdict(rho, p, info["n"]))


def d_change(p1_rows, p3_rows):
    """Descriptive D_Change: units in both passes (non-phantom)."""
    a = {(r["substrate"], r["brand_id"]): r for r in p1_rows if str(r.get("phantom", "0")) != "1"}
    b = {(r["substrate"], r["brand_id"]): r for r in p3_rows if str(r.get("phantom", "0")) != "1"}
    both = sorted(set(a) & set(b))
    flips, trans = {}, {}
    site_changed = site_n = kg_changed = kg_n = 0
    for i in INDICATORS:
        pairs = [(a[k].get(i), b[k].get(i)) for k in both if a[k].get(i) not in ("", None) and b[k].get(i) not in ("", None)]
        flips[i] = {"n": len(pairs), "flipped": sum(1 for u, v in pairs if str(u) != str(v))}
    for k in both:
        t = f"{a[k].get('p1_outcome')}->{b[k].get('p1_outcome')}"
        trans[t] = trans.get(t, 0) + 1
        s1 = [a[k].get(i) for i in INDICATORS[:5]]
        s3 = [b[k].get(i) for i in INDICATORS[:5]]
        if all(v not in ("", None) for v in s1 + s3):
            site_n += 1
            site_changed += s1 != s3
        k1 = [a[k].get(i) for i in INDICATORS[5:]]
        k3 = [b[k].get(i) for i in INDICATORS[5:]]
        if all(v not in ("", None) for v in k1 + k3):
            kg_n += 1
            kg_changed += k1 != k3
    return {"units_in_both": len(both), "indicator_flips": flips, "p1_outcome_transitions": dict(sorted(trans.items())),
            "site_set_changed": {"n": site_n, "changed": site_changed}, "kg_set_changed": {"n": kg_n, "changed": kg_changed}}


def score(p1_rows, p3_rows, n_perm=N_PERM, n_boot=N_BOOT):
    out = {"phase": PHASE_ID, "tests": {}, "sensitivities": {}}
    for name, col in TESTS:
        out["tests"][name] = retest(p1_rows, p3_rows, col, SEEDS[name], n_perm, n_boot)
        out["sensitivities"][f"S-COI/{name}"] = retest(p1_rows, p3_rows, col, SEEDS[name], n_perm, 0, COI_BRANDS)
    out["D_Change"] = d_change(p1_rows, p3_rows)
    out["verdict_changes_under_sensitivities"] = [
        k for k, v in out["sensitivities"].items() if v["verdict"] != out["tests"][k.split("/")[1]]["verdict"]]
    return out


def tag_on_origin(tag):
    r = subprocess.run(["git", "-C", str(REPO), "ls-remote", "--tags", "origin", tag], capture_output=True, text=True)
    return r.returncode == 0 and tag in r.stdout


def guards():
    if not tag_on_origin(PREREG_TAG):
        raise Refused(f"tag {PREREG_TAG} is not on origin: nothing is scored before the lock")
    if not ANCHOR.exists():
        raise Refused(f"{ANCHOR} does not exist: the OSF anchor comes before scoring")
    commit = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", PREREG_TAG + "^{commit}"], text=True).strip()
    if json.loads(ANCHOR.read_text(encoding="utf-8")).get("commit") != commit:
        raise Refused("anchor does not name the lock commit")
    if OUT_DIR.exists() and any(OUT_DIR.iterdir()):
        raise Refused(f"{OUT_DIR} is not empty: Stage 1 runs exactly once")


# ----------------------------------------------------------------------------------------------- synthetic worlds
def synthetic_rows(seed, stability, n_per_cat=(16, 24, 24, 24, 24), unrated=0.15):
    """Two passes of a v1_13_sdri.csv-shaped table. stability = probability that each indicator keeps its pass-1
    value at pass 3 (otherwise redrawn from an independent propensity, so stability 0 is a true null). Brand
    propensities make units differ at each pass."""
    rng = random.Random(seed)
    p1, p3 = [], []
    for c, n in enumerate(n_per_cat):
        for j in range(n):
            prop, prop3 = rng.random(), rng.random()
            base = {"substrate": f"v{19 + c}", "brand_id": f"B{c}_{j}", "brand": f"Synthetic {c}-{j}", "phantom": "0",
                    "qid": "", "verified_alias": ""}
            ind1 = [int(rng.random() < prop) for _ in INDICATORS]
            ind3 = [v if rng.random() < stability else int(rng.random() < prop3) for v in ind1]
            for rows, ind in ((p1, ind1), (p3, ind3)):
                fetched = rng.random() >= unrated
                r = dict(base, p1_outcome="ok" if fetched else "blocked")
                for i, v in zip(INDICATORS, ind):
                    r[i] = str(v) if (fetched or INDICATORS.index(i) >= 5) else ""
                kg = sum(ind[5:]) / 3 * 100
                r["SDRI_kg"] = f"{kg:.4f}"
                r["SDRI_site"] = f"{sum(ind[:5]) / 5 * 100:.4f}" if fetched else ""
                r["SDRI"] = f"{sum(ind) / 8 * 100:.4f}" if fetched else ""
                rows.append(r)
    return p1, p3


def dry_run(out_dir, n_perm=N_PERM):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    worlds = {"stable (0.95)": 0.95, "moderate (0.60)": 0.60, "null (0.0)": 0.0}
    rec = {"phase": PHASE_ID, "scorer_sha256": sha256(__file__), "v113_scorer_sha256": check_import(),
           "n_perm": n_perm, "worlds": {}}
    for i, (name, s) in enumerate(worlds.items()):
        p1, p3 = synthetic_rows(SEEDS["dry_run"] + i, s)
        res = score(p1, p3, n_perm, 0)
        rec["worlds"][name] = {k: {"n": v["n"], "rho_w": v["rho_w"], "p": v["p_one_sided"], "verdict": v["verdict"]}
                               for k, v in res["tests"].items()}
    thin1, thin3 = synthetic_rows(SEEDS["dry_run"] + 9, 0.95, n_per_cat=(6, 6, 6, 6, 4))
    rec["worlds"]["thin (28 units)"] = {k: {"n": v["n"], "verdict": v["verdict"]}
                                        for k, v in score(thin1, thin3, n_perm, 0)["tests"].items()}
    path = out_dir / "dry_run_v1_25_r0.json"
    path.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    return rec, path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", type=int)
    ap.add_argument("--pass1")
    ap.add_argument("--pass3")
    ap.add_argument("--dry-run")
    ap.add_argument("--draws", type=int, default=N_PERM)
    a = ap.parse_args()
    if a.dry_run:
        rec, path = dry_run(a.dry_run, a.draws)
        print(json.dumps(rec["worlds"], indent=1))
        print("wrote", path)
        return
    if a.stage != 1 or not a.pass1 or not a.pass3:
        raise Refused("use --stage 1 --pass1 CSV --pass3 CSV, or --dry-run DIR")
    guards()                                   # before any input is opened
    imp = check_import()
    p1, p3 = read_rows(a.pass1), read_rows(a.pass3)
    out = score(p1, p3)
    out.update(prereg_tag=PREREG_TAG, v113_scorer_sha256=imp, scorer_sha256=sha256(__file__),
               inputs={"pass1": {"path": a.pass1, "sha256": sha256(a.pass1)},
                       "pass3": {"path": a.pass3, "sha256": sha256(a.pass3)}})
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "v125_verdicts.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
