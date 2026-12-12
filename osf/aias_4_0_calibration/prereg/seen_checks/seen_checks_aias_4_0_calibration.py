#!/usr/bin/env python3
"""seen_checks_aias_4_0_calibration.py

AIAS 4.0 calibration pre-registration, r0: descriptive checks on ARCHIVED t4 and t5 data.

Everything here is SEEN: the values were computed before the plan was fixed and the plan's rules are not
tuned on them (section 9 of the pre-registration). No model call, no network call, no spend. The only
inputs are git objects at pinned refs and the locked v1.13 scorer, imported by git blob and SHA-256.
No permutation draw and no bootstrap draw is made, so no seed is used.

Usage (from inside the repository):
    python3 seen_checks_aias_4_0_calibration.py --out OUTPUT.json

Inputs (pinned):
  * v1.13 scorer, git blob 7ac062d998fb7f3c3c38d8138af7bab041b2ab58, SHA-256 fee2e553...a8641 (rho_w, sep_leg)
  * AIAS 3.0 profile at tag aias-3-0-data-locked (commit 9b1bd3b4), SHA-256 4dfbc915...77af
  * v1.34 Stage 0 rehearsal file at commit 96c8d040 (per-unit G*_cite at t5 on the Anthropic and OpenAI answers)
"""
import argparse
import csv
import hashlib
import importlib.util
import io
import json
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path

V113_BLOB = "7ac062d998fb7f3c3c38d8138af7bab041b2ab58"
V113_SHA = "fee2e5530030730ca964bb080840db4ca3b66b68b8c1d1ae3bb988dbd17a8641"
PROFILE_REF = "9b1bd3b4c15374bfb5fa7e6cd07260197aa857e2"           # commit of tag aias-3-0-data-locked
PROFILE_PATH = "osf/aias_3_0/outputs/aias_3_0_profile.csv"
PROFILE_SHA = "4dfbc915a229ef3a43313577dd111999c28252385d8db50e2f849e09d7fb77af"
STAGE0_REF = "96c8d040"                                            # v1.34 r2 amended, tip when read
STAGE0_PATH = "osf/methodology/v1_34/prereg/stage0_rehearsal/stage0_t5_gcite_v1_34.json"
STAGE0_SHA = "6ff567525fc66f22bc408236864014c9f6de48626f1de94efe823ab763754832"
DOMAINS_BLOB = "1143a404b00861a215ae848a164d3066658ceccc"        # v1.13 brand_domains_v1_13.csv (read with git cat-file)
DOMAINS_SHA = "38198fdfa92ccff58dbba3fcc2e06930310a8df55d5933c9ca6d77646f9a855a"
SUBSTRATE = {"v19": "v0.19", "v20": "v0.20", "v21": "v0.21", "v22": "v0.22", "v23": "v0.23"}


