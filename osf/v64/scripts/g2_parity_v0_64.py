#!/usr/bin/env python3
"""
g2_parity_v0_64.py -- gate G2 (code parity, draft section 5.3), offline.

Recomputes, from the frozen public files only (git objects, no network):
  (a) v0.45's N3 recall Presence pi_hat and consistency phi at t5 (S0), 112 brands, through v0.42's scorer functions
      that v0.64 re-uses, and compares them with osf/v45/v45_unit_table.csv (tag v0.45-scoring-locked);
  (b) v0.46's choice-weighted AUC U_P (H1) for each of its three choosers and pooled (locked pooled value 0.849),
      through (i) the UNCHANGED v0.46 scorer (run as a file, from the scored commit) and (ii) v0.64's generated fork
      (score_core_v0_64.py); both are compared with osf/v46/data/v46_results.json.
Only the point statistics are compared (they do not depend on permutation or bootstrap draws), so the draw scale is
tiny. Tolerance 1e-9. Writes a JSON record; exit 0 iff every comparison matches.

  (c) review W36 item 2: the panel's t5 coded tables are re-coded from the panel's raw file with v0.42's coder (in process,
      judge off, v0.23 Phase A rows copied as v0.45's S-Q run did): the PRIMARY tables (osf/v45/data/coded, tag
      v0.45-scoring-locked) and the S-Q tables (U+2018 and U+2019 mapped to U+0027 before coding;
      osf/v45/sensitivity/out/coded_t5 at tag v0.45-scored) must be reproduced cell for cell.

Usage: python3 g2_parity_v0_64.py --out FILE.json
"""
import argparse
import csv
import json
import math
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "v45/scripts"))
import score_v0_45 as S45         # noqa: E402  (imports v0.42's coder first: it may re-exec under a HOME shim)
import config_v0_64 as CFG   # noqa: E402

REPO = HERE.parents[2]
TOL = 1e-9
REF45, REF46 = "v0.45-scoring-locked", "33e3fbb0"


def _archive(ref, paths, dest):
    p = subprocess.run(["git", "-C", str(REPO), "archive", ref, *paths], capture_output=True, timeout=300)
    if p.returncode:
        raise RuntimeError(f"git archive {ref}: {p.stderr.decode()[:300]}")
    subprocess.run(["tar", "-x", "-C", str(dest)], input=p.stdout, check=True, timeout=300)


def _num(x):
    return None if x in ("", None) else float(x)


def part_a(tmp):
    """v0.45 N3 pi_hat and phi, t5 S0."""
    _archive(REF45, ["osf/v45/data/t5_raw.jsonl", "osf/v45/data/coded", "osf/v45/v45_unit_table.csv"], tmp)
    S, C = S45.S, S45.C
    d = Path(tmp) / "osf/v45/data"
    raw = C.read_raw(d / "t5_raw.jsonl")
    A, B = C.read_tables(d / "coded")
    w5 = S45.Wave(raw, A, B, S45.brands_list(), "t5")
    models = list(S.MODELS)
    pi = S.pi_hat(w5.D, models, "S0")
    phi = S.phi_panel(w5.D, models, "S0")
    rows = list(csv.DictReader(open(Path(tmp) / "osf/v45/v45_unit_table.csv", encoding="utf-8")))
    worst_pi = worst_phi = 0.0
    n_pi = n_phi = n_part = bad = 0
    for r in rows:
        k = (r["substrate"], r["brand"])
        lp, lf = _num(r["pi_t5_S0"]), _num(r["phi_t5_S0"])
        mine_pi, (mine_phi, mine_part, _p) = pi[k], phi[k]
        if lp is not None and math.isfinite(mine_pi):
            worst_pi = max(worst_pi, abs(lp - mine_pi)); n_pi += 1
        else:
            bad += int(not (lp is None and not math.isfinite(mine_pi)))
        if lf is not None and mine_phi is not None:
            worst_phi = max(worst_phi, abs(lf - mine_phi)); n_phi += 1
        else:
            bad += int(not (lf is None and mine_phi is None))
        bad += int(r["phi_partition_t5_S0"] != mine_part)
        n_part += 1
    ok = bad == 0 and worst_pi <= TOL and worst_phi <= TOL and len(rows) == 112
    return {"source": f"{REF45} osf/v45/v45_unit_table.csv", "n_units": len(rows), "models": models,
            "pi_t5_S0": {"n_compared": n_pi, "max_abs_diff": worst_pi},
            "phi_t5_S0": {"n_compared": n_phi, "max_abs_diff": worst_phi},
            "partition_labels_compared": n_part, "mismatches": bad, "pass": bool(ok)}


