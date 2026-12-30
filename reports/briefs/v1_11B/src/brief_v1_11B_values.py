#!/usr/bin/env python3
"""
brief_v1_11B_values.py -- every number printed in the Sentiment Paper B brief (TS-BR-v1.11B-r1) and its chart.

Numbers are read by code from the study's output files (never typed):
  osf/methodology/v1_11/paperB/analysis/results_primary_final_with_type_ci.json   registered run (labels frozen 2026-12-29) plus 95% intervals for the rater-type rows
  osf/methodology/v1_11/paperB/analysis/results_part2_final.json     Part 2 (exploratory)
Decision lines (0.667, the -0.10 margin, +/-5 points, 200 answers) are the pre-registration's (r1 section 2) and are
recorded as kind "rule". write_provenance() writes reports/briefs/v1_11B/brief_v1_11B_provenance.json.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT") or Path(__file__).resolve().parents[1]).resolve()
A = ROOT / "osf/methodology/v1_11/paperB/analysis"
PRIMARY = A / "results_primary_final_with_type_ci.json"
PART2 = A / "results_part2_final.json"
POSTHOC = A / "results_posthoc_drop_R09_R10.json"   # non-registered post-hoc check
PROV_OUT = ROOT / "reports/briefs/v1_11B/brief_v1_11B_provenance.json"
GATE, MARGIN, BIAS, MIN_UNITS = 0.667, -0.10, 5.0, 200      # pre-registration r1 section 2


def r2(x):
    return f"{x:.2f}".replace("-", "−")


def r3(x):
    return f"{x:.3f}".replace("-", "−")


def i0(x):
    return f"{int(x):,}"


def pts1(x):
    return (f"{x:+.1f}").replace("-", "−")


class Values:
    def __init__(self):
        self.vals, self.prov = {}, {}

    def put(self, key, raw, fmt, src, path):
        self.vals[key] = fmt(raw)
        self.prov[key] = {"display": self.vals[key], "raw": raw, "source": src, "path": path}


def load() -> Values:
    p = json.loads(PRIMARY.read_text())
    q = json.loads(PART2.read_text())
    v = Values()
    P, Q = PRIMARY.name, PART2.name
    pj, rt = p["primary_J1"], p["rater_type"]
    w = rt["alpha_HH_within"]
    v.put("A_HH", pj["alpha_HH"], r2, P, "primary_J1.alpha_HH")
    v.put("A_HH_LO", pj["alpha_HH_ci"][0], r2, P, "primary_J1.alpha_HH_ci[0]")
    v.put("A_HH_HI", pj["alpha_HH_ci"][1], r2, P, "primary_J1.alpha_HH_ci[1]")
    v.put("N_HH", pj["units_two_human_valences"], i0, P, "primary_J1.units_two_human_valences")
    v.put("A_JH", pj["alpha_JH"], r2, P, "primary_J1.alpha_JH")
    v.put("A_JH_LO", pj["alpha_JH_ci"][0], r2, P, "primary_J1.alpha_JH_ci[0]")
    v.put("A_JH_HI", pj["alpha_JH_ci"][1], r2, P, "primary_J1.alpha_JH_ci[1]")
    v.put("PAIRS", pj["pairs_JH"], i0, P, "primary_J1.pairs_JH")
    v.put("DELTA", pj["delta"], lambda x: f"{x:+.2f}".replace("-", "−"), P, "primary_J1.delta")
    v.put("DELTA_LO", pj["delta_ci"][0], lambda x: f"{x:+.2f}".replace("-", "−"), P, "primary_J1.delta_ci[0]")
    v.put("DELTA_HI", pj["delta_ci"][1], lambda x: f"{x:+.2f}".replace("-", "−"), P, "primary_J1.delta_ci[1]")
    v.put("B", pj["B_points"], pts1, P, "primary_J1.B_points")
    v.put("B_LO", pj["B_ci"][0], pts1, P, "primary_J1.B_ci[0]")
    v.put("B_HI", pj["B_ci"][1], pts1, P, "primary_J1.B_ci[1]")
    v.put("A_EV", pj["alpha_evaluative_nominal"], r2, P, "primary_J1.alpha_evaluative_nominal")
    v.put("A_STU", w["students"], r2, P, "rater_type.alpha_HH_within.students")
    v.put("N_STU", w["units"]["students"], i0, P, "rater_type.alpha_HH_within.units.students")
    v.put("A_PRO", w["prolific"], r2, P, "rater_type.alpha_HH_within.prolific")
    v.put("N_PRO", w["units"]["prolific"], i0, P, "rater_type.alpha_HH_within.units.prolific")
    v.put("A_X", w["across_types"], r2, P, "rater_type.alpha_HH_within.across_types")
    v.put("A_JSTU", rt["alpha_JH_students"], r2, P, "rater_type.alpha_JH_students")
    v.put("A_JPRO", rt["alpha_JH_prolific"], r2, P, "rater_type.alpha_JH_prolific")
    lab = p["labellers"]
    v.put("N_LABELLERS", len(lab["included"]), i0, P, "labellers.included (count)")
    stu = [c for c in lab["included"] if int(c[1:]) <= 8]
    v.put("N_STUDENTS", len(stu), i0, P, "labellers.included (R01-R08)")
    v.put("N_PROLIFIC", len(lab["included"]) - len(stu), i0, P, "labellers.included (R09-R18)")
    v.put("N_UNITS", p["units"]["total"], i0, P, "units.total")
    v.put("N_LABELS", p["inputs"]["labels_rows"], i0, P, "inputs.labels_rows")
    sc = p["exploratory"]["source_counts"]
    v.put("N_SPLIT", p["exploratory"]["units_split"], i0, P, "exploratory.units_split")
    v.put("GATE", GATE, r3, "pre-registration r1 section 2", "rule")
    v.put("MARGIN", MARGIN, lambda x: f"{x:.2f}".replace("-", "−"), "pre-registration r1 section 2", "rule")
    v.put("BIAS", BIAS, lambda x: f"{x:.0f}", "pre-registration r1 section 2", "rule")
    pool = q["pooled"]
    v.put("RHO", pool["spearman_rho"], r2, Q, "pooled.spearman_rho")
    v.put("RHO_P", pool["perm_p"], r3, Q, "pooled.perm_p")
    v.put("RHO_N", pool["brands_with_IL"], i0, Q, "pooled.brands_with_IL")
    h = json.loads(POSTHOC.read_text())["primary_J1"]
    v.put("A_HH_POST", h["alpha_HH"], r2, POSTHOC.name, "primary_J1.alpha_HH (R09, R10 removed; non-registered)")
    v.put("SHA_LABELS", p["inputs"]["labels_sha256"][:8], str, P, "inputs.labels_sha256[:8]")
    v.raw = p
    return v


def chart_rows(v: Values) -> list[dict]:
    p = v.raw
    pj, rt = p["primary_J1"], p["rater_type"]
    w = rt["alpha_HH_within"]
    W = lambda n: f"{i0(n)} answers"
    return [
        {"label": "Judge with a student", "a": rt["alpha_JH_students"], "lo": rt["alpha_JH_students_ci"][0],
         "hi": rt["alpha_JH_students_ci"][1], "n": "", "insight": False},
        {"label": "Judge with any one person", "a": pj["alpha_JH"], "lo": pj["alpha_JH_ci"][0],
         "hi": pj["alpha_JH_ci"][1], "n": f"{i0(pj['pairs_JH'])} pairs", "insight": False},
        {"label": "Judge with a Prolific rater", "a": rt["alpha_JH_prolific"], "lo": rt["alpha_JH_prolific_ci"][0],
         "hi": rt["alpha_JH_prolific_ci"][1], "n": "", "insight": False},
        {"label": "Two students", "a": w["students"], "lo": w["students_ci"][0], "hi": w["students_ci"][1],
         "n": W(w["units"]["students"]), "insight": False},
        {"label": "A student and a Prolific rater", "a": w["across_types"], "lo": w["across_types_ci"][0],
         "hi": w["across_types_ci"][1], "n": W(w["units"]["across"]), "insight": False},
        {"label": "Any two people", "a": pj["alpha_HH"], "lo": pj["alpha_HH_ci"][0], "hi": pj["alpha_HH_ci"][1],
         "n": W(pj["units_two_human_valences"]), "insight": True},
        {"label": "Two Prolific raters", "a": w["prolific"], "lo": w["prolific_ci"][0], "hi": w["prolific_ci"][1],
         "n": W(w["units"]["prolific"]), "insight": False},
    ]


def write_provenance(v: Values, extra: dict) -> Path:
    PROV_OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = {"sources": {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in (PRIMARY, PART2, POSTHOC)},
           "values": v.prov, **extra}
    PROV_OUT.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    return PROV_OUT
