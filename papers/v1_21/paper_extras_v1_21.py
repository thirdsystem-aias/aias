"""
paper_extras_v1_21.py - the r0 draft's added sections (gate reading, H6 note, sensitivities table, predictions,
exploratory RQ3, consequences, deviations, data availability). Every number is read from a file passed in; the
only fixed facts are the author's decisions of 8 December 2026 named in CONSEQ/PAPER_B (source: the program's
control record; marked [DRAFT NOTE] for confirmation).
"""


def f3(x):
    return "n/a" if x is None or (isinstance(x, float) and x != x) else f"{x:.3f}"


def ci(d):
    c = d.get("ci95") if isinstance(d, dict) else None
    return f"[{f3(c[0])}, {f3(c[1])}]" if c and None not in c else ""


def band_word(r):
    a = abs(r)
    return "inside the CONFIRMED band" if a <= 0.30 else ("in the FALSIFIED region" if a >= 0.50 else "between the lines")


def gate_text(d):
    V, h2 = d["VERDICTS"], d["H2_t5_Sep_Presence"]
    c = h2["ci95"]
    return (f"The gate reads {d['GATE']} because one primary row, H2_t5, lies between its lines: "
            f"$\\lvert\\rho_w\\rvert$ = {f3(h2['abs_rho'])}, above the CONFIRMED line of 0.30 and below the FALSIFIED "
            f"line of 0.50, with a 95% interval of [{f3(c[0])}, {f3(c[1])}] that reaches into both bands. The other "
            f"primary rows were H1_t5 {V['H1_t5']}, H3_t5 {V['H3_t5']} and H4 {V['H4']}; the downgrade-only row H5_t4 was "
            f"{V['H5_t4']}, and the noise guard {'applied' if d['noise_guard_applied'] else 'did not apply'}. Under the "
            "locked rule (v1.21 §8), MARGINAL is not a pass. This failure of the gate is the study's main result and is "
            "reported with the prominence a pass would have had.")


def h6_text(d, h6):
    a, b = d["H2_t5_Sep_Presence"], d["H6_t5_Naming_Frequency"]
    same = a["rho"] == b["rho"]
    t = (f"H6_t5 (TONE against naming frequency) returned {f3(b['abs_rho'])} on {b['n']} units, "
         f"{'the same value as H2_t5 to every stored digit' if same else 'a value different from H2_t5'}. ")
    if same and h6 and h6.get("all_identical"):
        t += (f"This is not a copying error. On the {h6['units']} rated units, the within-category ranks of $n_{{named}}$ "
              f"and of $P$ are identical in all {len(h6['per_category'])} categories (a descriptive check written for this "
              "draft, `papers/v1_21/check_h6_ranks_v1_21.py`, output `h6_rank_identity_v1_21.json`), so the two rank "
              "correlations coincide. On these units Presence at $t_5$ orders brands exactly as the count of answers "
              "naming them does, and H6_t5 carries no information beyond H2_t5. The positive control MQ6 "
              "(§4.2), computed on all brands with $P$ rather than on rated units only, is just below 1 for the same reason.")
    return t


def sens_rows(d):
    out = []
    for k, s in d["sensitivities"].items():
        h = s["H2_t5_Sep_Presence"]
        out.append(f"| {k.replace('_', ' ')} | {f3(h['rho'])} {ci(h)} | {h['n']} | {s['verdicts']['H2_t5']} | {s['GATE']} |")
    return "\n".join(out)


