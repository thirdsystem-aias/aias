#!/usr/bin/env python3
"""
values_aias3.py -- the values file for the AIAS 3.0 release drafts, built ONLY from the release's locked outputs.

Every {{P:KEY}} that can be filled from a file that exists is filled here from that file, read with
`git show COMMIT:PATH` at the commits named in REF (release runs 776099b, S-Q run 779da4c, the lock 2545427 and its
anchor f19d7a1). Nothing is typed: numbers are formatted from the files (3 decimals, U+2212 minus, as
sources_aias3.py), fixed sentences are copied from the locked pre-registration's wording rules (section 6.3,
regular expressions that must match exactly once) or from the scorer's own output. Each value keeps its source
(commit, path, JSON path or regex) and, for numbers, the full-precision value.

Keys whose input does not exist yet are listed in "pending" with the reason (the AIAS 6.0 Preview's outputs, the
release data lock, build and hand-off facts, Pablo's calls). A "prelock" build shows them as visible placeholders;
a "final" build refuses them.

  python3 papers/aias_3_0/values_aias3.py [--out FILE]      # default papers/aias_3_0/values/aias_3_0_values_prelock.json
"""
import argparse
import csv
import io
import json
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import sources_aias3 as S  # noqa: E402

REF = {
    "runs": "776099b6b01ce82e43dcd836a8d9185114222af9",    # aias-3.0-scorer: calibration + dissociation (once)
    "sq": "779da4c",                                        # S-Q real run (quotes_v1_12.py --run, once)
    "lock": "2545427655a31d0a82623101e7bb5d8d3d34a1ea",    # tag aias-3-0-prereg-r1
    "anchor": "f19d7a1",                                    # anchor json written after the lock
}
CAL = "osf/aias_3_0/outputs/aias_3_0_calibration.json"
DIS = "osf/aias_3_0/outputs/aias_3_0_dissociation.json"
PROF = "osf/aias_3_0/outputs/aias_3_0_profile.csv"
INP = "osf/aias_3_0/outputs/inputs_read_aias_3_0.json"
SQREC = "osf/methodology/v1_12/sensitivity/sq_record_v1_12.json"
PRE = "osf/aias_3_0/prereg/PRE_REGISTRATION_aias_3_0.md"
AMD = "osf/aias_3_0/prereg/AMENDMENT_v0_43_coverage.md"
ANC = "osf/aias_3_0/anchor/git_anchor_aias_3_0.json"
DEV = "osf/aias_3_0/anchor/DEVIATIONS.md"
OUT_DEFAULT = HERE / "values" / "aias_3_0_values_prelock.json"
MINUS = "−"

# keys that cannot be filled tonight, and why (input that fills each; see tokens_aias3.INPUTS)
PENDING_REASON = {
    "DIS_PREVIEW_SENTENCE": "G3: the AIAS 6.0 Preview's Coverage tests (results_aias_6_0_preview.json) do not exist "
                            "until the Preview's data lock (~Fri 12/4-Sat 12/5); read at the release data lock or by "
                            "the dated addendum of pre-registration section 11.4",
    "DATA_LOCK_TAG": "tag aias-3-0-data-locked: written at the release data lock, right after the Preview's",
    "DEVIATIONS_COUNT": "count of dated entries at the data lock; DEVIATIONS Entry [next] (section 11.3, the Mac "
                        "collection that may have run beside the release runs) is being written by another lane",
    "DEPOSIT": "the release's OSF deposit receipt (outputs, data lock, paper, report) does not exist yet",
    "MONTH": "release month: set at the paper lock (planned ship ~Tue 2026-12-15)",
    "PAPER_PAGES": "page count of the paper as locked (tonight's pre-lock build is reported in the run log)",
    "REPORT_PAGES": "page count of the report as locked",
    "REPORT_CODE": "Pablo's call; catalogue convention gives TS-SY-AIAS3.0-r1 (used provisionally by the pre-lock "
                   "build)",
    "REPORT_FILE": "file name follows REPORT_CODE",
    "COVER_IMAGE": "Pablo's call: full-size 'Curved slats' file, not in the brand file's pool",
    "ABSTRACT_VERBATIM": "the paper's abstract as published (after the paper lock)",
    "PLAIN_FOUND": "drawn only from the published abstract (CLAUDE.md step 7), after the paper lock",
    "PLAIN_SHORT": "drawn only from the published abstract, after the paper lock",
    "RETEST_RHO": "not filled by rule W3 (no Coverage retest in 3.0, D2); every item using it requires RETEST_RUN",
    "RETEST_N": "not filled by rule W3 (no Coverage retest in 3.0, D2)",
    "RETEST_DAYS": "not filled by rule W3 (no Coverage retest in 3.0, D2)",
}


