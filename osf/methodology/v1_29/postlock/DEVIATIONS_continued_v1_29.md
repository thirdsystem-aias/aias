# v1.29 DEVIATIONS (continued after the lock)

`anchor/DEVIATIONS.md` keeps its bytes as deposited; every later entry is here (pre-registration §13), deposited on OSF before the step it concerns.

## Entry PL-1 (ex post record, Mon 2026-12-07, written 03:16 CST by the clock): the anchor file and one guard refusal

Type: record. Written by the AIAS runner.

- `anchor/osf_anchor_v1_29.json` was committed at `4c342d48` (Mon 2026-12-07, about 3:12 am CT) from the control chat's deposit lists (`osf_ids_v129.txt`, `pub_v129.txt`): 37 files, each SHA-256 re-checked against the deposited worktree (0 mismatches) and against `git show 32054458` (only `anchor/DEVIATIONS.md` differs, by Entries 2 and 3).
- The first `--build` (about 3:09 am CT) was refused by `prereg_guard`: "osf_anchor_v1_29.json missing or does not name 2d5a47e6…". `git ls-remote --tags` returns the annotated tag object (`2d5a47e63cdc10ec9ae964e1131f311e114111af`), not the peeled commit, and the anchor file named only the commit. The fix restores the rule as written (the anchor names the tag): the field `tag_object` was added at `c4abe813`. No call was made before the refusal; no script, prompt, band or rule changed. Rule 2 asks for the entry before the fix; it is written after, here, before any collection step.
- Effect on inference: none.

## Entry PL-2 (ex ante, Mon 2026-12-07, written 03:16 CST by the clock): S_B, the probe file and the same-situation record, frozen before collection

Type: ex ante, before any collection call. Written by the AIAS runner.

Set building (`build_parallel_set_v1_29.py --build`, pid 11037) ran once, 09:10:02 to 09:12:14 UTC. Parity gates before the first paid request: W-P0, W-P1, W-P2, W-P3 all pass (`parity_prebuild_v1_29.json`). Author `gpt-6.2-sol` (OpenAI), checker `claude-sonnet-5-5` (Anthropic). Every category was accepted in 2 rounds (v0.19, v0.20, v0.21, v0.22, v0.23); calls used: 10 author, 10 checker. 70 CEPs; MC_SetRules agreement n 160, share 1.0; MC_Overlap flagged 0; MC_Leak flagged 0; automotive supply-tie flags 0. Status: complete.

Probe file and MC_BrandFree (`build_probes_v1_29.py --brandfree`): 145 probes (P0 70, P1 70, C0 5); 725 detector runs, 0 hits, passed.

Same-situation check (`--same-situation`, descriptive, no verdict), 09:13:37 UTC: 5 calls, all five categories readable; 11 S_B–S_A pairs judged the same situation, naming 10 S_B situations (SB-AU-WHERE-A, SB-AU-WHY-B, SB-HP-WHAT-A, SB-HP-WHAT-B, SB-HP-WHERE-A, SB-HP-WHOM-A, SB-HP-WHY-A, SB-SK-WHAT-A, SB-SK-WHEN-A, SB-SP-WHAT-A). Reported as §3.1 states; nothing is removed or rewritten.

Spend of these steps (sum of `usd` in `set_calls_v1_29.jsonl`): author $0.0523, checker $0.0918, same-situation $0.0442, total $0.1883, inside the study's $50 cap.

SHA-256 (frozen; any change after this entry is a new pre-registration):

| File | SHA-256 |
|---|---|
| `postlock/parallel_set_v1_29.json` | `c4f20fceed957dfa760dc4b8ec83cebb116af3cd7fe5b3d047c6f852d5dc931c` |
| `postlock/probes_v1_29.jsonl` | `38983ce1d679403230bad1616c58342a5be61dd332de3f307346a89c2cc7a548` |
| `postlock/same_situation_v1_29.json` | `40f1b2a4b535dbd0bd0ea9a2711d8d56b6388b96b2b1fdfd46b97985c0711171` |
| `postlock/mc_brandfree_v1_29.json` | `b7aacc619ffe6529a619472dc407a699a83ac8eca262bff8c633946cb7e9ca13` |
| `postlock/parity_prebuild_v1_29.json` | `114ff676d1667a80cac27b78a785998cb6f3656132dfe1241ff4fcf7107168c2` |
| `postlock/set_calls_v1_29.jsonl` | `4c437c6ef862aee1f4fff949b4519439cc0fde0dcd7db417fc0407f408274459` |

