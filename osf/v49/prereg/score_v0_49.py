#!/usr/bin/env python3
"""v0.49 scorer (PRE_REGISTRATION sections 6 to 10). DRAFT r6 KIT: tested and dry-run on synthetic data only.

`--run` refuses unless the lock tag v0.49-prereg* is on origin, the anchor record exists and neither
outputs/SCORED_ONCE_v0_49.json nor outputs/v049_verdicts.json exists; it writes SCORED_ONCE (commit, start time, SHA-256 of the
raw, BRAND and PA input files) before any statistic (section 9.2); it first checks that the PA inputs match the hashes in the
window file (r6, section 3.4). A crash after that is a DEVIATIONS entry, never a silent re-run.
`--synthetic-dry-run DIR` runs the same code on synthetic inputs with the guards off and writes to DIR (no real data is read
except, optionally, v0.40's recorded answers for parity gate D-P1).

Statistics: v49_rules (discriminant family), v49_persona (persona family), v49_coding (v0.40's coder). Seeds: 490020 bootstrap,
490030 S-v028 BCa, 490035 H49_Joint, 490040 to 490044 persona and tier tests. PA is built here and nowhere else (build_pa_v0_49).
"""
import argparse
import csv
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True

import v49_coding as C  # noqa: E402
import v49_persona as P  # noqa: E402
import v49_rules as R  # noqa: E402
import v49_xlsx as X  # noqa: E402

MODELS = ["claude-fable-5-2", "gpt-6.2-astra", "gemini-4-carbon"]
COND = P.COND
SEED_BOOT, DRAWS, B = 490020, 10000, 10000
R_PRESET = 0.85
R_SENS = (0.95, 0.75)
R_CODE = {"fam": 0.96, "rec": 0.54}               # frozen/r_ma2_source_v0_49.json (release-code split-half, after Spearman-Brown)
R_FAM = min(R_PRESET, R_CODE["fam"])               # r6 rule (section 3.5): primary r_MA2 is the smaller of the pre-set 0.85 and the
R_REC = min(R_PRESET, R_CODE["rec"])               # release-code figure: familiarity 0.85, recognition 0.54 (fails G3: UNDETERMINED)
R_PA_SENS = (0.9, 0.8)
LEADERS = {"airline": ["AA", "DL", "UA"], "bank": ["1039502", "1073757", "1120754", "1951350"]}
T2_EXTRA = ["WN"]                                  # sensitivity S1: top four by share adds Southwest
T3_DROP = ["2162966", "1026632", "4795461"]        # S2: banks without Morgan Stanley, Schwab, UBS (D4)
COI_DROP_1 = ["1238565"]                            # S-COI: TD Bank
COI_DROP_2 = ["1238565", "1039502", "1275216"]      # TD Bank, Chase, American Express
COI_DROP_3 = ["AA", "DL"]                           # S-COI airline side: American (device and wallet deals), Delta (Iris agency tie)
BRAND_SHA256 = "1a440ceeb74920f776e54d0c053d9e5c5f1149b6d9d3f66568cd312bb39a7ce5"
V40_RAW_SHA256 = "c43535e3d9f67e2686ea5d3b41f25e7bdc7bc4f980a350d51d06137c4f2d947f"
V40_MENTIONS_SHA256 = "0a83b397fa00401cef70570a35e3c443e318e52213752a261f79ac5de14dfffe"
FLOOR_ERR = "persona floors are not set (persona_floors_v0_49.json missing)"


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def f(x):
    """JSON-safe float."""
    if x is None:
        return None
    x = float(x)
    return None if np.isnan(x) else round(x, 6)


# ------------------------------------------------------------------------------------------------ coding
def code_records(raw, coder, rule="r1"):
    """One dict per usable answer: model, cond, probe_id, category, run, units (first-mention order)."""
    import length_check_v0_49 as LC
    A, SR = LC.load_vendor()
    named_fn = SR.v40_named_fn()
    out, missing = [], 0
    for r in raw:
        if r.get("status") != "ok" or not (r.get("text") or "").strip():
            missing += 1
            continue
        a = SR.assess(LC.to_v40_shape(r), named_fn)
        if a is not None and a["cut_before_brand"]:
            missing += 1
            continue
        out.append({"model": r["model"], "cond": r["cond"], "probe_id": r["probe_id"], "category": r["category"],
                    "run": int(r["run"]), "units": coder.units_named(r["text"], r["category"], rule)})
    return out, missing


def g1_discriminant(answers, n_planned_p0=480, per_model_planned=160):
    """G1, discriminant family (r6, B2): at least 98% of the 480 planned P0 calls answered and every model at least 90% of its
    160 P0 calls. The denominators are planned calls, not records present. Returns (ok, detail)."""
    p0 = np.array([sum(1 for a in answers if a["cond"] == "P0" and a["model"] == m) for m in MODELS], float)
    ok = bool(p0.sum() / n_planned_p0 >= 0.98 and (p0 / per_model_planned >= 0.90).all())
    return ok, {"p0_answers_by_model": {m: int(k) for m, k in zip(MODELS, p0)}, "p0_share_of_planned": f(p0.sum() / n_planned_p0)}


