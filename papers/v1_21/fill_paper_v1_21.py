#!/usr/bin/env python3
"""
fill_paper_v1_21.py - fills papers/v1_21/v1_21_paper_template.md from v1.21's output files only.

Every number in the paper comes from one of these files (recorded with its SHA-256 in the provenance file):
  <scored>/v1_21_verdicts.json          Stage C (score_v1_21.py --stage C)
  <scored>/stage_j_v1_21.json           Stage J
  <t5>/outputs/judge_outputs_frozen_v1_21.json and <t5>/data/judge_raw_v1_21.jsonl   the frozen judge record
  [paperB JSON]                         Paper B's V0-V3 results when they exist; without it the paper takes the
                                        "labels on hold" path (v1.21 section 11)
Fixed texts are read from the locked pre-registration at tag v1.21-prereg-r1 (git show): the conflict-of-interest
paragraph and the agency-work sentence (section 17, verbatim), the AI-use statement, the lock date; the OSF deposit
from anchor/git_anchor_v1_21.json at the tag. A synthetic input (a "SYNTHETIC" key in the verdicts) makes the
provenance synthetic, which makes scripts/build_paper_v1_21.py require a watermark.

Usage:
  python3 papers/v1_21/fill_paper_v1_21.py --scored DIR --t5-dir DIR [--paperB FILE] --out FILE.md
  python3 papers/v1_21/fill_paper_v1_21.py --run-dir REHEARSAL_OUT --out FILE.md     (rehearsal layout)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ROOT = HERE.parents[1]
TEMPLATE = HERE / "v1_21_paper_template.md"
TAG = "v1.21-prereg-r1"
PREREG = "osf/methodology/v1_21/prereg/PRE_REGISTRATION_v1_21.md"
ANCHOR = "osf/methodology/v1_21/anchor/git_anchor_v1_21.json"
SEC_LABEL = {"CONTRAST": "CONTRAST (plain within-answer contrast)", "S_ref": "S_ref (v1.11's S, the failed measure)",
             "S_cat": "S_cat (S_ref centred on its category)", "S_res": "S_res (out-of-sample residual on $P$)",
             "TONE_NV": "TONE_NV (evaluative pairs only)"}


def sha(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(*a) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, check=True).stdout


def f3(x) -> str:
    return "n/a" if x is None or (isinstance(x, float) and x != x) else f"{x:.3f}"


def fp(p) -> str:
    """A permutation p-value with its relation sign: '< 0.001' below 0.001, else '= 0.xxx'."""
    if p is None or (isinstance(p, float) and p != p):
        return "= n/a"
    return "< 0.001" if p < 0.001 else f"= {p:.3f}"


def ci(d) -> str:
    c = d.get("ci95")
    return f" [{f3(c[0])}, {f3(c[1])}]" if c and None not in c else ""


def usd(x) -> str:
    return f"US\\${x:,.2f}"


def locked_texts() -> dict:
    pre = git("show", f"{TAG}:{PREREG}")
    coi = re.search(r'Quoted text: "(.*?)"\n', pre, re.S).group(1)
    agency = re.search(r'^Agency work \(.*?\): "(.*?)"\s*$', pre, re.M | re.S).group(1)
    ai = re.search(r"## Use of AI tools \{-\}\n\n(.*?)\n", pre, re.S).group(1)
    lock = re.search(r"LOCKED, \w+ (\d{4})-(\d{2})-(\d{2})", pre)
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
              "November", "December"]
    anchor = json.loads(git("show", f"{TAG}:{ANCHOR}")) if ANCHOR in git("ls-tree", "-r", "--name-only", TAG) \
        else json.loads((ROOT / ANCHOR).read_text(encoding="utf-8"))
    return {"COI_TEXT": coi, "AGENCY_TEXT": agency, "AI_USE_TEXT": ai,
            "LOCK_DATE": f"{int(lock.group(3))} {months[int(lock.group(2)) - 1]} {lock.group(1)}",
            "PREREG_COMMIT": git("rev-parse", f"{TAG}^{{commit}}").strip()[:12],
            "OSF_DEPOSIT": (re.search(r"https?://[^\s(]+", str(anchor.get("osf_deposit", ""))) or
                            re.search(r".*", "not recorded")).group(0)}


def hyp_rows(d: dict) -> str:
    V = d["VERDICTS"]
    before = d.get("verdicts_before_noise_guard", {})

    def verdict(h):
        v = V[h]
        return v + (f" (noise guard; {before[h]} before)" if before.get(h) and before[h] != v else "")
    h1 = d["H1_t5_Judge_Agreement"]
    br = h1.get("brand_rho") or {}
    rows = [f"| H1_t5 | $\\alpha$ = {f3(h1.get('alpha_ordinal'))} ({h1.get('windows_judged_by_both') or 0:,} windows); "
            f"brand $\\rho_w$ = {f3(br.get('rho'))}{ci(br)} | {br.get('n', '')} | {verdict('H1_t5')} |"]
    for h, key, lab in (("H2_t5", "H2_t5_Sep_Presence", "with $P$"), ("H3_t5", "H3_t5_Sep_Consistency", "with $C^*$")):
        r = d[key]
        rows.append(f"| {h} | $\\lvert\\rho_w\\rvert$ {lab} = {f3(r.get('abs_rho'))}; $\\rho_w$ = {f3(r.get('rho'))}{ci(r)} "
                    f"| {r.get('n', '')} | {verdict(h)} |")
    r = d["H4_Retest_t4_t5"]
    rows.append(f"| H4 | $\\rho_w$ = {f3(r.get('rho'))}{ci(r)}; $p_{{perm}}$ {fp(r.get('p_perm'))}, "
                f"$p_{{shuffle}}$ {fp(r.get('p_shuffle'))} | {r.get('n', '')} | {verdict('H4')} |")
    r = d["H5_t4_Sep_Presence"]
    rows.append(f"| H5_t4 | $\\lvert\\rho_w\\rvert$ with $P$ at $t_4$ = {f3(r.get('abs_rho'))}{ci(r)} | {r.get('n', '')} "
                f"| {verdict('H5_t4')} |")
    r = d["H6_t5_Naming_Frequency"]
    rows.append(f"| H6_t5 | $\\lvert\\rho_w\\rvert$ with $n_{{named}}$ = {f3(r.get('abs_rho'))}{ci(r)} | {r.get('n', '')} "
                f"| {verdict('H6_t5')} |")
    r = d["H7_t5_Self_Preference"]
    rows.append(f"| H7_t5 | $\\Delta$ = {f3(r.get('delta_points'))} points | {r.get('n_own_provider', 0) + r.get('n_other', 0):,} "
                f"| {verdict('H7_t5')} |")
    return "\n".join(rows)


def sec_rows(d: dict) -> str:
    out = []
    for k in ("CONTRAST", "S_ref", "S_cat", "S_res", "TONE_NV"):
        s = d["secondaries"][k]
        h4 = s["H4"]
        h4s = f3(h4.get("rho")) if isinstance(h4, dict) else "not defined"
        out.append(f"| {SEC_LABEL[k]} | {f3(s['H2_t5'].get('abs_rho'))} | {f3(s['H3_t5'].get('abs_rho'))} | {h4s} |")
    return "\n".join(out)


def judge_text(fz: dict, raw_recs: list, sj: dict) -> tuple:
    att = Counter(int(r.get("attempt") or 1) for r in raw_recs)     # attempt is 1-based in v1.11's record
    retries = sum(c for a, c in att.items() if a > 1)
    errored = sum(1 for r in raw_recs if r.get("status") != "ok")
    jf = sj["JUDGE_FAIL_check"]
    sc = sj["self_consistency"]["t5"]
    desc = sj["descriptives"]["t5"]["per_category"]
    pairs = sum(c["pairs"] for c in desc.values())
    tied = sum(c["pairs"] * c["tied_pair_share"] for c in desc.values()) / pairs if pairs else float("nan")
    n_ans2 = sum(c["answers_ge2_valid_brands"] for c in desc.values())
    rated = sum(c["rated_TONE"] for c in desc.values())
    brands = sum(c["brands"] for c in desc.values())
    served = ", ".join(f"{m} {n:,}" for m, n in sorted(fz["served_models"].items(), key=lambda x: str(x[0]))
                       if m not in (None, "None"))
    rtxt = ("no call needed a retry and no batch item came back errored" if retries == 0 and errored == 0 else
            f"{retries:,} further calls were retries after an invalid reply or an errored batch item ({errored:,} errored items)")
    txt = (f"U0 built {fz['units_n']} windows from the certified mention record. The judge run sent "
           f"{fz['jobs_planned']:,} planned calls (every window to J1 and J2, plus the 5% self-consistency repeat) in "
           f"batches; {rtxt}, for {fz['records']:,} stored records and a "
           f"recorded spend of {usd(fz['spend_usd'])} against the US\\$100 cap. "
           f"Replies by served model: {served}. The share of judge failures stayed at or below 2% in every category for both "
           f"judges (largest share {f3(max(jf_v for jf_v in _shares(jf)))})."
           if not jf.get("halt") else "")
    txt += (f" Self-consistency on the repeat sample: exact agreement {f3(sc['J1']['exact_valence_agreement'])} for "
            f"J1 ($n$ = {sc['J1']['n']}) and {f3(sc['J2']['exact_valence_agreement'])} for J2 ($n$ = {sc['J2']['n']}). "
            f"{n_ans2:,} answers had valid J1 judgements for at least two brands and gave {pairs:,} comparisons; "
            f"{rated} of {brands} brands were rated on TONE.")
    return txt, f"{100 * tied:.0f}%"


def _shares(jf: dict):
    out = []

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ("share", "fail_share") and isinstance(v, (int, float)):
                    out.append(float(v))
                else:
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(jf)
    return out or [0.0]


def outcome_rows(fz: dict) -> str:
    rows = []
    for k, c in fz["outcomes"].items():
        valid, fail = c.get("VALID", c.get("valid", 0)), c.get("JUDGE_FAIL", 0)
        other = sum(v for s, v in c.items() if s not in ("VALID", "valid", "JUDGE_FAIL"))
        rows.append(f"| {k} | {valid:,} | {fail:,} | {other:,} |")
    return "\n".join(rows)


def results_text(d: dict) -> str:
    V = d["VERDICTS"]
    h1, h2, h3, h4 = (d[k] for k in ("H1_t5_Judge_Agreement", "H2_t5_Sep_Presence", "H3_t5_Sep_Consistency",
                                      "H4_Retest_t4_t5"))
    return (f"The two judges agreed at ordinal $\\alpha$ = {f3(h1.get('alpha_ordinal'))} over "
            f"{h1.get('windows_judged_by_both'):,} windows, and the brand order of TONE under J1 and J2 correlated at "
            f"$\\rho_w$ = {f3((h1.get('brand_rho') or {}).get('rho'))} (H1_t5: {V['H1_t5']}). Within category, TONE "
            f"correlated with Presence at $\\rho_w$ = {f3(h2.get('rho'))} (H2_t5: {V['H2_t5']}) and with Consistency "
            f"at {f3(h3.get('rho'))} (H3_t5: {V['H3_t5']}). The retest correlation of the brand order from $t_4$ to "
            f"$t_5$ was $\\rho_w$ = {f3(h4.get('rho'))}, against a within-answer shuffle null whose mean was "
            f"{f3(h4.get('shuffled_mean_rho'))} (H4: {V['H4']}).")


def abstract_result(d: dict) -> str:
    V, g = d["VERDICTS"], d["GATE"]
    h2, h3 = d["H2_t5_Sep_Presence"], d["H3_t5_Sep_Consistency"]
    core = (f"the judges agreed (H1_t5: {V['H1_t5']}); TONE's within-category correlation with Presence was "
            f"{f3(h2.get('rho'))} (H2_t5: {V['H2_t5']}), with Consistency {f3(h3.get('rho'))} (H3_t5: {V['H3_t5']}), "
            f"and its brand order "
            f"from $t_4$ to $t_5$ gave H4: {V['H4']}. ")
    if g == "PASS":
        return core + "The gate is PASS: TONE may be reported as the AIAS Sentiment component."
    return (core + f"The gate is {g}: Sentiment is reported as not separable from Presence and is not a separate "
            "AIAS component. This was the last Sentiment redesign.")


def checks_text(d: dict, sj: dict) -> str:
    c = d["checks"]
    mq6, mq7, mq9 = c["MQ6_positive_control_rho_w_n_named_P_S0_t5"], c["MQ7_negative_control"], c["MQ9_identification"]
    pr = sj["precision_at_realised_n"]
    prs = ", ".join(f"{v:.2f} at {k}" for k, v in pr["P_abs_rho_le_0.30"].items())
    rep = d["S_ref_replication_of_v1_20_H2"]
    v120 = rep.get("v1_20_H2_per_wave") or {}
    pw = v120.get("per_wave") or {}
    v120s = ", ".join(f"{w} {f3(x['rho'])}" for w, x in sorted(pw.items())) or "not available"
    return (f"**Checks.** The positive control shows the gate can see overlap: naming frequency correlated with "
            f"Presence at $\\rho_w$ = {f3(mq6.get('rho'))} (MQ6). The mean retest correlation under the within-answer "
            f"shuffle was {f3(mq7['shuffled_mean_rho'])}, against a flag at 0.20 (MQ7: "
            f"{'flagged' if mq7['flag_list_composition_driven'] else 'not flagged'}). Units at the rating floor outside "
            f"the main comparison component: {mq9['t5']['outside_main_component']} at $t_5$ and "
            f"{mq9['t4']['outside_main_component']} at $t_4$ (MQ9). S_cat reproduced S_ref's correlations exactly "
            f"(identity check: {'passed' if c['Identity_S_cat_equals_S_ref']['passes'] else 'FAILED'}). At the "
            f"realised $n$ of {pr['n']} rated units, the probability of observing $\\lvert\\hat\\rho\\rvert \\le 0.30$ "
            f"is {prs} (true $\\rho$). The failed measure, re-measured on the new wave, gave "
            f"$\\rho_w$(S_ref, $P$) = {f3(rep['S_ref_H2_t5'].get('rho'))} at $t_5$, beside v1.20's {v120s}.")


def sens_text(d: dict, denon_absent: bool = False) -> str:
    ch = d["sensitivity_verdict_changes"]
    n = len(d["sensitivities"])
    # r2: SD equals the primary by construction when no t5 unit names Denon (checked on the unit table by the filler)
    sd = d["sensitivities"].get("SD_without_Denon", {}).get("H2_t5_Sep_Presence", {})
    sd_txt = (" Denon is not among the brands named at $t_5$, so SD equals the primary analysis by construction."
              if denon_absent and sd.get("rho") == d["H2_t5_Sep_Presence"]["rho"] else "")
    if not ch:
        return f"**Sensitivities.** None of the {n} pre-registered sensitivities changed a verdict or the gate.{sd_txt}"
    items = "; ".join(f"under {c['sensitivity']}, {c['hypothesis']} reads {c['under_sensitivity']} "
                      f"({c['primary']} in the primary)" for c in ch)
    return (f"**Sensitivities.** Of {n} pre-registered sensitivities, these read differently: {items}. "
            f"A sensitivity never changes a verdict or the gate (v1.21 §10).{sd_txt}")


def paper_b_text(pb) -> tuple:
    if not pb or pb.get("status", "").startswith("not run"):
        return ("Paper B collects students' human labels of judged units under its own pre-registration "
                "(tag `v1.11-paperB-prereg-r1`). It is on hold, and no label was read for this paper. TONE is built "
                "from the same unit judgements that Paper B validates, so the score stays provisional until Paper B "
                "reports.",
                "The score stays provisional until human labels validate the judge (Paper B, on hold).")
    t = (f"Paper B's labels were analysed under its own pre-registration (tag `v1.11-paperB-prereg-r1`, §2) on "
         f"{pb['n_units_sampled']} labelled units, {pb['n_units_two_valences']} of them with two student valences. "
         f"The students agreed with each other at ordinal $\\alpha$ = {f3(pb['V0_alpha_HH'])} (V0: {pb['V0']}). The "
         f"primary judge agreed with the students at {f3(pb['V1_alpha_JH'])}; the lower 95% bound of the difference "
         f"from the students' own agreement was {f3(pb['V1_delta_lower95'])} against a margin of $-0.10$ "
         f"(V1: {pb['V1']}). The judge's mean offset from the students was {f3(pb['V2_bias_points'])} points "
         f"[{f3(pb['V2_ci95'][0])}, {f3(pb['V2_ci95'][1])}] (V2: {pb['V2']}), and agreement on the evaluative flag "
         f"was {f3(pb['V3_alpha_nominal_evaluative'])} (V3: {pb['V3']}). Paper B's verdict: "
         f"**{pb['PAPER_B_VERDICT']}**.")
    if pb["PAPER_B_VERDICT"] == "CONFIRMED":
        lab = "Human labels (Paper B) confirmed the judge on the labelled units."
        t += " The unit judgements behind TONE are validated by human labels."
    else:
        lab = f"Human labels (Paper B) returned {pb['PAPER_B_VERDICT']}, so the score stays provisional."
        t += " The score stays provisional."
    return t, lab


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Fill the v1.21 paper from its output files")
    ap.add_argument("--run-dir", type=Path)
    ap.add_argument("--scored", type=Path)
    ap.add_argument("--t5-dir", type=Path)
    ap.add_argument("--paperB", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    if a.run_dir:
        a.scored, a.t5_dir = a.run_dir / "scored", a.run_dir / "t5"
        pbp = a.run_dir / "paperB/paperB_rehearsal_SYNTHETIC.json"
        a.paperB = a.paperB or (pbp if pbp.exists() else None)
    files = {"verdicts": a.scored / "v1_21_verdicts.json", "stage_j": a.scored / "stage_j_v1_21.json",
             "frozen": a.t5_dir / "outputs/judge_outputs_frozen_v1_21.json",
             "raw": a.t5_dir / "data/judge_raw_v1_21.jsonl", "units": a.t5_dir / "prereg/units_v1_21.csv"}
    if a.paperB:
        files["paperB"] = a.paperB
    d = json.loads(files["verdicts"].read_text(encoding="utf-8"))
    sj = json.loads(files["stage_j"].read_text(encoding="utf-8"))
    fz = json.loads(files["frozen"].read_text(encoding="utf-8"))
    raw = [json.loads(x) for x in files["raw"].read_text(encoding="utf-8").splitlines() if x.strip()]
    fz["units_n"] = f"{sum(1 for _ in files['units'].open(encoding='utf-8')) - 1:,}"
    import csv
    with files["units"].open(encoding="utf-8", newline="") as fh:
        t5_brands = {(r["category"], r["brand"]) for r in csv.DictReader(fh) if r["wave"] == "t5"}
    denon_absent = bool(t5_brands) and not any(b.lower() == "denon" for _, b in t5_brands)
    pb = json.loads(a.paperB.read_text(encoding="utf-8")) if a.paperB else None
    synthetic = any("SYNTHETIC" in x for x in (d, sj)) or bool(fz.get("dry_run"))
    if json.loads(json.dumps(d.get("draws", {}))).get("preregistered") is False and not synthetic:
        sys.exit("REFUSED: a real build needs the pre-registered draw counts")
    v120 = ((d["S_ref_replication_of_v1_20_H2"].get("v1_20_H2_per_wave") or {}).get("per_wave") or {})
    jt, tied = judge_text(fz, raw, sj)
    pbt, pbl = paper_b_text(pb)
    import paper_extras_v1_21 as X
    ex = json.loads((a.scored / "exploratory_t1_t3_v1_21.json").read_text(encoding="utf-8"))
    files["exploratory"] = a.scored / "exploratory_t1_t3_v1_21.json"
    v120p = ROOT / d["S_ref_replication_of_v1_20_H2"]["v1_20_H2_per_wave"]["file"]
    if sha(v120p) != d["S_ref_replication_of_v1_20_H2"]["v1_20_H2_per_wave"]["sha256"]:
        sys.exit("REFUSED: v1.20 verdicts differ from the file Stage C recorded")
    files["v1_20_verdicts"] = v120p
    v120full = json.loads(v120p.read_text(encoding="utf-8"))
    v133raw = git("show", "origin/sentiment-typology-prereg:osf/methodology/v1_33/outputs/v133_verdicts.json")
    v133 = json.loads(v133raw)
    h6p = HERE / "h6_rank_identity_v1_21.json"
    h6 = json.loads(h6p.read_text()) if h6p.exists() else None
    if h6: files["h6_check"] = h6p
    ext, exr = X.expl(ex)
    # r1: v1.11 Paper B's pre-registration, read at its tag (title and lock date only)
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
              "November", "December"]
    pbpre = git("show", "v1.11-paperB-prereg-r1:osf/methodology/v1_11/paperB/prereg/PRE_REGISTRATION_v1_11_paperB.md")
    pbtitle = pbpre.splitlines()[0].lstrip("# ").strip()
    pbl_m = re.search(r"locked \((\d{4})-(\d{2})-(\d{2})\)", pbpre)
    pbt = X.paper_b_text({"title": pbtitle, "lock_date": f"{int(pbl_m.group(3))} {months[int(pbl_m.group(2)) - 1]} "
                                                         f"{pbl_m.group(1)}"})
    pbl = "Sentiment remains AI-judged: the human-label studies were closed with this result."
    # r1: checks written for this draft (each a script in this folder; outputs recorded in the provenance)
    h7p, rsp, osp = HERE / "h7_window_count_v1_21.json", HERE / "r_star_descriptive_v1_21.json", \
        HERE / "osf_deposit_check_v1_21.json"
    h7chk, rstar, osfchk = (json.loads(p.read_text(encoding="utf-8")) for p in (h7p, rsp, osp))
    if not h7chk["reproduces_verdict_count"]:
        sys.exit("REFUSED: the H7 window check does not reproduce the verdict file's count")
    if rstar["rank_table"]["sha256"] != rstar["rank_table"]["sha256_recorded_by_stage2"]:
        sys.exit("REFUSED: R* rank table hash differs from Stage 2's record")
    files.update({"h7_window_check": h7p, "r_star_descriptive": rsp, "osf_deposit_check": osp})
    dev_heads = re.findall(r"^## (Entry \d+)", git("show", f"{TAG}:osf/methodology/v1_21/anchor/DEVIATIONS.md"), re.M) + \
        re.findall(r"^## (Entry \d+)", (ROOT / "osf/methodology/v1_21/postlock/DEVIATIONS_continued_v1_21.md")
                   .read_text(encoding="utf-8"), re.M)
    files["deviations_postlock"] = ROOT / "osf/methodology/v1_21/postlock/DEVIATIONS_continued_v1_21.md"
    nums = [h.split()[1] for h in dev_heads]
    # r2: entries in the deviations files as deposited on OSF at the OSF check (the git version whose SHA-256 equals
    # the hash OSF reported). Refill after Entry 3 OSF deposit + rerun osf_check_v1_21.py.
    osf_nums = []
    for x in osfchk["files"]:
        if x["path"].startswith("methodology/v1_21/") and x["path"].endswith(("DEVIATIONS.md", "DEVIATIONS_continued_v1_21.md")):
            gp = "osf/" + x["path"]
            for c in git("log", "--all", "--format=%H", "--", gp).split():
                blob = subprocess.run(["git", "-C", str(ROOT), "show", f"{c}:{gp}"], capture_output=True).stdout
                if hashlib.sha256(blob).hexdigest() == x["sha256"]:
                    osf_nums += re.findall(r"^## Entry (\d+)", blob.decode("utf-8"), re.M)
                    break
            else:
                sys.exit(f"REFUSED: no git version of {gp} matches the OSF hash")
    osf_nums = sorted(set(osf_nums), key=int)
    ent = "Entries " + (", ".join(nums[:-1]) + " and " + nums[-1] if len(nums) > 1 else nums[0])
    sref = d["secondaries"]["S_ref"]["H2_t5"]["rho"]
    extra = {"ABSTRACT_EXTRA": (f"On the same wave the first score, re-measured, correlated with Presence at {f3(sref)}, "
                                f"{'lower' if sref < d['H2_t5_Sep_Presence']['rho'] else 'higher'} than TONE; it has no gate role."),
             "GATE_TEXT": X.gate_text(d), "H6_TEXT": X.h6_text(d, h6), "SENS_ROWS": X.sens_rows(d),
             "PRED_TEXT": X.pred_text(d, v120full), "EXPL_TEXT": ext, "EXPL_ROWS": exr,
             "CONSEQ_TEXT": X.conseq_text(v133, hashlib.sha256(v133raw.encode()).hexdigest()),
             "DEV_TEXT": X.dev_text(fz, d, [ent], rstar, osfchk, osf_nums, nums), "LIMIT_GATE": X.limit_gate(d),
             "H7_TEXT": X.h7_text(h7chk, d), "RSTAR_TEXT": X.rstar_text(rstar),
             "DATA_TEXT": X.data_text(locked_texts()["OSF_DEPOSIT"], git("rev-parse", "origin/v1.21-u0").strip(),
                                      osfchk)}
    lt = locked_texts()
    # r1: v1.11's COI paragraph stays verbatim; only the source of its section reference is named
    if lt["COI_TEXT"].count("§5.1") != 1:
        sys.exit("ERROR: expected one '§5.1' in the COI paragraph")
    lt["COI_TEXT"] = lt["COI_TEXT"].replace("§5.1", "§5.1 (v1.11)")
    # r2 (independent review): no em dashes in prose; the lock is past, so past tense. Each edit must hit once.
    for old, new in (("several registry brands — Harman International (audio systems), Samsung SDI (battery cells) "
                      "and Samsung Display (infotainment) — characterized",
                      "several registry brands (Harman International: audio systems; Samsung SDI: battery cells; "
                      "Samsung Display: infotainment), characterized"),
                     ("and this pre-registration is locked and deposited before any judge call",
                      "and the pre-registration was locked and deposited before any judge call")):
        if lt["COI_TEXT"].count(old) != 1:
            sys.exit(f"ERROR: expected one occurrence of {old[:40]!r} in the COI paragraph")
        lt["COI_TEXT"] = lt["COI_TEXT"].replace(old, new)
    keys = {**lt,
            "PREREG_TAG": TAG, "PAPER_DATE": date.today().strftime("%-d %B %Y") + (" (synthetic rehearsal)" if synthetic else ""),
            "SYNTHETIC_BANNER": ("\\textbf{SYNTHETIC REHEARSAL BUILD: every result in this document comes from "
                                 "synthetic answers judged by a stub. Not results.}" if synthetic else ""),
            "V120_H2_T1": f3(v120.get("t1", {}).get("rho")), "V120_H2_T2": f3(v120.get("t2", {}).get("rho")),
            "V120_H2_T3": f3(v120.get("t3", {}).get("rho")),
            "T5_WINDOWS": fz["units_n"], "RECORDS_T5": f"{fz['records']:,}", "SPEND_T5": usd(fz["spend_usd"]),
            "ABSTRACT_RESULT": abstract_result(d), "ABSTRACT_LABEL": pbl,
            "JUDGE_RUN_TEXT": jt, "OUTCOME_ROWS": outcome_rows(fz), "RESULTS_TEXT": results_text(d),
            "HYP_ROWS": hyp_rows(d), "GATE": d["GATE"], "CONSEQUENCE_TEXT": d["CONSEQUENCE"],
            "SEC_ROWS": sec_rows(d), "CHECKS_TEXT": checks_text(d, sj), "SENS_TEXT": sens_text(d, denon_absent),
            "PAPER_B_TEXT": pbt, "TIED_SHARE": tied, **extra}
    text = TEMPLATE.read_text(encoding="utf-8")
    for k, v in keys.items():
        text = text.replace("{{" + k + "}}", str(v))
    left = sorted(set(re.findall(r"\{\{(\w+)\}\}", text)))
    if left:
        sys.exit(f"ERROR: unfilled keys {left}")
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(text, encoding="utf-8")
    prov = {"synthetic": synthetic, "template_sha256": sha(TEMPLATE), "filler_sha256": sha(Path(__file__)),
            "inputs": {k: {"path": str(p), "sha256": sha(p)} for k, p in files.items()},
            "prereg_tag": TAG, "prereg_commit": keys["PREREG_COMMIT"], "draws": d.get("draws")}
    Path(str(a.out).replace(".md", "_provenance.json")).write_text(json.dumps(prov, indent=2) + "\n", encoding="utf-8")
    print(f"filled: {a.out} (synthetic={synthetic})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
