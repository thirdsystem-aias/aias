# v0.48 DEVIATIONS, continued (post-lock entries)

Entry 0 is in `anchor/DEVIATIONS.md`, which is part of the v0.48 lock manifest (`prereg/LOCK_MANIFEST_v0_48.sha256`, SHA-256 `a78f1f7a…2994`) and of the OSF ec6wh `v48/anchor` deposit; it is left unchanged. Later entries are appended here, never edited, following the v1.22 and v1.26 precedent (`postlock/DEVIATIONS_continued_v1_22.md`, `postlock/DEVIATIONS_continued_v1_26.md`).

## Entry 1 (ex ante, Thu 2026-12-03, about 4:30 pm CT (22:30 UTC); after the L5 acquisition lock, before any L5 answer is read)

**Type:** ex ante. This is the §9 step "Coder wrapper and scorer committed, with their SHA-256 in a DEVIATIONS entry, before any L5 answer is read" (§10, last paragraph). Written after tag `v0.48-L5-acquisition-locked` (bed6b12: 710 of 710 calls, 142 per alias, $1.99430455 recorded, 0 blocked, probe-hash gate 8 of 8). No L5 answer text has been read. Of the L5 folder this lane read only `budget_state_v48.json`, `run_summary_v48.json`, the provenance sidecar's metadata columns (substrate, phase, alias, returned model ID) and the `status` and `model_id` fields of the two v0.23 raw files. No model or API call was made. Coding and scoring have not been run.

### Files (new; no locked file changes)

