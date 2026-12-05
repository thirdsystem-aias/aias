# v1.28 pre-registration: changes from DRAFT r1 to DRAFT r2

Lane C8 of the control chat: Thu 2026-12-03, about 4:35 to 5:01 pm CT (paused), resumed Sat 2026-12-05 from about 8:37 am CT. Source of the items: review R34 (`_runner_tmp/r1203_ctl_R34/review-v1-28-prereg-r1-dec03.md`, about 4:17 to 4:31 pm CT on Dec 3): of review R12's 25 items 23 fixed and 2 partly fixed (S6, S9); new findings 1 blocking, 8 should-fix, 11 nits; "nothing found here changes the design". r1 (`PRE_REGISTRATION_v1_28_DRAFT_r1.md`, SHA-256 `a8c3ea279e97b9de6100cb5c65bd4c6e7d53576748a84f1510721f85b5174024`) and r0 are unchanged. Every item was accepted. The design is unchanged: no hypothesis, band, floor, seed, verdict matrix or panel changes. r2 is **not lockable** yet (its first section and §13 say why).

Every rule and every line of code in r2 was written on Thu Dec 3. On Sat Dec 5, after the coordinator reported that v1.26 had been collected and scored once that morning (8:17 am CT, commit `400495f` on branch `coverage-wording-prereg`), this lane changed only wording, the record of what has been seen (§7 and §11), this file, DEVIATIONS Entry 0's wording and the change log, and committed. It didn't open v1.26's outputs.

## Blocking

**NB1 (the R12 check couldn't run as registered).** Done; all four gaps closed in `check_situations_v1_28.py` and §4.2 R12.
1. *Definitions.* The prompt now carries Paper A's one-line definitions of the seven cue types (`cep_sets_v1_12.md` §1), and R12 quotes them and the seven rule texts exactly as sent. The template with the definitions and rules filled in is frozen by SHA-256 (`fecff302…1e49`, constant `TEMPLATE_SHA256`, checked before any call); every sent prompt's SHA-256 goes into the record.
2. *Pass rule across rounds, and an agreement measure that can fail.* An industry passes iff all 14 of its situations pass in one and the same valid call, and the latest valid call for an industry counts. Round k+1 re-checks only the industries that haven't passed; the script refuses a round whose industries' situations are unchanged (no re-asking without a redraft; an industry whose calls were all CHECK_FAIL may be asked again), never repeats a round and stops after three. The agreement figures are round 1's (% and Cohen's κ over the 112; no valid label counts as a disagreement), and the gate is κ on round 1 ≥ 0.80, which redrafting can't cure. The r2 dry run shows the gate failing: 24 wrong round-1 labels give κ 0.75 and the check fails although every industry passes in round 2.
3. *Labels.* Lower-cased, "_" and "-" read as spaces, surrounding spaces, quotes and end punctuation removed, inner spaces collapsed; anything else is no label ("feeling" stays no label). Rule flags count only when their first token is R3 to R9.
4. *Real call path.* `--run --round N --go "<Pablo's ok>"`: refuses without `--go`, builds the OpenAI client only after every refusal check, sends only `model`, `input` and `max_output_tokens` (16,384), no system prompt, no tools; a reply from another served model is CHECK_FAIL. The $2.00 cap is held in code: before each call the worst case (prompt characters as input tokens, 16,384 output tokens, about $0.17) is reserved, and a call isn't sent if recorded spend plus worst case would pass $2.00; recorded spend comes from returned usage, reasoning tokens included; a reply without usable usage, an API error included, is charged its worst case. The record `prereg/situation_check_v1_28.json` is written after every call. Tested only on a mocked client with every socket blocked (13 cases, listed in R12 and in `dryrun/dry_run_check_situations_v1_28.json`).
The $2.00 also counts in the collection guard (NS8). The paid check hasn't run: it waits for Pablo's explicit ok (D13).

## Should-fix

