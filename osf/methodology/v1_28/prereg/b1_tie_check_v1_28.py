#!/usr/bin/env python3
"""B1 check (lane C3b, Thu 2026-12-03): does v1.19's floating-point identity load change any value v1.19 published?

Runs v1.19's LOCKED scorer (score_v1_19.py, SHA-256 7bbf6b1c...4242, imported unchanged) on v1.19's own locked inputs
(staged by stage_b1.sh from the blobs its run log names) twice for every H35 path: once with the locked il_from_t4
(floating point, as published) and once with an exact-arithmetic version (identity load as the exact rational
(ku*nc - kc*nu)/(nu*nc), converted to the nearest double once). Compares the two H35 outputs with each other and with
the published outputs/v119_verdicts.json. No model call, no network, no write outside the scratch folder.

Privacy of the statistic: this script records NO identity-load value, NO rho and NO Cov* value. It records counts,
booleans, unit keys whose within-category rank differs, and float-noise magnitudes only.
"""
import collections
import hashlib
import json
import platform
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "osf/methodology/v1_12/scripts"))
sys.path.insert(0, str(ROOT / "osf/methodology/v1_19/scripts"))
import numpy as np      # noqa: E402
import scipy            # noqa: E402
import score_v1_19 as S  # noqa: E402
A = S.A

LOCKED = {"score_v1_19.py": "7bbf6b1cc22aa26ed2892c07cab930c4497515c06b54261c5b3365c19b2c4242",
          "score_v1_12.py": "f7689898fdc68715f207ffc0c1e335a0264aefcce0b2836d1fd5e79624709d20",
          "v119_verdicts.json": "bf363060e4e90aed81c918544f561b43f387b5e41ef20d08d4844dc2d2176776"}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def il_exact(coded_b_rows, channel_of_probe, units, models, excluded=()):
    """S.il_from_t4 line for line, except the two returned values: exact rationals, each converted to float once."""
    calls = collections.defaultdict(set)
    named = collections.defaultdict(set)
    excluded = set(excluded)
    for r in coded_b_rows:
        if r["model"] not in models or (r.get("condition") or "S0") != "S0" or r["substrate"] not in S.TRIO:
            continue
        if r["call_id"] in excluded:
            continue
        ch = channel_of_probe.get((r["substrate"], r["probe_id"]), channel_of_probe.get(r["probe_id"]))
        if ch not in ("R_cat", "R_cult"):
            continue
        calls[(r["substrate"], ch)].add(r["call_id"])
        if str(r["mentioned"]) in ("1", "True", "true"):
            named[(r["substrate"], r["brand"], ch)].add(r["call_id"])
    out, counts = {}, {}
    for (s, b) in units:
        if s not in S.TRIO:
            continue
        nc, nu = len(calls[(s, "R_cat")]), len(calls[(s, "R_cult")])
        kc, ku = len(named[(s, b, "R_cat")]), len(named[(s, b, "R_cult")])
        counts[s] = {"n_cat": nc, "n_cult": nu}
        if nc and nu:
            out[(s, b)] = {"il": float(Fraction(ku * nc - kc * nu, nu * nc)), "pi_hat": float(Fraction(kc + ku, nc + nu)),
                           "_exact": Fraction(ku * nc - kc * nu, nu * nc)}
    return out, counts