Next, in order (Entry 0 Part H): OSF deposit of `postlock/` with SHA-256 verified, `postlock/set_anchor_v1_29.json` (probe file SHA-256 and OSF verification time), then the queue record and `--collect`. Effect on inference: none; the set is fixed before any answer exists.

## Entry PL-3 (ex ante, Sat 2026-12-12, drafted 14:36 CST = 20:36 UTC, decided 16:42 CST = 22:42 UTC, written 16:49 CST = 22:49 UTC by the clock): Gemini 4 Argon is redirected to Gemini 4 Carbon from Dec 15; Carbon takes Google's slot

Type: ex ante, before any collection call. The first collection call is not before Sat 2026-12-19 06:00 UTC.

What happened. Google's deprecations page lists `gemini-4-argon` with a shutdown date of December 15, 2026 and the recommended replacement `gemini-4-carbon`. Its text: "API requests to `gemini-4-argon` will automatically route to `gemini-4-carbon` at Gemini 4 Carbon rates." The model page for Argon says the same. Carbon has been generally available since November 10, 2026, and its Standard rates match Argon's ($4.00 in, $20.00 out per million tokens, thinking tokens billed as output). The pages were read on 2026-12-12 at about 19:22 UTC (record `vendor_pages_t6_r2.txt` on branch `t6-prep-r2`, with URL, HTTP status and SHA-256 per page). They were not read again for this entry, and no model was called. Before this entry, v1.29's availability record held no Google entry.

Which rule applies. §3.2 and §13 rule 3 send a model retired or redirected before or during the window to v0.45 §4.3's replacement rule, with an entry before the replacement's first call. Applied as written:

1. Clause 1 is met. Google's page shows the ID shut down on December 15, before the first call of the window (Dec 19). After that date a request to `gemini-4-argon` would be served by Carbon, which MC_Served does not accept (the served ID must equal the requested ID or be a dated snapshot of it). Calls sent under the Argon ID would be billed and then excluded.
2. Clause 2 names the replacement: the one the vendor names on its deprecation page, `gemini-4-carbon`. Carbon is asked v1.29's design exactly: the same 145 probes, three runs, S0 with no tools, no system prompt, no temperature, top-p, top-k or reasoning-effort parameter, 16,384 output tokens, synchronous, the same order and seeds.
3. Clause 3 keeps Carbon's answers out of any test that compares a wave with Paper A's recorded Gemini 4 Argon answers. In v1.29 that is H32b_Retest (P0 against Paper A's answers).
4. Clause 4: Carbon's price is read on Google's pricing page (Standard, $4.00 / $20.00) and goes into the price table before its first call.
5. Clause 5: this entry comes before Carbon's first call, the lock manifest is refreshed, the changed files are re-deposited on OSF, and Pablo is told before the first call. The script change is limited to the panel entry and the price table.

Cost with Carbon in the slot (estimate, no model call). v0.49 r4 measured Carbon against Argon on search-off calls: 1.827 on the per-call mean and 1.895 on the 90th percentile (12 Carbon calls, `osf/v49/prereg/cost_carbon_r4_out.txt` at tag `v0.49-prereg-r1`). v1.29 sends no search-on call, so the ratios match its condition, but they come from 12 calls on other probes. Applied to v1.26's Argon usage: Carbon central $17.16 (Argon $9.39), high $22.50 (Argon $11.87). Collection central $37.10; high $51.14. Spend recorded so far: $0.2202 (set building $0.1883, first trial $0.0319; the r3 trial's $0.0268 sits in a file the guard doesn't read). Central total with spend: $37.32, $10.68 under the pause. High total with spend: $51.36, $3.36 over the pause and $1.36 over the cap. High without the 10% re-send allowance: $46.71, $1.29 under the pause. The locked formula (collection high plus set building at its worst, $6.02) gives $57.16. Carbon's per-call guard reservation stays $0.3285 (same price).

Effect on inference. Pablo decided on Sat 2026-12-12 at 16:42 CST (22:42 UTC):

1. Gemini 4 Carbon takes Google's slot under the replacement rule (§3.2, §13 rule 3, v0.45 §4.3).
2. Carbon's answers enter H32b_Parallel (P0 against P1, same model, same session). The verdict file flags them "Google slot filled by replacement". H32b_Retest, and any other analysis that compares with Paper A's recorded Argon answers, runs on Claude Fable 5.2 and GPT-6 Astra only. It's labelled reduced panel and falls under §4.4's drop rule: CONFIRMED becomes MARGINAL, and FALSIFIED and MARGINAL stand.
3. Only the locked acquisition script's panel entry and price row change, plus Carbon in the availability record's model list. The files are listed below. The tests were re-run and the lock manifest refreshed. The changed files are deposited on OSF before Dec 19.
4. The $48 pause and the $50 cap stay unchanged. At the high estimate the pause falls in the re-send pass, after all 1,305 first sends (after runs 1, 2 and 3 the spend is $15.72, $31.21 and $46.71 at the high estimate). Missing re-send cells are handled by §4.4 and MC_Complete; this is not VOID.

Files changed. All paths are under `osf/methodology/v1_29/`. SHA-256 before and after:

| File | Before | After |
|---|---|---|
| `scripts/acquire_v1_29.py` | `e4be852324b0d45856d7772ab41111247543efb2dfd12c426eca2d9a107e542a` | `f9417620cfb91d44123c985efe7f75ad38cdaff7a9b3136f6bc0712ebd6c0806` |
| `data/availability_v1_29.json` | `7fa4168f45d63c3d0757677c5515bd59cf3378b82cacaafb6c16f1d31b41ea0f` | `46e7fb8b746b828f284067d0710806501586c1c4e48c7ecfcc3fb25940c0bf20` |
| `dryrun/dry_run_acquire_v1_29.json` | `b0fea2214970856fce91247ba48cb5cc5c2f98fd4e88d40f305bf8eabf707a88` | `28bdcaf07b6ca64fdb84a287e3295ae8311967394d977e21b2f01c4f124fcf12` |
| `prereg/LOCK_MANIFEST_v1_29.sha256` | `0e9d1bb640acc03b0c648dab45c25910a9dac6e74892a1959851f3a7e6bef6d6` | `7ab38e25ca335176230852eedf34eeab81877bcbba6515ea410a4444aebd2828` |
| `postlock/DEVIATIONS_continued_v1_29.md` | `4c57ba3ac7ae59e2d4611289fb662643404e2ac6bd4b231283310e1683d0c535` | this file, with this entry; its hash is in the deposit record |

What changed in each:

- `scripts/acquire_v1_29.py`: the Google entry of `PANEL` reads `gemini-4-carbon` (was `gemini-4-argon`); the `PRICES` row for it reads `(4.0, 20.0)`, the same rates, with a comment naming this entry; the dry run's fake token table carries the same key (1069 output tokens, the value it had for Argon), because it is indexed by the panel's IDs. Nothing else in the script changed.
- `data/availability_v1_29.json`: an entry for `gemini-4-carbon` with `available` false, no read time, no URL and no quoted text. The record is filled in the 48 hours before the first collection call (§3.2), so the guard refuses until then. Fable 5.2 and GPT-6 Astra have no entry yet either, for the same reason.
- `dryrun/dry_run_acquire_v1_29.json`: regenerated by `acquire_v1_29.py --dry-run`. The only difference is the model key in `per_model`. 1,305 specs, 435 per model, spend at the fake token counts $29.3895, and the guard's pause after 74 calls at $48.5239, as before.
- `prereg/LOCK_MANIFEST_v1_29.sha256`: the three lines for the files above carry the new hashes; the other 66 lines are unchanged.

Tests. The v1.29 test file (`scripts/tests/test_v1_29.py`) ran with every socket blocked and no key: 30 tests, OK, after the change. `shasum -a 256 -c` on the refreshed manifest passes.

What this entry doesn't change. The scorer (`scripts/score_v1_29.py`) is not changed. As locked, it names `gemini-4-argon` in its model list and panel, so it would not count answers requested under `gemini-4-carbon`, and it has no flag for a replaced slot. Decision 2 therefore isn't applied by the locked scorer yet. A change that applies it needs its own entry, before collection starts or before scoring, and isn't made here. The collection step doesn't depend on it.

Deposit. The lock deposit held `prereg/` and `anchor/` (37 files). The refreshed manifest and this file replace their earlier copies on OSF `ec6wh` under `methodology/v1_29/`. The script, the availability record and the dry-run record weren't in the lock deposit (the manifest holds their hashes) and are deposited beside them under `scripts/`, `data/` and `dryrun/`. Every file's SHA-256 is checked against the public OSF API before Dec 19, and the deposit is recorded.

## Entry PL-4 (ex ante, Sat 2026-12-12, decided 18:40 CST = Sun 2026-12-13 00:40 UTC, written 18:55 CST = 00:55 UTC by the clock): the scorer applies decision 2 of Entry PL-3, so Gemini 4 Carbon's answers are read in Google's slot

Type: ex ante, before any collection call. The first collection call is not before Sat 2026-12-19 06:00 UTC. No model was called and no page was read for this entry.

Decision. Pablo approved this change to the scorer on Sat 2026-12-12 at 18:40 CST (Sun 2026-12-13 00:40 UTC). It carries out decision 2 of Entry PL-3, which that entry could not apply: its last paragraph said the locked scorer wasn't changed and that the change needed its own entry.

Why. The locked scorer names `gemini-4-argon` in its model list and panel (`MODELS`, `PANEL_N3`). A record requested under `gemini-4-carbon` is outside that list, so `build_arms` would have set every Carbon answer aside as outside the design. MC_Complete would then have found no Google answers in either arm, put Google in `dropped_per_arm`, and every test would have run on two models, with CONFIRMED capped to MARGINAL everywhere. The scorer also had no flag for a replaced slot, and it would have compared Paper A's recorded Argon answers with whatever sat in the Google slot.

What changed, in `scripts/score_v1_29.py` only (plus the tests and records listed below):

1. `GEM4_REPL = "gemini-4-carbon"` is the replacement ID for Google's slot. `build_arms` accepts records requested under it and keys them under the Google slot (`slot()`); Argon-requested records are accepted as before.
2. The served-ID check runs on the ID that was requested: `gemini-4-carbon`, or a dated snapshot of it, passes for a Carbon-requested record; an Argon-requested record is judged against `gemini-4-argon` as before, so a call sent under the Argon ID and served by Carbon is still excluded under MC_Served.
3. Carbon counts in every P0 against P1 comparison: H32b_Parallel, H32b_SameUniverse and the Sep tests use the full panel of three, with Carbon in Google's slot. Their code and numbers are unchanged for the same answers.
4. When Carbon-requested records exist, H32b_Retest and the Paper A columns of the sensitivities (S1 to S6, S10, S12 and the Paper A side of S8) run on Claude Fable 5.2 and GPT-6 Astra only, with P0 taken on the same two models. Under §4.4's drop rule (`cap_reduced_panel`, unchanged) CONFIRMED becomes MARGINAL; FALSIFIED and MARGINAL stand; the test block carries the label "reduced panel".
5. The verdict file writes `google_slot: "filled by replacement"` when Carbon-requested records exist, with a short note that the slot key in panels and per-model blocks holds Carbon's answers. Nothing is written when no such record exists.

What doesn't change. No bar, band, floor, threshold, seed, count, tie rule or verdict rule moves, and nothing in the coder, the parity gates or the acquisition script. The rule "at least 2 of the panel's models name the brand" keeps its text; on the two-model reduced panel it reads "both", as the scorer's header already says. A consequence the entry states in advance: on two models fewer units are rated, so a sensitivity block that removes units can fall under the locked n floor and read UNDETERMINED (it did in some blocks of the synthetic run).

Effect on inference. H32b_Parallel and the other P0 against P1 tests are read on three models with Carbon in Google's slot. H32b_Retest is read on two and can't read CONFIRMED. Nothing is decided from any v1.29 answer, because none exists.

Files changed. All paths are under `osf/methodology/v1_29/`. SHA-256 before (at commit 845ffa06) and after:

| File | Before | After |
|---|---|---|
| `scripts/score_v1_29.py` | `0bf2e875afcd5c29a711babe01ab2d21d7166b5f3e3ec05e435e938078949a9b` | `76d73d3d1c06b537cf59413b1b8c5ddadbe8e744392304ce0d3f98bc8ca7cdf8` |
| `scripts/tests/test_v1_29.py` | `b930c94ecdd23122f38fa39f763b3146c36a6fe88fe7dcb0062956678fe9cdc5` | `e5185a904a5af1c8695f0506ab4a74664da3cffb405fff1d5ab13afe6bd4a058` |
| `dryrun/dry_run_score_v1_29.json` | `382ba9d25be9a0a2787cc7bbce2358b90ff468a5029170e0d05e6c2fceb6e973` | `35dfd89a59dd1f8493f8bbdfe2532dae6319e0ece48b7212da4f4cdf432952d7` |
| `prereg/LOCK_MANIFEST_v1_29.sha256` | `7ab38e25ca335176230852eedf34eeab81877bcbba6515ea410a4444aebd2828` | `8c22e047bbe274f930de5445d7d142f94f6cde802108538d2dd03d42c2af13cd` |
| `postlock/DEVIATIONS_continued_v1_29.md` | `ce22e2287b2abbd3104df89eb3cb51944a4201246abbc41c14f6aba73c80d053` | this file, with this entry; its hash is in the deposit record |

The dry-run record of the scorer was regenerated by `tests/e2e_synthetic_v1_29.py`: every verdict and statistic equals the earlier record, and only the run time and the scorer's SHA-256 differ. The acquisition script and its dry-run record are unchanged since Entry PL-3.

Tests. `tests/test_v1_29.py` gains class `GoogleReplacement` (six tests, synthetic records, every socket blocked, no key). It runs the end-to-end synthetic scoring twice, once as before (Argon-requested) and once with the Google records renamed to `gemini-4-carbon` (half of them served as a dated snapshot), and checks:

- the flag is written for the Carbon run and absent for the Argon run;
- Carbon's answers are kept: no MC_Served exclusion, MC_Complete 1.0, no model dropped, no VOID;
- the P0 against P1 tests use three models and give the same verdicts, ρ and n as the Argon run;
- H32b_Retest uses `[claude-fable-5-2, gpt-6-astra]`, reads MARGINAL where the Argon run reads CONFIRMED, and carries the label;
- every Paper A block of the sensitivities, nested S5 and S8 included, is capped (none reads CONFIRMED; blocks that keep all units read MARGINAL);
- the served-ID check on four records: Carbon served as Carbon or its snapshot passes, Carbon served as Argon is excluded, Argon served as Argon passes, Argon served as Carbon is excluded.

Result: 36 tests (the 30 of Entry PL-3 plus these six), OK. `prereg/verify_lock_v1_29.sh` passes with the refreshed manifest (69 files). The acquisition dry run is unchanged.

Deposit. The scorer, the tests, the score dry-run record, the manifest and this file are deposited on OSF `ec6wh` under `methodology/v1_29/` before Dec 19, with each SHA-256 checked against the public OSF API, and the deposit is recorded.

## Entry PL-5 (ex post record, Sat 2026-12-19, written 03:22 CST = 09:22 UTC by the clock): one refused launch before the collection, and the collection's completion

Type: ex post record of an operational event. Nothing in the locked design, data or analysis changes.

What happened. At 06:02:11 UTC the coordinator launched `acquire_v1_29.py --collect` wrapped in `caffeinate`, to keep the Mac awake. The no-other-collection guard (section 6.2) refused at once, because the wrapper's own command line names the collection script. The refusal came after the prereg guard and before every other guard, so no request was sent, no spend was recorded, and no guard-log or raw file was written. At 06:04:39 UTC the coordinator relaunched with the script under `nohup` and `caffeinate` watching its process by number, so no other command line named the script. Every guard passed, the parity gates W-P0 to W-P3 passed (`data/parity_precollect_v1_29.json`), and the guard log records "collect start" at 06:04:54 UTC.

Completion. Round 1 sent 1,305 requests and 1,304 were answered; round 2 re-sent the one unanswered Gemini 4 Carbon request, and it was answered. All 1,305 cells are answered, with none missing after the two passes. Every answered call was served under the requested model ID (Claude Fable 5.2 435, GPT-6 Astra 435, Gemini 4 Carbon 435), and no answer is empty. The guard log's "collect end" records spend of $32.689542, including the $0.220196 of set building and the first trial, under the $48 pause and the $50 cap, with no stop. The first request started at 06:04:54 UTC and the last finished at 08:56:58 UTC, inside the window and the 72-hour span.

Files written by the collection: `data/v129_raw.jsonl` (1,306 records), `data/v129_guard_log.jsonl`, `data/parity_precollect_v1_29.json`. The queue record `data/queue_clear_v1_29.json` names a local path and stays out of the deposit.

## Entry PL-6 (ex post record, Sat 2026-12-19, found by a fresh review of the paper draft and written 10:15 CST = 16:15 UTC by the clock): sensitivity S7 never ran as registered, and a post-lock audit computation of it

Type: ex post record of a scorer gap and a post-lock audit computation. Nothing in the locked design, data, verdicts or analysis changes. Recorded on Pablo's go of Sat 2026-12-19 (question card, about 10:05 CST): record S7 as PL-6 and put PL-6, the recomputation script and its output on OSF.

What §7 registered. S7 removes the S_B situations flagged by MC_Overlap, MC_Leak or MC_SameSituation, sets the rating floor to 1 times the remaining situations of the category (Paper A's floor rule), and reports ρ_S only. Like every sensitivity, it never changes a verdict.

What the scorer did. `score_v1_29.py` reads the flag lists only from `postlock/parallel_set_v1_29.json`, which holds `mc_overlap_flagged` and `mc_leak_flagged` (both empty). The same-situation check wrote its flags to `postlock/same_situation_v1_29.json` (Entry PL-2), and the scorer never opens that file. So the scoring run found no flagged situation, `outputs/v129_verdicts.json` reports `S7_without_flagged_SB_CEPs` as "no S_B CEP flagged; same as the main analysis", and `set_record.same_situation` is null. The scorer's tests passed because the dry run builds its set file by merging the two files, so the flags were present there and absent in the real run.

What S7 should have removed. Ten of the 70 S_B situations, flagged by MC_SameSituation (11 pairs): SB-AU-WHERE-A, SB-AU-WHY-B, SB-HP-WHAT-A, SB-HP-WHAT-B, SB-HP-WHERE-A, SB-HP-WHOM-A, SB-HP-WHY-A, SB-SK-WHAT-A, SB-SK-WHEN-A and SB-SP-WHAT-A. MC_Overlap and MC_Leak flagged none.

The audit. `postlock/s7_audit/s7_postlock_audit_v1_29.py` imports the locked scorer unchanged and reads only locked inputs. It records each input's SHA-256, first reproduces the main H32b_Parallel result through the scorer's own code path and asserts it equals the verdict file (ρ_S 0.021325, n 42, one-sided p 0.459154, FALSIFIED; all equal), then runs the scorer's S7 block with the union of the three flag lists, each situation listed with the check that flagged it. It ran once, on Sat 2026-12-19 at 10:14 CST, with no network and no model call, and wrote `postlock/s7_audit/s7_postlock_audit_v1_29.json`. Result: ρ_S 0.028192, n 41, one-sided p 0.444256, FALSIFIED, the same label as the main analysis. The scorer's S7 path runs without a bootstrap, so there is no interval. Files and SHA-256:

- `postlock/s7_audit/s7_postlock_audit_v1_29.py`: `fa150f15710d365ec7e537994e9cdb3a5d94e273498641928534abbd4a6ba4a0`
- `postlock/s7_audit/s7_postlock_audit_v1_29.json`: `4087ef718ac9cb7d2512108dc2479fc47556e71f21963f1aeb7acbb81d4c50ff`

What changes. No verdict, because sensitivities never change one. `outputs/v129_verdicts.json` and the scorer stay as the scoring run wrote them. The paper reports S7 from this audit and labels it post-lock.

A related gap. The deposited unit table's P0 column is the three-model panel, while H32b_Retest's ρ_T uses the two-model panel of Entries PL-3 and PL-4, so ρ_T can be reproduced by running the scorer on the deposited files but not from the unit table.
