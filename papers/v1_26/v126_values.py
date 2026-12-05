#!/usr/bin/env python3
"""
v126_values.py -- every number printed in the v1.26 paper (Coverage Paper B, wording study), its figures and its
brief, read by code from committed files; nothing is typed.

Sources (all on branch v1.26-paper, from coverage-wording-prereg at 04c3c30):
  V    osf/methodology/v1_26/outputs/v126_verdicts.json        registered result, scored once (8:17 am CT, Dec 5)
  ONCE osf/methodology/v1_26/outputs/SCORED_ONCE_v1_26.json     the once-only record of the registered run
  GL   osf/methodology/v1_26/data/v126_guard_log.jsonl          collection start/end and spend (guard log)
  RAW  osf/methodology/v1_26/data/v126_raw.jsonl                per-call cost and served IDs (summed by code)
  SQV  osf/methodology/v1_26/sensitivity/v126_verdicts_SQplus.json   S-Q+ coding sensitivity (DEVIATIONS Entry 3)
  SQR  osf/methodology/v1_26/sensitivity/sqplus_record_v1_26.json    S-Q+ record (cells, checks, comparison)
  COST osf/methodology/v1_26/prereg/cost_v1_26.json              pre-registered cost estimate
  PA   osf/methodology/v1_12/v112_verdicts.json                  Coverage Paper A's verdict file
  SC   osf/methodology/v1_26/scripts/score_v1_26.py              locked scorer constants (read with ast)

Each value records file key, JSON path (or the derivation), raw value and format; write_provenance() writes them.
"""
from __future__ import annotations

import ast
import hashlib
import json
import os
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT") or Path(__file__).resolve().parents[2]).resolve()
D = ROOT / "osf/methodology/v1_26"
FILES = {
    "V": D / "outputs/v126_verdicts.json",
    "ONCE": D / "outputs/SCORED_ONCE_v1_26.json",
    "GL": D / "data/v126_guard_log.jsonl",
    "RAW": D / "data/v126_raw.jsonl",
    "SQV": D / "sensitivity/v126_verdicts_SQplus.json",
    "SQR": D / "sensitivity/sqplus_record_v1_26.json",
    "COST": D / "prereg/cost_v1_26.json",
    "PA": ROOT / "osf/methodology/v1_12/v112_verdicts.json",
    "SC": D / "scripts/score_v1_26.py",
    "ANC": D / "anchor/osf_anchor_v1_26.json",
    "UT": D / "outputs/v126_unit_table.csv",
}
MODELS = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gpt-6.2-astra": "GPT-6.2 Astra",
          "gemini-4-argon": "Gemini 4 Argon"}
MKEY = {"claude-fable-5-2": "FABLE", "gpt-6-astra": "GPT6", "gpt-6.2-astra": "GPT62", "gemini-4-argon": "ARGON"}
CATS = {"v0.19": "headphones", "v0.20": "skincare", "v0.21": "cosmetics", "v0.22": "automotive", "v0.23": "spirits"}
ARMS = ("W0", "W1", "W2")
SHORT = {"H33_Retest": "RT", "H33_W1": "W1", "H33_W2": "W2", "H33_Sep_W1": "SEP1", "H33_Sep_W2": "SEP2",
         "H33_NF_W1": "NF1", "H33_NF_W2": "NF2"}
SENS = {"S1_floor_6": "S1A", "S1_floor_28": "S1B", "S2_equal_weight_null": "S2", "S3_uncentred": "S3",
        "S4_without_COI_brands": "S4", "S6_raw_cov_k2": "S6", "S7_units_rated_in_all_four": "S7"}


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def neg(s):
    return s.replace("-", "−") if s.startswith("-") else s


def r3(x):
    return neg(f"{float(x):.3f}")


def r2(x):
    return neg(f"{float(x):.2f}")


def r1(x):
    return neg(f"{float(x):.1f}")


def i0(x):
    return f"{int(round(float(x))):,}"


def pv(x):
    """permutation p: 4 decimals below 0.01, else 3."""
    x = float(x)
    return f"{x:.4f}" if x < 0.01 else f"{x:.3f}"


def pct0(x):
    return f"{100 * float(x):.0f}%"


def usd(x):
    return f"${float(x):,.2f}"


def word(x):
    return str(x)


def hhmm(s):
    return str(s)[11:16]