def main():
    rec = {"lane": "C3b", "date": "2026-12-03", "python": platform.python_version(), "numpy": np.__version__,
           "scipy": scipy.__version__, "files": {}}
    for name, p in (("score_v1_19.py", S.__file__), ("score_v1_12.py", A.__file__),
                    ("v119_verdicts.json", ROOT / "osf/methodology/v1_19/outputs/v119_verdicts.json")):
        rec["files"][name] = {"sha256": sha(p), "locked": sha(p) == LOCKED[name]}
        assert sha(p) == LOCKED[name], name
    pub = json.loads((ROOT / "osf/methodology/v1_19/outputs/v119_verdicts.json").read_text(encoding="utf-8"))

    paths = dict(S.REAL_PATHS)
    inp, unit_rows, _rec = S.load_real(paths)
    p = {k: Path(v) for k, v in paths.items() if isinstance(v, (str, Path))}
    excl, _w = A.t4_excluded(A.read_jsonl(p["t4_raw"]))
    _ca, cb = A.read_t4_coded(p["t4_coded"])
    units = sorted((s, b) for s in inp["brands"] for b in inp["brands"][s])
    chan = S.load_channels(p["t4_probes"])
    il_f = inp["il"]                                     # the locked function's output, as load_real builds it
    il_e_full, counts = il_exact(cb, chan, units, list(A.T4_N3), excl)
    il_e = {k: {"il": v["il"], "pi_hat": v["pi_hat"]} for k, v in il_e_full.items()}
    rec["t4_channel_call_counts"] = counts

    # 1. value-level comparison (no value recorded)
    assert set(il_f) == set(il_e)
    elig_f = {k for k, v in il_f.items() if 0 < v["pi_hat"] < 1}
    elig_e = {k for k, v in il_e.items() if 0 < v["pi_hat"] < 1}
    rec["units_with_il"] = len(il_f)
    rec["eligible_same_set"] = elig_f == elig_e
    rec["eligible_count"] = len(elig_f)
    rec["pi_hat_bit_identical_all_units"] = all(il_f[k]["pi_hat"] == il_e[k]["pi_hat"] for k in il_f)
    diffs = [abs(il_f[k]["il"] - il_e[k]["il"]) for k in elig_f]
    rec["il_float_minus_exact_max_abs"] = max(diffs) if diffs else 0.0
    rec["il_float_not_bit_identical_to_exact"] = sum(1 for k in elig_f if il_f[k]["il"] != il_e[k]["il"])
    # exact tie groups within category among eligible units, and how many of them the float values split
    groups = collections.defaultdict(list)
    for k in elig_f:
        groups[(k[0], il_e_full[k]["_exact"])].append(k)
    tie_groups = [g for g in groups.values() if len(g) > 1]
    split = [g for g in tie_groups if len({il_f[k]["il"] for k in g}) > 1]
    rec["eligible_exact_tie_groups"] = len(tie_groups)
    rec["eligible_units_in_exact_ties"] = sum(len(g) for g in tie_groups)
    rec["eligible_tie_groups_split_by_float"] = len(split)
    rec["eligible_units_in_split_groups"] = sum(len(g) for g in split)

    # 2. the statistic's inputs on the rated set (ranks only; no rho recorded)
    _t, cov = S.cov_map_for(inp["ans"], inp["brands"], inp["design"]["ceps"], inp["panel"], A.FLOOR_FULL)
    ef = {k: v["il"] for k, v in il_f.items() if 0 < v["pi_hat"] < 1}
    ee = {k: v["il"] for k, v in il_e.items() if 0 < v["pi_hat"] < 1}
    rf, kf, xf, yf, gf, inf_f = S.rho_pair(ef, cov)
    re_, ke, xe, ye, ge, inf_e = S.rho_pair(ee, cov)
    rec["paired_same_keys"] = list(kf) == list(ke)
    rec["paired_info_float"] = {"n": inf_f["n"], "per_category": inf_f["per_category"], "n_categories": inf_f["n_categories"]}
    rkf, rke = A.centred_within_ranks(xf, gf), A.centred_within_ranks(xe, ge)
    rank_diff = [list(kf[i]) for i in range(len(kf)) if rkf[i] != rke[i]]
    rec["paired_units_rank_differs"] = len(rank_diff)
    rec["paired_units_rank_differs_keys"] = rank_diff
    rec["in_memory_rho_w_bit_identical"] = bool(rf == re_) if (np.isfinite(rf) and np.isfinite(re_)) else None
    rec["in_memory_rho_w_differs_by_more_than_1e-12"] = bool(abs(rf - re_) > 1e-12) if np.isfinite(rf) else None
    rec["note_rho"] = "rho_w is computed in memory by h35 before its floor check; its value is not recorded here"

    # 3. every H35 path of v1.19 (primary and the sensitivities that touch #35), float vs exact vs published
    variants = {"primary": ({}, None), "S-COI": ({"exclude": S.COI_UNITS}, None), "S-Floor6": ({"floor": 6}, None)}
    for c in A.CATS:
        variants[f"S-LOCO-{c}"] = ({"exclude": tuple((c, b) for b in inp["brands"].get(c, ()))}, None)
    c3 = S.c3_panel(inp)
    if c3 is not None:
        variants["S-C3"] = ({}, {"panel": c3})
    res = {}
    for name, (opts, repl) in variants.items():
        df = S.score_b(dict(inp, il=il_f, **(repl or {})), S.N_PERM, S.GAP_B, ("35",), opts)
        de = S.score_b(dict(inp, il=il_e, **(repl or {})), S.N_PERM, S.GAP_B, ("35",), opts)
        hf, he = df["H35"], de["H35"]
        if name == "primary":
            published = pub["H35"]
            same_pub = json.dumps(S.clean(hf), sort_keys=True) == json.dumps(published, sort_keys=True)
        else:
            pv = pub["sensitivities"][name]["verdicts"]
            published = {h: pv.get(h) for h in ("H35_IL_Coverage", "H35_IL_Robust_cell", "H35_IL_CueType")}
            mine = {h: df["verdict_summary"].get(h) for h in published}
            same_pub = mine == published
        res[name] = {"float_equals_exact": json.dumps(S.clean(hf), sort_keys=True) == json.dumps(S.clean(he), sort_keys=True),
                     "float_equals_published": same_pub,
                     "n": hf.get("n"), "per_category": hf.get("per_category"), "eligible": hf.get("eligible_il_units"),
                     "verdicts": {"primary": hf["primary"].get("verdict"), "robust": (hf.get("robust") or {}).get("verdict"),
                                  "cue_type": (hf.get("cue_type") or {}).get("verdict")}}
    rec["h35_paths"] = res
    rec["all_paths_float_equals_exact"] = all(v["float_equals_exact"] for v in res.values())
    rec["all_paths_float_equals_published"] = all(v["float_equals_published"] for v in res.values())
    rec["s_il_t1_note"] = ("S-IL-t1 uses v0.37's integer count difference (R_cult_total - R_cat_total), exact in floating "
                           "point; it does not use il_from_t4 and is not affected")

    # 4. the grid at 27 answered calls per channel (the review's example), generic
    g27 = collections.defaultdict(set)
    for ku in range(28):
        for kc in range(28):
            g27[Fraction(ku * 27 - kc * 27, 27 * 27)].add(ku / 27 - kc / 27)
    rec["grid_27x27"] = {"exact_values": len(g27), "exact_values_with_more_than_one_float": sum(1 for v in g27.values() if len(v) > 1)}
    OUT.write_text(json.dumps(rec, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps({k: rec[k] for k in rec if k not in ("h35_paths",)}, indent=1, default=str))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