def pred_text(d, v120):
    h2, sref = d["H2_t5_Sep_Presence"]["rho"], d["secondaries"]["S_ref"]["H2_t5"]["rho"]
    h4, h4_120 = d["H4_Retest_t4_t5"]["rho"], v120["H4_Stability_Short"]["rho"]
    pw = d["S_ref_replication_of_v1_20_H2"]["v1_20_H2_per_wave"]["per_wave"]
    lo, hi = min(x["rho"] for x in pw.values()), max(x["rho"] for x in pw.values())
    p1 = "held" if 0 < h2 < sref else "was not borne out"
    p2 = "held" if h4 < h4_120 else "was not borne out"
    p3 = "held" if d["VERDICTS"]["H3_t5"] == "CONFIRMED" else "was not borne out"
    p4 = "held" if lo <= sref <= hi else "was not borne out"
    return (f"The pre-registration (§14) stated four predictions before any TONE value existed. **P1**, that TONE "
            f"correlates positively with Presence but less than S_ref does, {p1}: TONE's $\\rho_w$ was {f3(h2)} and "
            f"S_ref's {f3(sref)}. **P2**, that H4's retest is lower than S's archived $t_1 \\rightarrow t_2$ value "
            f"({f3(h4_120)}, v1.20), {p2}: TONE's retest was {f3(h4)}. **P3**, H3_t5 CONFIRMED, {p3}. **P4**, that "
            f"S_ref's H2_t5 lies in the same region as v1.20's H2 values ({f3(lo)} to {f3(hi)}), {p4}: S_ref gave "
            f"{f3(sref)}, {band_word(sref)}.\n\nTaken together, on the confirmatory wave the redesign did not lower the "
            "overlap with Presence below that of the measure it replaced: the failed measure, re-measured on $t_5$, fell "
            "inside the CONFIRMED band while TONE did not. S_ref has no gate role (§3.4), the consequence clause bars any "
            "secondary result from turning the verdict into a pass (§8), and one wave cannot say whether S_ref's lower "
            "value at $t_5$ is a change in the answers or sampling variation; its earlier values at $t_1$ to $t_3$ were "
            "all above 0.30.")


def expl(ex):
    rows = []
    for w in ("t1", "t2", "t3"):
        p = ex["per_wave"][w]
        rows.append(f"| {w} | {p['TONE']['rated']} | {f3(p['TONE']['rho_w_with_P']['rho'])} | "
                    f"{f3(p['TONE']['rho_w_with_C_star']['rho'])} | {f3(p['CONTRAST']['rho_w_with_P']['rho'])} | "
                    f"{f3(ex['v1_20_S_values']['H2'][w]['rho'])} |")
    t = [ex["per_wave"][w]["TONE"]["rho_w_with_P"]["rho"] for w in ("t1", "t2", "t3")]
    s = [ex["v1_20_S_values"]["H2"][w]["rho"] for w in ("t1", "t2", "t3")]
    eb = ex["E_block_values"]["TONE"]
    txt = (f"After Stage C, TONE and CONTRAST were computed once on v1.11's judgements of the legacy waves (v1.21 §10). "
           f"These waves produced the failed test and were seen in aggregate before the design, so the values are a "
           f"description only. TONE's $\\rho_w$ with Presence was {f3(t[0])}, {f3(t[1])} and {f3(t[2])} at $t_1$, $t_2$ "
           f"and $t_3$, beside S's {f3(s[0])}, {f3(s[1])} and {f3(s[2])}: lower than S at "
           f"{sum(a < b for a, b in zip(t, s))} of 3 waves and above 0.30 at {sum(abs(a) > 0.30 for a in t)} of 3. "
           f"With Consistency its largest absolute value was {f3(max(abs(ex['per_wave'][w]['TONE']['rho_w_with_C_star']['rho']) for w in ('t1', 't2', 't3')))}. "
           f"The eight early categories (E block, no $P$ or $C^*$) have TONE values "
           f"for {sum(1 for v in eb.values() if v.get('rated'))} rated brands, described in the output file only.")
    return txt, "\n".join(rows)


def conseq_text(v133, v133_sha):
    return (f"**Dependent study.** The typology study v1.33 (tag `v1.33-prereg-r1`), which builds on TONE, recorded "
            f"its verdict as {v133['STUDY_VERDICT']} with the reason \"{v133['reason']}\" (`v133_verdicts.json`, SHA-256 "
            f"`{v133_sha[:12]}`, branch `sentiment-typology-prereg`). Its inputs record this study's verdict file by "
            f"SHA-256 (`{v133['inputs_sha256']['v1_21_verdicts_sha256'][:12]}`).")


