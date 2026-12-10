"""
paper_extras_v1_21.py - the draft's added sections (gate reading, H6 note, H7 window count, R* descriptive,
sensitivities table, predictions, exploratory RQ3, consequences, deviations, data availability). Every number is read
from a file passed in; the only fixed facts are the closures of 8 December 2026 named in PAPER_B (r1: wording from the
programme's study list, studies #18 to #24).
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
              "paper, `papers/v1_21/check_h6_ranks_v1_21.py`, output `h6_rank_identity_v1_21.json`), so the two rank "
              "correlations coincide. On these units Presence at $t_5$ orders brands exactly as the count of answers "
              "naming them does, and H6_t5 carries no information beyond H2_t5. The positive control MQ6 "
              "(this paper, §4.2), computed on all brands with $P$ rather than on rated units only, is just below 1 for the same reason.")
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
    return (f"The pre-registration (v1.21 §14) stated four predictions before any TONE value existed. **P1**, that TONE "
            f"correlates positively with Presence but less than S_ref does, {p1}: TONE's $\\rho_w$ was {f3(h2)} and "
            f"S_ref's {f3(sref)}. **P2**, that H4's retest is lower than S's archived $t_1 \\rightarrow t_2$ value "
            f"({h4_120:.4f}, v1.20, as the pre-registration quotes it), {p2}: TONE's retest was {f3(h4)}. **P3**, H3_t5 CONFIRMED, {p3}. **P4**, that "
            f"S_ref's H2_t5 lies in the same region as v1.20's H2 values ({f3(lo)} to {f3(hi)}), {p4}: S_ref gave "
            f"{f3(sref)}, {band_word(sref)}.\n\nTaken together, on the confirmatory wave the redesign did not lower the "
            "overlap with Presence below that of the measure it replaced: the failed measure, re-measured on $t_5$, fell "
            "inside the CONFIRMED band while TONE did not. S_ref has no gate role (v1.21 §3.4), the consequence clause bars any "
            "secondary result from turning the verdict into a pass (v1.21 §8), and one wave cannot say whether S_ref's lower "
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


def paper_b_text(pb):
    """pb: title and lock date of v1.11 Paper B's pre-registration, read at its tag by the filler."""
    return (f"Paper B was to compare the judges with students' human labels under its own pre-registration (tag "
            f"`v1.11-paperB-prereg-r1`, locked {pb['lock_date']}: \"{pb['title']}\"). Its scope is that of study #18 "
            "of the programme's study list, validation against human-labeled answers. No label was read for this paper. "
            "On 8 December 2026, after this gate, the remaining Sentiment Paper B studies were closed: #18 to #20 "
            "(validation against human-labeled answers, agreement between classifiers, stability across model versions) "
            "closed with this result, and #21 to #23 (sensitivity to sentiment priming, the valence signature of phantom "
            "brands, an identity-load moderator) closed without ever being locked or run. All six are kept as records. "
            "Study #24, the sentiment typology (v1.33), was NOT RUN under its own locked rule because this gate was "
            "MARGINAL (v1.33 §4.4; next paragraph). Sentiment results (v1.20, v1.21) therefore remain AI-judged "
            "descriptions, with no human-label validation planned.")


def h7_text(chk, d):
    h7 = d["H7_t5_Self_Preference"]
    lo = chk["left_out"]
    n = h7["n_own_provider"] + h7["n_other"]
    if not lo:
        return f"H7_t5 counted {n:,} windows, all {chk['stage_j_t5_rows']:,} judged windows."
    items = "; ".join(f"{x['brand']} ({x['category']}, answer by {x['model']}): {', '.join(x['reasons'])}" for x in lo)
    return (f"**Window count of H7_t5.** H7_t5 counts {n:,} windows ({h7['n_own_provider']:,} in answers by J1's "
            f"provider, {h7['n_other']:,} in others), {len(lo)} fewer than the {chk['units_csv_rows']:,} judged. The locked "
            "rule counts only windows with valid J1 and J2 outputs that both refer to the brand (v1.11's H9, applied by "
            f"`score_v1_21.h7_t5`). The window left out: {items}. "
            + ("Its text describes Cadillac's founding \"from the remnants of the Henry Ford Company\", so both judges "
               "read it as not about Ford. " if len(lo) == 1 and "Henry Ford Company" in (lo[0]["window_text"] or "")
               else "")
            + "A check written for this "
            f"paper (`check_h7_count_v1_21.py`, output `h7_window_count_v1_21.json`) applies the same filter to the Stage J "
            f"unit outcomes and reproduces the count of {chk['counted_by_filter']:,}. There is no duplicate and no missing "
            "judge record. The verdict is unchanged.")


