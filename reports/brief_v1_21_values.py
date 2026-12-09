#!/usr/bin/env python3
"""
brief_v1_21_values.py -- every number printed in the Sentiment redesign brief (TS-BR-v1.21-r1) and its chart.

Numbers are read by code, never typed:
  * result values from the study's locked machine outputs in osf/methodology/v1_21/outputs/ (v1_21_verdicts.json,
    stage_j_v1_21.json, judge_outputs_frozen_v1_21.json), the files the v1.21 paper itself cites
    (papers/v1_21/v1_21_paper_draft_provenance.json, inputs);
  * counts of the test wave (answering models, categories) from the locked unit table
    osf/methodology/v1_21/prereg/units_v1_21.csv;
  * the decision lines (0.30 / 0.50 bands) from the verdict file's "bands", the agreement lines (0.667 / 0.80) from
    its H1 thresholds, and the sensitivity floor from the locked scorer's FLOOR_SENS constant (read with ast).

Nothing from the post-lock descriptive of DEVIATIONS Entry 3 (R*) is used.
write_provenance() writes reports/briefs/v1_21/brief_v1_21_provenance.json (number -> source file, path, raw value).
ROOT is the worktree (AIAS_ROOT, or this file's parent's parent), never the main tree.
"""
from __future__ import annotations

import ast
import csv
import hashlib
import json
import os
import re
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT") or Path(__file__).resolve().parents[1]).resolve()
V121 = ROOT / "osf/methodology/v1_21"
OUTPUTS = V121 / "outputs"
SOURCES = {"verdicts": OUTPUTS / "v1_21_verdicts.json", "stage_j": OUTPUTS / "stage_j_v1_21.json",
           "frozen": OUTPUTS / "judge_outputs_frozen_v1_21.json"}
UNITS = V121 / "prereg/units_v1_21.csv"
SCORER = V121 / "scripts/score_v1_21.py"
PAPER_MD = ROOT / "papers/v1_21/v1_21_paper_draft.md"
PAPER_PROV = ROOT / "papers/v1_21/v1_21_paper_draft_provenance.json"
PROV_OUT = ROOT / "reports/briefs/v1_21/brief_v1_21_provenance.json"


def sha256(p) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ------------------------------------------------------------------ formats
def _minus(s: str) -> str:
    return s.replace("-", "−")


def r3(x):
    return _minus(f"{float(x):.3f}")


def r2(x):
    return _minus(f"{float(x):.2f}")


def i0(x):
    return f"{int(round(float(x))):,}"


def usd(x):
    return f"US${float(x):,.2f}"


def get(obj, path):
    for p in path:
        obj = obj[p]
    return obj


def scorer_constants(path=SCORER):
    """Module-level NAME = literal assignments of the locked scorer (ast; the file is not executed)."""
    tree = ast.parse(Path(path).read_text(encoding="utf-8"))
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            try:
                out[node.targets[0].id] = ast.literal_eval(node.value)
            except Exception:
                pass
    return out


class Values:
    def __init__(self, src):
        self.src = src
        self.vals, self.prov = {}, {}

    def put(self, name, key, path, fmt):
        raw = get(self.src[key], path)
        s = fmt(raw)
        self.vals[name] = s
        self.prov[name] = {"kind": "value", "source": str(SOURCES[key].relative_to(ROOT)), "path": list(path),
                           "raw": raw, "fmt": fmt.__name__, "formatted": s}
        return s

    def derive(self, name, fn, desc, inputs, raw, fmt):
        s = fmt(raw)
        self.vals[name] = s
        self.prov[name] = {"kind": "derived", "fn": desc, "inputs": inputs, "raw": raw, "fmt": fmt.__name__,
                           "formatted": s}
        return s

    def word(self, name, text, desc):
        self.vals[name] = text
        self.prov[name] = {"kind": "text", "source": desc, "formatted": text}
        return text


