# v1.31 (proposed): changes from DRAFT r1 to DRAFT r2

Written Sat 2026-12-05 from 08:51 CST (clock read) by lane C7. Source: review R40's second review of r1 (section "Second review: DRAFT r1" of `_runner_tmp/r1203_ctl_R40/review-v1-31-prereg-r0-dec03.md`, SHA-256 `c86e437f268ec17210e788ccc8aac22bb5d77c352541c96f75d52632f2caedb9`) and the coordinator's brief of Dec 5. r0 (`b8fe1828…b2b0`) and r1 (`PRE_REGISTRATION_v1_31_DRAFT_r1.md`, commit `cebae98`, SHA-256 `fbf772f4…911e`) and every r1 companion file are unchanged. r2 was built from r1 by `build_r2.py` (lane scratch), whose every edit had to match exactly one line. No paid call; no new computation; no threshold changed. These changes were made after the synthetic preview and before any real data (Entry 0, item 10).

| Item | r1 | r2 | Where |
|---|---|---|---|
| N1 H21_Same kept | a missed P6 removed H21_Same, and P6's consequence applied before P4's | P6's thresholds unchanged; its consequence now keeps H21_Same registered and prints its verdict with the share of simulated collections in which it was UNDETERMINED; P4's and P6's consequences both apply | §5.2 P6 row and note, §4.3, §5.3, §12 item 1, Q10 |
| N2 P9 rule | one free parameter, two targets, no failure rule | noise SD on the grid 0.2 to 3.0 (steps of 0.1) fitted to t5's run-1-to-run-2 ρ; baseline drift SD on the grid 0.0 to 2.0 fitted to v1.21's t4 to t5 ρ; nearest value, ties to the smaller; each within ±0.15 or **no lock, back to Pablo**; scenario drifts add to the baseline; P1 to P8 and P10 read on one run recorded before it is read, never re-run | §5.2 P9 row, §5.1, §14.1 item 8 |
| N3 P4 and H21_Same's role | P4 missed changed only the CONFIRMED sentence's naming of the gap | P4 never blocks the lock; new P10 (with no effect, H21_Same FALSIFIED in at most 5% in the calibrated world); if P10 is met, a FALSIFIED H21_Same_k turns a CONFIRMED H21_k into MARGINAL (downgrade only), otherwise report-only; this is Q11's default (R40's recommendation) pending Pablo; a missed P4 adds the simulated share to every CONFIRMED sentence | §4.2, §4.3, §5.2 P4 and P10 rows, Q11 |
| N4 preview | "no reason to add a third run" | adds that the preview decides nothing (no shuffle null, 199 permutations, possibly optimistic worlds) and the lock-time run decides | §5.3 |
| N5 small | | MC_Prime's interval stated as coarse (a flag only); during a pause, open batches run to completion with their worst cases reserved, and nothing new is sent until Pablo approves | §4.4, §6.1 item 3 |
| §0 inherits row | "Inherits, unchanged" | names v1.11's two halts as changed (next row) | §0 |
| Q10 default | keep P6 as written | R40's answer: change P6's consequence, keep its thresholds | §14.2 |
| Q3 | B named as R40's recommendation | adds R40's second-review reasons and the cost difference ($3.80 central, $8.93 high); stays Pablo's choice, A the silent default | §14.2 |
| Anchor | request to the coordinator | records that the runner will push this branch before Mon 2026-12-07 06:00 UTC, as the coordinator reported; r2's commit added to Entry 0, item 1 | header, §13, §14.1 item 1 |
| Status and files | r1 | r2 status, change log entry, file list, eleven open questions | header, §0, §13, §15 |

Not changed: probes, bands, floors, seeds, the TONE definition, judges, the guard's arithmetic, the COI paragraph, the predictions, the preview script and its outputs (r1's), and every criterion threshold.
