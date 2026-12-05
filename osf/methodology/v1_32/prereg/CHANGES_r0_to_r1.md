# v1.32: changes from DRAFT r0 to DRAFT r1

Lane C10, Sat 2026-12-05 from 09:05 CST (clock read). Source: review R45 of r0 (`_runner_tmp/r1205_ctl_R45/review-v1-32-prereg-r0-dec05.md`, SHA-256 `efa2a8703cb704e24b0bf5dd886a36ff989fe04aaf86472aa1fb9b0b8e524688`; 6 blocking, 11 should-fix, 9 nits) and the coordinator's message relaying it. r0 (`PRE_REGISTRATION_v1_32_DRAFT_r0.md`, SHA-256 `e158953726b35e39745ec864dc15a389c699efbbfec06ee4cf6d4062494ccedf`, commit `1e8ea11`) is unchanged. No paid call, no data read beyond structure and timestamps, no tag, no push.

## Blocking

| Item | What changed | Where |
|---|---|---|
| B1 | FALSIFIED now needs Δ_G ≥ 0.25. A chance-level ρ_G (p_perm ≥ .05) within 0.25 of the benchmark reads UNDETERMINED with its reason named. The guard fires on either leg's permutation p or shuffle p. H20_Gen_J2's guard reads J2's own legs. Tests for each cell (`test_b1_chance_path_is_undetermined`, `test_guard_reads_both_p_values`, `test_cells`). | §4.2, §4.3; `score_v1_32.h20_gen_verdict`, `noise_guard` |
| B2 | Judge-run days added to the wave table and §3.2 (t4 judged 2026-11-12, t1 to t3 on 2026-11-22, t5 from 2026-12-07; served ids are aliases); named as a lean of unknown sign; handled by a 60-window judge-run check in the batch (MC_JudgeRun, flag judge_run_drift) and in the verdict sentences. | §0, §3.1 item 2, §3.2, §3.3, §4.1, §4.3, §4.4 |
| B3 | Precision criterion A1 to A3 with its consequence (UNDETERMINED by design, decided now); if the full simulation can't run before the lock target, choice 3 lapses. Simulation scenarios added: retest drift, judge-run offset (alone and with an effect), selection on PASS, uniform shift; real structure of t1 to t4 with t4 standing in for t5 before the full run. Script written and smoke-run; run time stated as arithmetic on the smoke run. | §5; `simulate_precision_v1_32.py` |
| B4 | "No value this study scores exists today" reworded to "No TONE value has been computed at any wave", with the inputs' presence in the repository stated and what a lock before Stage J does and doesn't protect. Entry 0 gains Part F with R45's eight items. | §3.4; `anchor/DEVIATIONS.md` |
| B5 | Cap restated from the worst case v1.11's guard reserves: 125 windows plus a 5% repeat = 132 requests per judge, about US$10.15 at R45's per-request maxima; hard cap US$15, pause US$12, inside the program's US$100 per paper. Planning US$0.607184. If the guard splits a batch, the frozen record is assembled in submission order. | §3.3, §6; `cost_v1_32.py`, `cost_v1_32.json` |
| B6 | Kit built: TONE per wave through v1.21's functions, the three legs with both nulls and MQ7, the 9-decimal step in every draw, S-SPLIT, H20_Change_Naming, all verdict rules, study matrix, exactly-once refusal; 20 synthetic tests (all pass, parity test fails rather than skips when v1.21's scorer can't import); end-to-end dry run reaching CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED (floors, by design), NOT RUN, VOID and the judge-run flag. Still open and listed: loaders, re-coding with PG2, PG3, the full simulation, S-CAP5's rule, lock manifest; U0-add and the judge fork follow the lock as ex ante entries. | §14.1; `score_v1_32.py`, `dryrun_v1_32.py`, `dryrun/dry_run_v1_32.json`, `tests/test_v1_32.py` |

## Should-fix

| Item | What changed | Where |
|---|---|---|
| S1 | t5's date is 2026-12-03 (all 876 rows of `t5_raw.jsonl`; tag Thu Dec 3 08:04 CST); t4's is 2026-11-11 (all 990 rows), replacing r0's "Dec 3 to 6" and "Nov 10 to 11". Both counted from timestamp fields only. | §0, §3.1, §3.2, For Pablo |
| S2 | Selection on PASS stated (ρ_N selected upward, t4's noise shared) and sized in the simulation's PASS-selected shares. | §3.1 item 3, §5 |
| S3 | Sensitivity S-UNITS5 (units rated at all five waves). | §3.1 item 4, §7 |
| S4 | Same-day split-half benchmark S-SPLIT (seed 132040; floor 3 per half; Spearman–Brown). | §3.1, §4.1, §7; `split_reliability` |
| S5 | Judge-drift sample of 60 archived t3 and t4 windows in the batch, agreement only (planning US$0.29 of the US$0.61). | §3.3, §4.4 |
| S6 | v1.21's "a description, not a test" for t1 to t3 quoted, the defence stated, and listed as a limitation. | §3.2, §12 |
| S7 | Release sentences tied to this change and to the n brands rated at both waves. | §4.3 |
| S8 | Default: each study judges its own copy of shared t5 windows; v1.32's batch goes before v1.31's collection in the Dec 9 to 18 window. | §3.3, §6, Q7, Q8 |
| S9 | Latest safe bound stated as v1.21's `--freeze`, Sunday night kept as the target, the 24-hour rule noted. | For Pablo, §3.4, §6 |
| S10 | Flag lenient_benchmark when Δ_G < −0.10. | §4.2, §4.3; `test_lenient_flag` |
| S11 | Boundary tests expect fixed words (Δ_G rounded to 9 decimals before comparison); the v1.21 parity test can't skip. | §4.1; `test_boundaries_exact` |

## Nits

| Nit | What changed |
|---|---|
| 1 | Title date and status read Sat Dec 5, r1; v1.31 recorded at r2 (`e680902`). |
| 2 | t3's date cites the tag `v0.41-acquisition-locked` (committed 2026-11-09 16:15 UTC) beside v0.42 §1. |
| 3 | MQ7 printed and flagged for ρ_L and ρ_N too. |
| 4 | n_named counts t4's 97 capped windows (any judge outcome). |
| 5 | Each ρ bootstrap uses a fresh generator seeded 132020. |
| 6 | The CONFIRMED-but-shuffle case is written as the explicit condition. |
| 7 | `cost_v1_32.json` carries "L'Oréal Paris" with its accent. |
| 8 | PG1 also checks TONE at t1 to t3 against v1.21's exploratory file, under choice 3 only. |
| 9 | No em dashes; new text keeps semicolons down; the one "X, not Y" in r1's own words was rewritten (quotes and the copied declaration stay as their sources wrote them). |

## Defaults

The open questions' defaults are review R45's answers (§14.2), pending Pablo. Choice 3 (lock before Stage J) still needs his explicit ok.