| File | SHA-256 |
|---|---|
| `osf/v48/scripts/code_v48.py` (coder wrapper) | `2f08038babfeee7da2dcecd55a37fa864ff6a8ec8e948d5278020f1c3cf51455` |
| `osf/v48/scripts/score_v48.py` (scorer) | `12bbcd2cac5ef05ee0c40612ffa70334a3c6e6de5ebec1c625969f653459f996` |
| `osf/v48/scripts/tests/test_code_score_v48.py` (19 tests, on fakes) | `9425f4cb1080675aeb88ff0ed721a8b426141dac97f65c75adfae7fb6d50b769` |
| `osf/v48/scripts/tests/harness_code_v48.py` (fake Anthropic boundary, network off) | `62aa1a1f55b1149d3eb88027f99e87269fd72723baab856face7517ec5193ad2` |
| `osf/v48/scripts/tests/fakes_v48.py` (fake L5 folders: t3's locked data minus Sonnet 4.5) | `947ce435f259bc31be2b1bcf19b1514e755e7e306c836b4a22626d624cb86fed` |
| `osf/v48/postlock/code_v48_dry_run.json` (the coder's dry run on the real L5 folder) | `049fc056ca22eee7473e9c9bbaf369047dae6409cfff894d02825c6514b817c7` |

Both `code_v48.py --code` and `score_v48.py --run` refuse unless their two SHA-256 values above appear in this file. The 32 files of the lock manifest are unchanged (the scorer's gate G2 checks them).

### The §10 rules followed

1. **(i) t₃'s coder unchanged.** `osf/v41/scripts/v41_code_t3.py` (SHA-256 `448dc140…3f88`) is loaded from its file and its two functions `code_v19` and `code_v23` are called as they are. Only its module globals `ROOT` (this worktree) and `DATA` (`osf/v48/data`) are set from outside, the same output-path redirect t₃'s dispatcher used for its runners. The functions it calls (`osf/v19/acquire_v0_19.py`, `scripts/score_v0_23.py`) and its provenance shell (`run_acquisition_v41.py`, `v41_provenance.py`) are pinned by SHA-256 and unchanged.
2. **(ii) The v0.23 open answers go to `claude-sonnet-5-5` with t₅'s request settings,** through t₅'s proxy `osf/v45/scripts/code_t5_v0_45.py` `SuccessorJudgeClient`, imported unchanged (SHA-256 `4c54fc89…0301`; it also checks v0.42's coder blob `2d36735d…`). The proxy drops temperature, sends `thinking {"type": "between_tools"}` and `output_config {"effort": "low"}` and keeps the coder's `max_tokens` 10. The swap is made from outside: while the locked coder runs, `anthropic.Anthropic` returns a small router (`JudgeSwap` in `code_v48.py`) around a real client; the coder's own `JUDGE_MODEL` (`claude-sonnet-4-5`, 404 since Dec 3) is never sent.
3. **(iii) v0.42's scoring functions imported unchanged** (`osf/v42/scripts/score_v0_42.py`: `rho_pw`, `pi_hat`, `phi_panel`, `pair_arrays`, `perm_p_within`, `bootstrap`, `presence_test`, `verdict_gen`, `parity_p1`, `load_t3_table`, `write_outputs`), with v0.45's (`Wave`, `presence_P`, `verdict_stab`, `verdict_phi`, `_median_time`) and v0.41's t₃ extraction (`load_wave`, `phi_m`, `spearman`, `mc_completeness`). The scorer pins 12 reused files by SHA-256 and refuses the real run if any changed.
4. **Budget guard (§7).** Every request that is sent goes through the locked kit's guard and sidecar (`run_acquisition_v48.install_sdk_wrappers`, unchanged), with spend starting from the acquisition's recorded $1.99430455; pause $5, hard stop $10.

### Coding scope: all 120 v0.23 open answers, including the dropped model's

MC_Served at acquisition: `gemini-2.5-flash` was answered by `gemini-3.5-flash-lite` on 142 of 142 calls, so M5 is dropped from L5 and L5 becomes L4 (§3.3, §5.4). The coder still codes all 120 open answers, 24 per alias for all five aliases, because the locked text budgets and schedules 120 and keeps the dropped model's answers:

- §2.4: "v0.23 recognition (24 open answers × 5 models = 120)".
- §7: "v0.23 coding: 120 judge calls × $0.0028966 … = **$0.34759**"; §9: "Coding (120 judge calls), scoring once".
- §3.2: the dropped model "is dropped from L5 under §5.4, its answers are kept and reported descriptively, and the drop is labeled and recorded as a limitation".

Reporting the dropped model's answers descriptively needs its recognition codes. The scorer then excludes it from every test, exactly as §3.2 and §5.4 say: all statistics run on the retained models (L4), and the old series for t₃ is recomputed on the same four. Its answers appear only in `descriptives.dropped_models`, with no test and no verdict.

**Dry run** (`code_v48.py --dry-run`, real L5 folder, status and model fields only; `postlock/code_v48_dry_run.json`): 120 recognition judge calls planned (24 for each of the five aliases), matching §7. There is 1 alias-resolution probe (C2). No elaboration request is sent (30 possible, C3). Estimate 120 × $0.0028966 = $0.34759. Spend before coding is $1.99430455 (guard "running"), and the estimate after coding is $2.34189655, against the $5 pause and $10 stop. The dry run made 0 network calls.

### CHOICES (implementation choices the locked text does not fix; made before any L5 answer is read)

- **C1 Python.** Coding and scoring run under the system `python3` (3.14; numpy 2.4.4, scipy 1.17.1, anthropic 0.102.0), as v0.45's coder, J1 and scorer did (v0.45 LOCK_STEPS 8 and 13). `~/aias/.venv-v41` has no numpy, and `scripts/score_v0_23.py`, which the locked coder loads, imports numpy and scipy, so it cannot run there. The acquisition stayed in `.venv-v41` (§2.3). Tests: the test process uses only the standard library (run with `.venv-v41`); the coder and scorer run in subprocesses under `python3`.
- **C2 Alias probe.** The locked coder first sends a 4-token probe to check that its judge resolves, and halts if it does not. The wrapper keeps that check and sends the probe once to `claude-sonnet-5-5` with t₅'s settings and the coder's `max_tokens` 4: 1 request beyond the 120, reserved at most about $0.00004. It is recorded in the sidecar with phase `judge_probe`.
- **C3 Elaboration judge not sent.** `score_v0_23.score_phase_b` asks the judge for "elaboration" on each v0.23 category answer that names a brand. §10(ii) allows only the v0.23 open answers to go to the judge, and t₄ and t₅ skipped this judge (`code_t4_v0_42` runs it with `dry_run=True`). The router therefore refuses those requests without sending them. The locked function catches the refusal and records 0 for every elaboration. No §4 or §5 statistic reads that field. (At t₃ the coder sent 29 such requests to Sonnet 4.5; L5 differs from t₃ only in this unused field.)
- **C4 Where the coding step writes.** Coded files go where t₃'s coder writes them: `osf/v48/data/v19/phase_{a,b}_results.csv` and `osf/v48/data/v23/v23_phase_{a,b}_scored.json`. The guard state (starting at $1.99430455), the v48 sidecar of the judge requests, t₃'s provenance tee (redirected away from `osf/v41/data`) and `coding_record_v48.json` are new files under `osf/v48/data/coding/`. The acquisition's `budget_state_v48.json` and `v48_provenance.csv` are not modified.
- **C5 Coder run-once and preconditions.** `--code` refuses if any coded file or `data/coding/` exists, unless both v0.48 tags are on origin, unless this entry holds both SHA-256 values, if a pinned file changed, if another paid collection runs, or if the acquisition guard is not "running". The coding record stores the request counts, the probe's returned model, the spend and the R-levels by model.
- **C6 π̂ on L5.** Σ k ÷ answered Phase B calls of the retained models in the substrate (`score_v41.mc_completeness`, §4.1 "answered calls as denominator"). This equals k ÷ (6 · |P|) when complete. If the completeness listing is cut at 40 short cells, the scorer halts.
- **C7 φ on L5 (one run).** `score_v41.phi_m` on the retained models' k. It is defined only when every retained model has all 6 Phase B answers in that substrate (v0.42 N7 analogue).
- **C8 P on L5.** P = 100 · (C_P/|P| + 2π̂)/3, where C_P comes from t₃'s recognition extraction (`load_wave`: v0.19 to v0.22 yes/no, v0.23 R-levels) and |P| = the number of retained models (§4.4). t₃'s extractor (`score_v33.recog_v23`) counts every level except R0 as recognized, R_ERR included. The scorer reports the R_ERR count (`MC_Judge`) and flags it if above 0. N3's P is `score_v0_45.presence_P`, unchanged.
- **C9 N3 side.** `score_v0_45.Wave` on `osf/v45/data/t5_raw.jsonl` and `osf/v45/data/coded/` applies t₅'s own served-ID exclusion and drop rule. The N3 panel is the set of models not excluded in S0. π̂ N3 = `pi_hat(…, "S0")` (runs 1 to 3); φ N3 = `phi_panel(…, "S0")`.
- **C10 Retained L5 models.** A model is retained if MC_Served gives SERVED_AS_T3 (`mc_served_v48.check` on the acquisition sidecar) and at least 128 of its 142 calls were answered (§5.3). Labels: L5, reduced panel (L4), reduced panel (L3). With fewer than 3 models, the result is UNDETERMINED.
- **C11 C_Legacy_Continuity.** It uses the same retained models at t₃ (t₃'s locked data, `osf/v41/data`) and at overlap, with seed 480044 and v0.42 `presence_test`. `verdict_gen` labels map CONFIRMED to PASS, MARGINAL to MARGINAL, FALSIFIED to FAIL, and anything else to UNDETERMINED. With fewer than 3 retained L5 models, the result is UNDETERMINED.
- **C12 Verdict functions and seeds.** The primary and `H_Overlap_Index_Presence` use `score_v0_45.verdict_stab` (≥ 0.70 and p < 0.05 CONFIRMED; < 0.50 FALSIFIED; else PARTIAL; NaN UNDETERMINED). `H_Overlap_Index_Presence` uses seed 480041 (§4.4 "as §4.2"; v0.42 N4: an alongside variant re-uses its hypothesis' seed). `H_Overlap_Consistency` uses `score_v0_45.verdict_phi` (n < 40 UNDETERMINED) with seed 480043, and is UNDETERMINED with fewer than 3 L5 or 3 N3 models.
- **C13 §4.6 outcome when rows overlap.** Precedence: Not determined > No bridge > Weak bridge > Splice established. A continuity result of UNDETERMINED gives "Not determined". `takes_brands_off_watch` is true only for "Splice established".
- **C14 Index places.** Places are counted within a category (= substrate) by P: place = 1 + the number of brands with a strictly higher P, so ties share a place. Kendall τ_b is `scipy.stats.kendalltau` on places. Top-k is the set of brands with place ≤ k (ties included). Movers are brands with |place change| ≥ 3, listed by name (v0.23 IDs are named from `score_v0_23.REGISTRY`).
- **C15 Pooled descriptives.** ρ is `rho_pw` (centred within-substrate ranks). τ_b is the per-category τ_b weighted by brand pairs. Jaccard is the mean over categories. The share within one place and the mean absolute place change are taken over all brands. Per-category Spearman uses `score_v41.spearman`. A category gets the series-break label if its Spearman ρ of π̂ is below 0.30.
- **C16 Sensitivities.** All use seed 480045 and are descriptive. Each recomputes the primary statistic and reports its label under the primary rule and whether that label equals the primary verdict. They are: N3 on run 1 only; S-COI without Denon (v0.19), Eucerin (v0.20), BMW, Bentley and Chevrolet (v0.22) and Jack Daniel's (v0.23 S03), n = 106; S-Q (C17); and L5 at overlap vs the published L6 π̂ at t₃ (ρ, p, interval, no label). They are applied to the primary test only.
- **C17 S-Q on L5.** In every L5 Phase B answer, U+2019 and U+2018 become U+0027. Phase B is then re-coded by the same locked t₃ functions: v0.20 to v0.22 through `load_wave`, v0.19 through `acquire_v0_19.parse_phase_b`, v0.23 through `score_v0_23.score_phase_b` with `dry_run=True` (mentions only). Phase A files are copied, and no judge call is made. The N3 side uses v0.45's S-Q t₅ tables (`osf/v45/sensitivity/out/coded_t5`). The number of L5 answers holding either quote and the cells that change are reported. Check on the fake (t₃ minus Sonnet 4.5): 2 cells change (v0.20 Paula's Choice, v0.21 L'Oréal Paris), the two t₃ cells v0.45 Entry 2 reports.
- **C18 MC_Truncation.** Descriptive. For each alias × question type (yes/no, open v0.23, category, category v0.23) it counts calls whose finish reason is in `score_v41.TRUNC_REASONS`. Inputs are L5 provider calls (`v48_provenance.csv`) and t₃'s (`v41_provenance.csv`), with Sonnet 4.5 and judge rows excluded and retries included.
- **C19 MC_Gap.** The L5 median timestamp of the acquisition sidecar rows minus the median S0 call time of t₅ (`score_v0_45._median_time`), in days. It is flagged outside 0 to 14.
- **C20 Gates.** G1: `run_acquisition_v48.hash_gate` now (8 of 8) and the acquisition record `probe_hash_check_v48.json`. G2: every file of `LOCK_MANIFEST_v0_48.sha256` (32) has its locked SHA-256, so the kit tests (17 of 17 at the lock) and the runners they check are the ones that ran; the scorer does not re-run the kit tests. G3: v0.42 `parity_p1`, unchanged (L6 t₃ k, π̂ and φ recomputed from t₃'s data equal `v41_three_wave_table.csv` exactly, 112 brands, before Sonnet 4.5 is removed). Any gate failure halts scoring.
- **C21 MC_NoOverlap.** The scorer records that the kit's one-collection check passed at the start (the acquisition ran). The after-run log check is manual and goes in a DEVIATIONS entry; the scorer cannot check it.
- **C22 MC_Budget.** Acquisition plus coding spend, read from the coding record, against the $5 pause and the $10 stop.
- **C23 Dropped models (§3.2).** For each dropped model the scorer reports calls answered, recognition share, mean π̂, and ρ_pw (no p, no verdict) of its own π̂ against the retained L5 at overlap, against N3 S0, and against its own t₃ π̂.
- **C24 Scorer run-once.** The marker `osf/v48/_scoring_started_v48` is created exclusively before scoring. `--run` refuses if the marker or `v48_verdicts.json` exists, if a coded file or a "done" coding record is missing, if a tag is not on origin, if this entry lacks either SHA-256, or if a pinned file changed. A halted scoring leaves the marker, so a second attempt needs a DEVIATIONS entry first.
- **C25 Outputs.** `osf/v48/v48_verdicts.json` and `osf/v48/v48_brand_table.csv` (v0.42 `write_outputs`). The verdicts file includes the SHA-256 of every input.
- **C26 Draws.** 10,000 permutations and 10,000 bootstrap resamples (§4.1) through v0.42 `presence_test`. The permutation p is one-sided, with y shuffled within substrate. The bootstrap resamples brands within substrate and uses the percentile 95% interval.

### Tests (fakes only; no model call; network off for every coder run)

`osf/v48/scripts/tests/test_code_score_v48.py`: 19 tests, all pass (`~/aias/.venv-v41/bin/python -m unittest osf/v48/scripts/tests/test_code_score_v48.py`, Thu Dec 3). They cover:

- the dry run on the real L5 folder (120 planned, $0.34759, $1.99430455 start, 0 requests, 0 socket attempts);
- a full coding run on a fake L5 folder: 121 requests (1 probe at 4 tokens, 120 recognition at 10), all to `claude-sonnet-5-5` with no temperature and t₅'s `extra_body`; 0 elaboration requests sent; guard spend from $1.99430455; the acquisition budget file and `osf/v41/data/v41_provenance.csv` unchanged; refusals of a second run and of the test flags on the real folder;
- the scorer on fake L5 = t₃ minus Sonnet 4.5: G1 8 of 8, G2 32 files, G3 112 brands; continuity ρ = 1 and PASS, as it must be when the two legacy halves are the same data;
- S-COI n = 106 and S-Q n = 112; an MC_Served substitution giving L4 with the dropped model reported descriptively; three substitutions giving UNDETERMINED / "Not determined";
- run-once and missing-coded-file refusals; the verdict and outcome rules; the 12 pins.

The locked kit tests still pass: `test_kit_v48.py`, 17 of 17.

### Commands (not run; each needs Pablo's go and no other paid run on the Mac)

1. Coding (paid, about $0.35): `cd ~/aias/_worktrees/option-b-kit && (PYTHONDONTWRITEBYTECODE=1 nohup python3 -u osf/v48/scripts/code_v48.py --code > osf/v48/data/code_v48.log 2>&1 &)`. The log must stay outside `data/coding/`, which the run creates. Commit the coded files, `data/coding/` and the log.
2. Scoring, once: `cd ~/aias/_worktrees/option-b-kit && (PYTHONDONTWRITEBYTECODE=1 nohup python3 -u osf/v48/scripts/score_v48.py --run > osf/v48/score_v48.log 2>&1 &)`. Commit the outputs.

**Effect on inference.** None. No hypothesis, threshold, seed, panel, probe or decision rule changes. The choices above fill gaps in the locked text and are fixed now, before any L5 answer is read.

## Entry 2 (ex ante, Sat 2026-12-05, about 10:20 UTC; before any L5 coding, before any L5 answer is read)

**Type:** ex ante. It changes the scorer after the independent code review of Entry 1 (review lane r1205v48review, Dec 5) and before `code_v48.py --code` or `score_v48.py --run` has been run. No L5 answer text was read. The review read only the metadata columns of the acquisition sidecar, `probe_hash_check_v48.json` and `budget_state_v48.json`. No model or API call was made. `code_v48.py` is unchanged.

### Files

| File | SHA-256 |
|---|---|
| `osf/v48/scripts/code_v48.py` (unchanged) | `2f08038babfeee7da2dcecd55a37fa864ff6a8ec8e948d5278020f1c3cf51455` |
| `osf/v48/scripts/score_v48.py` (changed) | `26ec63dd56cd68e978db9048bba567210da77ed5ae8f7ac1b7ed5859a856bceb` |
| `osf/v48/scripts/tests/test_code_score_v48.py` (changed; 24 tests) | `fab9e8479f62e89735125765ead35ff1ec9a8371b5a585d080b7c67081e2cf76` |
| `osf/v48/scripts/tests/harness_code_v48.py` (unchanged) | `62aa1a1f55b1149d3eb88027f99e87269fd72723baab856face7517ec5193ad2` |
| `osf/v48/scripts/tests/fakes_v48.py` (unchanged) | `947ce435f259bc31be2b1bcf19b1514e755e7e306c836b4a22626d624cb86fed` |

The Entry 1 SHA-256 of `score_v48.py` (`12bbcd2c…`) no longer describes the file that will run; the value above does. No locked file changed: the 12 reused-code pins, the 32 files of the lock manifest, `score_v0_23.py` and `score_v33.py` are untouched.

### Changes

1. **R_ERR is "not coded" (replaces the R_ERR part of C8).** If the judge request fails (an API error or a request blocked by the guard), the locked `score_v0_23.judge_recognition` writes R_ERR. t₃'s extractor `score_v33.recog_v23` then counts that as recognized, while the N3 side (`code_t4_v0_42.r_level_to_binary`, used by `score_v0_45.presence_P`) counts it as None. §4.4 defines C_P as the number of models *coding the brand recognized*, and a failed judge call codes nothing. The scorer now maps every v0.23 Phase A code through `r_level_to_binary` in a wrapper step (`recog_codes` in `score_v48.py`). R_ERR becomes None on every legacy wave (L5 at overlap, t₃, and rounds 1 and 2). It is left out of both C_P and |P|: the recognition share is taken over the retained models that have a code, as on N3. Every other code must equal t₃'s extractor, or scoring halts. `MC_Judge` reports `r_err_L5_overlap` and `r_err_t3`. **t₃'s archived codes have 0 R_ERR** in `osf/v41/data/v23/v23_phase_a_scored.json` (144 rows), as do t₁ (`osf/v23/data`) and t₂ (`osf/v34/data/v23`), so no published value changes. Recomputed under this rule, L6 C_P (and π̂) for t₁, t₂ and t₃ equal v0.41's locked `v41_three_wave_table.csv` on 112 of 112 brands each. C_Legacy_Continuity uses π̂ only, which recognition does not enter.
2. **Old series, rounds 1 to 3 (§5.4).** Rounds 1 and 2 are archived and coded in the repo at v0.41's certified layouts (`score_v41.LAYOUT`): t₁ is `osf/v19`–`osf/v22` with `osf/v23/data`, and t₂ is `osf/v34/data`. Both are complete (852 of 852 calls each). `descriptives.old_series_L5` recomputes π̂ and P for rounds 1 to 3 on the retained L5 models. It includes an L6 parity check against the three-wave table (π̂ and C_P; information, not a gate), the R_ERR count and the input SHA-256 of each round. It also reports "places moved" only between overlap L5 and round 3 L5 (§4.7). The brand table gains `pi_L5_t1`, `pi_L5_t2`, `P_L5_t1`, `P_L5_t2`, `P_L5_t3`, `place_L5_t3` and `place_L5_overlap`. This output is descriptive, and no test or verdict reads it. If a round's files are missing, the output records them as MISSING, listing the files that were looked for.
3. **MC_Truncation shares (adds to C18).** Each cell now reports `share` = truncated ÷ calls beside the counts. The reason is that t₃ has 46 v0.23 open calls per model (an interrupted pass included) where L5 has 24.

### Tests (fakes only; network off for the coder runs)

`test_code_score_v48.py`: 24 of 24 pass. Five tests are new:
- MC_Truncation shares;
- old series rounds 1 to 3 recomputed, with parity passing for all three rounds and R_ERR 0;
- R_ERR = None out of C_P and |P| on a fake with 5 injected R_ERR codes;
- the scorer reports `r_err` 5 / 5 / 0;
- a missing round is recorded as MISSING.

`test_kit_v48.py`: 17 of 17 pass.

**Effect on inference.** None. No hypothesis, threshold, seed, panel, probe or decision rule changes. Change 1 can only matter if the coding run returns R_ERR, and it then aligns L5 with the rule N3 already uses.

## Entry 3 (ex ante, Sat 2026-12-05, about 6:15 pm CT (00:15 UTC Sun); after L5 coding, before scoring; no v0.48 statistic exists)

**Type:** ex ante. This is the manual after-run log check that CHOICES C21 and §5.1 (MC_NoOverlap) assign to a DEVIATIONS entry ("the run log is checked afterwards"; "the after-run log check is manual and goes in a DEVIATIONS entry"). It is done before `score_v48.py --run`, which has not been run: `osf/v48/_scoring_started_v48` and `v48_verdicts.json` do not exist. No scored statistic was opened or computed. The check read only the run log, the arming script, and the sidecar's `substrate`, `phase`, `alias` and `timestamp` columns (counts and times). No L5 answer text was read, and no model or API call was made. Approval: Pablo, Sat 2026-12-05, 4:48 pm CT, "As you suggest ok", to the default that the runner does the C21 check, files this entry, the control chat deposits it, and then scoring runs once.

### The rule checked

§5.1 MC_NoOverlap: "no other paid collection on the Mac during L5: the kit refuses to start while one runs, and the run log is checked afterwards." The scorer records only the first half (`kit_check_at_start`) and marks the second as manual. The locked text does not say what the log check must show, so this entry fixes it, before scoring, as three conditions. PASS needs all three.

1. **One run, no restart.** The run log shows one arming, one launch, one clean exit, with no refusal, resume (`--append`) or traceback.
2. **The kit's one-collection check ran and passed.** The log shows the probe-hash gate result and then calls, with no "another paid collection is running" refusal. The kit ran `other_paid_collections()` (patterns `run_acquisition_v`, `acquire_v0_`, `collect_v0_`, `run_t3_chain`, `run_v0_19.py`, `arm_kit`, `acquire_phase_`, `pull_v`) before the first call, and the arming command did not pass `--skip-overlap-check`.
3. **Nothing else paid ran on the Mac in the window.** Every one of the 710 sidecar timestamps lies between the log's launch and exit lines, and no other collection's output or sidecar on the Mac carries a timestamp in the window.

### What was checked and the result

The window is the log's `launch 2026-12-03T20:00:01Z` to `exit 0 at 2026-12-03T20:46:16Z` (Dec 3, 2:00 to 2:46 pm CT).

| Check | Result |
|---|---|
| Log lines `armed`, `launch`, `exit` | 1, 1, 1; `exit 0`; the arm script starts the kit once and has no `--append` and no `--skip-overlap-check` |
| `refused`, `append`, `resum`, `Traceback`, `another paid`, `Error` in the log | 0 matches other than the two kit summary lines `Errors:    0` (80 successes, then 30 successes) |
| Probe-hash gate in the log | `probe-hash gate: 8 of 8 match` |
| Kit summary line | `substrates_run` v20, v21, v22, v23, v19; `guard_state` running; `spent_usd` 1.99430455; `blocked_calls` 0; `hash_gate` 8/8 (equals `run_summary_v48.json`) |
| Sidecar rows | 710 (142 per alias, five aliases); v20, v21, v22, v23 150 each, v19 110; first 2026-12-03T20:00:02.695998+00:00, last 2026-12-03T20:46:15.897427+00:00; 710 of 710 inside the log window |
| Other sidecars with a timestamp in 20:00 to 20:49 UTC (all `*provenance*.csv`, `*sidecar*`, `budget_state*.json` modified after 1:58 pm CT under `~/aias/_worktrees`) | 1 hit: `_runner_tmp/r1203k/dbg/l5/v48_provenance.csv`, a test fixture of the fake L5 folder (fixed one-second steps from 20:00:01, fake costs, different SHA-256, written 4:26 pm CT). It is not a collection and made no call. All other files: 0 rows |
| Files modified 1:55 to 2:50 pm CT on Dec 3 under `~/aias`, `~/Library/Logs`, `/tmp`, `/private/tmp` (other than the L5 data and log) | Report and OSF-staging work files (builds, receipts, PNGs, notes), and two offline scorer logs (`v1.25` stage 1, 1.6 s; `v1.14` stage 2, 8 s) that call local CSVs and made no provider call. No other collection log, sidecar or response file |
| Processes matching the kit's paid patterns when checked (Sat 6:10 pm CT) | none (informational; the Dec 3 window cannot be re-observed) |

**Result: PASS (MC_NoOverlap).** Conditions 1, 2 and 3 hold on the numbers above. The limit is the evidence class: a run log and file timestamps show no other paid collection in the window, and the kit's process check was made once at start. A paid call made from outside the Mac, or by a process that left no file, would not appear in them. The check does not cover the coding run (Dec 5, 9:09 to 9:15 am CT, 120 judge calls and 1 probe), which §5.1 does not name.

### Files read (SHA-256)

| File | SHA-256 |
|---|---|
| `_runner_tmp/r1203_ctl_L5/L5_run_v48.log` (run log, 74,743 bytes, outside the repo) | `9f879db0927fb576b3a4a23fef3c15ae6dc9440df4a125ba1095f2788737a544` |
| `_runner_tmp/r1203_ctl_L5/arm_L5_v48.zsh` (arming script, outside the repo) | `979023b912bcb4a67526695134939e30b1a160372dde43ccd4e1349e07da28b8` |
| `osf/v48/data/v48_provenance.csv` (sidecar, 710 rows; timestamps and counts only) | `36435baebad9e75b2be07dd3eac2de80def2ca06a1582b3a6909f1166b6a7072` |
| `osf/v48/data/run_summary_v48.json` | `16995818369fbd4203242bc73dc65df32ae2b12020830bf69aa290a1b8c6367b` |
| `osf/v48/data/budget_state_v48.json` | `e6e712cb074c1039efdf32c95123c26dc68f5396481a813dab8d42130a8a8eb1` |
| `osf/v48/data/probe_hash_check_v48.json` (gate 8 of 8) | `5b042b4322ba4a87d6f98f2613981c6787c3a03fc11c66242583238e93b9bd29` |

### What did not change

This entry adds text to this file and nothing else. `code_v48.py` (`2f08038b…1455`), `score_v48.py` (`26ec63dd…bceb`), the tests, the 32 locked files, the acquisition and coding data, and every threshold, seed, panel, hypothesis and decision rule are as in Entries 1 and 2. The scorer's `MC_NoOverlap` field will still print "manual (run log), recorded in DEVIATIONS; not checkable here"; this entry is that record. Scoring has not run.

**Effect on inference.** None. A PASS leaves every locked rule and result path as it was. Had the check failed, the failure would have had to be recorded and reported with the L5 round, which the scorer could not have done by itself.