@lru_cache(maxsize=None)
def show(ref, path):
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{REF[ref]}:{path}"], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"cannot read {ref}:{path}: {r.stderr.strip()}")
    return r.stdout


@lru_cache(maxsize=None)
def js(ref, path):
    return json.loads(show(ref, path))


def get(ref, path, jpath):
    o = js(ref, path)
    for p in jpath:
        o = o[p]
    return o


def r3(x):
    return f"{float(x):.3f}".replace("-", MINUS)


def r1(x):
    return f"{float(x):.1f}".replace("-", MINUS)


def i0(x):
    return f"{int(x):,}"


def one(ref, path, regex):
    hits = re.findall(regex, show(ref, path), re.S)
    if len(hits) != 1:
        raise SystemExit(f"regex matched {len(hits)} times in {path}: {regex[:60]}")
    return hits[0]


class Values:
    def __init__(self):
        self.values, self.prov, self.full = {}, {}, {}

    def put(self, key, text, src, full=None):
        self.values[key] = text
        self.prov[key] = src
        if full is not None:
            self.full[key] = full

    def num(self, key, ref, path, jpath, fmt=r3):
        x = get(ref, path, jpath)
        self.put(key, fmt(x), {"commit": REF[ref], "path": path, "jpath": jpath}, x)
        return self.values[key]


