# Changes from r4 to r5 (t₆ wave, provisional v0.47)

r5 DRAFT. This text is not locked. r5 applies the second-pass review of r4 (B1 to B4, S1 to S8, N1 to N9) where no new decision is needed. Four points wait for the pre-registrant (P1 to P4, below). No hypothesis, threshold, seed, probe or panel changed.

## Blocking items

- **B1 (Grounding), the parts that hold whatever is decided.** t₅ was scored with Grounding NOT MEASURED, and its paper reports it so; r4's sentence that t₆ carries v1.22's verdict "as t₅ carried" it overstated t₅ (§1.1, §2.7). Study v1.22 Stage 2 refuses to run before t₆'s tags are on origin and reads t₆'s brand table, so its verdict cannot exist when t₆ scores. The scorer now writes Grounding as PENDING (carried from study v1.22 Stage 2 after t₆'s single scoring run) and not as NOT MEASURED. The commit is named by rule, the one carrying the tag `v1.22-stage2-scored`, and "name the commit at the lock" leaves the lock list. The carry script itself is not written (P3).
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
- **P3.** `lock/carry_grounding_v0_47.py` writes `osf/v47/data/v47_grounding_carried.json` once, after v1.22 Stage 2; it refuses unless the commit tagged `v1.22-stage2-scored` is on origin and the file equals `outputs/stage2/v122_stage2.json` at that commit, and stores the SHA-256, the commit and the reduced-panel label (§2.7, §4.6, §6, LOCK_STEPS step 15). Tests use a throwaway origin.
- **P4.** `lock/record_approval_v0_47.py` records the $80 approval with the decision D7 note once, before the first call (LOCK_STEPS step 11a, §4.5); it refuses after any raw line exists and never records the projection approval. The $100 stop is unchanged. Tests included.

## Checks

The tests pass (counts in the report), the dry run reads 966 of 966 calls, the voice check shows 0 HARD on this file, the r5 text, LOCK_STEPS and DEVIATIONS, and `--check-upload` is clean on a simulated scaffold.