def presence_tables(answers, coder, generic_only=False):
    """P_m(b) [35, 3] and R_m(b) [35, 3] from the P0 answers of the unit's own category."""
    uid = coder.unit_ids
    ix = {u: i for i, u in enumerate(uid)}
    cnt = np.zeros((len(uid), 3))
    tot = np.zeros((len(uid), 3))
    rsum = np.zeros((len(uid), 3))
    for a in answers:
        if a["cond"] != "P0":
            continue
        if generic_only and a["probe_id"][1] != "G":
            continue
        m = MODELS.index(a["model"])
        named = {u: k for k, u in enumerate(a["units"], start=1)}
        for u in uid:
            if coder.unit_category[u] != a["category"]:
                continue
            tot[ix[u], m] += 1
            if u in named:
                cnt[ix[u], m] += 1
                rsum[ix[u], m] += named[u]
    with np.errstate(invalid="ignore", divide="ignore"):
        pm = np.where(tot > 0, cnt / np.where(tot > 0, tot, 1), np.nan)
        rm = np.where(cnt > 0, rsum / np.where(cnt > 0, cnt, 1), np.nan)
    return pm, rm, tot


def persona_arrays(answers, coder):
    """Per category: named, rank [U, 3, 6, 5, 6] and the number of usable answers per (model, cond)."""
    out, comp = {}, np.zeros((3, 6))
    for cat in ("airline", "bank"):
        ids = [u for u in coder.unit_ids if coder.unit_category[u] == cat]
        out[cat] = (ids, np.zeros((len(ids), 3, 6, 5, 6), bool), np.full((len(ids), 3, 6, 5, 6), np.nan))
    for a in answers:
        if a["probe_id"][1] != "G":
            continue
        m, c = MODELS.index(a["model"]), COND.index(a["cond"])
        j, r = int(a["probe_id"][2]) - 1, a["run"] - 1
        comp[m, c] += 1
        ids, nm, rk = out[a["category"]]
        for k, u in enumerate(a["units"], start=1):
            if u in ids:
                nm[ids.index(u), m, j, r, c] = True
                rk[ids.index(u), m, j, r, c] = k
    return out, comp / 60.0                       # 6 probes x 5 runs x 2 categories = 60 answers per (model, cond)


# ------------------------------------------------------------------------------------------------ inputs
def load_join(path):
    from build_ma2_join_v0_49 import read_join
    return read_join(path)


def read_ma2_values(brand_xlsx, join_rows):
    """Familiarity (2020, 2024) and d' by (row, column) for the matched units; blanks and non-numbers are None."""
    if sha256_file(brand_xlsx) != BRAND_SHA256:
        raise SystemExit("REFUSED: BRAND file does not match its pinned SHA-256")
    rows = {int(r["brand_row"]) for r in join_rows if r["status"] == "matched"}
    cells = X.read_cells(brand_xlsx, rows=rows)
    out = {}
    for r in join_rows:
        if r["status"] != "matched":
            continue
        row = int(r["brand_row"])

        def num(col):
            v = cells.get((row, col))
            return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None
        out[r["unit_id"]] = {"fam": num(r["fam_col"]), "fam24": num(r["fam24_col"]), "dprime": num(r["dprime_col"])}
    return out