def paper_b_text():
    return ("Paper B was to compare the judges with students' human labels under its own pre-registration (tag "
            "`v1.11-paperB-prereg-r1`). No label was read for this paper. On 8 December 2026, after this gate, the author "
            "closed the remaining Sentiment Paper B studies (programme study list #18 to #20, and #21 to #23: v1.31, "
            "v1.23 and v1.24, which were never locked or run). Sentiment results (v1.20, v1.21) therefore remain "
            "AI-judged descriptions, with no human-label validation planned. [DRAFT NOTE: confirm the wording and that "
            "#18 to #20 are the studies meant; source: the programme's control record of 8 December 2026, 4:54 pm and "
            "6:03 pm CT.]")


def dev_text(fz, d, sj_desc):
    o11 = fz.get("outcomes_v1_11_rule", {})
    un = sum(v.get("UNJUDGED", 0) for v in o11.values())
    j1m = o11.get("J1 main", {}).get("UNJUDGED", 0)
    satt = d["sensitivities"].get("S-ATT_v1_11_first_attempt_rule", {}).get("H2_t5_Sep_Presence", {})
    rt = d.get("descriptives", {}).get("R_star_t5")
    return ("**Before the lock (ex ante).** DEVIATIONS Entry 0 records what was read before the drafts and the "
            "conflict-of-interest handling. Entry 1 records the lock (Tuesday 24 November 2026, 10:00 pm CT): the author "
            "approved locking on draft r3 that evening instead of at the scheduled time the next morning, waiving the "
            "remaining part of the 24-hour wait; the lock still preceded the first $t_5$ call.\n\n"
            "**After the lock, before any data (ex ante).** Entry 2 (Monday 30 November 2026) records two scripts written "
            "after the lock as new files: the $t_5$ unit builder (U0) and the $t_5$ judge run. Neither changes a locked "
            "file or rule; the lock manifest checked 32 of 32 files unchanged before they ran.\n\n"
            f"**Reply rule.** The extraction rule was v1.20's, declared in advance (§5). Under v1.11's stricter rule, "
            f"{un:,} replies would have been unjudged ({j1m:,} of them J1 main-pass replies; frozen judge record, "
            f"`outcomes_v1_11_rule`). Sensitivity S-ATT (the alternative attempt rule of v1.21 §10; key `S-ATT_v1_11_first_attempt_rule`) gives H2_t5 = {f3(satt.get('rho'))}.\n\n"
            f"**A pre-registered descriptive not reported.** The correlation of TONE with Ranking's modal position at "
            f"$t_5$ (§10) was not computed; the scorer records: \"{rt}\". It has no gate role.\n\n"
            "No ex post deviation entry exists. [DRAFT NOTE: re-check `postlock/DEVIATIONS_continued_v1_21.md` before r1.]")


def data_text(osf, u0_commit):
    return (f"Pre-registration, scorer, tests, dry run and anchor record: tag `v1.21-prereg-r1`, OSF {osf} "
            f"(`methodology/v1_21/`). Unit table, frozen judge record, raw replies, Stage J, Stage C and exploratory outputs: "
            f"branch `v1.21-u0`, commit `{u0_commit[:8]}`. Paper source, filler, chart builder and checks: branch "
            "`v1.21-paper`, folder `papers/v1_21/`. [DRAFT NOTE: the OSF deposit of `data/` and `outputs/` was approved "
            "by the author on 8 December 2026 and runs separately; add its paths when it is done.]")


def limit_gate(d):
    h2 = d["H2_t5_Sep_Presence"]
    c = h2["ci95"]
    both = c[0] < 0.30 and c[1] > 0.50
    return (f"The gate statistic sits between its two lines, and its 95% interval [{f3(c[0])}, {f3(c[1])}] "
            f"{'reaches into both bands' if both else 'does not reach both bands'}: the data neither show TONE to be "
            "separable from Presence nor show it to be part of Presence, and the locked rule reads that region as not "
            "passing.")