def passed(b):
    return "passed" if b else "failed"


def scorer_constants(path=FILES["SC"]):
    """Module-level NAME = literal (and A, B = x, y) assignments of the locked scorer, read with ast."""
    tree = ast.parse(Path(path).read_text(encoding="utf-8"))
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            try:
                val = ast.literal_eval(node.value)
            except Exception:
                continue
            for t in node.targets:
                if isinstance(t, ast.Name):
                    out[t.id] = val
                elif isinstance(t, ast.Tuple) and isinstance(val, tuple):
                    for n, x in zip(t.elts, val):
                        if isinstance(n, ast.Name):
                            out[n.id] = x
    return out


def load_sources():
    src = {}
    for k, p in FILES.items():
        if k == "SC":
            continue
        if p.suffix == ".csv":
            src[k] = p.read_text(encoding="utf-8").splitlines()[1:]
        elif p.suffix == ".jsonl":
            src[k] = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
        else:
            src[k] = json.loads(p.read_text(encoding="utf-8"))
    src["SC"] = scorer_constants()
    return src


def dig(obj, path):
    for p in path:
        obj = obj[p]
    return obj


class Values:
    def __init__(self, src):
        self.src = src
        self.vals, self.raw, self.prov = {}, {}, {}

    def put(self, key, f, path, fmt):
        raw = dig(self.src[f], path)
        return self._set(key, fmt(raw), raw, {"kind": "leaf", "file": str(FILES[f].relative_to(ROOT)),
                                               "path": list(path), "fmt": fmt.__name__})

    def derive(self, key, fn, parts, fmt, note):
        raw = fn(*[dig(self.src[f], p) for f, p in parts])
        return self._set(key, fmt(raw), raw, {"kind": "derived", "fn": note, "fmt": fmt.__name__,
                                               "inputs": [{"file": str(FILES[f].relative_to(ROOT)),
                                                           "path": list(p) if p else "(whole file)"}
                                                          for f, p in parts]})

    def rule(self, key, const, fmt):
        raw = self.src["SC"][const]
        return self._set(key, fmt(raw), raw, {"kind": "rule", "file": str(FILES["SC"].relative_to(ROOT)),
                                               "constant": const, "fmt": fmt.__name__})

    def _set(self, key, s, raw, meta):
        if key in self.vals:
            raise KeyError(f"duplicate key {key}")
        self.vals[key], self.raw[key] = s, raw
        meta.update(raw=raw if isinstance(raw, (int, float, str, bool)) or raw is None else str(raw), formatted=s)
        self.prov[key] = meta
        return s


def raw_cost(rows, model=None):
    return sum(r["usd_billed"] for r in rows if model is None or r["model_requested"] == model)


def _end(gl):
    return [e for e in gl if e["event"] == "collect end"][-1]