def git_bytes(spec):
    return subprocess.check_output(["git", "show", spec])


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def load_v113():
    b = subprocess.check_output(["git", "cat-file", "-p", V113_BLOB])
    if sha256(b) != V113_SHA:
        raise SystemExit("REFUSED: v1.13 scorer SHA-256 differs from the pin")
    d = tempfile.mkdtemp(prefix="v113_")
    p = Path(d) / "score_v1_13.py"
    p.write_bytes(b)
    spec = importlib.util.spec_from_file_location("score_v1_13", p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["score_v1_13"] = mod
    spec.loader.exec_module(mod)
    return mod


def quantiles(vals):
    s = sorted(vals)
    if not s:
        return None

    def q(p):
        pos = (len(s) - 1) * p
        lo, hi = int(pos), min(int(pos) + 1, len(s) - 1)
        return s[lo] + (s[hi] - s[lo]) * (pos - lo)
    return {"n": len(s), "min": s[0], "q25": q(0.25), "median": q(0.5), "q75": q(0.75), "max": s[-1],
            "mean": sum(s) / len(s), "sd": statistics.pstdev(s) if len(s) > 1 else 0.0}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    A = load_v113()

    pb = git_bytes(f"{PROFILE_REF}:{PROFILE_PATH}")
    if sha256(pb) != PROFILE_SHA:
        raise SystemExit("REFUSED: AIAS 3.0 profile SHA-256 differs from the pin")
    prof = list(csv.DictReader(io.StringIO(pb.decode("utf-8"))))
    sb = git_bytes(f"{STAGE0_REF}:{STAGE0_PATH}")
    if sha256(sb) != STAGE0_SHA:
        raise SystemExit("REFUSED: v1.34 Stage 0 rehearsal file SHA-256 differs from the pin")
    st0 = json.loads(sb.decode("utf-8"))

    # keys: stage 0 'v20|A.1' (substrate, brand_id) -> ('v0.20', coder_key), as the AIAS 3.0 profile names units
    db = git_bytes(f"{DOMAINS_BLOB}")
    if sha256(db) != DOMAINS_SHA:
        raise SystemExit("REFUSED: brand_domains_v1_13.csv SHA-256 differs from the pin")
    ckey = {}
    for r in csv.DictReader(io.StringIO(db.decode("utf-8"))):
        ckey[(r["substrate"].strip(), r["brand_id"].strip())] = r["coder_key"].strip()

    def unit_key(k):
        s, b = k.split("|", 1)
        return (SUBSTRATE[s], ckey[(s, b)])
    G, counts = {}, {}
    for k, v in st0["g_star_cite"].items():
        G[unit_key(k)] = v
    for model, d in st0["counts"]["cite"].items():
        for k, trip in d.items():
            c = counts.setdefault(unit_key(k), [0, 0, 0])
            for i in range(3):
                c[i] += (trip[i] or 0) if trip else 0
    P, C, Cov, inU3, units = {}, {}, {}, {}, []
    for r in prof:
        key = (r["substrate"], r["brand"])
        units.append(key)
        inU3[key] = r["in_U3"] == "1"
        if r["P_defined"] == "1":
            P[key] = float(r["P"])
        if r["C_rated"] == "1":
            C[key] = float(r["C_star"])
        if r["Cov_rated"] == "1":
            Cov[key] = float(r["Cov_star"])
    missing = sorted(k for k in units if k not in G)
    extra = sorted(k for k in G if k not in set(units))
    if missing or extra:
        raise SystemExit(f"REFUSED: key mismatch, {len(missing)} profile units missing, {len(extra)} extra")
    Gr = {k: v for k, v in G.items() if v is not None}

    out = {"label": "SEEN descriptive checks, computed before the plan was fixed; nothing here is a verdict and "
                    "no rule of the pre-registration was tuned on these values",
           "pins": {"v113_scorer_blob": V113_BLOB, "v113_scorer_sha256": V113_SHA, "profile_ref": PROFILE_REF,
                    "profile_sha256": PROFILE_SHA, "stage0_ref": STAGE0_REF, "stage0_sha256": STAGE0_SHA},
           "units": len(units), "draws": {"permutation": 0, "bootstrap": 0}}

    # D1 scale facts: G*_cite at t5 (two providers)
    by_cat = {}
    for (s, b), v in G.items():
        d = by_cat.setdefault(s, {"units": 0, "rated": 0, "at_zero": 0})
        d["units"] += 1
        if v is not None:
            d["rated"] += 1
            d["at_zero"] += (v == 0)
    vals = [v for v in Gr.values()]
    cb = [counts[k][1] for k in Gr]
    out["D1_scale_t5"] = {"rated": len(Gr), "share_at_zero": sum(v == 0 for v in vals) / len(vals),
                          "G_star_cite_distribution": quantiles(vals),
                          "c_b_among_rated": quantiles([float(x) for x in cb]),
                          "per_category": by_cat,
                          "note": "G*_cite,t5 on the Anthropic and OpenAI answers, v1.34 Stage 0 rehearsal file"}

    # D2 commensurability: spread of each released score among its rated units
    out["D2_spread"] = {"P_AIAS_3_0": quantiles(list(P.values())), "C_star_AIAS_3_0": quantiles(list(C.values())),
                        "Cov_star_AIAS_3_0": quantiles(list(Cov.values())),
                        "G_star_cite_t5": quantiles(vals)}

    # D3 cross-wave single-estimate legs (G at t5; P, C*, Cov* at the t4 week as AIAS 3.0 released them)
    legs = {}
    for name, comp in (("P", P), ("C_star", C), ("Cov_star", Cov)):
        leg = A.sep_leg(Gr, comp, seed=0, n_perm=0, n_boot=0, centred=True, sided="two")
        legs[name] = {"rho_w": leg["rho_w"], "n": leg["n"], "n_substrates": leg["n_substrates"],
                      "per_substrate": leg["per_substrate"], "dropped_substrates": leg["dropped_substrates"],
                      "below_n_floor": leg["below_n_floor"],
                      "band_label_single_leg": A.sep_verdict([leg])}
    out["D3_cross_wave_legs"] = {"legs": legs,
                                 "label": "cross-wave and descriptive: G*_cite at t5 against the scores AIAS 3.0 released "
                                          "for the t4 week; bands of v1.13 (0.30, 0.50) read for orientation only",
                                 "p_values": "not computed (no permutation draws)"}

    # D4 overlap of rated sets: what a four-score joint test would have to work with
    both = [k for k in Gr if k in P and k in C and k in Cov]
    cat_n = {}
    for s, b in both:
        cat_n[s] = cat_n.get(s, 0) + 1
    gcov = [k for k in Gr if k in Cov]
    gcov_cat = {}
    for s, b in gcov:
        gcov_cat[s] = gcov_cat.get(s, 0) + 1
    out["D4_overlap_t5"] = {"G_rated": len(Gr), "G_and_Cov_rated": len(gcov), "G_and_Cov_per_category": gcov_cat,
                            "G_and_P_and_C_and_Cov_rated": len(both), "four_score_per_category": cat_n,
                            "categories_with_5_or_more": sum(1 for v in cat_n.values() if v >= 5),
                            "meets_unit_floor_30": len(both) >= 30}
    Path(a.out).write_text(json.dumps(out, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("D1_scale_t5", "D3_cross_wave_legs", "D4_overlap_t5")}, indent=1)[:6000])


if __name__ == "__main__":
    main()
