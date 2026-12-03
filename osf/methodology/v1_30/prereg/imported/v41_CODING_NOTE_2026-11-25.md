# v0.41 (t₃ wave of the omnibus): coding note, 25 November 2026

The brand-mention matchers used for the open questions (Phase B) look for "Paula's Choice" (v0.20 skincare) and "L'Oréal Paris" (v0.21 cosmetics) written with a straight apostrophe (U+0027). An answer that writes either name with a typographic apostrophe (U+2019) was counted as not naming the brand. The fault was found in the t₄ wave (v0.42, erratum of 25 November 2026 on OSF `v42/`). These are the only two registry names in the five categories that contain an apostrophe. The v0.23 matcher already accepts both forms.

**In the three waves this study compares:** 3 answer cells were counted as not naming a brand that they name. At t₁, Paula's Choice (GPT-4o, question q3). At t₂, none. At t₃, Paula's Choice (GPT-4o mini, q6) and L'Oréal Paris (GPT-4o, q1). With the typographic form read as an apostrophe in all three waves:

| Test | Published | Re-coded | Verdict |
|---|---|---|---|
| `H_Phi_LongHorizon` (ρ, n = 80) | 0.681 | 0.673 | CONFIRMED, unchanged (p_frame 0.0001 → 0.0003; frame-null 95th percentile 0.5095 → 0.5078) |
| `H_Presence_LongHorizon` (per-substrate ρ) | 0.927–0.976 | 0.927–0.976 (skincare 0.941 → 0.942, cosmetics 0.941 → 0.950) | CONFIRMED, unchanged |
| `H_Horizon_Decay` (D for φ; D for π̂) | +0.019; +0.002 | +0.027; +0.001 | MARGINAL for both, unchanged (both intervals still span zero) |
| `H_Drift_Dissociation` (ρ) | 0.032 | 0.023 | CONFIRMED, unchanged |

Also changed: pooled within-substrate ranks 0.629 → 0.621; leave-one-substrate-out 0.637–0.730 → 0.627–0.731; φ ρ(t₁,t₃) 0.638 → 0.629.

Gate P1 compares t₁ φ with v1.8's published values, which hold the original coding of the t₁ answer. Re-coding that answer makes P1 differ for one brand (Paula's Choice, φ 2.126 → 1.870). This is expected: the comparison above is a sensitivity analysis, not a re-run of the locked study.

The paper, the data and the scores stay as published. This note records the difference. Method: the locked `score_v41.py` was run on a copy of the deposited files, once as published and once with U+2019 and U+2018 replaced by U+0027 before matching in v0.20 and v0.21. No model was called.