| Item | What r2 did |
|---|---|
| NS1 checker's vendor is a panel vendor | R12, §12 item 4 and the script's header now say the checker is from the same provider as one panel arm (GPT-6 Astra) and reads the drafter's situations and no panel answer; D13's alternative names the only option that removes the point (a vendor outside the panel). |
| NS2 kit doesn't implement section 9 | `apply_cap_cell` caps the robust cell in code (every cell from a CONFIRMED, CONFIRMED_REVERSED or FALSIFIED primary becomes MARGINAL; UNDETERMINED with fewer than two models). §9 and §4.1 state the two-model P rule (C_P/2 on the remaining models, π̂ on their answers; `p_exact(..., n_models)`, default unchanged) and §6.1 and §9 say MC_IL_Reliability runs on the remaining models. The dry run sends a two-model and a one-model panel through `verdicts` on synthetic worlds: before the cap 4 CONFIRMED, 5 FALSIFIED, 1 MARGINAL; after it 10 MARGINAL; robust cells all MARGINAL; with one model every test UNDETERMINED. |
| NS3 nothing shows what C1 did | New sensitivity S-IL-float (`il_float`: v1.19's `ku / nu - kc / nc` on the same counts, category set as a parameter; checked bit for bit against v1.19's `il_from_t4` in the dry run), beside every test; §0's row now reads "§6.2's formula and eligibility (computed exactly, C1)"; §12 item 11 records that C1 came after v1.19's result. |
| NS4 Cov\* reproducibility | Cov\* stays unrounded. SCORED_ONCE gets numpy's build configuration (`env_record`: `numpy.show_config(mode="dicts")`, BLAS and LAPACK; here "accelerate"); MC_CovTies reports exactly equal within-category pairs and pairs closer than 10⁻⁹; S-Cov-ties ranks such chains as tied; the reproduction tolerance is fixed now in §8 (v1.19 Entry 3's option (i): labels exact, numbers |diff| < 0.01 strict; `reproduces`, `REPRO_TOL = 0.01`), with dry-run cases (0.005 passes, 0.02 and a changed label or missing key fail). |
| NS5 case-sensitive common words; alias audit not carried | MC_Alias carried over (v0.44's audit rows for the new answers plus, per case-sensitive unit, matches and prose-initial matches, `alias_audit_summary`). S-Alias: without the common-word units (fixed now: INS02, INS06, INS08, INS13, INS15, GRO11, QSR07, QSR09, APR06, FAS16) more than 25% [proposed] of whose matches are prose-initial. On R34's test sentences the dry run flags INS02, INS06 and INS13. The hotel sub-brand point is a fifth risk in §3 and in §12 item 2 (pinned coder: the sub-brand list codes 0 units). |
| NS6 three COI overstatements | (a) The supply sentence now says the ties were met while searching for agency work and that no search for supply ties was run, so the list isn't exhaustive (§10, Entry 0, `coi_screen_v1_28.txt`). (b) IHG and Kroger read "listed as current on a third-party client list read on December 3, 2026"; Entry 0 records that the same list still shows Popeyes as current. (c) D9 and §6.2 now list HOT05 with GRO01 and PHA06. An S-COI test below the floor is pre-worded "S-COI not computable below the floor" (§5 label d, Entry 0). The Declarations still match v1.26 §10 apart from the listed changes (checked again with R34's sentence comparison: 12 of v1.26's 15 sentences word for word, the rest exactly the study-specific changes of the source note) and give no Harman acquisition date. |
| NS7 S-Q one-sided, unpinned | §6.2: both sides (Paper A's S-Q Coverage tables and t4's S-Q coded tables). §8 pins the wrapper (`quotes_v1_12.py` at `ea38d62`, `c60b41ec…a645`, the version that ran S-Q at `779da4c`; v1.19 Entry 2 names the earlier `3ee968e`, `8e8ee5c3…1551`), Paper A's S-Q tables at `779da4c` and t4's at `47f1748`, each with SHA-256. |
| NS8 the $2 not in the guard | `acquire_v1_28.py`: `starting_spend()` = the check's recorded spend (all rounds) + on a resume the `usd_billed` of every record already in `data/v128_raw.jsonl`; `--collect` refuses without the check's record or if it doesn't say the check passed. Dry run: from a check at its $2.00 cap the worst-case guard pauses after 130 calls ($80.34) and stops after 162 ($99.56); with a $3.00 resume on top, 125 ($80.55) and 157 ($99.60). |

## Partly fixed items of review R12

| Item | State at r2 |
|---|---|
| S6 COI screen's two open parts | Closed what needs no search: one basis for the years, the overstatements (NS6), and exact worklists in Entry 0 (OPEN 1: the 147 units not yet in the agency table, one query each; OPEN 2: the 24 FAS and 16 APR units, one Korean query each; none of the 40 is in Samsung C&T's recorded portfolio). The Declarations now name both open parts as limits. **Left open:** both need web searches, which this lane didn't run; a runner lane closes them, or Pablo accepts them as stated limits. |
| S9 check defined but not run | The check is now runnable as registered and tested (NB1). **Left open:** the paid run itself (cap $2.00), which needs Pablo's explicit ok (D13), then any redrafts and re-checks. |

