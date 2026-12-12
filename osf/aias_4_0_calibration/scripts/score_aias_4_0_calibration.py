#!/usr/bin/env python3
"""score_aias_4_0_calibration.py

AIAS(TM) 4.0 calibration pre-registration (r1): the single scorer. Standard library only. No model call, no network call,
no random draw (no permutation, no bootstrap, so no seed). Every threshold, pin and sentence is read from
config_aias_4_0_calibration.py.

What it does, in this order (pre-registration sections 2 to 6):
  1. reads GR (and its labels) from v1.34's Stage 1 file; a missing file reads as NOT RUN, an unreadable file refuses;
  2. checks every pinned input (git blob or SHA-256) and writes the inputs and checks records;
  3. if GR is PASS: reads v1.34's frozen per-unit values, runs the parity gates PG1 to PG3 and the pre-calibration
     check PCC1 to PCC3 against AIAS 3.0's released P, C* and Cov*;
  4. applies exactly one row of section 4.1 (a PASS turns into FAIL if any PCC leg is FALSIFIED);
  5. only on the PASS row: writes the profile (four scores side by side, t6's P and C* as descriptive columns), the
     calibration table (ADD4 and MOD4, K1_4 to K3_4, reported and never adopted) and the joint statistic R_adj;
  6. writes the release record. Each output file is written once; a run refuses to overwrite.
Every other row writes no profile and no table: there is no AIAS 4.0 release, the t6 re-measurement goes in t6's own paper,
the Grounding record goes in v1.34's paper, and AIAS 3.0 stays the current version.
"""
import argparse
import csv
import datetime
import hashlib
import importlib.util
import io
import json
import math
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import config_aias_4_0_calibration as CFG  # noqa: E402

DEFAULT_ROOT = Path(os.environ.get("AIAS_ROOT", str(HERE.parents[2])))
EXCLUDE_D_S = ("denon", "chevrolet", "bmw", "bentley", "jackdaniels", "eucerin")   # declared relationships, section 11


class Refused(Exception):
    """The scorer refuses; nothing further is written."""


# ---------------------------------------------------------------- git and files
def sha256(b):
    return hashlib.sha256(b).hexdigest()


def git_show(root, ref, path):
    r = subprocess.run(["git", "-C", str(root), "show", f"{ref}:{path}"], capture_output=True)
    if r.returncode:
        raise Refused(f"cannot read {path} at {ref}")
    return r.stdout


def git_blob(root, blob):
    r = subprocess.run(["git", "-C", str(root), "cat-file", "-p", blob], capture_output=True)
    if r.returncode:
        raise Refused(f"cannot read blob {blob}")
    return r.stdout