def threshold(text: str, stat: str) -> float:
    """'alpha >= 0.667 AND brand rho >= 0.80' -> the number after '<stat> >='."""
    m = re.search(re.escape(stat) + r"\s*>=\s*([0-9.]+)", text)
    if not m:
        raise SystemExit(f"no '{stat} >=' line in {text!r}")
    return float(m.group(1))


def cheil_sentence(md_path=PAPER_MD):
    """The Cheil Worldwide / Iris sentence of the paper's Declarations, read from the paper, with the group named as
    the employer's group: the brief does not name the employer (as in TS-BR-v1.20-r1)."""
    txt = Path(md_path).read_text(encoding="utf-8")
    m = re.search(r"Cheil Worldwide, [^\n]*?Eucerin \(search marketing for Beiersdorf from 2024\)\.", txt)
    if not m:
        raise SystemExit("Cheil sentence not found in the paper's Declarations")
    s = m.group(0)
    old = "a marketing company of the Samsung group in which Samsung Electronics holds 28.43%,"
    if old not in s:
        raise SystemExit("Cheil sentence differs from the v1.12 wording")
    s = s.replace(old, "a marketing company of the employer's group,")
    if "Samsung" in s:
        raise SystemExit("Cheil sentence still names the employer")
    return s


def load():
    src = {k: json.loads(p.read_text(encoding="utf-8")) for k, p in SOURCES.items()}
    V, SJ, FZ = src["verdicts"], src["stage_j"], src["frozen"]
    if any("SYNTHETIC" in x for x in (V, SJ)) or FZ.get("dry_run"):
        raise SystemExit("refusing synthetic / dry-run outputs")
    # the files the paper cites, by SHA-256 (papers/v1_21/v1_21_paper_draft_provenance.json)
    pin = json.loads(PAPER_PROV.read_text(encoding="utf-8"))["inputs"]
    for k, p in SOURCES.items():
        if sha256(p) != pin[k]["sha256"]:
            raise SystemExit(f"{p.name} differs from the file the paper was filled from")
    if sha256(UNITS) != pin["units"]["sha256"]:
        raise SystemExit("units table differs from the paper's")
    k = scorer_constants()
    v = Values(src)
    W = V["VERDICTS"]

    # -- the words of the brief assume these verdicts (stop on any mismatch)
    expect = {"H1_t5": "CONFIRMED", "H2_t5": "MARGINAL", "H3_t5": "CONFIRMED", "H4": "CONFIRMED", "H7_t5": "CONFIRMED"}
    bad = {h: W[h] for h, w in expect.items() if W[h] != w}
    if bad or V["GATE"] != "MARGINAL" or not V["CONSEQUENCE"].startswith("NOT PASS") or V["noise_guard_applied"]:
        raise SystemExit(f"the brief's wording assumes other verdicts: {bad} / {V['GATE']}")
    if float(V["H2_t5_Sep_Presence"]["rho"]) <= 0:
        raise SystemExit("the Presence correlation is not positive; 'warmer' wording does not apply")
    sref = float(V["S_ref_replication_of_v1_20_H2"]["S_ref_H2_t5"]["rho"])
    if not sref < float(V["H2_t5_Sep_Presence"]["rho"]):
        raise SystemExit("S_ref is not below TONE at t5; the 'did not lower' sentence does not apply")
    ch = V["sensitivity_verdict_changes"]
    if sorted((c["sensitivity"], c["hypothesis"]) for c in ch) != [("S_floor_10", "GATE"), ("S_floor_10", "H2_t5")]:
        raise SystemExit(f"sensitivity changes differ from the brief's wording: {ch}")

    # -- reliability
    v.put("ALPHA", "verdicts", ["H1_t5_Judge_Agreement", "alpha_ordinal"], r3)
    v.put("WINDOWS", "verdicts", ["H1_t5_Judge_Agreement", "windows_judged_by_both"], i0)
    v.put("BRHO", "verdicts", ["H1_t5_Judge_Agreement", "brand_rho", "rho"], r3)
    v.put("BRHO_N", "verdicts", ["H1_t5_Judge_Agreement", "brand_rho", "n"], i0)
    th = V["H1_t5_Judge_Agreement"]["thresholds"]["CONFIRMED"]
    v.derive("ALPHA_MIN", None, "number after 'alpha >=' in H1 thresholds.CONFIRMED",
             ["verdicts", "H1_t5_Judge_Agreement.thresholds.CONFIRMED"], threshold(th, "alpha"), r3)
    v.derive("BRHO_MIN", None, "number after 'brand rho >=' in H1 thresholds.CONFIRMED",
             ["verdicts", "H1_t5_Judge_Agreement.thresholds.CONFIRMED"], threshold(th, "brand rho"), r2)
    # -- retest
    v.put("H4", "verdicts", ["H4_Retest_t4_t5", "rho"], r3)
    v.put("H4_N", "verdicts", ["H4_Retest_t4_t5", "n"], i0)
    v.put("SHUF", "verdicts", ["H4_Retest_t4_t5", "shuffled_mean_rho"], r3)
    # -- separability
    v.put("H2", "verdicts", ["H2_t5_Sep_Presence", "rho"], r3)
    v.put("H2_N", "verdicts", ["H2_t5_Sep_Presence", "n"], i0)
    v.put("H2_LO", "verdicts", ["H2_t5_Sep_Presence", "ci95", 0], r3)
    v.put("H2_HI", "verdicts", ["H2_t5_Sep_Presence", "ci95", 1], r3)
    v.put("H3", "verdicts", ["H3_t5_Sep_Consistency", "rho"], r3)
    v.put("BAND_LO", "verdicts", ["bands", "CONFIRMED_max_abs_rho"], r2)
    v.put("BAND_HI", "verdicts", ["bands", "FALSIFIED_min_abs_rho"], r2)
    # -- the first score, re-measured on the same wave, and its archived third-wave value
    v.put("SREF", "verdicts", ["S_ref_replication_of_v1_20_H2", "S_ref_H2_t5", "rho"], r3)
    v.put("V120_T3", "verdicts", ["S_ref_replication_of_v1_20_H2", "v1_20_H2_per_wave", "per_wave", "t3", "rho"], r3)
    # -- the one sensitivity that reads differently
    v.put("F10", "verdicts", ["sensitivities", "S_floor_10", "H2_t5_Sep_Presence", "rho"], r3)
    v.put("F10_N", "verdicts", ["sensitivities", "S_floor_10", "H2_t5_Sep_Presence", "n"], i0)
    v.derive("F10_FLOOR", None, "max(FLOOR_SENS) of the locked scorer (S_floor_10)", ["scripts/score_v1_21.py",
             "FLOOR_SENS"], max(k["FLOOR_SENS"]), i0)
    if v.vals["F10_FLOOR"] != "10":
        raise SystemExit("S_floor_10 is not the scorer's floor-10 sensitivity")
    v.derive("N_SENS", None, "len(verdicts.sensitivities)", ["verdicts", "sensitivities"], len(V["sensitivities"]), i0)
    _load_rest(v, V, SJ, FZ)
    return v, src


