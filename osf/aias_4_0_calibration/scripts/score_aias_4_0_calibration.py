#!/usr/bin/env python3
"""score_aias_4_0_calibration.py

AIAS(TM) 4.0 calibration pre-registration (r6): the single scorer. Standard library only. No model call, no network call,
no random draw (no permutation, no bootstrap, so no seed). Every threshold, pin and sentence is read from
config_aias_4_0_calibration.py.

What it does, in this order (pre-registration sections 2 to 6):
  1. reads GR (and its labels) from v1.34's Stage 1 file, read with git at --v134-ref (a commit on origin that descends from
     v1.34's lock tag), with the Stage 1 document's tag, scorer hash and table hash (units_sha256) checked against v1.34's lock manifest and
     the table; a missing or unreadable file refuses, and NOT RUN is read only from v1.34's own NOT RUN record (decision D2);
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
EXCLUDE_D_S = CFG.EXCLUDE_D_S   # declared relationships, section 11 (config)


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
                                                 "candidates": cz["candidates"], "add3_comparison": cz["add3_comparison"],
                                                 "add4_caveat": cz["add4_caveat"]}
    return out


def unit_key(substrate, brand_id, ckey):
    """v1.34 names a unit ('v20', 'A.1'); the profile names it ('v0.20', coder_key). Only v1.34's spelling is accepted."""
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
        cb, ob = _num(r["c_b"]), _num(r["o_b"])
        if cb is None or cb != int(cb) or cb < 0 or (ob is not None and (ob != int(ob) or ob < 0)):
            raise Refused("c_b or o_b is not a non-negative integer")
        out[k] = {"c_b": int(cb), "o_b": None if ob is None else int(ob), "rated": rated,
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
    return parse_units(raw, ckey, expected_units), sha256(raw)


def read_stage1(path):
    """Returns (GR word, labels, doc, sha256, reason). A missing or unreadable file refuses (MQ_Gate, decision D2). NOT RUN is read
    only from v1.34's own NOT RUN record, whose GR word is 'NOT RUN'; the reason is then None."""
    path = Path(path)
    if not path.exists():
        raise Refused("v1.34 Stage 1 file is missing")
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


def verify_stage1_doc(doc, tag, scorer_sha, units_sha=None):
    """B2: the Stage 1 document names the tag it ran under and the scorer it ran with (both compared with v1.34's lock). A v1.34
    NOT RUN record carries neither and is not checked. v1.34's UNDETERMINED record of a Stage 1 refusal or a lock slip (`status`
    REFUSED or LOCK SLIP, v1.34 section 10) is checked for the tag and the scorer and has no per-unit table: it must record no
    `units_sha256`, and a table beside it refuses. Any other document must record the table's SHA-256 (`units_sha256`,
    decision D4) and it must equal the table's; a document without the key, or a missing table, refuses. Returns the record of
    what was checked; raises Refused on a mismatch."""
    rec = {"checked": False}
    if not isinstance(doc, dict) or doc.get("GR") == "NOT RUN":
        if units_sha is not None:
            raise Refused("v1.34's NOT RUN record has no per-unit table, but one is present")
        return rec
    if doc.get("prereg_tag") != tag:
        raise Refused("Stage 1 prereg_tag differs from the v1.34 tag")
    if scorer_sha is not None and doc.get("score_v1_34_sha256") != scorer_sha:
        raise Refused("Stage 1 score_v1_34_sha256 differs from v1.34's lock manifest")
    rec = {"checked": True, "prereg_tag": doc.get("prereg_tag"), "score_v1_34_sha256": doc.get("score_v1_34_sha256"),
           "units_sha256_recorded": doc.get("units_sha256")}
    if doc.get("GR") == "UNDETERMINED" and doc.get("status") in CFG.V134_NO_TABLE_STATUSES:
        if doc.get("units_sha256") is not None or units_sha is not None:
            raise Refused("a v1.34 REFUSED or LOCK SLIP record has no per-unit table, but one is recorded or present")
        return dict(rec, status=doc["status"], table="none (v1.34 section 10)")
    lr = doc.get("lock_reading")
    if isinstance(lr, dict):                    # N10: v1.34 writes a RUN record only when its own lock reading is in time
        if lr.get("result") != "in time":
            raise Refused("Stage 1 lock_reading is not 'in time', which contradicts v1.34 section 10")
        rec["lock_reading"] = lr
    if doc.get("units_sha256") is None:
        raise Refused("Stage 1 does not record units_sha256")
    if units_sha is None:
        raise Refused("v1.34 per-unit file is missing, so units_sha256 cannot be checked")
    if doc["units_sha256"] != units_sha:
        raise Refused("the per-unit table SHA-256 differs from the one Stage 1 recorded")
    return rec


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


def _k2_k3(A, a, units, P, mentions):
    """K2_4 and K3_4 for a combined score `a` (dict unit -> value) against Presence, over the analysis set `units`."""
    a = {k: v for k, v in a.items() if v is not None}
    keys = sorted(k for k in a if k in P)
    rho = A.rho_w([a[k] for k in keys], [P[k] for k in keys], [k[0] for k in keys]) if len(keys) >= 3 else None
    k2 = rho is not None and abs(rho) <= CFG.K2_MAX and len(keys) == len(units)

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
    return {"a": a, "keys": keys, "rho": rho, "k2": k2, "k3": k3, "diff_a": diff_a, "diff_p": diff_p}


def add3_comparison(A, units, P, C, Cov, mentions, add4_values):
    """D1 (decided 2026-12-12, 16:42 CT): the same average over the three released parts only (ADD3), with K2_4 and K3_4, and the
    weighted correlation of ADD4 with ADD3. Descriptive; it changes no bar and no row. ADD3 passes when it meets K2_4 and K3_4
    (K1_4 concerns Grounding and does not apply)."""
    r = _k2_k3(A, {k: add4(P.get(k), C.get(k), Cov.get(k), None) for k in units}, units, P, mentions)
    both = sorted(k for k in r["a"] if add4_values.get(k) is not None and k in P)
    rho43 = (A.rho_w([add4_values[k] for k in both], [r["a"][k] for k in both], [k[0] for k in both])
             if len(both) >= 3 else None)
    passes = bool(r["k2"] and r["k3"])
    return {"rho_w_A_P": r["rho"], "n": len(r["keys"]), "K2_4": r["k2"], "K3_4": r["k3"],
            "windfall_diff_A": r["diff_a"], "windfall_diff_P": r["diff_p"], "passes_K2_K3": passes,
            "rho_w_ADD4_ADD3": rho43, "n_ADD4_ADD3": len(both)}


def calibration(A, units, P, C, Cov, G, mentions, pcc_res):
    """ADD4 and MOD4 with K1_4 to K3_4, the ADD3 comparison and the ADD4 caveat (D1). Reported, never adopted."""
    Gr = {k: v for k, v in G.items() if v is not None}
    k1 = all(v["rho_w"] is not None and abs(v["rho_w"]) <= CFG.K1_MAX for v in pcc_res["legs"].values())
    cands = {}
    vals = {}
    for name, fn in (("ADD4", add4), ("MOD4", mod4)):
        r = _k2_k3(A, {k: fn(P.get(k), C.get(k), Cov.get(k), Gr.get(k)) for k in units}, units, P, mentions)
        vals[name] = r["a"]
        cands[name] = {"rho_w_A_P": r["rho"], "n": len(r["keys"]), "K1_4": k1, "K2_4": r["k2"], "K3_4": r["k3"],
                       "windfall_diff_A": r["diff_a"], "windfall_diff_P": r["diff_p"], "passes_all": bool(k1 and r["k2"] and r["k3"])}
    add3 = add3_comparison(A, units, P, C, Cov, mentions, vals["ADD4"])
    caveat = CFG.ADD4_CAVEAT.format(verdict=CFG.ADD4_CAVEAT_PASSES if add3["passes_K2_K3"] else CFG.ADD4_CAVEAT_FAILS)
    cands["ADD4"]["caveat"] = caveat
    passing = sorted(n for n, v in cands.items() if v["passes_all"])
    names = sorted(cands, key=lambda n: (abs(cands[n]["rho_w_A_P"]) if cands[n]["rho_w_A_P"] is not None else 9.0, n))
    out = {"candidates": cands, "add3_comparison": add3, "add4_caveat": caveat,
           "outcome": "CANDIDATE COMPOSITE" if passing else "NO COMPOSITE", "passing_candidates": passing, "adopted": False,
           "composite": {"selected": None,
                         "min_abs_rho_A_P": {"candidate": names[0], "value": abs(cands[names[0]]["rho_w_A_P"])
                                             if cands[names[0]]["rho_w_A_P"] is not None else None}}}
    if not passing:
        out["sentence"] = CFG.NO_COMPOSITE_SENTENCE
    else:
        out["sentence"] = (CFG.CANDIDATE_SENTENCE if len(passing) == 1 else CFG.CANDIDATE_SENTENCE_TWO).format(cand=" and ".join(passing))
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
def route(gr, pcc_verdict=None, status=None):
    """The one row of section 4.1. gr must be one of the five words; pcc_verdict is read only when gr is PASS. status is v1.34's
    record status: an UNDETERMINED record of a Stage 1 refusal or a lock slip keeps the UNDETERMINED row and takes the sentence
    for a test that was not scored."""
    if gr not in CFG.GR_WORDS:
        raise Refused("GR is not one of the five words")
    base = {"gr": gr}
    if gr == "PASS":
        if pcc_verdict is None:
            raise Refused("a PASS needs the PCC reading")
        if pcc_verdict == "FALSIFIED":
            return dict(base, row="PASS_PCC_FALSIFIED", grounding="closed as a separate part (PASS turned into FAIL by PCC)",
                        aias_4_0=CFG.NO_RELEASE, released=False, headline_key="PCC_CLOSED", runs_calibration=False,
                        writes_profile=False, runs_pcc=True)
        return dict(base, row="PASS", grounding="admitted as the fourth component, G*_cite,t6", aias_4_0=CFG.RELEASE,
                    released=True, headline_key="PASS", runs_calibration=True, writes_profile=True, runs_pcc=True)
    if gr == "NOT RUN":
        return dict(base, row="NOT_RUN", grounding="not tested; nothing closes", aias_4_0=CFG.NO_RELEASE, released=False,
                    headline_key="NOT_RUN", runs_calibration=False, writes_profile=False, runs_pcc=False)
    if gr == "UNDETERMINED" and status in CFG.V134_NO_TABLE_STATUSES:
        return dict(base, row=gr, grounding="closed as a separate part, reported beside Presence (no test was scored)",
                    aias_4_0=CFG.NO_RELEASE, released=False, headline_key="CLOSED_NOT_SCORED", v134_status=status,
                    cause=CFG.V134_STATUS_CAUSE[status], runs_calibration=False, writes_profile=False, runs_pcc=False)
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
               and abs(v["G"] - 100.0 * (v["o_b"] or 0) / v["c_b"]) > CFG.PARITY_TOL]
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
            want = col.split("_")[1]
            legs_i = next((l for l in legs if l.get("condition") == want), legs[i] if all(not l.get("condition") for l in legs) else None)
            if legs_i is None:
                pg2["ok"] = False
                pg2["legs"][f"{hg}_{col}"] = "no leg with this condition in Stage 1"
                continue
            y = {k: v[col] for k, v in g6.items() if v[col] is not None}
            ml = A.sep_leg(G, y, seed=0, n_perm=0, n_boot=0, centred=True, sided="two")
            mine, theirs = ml["rho_w"], legs_i.get("rho_w")
            good = (mine is not None and theirs is not None and abs(mine - theirs) <= CFG.STAGE1_RHO_TOL
                    and ml["n"] == legs_i.get("n"))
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
# section 4.1, copied by hand so that MQ_Row compares the routing code with the text (not with itself)
ROWS_TABLE = {("PASS", "NOT FALSIFIED"): ("PASS", True), ("PASS", "FALSIFIED"): ("PASS_PCC_FALSIFIED", False),
              ("MARGINAL", None): ("MARGINAL", False), ("FAIL", None): ("FAIL", False),
              ("UNDETERMINED", None): ("UNDETERMINED", False), ("NOT RUN", None): ("NOT_RUN", False)}