def load_v113(root):
    b = git_blob(root, CFG.V113_BLOB)
    if sha256(b) != CFG.V113_SHA:
        raise Refused("v1.13 scorer SHA-256 differs from the pin")
    d = tempfile.mkdtemp(prefix="v113_")
    p = Path(d) / "score_v1_13.py"
    p.write_bytes(b)
    spec = importlib.util.spec_from_file_location("score_v1_13", p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["score_v1_13"] = mod
    spec.loader.exec_module(mod)
    return mod


def write_once(path, text):
    path = Path(path)
    if path.exists():
        raise Refused(f"{path.name} exists; a run does not overwrite")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return sha256(text.encode("utf-8"))


def jdump(obj):
    return json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def norm_name(s):
    return "".join(ch for ch in s.lower() if ch.isalnum())


# ---------------------------------------------------------------- inputs
def read_profile(root):
    b = git_show(root, CFG.PROFILE_REF, CFG.PROFILE_PATH)
    if sha256(b) != CFG.PROFILE_SHA:
        raise Refused("AIAS 3.0 profile SHA-256 differs from the pin")
    P, C, Cov, units = {}, {}, {}, []
    for r in csv.DictReader(io.StringIO(b.decode("utf-8"))):
        k = (r["substrate"], r["brand"])
        units.append(k)
        if r["P_defined"] == "1":
            P[k] = float(r["P"])
        if r["C_rated"] == "1":
            C[k] = float(r["C_star"])
        if r["Cov_rated"] == "1":
            Cov[k] = float(r["Cov_star"])
    if len(units) != CFG.UNITS_TOTAL or len(set(units)) != len(units):
        raise Refused("AIAS 3.0 profile does not hold 112 distinct units")
    return {"units": units, "P": P, "C": C, "Cov": Cov}


def read_unit_table(root):
    b = git_show(root, CFG.V112_REF, CFG.V112_PATH)
    if sha256(b) != CFG.V112_SHA:
        raise Refused("v1.12 unit table SHA-256 differs from the pin")
    cov, ment = {}, {}
    for r in csv.DictReader(io.StringIO(b.decode("utf-8"))):
        k = (r["substrate"], r["brand"])
        if r.get("rated") == "1" and r.get("cov_star_N3") not in (None, ""):
            cov[k] = float(r["cov_star_N3"])
        if r.get("t4_mentions_N3_S0") not in (None, ""):
            ment[k] = int(float(r["t4_mentions_N3_S0"]))
    return {"cov_star_N3": cov, "mentions": ment}


def read_coder_keys(root):
    b = git_blob(root, CFG.DOMAINS_BLOB)
    if sha256(b) != CFG.DOMAINS_SHA:
        raise Refused("brand_domains_v1_13.csv SHA-256 differs from the pin")
    return {(r["substrate"].strip(), r["brand_id"].strip()): r["coder_key"].strip()
            for r in csv.DictReader(io.StringIO(b.decode("utf-8")))}


def read_brand_names(root):
    """(profile substrate, coder_key) -> the registry's display name (v1.13 brand_domains), for the D-S exclusions."""
    b = git_blob(root, CFG.DOMAINS_BLOB)
    if sha256(b) != CFG.DOMAINS_SHA:
        raise Refused("brand_domains_v1_13.csv SHA-256 differs from the pin")
    return {(CFG.SUBSTRATE_NAMES[r["substrate"].strip()], r["coder_key"].strip()): r["brand"].strip()
            for r in csv.DictReader(io.StringIO(b.decode("utf-8")))}


def zero_mass(A, units, P, C, Cov, G, mentions, pcc_res):
    """D-Z (descriptive, no verdict, changes no bar and no row): what the mass of G*_cite at exactly zero does to the four-score
    calibration. Reports the zero share, the shift of ADD4 and MOD4 that G causes for rated zeros, rated positives and unrated
    units, and the calibration with rated zeros read as NOT RATED (K1_4 as in the primary)."""
    Gr = {k: v for k, v in G.items() if v is not None}
    n_zero = sum(1 for v in Gr.values() if v == 0)
    out = {"rated": len(Gr), "at_zero": n_zero, "share_at_zero": (n_zero / len(Gr)) if Gr else None,
           "v1_34_MQ5_limit": 0.80, "shift_when_G_enters": {}}
    for name, fn in (("ADD4", add4), ("MOD4", mod4)):
        groups = {"rated_zero": [], "rated_positive": [], "not_rated": []}
        for k in units:
            if P.get(k) is None:
                continue
            with_g = fn(P.get(k), C.get(k), Cov.get(k), Gr.get(k))
            without = fn(P.get(k), C.get(k), Cov.get(k), None)
            g = Gr.get(k)
            grp = "not_rated" if g is None else ("rated_zero" if g == 0 else "rated_positive")
            groups[grp].append(with_g - without)
        out["shift_when_G_enters"][name] = {g: {"n": len(v), "mean_shift": (sum(v) / len(v)) if v else None}
                                            for g, v in groups.items()}
    Gpos = {k: (None if v == 0 else v) for k, v in G.items()}
    cz = calibration(A, units, P, C, Cov, Gpos, mentions, pcc_res)
    out["calibration_zero_read_as_not_rated"] = {"outcome": cz["outcome"], "K1_from_primary_PCC": True,
                                                 "candidates": cz["candidates"]}
    return out


def unit_key(substrate, brand_id, ckey):
    """v1.34 names a unit ('v20', 'A.1'); the profile names it ('v0.20', coder_key). Both spellings are read."""
    if substrate.startswith("v0."):
        return (substrate, brand_id)
    if substrate not in CFG.SUBSTRATE_NAMES or (substrate, brand_id) not in ckey:
        raise Refused(f"unit key ({substrate}, {brand_id}) is not in the registry")
    return (CFG.SUBSTRATE_NAMES[substrate], ckey[(substrate, brand_id)])


def _num(s):
    s = (s or "").strip()
    if s == "" or s.lower() in ("none", "nan", "null"):
        return None
    try:
        v = float(s)
    except ValueError:
        raise Refused("a non-numeric value in the per-unit file")
    if v != v or v in (float("inf"), float("-inf")):
        raise Refused("a non-finite value in the per-unit file")
    return v


def parse_units(raw, ckey, expected_units=None):
    """v1.34 r3's per-unit table (columns of config.V134_UNIT_COLUMNS). The schema guard stops on: a missing column; a unit count
    other than 112; a unit that does not match the registry (substrate column against the unit key's prefix, unit absent from
    v1.13's brand-domains map, or absent from AIAS 3.0's profile); a duplicate unit; a rated flag that is not 0 or 1; a rated unit
    with no G*_cite value; a non-numeric value. Extra columns are ignored. Returns per-unit dicts keyed as the profile keys them."""
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8"))))
    if not rows:
        raise Refused("v1.34 per-unit file is empty")
    missing = [c for c in CFG.V134_UNIT_COLUMNS if c not in rows[0]]
    if missing:
        raise Refused(f"v1.34 per-unit file lacks columns: {missing}")
    if len(rows) != CFG.UNITS_TOTAL:
        raise Refused(f"v1.34 per-unit file holds {len(rows)} units, not {CFG.UNITS_TOTAL}")
    out = {}
    for r in rows:
        sub, unit = r["substrate"].strip(), r["unit"].strip()
        pre, _, brand_id = unit.partition("|")
        if not brand_id or pre != sub:
            raise Refused("a unit key does not match its substrate column")
        k = unit_key(sub, brand_id, ckey)
        if expected_units is not None and k not in expected_units:
            raise Refused("a unit is not in AIAS 3.0's profile")
        if k in out:
            raise Refused("duplicate unit in v1.34 per-unit file")
        flag = (r["rated"] or "").strip()
        if flag not in ("0", "1"):
            raise Refused("rated flag is not 0 or 1")
        rated = flag == "1"
        g = _num(r["G_star_cite"])
        if rated and g is None:
            raise Refused("a rated unit has no G*_cite value")
        out[k] = {"c_b": int(float(r["c_b"] or 0)), "o_b": int(float(r["o_b"] or 0)), "rated": rated,
                  "G": g if rated else None,
                  "P_S0": _num(r["P_S0"]), "P_S1": _num(r["P_S1"]),
                  "C_S0": _num(r["Cstar_S0"]), "C_S1": _num(r["Cstar_S1"])}
    return out


def read_g6(path, ckey, expected_units=None):
    """v1.34 r3's Stage 1 per-unit table for t6 (stage1/stage1_units_v1_34.csv), read through the schema guard."""
    path = Path(path)
    if not path.exists():
        raise Refused("v1.34 per-unit file for t6 is missing")
    raw = path.read_bytes()
    if CFG.V134_UNIT_SHA is not None and sha256(raw) != CFG.V134_UNIT_SHA:
        raise Refused("v1.34 per-unit file SHA-256 differs from the pin")
    return parse_units(raw, ckey, expected_units), sha256(raw)


def read_stage1(path):
    """Returns (GR word, labels, doc, sha256, reason). A missing file reads NOT RUN; an unreadable one refuses (MQ_Gate)."""
    path = Path(path)
    if not path.exists():
        return "NOT RUN", [], None, None, "v1.34 Stage 1 file missing"
    raw = path.read_bytes()
    try:
        doc = json.loads(raw.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        raise Refused("v1.34 Stage 1 file is unreadable")
    gr = doc.get("GR") if isinstance(doc, dict) else None
    if isinstance(gr, dict):                                   # VERIFY AT LOCK: v1.34's locked key
        for key in ("GR", "word", "verdict", "value"):
            if isinstance(gr.get(key), str):
                gr = gr[key]
                break
    if gr not in CFG.GR_WORDS:
        raise Refused("v1.34 Stage 1 file carries no readable GR word")
    labels = doc.get("labels") or []
    labels = [labels] if isinstance(labels, str) else list(labels)
    return gr, labels, doc, sha256(raw), None


# ---------------------------------------------------------------- statistics
def pcc(A, G, P, C, Cov):
    """PCC1 to PCC3: rho_w of the frozen G*_cite values with AIAS 3.0's released P, C*, Cov*, single-estimate bands."""
    Gr = {k: v for k, v in G.items() if v is not None}
    legs = {}
    for name, comp in (("PCC1_P", P), ("PCC2_C_star", C), ("PCC3_Cov_star", Cov)):
        leg = A.sep_leg(Gr, comp, seed=0, n_perm=0, n_boot=0, centred=True, sided="two")
        legs[name] = {"rho_w": leg["rho_w"], "n": leg["n"], "n_categories": leg["n_substrates"],
                      "per_category": leg["per_substrate"], "dropped_categories": leg["dropped_substrates"],
                      "below_floor": leg["below_n_floor"], "reading": A.sep_verdict([leg])}
    verdict = "FALSIFIED" if any(v["reading"] == "FALSIFIED" for v in legs.values()) else "NOT FALSIFIED"
    return {"legs": legs, "pcc": verdict, "draws": {"permutation": 0, "bootstrap": 0}}


def add4(p, c, cov, g):
    vals = [v for v in (p, c, cov, g) if v is not None]
    return sum(vals) / len(vals) if vals else None


def mod4(p, c, cov, g):
    if p is None:
        return None
    a = p
    for x in (c, cov, g):
        a *= CFG.FACTOR_NOT_RATED if x is None else 0.5 + 0.5 * x / 100.0
    return a


def calibration(A, units, P, C, Cov, G, mentions, pcc_res):
    """ADD4 and MOD4 with K1_4 to K3_4. Reported, never adopted."""
    Gr = {k: v for k, v in G.items() if v is not None}
    k1 = all(v["rho_w"] is not None and abs(v["rho_w"]) <= CFG.K1_MAX for v in pcc_res["legs"].values())
    cands = {}
    for name, fn in (("ADD4", add4), ("MOD4", mod4)):
        a = {k: fn(P.get(k), C.get(k), Cov.get(k), Gr.get(k)) for k in units}
        a = {k: v for k, v in a.items() if v is not None}
        keys = sorted(k for k in a if k in P)
        rho = A.rho_w([a[k] for k in keys], [P[k] for k in keys], [k[0] for k in keys]) if len(keys) >= 3 else None
        k2 = rho is not None and abs(rho) <= CFG.K2_MAX and len(keys) == CFG.UNITS_TOTAL

        def mean(sel):
            v = [a[k] for k in units if k in a and mentions.get(k) in sel]
            return sum(v) / len(v) if v else None

        def mean_p(sel):
            v = [P[k] for k in units if k in P and mentions.get(k) in sel]
            return sum(v) / len(v) if v else None
        ma1, ma0, mp1, mp0 = mean((1, 2)), mean((0,)), mean_p((1, 2)), mean_p((0,))
        if None in (ma1, ma0, mp1, mp0):
            diff_a = diff_p = None
            k3 = False
        else:
            diff_a, diff_p = ma1 - ma0, mp1 - mp0
            k3 = diff_a <= diff_p + CFG.K3_MARGIN
        cands[name] = {"rho_w_A_P": rho, "n": len(keys), "K1_4": k1, "K2_4": k2, "K3_4": k3,
                       "windfall_diff_A": diff_a, "windfall_diff_P": diff_p, "passes_all": bool(k1 and k2 and k3)}
    passing = sorted(n for n, v in cands.items() if v["passes_all"])
    names = sorted(cands, key=lambda n: (abs(cands[n]["rho_w_A_P"]) if cands[n]["rho_w_A_P"] is not None else 9.0, n))
    out = {"candidates": cands, "outcome": "CANDIDATE COMPOSITE" if passing else "NO COMPOSITE",
           "passing_candidates": passing, "adopted": False, "composite": {"selected": None},
           "min_abs_rho_A_P": {"candidate": names[0], "value": abs(cands[names[0]]["rho_w_A_P"])
                               if cands[names[0]]["rho_w_A_P"] is not None else None}}
    out["sentence"] = (CFG.CANDIDATE_SENTENCE.format(cand=" and ".join(passing)) if passing else CFG.NO_COMPOSITE_SENTENCE)
    return out


def _solve(a, b):
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(m[r][i]))
        if abs(m[piv][i]) < 1e-12:
            return None
        m[i], m[piv] = m[piv], m[i]
        for r in range(n):
            if r != i:
                f = m[r][i] / m[i][i]
                for c in range(i, n + 1):
                    m[r][c] -= f * m[i][c]
    return [m[i][n] / m[i][i] for i in range(n)]


def radj(A, G, P, C, Cov):
    """D-J: centred within-category ranks of G*_cite regressed, no intercept, on those of P, C*, Cov* over the units rated on
    all four. R2_adj = 1 - (1 - R2)(n - c)/(n - c - 3); R_adj = sqrt(max(0, R2_adj)). Descriptive, no bands."""
    keys = sorted(k for k, v in G.items() if v is not None and k in P and k in C and k in Cov)
    per = {}
    for k in keys:
        per[k[0]] = per.get(k[0], 0) + 1
    keep = {s for s, n in per.items() if n >= CFG.UNITS_PER_CATEGORY_FLOOR}
    keys = [k for k in keys if k[0] in keep]
    n, c = len(keys), len(keep)
    res = {"n": n, "n_categories": c, "per_category": {s: per[s] for s in sorted(keep)},
           "dropped_categories": {s: v for s, v in sorted(per.items()) if s not in keep},
           "floor_met": n >= CFG.UNIT_FLOOR and c >= CFG.CATEGORY_FLOOR, "bands": "none (descriptive)"}
    if n < 4 or n - c - 3 <= 0:
        res.update({"R2": None, "R2_adj": None, "R_adj": None, "reading": "UNDETERMINED (too few units)"})
        return res
    grp = [k[0] for k in keys]
    y = A.within_ranks([G[k] for k in keys], grp)
    xs = [A.within_ranks([d[k] for k in keys], grp) for d in (P, C, Cov)]
    xtx = [[sum(xs[i][t] * xs[j][t] for t in range(n)) for j in range(3)] for i in range(3)]
    xty = [sum(xs[i][t] * y[t] for t in range(n)) for i in range(3)]
    beta = _solve(xtx, xty)
    if beta is None:
        res.update({"R2": None, "R2_adj": None, "R_adj": None, "reading": "UNDETERMINED (singular design)"})
        return res
    sst = sum(v * v for v in y)
    sse = sum((y[t] - sum(beta[i] * xs[i][t] for i in range(3))) ** 2 for t in range(n))
    r2 = 1.0 - sse / sst if sst > 0 else 0.0
    r2a = 1.0 - (1.0 - r2) * (n - c) / (n - c - 3)
    res.update({"R2": r2, "R2_adj": r2a, "R_adj": math.sqrt(max(0.0, r2a)),
                "reading": "descriptive" if res["floor_met"] else "below the floor, descriptive"})
    return res


# ---------------------------------------------------------------- routing
def route(gr, pcc_verdict=None):
    """The one row of section 4.1. gr must be one of the five words; pcc_verdict is read only when gr is PASS."""
    if gr not in CFG.GR_WORDS:
        raise Refused("GR is not one of the five words")
    base = {"gr": gr}
    if gr == "PASS":
        if pcc_verdict is None:
            raise Refused("a PASS needs the PCC reading")
        if pcc_verdict == "FALSIFIED":
            return dict(base, row="PASS_PCC_FALSIFIED", grounding="closed as a separate part (PASS turned into FAIL by PCC)",
                        aias_4_0=CFG.NO_RELEASE, released=False, headline_key="CLOSED", runs_calibration=False,
                        writes_profile=False, runs_pcc=True)
        return dict(base, row="PASS", grounding="admitted as the fourth component, G*_cite,t6", aias_4_0=CFG.RELEASE,
                    released=True, headline_key="PASS", runs_calibration=True, writes_profile=True, runs_pcc=True)
    if gr == "NOT RUN":
        return dict(base, row="NOT_RUN", grounding="not tested; nothing closes", aias_4_0=CFG.NO_RELEASE, released=False,
                    headline_key="NOT_RUN", runs_calibration=False, writes_profile=False, runs_pcc=False)
    return dict(base, row=gr, grounding="closed as a separate part, reported beside Presence", aias_4_0=CFG.NO_RELEASE,
                released=False, headline_key="CLOSED", runs_calibration=False, writes_profile=False, runs_pcc=False)


def where_recorded(row):
    if row["released"]:
        return {"release": "AIAS 4.0 paper, report and website entry"}
    return {"t6_remeasurement": CFG.WHERE_RECORDED["t6_remeasurement"],
            "grounding_record": CFG.WHERE_RECORDED["grounding_record"], "current_version": CFG.CURRENT_VERSION}


# ---------------------------------------------------------------- parity gates
def parity(A, stage1, g6, profile, unit_table, units):
    """PG1 to PG3. Returns (records, ok). The Stage 1 read of HG legs is VERIFY AT LOCK against v1.34's locked schema."""
    rec, ok = {}, True
    # PG1: rated count, rated flags, G = 100 o/c
    n_rated = sum(1 for v in g6.values() if v["rated"])
    s1_rated = ((stage1 or {}).get("results") or {}).get("rated_t6")
    flag_bad = [k for k, v in g6.items() if v["rated"] != (v["c_b"] >= CFG.MIN_C_B and v["G"] is not None)]
    val_bad = [k for k, v in g6.items() if v["rated"] and v["G"] is not None
               and abs(v["G"] - 100.0 * v["o_b"] / v["c_b"]) > CFG.PARITY_TOL]
    pg1 = (s1_rated == n_rated) and not flag_bad and not val_bad
    rec["PG1"] = {"ok": pg1, "rated_unit_file": n_rated, "rated_stage1": s1_rated,
                  "rated_flag_mismatch": len(flag_bad), "value_mismatch": len(val_bad)}
    # PG2: HG1 and HG2 leg values (S1 leg first, then S0 leg), and HG4 if Stage 1 carries it
    G = {k: v["G"] for k, v in g6.items() if v["G"] is not None}
    res = (stage1 or {}).get("results") or {}
    pg2 = {"ok": True, "legs": {}}
    spec = (("HG1", ("P_S1", "P_S0")), ("HG2", ("C_S1", "C_S0")))
    for hg, cols in spec:
        legs = (res.get(hg) or {}).get("legs")
        if not legs or len(legs) < 2:
            pg2["ok"] = False
            pg2["legs"][hg] = "Stage 1 legs unreadable"
            continue
        for i, col in enumerate(cols):
            y = {k: v[col] for k, v in g6.items() if v[col] is not None}
            ml = A.sep_leg(G, y, seed=0, n_perm=0, n_boot=0, centred=True, sided="two")
            mine, theirs = ml["rho_w"], legs[i].get("rho_w")
            good = (mine is not None and theirs is not None and abs(mine - theirs) <= CFG.STAGE1_RHO_TOL
                    and ml["n"] == legs[i].get("n"))
            pg2["ok"] = pg2["ok"] and good
            pg2["legs"][f"{hg}_{col}"] = {"recomputed": mine, "stage1": theirs, "ok": good}
    hg4 = (res.get("HG4") or {}).get("legs")
    if hg4:
        ml = A.sep_leg(G, profile["Cov"], seed=0, n_perm=0, n_boot=0, centred=True, sided="two")
        mine, theirs = ml["rho_w"], hg4[0].get("rho_w")
        good = (mine is not None and theirs is not None and abs(mine - theirs) <= CFG.STAGE1_RHO_TOL
                and ml["n"] == hg4[0].get("n"))
        pg2["ok"] = pg2["ok"] and good
        pg2["legs"]["HG4"] = {"recomputed": mine, "stage1": theirs, "ok": good}
    else:
        pg2["legs"]["HG4"] = "absent from Stage 1; not compared"
    rec["PG2"] = pg2
    # PG3: profile pin (read_profile already checked it), Cov* equals v1.12's cov_star_N3, 112 keys join 1:1
    cov_bad = [k for k, v in profile["Cov"].items() if k not in unit_table["cov_star_N3"]
               or abs(unit_table["cov_star_N3"][k] - v) > CFG.PARITY_TOL]
    join_ok = set(g6) == set(units) and len(g6) == CFG.UNITS_TOTAL
    pg3 = (not cov_bad) and join_ok
    rec["PG3"] = {"ok": pg3, "profile_sha256": CFG.PROFILE_SHA, "cov_star_mismatch": len(cov_bad), "keys_join_1to1": join_ok}
    return rec, bool(pg1 and pg2["ok"] and pg3)


# ---------------------------------------------------------------- the run
def run(root, stage1_path, units_path, out_dir, release_mode=False, now=None):
    root, out_dir = Path(root), Path(out_dir)
    A = load_v113(root)
    gr, labels, stage1, s1_sha, why = read_stage1(stage1_path)
    inputs = {"v113_scorer": {"blob": CFG.V113_BLOB, "sha256": CFG.V113_SHA},
              "brand_domains": {"blob": CFG.DOMAINS_BLOB, "sha256": CFG.DOMAINS_SHA},
              "profile": {"ref": CFG.PROFILE_REF, "path": CFG.PROFILE_PATH, "sha256": CFG.PROFILE_SHA},
              "v112_unit_table": {"ref": CFG.V112_REF, "path": CFG.V112_PATH, "sha256": CFG.V112_SHA},
              "v134_stage1": {"sha256": s1_sha, "GR": gr, "labels": labels, "note": why}}
    checks = {"MQ_Gate": {"GR": gr, "read": why is None, "reason": why}}
    files = {}
    row = None
    pcc_res = None
    prof = ckey = g6 = None
    if gr == "PASS":
        if "one provider" in labels:
            raise Refused("a PASS carrying the label 'one provider' contradicts v1.34 section 3.6 (read as MARGINAL)")
        prof = read_profile(root)
        ckey = read_coder_keys(root)
        g6, g6_sha = read_g6(units_path, ckey, set(prof["units"]))
        inputs["v134_unit_file"] = {"sha256": g6_sha}
        unit_table = read_unit_table(root)
        recs, ok = parity(A, stage1, g6, prof, unit_table, prof["units"])
        checks.update(recs)
        if not ok:
            write_once(out_dir / "aias_4_0_calibration_inputs.json", jdump(inputs))
            write_once(out_dir / "aias_4_0_calibration_checks.json", jdump(checks))
            raise Refused("a parity gate failed; the checks record is written and nothing else")
        G = {k: v["G"] for k, v in g6.items()}
        pcc_res = pcc(A, G, prof["P"], prof["C"], prof["Cov"])
    row = route(gr, pcc_res["pcc"] if pcc_res else None)
    checks["MQ_Row"] = {"row": row["row"], "equals_table_selection": route(gr, pcc_res["pcc"] if pcc_res else None) == row}
    checks["MQ_Lock"] = lock_check(root, now) if release_mode else {"checked": False, "note": "dry run or test"}
    files["inputs"] = write_once(out_dir / "aias_4_0_calibration_inputs.json", jdump(inputs))
    files["checks"] = write_once(out_dir / "aias_4_0_calibration_checks.json", jdump(checks))
    if pcc_res is not None:
        files["pcc"] = write_once(out_dir / "aias_4_0_calibration_pcc.json", jdump(pcc_res))
    files["row"] = write_once(out_dir / "aias_4_0_calibration_row.json",
                              jdump(dict(row, labels=labels, where_recorded=where_recorded(row))))
    table = None
    if row["writes_profile"]:
        units = prof["units"]
        rows = []
        for k in units:
            u = g6[k]
            reason = "" if u["rated"] else ("no own domain" if u["c_b"] >= CFG.MIN_C_B
                                            else ("no cited answer" if u["c_b"] == 0 else "fewer than six cited answers"))
            rows.append([k[0], k[1], prof["P"].get(k), prof["C"].get(k), prof["Cov"].get(k), u["G"], u["c_b"], u["o_b"],
                         int(u["rated"]), reason, u["P_S0"], u["P_S1"], u["C_S0"], u["C_S1"]])
        buf = io.StringIO()
        w = csv.writer(buf, lineterminator="\n")
        w.writerow(["substrate", "brand", "P_t4wk", "C_star_t4wk", "Cov_star_t4wk", "G_star_cite_t6", "c_b", "o_b", "G_rated",
                    "G_not_rated_reason", "P_S0_t6_desc", "P_S1_t6_desc", "C_star_S0_t6_desc", "C_star_S1_t6_desc"])
        for r in rows:
            w.writerow(["" if v is None else v for v in r])
        files["profile"] = write_once(out_dir / "aias_4_0_calibration_profile.csv", buf.getvalue())
        G = {k: v["G"] for k, v in g6.items()}
        ut = read_unit_table(root)
        table = {"calibration": calibration(A, units, prof["P"], prof["C"], prof["Cov"], G, ut["mentions"], pcc_res),
                 "D_J": radj(A, G, prof["P"], prof["C"], prof["Cov"]),
                 "D_W": {h: (stage1.get("results") or {}).get(h) for h in ("HG1", "HG2", "HG4")},
                 "labels": labels, "adopted": False}
        names = read_brand_names(root)
        excl = {k for k in units if norm_name(names.get(k, k[1])) in EXCLUDE_D_S}
        keep = [k for k in units if k not in excl]
        Gs = {k: G[k] for k in keep}
        sub = {"excluded_units": len(excl),
               "pcc": pcc(A, Gs, {k: v for k, v in prof["P"].items() if k not in excl},
                          {k: v for k, v in prof["C"].items() if k not in excl},
                          {k: v for k, v in prof["Cov"].items() if k not in excl})["pcc"],
               "calibration_outcome": calibration(A, keep, {k: v for k, v in prof["P"].items() if k not in excl},
                                                  {k: v for k, v in prof["C"].items() if k not in excl},
                                                  {k: v for k, v in prof["Cov"].items() if k not in excl}, Gs,
                                                  ut["mentions"], pcc(A, Gs, {k: v for k, v in prof["P"].items() if k not in excl},
                                                                      {k: v for k, v in prof["C"].items() if k not in excl},
                                                                      {k: v for k, v in prof["Cov"].items() if k not in excl}))["outcome"]}
        table["D_S"] = sub
        table["D_Z"] = zero_mass(A, units, prof["P"], prof["C"], prof["Cov"], G, ut["mentions"], pcc_res)
        files["table"] = write_once(out_dir / "aias_4_0_calibration_table.json", jdump(table))
    record = {"row": row["row"], "aias_4_0": row["aias_4_0"], "released": row["released"], "headline": CFG.HEADLINES[row["headline_key"]],
              "where_recorded": where_recorded(row), "files_sha256": files,
              "time_utc": (now or datetime.datetime.now(datetime.timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ"),
              "commit": _head(root), "draws": {"permutation": 0, "bootstrap": 0}}
    if table is not None:
        record["calibration_outcome"] = table["calibration"]["outcome"]
    write_once(out_dir / "aias_4_0_release_record.json", jdump(record))
    return {"row": row, "pcc": pcc_res, "table": table, "checks": checks, "record": record}


def _head(root):
    r = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True)
    return r.stdout.strip() or None


def lock_check(root, now=None):
    r = subprocess.run(["git", "-C", str(root), "ls-remote", "--tags", "origin", CFG.PREREG_TAG], capture_output=True, text=True)
    on_origin = bool(r.stdout.strip())
    return {"checked": True, "tag_on_origin": on_origin, "tag": CFG.PREREG_TAG,
            "note": "MQ_Blind (lock before t6's first call) is read from the tag date against 2027-02-12T06:00Z at release"}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--root", default=str(DEFAULT_ROOT))
    ap.add_argument("--stage1", default=None)
    ap.add_argument("--units", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--release", action="store_true", help="also check the lock tag on origin")
    a = ap.parse_args()
    root = Path(a.root)
    try:
        res = run(root, a.stage1 or root / CFG.V134_STAGE1_PATH, a.units or root / CFG.V134_UNIT_FILE,
                  a.out or root / CFG.OUTPUT_DIR, release_mode=a.release)
    except Refused as e:
        print(f"REFUSED: {e}")
        sys.exit(2)
    print(json.dumps({"row": res["row"]["row"], "aias_4_0": res["row"]["aias_4_0"]}, indent=1))


if __name__ == "__main__":
    main()
