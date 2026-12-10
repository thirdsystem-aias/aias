# AIAS v1.25: DEVIATIONS log, continued after the lock

This file continues `osf/methodology/v1_25/anchor/DEVIATIONS.md` (Entries 0 and 1). That file is listed in `prereg/LOCK_MANIFEST_v1_25.sha256` and in `anchor/osf_anchor_v1_25.json`, so it is not edited after the lock; later entries go here, under the program's rule since v1.13 (v1.13, v1.21 and v1.22 continued files; v0.65 and v1.15 moved post-lock entries out of `anchor/DEVIATIONS.md` and restored its locked bytes). The locked text's §9 names only `anchor/DEVIATIONS.md`; this file is its continuation, not a replacement. Entries are appended, never edited; each is dated and says whether it was written before (ex ante) or after any v1.25 statistic existed on real data. Numbering continues from the anchor file.

## Entry 2 (ex ante, Thu 2026-12-03, about 11:10 am CT = 17:10 UTC; before Stage 1)

**Type:** ex ante. Stage 1 has not run: `osf/methodology/v1_25/outputs/` does not exist (checked Thu 2026-12-03, 11:08 am CT). No v1.25 statistic exists on real data. Written by a lane of the AIAS runner on the control chat's check (Thu 2026-12-03, 8:41 am CT) and its note of 10:27 am CT. No model call, fetch, scoring or spend. Lock: tag `v1.25-prereg-r1` → `9597eb1`; OSF anchor `anchor/osf_anchor_v1_25.json`, commit `bbc586c`.

**Part A. The §5 open item: what was seen before Stage 1.**

Locked text (§5): "**Open for the coordinator before the lock:** whether `postcheck_pass3.json` reports an indicator-change share, and whether anyone compared pass 1 and pass 3 per brand. If so, the affected test is labelled "partly seen" (D_Change) or moved to exploratory (H_SDRI_Retest), and the lock record says which." Entry 1 carried the item open.

What the file holds. `osf/methodology/v1_22/data/reaudit/postcheck_pass3.json` (commit `c0b92d2`, branch `v1.22-results`; 2,553 bytes). This lane listed its keys and value types only:

- top level: `ok`, `dir`, `hard_checks`, `reported`;
- `hard_checks`: six fetch-level checks (`records_exist`, `one_record_per_unit`, `window_pass3_written`, `window_prereg_commit`, `window_audit_sha256`, `raw_html_git_ignored`), each `check`, `ok`, `detail`;
- `reported`: `min_recorded_hop_gap_same_host`; `p1_outcomes_pass1` and `p1_outcomes_pass3` (counts of `ok`, `blocked`, `robots_unavailable` and `None`); `phantom_units` (`count`, `with_P1`); `kg_status` (`chosen`, `none`); `kg_ties_need_adjudication`; `pass1_window`; `pass3_window`; `pass3_duration_min`; `records_sha256`; `next` (the runbook line for the `--sdri` step).

It has no indicator-level field, no indicator-change share, no per-brand or per-unit field and no pass 1 versus pass 3 statistic. The control chat states that nobody compared pass 1 and pass 3 per brand; this lane made no such comparison; v1.22's locked scorer computes none (§5).

Labels (no test moves; the locked text stands):

- **H_SDRI_Retest (PRIMARY): UNSEEN.** Stays confirmatory as locked.
- **H_SDRI_Retest_site and H_SDRI_Retest_kg (SECONDARY): UNSEEN.** Stay as locked.
- **D_Change (descriptive, no verdict): PARTLY SEEN, P1-outcome part only.** The marginal P1-outcome counts at each pass were in `postcheck_pass3.json` and were read by the control chat. The per-unit P1 transitions (e.g. `ok->blocked`), the per-indicator flips and the site-set and knowledge-graph-set change shares were not seen by anyone. The paper reports D_Change's P1 transitions with this label.

Also read by this lane, recorded for completeness: the `--sdri` sidecar `v1_22_sdri_t5.csv.record.json`, which states `rows` 112 and `rated_SDRI` 79 (units with SDRI rated at pass 3; §7 item 4 said this count was unknown to the drafting lane), and the header line of `v1_22_sdri_t5.csv` (column names). That is a count of rated units, not an SDRI value; it bears on whether H_SDRI_Retest clears its n ≥ 30 floor, not on ρ_w or on any verdict band. No SDRI or indicator value of either pass was read.

**Part B. Pass-3 knowledge-graph (QID) ties.**