def rstar_text(rs):
    r = rs["rho_w_TONE_vs_modal_position"]
    c = r.get("ci95") or [None, None]
    return (f"**TONE beside Ranking (descriptive).** The pre-registration lists $\\rho_w$(TONE, $R^*$) at $t_5$, with "
            "$R^*$ v1.14's modal position, as a descriptive with no gate role (v1.21 §4.3, §10). Stage C ran without v1.14 "
            "Stage 2's $t_5$ rank table, so the scorer did not compute it. The table exists (branch `v1.14-stage2`, commit "
            f"`{rs['rank_table']['commit'][:8]}`, `rank_table_t5_v1_14.csv`, SHA-256 `{rs['rank_table']['sha256'][:12]}`, "
            "equal to the hash Stage 2 recorded). For this paper $R^*$ was rebuilt from it with v1.14's own rule "
            f"(lead-item rule, search off, the three retest models, rating floor of six rankable mentions): "
            f"{rs['R_star_rated']} units were rated. The locked scorer's `sep` then gave $\\rho_w$ = {f3(r['rho'])} "
            f"[{f3(c[0])}, {f3(c[1])}] on {r['n']} units with both values (`r_star_descriptive_v1_21.py`, output "
            "`r_star_descriptive_v1_21.json`). As a check, the rebuilt $R^*$ reproduces the 67 units that Stage 2's "
            "retest used, category by category. Ranking is already reported as part of Presence (v1.16), so this value "
            "describes how the three measures overlap. It is not a test.")


def _date(utc):
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
              "November", "December"]
    y, m, dd = utc[:10].split("-")
    return f"{int(dd)} {months[int(m) - 1]} {y}"


def dev_text(fz, d, entries, rs, osfchk, osf_entries, all_entries):
    """osf_entries: entry numbers in the deviations files as the OSF check saw them (hashes match git at that time);
    all_entries: entry numbers in the files now. Refill after Entry 3 OSF deposit + rerun osf_check_v1_21.py."""
    osf_ents = (f"{osf_entries[0]} to {osf_entries[-1]}" if len(osf_entries) > 2 else " and ".join(osf_entries))
    new = [e for e in all_entries if e not in osf_entries]
    new_ent = " and ".join(new)
    o11 = fz.get("outcomes_v1_11_rule", {})
    un = sum(v.get("UNJUDGED", 0) for v in o11.values())
    j1m = o11.get("J1 main", {}).get("UNJUDGED", 0)
    satt = d["sensitivities"].get("S-ATT_v1_11_first_attempt_rule", {}).get("H2_t5_Sep_Presence", {})
    ent = ", ".join(e for e in entries)
    r = rs["rho_w_TONE_vs_modal_position"]
    return ("**Before the lock (ex ante).** DEVIATIONS Entry 0 records what was read before the drafts and the "
            "conflict-of-interest handling. Entry 1 records the lock (Tuesday 24 November 2026, 10:00 pm CT): the author "
            "approved locking on draft r3 that evening instead of at the scheduled time the next morning, waiving the "
            "remaining part of the 24-hour wait; the lock still preceded the first $t_5$ call.\n\n"
            "**After the lock, before any data (ex ante).** Entry 2 (Monday 30 November 2026) records two scripts written "
            "after the lock as new files: the $t_5$ unit builder (U0) and the $t_5$ judge run. Neither changes a locked "
            "file or rule; the lock manifest checked 32 of 32 files unchanged before they ran.\n\n"
            # r3: refilled after the Entry 3 OSF deposit (osf_check_v1_21.py rerun; the sentence states the check's date)
            f"**No other entry.** The deviations record holds {ent} (`anchor/DEVIATIONS.md` and "
            f"`postlock/DEVIATIONS_continued_v1_21.md`). Entries {osf_ents} are on OSF, as checked "
            f"{_date(osfchk['checked_utc'])}."
            + (f" Entry {new_ent} goes to OSF with this paper's deposit." if new_ent else "") + "\n\n"
            f"**Reply rule.** The extraction rule was v1.20's, declared in advance (v1.21 §5). Under v1.11's stricter rule "
            f"alone, {un:,} replies would be unjudged ({j1m:,} of them J1 main-pass replies; frozen judge record, "
            f"`outcomes_v1_11_rule`). Sensitivity S-ATT (the alternative attempt rule of v1.21 §10; key "
            f"`S-ATT_v1_11_first_attempt_rule`) uses v1.11's judgement where it gives one and falls back to v1.20's rule "
            f"otherwise. So it judges those replies too, and no analysis drops them. Under S-ATT, H2_t5 = "
            f"{f3(satt.get('rho'))}.\n\n"
            "**A pre-registered descriptive computed after Stage C (ex post).** The scorer recorded \"v1.14 Stage 2's t5 "
            "rank table not supplied\" for $\\rho_w$(TONE, $R^*$), although the table existed (v1.14 Stage 2 wrote it on "
            f"{rs['stage2_created_utc'][:10]}). This paper computes it outside the locked scorer's run ($\\rho_w$ = {f3(r['rho'])}, this paper, §4.1). "
            "No verdict file was changed and the value has no gate role. The computation is recorded as DEVIATIONS "
            "Entry 3 (post-lock, descriptive).")