def _load_rest(v, V, SJ, FZ):
    # -- the measure: comparisons and rated brands at t5 (Stage J descriptives, summed over categories)
    desc = SJ["descriptives"]["t5"]["per_category"]
    for name, field in (("PAIRS_T5", "pairs"), ("RATED", "rated_TONE"), ("BRANDS", "brands")):
        v.derive(name, None, f"sum of stage_j descriptives.t5.per_category.*.{field}",
                 ["stage_j_v1_21.json", f"descriptives.t5.per_category.*.{field}"],
                 sum(c[field] for c in desc.values()), i0)
    if v.vals["RATED"] != v.vals["H2_N"]:
        raise SystemExit("rated brands differ from the Presence test's n")
    # -- the run
    v.put("RECORDS", "frozen", ["records"], i0)
    v.put("SPEND", "frozen", ["spend_usd"], usd)
    # -- the test wave from the locked unit table
    with UNITS.open(encoding="utf-8", newline="") as fh:
        rows = [r for r in csv.DictReader(fh) if r["wave"] == "t5"]
    models = sorted({r["model"] for r in rows})
    cats = sorted({r["category"] for r in rows})
    v.derive("N_MODELS", None, "distinct model in units_v1_21.csv where wave == t5",
             ["osf/methodology/v1_21/prereg/units_v1_21.csv", "model"], len(models), i0)
    v.prov["N_MODELS"]["values"] = models
    v.derive("N_CATS", None, "distinct category in units_v1_21.csv where wave == t5",
             ["osf/methodology/v1_21/prereg/units_v1_21.csv", "category"], len(cats), i0)
    v.prov["N_CATS"]["values"] = cats
    if len(rows) != int(V["H1_t5_Judge_Agreement"]["windows_judged_by_both"]):
        raise SystemExit("t5 windows in the unit table differ from the windows judged by both")
    # -- conflict of interest: Denon absent at t5; S-COI keeps the gate
    if any(r["brand"].lower() == "denon" for r in rows):
        raise SystemExit("Denon is named at t5; the disclosure sentence does not apply")
    sd, sc = V["sensitivities"]["SD_without_Denon"], V["sensitivities"]["S-COI_without_Denon_and_five_agency_brands"]
    if sd["H2_t5_Sep_Presence"]["rho"] != V["H2_t5_Sep_Presence"]["rho"] or sd["GATE"] != V["GATE"]:
        raise SystemExit("SD differs from the primary analysis")
    if sc["GATE"] != V["GATE"] or sc["verdicts"] != V["verdicts_before_noise_guard"]:
        raise SystemExit("a verdict changes under S-COI; the disclosure sentence does not apply")
    v.put("SCOI", "verdicts", ["sensitivities", "S-COI_without_Denon_and_five_agency_brands", "H2_t5_Sep_Presence",
                               "rho"], r3)
    v.word("CHEIL", cheil_sentence(), "papers/v1_21/v1_21_paper_draft.md Declarations, Cheil sentence (v1.12 wording),"
           " employer's name replaced by 'the employer's group'")


