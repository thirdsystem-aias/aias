# Changes from r4 to r5 (t₆ wave, provisional v0.47)

r5 DRAFT. This text is not locked. r5 applies the second-pass review of r4 (B1 to B4, S1 to S8, N1 to N9) where no new decision is needed. Four points waited for the pre-registrant (P1 to P4); he approved them on 2026-12-12 at 6:40 pm US Central and part b applied them. Part c applies the independent final check of r5 (last section). No hypothesis, threshold, seed, probe or panel changed.

## Blocking items

- **B1 (Grounding), the parts that hold whatever is decided.** t₅ was scored with Grounding NOT MEASURED, and its paper reports it so; r4's sentence that t₆ carries v1.22's verdict "as t₅ carried" it overstated t₅ (§1.1, §2.7). Study v1.22 Stage 2 refuses to run before t₆'s tags are on origin and reads t₆'s brand table, so its verdict cannot exist when t₆ scores. The scorer now writes Grounding as PENDING (carried from study v1.22 Stage 2 after t₆'s single scoring run) and not as NOT MEASURED. The commit is named by rule, the one carrying the tag `v1.22-stage2-scored`, and "name the commit at the lock" leaves the lock list. The carry script was written in part b (P3).
- **B2 (ping).** §4.3, the status line, §9, §11 D2, the open list and LOCK_STEPS step 0 state the result: record `gpt63_interface_ping_v0_47.json`, SHA-256 `944d8126…`, 2026-12-12 23:31 UTC, `gpt-6.3-astra` listed (94 models), three S0 requests served as requested, finish complete, no trace, $0.000984. The record is final. Jack Daniel's is confirmed as v0.23 unit S03 and leaves the open list and the mark in §2.9 item 5.
- **B3 (deposit).** (a) The code that locks is deposited and verified: `scripts/`, `lock/` and `sensitivity/` under `v47/prereg/`, with `LOCK_STEPS.md` (now at `osf/v47/prereg/LOCK_STEPS.md`, so it is in the manifest), and `anchor/` under `v47/`. Each upload follows its own `--check-upload`; `prereg` is verified with `--ignore scripts/ --ignore lock/ --ignore sensitivity/` and each subfolder separately. The anchor writer's `osf_deposit` string, §4.6, §9, §10 and decision D11 say so; D11 had only left old drafts and the r1 cost files out. (b) A new lock-day step before the manifest, `lock/set_models_reverified_v0_47.py`, sets `MODELS_REVERIFIED` to True with the date and the pages read, rewrites `MODELS_VERIFIED_ON` and `MODELS_TODO`, regenerates the collection code and is followed by the tests and the dry run (LOCK_STEPS step 1).
- **B4 (scorer inputs).** `--run` requires `--j1`, `--t5-dir`, `--t5-unit-table` and `--t5-verdicts` beside `--t4-dir`, `--t6-dir`, `--t4-brand-table` and `--availability`, and returns 3 for a J1 record whose `verdict.pass` is not true. Both are tested; LOCK_STEPS step 14 holds the full command.

## Should-fix items

- **S2.** The ping cost is reported in MC_Budget beside the ledger and is not counted inside t₆'s $100 (§4.5).
- **S3.** Two §4.5 sentences predated decision D7 and are corrected: at the high bound the projection pause ends the run after block 5, so block 6, block 7 and block 4x are lost and neither the $80 nor the $100 line is reached. The trigger is block 5 above about $26.20, 41% over its central $18.56. LOCK_STEPS step 12 and §12 D4 say the same.
- **S4.** `lock/write_completion_v0_47.py` writes the completion record once, right after `v0.47-acquisition-locked`, from the raw file and the ledger (tag and commit, raw SHA-256 and line count, first and last call, spend, approvals, answered calls per model, guard triggers, models below 90% answered). Tested.
- **S5.** `dependencies_v0_47.txt` lists the modules and files that a synthetic coding and scoring pass reads and that the first list missed (v0.19 and v0.20 to v0.22 acquisition and scoring code, registries and content modules, v0.45's probe file).
- **S6.** The manifest refuses without `prereg/vendor_terms_v0_47.txt`. Tested.
- **S7.** Re-sends are bounded across invocations: a call that failed the served-ID rule twice, and an S0 answer with a trace, are final and are not sent again, also not after `--clear-guard` (§4.4). Tested.
- **S8.** DEVIATIONS Entry 2 states its effect correctly: `H_Stab3m_Search_Presence` runs on Fable and GPT-6 Astra at both waves, no series test runs on search-on answers, and only v1.22's carried Grounding verdict has three models at t₄ against two at t₆.

## Nits

- N1: §2.8 MC_Served reads "any served ID outside the served-ID rule (§1.2 item 1)". N2: §4.4 names `call_anthropic_current`. N3: §4.4 (b) reads "a billed search or tool trace". N5: §4.3 cites the lock-day vendor record. N6: the availability writer also records each model's page URL and quoted status (`--page`, `--quote`). N7: stale references fixed (§11 items in §1.1; LOCK_STEPS §1.3 now §1.1; docstring step numbers; the vendor-terms usage line). N8: a key string in a record is logged with the call ID and the cost before the process exits. N9: LOCK_STEPS step 10 says which tag string `--v1-34-tag` takes.
- N4 (held-study numbers as split string literals in four files) is left as it is, as in the v0.64 precedent; the upload scan passes.
- The tag constant is `v0.47-prereg-r5` in every file, with the agreement test.

## Decisions of 2026-12-12, 6:40 pm US Central (part b of r5)

The pre-registrant approved the four defaults. They are recorded in §11 and applied as follows.

- **P1.** At a projection stop the run ends after block 5; blocks 6, 7 and 4x are not collected (§4.5, LOCK_STEPS step 12). The text was already written this way; the decision is now recorded.
- **P2.** A guard trip stops only that model for the rest of the wave and the others continue. `--collect` skips the models with an uncleared trigger file, runs the rest and lists the stopped models (exit code 7 when otherwise complete); a model restarts only with `--clear-guard` naming it plus a written note. The sender now returns `model_stopped` and `run_collection` leaves the model out of every later block. §4.4, §2.8 and LOCK_STEPS step 12 say so. Tests: a trip on one model leaves the others running; clear-guard restarts only the named model.
- **P3.** `lock/carry_grounding_v0_47.py` writes `osf/v47/data/v47_grounding_carried.json` once, after v1.22 Stage 2; it refuses unless the commit tagged `v1.22-stage2-scored` is on origin and the file equals `osf/methodology/v1_22/outputs/stage2/v122_stage2.json` at that commit (the path was corrected in part c), and stores the SHA-256, the commit and the reduced-panel label (§2.7, §4.6, §6, LOCK_STEPS step 15). Tests use a throwaway origin.
- **P4.** `lock/record_approval_v0_47.py` records the $80 approval with the decision D7 note once, before the first call (LOCK_STEPS step 11a, §4.5); it refuses after any raw line exists and never records the projection approval. The $100 stop is unchanged. Tests included.

## Checks

The tests pass (counts in the report), the dry run reads 966 of 966 calls, the voice check shows 0 HARD on this file, the r5 text, LOCK_STEPS and DEVIATIONS, and `--check-upload` is clean on a simulated scaffold.

## Part c of r5 (2026-12-13): the independent final check of r5

An independent final check of r5 (two blocking items, nine should-fix items, twelve nits) was applied as part c. The tag constant stays `v0.47-prereg-r5`; no hypothesis, threshold, seed, probe, panel or decision changed, and decisions D1 to D11 and P1 to P4 stand as approved. The draft is still not locked.

### Blocking items

- **B1 (Grounding carry path).** `lock/carry_grounding_v0_47.py` now reads study v1.22's Stage 2 file at `osf/methodology/v1_22/outputs/stage2/v122_stage2.json` (constant, docstring, §2.7, LOCK_STEPS step 15; the P3 bullet above names the same path). The test builds that layout in a throwaway origin. A missing `--stage2-file` gives a REFUSED line and no traceback. The tag stays `v1.22-stage2-scored` (P3); v1.22's locked text does not name it, so the dependents row (§1.1), §2.7 and LOCK_STEPS step 0 (item 8) carry a lock-day check that v1.22's owner creates and pushes it.
- **B2 (v0.19 sentence of §8).** The AKG sentence reads "because AKG's parent, Harman International, has been part of the author's employer's group since 2017". The source list adds the corrected v0.19 record (the December 2026 revision of the v0.19 paper: §2.2, §5 Entry 1 and the Declaration of interest, with its correction of November 10, 2026), which supersedes the year given in the v0.19 pre-registration. Nothing else in the paragraph changed.

### Should-fix items

- **S1.** `lock_manifest_v0_47.py` lists `lock/`, so the anchor and the lock guard hash the lock helpers; §4.4 (e), §10 and LOCK_STEPS step 4 say so.
- **S2.** `run_all_v0_47.py` discovers the tests in its own folder and the lock-files test reads the tree it sits in, so the lock-day run in `osf/v47` tests `osf/v47`. LOCK_STEPS step 1c adds the empty `diff -r` checks.
- **S3.** LOCK_STEPS step 0 writes the vendor-terms record with `--out-dir osf/t6_draft/v47_tree/prereg`, where the scaffold copies it.
- **S4.** `vendor_terms_v0_47.py` records 20 pages: the six terms pages, Google's six pages of §4.3, Anthropic's models, deprecations and pricing pages, and OpenAI's GPT-6.3 Astra, GPT-6 Astra, models, pricing and deprecations pages. §4.3 says exactly that. Tests use a stub; nothing was fetched.
- **S5.** `--v122-grounding` and `--v122-commit` are gone from the scorer. Grounding is always PENDING at scoring and the carry script is the only route; §2.7 and §5.2 say so.
- **S6.** The scorer hashes every file `load_dir` reads (raw files and coded tables of the three waves) and the t₄ brand table into `inputs_sha256`, so §5.2 is true.
- **S7.** The availability writer asks origin for `refs/tags/v1.34-prereg-r*`, records every tag found (`on_origin` true if any), and shares one matching function with the acquisition's start check. `collect()` writes its start-time check to `t6_v1_34_start_check_v0_47.json`, which the completion record cites. LOCK_STEPS step 10 writes the record after v1.34's lock deadline (2027-02-11, 6 pm US Central) where possible.
- **S8.** The completion record carries, for each model stopped by a guard, the trigger file's reason, call ID and time and the IDs of the calls it did not answer (cleared triggers apart, with their note). `tag_facts` compares the local tag's commit with origin's peeled commit and refuses on a difference.
- **S9.** The D2 replacement clause reads one way (§1.2 item 1, §4.3): a retirement before the lock is handled in the locking revision; a retirement after the lock needs a new locked revision and tag before 2027-02-12, and whether to run the contingent search-on ping then is the pre-registrant's call. "Or at the availability record" is dropped.

### Nits

- **N1.** The draft labels stay for now. LOCK_STEPS step 0 (item 7) sets the locked wording (in the fork for generated files) and settles each [VERIFY AT LOCK] mark before the manifest.
- **N2.** A phrase that named a study's owner by an internal term, and the heading of the open-items note, are reworded ("study v1.34"; "Notes for the owners of v1.22 and v1.34"), also in `CHANGES_r3_r4.md` and in the label the scorer writes.
- **N3.** This file's opening lines and the P3 bullet are corrected: P1 to P4 were approved and applied in part b.
- **N4.** `availability_template_v0_47.json` has the fields the writer writes (`page_url`, `quoted_status`, `note`, `models_list_checked`, the tag list).
- **N5.** `record_approval_v0_47.py` refuses when the budget state file exists and is not valid JSON; the text says the approval covers the $80 line wherever it falls.
- **N6.** §4.4: guard (a) means "still empty at the cap after the one re-send"; guard (b) keeps `search: null` in the record, so the flag, the status and the trigger file remain; the list of changed functions names `run_anthropic_batch`, `main` and the wrapped `CURRENT_DISPATCH`.
- **N7.** Code and text agree: every verdict that includes the Google slot carries "model changed (Google slot)", UNDETERMINED included.
- **N8.** §2.9 item 5 says each S-COI test uses its own test's seed.
- **N9.** The ping's $0.000984 is a field of MC_Budget (`interface_ping_usd`); the free models-list request of each account is a field of the availability record (`models_list_checked`) and a LOCK_STEPS line.
- **N10.** All five CHANGES files are deposited; §10, the scaffold and the anchor's deposit string say so.
- **N11.** LOCK_STEPS step 14 gives the `git show` commands for the earlier waves' files, step 16 covers the deposit after collection, and the OSF read-only date is stated as a fact.
- **N12.** The held-study file name is out of the deposited test (a pattern assembled from parts replaces it); stale comments are refreshed; the cost file's source note names commit `40628432`; the status script files block 4x under its own label; LOCK_STEPS and §9 name `anchor/DEVIATIONS.md` as the log of lock-day clarifications.

### Checks

The tests pass (counts in the report), the dry run still reads 966 of 966 calls with `MODELS_REVERIFIED=False` and the cost estimate is unchanged ($79.29 central, $165.92 high on t₅'s usage); the voice check shows 0 HARD on the changed public texts and `--check-upload` is clean on every deposit folder of a simulated scaffold.

## Part d of r5 (2026-12-13): five small fixes from the re-check of part c

The tag constant stays `v0.47-prereg-r5`. Nothing else changed: no hypothesis, threshold, test, seed, panel, probe or decision rule.

- **R1.** `lock_manifest_v0_47.py --check-upload DIR --data-mode` is the upload scan with a data mode for raw model-answer files (a .jsonl file with "raw" in its name). In that mode, and for those files only, the employer-name rule and the generic local-path rules are skipped, because verbatim answers can name the employer or hold a path and cannot be edited. Key-like strings, held-study names, internal process names and the author's own home path are still refused, in both modes; every other file in the folder gets the normal scan. LOCK_STEPS step 16 uses the mode for `osf/v47/data` and says why. Three new tests.
- **R2.** The sentence in the `vendor_terms_v0_47.py` docstring that asked for a re-run with `--refresh` on 2027-02-11 is gone. Nothing needs it: the availability record of 2027-02-11 carries its own page URLs and quoted status lines, and a re-run would rewrite the locked vendor-terms record and make the lock guard refuse `--collect`.
- **R3.** LOCK_STEPS step 0 item 7 now lists §5.2's sentence that quotes the scorer's status string among the text edits of lock day.
- **R4.** LOCK_STEPS step 14 sets `INPUTS="$HOME/t6_inputs"`, a folder outside the repository, and every command in the step uses `"$INPUTS"`, so the scratch folder is outside the repository as the text says.
- **R5.** LOCK_STEPS step 0 item 5 now names §1.2's opening sentence (the lock-gate check of study v1.34 r2) beside the §1.1 rows.
