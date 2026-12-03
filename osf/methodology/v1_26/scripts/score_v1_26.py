#!/usr/bin/env python3
"""
score_v1_26.py -- AIAS(TM) v1.26 (#33, Coverage Paper B: stability across question wording). DRAFT r0 skeleton.

IMPORTED, not forked: Paper A's locked scorer score_v1_12.py (tag v1.12-prereg-r1) supplies the answer index, the
probe design, beta / Cov* (Rasch-type null, floors), pi_cov, rho_w (centred), the permutation p, the bootstrap, the
n floor, MC_Situation and the separability and replication verdict functions. This file adds only what section 4 of
the v1.26 pre-registration defines: the three wording arms, the retest benchmark against Paper A's answers, the
wording verdicts, the overall verdict, the parity gates W-P0 to W-P3 and the exactly-once rule.

THE PRE-REGISTRATION PROSE IS AUTHORITATIVE; where it is silent the simplest faithful option is taken (SCORER_NOTES).

SCORER_NOTES
 W1 Answers of every arm are indexed by Paper A's CEP probe ID (paper_a_probe_id), so CEP j is the same situation in
    Paper A, W0, W1 and W2. One answer per (substrate, model, CEP, run) per arm.
 W2 Cov* per arm and panel = Paper A's coverage_table + cov_star_map on that arm's answers alone (floor 14, at least
    2 of 3 panel models naming); pi_cov likewise.
 W3 Retest benchmark rho_T = rho_w(Cov*_PaperA, Cov*_W0) on N3 (Paper A's answers of 2026-11-14/15 against this
    collection's W0 answers); one-sided permutation p, seed 125001.
 W4 Wording statistic rho_k = rho_w(Cov*_W0, Cov*_Wk) on the same panel, same session; one-sided p (seeds below).
 W5 Exactly once: --run refuses if outputs/SCORED_ONCE_v1_26.json or the verdict file exists; it writes the
    SCORED_ONCE record (commit, start time, input SHA-256) before any statistic. A crash after that is a DEVIATIONS
    entry, never a silent re-run.
 W6 No model API is called here. --run refuses before tag v1.26-prereg-r1 is on origin.
"""
import argparse
import collections
import hashlib
import json
import math
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
A_SCRIPTS = ROOT / "osf/methodology/v1_12/scripts"
sys.path.insert(0, str(A_SCRIPTS))
import score_v1_12 as A  # noqa: E402  (Paper A's locked scorer, imported unchanged)

PHASE_ID = "v1.26"
PREREG_TAG = "v1.26-prereg-r1"
V125 = ROOT / "osf/methodology/v1_26"
PROBES_PATH = V125 / "prereg/probes_v1_26.jsonl"
RAW_PATH = V125 / "data/v126_raw.jsonl"
CODED_DIR = V125 / "data/coded"
OUT_DIR = V125 / "outputs"
VERDICTS_PATH = OUT_DIR / "v126_verdicts.json"
SCORED_ONCE_PATH = OUT_DIR / "SCORED_ONCE_v1_26.json"
A_MANIFEST = ROOT / "osf/methodology/v1_12/prereg/LOCK_MANIFEST_v1_12.sha256"
A_UNIT_TABLE = ROOT / "osf/methodology/v1_12/v112_unit_table.csv"
A_CODED = ROOT / "osf/methodology/v1_12/data/coded"

FABLE, GPT6, GPT62, GEM4 = "claude-fable-5-2", "gpt-6-astra", "gpt-6.2-astra", "gemini-4-argon"
MODELS = [FABLE, GPT62, GEM4, GPT6]
PANELS = {"N3": [FABLE, GPT6, GEM4], "NF": [FABLE, GPT62, GEM4]}
PRIMARY_PANEL = "N3"
ARMS, VARIANTS = ["W0", "W1", "W2"], ["W1", "W2"]
SEEDS = {"H33_Retest": 125001, "H33_W1": 125002, "H33_W2": 125003, "H33_Sep_W1": 125004, "H33_Sep_W2": 125005,
         "H33_NF_W1": 125006, "H33_NF_W2": 125007}