def build():
    V = Values()
    src = lambda ref, path, where: {"commit": REF[ref], "path": path, "where": where}  # noqa: E731
    cp, sp = ["primary"], ["SQ"]

    # ---- lock record (anchor json at f19d7a1; tag and commit)
    V.put("PREREG_TAG", get("anchor", ANC, ["tag"]), src("anchor", ANC, ["tag"]))
    V.put("PREREG_COMMIT", get("anchor", ANC, ["commit"])[:10], src("anchor", ANC, ["commit"]))
    V.put("PREREG_DATE", get("anchor", ANC, ["lock_time_utc"])[:10], src("anchor", ANC, ["lock_time_utc"]))

    # ---- class and headlines (locked wording table, section 6.2; class from the dissociation output)
    cls = get("runs", DIS, ["CLASS", "class"])
    V.put("CLASS", cls, src("runs", DIS, ["CLASS", "class"]))
    row = one("lock", PRE, r"\n\| \*\*" + re.escape(cls) + r"\*\* \| [^|]+\| \"([^\"]+)\" \| \"([^\"]+)\" \|")
    V.put("HEADLINE", row[0], src("lock", PRE, f"section 6.2, class {cls} row, HEADLINE"))
    V.put("REPORT_HEADLINE", row[1], src("lock", PRE, f"section 6.2, class {cls} row, REPORT_HEADLINE"))
    V.put("CLASS_G3", get("runs", DIS, ["CLASS", "G3"]), src("runs", DIS, ["CLASS", "G3"]))

    # ---- calibration (I1)
    sel = get("runs", CAL, cp + ["CAL_RULE", "selected"])
    V.put("CAL_RULE", "Under the release's selected rule Cov\\* keeps Paper A's definition, scale and floor ("
          + sel["rule"].replace("*", "\\*").replace(">=", "≥") + ").",
          src("runs", CAL, cp + ["CAL_RULE", "selected", "rule"]))
    V.num("CAL_SHARE_RATED", "runs", CAL, cp + ["CAL_RULE", "selected", "share_rated_112"])
    V.num("CAL_RATED", "runs", CAL, cp + ["CAL_RULE", "selected", "rated"], i0)
    V.num("CAL_UNITS", "runs", CAL, cp + ["CAL_RULE", "selected", "units"], i0)
    V.num("CAL_SHARE_F6", "runs", CAL, cp + ["CAL_RULE", "descriptive_beside", "floor_6"])
    V.num("CAL_SHARE_F28", "runs", CAL, cp + ["CAL_RULE", "descriptive_beside", "floor_28"])
    V.num("CAL_N_CANDIDATES", "runs", CAL, cp + ["candidates"], i0)
    comp = get("runs", CAL, cp + ["composite"])
    V.put("CAL_VERDICT", comp["verdict"], src("runs", CAL, cp + ["composite", "verdict"]))
    V.put("CAL_SELECTED", comp["selected"].replace("*", "\\*"), src("runs", CAL, cp + ["composite", "selected"]))
    V.put("CAL_COMPOSITE_SENTENCE", comp["sentence"].replace("*", "\\*"),
          src("runs", CAL, cp + ["composite", "sentence"]))
    V.num("CAL_REL", "runs", CAL, cp + ["composite", "best_reliability"])
    V.num("CAL_RHO_AP", "runs", CAL, cp + ["composite", "best", "rho_A_P"])
    V.put("CAL_BEST_CANDIDATE", comp["best"]["candidate"].replace("*", "\\*"),
          src("runs", CAL, cp + ["composite", "best", "candidate"]))
    table = get("runs", CAL, cp + ["table"])
    idx = [r["candidate"] for r in table].index(comp["selected"])
    V.num("CAL_RHO_AP_SELECTED", "runs", CAL, cp + ["table", idx, "K2_3", "rho_w"])
    V.num("CAL_K1_LINE", "runs", CAL, cp + ["table", idx, "K1_3", "line"], lambda x: f"{x:.2f}")
    V.num("CAL_K2_LINE", "runs", CAL, cp + ["table", idx, "K2_3", "line"], lambda x: f"{x:.2f}")
    V.num("CAL_SEL_COV_P", "runs", CAL, cp + ["table", idx, "K1_3", "rho_Cov_P", "rho_w"])
    V.num("CAL_SEL_COV_P_N", "runs", CAL, cp + ["table", idx, "K1_3", "rho_Cov_P", "n"], i0)
    V.num("CAL_SEL_COV_C", "runs", CAL, cp + ["table", idx, "K1_3", "rho_Cov_C", "rho_w"])
    V.num("CAL_SEL_DA", "runs", CAL, cp + ["table", idx, "K3_3", "dA"], r1)
    V.num("CAL_SEL_LIMIT", "runs", CAL, cp + ["table", idx, "K3_3", "limit"], r1)
    V.num("CAL_SEL_N_SHR", "runs", CAL, cp + ["table", idx, "n_cov_rated"], i0)
    V.num("CAL_SEL_CI_LO", "runs", CAL, cp + ["table", idx, "bootstrap", "rho_A_P", "rho_w", "ci95", 0])
    V.num("CAL_SEL_CI_HI", "runs", CAL, cp + ["table", idx, "bootstrap", "rho_A_P", "rho_w", "ci95", 1])
    V.num("CAL_SEL_NONFINITE", "runs", CAL, cp + ["table", idx, "bootstrap", "rho_A_P", "stepped_up",
                                                  "dropped_nonfinite"], i0)
    nulls = [r["candidate"] for r in table if r["bootstrap"]["rho_A_P"]["stepped_up"]["ci95"] is None]
    V.put("CAL_NULL_CI_COUNT", i0(len(nulls)), src("runs", CAL, "table[*].bootstrap.rho_A_P.stepped_up.ci95 is null"))
    npass = sum(1 for r in table if r["passes_all"])
    V.put("CAL_N_PASS", i0(npass), src("runs", CAL, "table[*].passes_all"))
    sqc = get("runs", CAL, sp + ["composite"])
    V.put("CAL_SQ_SELECTED", sqc["selected"].replace("*", "\\*"), src("runs", CAL, sp + ["composite", "selected"]))
    V.num("CAL_SQ_REL", "runs", CAL, sp + ["composite", "best_reliability"])
    V.put("CAL_SQ_VERDICT", sqc["verdict"], src("runs", CAL, sp + ["composite", "verdict"]))
    V.num("CAL_AIAS2_RHO", "runs", CAL, cp + ["W1_comparison", "AIAS_2_0_rho_A_P"])
    ch = get("runs", CAL, cp + ["verdict_changes_under_sensitivities"])
    V.put("CAL_SENS_CHANGES", i0(len(ch)), src("runs", CAL, cp + ["verdict_changes_under_sensitivities"]))

    def mark(b):
        return "yes" if b else "no"
    lines = ["| Candidate | $\\rho_w$(Cov, P) | $\\rho_w$(Cov, C\\*) | K1 | $\\rho_w$(A, P) | K2 | $\\Delta A$ | K3 "
             "| Reliability | All |",
             "|:----------------------|-----:|-----:|:--:|-----:|:--:|-----:|:--:|-----:|:--:|"]
    for r in table:
        k1, k2, k3 = r["K1_3"], r["K2_3"], r["K3_3"]
        name = r["candidate"].replace("*", "\\*").replace("|", "\\|")
        if r["candidate"] == comp["selected"]:
            name = f"**{name}**"
        lines.append(f"| {name} | {r3(k1['rho_Cov_P']['rho_w'])} | {r3(k1['rho_Cov_C']['rho_w'])} | "
                     f"{mark(k1['passes'])} | {r3(k2['rho_w'])} | {mark(k2['passes'])} | {r1(k3['dA'])} | "
                     f"{mark(k3['passes'])} | {r3(r['reliability']['stepped_up'])} | {mark(r['passes_all'])} |")
    V.put("CAL_TABLE", "\n".join(lines), src("runs", CAL, cp + ["table"]))

    # ---- dissociation (I2)
    P = cp
    V.put("DIS_VERDICT", get("runs", DIS, P + ["verdicts", "H3_Cov_Joint"]),
          src("runs", DIS, P + ["verdicts", "H3_Cov_Joint"]))
    V.num("DIS_JOINT", "runs", DIS, P + ["joint", "R_adj"])
    V.num("DIS_R2", "runs", DIS, P + ["joint", "R2"])
    V.num("DIS_R2ADJ", "runs", DIS, P + ["joint", "R2_adj"])
    V.num("DIS_P", "runs", DIS, P + ["joint", "p_perm"])
    V.num("DIS_N", "runs", DIS, P + ["joint", "n"], i0)
    V.num("DIS_CATS", "runs", DIS, P + ["joint", "categories"], i0)
    V.num("DIS_RHO_P_COV", "runs", DIS, P + ["pairs", "P_Cov", "rho_w"])
    V.num("DIS_RHO_C_COV", "runs", DIS, P + ["pairs", "C_Cov", "rho_w"])
    V.num("DIS_RHO_P_C", "runs", DIS, P + ["pairs", "P_C", "rho_w"])
    V.num("DIS_JOINT_CI_HI", "runs", DIS, P + ["bootstrap", "intervals", "R_adj", "ci95", 1])
    V.num("DIS_U3_SHARE", "runs", DIS, P + ["descriptives", "D2_rated", "U3_share_of_112"])
    terc = get("runs", DIS, P + ["descriptives", "D2_rated", "by_presence_tercile"])
    V.put("DIS_TERCILES", f"{i0(terc['low']['U3'])} of {i0(terc['low']['units'])} brands in the lowest Presence "
          f"tercile, {i0(terc['middle']['U3'])} of {i0(terc['middle']['units'])} in the middle one and "
          f"{i0(terc['high']['U3'])} of {i0(terc['high']['units'])} in the highest",
          src("runs", DIS, P + ["descriptives", "D2_rated", "by_presence_tercile"]))
    sqj = get("runs", DIS, sp + ["joint"])
    V.put("DIS_SQ_SENTENCE", f"With the apostrophe read (S-Q), U3 holds {i0(sqj['n'])} brands, $R_{{adj}}$ = "
          f"{r3(sqj['R_adj'])} (one-sided permutation p = {r3(sqj['p_perm'])}) and the verdict is "
          f"{sqj['verdict']}; Presence and Coverage correlate at "
          f"{r3(get('runs', DIS, sp + ['pairs', 'P_Cov', 'rho_w']))} and Consistency and Coverage at "
          f"{r3(get('runs', DIS, sp + ['pairs', 'C_Cov', 'rho_w']))}, both "
          f"{get('runs', DIS, sp + ['verdicts', 'H3_Cov_P_U3'])}.",
          src("runs", DIS, sp + ["joint"]))

    def ci(side, k):
        lo, hi = get("runs", DIS, [side, "bootstrap", "intervals", k, "ci95"])
        return f"{r3(lo)} to {r3(hi)}"
    rows = [("H3_Cov_Joint (primary)", "Cov\\* on P and C\\* together, $R_{adj}$", ["joint"], "R_adj", "R_adj",
             ["verdicts", "H3_Cov_Joint"]),
            ("H3_Cov_P_U3", "Cov\\* with P, $\\rho_w$", ["pairs", "P_Cov"], "rho_w", "rho_Cov_P",
             ["verdicts", "H3_Cov_P_U3"]),
            ("H3_Cov_C_U3", "Cov\\* with C\\*, $\\rho_w$", ["pairs", "C_Cov"], "rho_w", "rho_Cov_C",
             ["verdicts", "H3_Cov_C_U3"]),
            ("D_PC_U3 (descriptive)", "P with C\\*, $\\rho_w$", ["pairs", "P_C"], "rho_w", "rho_P_C",
             ["pairs", "P_C", "verdict_reading"])]
    lines = ["| Test | Statistic | $n$ | Value | $p_{perm}$ | 95% interval | Verdict | S-Q value | S-Q verdict |",
             "|:-------------|:-------------------|---:|-----:|-----:|:-----------|:-----|-----:|:-----|"]
    for name, stat, path, key, cik, vpath in rows:
        a = get("runs", DIS, ["primary"] + path)
        b = get("runs", DIS, ["SQ"] + path)
        lines.append(f"| {name} | {stat} | {i0(a['n'])} | {r3(a[key])} | {r3(a['p_perm'])} | {ci('primary', cik)} | "
                     f"{get('runs', DIS, ['primary'] + vpath)} | {r3(b[key])} | {get('runs', DIS, ['SQ'] + vpath)} |")
    V.put("DIS_TABLE", "\n".join(lines), src("runs", DIS, "primary/SQ joint, pairs, bootstrap.intervals, verdicts"))

    # sensitivities of the primary joint test (never change a verdict, W9)
    sens = get("runs", DIS, P + ["sensitivities"])
    names = {"SA": "SA, without Denon", "S-COI": "S-COI, without the six COI-flagged units",
             "SB": "SB, uncentred ranks (pairwise rows)", "SD": "SD, Cov\\* from the continuity panel C3",
             "SE": "SE, Cov\\*_mid in place of Cov\\*"}
    lines = ["| Sensitivity | $n$ | Categories | $R_{adj}$ | $p_{perm}$ | Verdict |", "|:------------------|---:|---:|-----:|-----:|:-----|"]
    for k in ("SA", "S-COI", "SB", "SD", "SE"):
        j = sens[k]["dissociation"]["H3_Cov_Joint"]
        lines.append(f"| {names[k]} | {i0(j['n'])} | {i0(j['categories'])} | {r3(j['R_adj'])} | {r3(j['p_perm'])} | "
                     f"{j['verdict']} |")
    for fl in ("floor_6", "floor_28"):
        j = sens["SF"][fl]["dissociation"]["H3_Cov_Joint"]
        lab = "SF, Cov\\* floor " + fl.split("_")[1]
        lines.append(f"| {lab} | {i0(j['n'])} | {i0(j['categories'])} | "
                     f"{'n/a' if j['R_adj'] is None else r3(j['R_adj'])} | "
                     f"{'n/a' if j['p_perm'] is None else r3(j['p_perm'])} | {j['verdict']} |")
    rng = sens["SC"]["range"]
    lines.append(f"| SC, leave one category out (range) | | | {r3(rng['R_adj'][0])} to {r3(rng['R_adj'][1])} | | "
                 f"{', '.join(sorted({v['dissociation']['H3_Cov_Joint']['verdict'] for v in sens['SC']['leave_one_category_out'].values()}))} |")
    V.put("SENS_TABLE", "\n".join(lines), src("runs", DIS, P + ["sensitivities"]))
    f28 = sens["SF"]["floor_28"]["dissociation"]["H3_Cov_Joint"]
    chg = get("runs", DIS, P + ["verdict_changes_under_sensitivities"])
    V.put("SENS_SENTENCE", f"The sensitivities change no verdict (rule W9) but are reported as computed: with Cov\\* "
          f"rated only from {fl_n(sens)} mentions (SF), U3 falls to {i0(f28['n'])} brands in {i0(f28['categories'])} "
          f"categories, below the floor of the pre-registration's section 2, and H3_Cov_Joint is {f28['verdict']} "
          f"there, as are the two pairwise rows ({i0(len(chg))} label changes, all under that floor and all to "
          f"{f28['verdict']}); under S-Q the same floor leaves "
          f"{i0(get('runs', DIS, sp + ['sensitivities', 'SF', 'floor_28', 'dissociation', 'H3_Cov_Joint', 'n']))} "
          f"brands and the joint test {get('runs', DIS, sp + ['sensitivities', 'SF', 'floor_28', 'dissociation', 'H3_Cov_Joint', 'verdict'])}.",
          src("runs", DIS, P + ["verdict_changes_under_sensitivities"]))

    # bridge descriptives (D3) beside W2
    bp = get("runs", DIS, P + ["descriptives", "D3_bridge", "P"])
    bc = get("runs", DIS, P + ["descriptives", "D3_bridge", "C_star"])
    V.put("BRIDGE_DESC_SENTENCE", f"Descriptively (D3), on the {i0(bp['n'])} brands the within-category order of "
          f"Presence on the newest models follows AIAS 2.0's published Presence at $\\rho_w$ = {r3(bp['rho_w'])}, "
          f"with a mean level {r1(bp['mean_level_shift_N3_minus_t3'])} points higher on the newest models; for "
          f"Consistency, $\\rho_w$ = {r3(bc['rho_w'])} on the {i0(bc['n'])} brands rated on both panels, with no "
          f"level comparison.",
          src("runs", DIS, P + ["descriptives", "D3_bridge"]))

    # ---- fixed sentences of section 6.3 (W2, W3, W4, W5)
    V.put("CAL_BRIDGE_SENTENCE", one("lock", PRE, r"\*\*W2 Bridge sentence \(CAL_BRIDGE_SENTENCE\), fixed now because "
                                                  r"its governing verdicts exist\.\*\* \"([^\"]+)\""),
          src("lock", PRE, "section 6.3 W2"))
    V.put("RETEST_SENTENCE", one("lock", PRE, r"\*\*W3 Coverage over time \(RETEST_SENTENCE\), fixed \(D2\)\.\*\* "
                                              r"\"([^\"]+)\""), src("lock", PRE, "section 6.3 W3"))
    amd = one("lock", AMD, r"\*\*Amendment, dated (\d{4}-\d\d-\d\d):")
    V.put("PRED_AMENDMENT_DATE", amd, src("lock", AMD, "Amendment, dated"))
    w4 = one("lock", PRE, r"\*\*W4 Predictive validity \(PRED_SENTENCE\), fixed \(D3\)\.\*\* \"([^\"]+)\"")
    V.put("PRED_SENTENCE", w4.replace("[PRED_AMENDMENT_DATE]", amd), src("lock", PRE, "section 6.3 W4 + amendment date"))
    cmpv = js("sq", SQREC)["comparison"]
    same = all(x["same_label"] for x in cmpv["v1_12"] + cmpv["v1_19"]) and \
        get("runs", DIS, ["SQ_comparison", "all_labels_same"]) and get("runs", CAL, ["SQ_comparison", "all_labels_same"])
    w5 = one("lock", PRE, r"if no label changes: \"([^\"]+)\"")
    fs = js("sq", SQREC)["flips_summary"]
    by = {}
    for k, n in fs["by_substrate_brand_model"].items():
        by[k.split("|")[1]] = by.get(k.split("|")[1], 0) + n
    models = sorted({k.split("|")[2] for k in fs["by_substrate_brand_model"]})
    counts = js("sq", SQREC)["counts"]["answers"]["total"]
    tail = (f" Under that reading {i0(fs['n_cells_differ'])} brand-answer cells of the Coverage collection change, "
            f"all from not named to named ({'; '.join(f'{b} {i0(n)}' for b, n in by.items())}; models "
            f"{', '.join(models)}), out of {i0(counts)} answers that contain a typographic quote.")
    if not same:
        raise SystemExit("S-Q changed a label: W5's other branch applies; write the coding-sensitive sentences")
    V.put("APOS_SENTENCE", w5 + tail, {"commit": REF["sq"], "path": SQREC,
                                       "where": "comparison (all same_label), flips_summary, counts.answers.total; "
                                                "W5 wording from section 6.3"})
    V.put("SQ_CELLS", i0(fs["n_cells_differ"]), {"commit": REF["sq"], "path": SQREC, "where": ["flips_summary",
                                                                                               "n_cells_differ"]})
    rep = js("sq", SQREC)["reproduction"]
    r4 = lambda x: f"{float(x):.4f}"  # noqa: E731  (reproduction differences: 4 decimals, below the 0.01 tolerance)
    V.put("SQ_TOL", f"{rep['rule']['numbers_abs_diff_lt']:.2f}", {"commit": REF["sq"], "path": SQREC,
          "where": ["reproduction", "rule", "numbers_abs_diff_lt"]})
    V.put("SQ_REPRO_V112", r4(rep["v112_verdicts"]["max_abs_diff"]), {"commit": REF["sq"], "path": SQREC,
          "where": ["reproduction", "v112_verdicts", "max_abs_diff"]}, rep["v112_verdicts"]["max_abs_diff"])
    V.put("SQ_REPRO_V119", r4(rep["v119_verdicts"]["max_abs_diff"]), {"commit": REF["sq"], "path": SQREC,
          "where": ["reproduction", "v119_verdicts", "max_abs_diff"]}, rep["v119_verdicts"]["max_abs_diff"])
    gate = [x for x in cmpv["v1_12"] if x["test"].startswith("paper_A_verdict")][0]
    V.put("SQ_GATE", f"{gate['primary']} and {gate['SQ']}", {"commit": REF["sq"], "path": SQREC,
                                                             "where": "comparison.v1_12 paper_A_verdict"})
    lines = ["| Study | Test | Primary | S-Q | $\\rho_w$ primary | $\\rho_w$ S-Q |", "|:---|:----------------|:-----|:-----|-----:|-----:|"]
    for study, rows_ in (("v1.12", cmpv["v1_12"]), ("v1.19", cmpv["v1_19"])):
        for x in rows_:
            t = x["test"].split(" (")[0].replace("_", "\\_")
            word = lambda o: {True: "passed", False: "failed"}.get(o, o) if isinstance(o, bool) else str(o)  # noqa
            p_, q_ = word(x["primary"]), word(x["SQ"])
            if len(p_) > 24:                       # the H36 structure label, shortened to its first words
                p_, q_ = p_.split(" (")[0], q_.split(" (")[0]
            a = "" if x.get("rho_w_primary") is None else r3(x["rho_w_primary"])
            b = "" if x.get("rho_w_SQ") is None else r3(x["rho_w_SQ"])
            lines.append(f"| {study} | {t} | {p_} | {q_} | {a} | {b} |")
    V.put("SQ_TABLE", "\n".join(lines), {"commit": REF["sq"], "path": SQREC, "where": "comparison"})

    # ---- deviations (entries on record at the runs commit; the next one is a placeholder for the coordinator)
    heads = re.findall(r"(?m)^## Entry (\d+) \(([^)]*?)(?:;|\))", show("runs", DEV))
    V.put("DEVIATIONS_LIST", "; ".join(f"Entry {n} ({w.split(',')[0]})" for n, w in heads),
          src("runs", DEV, "## Entry headings"))
    V.put("DEVIATIONS_NEXT", "DEVIATIONS Entry [next]", {"note": "placeholder reference; the coordinator fills it "
                                                                 "(section 11.3: a Mac collection possibly running "
                                                                 "beside the release runs)"})

    # ---- figures (built by build_charts_aias3.py from the two outputs)
    V.put("FIG_CALIBRATION", "![Rank correlation $\\rho_w$(A, P) of each of the eight candidate combined scores with "
          "Presence over all brands, with bootstrap intervals; vertical line: the K2 limit; open marker: a candidate "
          "that fails a constraint. Source: release calibration output.](../../reports/figs/aias3/fig_01_calibration"
          ".pdf){#fig:cal width=94%}", src("runs", CAL, "table[*].K2_3, bootstrap"))
    V.put("FIG_DISSOCIATION", "![The release's tests on the brands rated on all three scores (U3): $R_{adj}$ of Cov\\* "
          "on Presence and Consistency together and the three pairwise $\\rho_w$, with bootstrap intervals, primary "
          "coding and S-Q; shaded: separate at or below the lower band. Source: release dissociation output.]"
          "(../../reports/figs/aias3/fig_02_dissociation.pdf){#fig:dis width=94%}",
          src("runs", DIS, "primary/SQ joint, pairs, bootstrap"))

    pending = {k: PENDING_REASON[k] for k in PENDING_REASON}
    return {"synthetic": False, "status": "prelock (built from the release outputs at 776099b and the S-Q run at "
                                          "779da4c; not the data lock)",
            "values": V.values, "provenance": V.prov, "full_precision": V.full, "pending": pending,
            "flags": {"RETEST_RUN": False, "PRED_RESULT": False,
                      "COMPOSITE_ADOPTED": bool(comp["adopted"])},
            "refs": REF}


def fl_n(sens):
    """The upper floor of sensitivity SF, read from the output's own key name ("floor_NN")."""
    ks = sorted((int(k.split("_")[1]) for k in sens["SF"] if k.startswith("floor_")))
    return str(ks[-1])


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=OUT_DEFAULT)
    a = ap.parse_args(argv)
    d = build()
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {a.out}: {len(d['values'])} values, {len(d['pending'])} pending")
    return 0


if __name__ == "__main__":
    sys.exit(main())