def _sub(units, excl, P, C, Cov, G):
    keep = [k for k in units if k not in excl]
    f = lambda d: {k: v for k, v in d.items() if k not in excl}
    return keep, f(P), f(C), f(Cov), {k: G[k] for k in keep}


def d_s(A, units, excl, P, C, Cov, G, mentions):
    """D-S: PCC and calibration without the declared-relationship units. n of each candidate is compared with this set (B1)."""
    keep, P2, C2, Cov2, G2 = _sub(units, excl, P, C, Cov, G)
    pc = pcc(A, G2, P2, C2, Cov2)
    cal = calibration(A, keep, P2, C2, Cov2, G2, mentions, pc)
    return {"excluded_units": len(excl), "analysis_units": len(keep), "pcc": pc["pcc"],
            "pcc_legs": {k: {"rho_w": v["rho_w"], "n": v["n"], "reading": v["reading"]} for k, v in pc["legs"].items()},
            "calibration_outcome": cal["outcome"], "candidates": cal["candidates"],
            "add3_comparison": cal["add3_comparison"], "add4_caveat": cal["add4_caveat"]}


def _head(root):
    r = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True)
    return r.stdout.strip() or None


def concurrent_hits(ps_text):
    return [ln.strip()[:60] for ln in ps_text.splitlines() if ("run_acquisition" in ln or "acquire_" in ln) and "grep" not in ln]