def part_c(tmp):
    """Re-code the panel's t5 raw answers; compare with the locked primary and S-Q tables, cell for cell."""
    _archive(REF45, ["osf/v45/data/t5_raw.jsonl", "osf/v45/data/coded"], tmp)
    _archive("v0.45-scored", ["osf/v45/sensitivity/out/coded_t5"], tmp)
    C = S45.C
    qm = str.maketrans({"\u2019": "'", "\u2018": "'"})
    base = Path(tmp) / "osf/v45"
    calls = C.dedupe_calls(C.read_raw(base / "data/t5_raw.jsonl"))
    probes = C.load_probe_map(REPO / "osf/v45/prereg/probes_v0_45.jsonl")
    A0, B0 = C.read_tables(base / "data/coded")
    Aq, Bq = C.read_tables(base / "sensitivity/out/coded_t5")
    n_curly = sum(1 for r in calls if C.is_answered(r) and any(ch in r["text"] for ch in "\u2019\u2018"))

    def recode(cs, label):
        Ar, Br = C.code_calls(cs, probes, strip=True, judge_client=None)
        Ar = [r for r in Ar if r["substrate"] != "v0.23"] + [dict(r) for r in A0 if r["substrate"] == "v0.23"]
        d = Path(tmp) / f"rt_{label}"
        C.write_tables(Ar, Br, d)
        return C.read_tables(d)

    def diff(A, B, Aref, Bref):
        kb = lambda r: (r["call_id"], r["brand"])
        ka = lambda r: r["call_id"]
        db, da = {kb(r): r for r in B}, {ka(r): r for r in A}
        rb, ra = {kb(r): r for r in Bref}, {ka(r): r for r in Aref}
        return {"B_rows": [len(db), len(rb)], "A_rows": [len(da), len(ra)],
                "B_cells_differ": sum(1 for k in set(db) | set(rb) if db.get(k) != rb.get(k)),
                "A_rows_differ": sum(1 for k in set(da) | set(ra) if da.get(k) != ra.get(k))}
    prim = diff(*recode(calls, "primary"), A0, B0)
    mapped = [dict(r, text=r["text"].translate(qm)) if isinstance(r.get("text"), str) else dict(r) for r in calls]
    sq = diff(*recode(mapped, "sq"), Aq, Bq)
    flips = diff(Aq, Bq, A0, B0)
    ok = all(d["B_cells_differ"] == 0 and d["A_rows_differ"] == 0 for d in (prim, sq))
    return {"primary_tables_reproduced": prim, "S_Q_tables_reproduced": sq, "S_Q_vs_primary_locked_cells_differing": flips,
            "t5_answers_with_U2018_U2019": n_curly, "sources": [f"{REF45} osf/v45/data/coded", "v0.45-scored osf/v45/sensitivity/out/coded_t5"],
            "pass": bool(ok)}


def part_d(tmp):
    """Section 5.3: the panel values the verdict rules of section 2.2 and 2.3 need, computed on the panel's S-Q tables (as
    reproduced cell for cell by part C) and, beside them, on the primary (unmapped) tables (S-Q0). Computed with the
    scorer's own functions (score_v0_64.loo_values, panel_concentration): v0.42's pi_hat and rho_pw on exact counts."""
    import score_v0_64 as SC
    S, C = S45.S, S45.C
    raw = C.read_raw(Path(tmp) / "osf/v45/data/t5_raw.jsonl")
    brands = S45.brands_list()
    cfg = S.Cfg(10, 10)
    out = {}
    for label, d in (("S-Q", Path(tmp) / "rt_sq"), ("S-Q0", Path(tmp) / "rt_primary")):
        A, B = C.read_tables(d)
        w = S45.Wave(raw, A, B, brands, "t5")
        loo = SC.loo_values(w, cfg, CFG.SEEDS_PART1["H_Muse_Order_Agreement"])
        panel = SC.panel_concentration(w, SC.brands_by_substrate(w.D))
        c = {m: panel[m]["C"] for m in panel}
        lo, hi, mn = min(c.values()), max(c.values()), min(loo.values())
        out[label] = {"tables": "reproduced from the panel's raw file by part C",
                      "panel_LOO_rho_pw": loo, "min_LOO": mn, "confirm_floor_min_LOO_minus_0.05": mn - CFG.CONC_MARGIN_CONF,
                      "panel_C_m": c, "C_min": lo, "C_max": hi,
                      "confirmed_band": [lo - CFG.CONC_MARGIN_CONF, hi + CFG.CONC_MARGIN_CONF],
                      "falsified_below": lo - CFG.CONC_MARGIN_FALS, "falsified_above": hi + CFG.CONC_MARGIN_FALS}
    out["pass"] = all(math.isfinite(v) for lab in ("S-Q", "S-Q0") for v in out[lab]["panel_LOO_rho_pw"].values())
    return out