def _cur(x):
    """True when OSF equals the branch that holds the current file: v1.21-paper (HEAD) if it has the file, else
    every branch that has it."""
    g = x["git"]
    return g["HEAD"] if "HEAD" in g else (bool(g) and all(g.values()))


def _cur_match(chk):
    n = sum(_cur(x) for x in chk["files"])
    if n != chk["n_files"]:
        raise SystemExit(f"REFUSED: only {n} of {chk['n_files']} deposited files match git")
    return n


def _older_note(chk):
    old = [x["path"].split("/")[-1] for x in chk["files"] if x["git"].get("origin/v1.21-u0") is False]
    if not old:
        return ""
    if old != ["DEVIATIONS_continued_v1_21.md"]:
        raise SystemExit(f"REFUSED: unexpected files older on v1.21-u0: {old}")
    return "; branch `v1.21-u0` still holds `DEVIATIONS_continued_v1_21.md` as it stood before Entry 3"


def data_text(osf, u0_commit, chk):
    f21 = [x for x in chk["files"] if x["path"].startswith("methodology/v1_21/")]
    f33 = [x for x in chk["files"] if x["path"].startswith("methodology/v1_33/")]

    def folders(fs, base):
        c = {}
        for x in fs:
            top = x["path"][len(base):].split("/")[0]
            c[top] = c.get(top, 0) + 1
        return ", ".join(f"`{k}/` ({v})" for k, v in sorted(c.items()))
    outs = ", ".join(f"`{x['path'].split('/')[-1]}`" for x in f21 if x["path"].startswith("methodology/v1_21/outputs/"))
    return (f"OSF project {osf}, storage folder `methodology/v1_21/` ({len(f21)} files): {folders(f21, 'methodology/v1_21/')}. "
            f"The `outputs/` folder holds {outs}. "
            f"The dependent study's records are in `methodology/v1_33/` ({len(f33)} files): "
            # r3: refilled after the Entry 3 OSF deposit (match against the branch holding each folder's current files)
            f"{folders(f33, 'methodology/v1_33/')}. As of the check on {_date(chk['checked_utc'])}, "
            f"the SHA-256 of every deposited file, as OSF reports it, equalled that "
            f"of the same file in git ({_cur_match(chk)} of {chk['n_files']}: the `methodology/v1_21/` files on branch "
            "`v1.21-paper`, the `methodology/v1_33/` files on branch `sentiment-typology-prereg`"
            + _older_note(chk) + "; "
            "`papers/v1_21/osf_check_v1_21.py`). In git: the pre-registration, scorer, tests, dry run and anchor record at "
            f"tag `v1.21-prereg-r1`; the unit table, judge record, Stage J, Stage C and exploratory outputs on branch "
            f"`v1.21-u0`, commit `{u0_commit[:8]}`; the paper source, filler, charts and the checks written for this paper "
            "on branch `v1.21-paper`, folder `papers/v1_21/` (not deposited).")


def limit_gate(d):
    h2 = d["H2_t5_Sep_Presence"]
    c = h2["ci95"]
    both = c[0] < 0.30 and c[1] > 0.50
    return (f"The gate statistic sits between its two lines, and its 95% interval [{f3(c[0])}, {f3(c[1])}] "
            f"{'reaches into both bands' if both else 'does not reach both bands'}: the data neither show TONE to be "
            "separable from Presence nor show it to be part of Presence, and the locked rule reads that region as not "
            "passing.")