## Nits

| Item | What r2 did |
|---|---|
| N1 two-model FALSIFIED wording | Fixed sentence in §5 (label a) and §9 rule 4: "On a two-model panel the estimate fell in the null band; reported as MARGINAL (two-model panel)."; the scorer returns it as a note. |
| N2 reuse of Paper A's situations | R10 states it, with the three near phrases quoted. |
| N3 items on a cue-type border | IN-WHEN-B redrafted ("My current policy ends next week and I need new coverage quickly."; the old sentence was the same situation as IN-WHOM-B). PH-WHERE-B and HO-WHAT-B kept; the check, now with definitions, decides them. |
| N4 screens | HO-WHY-A redrafted ("I travel for work every week and want a predictable, hassle-free stay."); "rewards" added to the R6 screen and to R6's text for the checker. FA-WHY-A kept knowingly (durability; no heritage word). New probe file SHA-256 `30f22b03…8d3b`; MC_BrandFree and the lexical screens 0 hits; 8 to 15 words. |
| N5 Paper A's automotive sentence | D4 quotes it. |
| N6 dates | One basis (dated report, otherwise the client list, named); Nationwide "2009 to about 2016", Pizza Hut "appointed in 2018 and listed to 2024", in §10, Entry 0 and `coi_screen_v1_28.py`. |
| N7 hashes; cost labels | §8 gives the SHA-256 of Paper A's six and t4's five files (from v1.19's run log); `cost_v1_28.py` labels updated (`draft`, price note), every number unchanged. |
| N8 stage script | `b1_stage_v1_28.sh` takes the scratch folder as an argument, refuses a non-empty one, deletes nothing and finds the repository from its own location; re-run with it: the B1 check's output is byte-identical to r1's. |
| N9 en dash, prime, backtick, acute accent | MC_OddChar flag (`odd_char_flag`); the dry run flags the answer holding "Chick–fil–A" and "McDonald′s" (two units' codes would change). |
| N10 small mismatches | "identity load reliability not computable" defined in §6.1; t₆'s window stated as coded (Feb 12 00:00 up to Feb 16 00:00 UTC) in §4.5 and the code; the checker's rule texts now equal R12's (R8 and R9 split the same way in §4.2). |
| N11 CLAUDE.md copy's Harman date | Not a v1.28 item; r2 states no Harman acquisition date (source note in §10). |

## Re-runs (offline, empty environment, `nice -n 10`, one at a time)

All eight offline scripts exit 0; re-run again on Sat Dec 5, every output was byte-identical to the r2 outputs of Thu Dec 3. Against r1 (HEAD `8045d20`):
- **Byte-identical:** `eligibility_projection_v1_28.json`, `phase_b_reask_cost_v1_28.json`, `model_verification_v1_28.json`, and `b1_tie_check_v1_28.json` (re-staged with the new stage script, re-run, `cmp` equal).
- **Intended differences:** `probes_v1_28.jsonl`, `.md`, `mc_prelock_v1_28.json` (two redrafted situations, the probe SHA-256, the "r2" label; MC_BrandFree and the lexical screens still 0 hits); `coi_screen_v1_28.txt` (the notes' wording, the supply-list limit, the label; still 0 string matches and "all real"); `cost_v1_28.json` (`draft` and `prices_note` only; $24.27 / $33.53 for 1,080 calls unchanged); `dry_run_acquire_v1_28.json` (label, probe SHA-256, the new `guard_start_r2` block; 1,080 specs and the 133/165 worst case unchanged); `dry_run_check_situations_v1_28.json` (the prompt now carries definitions, the mocked paid-path tests, the cost estimate with reasoning tokens; r1's five fake-reply scenarios unchanged); `dry_run_score_v1_28.json` (label and new tests only; every r1 test value unchanged).

## Cost

Collection unchanged: $24.27 central, $33.53 high for 1,080 calls; hard cap $100 with the pause at $80. The check: cap $2.00 in code (estimate about $0.22 per round with an assumed 2,000 reasoning tokens per call, up from r1's $0.05 without them), counted inside the $100. **Planned maximum unchanged: $35.53.**

## Where this lane did not follow a suggestion to the letter

- NB1: the gate is κ on round 1 ≥ 0.80 (the review offered that or dropping the gate); a round-1 κ below it can't be cured by redrafting.
- NS5: "sentence-initial common words" is made mechanical as a fixed common-word list plus "prose-initial" matches (a sentence start in running prose, followed by a lower-case word); genuine prose mentions also count, so S-Alias errs toward removing units. The 25% share is [proposed].
- N3 and N4: two situations were redrafted before the check rather than left for it.

No review item was rejected.

## r2b (Sat 2026-12-05, from about 8:42 am CT; same files, on the control chat's instructions)

**Kit, complete.**
- `score_v1_28.py`: the loader (`load_new`: v1.28's raw records through v0.44's coder, Phase B path, into Paper A's answer index, with section 6.1's missing-cell rules), `score_new` (MC_Situation per industry with D8's exclusion, Cov\* and the excess profile through v1.19's `cov_map_for` and `excess_profiles`, MC_RegistryShare, MC_NamingRate, MC_CovTies, the verdicts, the bootstrap intervals, the sensitivities), the v0.44 side (`v44_channels`, `p_new`, `gate_p3`, files read by blob at their pins), the pooled test (`trio_inputs` through v1.19's `load_real` on a staged folder, `merge_pooled`), `run()` and `--gates`. Synthetic end to end (no v0.44 row): 1,080 calls, 1,076 cells after four planted missing cells, 1,004 situation answers and 72 controls, one industry excluded by MC_Situation, verdicts, labels, bootstrap intervals and twelve sensitivities computed. Every r2 dry-run value is unchanged.
- `acquire_v1_28.py --collect`: wired to Paper A's `send_call` (module SHA-256 checked) with v1.28's windows, cap, pause and starting spend bound into Paper A's guard, the t₆ and 72-hour rule before every request, resume and at most two passes; call ids now in Paper A's form. Tested on fake providers with every socket blocked: 1,080 answered in spec order; resume after a stop at 500 (then 1,080, none duplicated); from a $2.00 start the pause at $80.01 after 133 calls and, after approval, the stop at $99.56 (the next call's $0.82 worst case would pass $100); a served-ID mismatch missing after two passes; an empty answer re-asked; the 72-hour rule; a closed window. The r1 worst-case figures (133 / 165) are unchanged.
- Pre-lock gates on this lane's staged copy of v1.19's inputs (`dryrun/gates_prelock_v1_28.json`, pass flags and counts only): G-P0, G-P1, G-P2 (51 eligible; 26 paired, 6 / 12 / 8; every value within 10⁻¹²), G-P4's coder pin, G-P5 (Paper A's Cov\* for all 112 units) and G-P6 all pass.

**R12 check, round 1 (run once, on Pablo's ok relayed by the control chat at 8:42 am CT).** Checked before the call: the template hash matched (`fecff302…1e49`), the cap logic is the tested code, the model `gpt-6.2-sol` is the one on OpenAI's pricing page as recorded in `model_verification_v1_28.json`, and the script and the probe file were unchanged since `746d5a2`. Result: 8 calls, all valid on the first attempt, served `gpt-6.2-sol`; spend **$0.05745** (4,985 input and 4,748 output tokens, 2,212 of them reasoning tokens); round-1 agreement 100 of 112, **κ 0.875 (gate ≥ 0.80 passed)**; 3 situations flagged; HOT passed; INS, GRO, QSR, APR, PHA, CVF and FAS failed through 15 situations (listed in R12). The check hasn't passed: the 15 are redrafted and round 2 re-checks seven industries, on the control chat's go ($1.94 of the cap left). Record `prereg/situation_check_v1_28.json`, SHA-256 `fc031504760252d67a8a676f776bbc821417c9f7f78c98fc38ef2305b88f0478`.

**Conflict-of-interest screen (S6).** OPEN 2 closed: all 40 Korean-distributor queries run; no result names a Samsung affiliate as distributor or operator; The Shilla Duty Free lists nine of the brands (a retail channel, disclosed, not a tie; no S-COI change). OPEN 1: 5 of 147 queries run (no agency tie); the worklist's query form matched "Founded" and the city of McKinney, so it doesn't discriminate; stated as a limit with that evidence (Entry 0). The Declarations' closing sentences now state OPEN 2's result and keep the agency limit (source note item 4); they still match v1.26 §10 apart from the listed changes.

**Text.** Lock status, R12 (round 1), §4.3, §4.4 (spend so far), §10, §11 (r2b record), §13, §14 and the summary for Pablo. Re-runs: all eight offline scripts exit 0; the outputs not listed above are byte-identical to `746d5a2`.

**Still open before a lock:** the R12 redrafts and round 2 (and 3 if needed); a review lane on the version that locks; Pablo's call on OPEN 1; Pablo's ok on the defaults, D11 and the [proposed] values; the lock-day checks.

## r2c (Sat 2026-12-05, from about 8:57 am CT; same files; the control chat's go for round 2 under Pablo's 8:42 am ok, which covers the check up to its $2.00 cap, rounds included)

**Redrafts.** The 15 situations that failed round 1 were redrafted by this lane (Claude Opus 5.5, no model call) under R1 to R11 and Paper A's cue-type definitions, each keeping its probe id, cue type and half; the hotel set and every situation that passed round 1 are unchanged. Each old and new sentence and the reason (the checker's other label or its flag) is in R10 of the draft and in `build_probes_v1_28.py`'s table. Rebuilt: MC_BrandFree 0 hits, lexical screens 0 hits, 8 to 15 words, 2 per W; probe file SHA-256 `0e282fd588003bccd9d64d1422c8a39c1ffcf3e62db7e89c334d697e2700ec37`.

**Round 2.** Checked before the call: the script unchanged since `746d5a2`, the template hash, the model name, round 1 on record, the seven failed industries all changed and HOT unchanged, and the cap held in code (headroom $1.94; worst case $0.17 per call). Result: 7 calls, all valid on the first attempt, served `gpt-6.2-sol`; 4,365 input and 3,398 output tokens (1,193 reasoning); spend $0.04271. **All seven industries passed; the check passed** (round-1 κ 0.875 ≥ 0.80; every industry within two rounds). No round 3. **Total spend $0.10016** of the $2.00 cap. Record SHA-256 `7f7099d2eadc0267e123ee6d849897e2e8625f5ea0d5a30e21ac4f5ea39b3fe7`.

**Re-runs.** All eight offline scripts exit 0. Changed by the new probe file: `probes_v1_28.jsonl`, `.md`, `mc_prelock_v1_28.json`; in the check's dry run the probe SHA-256, the INS example prompt, the cost estimate and the two mocked tests whose spend depends on prompt length (the cap test and the missing-usage test); in the acquisition dry run the probe SHA-256. One fix found by the re-run: r2b's collection tests recorded counts that depend on how the three parallel model workers interleave, so two runs could differ; they now record only order-free results (two consecutive runs byte-identical). The score dry run and every other output are unchanged.

**Still open before a lock:** a review lane on the version that locks; Pablo's call on OPEN 1 (the agency-search limit, as recorded); Pablo's ok on the defaults, D11 and the [proposed] values; the lock-day checks.

## r2d (Sat 2026-12-05, from about 9:13 am CT; same files; review R34's final review of r2 at `90c2b5c`, its addendum, and the control chat's four points; no spend)

**A1, leftovers.** The opening paragraph now says the only paid calls for this draft are the R12 check's 15 ($0.10016); the lock-status title, §14's record and cost-file notes, the summary's check sentence and R10's reuse note (which quoted FA-FEEL-A's removed sentence) are corrected; the lock status and §13 record Pablo's 9:08 am ok of the defaults and of the agency-search limit, and ask that his lock ok say his 8:42 am ok covered both rounds. §6.2's slip now reads "stay in the S-COI analysis (they are not removed)". The Korean-distributor result reads "run, no tie found" (Entry 0, §13).

**A2, the single scoring run produces every registered output** (`score_v1_28.py`), each with a synthetic test in the dry run:
1. S-Q for the pooled test on both sides: `stage_sq` writes the pinned S-Q tables (Paper A's at `779da4c`, t4's at `47f1748`; 15 files, SHA-256 checked) and `trio_inputs` reads them through v1.19's `load_real` (NS7 in code).
2. S-IL-N3 when a model drops, S-Replacement when one is replaced (`replacement_sensitivity`, labelled "mixed models"; the replacement is read from `anchor/replacement_v1_28.json`, written with its DEVIATIONS entry).
3. The pooled test's sensitivities (`pooled_block`): S-COI also without v1.19's trio S-COI units, S-Floor6, eleven S-LOCO, S-IL-float, S-Cov-ties, S-Alias, S-IL-noq5 and S-Q.
4. `outputs/v128_unit_table.csv` (`unit_table_rows`, `write_unit_table`).
5. MC_Complete's 98% flag and MC_Truncation's 5% flag (`mc_flags`).
6. The drop decision counts cells (served ID, settings, window) through the loader (`drop_decision`).
7. Label (c) reads v1.26's verdict file (`verdicts.overall`, the key v1.26's locked scorer writes) by blob at `400495f`, SHA-256 `0222950ab7ce914c6a01013c265ceea16d4d3a3bc8bc72ba502a820a04be529e`, and refuses if it is missing or changed (`v126_study_verdict`); only the file's hash was computed, its content wasn't opened. §5, §8 and its input table updated.
8. The alias audit is written to `data/coded/v128_alias_audit.csv`, as §6.1 says.

**Disclosure (control chat point 3).** §12 item 4 discloses that the redraft IN-WHERE-B ("farm", "country") overlaps three insurer names (INS01 State Farm, INS06 Farmers Insurance, INS20 COUNTRY Financial) and why it is kept.

**Agency query (point 4).** Entry 0 records Pablo's acceptance of the agency limit, what the screen covered, and review R34's query and agency-side method for a later study.

**Re-runs.** All eight offline scripts exit 0; the score dry run gains the r2d tests and every earlier test value is unchanged; the other outputs are byte-identical to `90c2b5c`. The Declarations still match v1.26 §10 in 12 of its 15 sentences.

**Still open before a lock:** Pablo's lock ok (with the confirmation on both check rounds and the [proposed] values) and the lock-day checks.