def _u_from(path):
    r = json.load(open(path, encoding="utf-8"))
    out = {"pooled": r["tests"]["H1"]["U"], "n_pooled": r["tests"]["H1"]["n"]}
    for k, v in r["sensitivities"].items():
        if k.startswith("S-Model-"):
            out[k[len("S-Model-"):]] = v["H1"]["U"]
    return out


def part_b(tmp):
    """v0.46 U_P per chooser and pooled; unchanged scorer and v0.64 fork."""
    _archive(REF46, ["osf/v46/data/coded", "osf/v46/data/v46_results.json", "osf/v46/data/v46_raw.jsonl"], tmp)
    base = Path(tmp) / "osf/v46/data"
    locked = _u_from(base / "v46_results.json")
    coded, pred = base / "coded/v46_choices_coded.jsonl", base / "coded/v46_predictors.csv"
    res = {"locked": locked, "source": f"{REF46} osf/v46/data/v46_results.json"}
    # (i) the unchanged v0.46 scorer from the scored commit, run as a file
    src = Path(tmp) / "v46src"
    src.mkdir()
    _archive(REF46, ["osf/v46/scripts", "osf/v46/prereg", "osf/v19", "osf/v41/scripts", "osf/v42/scripts",
                     "osf/methodology/v1_10/registries", "scripts", "prereg"], src)
    outs = {}
    for label, script in (("unchanged_v0_46", src / "osf/v46/scripts/score_v0_46.py"),
                          ("v0_64_fork", HERE / "score_core_v0_64.py")):
        o = Path(tmp) / f"{label}.json"
        env = dict(os.environ)
        env.pop("META_API_KEY", None)
        p = subprocess.run([sys.executable, str(script), "--coded", str(coded), "--predictors", str(pred),
                            "--out", str(o), "--draws-scale", "0.001"], capture_output=True, text=True,
                           timeout=1800, cwd=str(script.parent), env=env)
        if p.returncode or not o.exists():
            outs[label] = {"error": (p.stderr or p.stdout)[-400:]}
            continue
        outs[label] = _u_from(o)
    ok = True
    for label, got in outs.items():
        if "error" in got:
            ok = False
            continue
        diffs = {k: abs(got[k] - locked[k]) for k in locked if k != "n_pooled" and k in got}
        got["max_abs_diff_vs_locked"] = max(diffs.values()) if diffs else None
        got["pass"] = bool(diffs and len(diffs) == 4 and max(diffs.values()) <= TOL)
        ok = ok and got["pass"]
    res.update(outs)
    res["pooled_rounds_to_0.849"] = round(locked["pooled"], 3) == 0.849
    res["pass"] = bool(ok and res["pooled_rounds_to_0.849"])
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        rec = {"gate": "G2", "tolerance": TOL, "part_a_v0_45": part_a(tmp), "part_b_v0_46": part_b(tmp),
               "part_c_v0_45_tables": part_c(tmp)}
        rec["part_d_panel_values_for_the_text"] = part_d(tmp)
    rec["pass"] = (rec["part_a_v0_45"]["pass"] and rec["part_b_v0_46"]["pass"] and rec["part_c_v0_45_tables"]["pass"]
                   and rec["part_d_panel_values_for_the_text"]["pass"])
    for lab in ("S-Q", "S-Q0"):
        v = rec["part_d_panel_values_for_the_text"][lab]
        print(f"[G2 part D] {lab}: panel LOO rho_pw " + ", ".join(f"{m} {x:.4f}" for m, x in v["panel_LOO_rho_pw"].items())
              + f"; min {v['min_LOO']:.4f}; bar {v['confirm_floor_min_LOO_minus_0.05']:.4f}; C_m "
              + ", ".join(f"{m} {x:.4f}" for m, x in v["panel_C_m"].items())
              + f"; band {v['confirmed_band'][0]:.4f} to {v['confirmed_band'][1]:.4f}; falsified below {v['falsified_below']:.4f} or above {v['falsified_above']:.4f}")
    Path(a.out).write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"G2_pass": rec["pass"], "a": rec["part_a_v0_45"]["pi_t5_S0"], "phi": rec["part_a_v0_45"]["phi_t5_S0"],
                      "b_locked": rec["part_b_v0_46"]["locked"], "c": {k: v for k, v in rec["part_c_v0_45_tables"].items() if k != "sources"}}, indent=1))
    return 0 if rec["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