RET_CONF, RET_FALS = 0.50, 0.30             # H33_Retest: Paper A's H4 reliability bands (section 4.2)
BENCH_MIN = 0.30                            # below it the benchmark cannot test wording: UNDETERMINED (section 4.3)
GAP_CONF, GAP_FALS = 0.10, 0.25             # Delta_k = rho_T - rho_k (section 4.3)
ALPHA = 0.05
NAN = float("nan")


class Refused(RuntimeError):
    pass


def _finite(v):
    return v is not None and isinstance(v, (int, float)) and math.isfinite(v)


# ------------------------------------------------------------------ answers and Cov*
def index_arm(rows, design_ceps, arm=None):
    """rows: {substrate, model, paper_a_probe_id (or probe_id), run, brands}; CEP answers only (W1)."""
    cep_ids = {p for v in design_ceps.values() for p in v}
    out = {}
    for r in rows:
        if arm is not None and r.get("arm") != arm:
            continue
        pid = r.get("paper_a_probe_id", r.get("probe_id"))
        if pid not in cep_ids:
            continue
        k = (r["substrate"], r["model"], pid, int(r["run"]))
        if k in out:
            raise ValueError(f"duplicate answer {k} in arm {arm}")
        out[k] = frozenset(r["brands"])
    return out


def cov_maps(ans, brands_by_sub, ceps_by_sub, panel, null="rasch", floor=None):
    tab = A.coverage_table(ans, brands_by_sub, ceps_by_sub, panel, null)
    floor = A.FLOOR_FULL if floor is None else floor
    units = sorted({(s, b) for (s, b, _m) in tab})
    cs = {u: A.cov_star(tab, u[0], u[1], panel, floor)["cov_star"] for u in units}
    return cs, A.pi_cov_map(tab, panel)


def rho_stat(xd, yd, seed, sided="one", n_perm=A.N_PERM, n_boot=A.N_BOOT):
    """Paper A's rho_test; with n_boot = 0 (power simulation only) the bootstrap is skipped."""
    if n_boot > 0:
        return A.rho_test(xd, yd, seed, sided, n_perm=n_perm, n_boot=n_boot)
    keys, x, y, g, info = A.paired(xd, yd)
    out = dict(info, sided=sided, seed=seed, below_n_floor=A.below_n_floor(info))
    rho = A.rho_w(x, y, g) if info["n"] >= 3 else NAN
    out["rho_w"] = rho
    out["p_perm"] = A.perm_p(x, y, g, rho, seed, sided, n_perm) if _finite(rho) and n_perm > 0 else NAN
    return out


# ------------------------------------------------------------------ verdicts (section 4)
def verdict_retest(t):
    """H33_Retest (section 4.2), Paper A's H4 bands applied to rho_T: CONFIRMED iff rho_T >= 0.50 and one-sided
    p < 0.05; FALSIFIED iff rho_T < 0.30 or p >= 0.05; MARGINAL otherwise; UNDETERMINED below the n floor."""
    r, p = t.get("rho_w", NAN), t.get("p_perm", NAN)
    if t.get("below_n_floor", True) or not (_finite(r) and _finite(p)):
        return "UNDETERMINED"
    if r >= RET_CONF and p < ALPHA:
        return "CONFIRMED"
    if r < RET_FALS or p >= ALPHA:
        return "FALSIFIED"
    return "MARGINAL"


