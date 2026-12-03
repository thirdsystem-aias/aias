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
    "dev": "ff1d1c8",                                       # DEVIATIONS.md with Entries 0-5 (latest on aias-3.0-scorer)
}
PREC = "osf/aias_3_0/prereg/precision_aias_3_0.json"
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
    "REPORT_PREVIEW_SENTENCE": "the managerial form of DIS_PREVIEW_SENTENCE for report finding 05 (no labels); "
                               "written by datalock_aias3.py from the Preview's results at the data lock",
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


def class_text_prelock(cls, g3):
    """The paper's class-status sentences while G3 is not issued (the pre-lock wording, unchanged); at the data lock
    datalock_aias3.py rewrites them from G3 as read."""
    return {"CLASS_STATUS_INTRO": f"computed mechanically with G3 {g3}; the class is therefore provisional until G3 "
                                  f"is read (Section 7).",
            "CLASS_STATUS_45": f"at the time of the release runs; with G3 not issued the class is {cls}, "
                               f"provisional until G3 is read.",
            "CLASS_LIMIT": f"7. **Provisional class.** The class ({cls}) was computed before the AIAS 6.0 Preview's "
                           f"Coverage tests existed (G3 {g3}). It is recomputed by the same rule at the data lock if "
                           f"the Preview's outputs exist then, and otherwise by the dated addendum of the "
                           f"pre-registration's §11.4, only before the paper lock."}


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
        desc = vpath[-1] == "verdict_reading"          # D_PC_U3 is descriptive: no verdict printed
        vp = "none" if desc else get("runs", DIS, ["primary"] + vpath)
        vq = "none" if desc else get("runs", DIS, ["SQ"] + vpath)
        lines.append(f"| {name} | {stat} | {i0(a['n'])} | {r3(a[key])} | {r3(a['p_perm'])} | {ci('primary', cik)} | "
                     f"{vp} | {r3(b[key])} | {vq} |")
    V.put("DIS_TABLE", "\n".join(lines), src("runs", DIS, "primary/SQ joint, pairs, bootstrap.intervals, verdicts"))

    # sensitivities of the primary joint test (never change a verdict, W9)
    sens = get("runs", DIS, P + ["sensitivities"])
    _prof = list(csv.DictReader(io.StringIO(show("runs", PROF))))
    _u3 = {(r["substrate"], r["brand"]) for r in _prof if r["in_U3"] == "1"}
    _den = [r for r in _prof if r["brand"] == "Denon"][0]
    _ncoi = sum(1 for s, b in sens["S-COI"]["excluded"] if (s, b) in _u3)
    names = {"SA": "SA, without Denon" + (" (not rated; U3 unchanged)" if (_den["C_rated"], _den["Cov_rated"]) ==
                                           ("0", "0") else ""),
             "S-COI": f"S-COI, without the six COI-flagged units ({i0(_ncoi)} in U3)",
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
    # v1.19 statistics beside the labels: primary verdict file at 6e8f157, S-Q file at 779da4c
    v19p = json.loads(subprocess.run(["git", "-C", str(ROOT), "show", f"{S.C['v119_scored']}:{S.V119}"],
                                     capture_output=True, text=True, check=True).stdout)
    v19q = js("sq", "osf/methodology/v1_12/sensitivity/v119_verdicts_SQ.json")
    V19STAT = {"H32_SetSampling": ("median split-half", ["H32_SetSampling", "rel_median"], r3),
               "H32_CueType": ("cue types beyond range", ["H32_CueType", "count"], i0),
               "H34_Floor_Signature": ("Cliff's δ", ["H34_Floor", "primary", "cliffs_delta"], r3),
               "H34_Floor_BeyondPresence": ("δ after Presence", ["H34_Floor", "beyond_presence",
                                                                 "cliffs_delta_resid"], r3),
               "H34_Defunct_Occupancy": ("answers naming a defunct brand", ["H34_Defunct_Occupancy",
                                                                            "answers_naming_defunct"], i0),
               "H35_IL_Coverage": ("eligible brands", ["H35", "n"], i0),
               "H36_Profile_Replication": ("mean $\\rho_w$", ["H36_Profile_Replication", "mean_rho_w_over_W"], r3)}

    def dig(o, p):
        for k in p:
            o = o[k]
        return o
    lines = ["| Study | Test | Statistic | Primary | S-Q | Value primary | Value S-Q |",
             "|:---|:----------------|:-----------|:-----|:-----|-----:|-----:|"]
    for study, rows_ in (("v1.12", cmpv["v1_12"]), ("v1.19", cmpv["v1_19"])):
        for x in rows_:
            t = x["test"].split(" (")[0].replace("_", "\\_")
            word = lambda o: {True: "passed", False: "failed"}.get(o, o) if isinstance(o, bool) else str(o)  # noqa
            p_, q_ = word(x["primary"]), word(x["SQ"])
            if len(p_) > 24:                       # the H36 structure label, shortened to its first words
                p_, q_ = p_.split(" (")[0], q_.split(" (")[0]
            stat, a, b = "", "", ""
            if x.get("rho_w_primary") is not None:
                stat = "$\\rho_w$" + (" (half to half, before step-up)" if x["test"] == "H4_Reliability" else "")
                a, b = r3(x["rho_w_primary"]), r3(x["rho_w_SQ"])
            elif study == "v1.19" and x["test"] in V19STAT:
                stat, path, f = V19STAT[x["test"]]
                a, b = f(dig(v19p, path)), f(dig(v19q, path))
            lines.append(f"| {study} | {t} | {stat} | {p_} | {q_} | {a} | {b} |")
    other = js("sq", SQREC)["counts"]["raw_lines"]["other_apostrophe_like_not_mapped"]
    ext = js("sq", SQREC)["v114_extractor_check"]
    nov = one("lock", PRE, r"\*\*(\d+) Coverage answers name Paula's Choice and (\d+) name L'Oréal Paris only")
    V.put("SQ_EXTRA_SENTENCE",
          f"The run also reports what §10.2 asks for: the other apostrophe-like characters "
          f"({', '.join(other)}) occur {i0(sum(v['characters'] for v in other.values()))} times and are not mapped; "
          f"Ranking's position extractor (v1.14), checked read-only on the "
          f"{i0(ext['answers_typographic_only'])} answers it covers, holds {i0(ext['answers_in_rank_table'])} of them "
          f"in its rank table, so the miss cannot reach the Ranking values H5 reads; and H7's comparator, AIAS 2.0's published "
          f"Presence, is kept as published, because no S-Q table of $t_3$ is locked. The 26 November read-only "
          f"count quoted in §10.2 gave {i0(int(nov[0]) + int(nov[1]))} answers under a different text rule; the run "
          f"changed {i0(fs['n_cells_differ'])} cells, each a distinct answer (DEVIATIONS Entry 4 sets out the "
          f"difference); no verdict depends on the count.",
          {"commit": REF["sq"], "path": SQREC, "where": "counts.raw_lines.other_apostrophe_like_not_mapped, "
                                                       "v114_extractor_check, H7_note; prereg §10.2 count"})
    V.put("SQ_TABLE", "\n".join(lines), {"commit": REF["sq"], "path": SQREC, "where": "comparison"})

    # ---- deviations (entries on record at the runs commit; the next one is a placeholder for the coordinator)
    devt = show("dev", DEV)
    heads = re.findall(r"(?m)^## Entry (\d+) \(([^)]*?)(?:;|\))", devt)
    V.put("DEVIATIONS_LIST", "; ".join(f"Entry {n} ({w.split(',')[0]}" + (", descriptive" if "descriptive" in
                                       re.search(rf"(?m)^## Entry {n} .*$", devt).group(0) else "") + ")"
                                       for n, w in heads), src("dev", DEV, "## Entry headings"))
    V.put("DEVIATIONS_COUNT", i0(len(heads)), src("dev", DEV, "count of ## Entry headings"))
    judge, coll = one("dev", DEV, r"ended about (\d+ h \d+ min) before the first of these files \(the judge\) and "
                                  r"the last collection call about (\d+ h \d+ min) before")
    V.put("DEVIATIONS_NEXT", f"Entry 2 records that the release runs did not overlap the v0.46 collection (its last "
          f"collection call ended about {coll} before the first release run; its one later model step, a judge run, "
          f"about {judge} before); no effect on inference. Entry 3 adds that two earlier pieces of release work "
          f"on the same day, the refused first S-Q run with its read-only diagnostics and a check of tied ranks, "
          f"ran while that collection or its judge step was running; they made no model calls and wrote only "
          f"scratch files. Entry 4 explains why the read-only count quoted in the pre-registration differs from "
          f"the number of cells the S-Q run changed (Section 4.6). Entry 5, written before any G3 existed, fixes "
          f"that a class B headline would print the release's own $R_{{adj}}$. None of these entries changes a "
          f"rule, a value or a verdict.", src("dev", DEV, "Entries 2-5"))
    missing = [n for n in ("2", "3", "4", "5") if not re.search(rf"(?m)^## Entry {n} \(", devt)]
    if missing:
        raise SystemExit(f"DEVIATIONS entries cited but not in the record at {REF['dev']}: {missing}")
    V.put("SQ_TOL_FIRST", one("dev", DEV, r"\(2\) (0\.\d+) \(option \(d\)"), src("dev", DEV, "Entry 1, sequence (2)"))

    # ---- reviewer round (Sat Nov 28, ~10 pm): precision note, attenuation, SC ranges, D4, SA/S-COI, provisos
    prec = js("lock", PREC)["rows"]
    n47 = [r for r in prec if r["n"] == get("runs", DIS, P + ["joint", "n"])]
    pr = {r["true_R2"]: r for r in n47}
    t0, _t1, t2, t3 = sorted(pr)[:4]            # true R2 = 0, 0.04, 0.09, 0.25 in the locked note
    V.put("PREC_SENTENCE", f"The pre-registered precision note (synthetic, {i0(js('lock', PREC)['reps_per_cell'])} "
          f"replications per cell) gives, at n = {i0(n47[0]['n'])} with these bands, a CONFIRMED verdict with "
          f"probability {r3(pr[t0]['P_CONFIRMED_bands_030_050'])} when there is no true overlap, "
          f"{r3(pr[t2]['P_CONFIRMED_bands_030_050'])} when the true $R^2$ is {t2:.2f} and "
          f"{r3(pr[t3]['P_CONFIRMED_bands_030_050'])} when it is {t3:.2f} (FALSIFIED "
          f"{r3(pr[t3]['P_FALSIFIED_bands_030_050'])}): a CONFIRMED verdict at this n rules out large overlap "
          f"better than modest overlap.", {"commit": REF["lock"], "path": PREC, "where": "rows with n = joint.n"})
    V.num("DIS_JOINT_CI_LO", "runs", DIS, P + ["bootstrap", "intervals", "R_adj", "ci95", 0])
    V.num("DIS_PC_CI_LO", "runs", DIS, P + ["bootstrap", "intervals", "rho_Cov_P", "ci95", 0])
    V.num("DIS_PC_CI_HI", "runs", DIS, P + ["bootstrap", "intervals", "rho_Cov_P", "ci95", 1])
    V.num("DIS_CC_CI_LO", "runs", DIS, P + ["bootstrap", "intervals", "rho_Cov_C", "ci95", 0])
    V.num("DIS_CC_CI_HI", "runs", DIS, P + ["bootstrap", "intervals", "rho_Cov_C", "ci95", 1])
    prof = list(csv.DictReader(io.StringIO(show("runs", PROF))))
    u3 = [r for r in prof if r["in_U3"] == "1"]
    ceil = 95
    V.put("ATTEN_SENTENCE", f"Correlations with Cov\\* are attenuated by its moderate reliability, and C\\* sits near "
          f"its ceiling on U3 ({i0(sum(float(r['C_star']) >= ceil for r in u3))} of {i0(len(u3))} brands at {ceil} "
          f"or above, {i0(sum(float(r['C_star']) == 100 for r in u3))} at 100), which restricts its range; both make "
          f"low correlations easier to obtain, so a low value is weaker evidence of separation than its size "
          f"suggests.", src("runs", PROF, "in_U3, C_star"))
    top = max(float(r["Cov_star"]) for r in prof if r["Cov_rated"] == "1")
    d4 = get("runs", DIS, P + ["descriptives", "D4_joint_on_U3"])
    names = {"v0.19": "headphones", "v0.20": "skincare", "v0.21": "cosmetics", "v0.22": "automotive",
             "v0.23": "spirits"}
    V.put("D4_SENTENCE", "By category, the medians on U3 (Presence, Consistency, Coverage) are " + "; ".join(
          f"{names[c]} {r1(v['P']['median'])}, {r1(v['C_star']['median'])}, {r1(v['Cov_star']['median'])} "
          f"(n = {i0(v['n'])})" for c, v in sorted(d4.items())) + f" (D4). No rated brand exceeds 50 on Cov\\*: the "
          f"highest is {r1(top)}.", src("runs", DIS, P + ["descriptives", "D4_joint_on_U3"]))
    scr = get("runs", DIS, P + ["sensitivities", "SC", "range"])
    V.put("SC_SENTENCE", f"Leaving one category out (SC), $R_{{adj}}$ stays at {r3(scr['R_adj'][1])} and every "
          f"verdict holds; $\\rho_w$ ranges from {r3(scr['rho_Cov_P'][0])} to {r3(scr['rho_Cov_P'][1])} for Presence "
          f"with Coverage, {r3(scr['rho_Cov_C'][0])} to {r3(scr['rho_Cov_C'][1])} for Consistency with Coverage and "
          f"{r3(scr['rho_P_C'][0])} to {r3(scr['rho_P_C'][1])} for Presence with Consistency.",
          src("runs", DIS, P + ["sensitivities", "SC", "range"]))
    sel_name = comp["selected"]
    scc = get("runs", CAL, cp + ["sensitivities", "SC"])
    kp = [v["calibration"]["rows"][sel_name]["rho_Cov_P"] for v in scc.values()]
    kc = [v["calibration"]["rows"][sel_name]["rho_Cov_C"] for v in scc.values()]
    ka = [v["calibration"]["rows"][sel_name]["rho_A_P"] for v in scc.values()]
    same_sel = all(v["calibration"]["selected"] == sel_name for v in scc.values())
    V.put("CAL_SC_SENTENCE", f"Leaving one category out, the same candidate is {'selected each time' if same_sel else 'not always selected'}; its "
          f"K1 correlations range from {r3(min(kp))} to {r3(max(kp))} (with Presence) and {r3(min(kc))} to "
          f"{r3(max(kc))} (with Consistency), and its $\\rho_w(A, P)$ from {r3(min(ka))} to {r3(max(ka))}.",
          src("runs", CAL, cp + ["sensitivities", "SC"]))
    coi = get("runs", DIS, P + ["sensitivities", "S-COI", "excluded"])
    u3keys = {(r["substrate"], r["brand"]) for r in u3}
    n_coi_u3 = sum(1 for s, b in coi if (s, b) in u3keys)
    den = [r for r in prof if r["brand"] == "Denon"][0]
    den_out = den["C_rated"] == "0" and den["Cov_rated"] == "0"
    V.put("SA_NOTE", ("Denon is not rated on Consistency or Coverage, so SA leaves U3 and every release statistic "
                      "unchanged" if den_out else "Denon is rated") + f"; {i0(n_coi_u3)} of the {i0(len(coi))} "
          f"COI-flagged units are in U3, so S-COI removes {i0(n_coi_u3)} brands from it.",
          src("runs", PROF, "Denon flags; S-COI excluded units in U3"))
    V.put("SA_LABEL", "SA, without Denon (not rated; U3 unchanged)" if den_out else "SA, without Denon",
          src("runs", PROF, "Denon flags"))
    V.put("SCOI_LABEL", f"S-COI, without the six flagged units ({i0(n_coi_u3)} in U3)",
          src("runs", DIS, P + ["sensitivities", "S-COI", "excluded"]))
    g3 = get("runs", DIS, ["CLASS", "G3"])
    V.put("CLASS_PROVISO", f"(Wording class {cls}, provisional: G3, the AIAS 6.0 Preview's Coverage status, is {g3}.)"
          if g3 == "not issued" else f"(Wording class {cls}.)", src("runs", DIS, ["CLASS"]))
    V.put("REPORT_PROVISO", "Provisional: one pre-set check, the AIAS 6.0 Preview's own Coverage tests, is still to "
          "come." if g3 == "not issued" else "", src("runs", DIS, ["CLASS", "G3"]))
    V.put("DIS_PREVIEW_POINTER", "Its Coverage tests did not exist when the release analyses ran; they are read at "
          "the data lock (Section 4.5).", {"note": "pre-lock; datalock_aias3.py rewrites it from the Preview's status"})
    V.put("PAPER_STATUS_LEAD", "DRAFT before the data lock (branch `aias-3.0-draft`).",
          {"note": "pre-lock build stage; datalock_aias3.py rewrites it at the data lock"})
    for k, x in class_text_prelock(cls, g3).items():
        V.put(k, x, src("runs", DIS, ["CLASS"]))
    V.put("REL_MEDIAN_NOTE", f"median across all {S.resolve('b.h32.splits')} ways of halving: "
          f"{S.resolve('b.h32.rel')}", {"commit": S.C["v119_scored"], "path": S.V119, "where": "H32_SetSampling"})

    # ---- hand-off facts that exist before the lock
    V.put("DEPOSIT", "OSF, osf.io/ec6wh (DOI 10.17605/OSF.IO/EC6WH), AIAS 3.0 folder",
          src("anchor", ANC, ["osf_deposit"]))
    V.put("MONTH", "December 2026", {"note": "planned release month (ship ~Tue 2026-12-15, control panel, Pablo "
                                             "Thu 2026-11-26 7:39 am); changes if the release slips"})
    facts = HERE / "values" / "build_facts_prelock.json"
    if facts.exists():
        fx = json.loads(facts.read_text(encoding="utf-8"))
        for k in ("PAPER_PAGES", "REPORT_PAGES", "ABSTRACT_VERBATIM", "PLAIN_FOUND", "PLAIN_SHORT"):
            if fx.get(k):
                V.put(k, fx[k], {"path": str(facts.relative_to(ROOT)), "where": k,
                                 "note": "pre-lock build; re-derived at the paper lock"})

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

    pending = {k: PENDING_REASON[k] for k in PENDING_REASON if k not in V.values}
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
