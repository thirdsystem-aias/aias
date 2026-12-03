# v1.8 Mean-Independent Consistency Instrument: second erratum, 30 November 2026

Paper: *A Mean-Independent Consistency Instrument* (v1.8; SSRN 6963359; OSF `methodology/v1_8/`; the same PDF on thirdsystem.ai). The paper stays as published; this note sits beside it and beside the erratum of the same date (`ERRATUM_2026-11-30.md`). If that erratum has not yet been posted, this text goes into it as item 5 and this file is not posted.

Source: an audit of the phase papers of 30 November 2026, confirmed by a separate recompute that rebuilds φ from `k_per_model` (program repository, branch `audit-phase-nov30`, `papers/phase_audit_2026-11-30/verify/g_v41.py`). The t1 and t2 φ values it uses are the ones the v0.41 parity gates matched to `v1_8_instrument_table.csv` (P1: 112 of 112 rows, largest difference 0.0). **No verdict is affected.**

## Two-wave reproducibility (Abstract; §4.6; Figure 4 caption; §5)

The paper reports ρ(φ(t1), φ(t2)) = 0.645 (n = 83). φ takes few distinct values, and computed in floating point, brands with the same exact φ can differ in the last binary digit and get different ranks. With φ as an exact fraction, so that equal values share a rank, the figure is 0.642 (n = 83). The figure is supplementary and non-gating. Item 1 of the erratum of the same date reports the same effect on the per-framing mean-independence values.

## Where this is recorded

Corrections log entry 14 (or entry 11, if merged); a sentence in the dated note under the abstract on thirdsystem.ai/studies/v1-8/. The abstract stays as published. The v0.41 and AIAS 2.0 errata of the same date give 0.642 where those papers quote 0.645.