def verdict_wording(tk, tT):
    """H33_Wk (section 4.3). Delta_k = rho_T - rho_k. UNDETERMINED if either test misses the n floor or the benchmark
    rho_T < 0.30. Else CONFIRMED iff Delta_k <= 0.10 and one-sided p_k < 0.05; FALSIFIED iff Delta_k >= 0.25 or
    p_k >= 0.05; MARGINAL otherwise."""
    rk, p, rT = tk.get("rho_w", NAN), tk.get("p_perm", NAN), tT.get("rho_w", NAN)
    if tk.get("below_n_floor", True) or tT.get("below_n_floor", True):
        return "UNDETERMINED"
    if not (_finite(rk) and _finite(p) and _finite(rT)) or rT < BENCH_MIN:
        return "UNDETERMINED"
    delta = rT - rk
    if delta <= GAP_CONF and p < ALPHA:
        return "CONFIRMED"
    if delta >= GAP_FALS or p >= ALPHA:
        return "FALSIFIED"
    return "MARGINAL"


def verdict_overall(v1, v2):
    """Study verdict on the two primaries: FALSIFIED if either is FALSIFIED; else UNDETERMINED if either is; else
    CONFIRMED if both are; else MARGINAL."""
    vs = (v1, v2)
    if "FALSIFIED" in vs:
        return "FALSIFIED"
    if "UNDETERMINED" in vs:
        return "UNDETERMINED"
    if vs == ("CONFIRMED", "CONFIRMED"):
        return "CONFIRMED"
    return "MARGINAL"


# ------------------------------------------------------------------ analysis (pure; real, dry run and simulation)
def analyse(arm_ans, paper_a_ans, brands_by_sub, ceps_by_sub, arm_ctl=None, n_perm=A.N_PERM, n_boot=A.N_BOOT,
            with_mc=True):
    """arm_ans: {arm: answer index}; paper_a_ans: Paper A's CEP answer index (N3 models at least)."""
    doc = {"phase": PHASE_ID, "primary_panel": PRIMARY_PANEL, "panels": PANELS, "tests": {}, "verdicts": {}}
    cs, pi = {}, {}
    for pan, models in PANELS.items():
        for arm in ARMS:
            cs[(pan, arm)], pi[(pan, arm)] = cov_maps(arm_ans[arm], brands_by_sub, ceps_by_sub, models)
    csA, _ = cov_maps(paper_a_ans, brands_by_sub, ceps_by_sub, PANELS["N3"])
    T = doc["tests"]
    T["H33_Retest"] = rho_stat(csA, cs[("N3", "W0")], SEEDS["H33_Retest"], "one", n_perm, n_boot)
    for k in VARIANTS:
        T[f"H33_{k}"] = rho_stat(cs[("N3", "W0")], cs[("N3", k)], SEEDS[f"H33_{k}"], "one", n_perm, n_boot)
        T[f"H33_Sep_{k}"] = rho_stat(cs[("N3", k)], pi[("N3", k)], SEEDS[f"H33_Sep_{k}"], "two", n_perm, n_boot)
        T[f"H33_NF_{k}"] = rho_stat(cs[("NF", "W0")], cs[("NF", k)], SEEDS[f"H33_NF_{k}"], "one", n_perm, n_boot)
    V = doc["verdicts"]
    V["H33_Retest"] = verdict_retest(T["H33_Retest"])
    for k in VARIANTS:
        V[f"H33_{k}"] = verdict_wording(T[f"H33_{k}"], T["H33_Retest"])
        V[f"H33_Sep_{k}"] = A.verdict_separability(T[f"H33_Sep_{k}"])
        V[f"H33_NF_{k}"] = verdict_wording(T[f"H33_NF_{k}"], T["H33_Retest"])
    V["overall"] = verdict_overall(V["H33_W1"], V["H33_W2"])
    doc["rated"] = {f"{p}/{a}": sum(v is not None for v in cs[(p, a)].values()) for (p, a) in cs}
    doc["rated"]["N3/PaperA"] = sum(v is not None for v in csA.values())
    if with_mc and arm_ctl is not None:
        doc["MC_Situation"] = {arm: A.mc_situation(arm_ans[arm], arm_ctl.get(arm, {}), PANELS["N3"]) for arm in ARMS}
    return doc