def concurrent_check():
    """MQ_Concurrent (records; does not halt): no acquisition script is running."""
    r = subprocess.run(["ps", "-axo", "command"], capture_output=True, text=True)
    hits = concurrent_hits(r.stdout)
    return {"running_acquisition_processes": len(hits), "ok": not hits}


def manifest_at(root, ref, manifest=None):
    """Every file the lock manifest at `ref` lists equals its line, read as git objects at `ref` (so a DEVIATIONS entry written
    after the lock changes nothing here). Returns the list of problems (empty when the manifest holds)."""
    manifest = manifest or CFG.MANIFEST
    m = subprocess.run(["git", "-C", str(root), "show", f"{ref}:{manifest}"], capture_output=True)
    if m.returncode:
        return [f"the lock manifest is not at {ref}"]
    probs = []
    for ln in m.stdout.decode("utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        h, path = ln.split(None, 1)
        b = subprocess.run(["git", "-C", str(root), "show", f"{ref}:{path.strip()}"], capture_output=True)
        if b.returncode or sha256(b.stdout) != h:
            probs.append(f"{path.strip()} differs from the manifest at {ref}")
    return probs


def mq_blind(tag_date, first_call):
    """MQ_Blind: True when this plan's tag date precedes t6's first call; None when either time is missing."""
    if not tag_date or not first_call:
        return None
    fmt = lambda x: datetime.datetime.fromisoformat(x.replace("Z", "+00:00"))
    return fmt(tag_date) < fmt(first_call)


def lock_check(root, stage1=None):
    """MQ_Lock (halts) and MQ_Blind (records). The tags of t6 are checked by hand on release day."""
    def tag_on_origin(tag):
        r = subprocess.run(["git", "-C", str(root), "ls-remote", "--tags", "origin", tag], capture_output=True, text=True)
        return bool(r.stdout.strip())
    commit = _git(root, "rev-parse", "--verify", f"{CFG.PREREG_TAG}^{{commit}}").stdout.strip() or None
    anchor = Path(root) / CFG.ANCHOR
    try:
        anchor_commit = json.loads(anchor.read_text(encoding="utf-8")).get("commit") if anchor.exists() else None
    except ValueError:
        anchor_commit = None
    probs = manifest_at(root, CFG.PREREG_TAG) if commit else ["this plan's tag does not resolve"]
    out = {"checked": True, "tag": CFG.PREREG_TAG, "tag_commit": commit, "tag_on_origin": tag_on_origin(CFG.PREREG_TAG),
           "anchor_names_tag_commit": bool(commit) and anchor_commit == commit, "manifest_at_tag_problems": probs,
           "t6_tags": "checked by hand on release day"}
    out["ok"] = bool(out["tag_on_origin"] and out["anchor_names_tag_commit"] and not probs)
    r = subprocess.run(["git", "-C", str(root), "for-each-ref", "--format=%(taggerdate:iso-strict)", f"refs/tags/{CFG.PREREG_TAG}"],
                       capture_output=True, text=True)
    tag_date = r.stdout.strip() or None
    first = ((stage1 or {}).get("stage0_timing") or {}).get("t6_first_call")
    out["MQ_Blind"] = {"tag_date": tag_date, "t6_first_call": first, "locked_before_first_call": mq_blind(tag_date, first),
                       "note": "if not true, the plan is labelled registered after GR (section 8.2); this does not halt"}
    return out


def run(root, stage1_path, units_path, out_dir, release_mode=False, now=None, provenance=None):
    root, out_dir = Path(root), Path(out_dir)
    A = load_v113(root)
    gr, labels, stage1, s1_sha, why = read_stage1(stage1_path)
    inputs = {"v113_scorer": {"blob": CFG.V113_BLOB, "sha256": CFG.V113_SHA},
              "brand_domains": {"blob": CFG.DOMAINS_BLOB, "sha256": CFG.DOMAINS_SHA},
              "profile": {"ref": CFG.PROFILE_REF, "path": CFG.PROFILE_PATH, "sha256": CFG.PROFILE_SHA},
              "v112_unit_table": {"ref": CFG.V112_REF, "path": CFG.V112_PATH, "sha256": CFG.V112_SHA},
              "v134_stage1": {"sha256": s1_sha, "GR": gr, "labels": labels, "note": why}}
    if provenance:
        inputs["v134_read_at"] = provenance
    checks = {"MQ_Gate": {"GR": gr, "read": why is None, "reason": why},
              "MQ_Labels": {"unknown": [l for l in labels if l not in CFG.V134_LABELS]}}
    files = {}
    pcc_res = prof = g6 = None
    if gr == "PASS":
        if "one provider" in labels:
            raise Refused("a PASS carrying the label 'one provider' contradicts v1.34 section 3.6 (read as MARGINAL)")
        prof = read_profile(root)
        ckey = read_coder_keys(root)
        g6, g6_sha = read_g6(units_path, ckey, set(prof["units"]))
        inputs["v134_unit_file"] = {"sha256": g6_sha}
        if stage1.get("units_sha256") is None:
            raise Refused("Stage 1 does not record units_sha256")
        if stage1["units_sha256"] != g6_sha:
            raise Refused("the per-unit table SHA-256 differs from the one Stage 1 recorded")
        unit_table = read_unit_table(root)
        recs, ok = parity(A, stage1, g6, prof, unit_table, prof["units"])
        checks.update(recs)
        if not ok:
            write_once(out_dir / "aias_4_0_calibration_inputs.json", jdump(inputs))
            write_once(out_dir / "aias_4_0_calibration_checks.json", jdump(checks))
            raise Refused("a parity gate failed; the checks record is written and nothing else")
        pcc_res = pcc(A, {k: v["G"] for k, v in g6.items()}, prof["P"], prof["C"], prof["Cov"])
    row = route(gr, pcc_res["pcc"] if pcc_res else None, stage1.get("status") if isinstance(stage1, dict) else None)
    want = ROWS_TABLE[(gr, pcc_res["pcc"] if pcc_res else None)]
    checks["MQ_Row"] = {"row": row["row"], "equals_table_selection": (row["row"], row["released"]) == want}
    if not checks["MQ_Row"]["equals_table_selection"]:
        raise Refused("the routing code disagrees with the table of section 4.1")
    checks["MQ_Lock"] = lock_check(root, stage1) if release_mode else {"checked": False, "note": "dry run or test"}
    if release_mode and not checks["MQ_Lock"]["ok"]:
        raise Refused("MQ_Lock: this plan's tag, anchor or manifest does not hold")
    checks["MQ_Concurrent"] = concurrent_check() if release_mode else {"checked": False, "note": "dry run or test"}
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
            if u["rated"]:
                reason = ""
            elif u["o_b"] is None:
                reason = "no own domain"
            elif u["c_b"] == 0:
                reason = "no answer with a resolved cited source"
            else:
                reason = "fewer than six cited answers"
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
        names = read_brand_names(root)
        excl = {k for k in units if norm_name(names.get(k, k[1])) in EXCLUDE_D_S}
        table = {"calibration": calibration(A, units, prof["P"], prof["C"], prof["Cov"], G, ut["mentions"], pcc_res),
                 "D_J": radj(A, G, prof["P"], prof["C"], prof["Cov"]),
                 "D_W": {h: (stage1.get("results") or {}).get(h) for h in ("HG1", "HG2", "HG4")},
                 "D_S": d_s(A, units, excl, prof["P"], prof["C"], prof["Cov"], G, ut["mentions"]),
                 "D_Z": zero_mass(A, units, prof["P"], prof["C"], prof["Cov"], G, ut["mentions"], pcc_res),
                 "labels": labels, "adopted": False}
        files["table"] = write_once(out_dir / "aias_4_0_calibration_table.json", jdump(table))
    headline = CFG.HEADLINES[row["headline_key"]]
    if row["headline_key"] == "PCC_CLOSED":
        parts = [CFG.PCC_PART_NAMES[k] for k, v in pcc_res["legs"].items() if v["reading"] == "FALSIFIED"]
        headline = headline.format(part=" and ".join(parts))
    if row["headline_key"] == "CLOSED_NOT_SCORED":
        headline = headline.format(cause=row["cause"])
    record = {"row": row["row"], "aias_4_0": row["aias_4_0"], "released": row["released"], "headline": headline,
              "where_recorded": where_recorded(row), "files_sha256": files,
              "time_utc": (now or datetime.datetime.now(datetime.timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ"),
              "commit": _head(root), "draws": {"permutation": 0, "bootstrap": 0}}
    if row["released"]:
        record["labels"] = labels
        record["w10_sentence"] = CFG.W10_SENTENCE
        record["w11_class"] = CFG.W11_CLASS               # C4: AIAS 3.0's class, headline (W11) and bridge sentence (W2), verbatim
        record["w11_headline"] = CFG.W11_HEADLINE
        record["w2_bridge_sentence"] = CFG.W2_BRIDGE_SENTENCE
        record["w2_bridge_note"] = CFG.W2_BRIDGE_NOTE
    if table is not None:
        record["calibration_outcome"] = table["calibration"]["outcome"]
        record["add4_caveat"] = table["calibration"]["add4_caveat"]
        record["add3_comparison"] = table["calibration"]["add3_comparison"]
    write_once(out_dir / "aias_4_0_release_record.json", jdump(record))
    return {"row": row, "pcc": pcc_res, "table": table, "checks": checks, "record": record}


# ---------------------------------------------------------------- reading v1.34's files at a commit (B2)
def _git(root, *a):
    return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True)


def fetch_from_ref(root, ref, tag, stage1_path=None, units_path=None, manifest_path=None, scorer_path=None):
    """Both v1.34 Stage 1 files are read with `git show` at `ref`, a commit on origin that descends from v1.34's lock tag. Ref,
    blob and SHA-256 of both are logged in the provenance record. The Stage 1 document's prereg_tag, score_v1_34_sha256 and
    units_sha256 are checked against v1.34's lock manifest at the tag and the table. Returns (tmp folder, provenance); a missing
    Stage 1 file is left missing and `run` refuses it."""
    root = Path(root)
    stage1_path, units_path = stage1_path or CFG.V134_STAGE1_PATH, units_path or CFG.V134_UNIT_FILE
    manifest_path, scorer_path = manifest_path or CFG.V134_LOCK_MANIFEST, scorer_path or CFG.V134_SCORER_PATH
    full = _git(root, "rev-parse", "--verify", f"{ref}^{{commit}}").stdout.strip()
    if not full:
        raise Refused("the v1.34 ref does not resolve to a commit")
    if _git(root, "rev-parse", "--verify", f"{tag}^{{commit}}").returncode:
        raise Refused("the v1.34 lock tag does not resolve")
    if _git(root, "merge-base", "--is-ancestor", f"{tag}^{{commit}}", full).returncode:
        raise Refused("the v1.34 ref does not descend from the v1.34 lock tag")
    if not _git(root, "branch", "-r", "--contains", full).stdout.strip():
        raise Refused("the v1.34 ref is not on origin")
    tmp = Path(tempfile.mkdtemp(prefix="v134_"))
    prov = {"ref": full, "tag": tag, "files": {}}
    got = {}
    for key, path in (("stage1", stage1_path), ("units", units_path)):
        r = subprocess.run(["git", "-C", str(root), "show", f"{full}:{path}"], capture_output=True)
        if r.returncode:
            prov["files"][key] = {"path": path, "present": False}
            continue
        (tmp / key).write_bytes(r.stdout)
        got[key] = r.stdout
        prov["files"][key] = {"path": path, "present": True, "blob": _git(root, "rev-parse", f"{full}:{path}").stdout.strip(),
                              "sha256": sha256(r.stdout)}
    if "stage1" in got:
        hist = {}
        for key, path in (("stage1", stage1_path), ("units", units_path)):
            if key in got:
                hist[key] = _git(root, "log", "--format=%H %cI", f"{tag}^{{commit}}..{full}", "--", path).stdout.split("\n")
                hist[key] = [h for h in hist[key] if h.strip()]
        if any(len(v) != 1 for v in hist.values()):
            raise Refused("a v1.34 Stage 1 file was committed more than once after v1.34's tag")
        prov["stage1_commit"], prov["stage1_commit_time"] = hist["stage1"][0].split()
        if "units" in hist:
            prov["units_commit"] = hist["units"][0].split()[0]
        try:
            doc = json.loads(got["stage1"].decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            raise Refused("v1.34 Stage 1 file is unreadable")
        m = subprocess.run(["git", "-C", str(root), "show", f"{tag}:{manifest_path}"], capture_output=True, text=True)
        if m.returncode:
            raise Refused("v1.34's lock manifest cannot be read at the tag")
        scorer_sha = next((ln.split()[0] for ln in m.stdout.splitlines()
                           if not ln.startswith("#") and ln.split() and ln.split()[-1] == scorer_path), None)
        if scorer_sha is None:
            raise Refused("v1.34's lock manifest does not list its scorer")
        prov["stage1_doc_check"] = verify_stage1_doc(doc, tag, scorer_sha,
                                                     sha256(got["units"]) if "units" in got else None)
    return tmp, prov


def run_from_ref(root, ref, tag, out_dir, release_mode=False, stage1_path=None, units_path=None, manifest_path=None,
                 scorer_path=None, now=None):
    """fetch_from_ref, then run on the fetched files with the provenance written to the inputs record."""
    tmp, prov = fetch_from_ref(root, ref, tag, stage1_path, units_path, manifest_path, scorer_path)
    return run(root, tmp / "stage1", tmp / "units", out_dir, release_mode, now, provenance=prov)


def check_v134_tag(root, tag, cfg=None):
    """The v1.34 tag on the command line is the one this plan pinned at its lock, and it names the pinned commit."""
    cfg = cfg or CFG
    if tag != cfg.V134_PREREG_TAG or tag.endswith("rN") or not cfg.V134_LOCK_COMMIT:
        raise Refused("the v1.34 tag on the command line is not the tag this plan pinned at its lock")
    if _git(root, "rev-parse", "--verify", f"{tag}^{{commit}}").stdout.strip() != cfg.V134_LOCK_COMMIT:
        raise Refused("v1.34's tag does not name the commit this plan pinned at its lock")
    return True


REFUSAL_LOG = f"{CFG.PHASE_DIR}/refusals_aias_4_0_calibration.log"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--root", default=str(DEFAULT_ROOT))
    ap.add_argument("--v134-ref", required=True, help="a commit on origin that descends from v1.34's lock tag")
    ap.add_argument("--v134-tag", default=CFG.V134_PREREG_TAG, help="v1.34's lock tag (v1.34-prereg-rN, as pinned in the config)")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    root = Path(a.root)
    try:
        check_v134_tag(root, a.v134_tag)
        res = run_from_ref(root, a.v134_ref, a.v134_tag, a.out or root / CFG.OUTPUT_DIR, release_mode=True)
    except Refused as e:
        with open(root / REFUSAL_LOG, "a", encoding="utf-8") as fh:
            fh.write(f"{datetime.datetime.now(datetime.timezone.utc):%Y-%m-%dT%H:%M:%SZ}\t{e}\n")
        print(f"REFUSED: {e}")
        sys.exit(2)
    print(json.dumps({"row": res["row"]["row"], "aias_4_0": res["row"]["aias_4_0"]}, indent=1))


if __name__ == "__main__":
    main()
