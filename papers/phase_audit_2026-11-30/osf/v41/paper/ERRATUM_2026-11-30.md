# v0.41 t3 longitudinal wave: erratum, 30 November 2026

Paper: *AIAS™ v0.41* (SSRN revision of 23 November 2026; OSF `v41/paper/`; the same PDF on thirdsystem.ai, SHA-256 ffcdcece…). The paper stays as published; this note sits beside it, beside the coding note of 25 November 2026 (`v41/CODING_NOTE_2026-11-25.md`) and the note of 10 November 2026.

Source: an audit of 30 November 2026, confirmed by a separate recompute that rebuilds φ from `k_per_model` in `osf/v41/v41_three_wave_table.csv` and recounts `osf/v41/data/v41_provenance.csv` without importing the program's scorer (program repository, branch `audit-phase-nov30`, `papers/phase_audit_2026-11-30/verify/g_v41.py`, `g_trunc.py`, `g_trunc2.py`). Rules: tag v0.41-prereg-r1. With φ in floating point the recompute reproduces every published value. **Every verdict stands: H_Phi_LongHorizon CONFIRMED, H_Horizon_Decay MARGINAL for both instruments, H_Drift_Dissociation CONFIRMED.**

## 1. Equal φ values ranked by rounding noise (Abstract; §1; §3.1, §3.3, §3.4; §4; Figures 1, 3, 4)

φ takes few distinct values, and the scorer computes it in floating point, so brands with the same exact φ can differ in the last binary digit and get different ranks. H_Drift_Dissociation also subtracts percentile ranks in floating point, where equal differences can differ in the same way.

With φ as an exact fraction and the percentile-rank differences in exact arithmetic (same data, same locked method):

| Statistic | Published | Ties ranked as ties |
|---|---|---|
| H_Phi_LongHorizon pooled ρ(φ t2, φ t3), n = 80 | 0.681 | 0.686 |
| Within-substrate sensitivity | 0.629 | 0.635 |
| Leave one substrate out, range | 0.637–0.730 | 0.645–0.732 |
| H_Horizon_Decay, φ: ρ(t1, t2) / ρ(t1, t3), n = 80 | 0.656 / 0.638 | 0.653 / 0.642 |
| D for φ (95% interval) | +0.019 (−0.132 to +0.168) | +0.011 (about −0.135 to +0.161) |
| H_Drift_Dissociation ρ, n = 80 (two-sided p) | 0.032 (0.777) | 0.026 (about 0.82) |
| Drift baseline ρ(φ t2, π̂ t2) | 0.151 | 0.158 |
| v1.8 two-wave reproducibility quoted in §1, §4 and gate P2, n = 83 | 0.645 | 0.642 |

The interval and p-values are from the recompute's own draw sequences. Gate P2 compares the scorer's floating-point value with v1.8's and still passes. These figures are separate from the coding note of 25 November 2026 (re-coding the typographic apostrophe moves 0.681 to 0.673); the combined effect of the two was not computed. Earlier internal checks gave 0.0315 and 0.027 for the drift value; each of those resolves the ties in only one of the two steps above.

## 2. What the truncation counts cover (§3.6; §5)

§3.6 says the MC_Truncation shares cover "all calls in the provenance record (including the 132 interrupted premium-spirits calls and the judge's coding calls for Claude Sonnet 4.5)". The scorer drops every provenance row whose phase is the recognition judge, so the 144 judge calls are not counted. The provenance file has 1,157 rows, and the shares cover 1,013. Claude Sonnet 4.5's 193 are 142 study calls, 22 interrupted calls and 29 calls logged as `B_code`: the premium-spirits Phase B step, which detects brand mentions by string match and then sends each answer that names a brand to Claude Sonnet 4.5 for an elaboration rating (`judge_elaboration_batch`, 200-token cap). Its one call that ended on the token limit is one of those 29. The coding log's label for that step, "deterministic brand mentions; no LLM", and DEVIATIONS Entry 3's "deterministic Phase B mention scan" describe the mention counts only.

§5 says Gemini 2.5 Flash "ended 35% of its calls on its token limit". That is 58 of 164 logged calls, which include the 22 interrupted calls (all of them cut off). Over the 852 scored calls (142 per model) the shares are: Gemini 2.5 Flash 36 of 142 (25%), Claude Opus 4.5 9 (6%), Gemini 2.5 Flash Lite 8 (6%), and none for Claude Sonnet 4.5, GPT-4o and GPT-4o mini. No score or verdict uses these shares.

## Where this is recorded

Corrections log entry 13 (thirdsystem.ai/corrections/); a dated note under the abstract on thirdsystem.ai/studies/v0-41/. The abstract keeps its published figures. The AIAS 2.0 erratum of the same date gives the same tie-corrected values where the synthesis quotes them. Fixes go into the paper's next revision.
