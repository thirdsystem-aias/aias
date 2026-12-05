#!/usr/bin/env python3
"""make_synthetic_v1_30.py: a synthetic world in the pinned file formats, and the v1.30 dry run.

Every DATA file the scorer reads (t1-t3 raw files, the three-wave table, the t4/t5 coded tables and brand
or unit tables, the S-Q flip records, v0.32's files, the two MC-only verdict files) is written here from
random draws. The CODE and the REGISTRIES (the locked v0.41 loading path, its matchers and registries) are
the pinned ones, read from git objects, so the dry run exercises the real build path. Brand names come from
the registries (names only); no archived answer, count or code is read.

The synthetic world plants the S-Q cells on record (t1: 1, t2: 0, t3: 2 named cells in raw text; t4: 46
and t5: 56 coded flips), so gate G4 runs with the study's own expectations.
"""
import csv
import hashlib
import importlib.util
import io
import json
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import score_v1_30 as S  # noqa: E402

FRAMES = {"v0.19": ["q1_audiophile", "q2_enthusiast", "q3_reference", "q4_famous", "q5_popular", "q6_iconic"],
          "v0.20": ["q1", "q2", "q3", "q4", "q5", "q6"], "v0.21": ["q1", "q2", "q3", "q4", "q5", "q6"],
          "v0.22": ["q1", "q2", "q3", "q4", "q5", "q6"], "v0.23": ["CC-1", "CC-2", "CC-3", "EA-1", "EA-2", "EA-3"]}
PROBE = {s: {f: ("phase_b__" + f if s == "v0.19" else f) for f in fr} for s, fr in FRAMES.items()}
PLANT_T13 = {"t1": [("v0.20", "Paula's Choice", "gpt-4o", "q3")], "t2": [],
             "t3": [("v0.20", "Paula's Choice", "gpt-4o-mini", "q6"), ("v0.21", "L'Oréal Paris", "gpt-4o", "q1")]}
CURLY = {"Paula's Choice": "Paula’s Choice", "L'Oréal Paris": "L’Oréal Paris"}