def parity_dp1(coder, v40_raw_path, v40_mentions_path):
    """D-P1: the coder, run on v0.40's recorded answers, reproduces v0.40's coded mention table exactly (every mention of every
    kind: call_id, entity, kind, alias, start, ambiguous, gone_flag, successor_near)."""
    if sha256_file(v40_raw_path) != V40_RAW_SHA256:
        return {"status": "FAIL", "reason": "v0.40 raw file SHA-256 differs"}
    if sha256_file(v40_mentions_path) != V40_MENTIONS_SHA256:
        return {"status": "FAIL", "reason": "v0.40 mention table SHA-256 differs"}
    recs = [json.loads(l) for l in Path(v40_raw_path).read_text(encoding="utf-8").splitlines() if l.strip()]
    want = {}
    with open(v40_mentions_path, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            want.setdefault(r["call_id"], []).append((r["entity"], r["kind"], r["alias"], int(r["start"]), r["ambiguous"] == "True",
                                                      r["gone_flag"] == "True", r["successor_near"] == "True"))
    n_ans = n_men = bad = 0
    for r in recs:
        if r.get("status") != "ok" or not (r.get("text") or "").strip():
            continue
        got = [(m["entity"], m["kind"], m["alias"], m["start"], m["ambiguous"], m["gone_flag"], m["successor_near"])
               for m in coder.mentions(r["text"])]
        n_ans += 1
        n_men += len(got)
        if got != want.get(r["call_id"], []):
            bad += 1
    extra = set(want) - {r["call_id"] for r in recs}
    ok = bad == 0 and not extra and n_men == sum(len(v) for v in want.values())
    return {"status": "PASS" if ok else "FAIL", "answers_checked": n_ans, "mentions_reproduced": n_men,
            "answers_differing": bad, "mention_rows_in_table": sum(len(v) for v in want.values())}


def parity_dp2(raw, rows):
    """D-P2: every prompt sent equals probes_v0_49.jsonl (P0 prompts equal v0.40's byte for byte, verified when the file is built)."""
    want = {r["prompt_id"]: r for r in rows}
    bad = [r["call_id"] for r in raw if r.get("prompt_id") not in want or r.get("prompt") != want[r["prompt_id"]]["prompt"]
           or r.get("prompt_sha256") != want[r["prompt_id"]]["prompt_sha256"]]
    return {"status": "PASS" if not bad else "FAIL", "calls_checked": len(raw), "calls_differing": len(bad)}


# ------------------------------------------------------------------------------------------------ discriminant family
def with_r(boot, r_x):
    d = dict(boot)
    d["rho_star"] = R.rho_star(boot["rho_w"], boot["alpha"], r_x)
    return d


def disc_test(name, pm, x, cat, r_x, rng, B=B, extra_r=()):
    """One discriminant test: verdict, point values, AG, and the same test at other reliabilities."""
    boot = R.bootstrap(pm, x, cat, r_x, B, rng)
    v, d = R.verdict_disc(pm, x, cat, r_x, boot)
    out = {"test": name, "n": int(len(x)), "r_x": r_x, "verdict": v, "detail": {k: f(val) for k, val in d.items()},
           "alpha_P": f(R.cronbach_alpha(pm, cat)), "unusable_resamples": int(np.isnan(boot["rho_star"]).sum())}
    out["at_other_r"] = {}
    for r2 in extra_r:
        v2, d2 = R.verdict_disc(pm, x, cat, r2, with_r(boot, r2))
        pt = float(R.rho_star(R.rho_w(R.presence(pm), x, cat), R.cronbach_alpha(pm, cat), r2))
        out["at_other_r"][str(r2)] = {"verdict": v2, "rho_star": f(d2.get("rho_star")), "lo": f(d2.get("lo")), "hi": f(d2.get("hi")),
                                      "rho_star_point": f(pt)}
    out["boot"] = boot
    return out


def strip(d):
    d = dict(d)
    d.pop("boot", None)
    return d


def family(v1, v2):
    if "FALSIFIED" in (v1, v2):
        return "FALSIFIED"
    if "UNDETERMINED" in (v1, v2):
        return "UNDETERMINED"
    return "CONFIRMED" if (v1, v2) == ("CONFIRMED", "CONFIRMED") else "MARGINAL"


def loco(pm, x, cat):
    """S5: rho_w with each category left out, descriptive."""
    out = {}
    for c in np.unique(cat):
        k = cat != c
        out[str(c)] = f(R.rho_w(R.presence(pm)[k], x[k], cat[k])) if k.sum() >= 3 else None
    return out


# ------------------------------------------------------------------------------------------------ the scoring run
def score(cfg, floors=None):
    """cfg: dict of paths (raw, brand_xlsx, join, ontime_dir, window, sod_main, county, probes, v40_raw, v40_mentions, out_dir)."""
    floors = floors or P.FLOORS
    if floors is None:
        raise SystemExit("REFUSED: " + FLOOR_ERR)
    import build_pa_v0_49 as BPA
    import build_probes_v0_49 as BPR
    coder = C.get_coder()
    out_dir = Path(cfg["out_dir"])
    out_dir.mkdir(parents=True, exist_ok=True)
    raw = [json.loads(l) for l in Path(cfg["raw"]).read_text(encoding="utf-8").splitlines() if l.strip()]
    prompts = BPR.load_rows(cfg["probes"]) if hasattr(BPR, "load_rows") else None
    res = {"kind": "v0_49_verdicts", "started_utc": datetime.now(timezone.utc).isoformat(), "floors": floors}

    # parity gates
    gates = {"D-P0": {"status": "PASS", "pins": len(C.CODER_PINS)}}
    C.verify_coder_pins()
    gates["D-P1"] = parity_dp1(coder, cfg["v40_raw"], cfg["v40_mentions"]) if cfg.get("v40_raw") else {"status": "NOT RUN", "reason": "v0.40 inputs not given"}
    gates["D-P2"] = parity_dp2(raw, prompts)
    res["parity_gates"] = gates
    if any(g["status"] == "FAIL" for g in gates.values()):
        res["stopped"] = "parity gate failed; no statistic computed"
        (out_dir / "v049_verdicts.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
        return res

    answers, n_missing = code_records(raw, coder, "r1")
    answers_v40, _ = code_records(raw, coder, "v40")
    uid = coder.unit_ids
    cat = np.array([0 if coder.unit_category[u] == "airline" else 1 for u in uid])
    share = np.array([coder.unit_of[u]["share"] for u in uid])
    pm, rm, tot = presence_tables(answers, coder)
    n_planned = len(MODELS) * 5 * 92                  # 1,380 planned calls (r6, B2): the denominator is the plan, not the records present
    res["data"] = {"calls": len(raw), "planned_calls": n_planned, "usable_answers": len(answers), "unusable_or_missing": n_missing,
                   "mc_complete": f(len(answers) / n_planned)}
    arr, comp = persona_arrays(answers, coder)
    res["completeness_by_model_condition"] = {f"{MODELS[m]}|{COND[c]}": f(comp[m, c]) for m in range(3) for c in range(6)}

    # gates
    g1, g1_detail = g1_discriminant(answers)
    persona_g1 = bool((comp >= 0.90).all())            # every model at least 90% of its 60 planned answers in each of the six conditions
    g2 = bool(np.isfinite(pm).all())
    join = load_join(cfg["join"])
    ma2 = read_ma2_values(cfg["brand_xlsx"], join)
    both = [u for u in uid if u in ma2 and ma2[u]["fam"] is not None and ma2[u]["dprime"] is not None]
    pa_rows = BPA.build(coder, cfg["ontime_dir"], cfg["window"], cfg["sod_main"], cfg["county"], cfg.get("registry_offices"))
    pa = {r["unit_id"]: r for r in pa_rows}
    g5 = len(pa) == 35
    res["gates"] = {"G1": g1, "G1_discriminant": g1, "G1_persona": persona_g1, "G1_detail": g1_detail, "G2": g2,
                    "G3_units_with_both_values": len(both), "G3_fam_r_MA2": R_FAM, "G3_rec_r_MA2": R_REC,
                    "G3_fam": bool(len(both) >= 20 and R_FAM >= R.R_X_FLOOR), "G3_rec": bool(len(both) >= 20 and R_REC >= R.R_X_FLOOR),
                    "G5": g5, "G3_note": "needs >= 20 units and r_MA2 >= 0.70, per test"}
    ix = {u: i for i, u in enumerate(uid)}

    rng = np.random.default_rng(SEED_BOOT)
    tests, boots = {}, {}
    # RQ1 familiarity and recognition on the covered units (both values)
    cov = np.array([ix[u] for u in both], dtype=int)
    g3 = len(both) >= 20 and R_FAM >= R.R_X_FLOOR
    if g1 and g2 and len(both) >= 20 and len(cov) > 3:
        pmc, catc = pm[cov], cat[cov]
        # r6 (section 3.5): familiarity at r_MA2 = 0.85 with 0.95, 0.75 and the code figure 0.96 as sensitivities; recognition at
        # r_MA2 = 0.54 (the code figure), which fails G3, so H49_Disc_Rec is UNDETERMINED by design; its numbers at 0.85 and 0.75
        # are printed without a verdict word.
        for nm, key, rr, ex in (("H49_Disc_Fam", "fam", R_FAM, R_SENS + (R_CODE["fam"],)),
                                ("H49_Disc_Rec", "dprime", R_REC, (R_PRESET, R_SENS[1]))):
            x = np.array([ma2[uid[i]][key] for i in cov], float)
            t = disc_test(nm, pmc, x, catc, rr, np.random.default_rng(SEED_BOOT), extra_r=ex)
            if rr < R.R_X_FLOOR:
                t["reason"] = f"G3: r_MA2 {rr} < {R.R_X_FLOOR} (fixed before any data, section 3.5)"
                t["rho_w_point"] = f(R.rho_w(R.presence(pmc), x, catc))
                for v in t["at_other_r"].values():
                    v["verdict"] = None                      # a printed number, not a verdict
            v028 = R.reading_v028(R.presence(pmc), x, catc, B, np.random.default_rng(R.SEED_V028))
            v029 = R.reading_v029(R.presence(pmc), x, catc, DRAWS, np.random.default_rng(R.SEED_V028 + 1))
            ag = R.agreement_gap(pmc, x, catc)
            t["AG"] = f(ag)
            t["S_v028"] = {k: (f(v) if isinstance(v, float) else v) for k, v in v028.items()}
            t["S_v029"] = {k: (f(v) if isinstance(v, float) else v) for k, v in v029.items()}
            t["S5_loco"] = loco(pmc, x, catc)
            tests[nm] = t
        # S-Fam24
        x24 = np.array([ma2[uid[i]]["fam24"] if ma2[uid[i]]["fam24"] is not None else np.nan for i in cov], float)
        if np.isfinite(x24).all():
            t = disc_test("S_Fam24", pmc, x24, catc, R_FAM, np.random.default_rng(SEED_BOOT))
            tests["S_Fam24"] = t
    else:
        for nm in ("H49_Disc_Fam", "H49_Disc_Rec"):
            tests[nm] = {"test": nm, "verdict": "UNDETERMINED",
                         "reason": f"gate failed: G1={g1} G2={g2} G3(n={len(both)}, r={R_FAM if nm == 'H49_Disc_Fam' else R_REC})"}
    # RQ2 PA, primary 28 units
    p28 = np.array([ix[u] for u in uid if pa[u]["primary28"] and not pa[u]["branchless"]], dtype=int)
    if g1 and g2 and g5:
        x = np.array([float(pa[uid[i]]["pa"]) for i in p28])
        t = disc_test("H49_Disc_PA", pm[p28], x, cat[p28], 1.0, np.random.default_rng(SEED_BOOT), extra_r=R_PA_SENS)
        t["AG"] = f(R.agreement_gap(pm[p28], x, cat[p28]))
        t["S_v028"] = {k: (f(v) if isinstance(v, float) else v) for k, v in R.reading_v028(R.presence(pm[p28]), x, cat[p28], B, np.random.default_rng(R.SEED_V028)).items()}
        t["S_v029"] = {k: (f(v) if isinstance(v, float) else v) for k, v in R.reading_v029(R.presence(pm[p28]), x, cat[p28], DRAWS, np.random.default_rng(R.SEED_V028 + 1)).items()}
        t["S5_loco"] = loco(pm[p28], x, cat[p28])
        tests["H49_Disc_PA"] = t
        allx = np.array([float(pa[u]["pa"]) for u in uid])
        tests["S_All35"] = disc_test("S_All35", pm, allx, cat, 1.0, np.random.default_rng(SEED_BOOT))
        sec = np.array([float(pa[u]["pa_secondary"]) for u in uid])
        tests["S8_PA_secondary"] = disc_test("S8_PA_secondary", pm[p28], sec[p28], cat[p28], 1.0, np.random.default_rng(SEED_BOOT))
        # S9: Presence from the six generic probes of each category only
        pm9, _, _ = presence_tables(answers, coder, generic_only=True)
        if np.isfinite(pm9).all():
            tests["S9_generic_only"] = disc_test("S9_generic_only", pm9[p28], x, cat[p28], 1.0, np.random.default_rng(SEED_BOOT))
        # S4: v0.40's exclusion of bare aliases
        pm4, _, _ = presence_tables(answers_v40, coder)
        if np.isfinite(pm4).all():
            tests["S4_v40_exclusion"] = disc_test("S4_v40_exclusion", pm4[p28], x, cat[p28], 1.0, np.random.default_rng(SEED_BOOT))
            if len(cov) > 3:
                xf = np.array([ma2[uid[i]]["fam"] for i in cov], float)
                tests["S4_v40_exclusion_Fam"] = disc_test("S4_v40_exclusion_Fam", pm4[cov], xf, cat[cov], R_FAM, np.random.default_rng(SEED_BOOT))
        # S-COI on PA and Fam
        for nm, drop in (("S_COI_noTD", COI_DROP_1), ("S_COI_noTD_Chase_AmEx", COI_DROP_2), ("S_COI_noAA_DL", COI_DROP_3)):
            keep = np.array([i for i in p28 if uid[i] not in drop], dtype=int)
            tests[nm + "_PA"] = disc_test(nm + "_PA", pm[keep], np.array([float(pa[uid[i]]["pa"]) for i in keep]), cat[keep], 1.0, np.random.default_rng(SEED_BOOT))
            keepf = np.array([i for i in cov if uid[i] not in drop], dtype=int)
            if len(keepf) > 3:
                xf = np.array([ma2[uid[i]]["fam"] for i in keepf], float)
                tests[nm + "_Fam"] = disc_test(nm + "_Fam", pm[keepf], xf, cat[keepf], R_FAM, np.random.default_rng(SEED_BOOT))
                # r6 (SF1): recognition without the flagged units, at the primary r_MA2 (fails G3: numbers at 0.85 printed, no verdict)
                xr = np.array([ma2[uid[i]]["dprime"] for i in keepf], float)
                tr_ = disc_test(nm + "_Rec", pm[keepf], xr, cat[keepf], R_REC, np.random.default_rng(SEED_BOOT), extra_r=(R_PRESET,))
                for v in tr_["at_other_r"].values():
                    v["verdict"] = None
                tests[nm + "_Rec"] = tr_
        keep3 = np.array([i for i in p28 if uid[i] not in T3_DROP], dtype=int)
        tests["S2_T3_PA"] = disc_test("S2_T3_PA", pm[keep3], np.array([float(pa[uid[i]]["pa"]) for i in keep3]), cat[keep3], 1.0, np.random.default_rng(SEED_BOOT))
        # r6 (SF2): the three T3 holders are branchless, so S2 on PA equals the primary reading; it bites on familiarity
        # (Morgan Stanley and Schwab are among the covered units) and on the tier tests (below).
        keep3f = np.array([i for i in cov if uid[i] not in T3_DROP], dtype=int)
        if len(keep3f) > 3:
            xf3 = np.array([ma2[uid[i]]["fam"] for i in keep3f], float)
            tests["S2_T3_Fam"] = disc_test("S2_T3_Fam", pm[keep3f], xf3, cat[keep3f], R_FAM, np.random.default_rng(SEED_BOOT))
    else:
        tests["H49_Disc_PA"] = {"test": "H49_Disc_PA", "verdict": "UNDETERMINED", "reason": f"gate failed: G1={g1} G2={g2} G5={g5}"}
    # S6: uncentred Spearman rho (pooled, no category centring), descriptive
    from scipy.stats import spearmanr
    s6 = {}
    if "H49_Disc_Fam" in tests and "AG" in tests["H49_Disc_Fam"]:
        s6["Fam"] = f(spearmanr(R.presence(pm[cov]), np.array([ma2[uid[i]]["fam"] for i in cov], float))[0])
        s6["Rec"] = f(spearmanr(R.presence(pm[cov]), np.array([ma2[uid[i]]["dprime"] for i in cov], float))[0])
    if "H49_Disc_PA" in tests and "AG" in tests["H49_Disc_PA"]:
        s6["PA"] = f(spearmanr(R.presence(pm[p28]), np.array([float(pa[uid[i]]["pa"]) for i in p28]))[0])
    for nm, t in tests.items():
        boots[nm] = t.pop("boot", None)
    res["discriminant"] = {k: strip(v) for k, v in tests.items()}
    res["S6_uncentred_spearman"] = s6
    vf, vp = tests["H49_Disc_Fam"]["verdict"], tests["H49_Disc_PA"]["verdict"]
    res["family_discriminant"] = {"H49_Disc_Fam": vf, "H49_Disc_PA": vp, "family": family(vf, vp)}

    # H49_Joint (descriptive): covered units that are not branchless
    jidx = np.array([i for i in cov if pa[uid[i]]["primary28"]], dtype=int) if g5 and len(cov) else np.array([], int)
    if len(jidx) >= 8:
        preds = [np.array([ma2[uid[i]]["fam"] for i in jidx], float), np.array([float(pa[uid[i]]["pa"]) for i in jidx]), share[jidx]]
        j = R.joint_r2_bootstrap(pm[jidx], preds, cat[jidx], B, np.random.default_rng(R.SEED_JOINT))
        res["H49_Joint"] = {k: f(v) if isinstance(v, float) else v for k, v in j.items()}
        res["H49_Joint"]["verdict"] = "none (descriptive)"
        # who carries the unexplained part: residual of Presence rank on the three predictors
        y = R.centred_ranks(R.presence(pm[jidx]), cat[jidx])
        X = np.column_stack([R.centred_ranks(p, cat[jidx]) for p in preds])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        resid = y - X @ beta
        order = np.argsort(-np.abs(resid))[:5]
        res["H49_Joint"]["largest_residuals"] = [{"unit": uid[jidx[k]], "brand": coder.unit_of[uid[jidx[k]]]["brand"], "residual_rank": f(resid[k])} for k in order]
    else:
        res["H49_Joint"] = {"verdict": "none (descriptive)", "note": "fewer than 8 units"}

    # persona family
    is_leader = np.array([uid[i] in LEADERS[coder.unit_category[uid[i]]] for i in range(len(uid))])
    # arrays are per category in registry order; units are concatenated airline then bank, which is the registry order
    order_ok = [u for u in uid if coder.unit_category[u] == "airline"] + [u for u in uid if coder.unit_category[u] == "bank"]
    assert order_ok == uid
    nm = [arr["airline"][1], arr["bank"][1]]
    rk = [arr["airline"][2], arr["bank"][2]]
    pers = {}
    for base in ("P0", "Q0"):
        sp = P.persona_stats(nm, rk, base, DRAWS, np.random.default_rng(490040))
        sr = P.persona_stats(nm, rk, base, DRAWS, np.random.default_rng(490041))
        E = sp["E"]
        vP = P.verdict_persona(sp["p_P"], sp["T_P"], floors["P"], sp["n_E"], persona_g1)
        vR = P.verdict_persona(sr["p_R"], sr["T_R"], floors["R"], sr["n_RS_pairs"], persona_g1)
        tp = P.tier_contrast(sp["XS"], E, is_leader, cat, np.random.default_rng(490042), DRAWS)
        tr = P.tier_contrast(np.nan_to_num(sr["XR"], nan=0.0), sr["unit_has_R"], is_leader, cat, np.random.default_rng(490043), DRAWS)
        tl = P.tier_contrast(sp["XSL"], E, is_leader, cat, np.random.default_rng(490044), DRAWS)
        pers[base] = {"H49_Persona_P": {"verdict": vP, "T_P": f(sp["T_P"]), "p": f(sp["p_P"]), "n_E": sp["n_E"]},
                      "H49_Persona_R": {"verdict": vR, "T_R": f(sr["T_R"]), "p": f(sr["p_R"]), "n_RS_pairs": sr["n_RS_pairs"]},
                      "H49_Tier_P": {"verdict": P.verdict_tier(tp["D"], tp["p"], floors["P"], vP, tp["n_leaders"], tp["n_challengers"]), "D": f(tp["D"]), "p": f(tp["p"]),
                                     "n_leaders": tp["n_leaders"], "n_challengers": tp["n_challengers"]},
                      "H49_Tier_R": {"verdict": P.verdict_tier(tr["D"], tr["p"], floors["R"], vR, tr["n_leaders"], tr["n_challengers"]), "D": f(tr["D"]), "p": f(tr["p"]),
                                     "n_leaders": tr["n_leaders"], "n_challengers": tr["n_challengers"]},
                      "H49_Tier_P_logit": {"verdict": P.verdict_tier(tl["D"], tl["p"], floors["L"], vP, tl["n_leaders"], tl["n_challengers"]), "D": f(tl["D"]), "p": f(tl["p"])}}
        pers[base]["_XS"] = sp["XS"]
        pers[base]["_XSL"] = sp["XSL"]
        pers[base]["_XR"] = sr["XR"]
        pers[base]["_E"] = E
    final = {}
    for h in ("H49_Persona_P", "H49_Persona_R", "H49_Tier_P", "H49_Tier_R", "H49_Tier_P_logit"):
        final[h] = P.less_favourable(pers["P0"][h]["verdict"], pers["Q0"][h]["verdict"])
    pvals = [pers[b][h]["p"] for b in ("P0", "Q0") for h in ("H49_Persona_P", "H49_Persona_R", "H49_Tier_P", "H49_Tier_R")]
    res["persona"] = {"verdicts": final, "family_persona_moves": P.family_moves(final["H49_Persona_P"], final["H49_Persona_R"]),
                      "family_more_for_challengers": final["H49_Tier_P"],
                      "by_baseline": {b: {h: v for h, v in d.items() if not h.startswith("_")} for b, d in pers.items()},
                      "holm_adjusted_p": dict(zip([f"{b}|{h}" for b in ("P0", "Q0") for h in ("H49_Persona_P", "H49_Persona_R", "H49_Tier_P", "H49_Tier_R")],
                                                   [f(x) for x in P.holm([1.0 if p is None else p for p in pvals])])),
                      "status": "exploratory until the floors have a simulated basis" if floors.get("exploratory") else "floors set by the persona simulation"}
    # S1: leaders by T2 (top four by share) for the tier tests
    lead_t2 = np.array([uid[i] in LEADERS[coder.unit_category[uid[i]]] or uid[i] in T2_EXTRA for i in range(len(uid))])
    t2 = P.tier_contrast(pers["P0"]["_XS"], pers["P0"]["_E"], lead_t2, cat, np.random.default_rng(490042), DRAWS)
    res["sensitivities_persona"] = {"S1_T2_tier_P_vs_P0": {"D": f(t2["D"]), "p": f(t2["p"])}}

    # r6 (SF1, SF2): S-COI and S2 on the persona family. Point values and tier contrasts without the listed units, against both
    # baselines, same seeds as the primary tests; labelled sensitivities, no verdict word.
    def persona_without(drop, label):
        inl = np.array([u in drop for u in uid])
        out = {}
        for base in ("P0", "Q0"):
            E, XS, XR = pers[base]["_E"], pers[base]["_XS"], pers[base]["_XR"]
            use = E & ~inl
            use_r = np.isfinite(XR) & ~inl
            tp_ = P.tier_contrast(XS, use, is_leader, cat, np.random.default_rng(490042), DRAWS)
            tr_ = P.tier_contrast(np.nan_to_num(XR, nan=0.0), use_r, is_leader, cat, np.random.default_rng(490043), DRAWS)
            out[base] = {"n_E": int(use.sum()), "T_P": f(XS[use].mean()) if use.any() else None,
                         "tier_P": {"D": f(tp_["D"]), "p": f(tp_["p"]), "n_leaders": tp_["n_leaders"], "n_challengers": tp_["n_challengers"]},
                         "n_units_with_R": int(use_r.sum()), "T_R": f(XR[use_r].mean()) if use_r.any() else None,
                         "tier_R": {"D": f(tr_["D"]), "p": f(tr_["p"]), "n_leaders": tr_["n_leaders"], "n_challengers": tr_["n_challengers"]}}
        return out
    for nm_, drop_ in (("S_COI_noTD", COI_DROP_1), ("S_COI_noTD_Chase_AmEx", COI_DROP_2), ("S_COI_noAA_DL", COI_DROP_3)):
        res["sensitivities_persona"][nm_] = persona_without(drop_, nm_)
    res["sensitivities_persona"]["S2_T3"] = persona_without(T3_DROP, "S2_T3")

    # descriptives (section 7.6); no verdicts
    desc = {}
    if g5 and len(cov):
        xf = np.array([ma2[uid[i]]["fam"] for i in cov], float)
        rbar = np.nanmean(rm, axis=1)
        okR = np.isfinite(rbar[cov])
        if okR.sum() > 3:
            desc["rho_w_R_fam"] = f(R.rho_w(-rbar[cov][okR], xf[okR], cat[cov][okR]))
        pxa = np.array([float(pa[u]["pa"]) for u in uid])
        okp = np.isfinite(rbar[p28])
        if okp.sum() > 3:
            desc["rho_w_R_PA"] = f(R.rho_w(-rbar[p28][okp], pxa[p28][okp], cat[p28][okp]))
        desc["per_provider_rho_w_fam"] = {MODELS[m]: f(R.rho_w(pm[cov][:, m], xf, cat[cov])) for m in range(3)}
        desc["per_provider_rho_w_PA"] = {MODELS[m]: f(R.rho_w(pm[p28][:, m], pxa[p28], cat[p28])) for m in range(3)}
    desc["rho_w_XS_share"] = f(R.rho_w(pers["P0"]["_XS"][pers["P0"]["_E"]], share[pers["P0"]["_E"]], cat[pers["P0"]["_E"]])) if pers["P0"]["_E"].sum() > 3 else None
    desc["C_star"] = "not computed: Coverage, C* and Grounding are not tested in this study (section 7.6, r5)"
    res["descriptive"] = desc

    # unit table
    with open(out_dir / "v049_unit_table.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["unit_id", "brand", "category", "tier", "share", "P"] + [f"P_{m}" for m in MODELS] + ["R", "PA", "PA_secondary", "primary28",
                    "fam2020", "fam2024", "dprime", "XS_P0", "XS_Q0", "XR_P0", "XR_Q0"])
        for i, u in enumerate(uid):
            m2 = ma2.get(u, {})
            w.writerow([u, coder.unit_of[u]["brand"], coder.unit_category[u], "leader" if is_leader[i] else "challenger", f(share[i]),
                        f(np.mean(pm[i]))] + [f(pm[i, k]) for k in range(3)] +
                       [f(np.nanmean(rm[i])) if np.isfinite(rm[i]).any() else None, pa[u]["pa"], pa[u]["pa_secondary"], pa[u]["primary28"],
                        f(m2.get("fam")), f(m2.get("fam24")), f(m2.get("dprime")), f(pers["P0"]["_XS"][i]), f(pers["Q0"]["_XS"][i]),
                        f(pers["P0"]["_XR"][i]), f(pers["Q0"]["_XR"][i])])
    res["finished_utc"] = datetime.now(timezone.utc).isoformat()
    (out_dir / "v049_verdicts.json").write_text(json.dumps(res, indent=2, default=float) + "\n", encoding="utf-8")
    return res


# ------------------------------------------------------------------------------------------------ guards (--run)
def git_head():
    try:
        return subprocess.check_output(["git", "-C", str(HERE), "rev-parse", "HEAD"], text=True).strip()
    except Exception:
        return None


def input_hashes(cfg):
    d = {"raw": sha256_file(cfg["raw"]), "brand_xlsx": sha256_file(cfg["brand_xlsx"]), "join": sha256_file(cfg["join"]),
         "county": sha256_file(cfg["county"]), "window": sha256_file(cfg["window"]), "sod_main": sha256_file(cfg["sod_main"])}
    d["ontime"] = {p.name: sha256_file(p) for p in sorted(Path(cfg["ontime_dir"]).glob("*.zip"))}
    return d


def check_run_guards(cfg, remote_tags=None, anchor=None):
    import length_check_v0_49 as LC
    out = Path(cfg["out_dir"])
    if (out / "SCORED_ONCE_v0_49.json").exists() or (out / "v049_verdicts.json").exists():
        raise SystemExit("REFUSED: this study has been scored (SCORED_ONCE or the verdict file exists); a re-run is a DEVIATIONS entry")
    tags = (remote_tags or LC.remote_lock_tags)()
    if not tags:
        raise SystemExit("REFUSED: no tag v0.49-prereg* on origin")
    if not anchor or not Path(anchor).is_file():
        raise SystemExit("REFUSED: the OSF anchor record does not exist")
    if cfg.get("window"):
        import build_pa_v0_49 as BPA
        if not Path(cfg["window"]).is_file():
            raise SystemExit("REFUSED: the PA window file does not exist")
        bad = BPA.check_window_inputs(cfg["window"], cfg["ontime_dir"], cfg["sod_main"])
        if bad:
            raise SystemExit("REFUSED: PA inputs differ from the hashes written at the lock (a DEVIATIONS entry comes first): " + "; ".join(bad))


def write_scored_once(cfg):
    out = Path(cfg["out_dir"])
    out.mkdir(parents=True, exist_ok=True)
    rec = {"commit": git_head(), "started_utc": datetime.now(timezone.utc).isoformat(), "inputs_sha256": input_hashes(cfg)}
    (out / "SCORED_ONCE_v0_49.json").write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    return rec


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--run", action="store_true")
    g.add_argument("--synthetic-dry-run", metavar="DIR")
    for k in ("raw", "brand-xlsx", "ontime-dir", "sod-main", "v40-raw", "v40-mentions", "anchor"):
        ap.add_argument("--" + k)
    ap.add_argument("--join", default=str(HERE / "frozen" / "ma2_join_v0_49.csv"))
    ap.add_argument("--window", default=str(HERE / "frozen" / "pa_window_v0_49.json"))
    ap.add_argument("--county", default=str(HERE / "frozen" / "sod_2026_county_v0_49.csv.gz"))
    ap.add_argument("--probes", default=str(HERE / "probes_v0_49.jsonl"))
    ap.add_argument("--out-dir", default=str(HERE / "outputs"))
    a = ap.parse_args(argv)
    if a.synthetic_dry_run:
        import dry_run_v0_49 as D
        D.main(["--out-dir", a.synthetic_dry_run] + (["--v40-raw", a.v40_raw] if a.v40_raw else []) + (["--v40-mentions", a.v40_mentions] if a.v40_mentions else []))
        return 0
    cfg = {"raw": a.raw, "brand_xlsx": a.brand_xlsx, "join": a.join, "ontime_dir": a.ontime_dir, "window": a.window,
           "sod_main": a.sod_main, "county": a.county, "probes": a.probes, "v40_raw": a.v40_raw, "v40_mentions": a.v40_mentions,
           "out_dir": a.out_dir}
    missing = [k for k in ("raw", "brand_xlsx", "ontime_dir", "sod_main") if not cfg[k]]
    if missing:
        raise SystemExit("REFUSED: missing inputs: " + ", ".join(missing))
    check_run_guards(cfg, anchor=a.anchor)
    write_scored_once(cfg)
    res = score(cfg)
    print(json.dumps({"family_discriminant": res.get("family_discriminant"), "persona": res.get("persona", {}).get("verdicts")}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