def chart_data(src):
    """The three plotted rows at t5: TONE with Presence, TONE with Consistency, the first score (S_ref) with
    Presence; each with its 95% bootstrap interval and n, read from v1_21_verdicts.json."""
    V = src["verdicts"]
    spec = (("tone_p", ["H2_t5_Sep_Presence"]), ("tone_c", ["H3_t5_Sep_Consistency"]),
            ("sref_p", ["S_ref_replication_of_v1_20_H2", "S_ref_H2_t5"]))
    rows = []
    for key, path in spec:
        r = get(V, path)
        rows.append({"key": key, "rho": r["rho"], "lo": r["ci95"][0], "hi": r["ci95"][1], "n": r["n"],
                     "path": ["verdicts", *path]})
    return rows


def write_provenance(v, extra=None):
    PROV_OUT.parent.mkdir(parents=True, exist_ok=True)
    out = {"_note": "Every number printed in TS-BR-v1.21-r1 and its chart: name -> source file, JSON path, raw value, "
                    "format. Sources: osf/methodology/v1_21/outputs/ (v1_21_verdicts.json, stage_j_v1_21.json, "
                    "judge_outputs_frozen_v1_21.json), osf/methodology/v1_21/prereg/units_v1_21.csv, "
                    "osf/methodology/v1_21/scripts/score_v1_21.py (FLOOR_SENS). No post-lock descriptive is used.",
           "sources_sha256": {**{k: sha256(p) for k, p in SOURCES.items()}, "units": sha256(UNITS),
                              "scorer": sha256(SCORER)},
           "values": v.prov}
    if extra:
        out.update(extra)
    PROV_OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    return PROV_OUT


if __name__ == "__main__":
    v, src = load()
    for n, s in v.vals.items():
        print(f"{n:<12} {s if len(s) < 90 else s[:90] + '...'}")
    for r in chart_data(src):
        print(r)