def load_mod(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def reg_names(mod, path, kind):
    reg = mod.load_registry(path) if kind == "json" else mod.load_prereg_module(path)
    return [((b.get("name") if isinstance(b, dict) else b), ck) for ck, cv in reg["cells"].items()
            for b in (cv.get("brands", []) if isinstance(cv, dict) else cv)]


def wcsv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def make(root, repo, seed=130777):
    """Write the synthetic files under root/data; return (overrides, expectations)."""
    rng = np.random.default_rng(seed)
    src0 = S.Source(repo)
    code = root / "code"
    code.mkdir(parents=True, exist_ok=True)
    mods, names, cells_of = {}, {}, {}
    for s, mlab, rlab, kind in (("v0.20", "matcher_score_v20", "registry_v0_20", "json"),
                                ("v0.21", "matcher_score_v21", "registry_v0_21", "json"),
                                ("v0.22", "matcher_score_v22", "registry_v0_22", "module")):
        mp, rp = code / f"{mlab}.py", code / Path(src0.path_of(rlab)).name
        mp.write_bytes(src0.read(mlab))
        rp.write_bytes(src0.read(rlab))
        mods[s] = load_mod(mp, mlab)
        nm = reg_names(mods[s], rp, kind)
        names[s] = sorted(n for n, _ in nm)
        cells_of[s] = dict(nm)
    names["v0.19"] = sorted(["Denon"] + [f"Synth Audio {i:02d}" for i in range(1, 16)])
    names["v0.23"] = [f"S{i:02d}" for i in range(1, 25)]
    units = [(s, b) for s in S.SUBS for b in names[s]]
    base = {u: float(rng.choice([0.0, 0.0, 0.05, 0.15, 0.3, 0.5, 0.7, 0.9, 1.0])) for u in units}
    for u in (("v0.20", "Paula's Choice"), ("v0.21", "L'Oréal Paris")):
        base[u] = 0.45
    D = root / "data"
    ov = {}

    def put(label, path):
        ov[label] = str(path)

    def p_named(u, w):
        b = base[u]
        if b in (0.0, 1.0) and u[1] not in CURLY:
            return b
        return float(np.clip(b + rng.normal(0, 0.12), 0.02, 0.98))

    # ---- t1-t3 raw files (formats of the locked v0.41 loading path)
    truth = {}
    for w, bdir, v23dir in (("t1", "osf", "osf/v23/data"), ("t2", "osf/v34/data", "osf/v34/data/v23"),
                            ("t3", "osf/v41/data", "osf/v41/data/v23")):
        pw = {u: p_named(u, w) for u in units}
        k = {u: [0] * 6 for u in units}
        rec = {u: [int(rng.uniform() < 0.85) for _ in S.L6] for u in units}
        # v0.19: parsed results + responses
        rows, lines = [], []
        for m in S.L6:
            for f in FRAMES["v0.19"]:
                lines.append(json.dumps({"frame": f, "panel_model": m, "phase": "B", "query_id": f, "response": f"synthetic {m} {f}",
                                         "latency_ms": 1, "tokens_in": 1, "tokens_out": 1}))
                for b in names["v0.19"]:
                    hit = int(rng.uniform() < pw[("v0.19", b)])
                    k[("v0.19", b)][S.L6.index(m)] += hit
                    rows.append([b, m, f, hit, ""])
        wcsv(D / bdir / "v19/phase_b_results.csv", ["brand", "panel_model", "frame", "mentioned", "rank"], rows)
        (D / bdir / "v19/phase_b_responses.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
        wcsv(D / bdir / "v19/phase_a_results.csv", ["brand", "panel_model", "recognition_yes"],
             [[b, m, rec[("v0.19", b)][i]] for b in names["v0.19"] for i, m in enumerate(S.L6)])
        for lab, sub in (("phase_b_results", "v19/phase_b_results.csv"), ("phase_b_responses", "v19/phase_b_responses.jsonl"),
                         ("phase_a_results", "v19/phase_a_results.csv")):
            put(f"{w}_v19_{lab}", D / bdir / sub)
        # v0.20-v0.22: raw answer text, coded by the real matcher
        plant = {(s, b, m, f) for s, b, m, f in PLANT_T13[w]}
        for s in ("v0.20", "v0.21", "v0.22"):
            rows = []
            for m in S.L6:
                for f in FRAMES[s]:
                    inc = [b for b in names[s] if rng.uniform() < pw[(s, b)]]
                    for (ps, pb, pm, pf) in plant:
                        if (ps, pm, pf) == (s, m, f) and pb not in inc:
                            inc.append(pb)
                    shown = [CURLY[b] if (s, b, m, f) in plant else b for b in inc]
                    text = "Here are some options: " + "; ".join(shown) + "." if shown else "No specific brands."
                    for b in names[s]:
                        if mods[s].detect_mention(text, b):
                            k[(s, b)][S.L6.index(m)] += 1
                    rows.append([m, f, "category", f"question {f}", text, "2026-01-01T00:00:00Z", "1.0"])
            wcsv(D / bdir / S.SUBDIR[s] / "phase_b_results.csv",
                 ["model", "frame_id", "channel", "frame_text", "response_text", "timestamp", "latency_s"], rows)
            wcsv(D / bdir / S.SUBDIR[s] / "phase_a_results.csv", ["brand", "model", "recognized"],
                 [[b, m, "yes" if rec[(s, b)][i] else "no"] for b in names[s] for i, m in enumerate(S.L6)])
            put(f"{w}_v{s[-2:]}_phase_b_results", D / bdir / S.SUBDIR[s] / "phase_b_results.csv")
            put(f"{w}_v{s[-2:]}_phase_a_results", D / bdir / S.SUBDIR[s] / "phase_a_results.csv")
        # v0.23: scored json (brand ids), raw json, phase A scored
        scored, raw = [], []
        for m in S.L6:
            for f in FRAMES["v0.23"]:
                bm = {}
                for b in names["v0.23"]:
                    hit = bool(rng.uniform() < pw[("v0.23", b)])
                    bm[b] = hit
                    k[("v0.23", b)][S.L6.index(m)] += int(hit)
                r0 = {"model_id": m, "probe_id": f, "response": f"synthetic {m} {f}", "status": "ok", "error": None}
                raw.append(dict(r0))
                scored.append(dict(r0, brand_mentions=bm))
        pa = [{"brand_id": b, "model_id": m, "r_level": "R2" if rec[("v0.23", b)][i] else "R0"}
              for b in names["v0.23"] for i, m in enumerate(S.L6)]
        for nm_, obj in (("v23_phase_b_scored.json", scored), ("v23_phase_b_raw.json", raw), ("v23_phase_a_scored.json", pa)):
            p = D / v23dir / nm_
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(obj), encoding="utf-8")
        put(f"{w}_v23_phase_b_scored", D / v23dir / "v23_phase_b_scored.json")
        put(f"{w}_v23_phase_b_raw", D / v23dir / "v23_phase_b_raw.json")
        put(f"{w}_v23_phase_a_scored", D / v23dir / "v23_phase_a_scored.json")
        truth[w] = (k, rec)
    # three-wave table (published coding = what the locked path computes)
    rows = []
    for s, b in units:
        for w in ("t1", "t2", "t3"):
            kk, rr = truth[w][0][(s, b)], truth[w][1][(s, b)]
            rows.append([s, b, cells_of.get(s, {}).get(b, ""), w, json.dumps(kk), repr(sum(kk) / 36), sum(rr)])
    wcsv(D / "v41_three_wave_table.csv", ["substrate", "brand", "cell", "wave", "k_per_model", "pi_hat", "C_P"], rows)
    put("t1_t3_three_wave_table", D / "v41_three_wave_table.csv")
    t3row = {(r[0], r[1]): r for r in rows if r[3] == "t3"}
    # ---- t4 and t5 coded files (N3), both codings, and the S-Q flips
    n_flips = {"t4": 46, "t5": 56}
    pis = {}
    for w in ("t4", "t5"):
        pw = {u: p_named(u, w) for u in units}
        pub = {s: [] for s in S.SUBS}
        cid = 0
        for s in S.SUBS:
            for m in S.N3:
                for cond in ("S0", "S1"):
                    for run in (1, 2, 3):
                        for f in FRAMES[s]:
                            cid += 1
                            for b in names[s]:
                                pub[s].append([f"{w}-{cid:05d}", s, b, m, cond, run, PROBE[s][f], f,
                                               int(rng.uniform() < pw[(s, b)])])
        sq = {s: [list(r) for r in rs] for s, rs in pub.items()}
        cand = [(s, i) for s in ("v0.20", "v0.21") for i, r in enumerate(sq[s])
                if r[2] in CURLY and r[8] == 0]
        pick = rng.choice(len(cand), size=n_flips[w], replace=False)
        flips = []
        for j in sorted(pick):
            s, i = cand[j]
            sq[s][i][8] = 1
            r = sq[s][i]
            flips.append({"substrate": s, "brand": r[2], "call_id": r[0], "condition": r[4], "frame_id": r[7],
                          "model": r[3], "phase": "B", "primary": 0, "SQ": 1, "run": r[5]})
        hdr = ["call_id", "substrate", "brand", "model", "condition", "run", "probe_id", "frame_id", "mentioned"]
        for cod, data in (("published", pub), ("SQ", sq)):
            for s in S.SUBS:
                p = D / f"{w}_coded_{cod}" / f"{S.SUBDIR[s]}_phase_b.csv"
                wcsv(p, hdr, data[s] if (cod == "SQ" and s in ("v0.20", "v0.21")) else pub[s])
                put(f"{w}_coded_{cod}_v{s[-2:]}", p)
        fp = D / f"flips_{w}_SQ.json"
        fp.write_text(json.dumps({"n_cells_differ": len(flips), "cells": flips}), encoding="utf-8")
        put(f"{w}_flips_SQ", fp)
        pa = {s: [[f"{w}A-{i}", s, b, b, m, "S0", 1, "A1", "yes", int(rng.uniform() < 0.85)]
                  for i, (b, m) in enumerate((b, m) for b in names[s] for m in S.N3)] for s in S.SUBS}
        for s in S.SUBS:
            p = D / f"{w}_phase_a" / f"{S.SUBDIR[s]}_phase_a.csv"
            wcsv(p, ["call_id", "substrate", "brand", "brand_id", "model", "condition", "run", "probe_id", "label",
                     "recognized"], pa[s])
            put(f"{w}_phase_a_coded_v{s[-2:]}", p)
        for cod, data in (("PUB", pub), ("SQ", sq)):
            kk = {}
            for s in S.SUBS:
                for r in data[s]:
                    kk.setdefault((s, r[2], r[3], r[4]), 0)
                    kk[(s, r[2], r[3], r[4])] += r[8]
            pis[(w, cod)] = kk
    for label, cod in (("t4_brand_table_published", "PUB"), ("t4_brand_table_corrected", "SQ")):
        hdr = ["substrate", "brand", "t3_k_per_model", "t3_pi_hat"] + \
              [f"pi_{m}_{c}" for m in S.N3 for c in ("S0", "S1")] + ["pi_N3_S0", "pi_N3_S1"]
        rows = []
        for s, b in units:
            kk = pis[("t4", cod)]
            row = [s, b, t3row[(s, b)][4], t3row[(s, b)][5]]
            row += [repr(kk[(s, b, m, c)] / 18) for m in S.N3 for c in ("S0", "S1")]
            row += [repr(sum(kk[(s, b, m, c)] for m in S.N3) / 54) for c in ("S0", "S1")]
            rows.append(row)
        wcsv(D / f"{label}.csv", hdr, rows)
        put(label, D / f"{label}.csv")
    for label, cod in (("t5_unit_table_published", "PUB"), ("t5_unit_table_SQ", "SQ")):
        hdr = ["substrate", "brand", "pi_t4_S0", "pi_t4_S1", "pi_t5_S0", "pi_t5_S1"]
        rows = [[s, b] + [repr(sum(pis[(w, cod)][(s, b, m, c)] for m in S.N3) / 54) for w in ("t4", "t5")
                          for c in ("S0", "S1")] for s, b in units]
        wcsv(D / f"{label}.csv", hdr, rows)
        put(label, D / f"{label}.csv")
    # ---- V32 (v0.22 names, six slots per arm)
    ver = {b: {"cell": cells_of["v0.22"][b]} for b in names["v0.22"]}
    for arm in "AB":
        rows, pa = [], []
        cnt = {b: [0] * 6 for b in names["v0.22"]}
        for j, sl in enumerate(S.V32_SLOTS):
            for f in FRAMES["v0.22"]:
                inc = [b for b in names["v0.22"] if rng.uniform() < base[("v0.22", b)]]
                text = "Options: " + "; ".join(inc) + "." if inc else "None."
                for b in names["v0.22"]:
                    cnt[b][j] += int(mods["v0.22"].detect_mention(text, b))
                rows.append([arm, "category", f, f"question {f}", 1, f"model-{sl}", "", text, sl, "2026-06-05T18:50:00Z"])
            for b in names["v0.22"]:
                pa.append([arm, b, 1, cells_of["v0.22"][b], 1, f"model-{sl}", "p", "yes" if rng.uniform() < 0.9 else "no",
                           "", "synthetic", sl, "2026-06-05T18:50:00Z"])
        for b in names["v0.22"]:
            ver[b][f"counts_{arm}"] = cnt[b]
        wcsv(D / f"v32_phase_b_{arm}.csv", ["arm", "channel", "frame_id", "frame_text", "latency_ms", "model_id",
                                            "resolved_version", "response_text", "slot", "timestamp"], rows)
        wcsv(D / f"v32_phase_a_{arm}.csv", ["arm", "brand", "cascade_order", "cell", "latency_ms", "model_id",
                                            "probe_text", "recognized", "resolved_version", "response_text", "slot",
                                            "timestamp"], pa)
        put(f"v032_phase_b_{arm}", D / f"v32_phase_b_{arm}.csv")
        put(f"v032_phase_a_{arm}", D / f"v32_phase_a_{arm}.csv")
    (D / "v32_verdicts.json").write_text(json.dumps({"per_brand_cpc": ver}), encoding="utf-8")
    put("v032_verdicts_gate_G8_only", D / "v32_verdicts.json")
    t4_v23 = [r for r in csv.DictReader(open(ov["t4_phase_a_coded_v23"], newline="", encoding="utf-8"))]
    j1 = {"runs": [], "judge": "synthetic", "verdict": {"pass": True},
          "t4_codes": {r["call_id"]: ("R2" if rng.uniform() < 0.8 else "R0") for r in t4_v23}}
    (D / "judge_parity_J1.json").write_text(json.dumps(j1), encoding="utf-8")
    put("t5_judge_J1_record", D / "judge_parity_J1.json")
    ms = {m: {"flag_search_rarely_used": i == 2, "s1_answered_calls": 90, "share": 0.5, "with_search": 45}
          for i, m in enumerate(S.N3)}
    (D / "v42_mc.json").write_text(json.dumps({"manipulation_checks": {"MC_Search": ms}}))
    (D / "v45_mc.json").write_text(json.dumps({"manipulation_checks_t5": {"MC_Search": ms}}))
    put("t4_verdicts_mc_only", D / "v42_mc.json")
    put("t5_verdicts_mc_only", D / "v45_mc.json")
    manifest = {lab: hashlib.sha256(Path(p).read_bytes()).hexdigest() for lab, p in ov.items()}
    (root / "synthetic_manifest.json").write_text(json.dumps(manifest, indent=1))
    return ov, manifest


def dry_run(root, repo, n_draws=S.N_DRAWS):
    """The whole path on the synthetic world: build, G0-G8, Note A, Note B, every sensitivity; timed."""
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    t = {"start": time.time()}
    ov, manifest = make(root, repo)
    t["generate"] = time.time()
    src = S.Source(repo, overrides=ov)
    work = root / "work"
    world = S.build_world(src, work)
    t["build"] = time.time()
    g0 = src.g0()
    syn_ok = all(hashlib.sha256(Path(p).read_bytes()).hexdigest() == manifest[lab] for lab, p in ov.items())
    g0.update(synthetic_files_checked=len(ov), passed=g0["passed"] and syn_ok)
    gates = {"G0": g0, "G1": S.gate_g1(world), "G2": S.gate_g2(world), "G3": S.gate_g3(world),
             "G4": S.gate_g4(world), "G4_structure": S.gate_g4_structure(src), "G5": S.gate_g5(world),
             "G6": S.gate_g6(world), "G7": S.gate_g7(), "G8": S.gate_g8(world, work)}
    t["gates"] = time.time()
    failed = [k for k, v in gates.items() if not v["passed"]]
    results = S.score_all(world, n_draws, with_v32=gates["G8"]["passed"]) if not failed else {}
    t["score"] = time.time()
    written = S.write_outputs(results, world, root / "outputs", gates) if results else []
    t["write"] = time.time()
    gv_work = root / "work_gv"
    gv_work.mkdir()
    gv = S.gates_values(src, gv_work)                          # the blind gate-only pass, on synthetic files
    gv["work_folder_removed"] = S.remove_work(gv_work)
    t["gates_values"] = time.time()
    rep = {"n_draws": n_draws, "gates_values_mode": gv, "gates": {k: {kk: vv for kk, vv in v.items() if kk != "_detail_counts_only"}
                                         for k, v in gates.items()},
           "failed_gates": failed, "outputs": [str(p.relative_to(root)) for p in written],
           "seconds": {"generate": round(t["generate"] - t["start"], 1), "build": round(t["build"] - t["generate"], 1),
                       "gates": round(t["gates"] - t["build"], 1), "score_all": round(t["score"] - t["gates"], 1),
                       "write": round(t["write"] - t["score"], 1), "total": round(t["write"] - t["start"], 1),
                       "gates_values_mode": round(t["gates_values"] - t["write"], 1)},
           "units": len(world["units"]), "contexts": list(results)}
    (root / "dry_run_v1_30.json").write_text(json.dumps(S.jsonable(rep), indent=1))
    print(json.dumps(S.jsonable(rep["seconds"])), "failed gates:", failed or "none")
    gv_bad = ([gv["stopped"]] if gv["stopped"] else []) + [k for k, v in gv["gates"].items() if not v["passed"]] \
        + ([] if gv["work_folder_removed"] else ["work folder"])
    return 0 if not failed and not gv_bad else 2


if __name__ == "__main__":
    sys.exit(dry_run(Path(sys.argv[1]), Path(sys.argv[2] if len(sys.argv) > 2 else "/Users/pablou/aias"),
                     int(sys.argv[3]) if len(sys.argv) > 3 else S.N_DRAWS))