# ------------------------------------------------------------------ Paper A inputs and parity gates
def paper_a_inputs():
    rows, registry = A.read_coded(A_CODED)
    design = A.probe_design(A.load_probes())
    named, keys = collections.defaultdict(set), set()
    for r in rows:
        if design["role"][r["probe_id"]] != "CEP":
            continue
        k = (r["substrate"], r["model"], r["probe_id"], r["run"])
        keys.add(k)
        if r["mentioned"]:
            named[k].add(r["brand"])
    ans = {k: frozenset(named[k]) for k in keys}
    brands = {s: sorted(registry[s]) for s in registry}
    return ans, brands, design


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def parity_w_p0():
    """W-P0: the imported Paper A scorer is the file listed in Paper A's lock manifest."""
    got = sha256_file(A_SCRIPTS / "score_v1_12.py")
    listed = [ln.split()[0] for ln in A_MANIFEST.read_text().splitlines()
              if ln.strip().endswith("osf/methodology/v1_12/scripts/score_v1_12.py")]
    return {"gate": "W-P0", "imported": got, "manifest": listed, "pass": bool(listed) and got == listed[0]}


def parity_w_p1():
    """W-P1: Paper A's Cov* on N3, recomputed through the import, equals Paper A's unit table for every unit."""
    import csv
    ans, brands, design = paper_a_inputs()
    cs, _ = cov_maps(ans, brands, design["ceps"], PANELS["N3"])
    with open(A_UNIT_TABLE, encoding="utf-8") as f:
        ut = {(r["substrate"], r["brand"]): r["cov_star_N3"] for r in csv.DictReader(f)}
    bad = []
    for u in sorted(set(cs) | set(ut)):
        a, b = cs.get(u), ut.get(u)
        b = float(b) if b not in (None, "") else None
        if (a is None) != (b is None) or (a is not None and abs(a - b) > 1e-9):
            bad.append({"unit": list(u), "recomputed": a, "unit_table": b})
    return {"gate": "W-P1", "units": len(ut), "rated": sum(v is not None for v in cs.values()), "mismatches": bad,
            "pass": not bad}


# ------------------------------------------------------------------ real run (refuses before the lock)
def _git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True).stdout.strip()


def exactly_once_guard():
    for p in (SCORED_ONCE_PATH, VERDICTS_PATH):
        if p.exists():
            raise Refused(f"{p.name} exists: v1.26 is scored exactly once (SCORER_NOTES W5); any re-run needs a "
                          "DEVIATIONS entry and a new output name")


def prereg_tag_guard():
    if PREREG_TAG not in _git("ls-remote", "--tags", "origin", PREREG_TAG):
        raise Refused(f"tag {PREREG_TAG} is not on origin: nothing is scored before the lock")


def run_real():
    prereg_tag_guard()
    exactly_once_guard()
    for g in (parity_w_p0(), parity_w_p1()):
        if not g["pass"]:
            raise Refused(f"{g['gate']} failed: {g}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    SCORED_ONCE_PATH.write_text(json.dumps({"phase": PHASE_ID, "commit": _git("rev-parse", "HEAD"),
                                            "started_utc": datetime.now(timezone.utc).isoformat(),
                                            "raw_sha256": sha256_file(RAW_PATH)}, indent=2) + "\n")
    raise NotImplementedError("r0 skeleton: coding of v126_raw.jsonl through Paper A's coder is written and tested "
                              "before the lock (open item 6)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parity", action="store_true", help="W-P0 and W-P1 on Paper A's locked data (no new data)")
    ap.add_argument("--run", action="store_true", help="the one real scoring run (refuses before the lock)")
    a = ap.parse_args()
    if a.parity:
        print(json.dumps([parity_w_p0(), {k: v for k, v in parity_w_p1().items() if k != "mismatches"}], indent=1))
    elif a.run:
        run_real()
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