def load():
    src = load_sources()
    V, SQR = src["V"], src["SQR"]
    if V.get("phase") != "v1.26":
        raise SystemExit("v126_verdicts.json is not the v1.26 run")
    if sha256(FILES["V"]) != SQR["inputs_sha256"]["registered_verdicts"]:
        raise SystemExit("v126_verdicts.json differs from the registered file named in the S-Q+ record")
    if sha256(FILES["RAW"]) != src["ONCE"]["raw_sha256"] or sha256(FILES["RAW"]) != V["inputs"]["raw_sha256"]:
        raise SystemExit("raw file differs from the one the scoring run recorded")
    v = Values(src)
    K = src["SC"]

    def T(t, *p):
        return ["tests", t, *p]

    # ---- the seven tests, registered and under S-Q+ (Entry 3)
    for t, s in SHORT.items():
        v.put(f"{s}_RHO", "V", T(t, "rho_w"), r3)
        v.put(f"{s}_P", "V", T(t, "p_perm"), pv)
        v.put(f"{s}_N", "V", T(t, "n"), i0)
        v.put(f"{s}_LO", "V", T(t, "ci95_rho_w", 0), r3)
        v.put(f"{s}_HI", "V", T(t, "ci95_rho_w", 1), r3)
        v.put(f"{s}_V", "V", ["verdicts", t], word)
        v.put(f"{s}_PERCAT", "V", T(t, "per_category"), lambda d: ", ".join(f"{CATS[c]} {n}" for c, n in d.items()))
        v.put(f"Q{s}_RHO", "SQV", T(t, "rho_w"), r3)
        v.put(f"Q{s}_P", "SQV", T(t, "p_perm"), pv)
        v.put(f"Q{s}_N", "SQV", T(t, "n"), i0)
        v.put(f"Q{s}_V", "SQV", ["verdicts", t], word)
    v.put("OVERALL", "V", ["verdicts", "overall"], word)
    v.put("QOVERALL", "SQV", ["verdicts", "overall"], word)
    for s, t in (("W1", "H33_W1"), ("W2", "H33_W2"), ("NF1", "H33_NF_W1"), ("NF2", "H33_NF_W2")):
        v.derive(f"D_{s}", lambda a, b: a - b, [("V", T("H33_Retest", "rho_w")), ("V", T(t, "rho_w"))], r3,
                 f"Delta = tests.H33_Retest.rho_w - tests.{t}.rho_w (pre-registration section 4.1)")
        v.derive(f"QD_{s}", lambda a, b: a - b, [("SQV", T("H33_Retest", "rho_w")), ("SQV", T(t, "rho_w"))], r3,
                 f"Delta under S-Q+ = S-Q+ tests.H33_Retest.rho_w - S-Q+ tests.{t}.rho_w")
    for s, key in (("W1", "Delta_W1"), ("W2", "Delta_W2")):
        st = SQR["comparison_SQplus"]["statistics"]
        if r3(st["registered"][key]) != v.vals[f"D_{s}"] or r3(st["SQplus"][key]) != v.vals[f"QD_{s}"]:
            raise SystemExit(f"Delta {s}: derivation differs from sqplus_record comparison_SQplus.statistics")

    # ---- decision lines (locked scorer constants)
    for key, const, fmt in (("GAP_CONF", "GAP_CONF", r2), ("GAP_FALS", "GAP_FALS", r2), ("BENCH_MIN", "BENCH_MIN", r2),
                            ("RET_CONF", "RET_CONF", r2), ("RET_FALS", "RET_FALS", r2), ("ALPHA", "ALPHA", r2),
                            ("EXPECTED", "EXPECTED_TOTAL", i0), ("MC_COMPLETE_MIN", "MC_COMPLETE_MIN", pct0),
                            ("MC_MODEL_MIN", "MC_MODEL_MIN", pct0), ("MC_TRUNC", "MC_TRUNC_FLAG", pct0)):
        v.rule(key, const, fmt)
    v.derive("LINE_CONF", lambda a: a - K["GAP_CONF"], [("V", T("H33_Retest", "rho_w"))], r3,
             "tests.H33_Retest.rho_w - GAP_CONF (scorer constant): rho_k at or above it gives Delta <= GAP_CONF")
    v.derive("LINE_FALS", lambda a: a - K["GAP_FALS"], [("V", T("H33_Retest", "rho_w"))], r3,
             "tests.H33_Retest.rho_w - GAP_FALS (scorer constant): rho_k at or below it gives Delta >= GAP_FALS")

    # ---- collection
    v.put("ANSWERED", "V", ["MC", "MC_Complete", "answered"], i0)
    v.put("SERVED_EXCL", "V", ["MC", "MC_Served", "excluded"], i0)
    v.put("SETTINGS_OK", "V", ["MC", "MC_Settings", "with_recorded_settings"], i0)
    v.derive("AT_CAP", lambda *xs: sum(xs), [("V", ["MC", "MC_Truncation", m, "at_cap"]) for m in MODELS], i0,
             "sum over the four models of MC.MC_Truncation.<model>.at_cap")
    v.derive("SERVED_EXACT", lambda rows: sum(r["served_model"] == r["model_requested"] for r in rows),
             [("RAW", [])], i0, "count of raw records with served_model == model_requested")
    v.derive("SPEND", lambda gl: _end(gl)["spend_usd"], [("GL", [])], usd, "guard log, 'collect end' spend_usd")
    v.derive("SPEND_RAW", raw_cost, [("RAW", [])], usd, "sum of usd_billed over all raw records")
    if v.vals["SPEND"] != v.vals["SPEND_RAW"]:
        raise SystemExit("guard-log spend and summed raw cost differ")
    for m, k in MKEY.items():
        v.derive(f"COST_{k}", lambda rows, m=m: raw_cost(rows, m), [("RAW", [])], usd,
                 f"sum of usd_billed over raw records with model_requested == {m}")
    v.derive("PASSES", lambda gl: len(_end(gl)["rounds"]), [("GL", [])], i0, "rounds in the 'collect end' event")
    v.derive("MISSING", lambda gl: _end(gl)["missing_after_two_passes"], [("GL", [])], i0,
             "'collect end' missing_after_two_passes")
    v.derive("T_START", lambda gl: hhmm([e for e in gl if e["event"] == "collect start"][0]["utc"]), [("GL", [])],
             word, "guard log, first 'collect start' utc (HH:MM UTC)")
    v.derive("T_END", lambda gl: hhmm(_end(gl)["utc"]), [("GL", [])], word, "guard log, 'collect end' utc (HH:MM UTC)")
    v.put("T_SCORED", "ONCE", ["started_utc"], hhmm)
    v.put("T_SQ_START", "SQR", ["started_utc"], hhmm)
    v.put("T_SQ_END", "SQR", ["finished_utc"], hhmm)
    v.put("CENTRAL", "COST", ["total", "central_usd"], usd)
    v.put("HIGH", "COST", ["total", "high_usd"], usd)
    v.put("CAP", "COST", ["cap_usd"], usd)
    v.put("PAUSE", "COST", ["pause_usd"], usd)

    # ---- design, read from the records
    v.derive("UNITS", len, [("UT", [])], i0, "rows of outputs/v126_unit_table.csv (one per brand unit)")
    v.derive("CEPS", lambda rows: len({r["paper_a_probe_id"] for r in rows if r["role"] == "CEP"}), [("RAW", [])],
             i0, "distinct paper_a_probe_id of CEP records")
    v.derive("PROBES_ARM", lambda rows: len({r["probe_id"] for r in rows if r["arm"] == "W0"}), [("RAW", [])], i0,
             "distinct probe_id in arm W0 (CEP and control)")
    v.derive("RUNS", lambda rows: len({r["run"] for r in rows}), [("RAW", [])], i0, "distinct run values")

    def per_cell(rows):
        from collections import Counter
        c = Counter((r["model_requested"], r["arm"]) for r in rows)
        if len(set(c.values())) != 1:
            raise SystemExit("unequal calls per model and arm")
        return next(iter(c.values()))
    v.derive("PER_MA", per_cell, [("RAW", [])], i0, "records per (model, arm); all equal")
    v.put("N_PERM", "V", ["inputs", "n_perm"], i0)
    v.put("N_BOOT", "V", ["inputs", "n_boot"], i0)
    v.put("OSF_FILES", "ANC", ["osf_deposit_record", "files"], i0)
    v.put("OSF_TIME", "ANC", ["osf_deposit_record", "time_utc"], lambda s: s[:10] + ", " + s[11:16])
    v.put("TAG_COMMIT", "ANC", ["commit"], lambda s: s[:10])

    # ---- rated units
    for k in ("N3/W0", "N3/W1", "N3/W2", "NF/W0", "NF/W1", "NF/W2", "N3/PaperA"):
        v.put("RATED_" + k.replace("/", "_"), "V", ["rated", k], i0)

    # ---- checks and descriptives per arm
    for a in ARMS:
        ms = ["MC_Situation", a]
        v.put(f"MCS_{a}_D", "V", ms + ["pooled_mean_J_within_minus_J_between"], r3)
        v.put(f"MCS_{a}_B", "V", ms + ["pooled_mean_J_between"], r3)
        v.put(f"MCS_{a}_W", "V", ms + ["pooled_mean_J_within"], r3)
        v.put(f"MCS_{a}_PASS", "V", ms + ["passed"], passed)
        v.put(f"QMCS_{a}_PASS", "SQV", ms + ["passed"], passed)
        ll = ["MC", "MC_ListLength", a]
        v.put(f"LL_{a}_N", "V", ll + ["answers"], i0)
        v.put(f"LL_{a}_MEAN", "V", ll + ["mean_registry_brands"], r2)
        v.put(f"LL_{a}_LE5", "V", ll + ["share_at_most_5"], pct0)
        v.put(f"WORDS_{a}", "V", ["descriptives", "words_per_answer", a], i0)
        po = ["descriptives", "per_w_occupancy", a]
        v.put(f"OCC_{a}_UNITS", "V", po + ["units_named"], i0)
        v.put(f"OCC_{a}_MEAN", "V", po + ["mean_w_occupied"], r1)
        v.put(f"OCC_{a}_ALL7", "V", po + ["units_by_w_occupied", "7"], i0)
    v.put("JAC_RUN", "V", ["descriptives", "jaccard", "W0_run_to_run"], r3)
    v.put("JAC_W1", "V", ["descriptives", "jaccard", "W0_vs_W1_same_run"], r3)
    v.put("JAC_W2", "V", ["descriptives", "jaccard", "W0_vs_W2_same_run"], r3)
    for k in ("W1", "W2"):
        base = ["descriptives", "rho_k_per_category", k]
        for c in CATS:
            v.put(f"CAT_{k}_{c[-2:]}", "V", base + [c, "rho_w"], r3)
            v.put(f"CATN_{k}_{c[-2:]}", "V", base + [c, "n"], i0)
        v.derive(f"CAT_{k}_MIN", lambda d: min(x["rho_w"] for x in d.values()), [("V", base)], r3,
                 "min over categories of rho_w")
        v.derive(f"CAT_{k}_MAX", lambda d: max(x["rho_w"] for x in d.values()), [("V", base)], r3,
                 "max over categories of rho_w")
        v.derive(f"CAT_{k}_NEG", lambda d: sum(x["rho_w"] < 0 for x in d.values()), [("V", base)], i0,
                 "number of categories with rho_w < 0")

    # ---- sensitivities S1 to S7 (registered and under S-Q+)
    S = ["sensitivities"]
    for sname, a in SENS.items():
        for t, s in (("H33_Retest", "RT"), ("H33_W1", "W1"), ("H33_W2", "W2")):
            v.put(f"{a}_{s}_RHO", "V", S + [sname, "rho", t], r3)
            v.put(f"{a}_{s}_N", "V", S + [sname, "n", t], i0)
            v.put(f"{a}_{s}_V", "V", S + [sname, "verdicts", t], word)
            v.put(f"Q{a}_{s}_V", "SQV", S + [sname, "verdicts", t], word)
            v.put(f"Q{a}_{s}_N", "SQV", S + [sname, "n", t], i0)
        v.put(f"{a}_OV", "V", S + [sname, "verdicts", "overall"], word)
        v.put(f"Q{a}_OV", "SQV", S + [sname, "verdicts", "overall"], word)
    for t, s in (("H33_Retest", "RT"), ("H33_W1", "W1"), ("H33_W2", "W2")):
        v.put(f"S5_{s}_LO", "V", S + ["S5_leave_one_category_out", "range", t, 0], r3)
        v.put(f"S5_{s}_HI", "V", S + ["S5_leave_one_category_out", "range", t, 1], r3)
    loco = S + ["S5_leave_one_category_out", "per_left_out_category"]
    v.derive("S5_W1_MAXCAT", lambda d: CATS[max(d, key=lambda c: d[c]["H33_W1"])], [("V", loco)], word,
             "category whose omission gives the highest rho_W1")
    v.derive("S5_W1_MINCAT", lambda d: CATS[min(d, key=lambda c: d[c]["H33_W1"])], [("V", loco)], word,
             "category whose omission gives the lowest rho_W1")

    # ---- S-Q+ record (Entry 3)
    c = ["cells", "v126"]
    v.put("SQ_CELLS", "SQR", c + ["registered_vs_SQplus"], i0)
    v.put("SQ_CELLS_TOTAL", "SQR", c + ["cells"], i0)
    v.put("SQ_EXT_ONLY", "SQR", c + ["SQ_vs_SQplus_extension_only"], i0)
    v.put("SQ_PA_EXT_ONLY", "SQR", ["cells", "paperA", "SQ_vs_SQplus_extension_only"], i0)
    v.put("SQ_PC", "SQR", c + ["by", "brand", "v0.20|Paula's Choice"], i0)
    v.put("SQ_LO", "SQR", c + ["by", "brand", "v0.21|L'Oréal Paris"], i0)
    v.put("SQ_DIR", "SQR", c + ["by", "direction", "0->1"], i0)
    for a in ARMS:
        v.put(f"SQ_ARM_{a}", "SQR", c + ["by", "arm", a], i0)
    for m in ("gemini-4-argon", "gpt-6-astra", "gpt-6.2-astra"):
        v.put(f"SQ_M_{MKEY[m]}", "SQR", c + ["by", "model", m], i0)
    v.put("SQ_PA_CELLS", "SQR", ["cells", "paperA", "registered_vs_SQplus"], i0)
    v.put("SQ_PA_PC", "SQR", ["cells", "paperA", "by", "brand", "v0.20|Paula's Choice"], i0)
    v.put("SQ_PA_LO", "SQR", ["cells", "paperA", "by", "brand", "v0.21|L'Oréal Paris"], i0)
    v.put("SQ_REPRO_CELLS", "SQR", ["reproduction", "coded_cells_differ"], i0)
    v.put("SQ_REPRO_MAX", "SQR", ["reproduction", "verdicts", "max_abs_diff"], r1)
    v.put("SQ_REPRO_N", "SQR", ["reproduction", "verdicts", "compared"], i0)
    rep = SQR["reproduction"]
    if not (rep["passed"] and rep["verdicts"]["identical"] == rep["verdicts"]["compared"]):
        raise SystemExit("S-Q+ reproduction not identical; the text assumes it was")
    v.put("SQ_U2019", "SQR", ["counts", "v126", "mapped", "U+2019", "total"], i0)
    v.put("SQ_U2013", "SQR", ["counts", "v126", "mapped", "U+2013", "total"], i0)
    v.put("SQ_NFC", "SQR", ["counts", "v126", "changed_by_nfc", "total"], i0)
    v.put("SQ_TEXTS", "SQR", ["mapped_copies", "SQplus/v126", "texts_changed"], i0)
    v.put("SQ_PA1", "SQR", ["paper_a_check_1", "pass"], passed)
    v.put("SQ_PA2", "SQR", ["paper_a_check_2", "SQplus", "pass"], passed)

    # ---- Paper A (v1.12)
    v.put("PA_H4_R", "PA", ["legs", "H4_Reliability", "rho_w"], r3)
    v.put("PA_H4_REL", "PA", ["legs", "H4_Reliability", "transformed"], r3)
    v.put("PA_H3", "PA", ["legs", "H3_Sep_NamingRate", "rho_w"], r3)
    v.put("PA_VERDICT", "PA", ["paper_A_verdict", "verdict"], word)
    v.put("PA_MCS_D", "PA", ["MC", "MC_Situation", "pooled_mean_J_within_minus_J_between"], r3)

    # ---- the wording of the text assumes these verdicts; stop if the files say otherwise
    expect = {"H33_Retest": "CONFIRMED", "H33_W1": "FALSIFIED", "H33_W2": "CONFIRMED", "H33_Sep_W1": "MARGINAL",
              "H33_Sep_W2": "CONFIRMED", "H33_NF_W1": "FALSIFIED", "H33_NF_W2": "CONFIRMED", "overall": "FALSIFIED"}
    bad = {t: V["verdicts"][t] for t, w in expect.items() if V["verdicts"][t] != w}
    if bad:
        raise SystemExit(f"the text assumes other verdicts: {bad}")
    qexp = dict(expect, H33_NF_W2="MARGINAL")
    bad = {t: src["SQV"]["verdicts"][t] for t, w in qexp.items() if src["SQV"]["verdicts"][t] != w}
    if bad:
        raise SystemExit(f"the text assumes other S-Q+ verdicts: {bad}")
    if not all(V["MC_Situation"][a]["passed"] for a in ARMS):
        raise SystemExit("an arm failed MC_Situation; the text assumes all passed")
    if any(V["MC"]["MC_Complete"]["dropped_per_arm"][a] for a in ARMS):
        raise SystemExit("a model was dropped; the text assumes none was")
    return v, src


def write_provenance(v, out, extra=None):
    doc = {"synthetic": False,
           "_note": "Every number printed: key -> source file and JSON path (or derivation, or locked scorer "
                    "constant), raw value, format.",
           "inputs_sha256": {k: sha256(p) for k, p in FILES.items()},
           "values": v.prov}
    if extra:
        doc.update(extra)
    Path(out).write_text(json.dumps(doc, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    return out


if __name__ == "__main__":
    vv, _ = load()
    for k, s in vv.vals.items():
        print(f"{k:<16} {s}")