Locked text relied on. §3.2: SDRI_kg is "rated for every unit with an adjudicated row, whether or not P1 was fetched". §3.5 pins the pass-3 SDRI input as `v1_22_sdri_t5.csv` at `c0b92d2`, "written by `reaudit_pass3_v1_22.py --sdri` in v1_13_sdri.csv's schema" (SHA-256 `63304be8…bec114`). The v1.25 text has no tie procedure of its own; the rule it inherits through that pinned input is v1.13's (`osf/methodology/v1_13/prereg/website_audit_protocol_v1_13.md`, Wikidata): "several → **tie**, adjudicated by the runner (a QID among the tied, or none) and logged in `audit/qid_adjudication_v1_13.csv` (columns `substrate, brand_id, decision`) before SDRI is computed; none → `qid = none`. A failed API call after its retry leaves (6)–(8) NOT RATED for that brand (recorded)." The pass-3 script (`osf/methodology/v1_22/postlock/scripts/reaudit_pass3_v1_22.py`, registered in v1.22 DEVIATIONS Entry 2) applies it: "QID ties use v1.13's adjudication file (header only at v1.13: no tie) and refuse when a tie has no adjudication (the runner adjudicates and logs it in DEVIATIONS first, as v1.13 did)."

Facts (status fields only, no indicator value):

- `reported.kg_ties_need_adjudication` in `postcheck_pass3.json` is an empty list.
- `reported.kg_status` has the keys `chosen` and `none` only; the distinct `kg.status` values in `v1_22_reaudit_records_pass3.jsonl` are `chosen` and `none` (no `tie`, no failed lookup).
- No pass-3 adjudication file (`qid_adjudication_v1_22_pass3.csv`) exists, and none was needed; `--sdri` ran and wrote the pinned CSV, which it would have refused to do with an unadjudicated tie.
- Pass 1: `osf/methodology/v1_13/audit/qid_adjudication_v1_13.csv` is header only (no tie at pass 1).

Answer. There are no QID ties at pass 3 (nor at pass 1), so nothing is adjudicated before Stage 1 and no unit is excluded for want of an adjudication. Every unit's QID rule ended in one chosen QID or `none`, and that is its row in the pinned CSV; SDRI_kg is rated or NOT RATED exactly as that CSV states under v1.13's rule, which the scorer reads unchanged. No new rule is needed or made.

**Effect on inference.** None. No hypothesis, statistic, band, floor, seed, exclusion, input, scorer or test changes; `anchor/DEVIATIONS.md` and every file of the lock manifest keep their locked bytes. The labels of Part A are reported beside the results.

**Order.** This entry, commit and push on `gb-remaining-prereg`; OSF deposit of this file to `methodology/v1_25/postlock/` by the control chat; then Stage 1.

## Entry 3 (descriptive, ex post, Thu 2026-12-10; after Stage 1)

**Subject:** the AQ4 interval in the locked text: "after 7 days" should read "about 9 days 11 hours after the first pass began". No rule, test, input or verdict changes.

**Type:** descriptive, ex post. Stage 1 ran once on Thu 2026-12-03 (commit `1994664`). Found by the independent review of v1.22 Grounding Paper B (Thu 2026-12-10, item S5), which reports v1.25's results in its §3.12 and noted the error only in that paper.

**Locked text.** `prereg/PRE_REGISTRATION_v1_25.md` at tag `v1.25-prereg-r1` says, in the prediction of H_SDRI_Retest: "Paper A's AQ4 (pass 2, a home-page re-fetch after 7 days) found 0% change among 77 home pages (as v1.22 §15, C11, reports it)"; and in the list of what was seen before the lock: "its AQ4 result (0% change among 77 home pages after 7 days)". Draft r0 carries the same two sentences.

**The record.** Paper A's audit windows: pass 1 started 2026-11-13 07:15:01 UTC (`osf/methodology/v1_13/audit/window_pass1.json`, `start_utc`); pass 2, the AQ4 home-page re-fetch, started 2026-11-22 18:11:45 UTC (`window_pass2.json`, `start_utc`). The interval is 9 days 10 hours 57 minutes (about 9 days 11 hours); the locked text's 7 days is wrong. v1.22's locked pre-registration (C11, §19) states the 0% result among 77 home pages and gives no interval, so the "7 days" does not come from that source either.

**Effect on inference.** None. The interval appears only in a prediction's rationale and in the seen-before-lock list. No hypothesis, statistic, band, floor, seed, input, exclusion or scorer depends on it, and no verdict changes. The AQ4 result itself (0 of 77, 0%) is stated correctly. The locked text and `anchor/DEVIATIONS.md` keep their bytes; this entry records the correct interval.

**Where it is cited.** v1.22 Grounding Paper B §3.12 (final, 10 December 2026) gives the interval from the window files (9 days 11 hours) and says the error is to be recorded in v1.25's deviation log as a dated descriptive entry; this is that entry.

**Order.** This entry, commit and push on `gb-remaining-prereg`; OSF deposit of this file to `methodology/v1_25/postlock/` by the control chat, as a new version of `DEVIATIONS_continued_v1_25.md`.
