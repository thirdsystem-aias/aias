# v1.29 DRAFT r1 to DRAFT r2: what changed, item by item

Written by lane C4b of the control chat on Sat 2026-12-05 (started at the clock read 08:55:09 CST) from review R43 (`_worktrees/_runner_tmp/r1203_ctl_R43/review-v1-29-prereg-r1-dec03.md`, SHA-256 `8b3d3db97b2bf11c2ebbc52779bbb9b60ee4cfce1df91bf3d113230f650f1ce7`) and the coordinator's message of Dec 5. The r2 text is `PRE_REGISTRATION_v1_29_DRAFT_r2.md`; r0 and r1 are unchanged beside it, and `CHANGES_r0_to_r1.md` stays as the record of r1.

No band, floor, seed, tier, verdict rule or prediction changed. Three untested readings in §4.3 were removed and the simulation's rates added there, as R43 SF2 and SF3 asked. No paid call and no model call was made, nothing was pushed, tagged, uploaded or deposited, and v1.26's outputs weren't opened. The pre-lock trial wasn't run (it needs Pablo's ok).

## Blocking items

| R43 item | What r2 does | Where |
|---|---|---|
| **NB1**, the record of what was seen, and three choices v1.26's result could now inform | Record: v1.26 was collected and scored once on Sat Dec 5 (commit `400495f`, from the coordinator; 8:17 am CT, from R43; both to be confirmed at the lock), after r1 was committed (Thu Dec 3 by 4:59 pm CT, an hour before v1.26's window; r1's hash is in two separate Dec 3 records). No test depends on v1.26's results. Choice 1: D4's alternative (v1.26's W0 in place of P0) is withdrawn. Choice 2: the optional third retest point (ρ_w between v1.26's W0 and P0) is dropped from §3.4, §7 and the scorer; v1.26's unit table isn't vendored. Choice 3: §4 and §9 keep r1's bands, tiers, verdict rules and predictions; every r1 to r2 edit there comes from R43 and is printed word by word by `prereg/diff_sections_v1_29.py` in `prereg/sections_diff_r1_r2_v1_29.txt` (6 changed paragraphs, none about H32b_Retest); §9's heading reads "written before v1.26 was collected; unchanged since". Entry 1's text is R43's proposal, adapted in one place: it says the §4.3 readings changed as SF2 and SF3 asked, where R43's draft said no reading changed. | head ("What r2 may change"), plain words (D4), §3.4, §6.2, §7, §9 heading, §14 steps (a) and (b), Q4; Entry 0 Parts A and I; `score_v1_29.py` descriptives |
| **NB2**, set building could run twice after a crash with a fresh budget | Before its first request, set building creates `postlock/set_state_v1_29.json` with an exclusive create and refuses if it or the set file exists (`claim_once`). Each call writes a start line with its reservation before the request and a full record after, both flushed and synced (`make_caller`, `appender`). The budget per role and the spend are read from the log (`logged_state`); a start line without a record counts as a call at its full reservation. Every exception after the marker becomes a failed set record (`build_core`); an interrupted set building is VOID before collection, never resumed. The same-situation check and the trial have markers of their own. Non-string fields in a reply now make it unreadable instead of raising. | §3.1 "Runs once, across processes", §4.4 (a), Entry 0 Part D; `build_parallel_set_v1_29.py`; tests `RunsOnce.test_interrupted_build_is_recorded_and_never_rerun` (fails after the third call, then a second run is refused before any call) and `test_hard_kill_leaves_marker_and_budget` |
| **NB3**, the simulation record's scorer hash and three undisclosed calibration runs | r1's record named scorer `d32e0cee…bb76`, a state never committed. r2 re-ran the recorded simulation on the scorer that will be locked (`0bf2e875…9a9b`), same seed (129300), same simulator (`88cfbeb3…54b8`), 100 collections per scenario; the result is under "Re-runs" below. The three earlier runs of Dec 3 (smoke, cal, cal2) are kept with their hashes in `dryrun/sim_calibration_dec03/` and disclosed: what each tried, that every calibration failed the same `ACCEPT` test, and that the recorded run's two calibrations were picked after them (one of them the closest to passing). | §5 "How the calibrations were chosen", Entry 0 Part G, `dryrun/sim_v1_29.json`, `dryrun/sim_calibration_dec03/` |

## Should-fix items

| R43 item | What r2 does | Where |
|---|---|---|
| **SF1**, Part F states a decision Pablo hasn't made | Part F's reason now reads "proposed to Pablo as default D2 ... he hasn't decided it as of r2". Entry 1 records how D2 and D13 were accepted: Pablo's ok with its time, or by default under the lock rule (no reply within 24 hours). Lock status O1 recommends explicit answers on D2 and D13. The two cross-notes are step (c) of the lock procedure: the coordinator adds them to v1.12's and v1.19's post-lock DEVIATIONS, Entry 1 names their commits, and set building waits for both. | Lock status O1, §14 steps (a) and (c), Entry 0 Parts F and H |
| **SF2**, Δ_A still carries a label and an untested reading | The scorer keeps H32b_SameUniverse's `label_not_a_verdict` inside that test's own block; the record's top level no longer carries it, and the descriptive keys read `delta_a_descriptive` and `delta_a_ci90_descriptive`. §4.2 says so. §4.3's MARGINAL row drops "a positive Δ_A whose interval excludes 0 is reported as a sign of an authoring effect" (the interval's coverage was never simulated and it leaves out the draw of situations); the FALSIFIED row drops its two Δ_A readings. | §4.2, §4.3, §5 end, §6.3; `score_v1_29.py`, `tests/e2e_synthetic_v1_29.py` |
| **SF3**, what the failed test shows; which false-alarm rate comes first | §5 now says the simulation couldn't show the rule would return a verdict often enough (no calibration reached Paper A's within-set reliability, 0.459), and that this isn't evidence the rule would fail on real data. The plain-words section gives both ends, "between about 1 in 5 and more than 1 in 2", with the model behind each (17% to 23% bivariate, 45% to 57% simulated), and a "choice in plain terms" paragraph. §4.3's FALSIFIED row adds AUTH 1.0's 89% against 57% with none. §12 item 4 and Q10 give both ranges. R43 §4 also says CONFIRMED is the least likely label "in every row" with no authoring effect; that holds in the simulated rows, but in the two bivariate rows FALSIFIED is the least likely (17.4% and 23.1% against 32.1% and 23.2% CONFIRMED), so r2 states each model's rates and doesn't repeat that line. | plain words, §4.3, §5, §12 item 4, Q10 |
| **SF4**, the trial has no decision rule; the VOID risk isn't sized | Rule written before the trial: the procedure stands if at most 20% of the 14 round-1 sentences fail (any deterministic check, the checker, or an unreadable reply) and the trial category completes; otherwise a new revision changes the procedure before the lock, with its own entry (`trial_decision`, `TRIAL_FAIL_SHARE_MAX = 0.20`). The VOID risk is sized in `prereg/void_risk_v1_29.py` / `.json` (labelled an estimate, independence assumed): the set completes with probability (1 − q³)^70, 0.932 at q = 0.10, 0.570 at 0.20, 0.147 at 0.30. §12 item 7 says plainly that the 0.20 rule screens out a broken procedure and doesn't promise a complete set. The trial itself isn't run. | §3.1, §12 item 7; `build_parallel_set_v1_29.py`; test `test_trial_decision` |
| **SF5**, parity gates before money | `acquire_v1_29.parity_guard` runs `score_v1_29.py --parity` in a subprocess and exits on any failed or missing gate among W-P0 to W-P3. `--build` calls it before the marker and any request (record `postlock/parity_prebuild_v1_29.json`), `--collect` before the first collection call (`data/parity_precollect_v1_29.json`). | §3.1 "Parity before money", §4.4 (f) note, §8 "Before money", Entry 0 Part H; `acquire_v1_29.py`, `build_parallel_set_v1_29.py`; test `test_parity_guard_refuses_a_failed_gate` |
| **SF6**, which paper the $50 belongs to | New paragraph: the collection is charged to the v1.29 paper, with no paid spend charged to it so far; trial, set building and collection share this study's $50 stop; a re-run after a VOID is a new pre-registration and a later human-authored set a study of its own; if #32b is reported in one paper with another paid study, that paper stays within $100 and this study's stop is lowered before its first call. | §6.1 "Which paper the money belongs to" |
| **SF7**, voice in the parts Pablo and the public read | The plain-words section, Lock status and §0 use contractions and drop the "X, not Y" lines R43 listed (r1 lines 32, 36, 42 and 58); §4.3's line went with SF2; §12 item 1 is rewritten. New r2 text uses contractions. The verbatim blocks (§10, the AI-use statement, the prompts) are untouched. The voice check's result is under "Re-runs". | plain words, Lock status, §0, §12 item 1 |

## Cost and stop logic (R43 §5)

- Set building: every failed request now counts at its full reservation, whatever the error (`make_caller`), where r1 billed only timeouts.
- Collection: Paper A's imported sender keeps its rule (a timeout counts at its reservation, any other failure at $0) unless the coordinator, before v1.29's collection, finds v1.26's vendor billing for its window more than 5% above v1.26's recorded spend; then `--collect --bill-failed-at-reservation` bills every failed request at its reservation (`Guard(bill_failed=...)`). That check reads a spend figure and reveals no result. §6.1 "Failed requests".
- R43's row "(e) hard stop before every probe has one answered run": §6.1 already said that each model sends run 1 first; the sentence now gives the reason ($9.80 of $29.39).

## Nits

| R43 item | What r2 does | Where |
|---|---|---|
| n1, accept only when `pass` and all seven flags are true | `checker_item_passes` accepts a sentence only when `pass` and all seven rule flags are booleans and true; `checker_item_consistent` treats an item whose `pass` disagrees with its flags as unread; a slot failed without a named rule is listed as "not checked", Appendix A2's wording, where r1 wrote "checker: fail". | §3.1 Accept row; `build_parallel_set_v1_29.py`; test `test_inconsistent_checker_item_is_not_accepted` |
| n2, an approval at $48 buys little | §6.1 says so: at most about $1.67 more. The pause stays (D6 unchanged). | §6.1 |
| n3, §13 names two subsidiaries | §13 now reads "the v0.22 tier-2/3 supply relationships". The employer's name is again only in §10 and in the R4 list (2 lines of r2), as Entry 0 Part B says. | §13 |
| n4, "independent" claims too much | "A second author that never saw Paper A's set" in the plain words and §6.2. | plain words, §6.2 |
| n5, single linkage | One clause in §2. | §2 tie rule |
| n6, D13 needs a yes or no | O1 asks for an explicit answer on D13; the note under the AI-use statement stays. | Lock status O1, after §10 |
| n7, the cost script's arguments | §6.1 gives the command with its two arguments. | §6.1 |

## R25 items R43 found partly fixed

| Item | Status at r2 |
|---|---|
| B1 | Part F's reason and the cross-notes (SF1). |
| B2 | The budget holds across processes (NB2). |
| B5 | The simulation record is repaired and the calibration runs disclosed (NB3). |
| S5 | The plain words give both models' rates (SF3). |
| S10 | The trial has a decision rule and a sized VOID risk (SF4); it stays unrun until Pablo's ok. |
| S12 | The seen record is updated and the three choices closed (NB1). |
| N5 | Open by design: the coordinator re-checks the OSF folder at the tag (O3). |

## Re-runs at r2 (Sat Dec 5, CT from the clock; no network, no key, fake providers or none)

| Run | Start | Result |
|---|---|---|
| Simulation, `simulate_v1_29.py --reps 100`, seed 129300, scorer `0bf2e875…9a9b`, simulator `88cfbeb3…54b8` | 8:57:28 am | 917 s. All four scenarios and the acceptance block equal r1's record value for value; only `scorer_sha256` (was `d32e0cee…bb76`) and `seconds` (was 1,046) differ. Record SHA-256 `ff4d079e…7d00`. |
| Parity, `score_v1_29.py --parity prereg/parity_v1_29.json` | 9:13:56 am | 31 s. W-P0 to W-P3 pass with r1's values (median_r 0.29801192259322673 and rel_median 0.4591821036556353 exactly, 64 of 64 splits; 112 units, 51 rated, 0 mismatches; 8 vendored files match) and r1's environment. |
| Set builder, `build_parallel_set_v1_29.py --dry-run` | 9:14:53 am | The two scripted worlds as at r1: VOID world 9 author and 8 checker calls; complete world 70 CEPs, 9, 8 and 5 calls; all 35 calls at the cap $6.0144. `dry_run_set_v1_29.json` is byte-identical to r1's; the placeholder set gains the `checker_item_consistent` fields (n1). No marker or `postlock/` file was left behind. |
| Probe builder on the placeholder set | 9:15:10 am | 145 probes (P0 70, P1 70, C0 5), file SHA-256 `f300b02a…c3fe`, byte-identical to r1's. |
| Acquisition, `acquire_v1_29.py --dry-run` | 9:15:15 am | 1,305 records, $29.3895 at v1.26's fake token counts; with every request at the cap the guard pauses after 74 records at $48.5239. Byte-identical to r1's record. |
| End to end, `tests/e2e_synthetic_v1_29.py <scratch> --record dryrun/dry_run_score_v1_29.json` | 9:15:22 am | 26 s. 1,305 records, MC_Complete 1.0, no VOID condition; H32b_SameUniverse DESCRIPTIVE; `label_not_a_verdict` sits only at `tests/H32b_SameUniverse` in the verdict file and nowhere in the record (SF2). |
| Tests, `python3 -m unittest osf/methodology/v1_29/scripts/tests/test_v1_29.py` from the repository root | 9:16:05 am | **26 tests, all pass, 33.9 s** (r1: 21), every socket blocked, no key. |
| Section diff, `python3 -I prereg/diff_sections_v1_29.py` r1 against r2 | after the last edit to r2 | 6 changed paragraphs in §2, §4 and §9, printed in `sections_diff_r1_r2_v1_29.txt`; none concerns H32b_Retest. |
| Voice, `voice_check.py --strings` | after the last edit | r2: 3 hard findings, all in text that stays as it is (the quoted "released, not validated", the §10 declaration copied from v1.26, the checker prompt's R3); r1 had 8. Entry 0: 1, the canonical phrasing "It was AKG only, not JBL" (CLAUDE.md). This file: 2, both the quotations in this row. No em dash in any file written at r2. |

All runs used `nice -n 10`, one at a time.

## Files

- New: `PRE_REGISTRATION_v1_29_DRAFT_r2.md`, this file, `void_risk_v1_29.py` / `.json`, `diff_sections_v1_29.py`, `sections_diff_r1_r2_v1_29.txt` (all in `prereg/`); `dryrun/sim_calibration_dec03/` (`sim_smoke_dec03.json` `d570c43b…3fc50`, `sim_cal_dec03.json` `def4a3e7…d4990`, `sim_cal2_dec03.json` `46b225e1…a6589`, copied unchanged from the lane's Dec 3 scratch folder).
- Changed: `scripts/build_parallel_set_v1_29.py`, `acquire_v1_29.py`, `score_v1_29.py` (SHA-256 `0bf2e875afcd5c29a711babe01ab2d21d7166b5f3e3ec05e435e938078949a9b`), `tests/test_v1_29.py`, `tests/e2e_synthetic_v1_29.py`; `dryrun/sim_v1_29.json`, `dry_run_score_v1_29.json`, `parallel_set_v1_29_dryrun.json`; `prereg/parity_v1_29.json`; `anchor/DEVIATIONS.md` (Entry 0, draft, each r2 change marked).
- Unchanged: r0, r1, `CHANGES_r0_to_r1.md`, the four prompt files, the cost, precision and pick-check files, `VENDORED_v1_29.json`, `model_verification_v1_29.json`, `build_probes_v1_29.py`, `simulate_v1_29.py`, and the other dry-run records.
