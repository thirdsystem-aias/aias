# Final confirmation wave (t6): rehearsal scaffolding and what is missing

Mon 2026-11-30, AIAS 5.0 lane of the AIAS runner, SYNTHETIC only. Nothing collected, called, paid, tagged or deposited.

**Which study this is.** The run order named "the final confirmation study (part of AIAS 6.0)". Under the Nov 12 release rule the validated release is AIAS 5.0, and its confirmation is the t6 wave: the t4 design repeated on the same three model IDs about three months later (target Fri 2027-02-12, v0.42 section 6), carrying three-month stability (#61, #49 to #51) and the confirmation runs of 5.0's calibration and dissociation (STILL_NEEDS_aias_5_0.md row 19, B5). The report design system lists "final confirmation" as a Tier 1 Flagship report. If Pablo meant something else by "final confirmation", this file covers only the t6 wave.

## What exists

- `osf/t6/prereg/PRE_REGISTRATION_t6_DRAFT_r0.md` on `aias-5.0-draft` (b1b024a): DRAFT r0, not locked. Its tests are "as v0.45 with t6 in place of t5" (sections 2.2 to 2.7), seeds 460041 to 460046 proposed, model IDs and prices [VERIFY AT LOCK], cost [OPEN] until t5's usage.
- v0.45's locked t4 to t5 scorer and generator (`~/aias/_worktrees/v0.45/osf/v45/scripts/score_v0_45.py --synthetic`, `tests/make_synthetic_t5.py`, at 47f1748).

## What the rehearsal did

`rehearsal/scripts/rehearse_t6_confirmation.py OUT [--sd 1.2] [--draws 1000]` writes a SYNTHETIC t4 wave and a SYNTHETIC wave dated 2027-02-12 with v0.45's own generator, scores them with v0.45's scorer unchanged (read-only use of the v0.45 worktree), and maps its verdicts to the AIAS 5.0 tokens T6_PRES_RHO, T6_PRES_N, T6_PRES_V, T6_CONS_RHO, T6_CONS_V and T6_DRIFT_V.

| Run | t6 noise (sd) | Generate | Score (1,000 draws) | Verdicts |
|---|---|---|---|---|
| t6 | 1.2 | 2.2 s | 7.0 s | Presence CONFIRMED (ρ 0.856, n 112), Consistency CONFIRMED (0.549), Drift CONFIRMED, Search Presence CONFIRMED |
| t6_noisy | 2.5 | | | Presence CONFIRMED (0.739), Consistency FALSIFIED (0.300), Drift CONFIRMED |

Then `T6=<v45_verdicts.json> zsh rehearsal/scripts/chain_aias5.sh G5 ...` carried those numbers through the AIAS 5.0 data lock (`--t6`), paper, report and site content (case G5T6 in `RUNBOOK_aias_5.0.md`; every page looked at).

At 10,000 draws (the locked count) the score step will take longer than 7 s; it was not timed here.

## What is missing (precisely)

1. **The t6 pre-registration lock.** DRAFT r0 needs r1 with t5's recorded usage (cost re-estimate), the vendor re-check, the phase number ([OPEN]), Pablo's T6-D1 to T6-D4, 24 hours, and an OSF Registries entry (2027 deposit convention; the Zenodo token first). Proposed lock ~Tue 2027-01-19, latest Wed 2/10.
2. **A t6 scorer.** v0.45's scorer runs on a t6 wave only if the file is named `t5_raw.jsonl`, and it writes v0.45's hypothesis names (H_Stab_Presence ...) and seeds, not t6's (H_Stab3m_* , 460041 to 460046). A fork must also add `H_Stab_t5t6_Presence` (three waves, section 2.3), the 9 x 9 run-pair matrix over t4, t5 and t6 (section 2.5), MC_Gap with its flagging range ([OPEN]), and the Grounding leg carried from v1.22 HB45 (section 2.7).
3. **An acquisition script and a dry run** for t6 (fork of `acquire_v0_45.py`), and the coding step with the J1 judge (`claude-sonnet-5-5`).
4. **The 5.0 confirmation runs on t6** (calibration and dissociation, B5): they belong to the 5.0 release pre-registration, which is not drafted.
5. **Paper and report.** No template, content module or builder exists for a separate "final confirmation" paper or report. Today its numbers enter the AIAS 5.0 paper and report through the T6_* tokens. Whether t6 also ships on its own (v0.45 had its own paper) is Pablo's call.
6. **The drift word in 5.0's text.** v0.45's drift test says CONFIRMED when there is no drift; the 5.0 report row "No change beyond run-to-run noise" prints it raw (RUNBOOK_aias_5.0 item 4).
