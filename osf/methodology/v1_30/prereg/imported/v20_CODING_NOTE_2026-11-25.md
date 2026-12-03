# v0.20 skincare (t₁): coding note, 25 November 2026

The brand-mention matcher used for the open questions (Phase B) looks for "Paula's Choice" written with a straight apostrophe (U+0027). An answer that writes "Paula’s Choice" with a typographic apostrophe (U+2019) was counted as not naming the brand. The fault was found in the t₄ wave (v0.42, erratum of 25 November 2026 on OSF `v42/`).

**In this study.** Five of the 36 open-question answers contain a typographic apostrophe or single quote (U+2019/U+2018). One of them names Paula's Choice (GPT-4o, question q3) and was counted as not naming it. With the typographic form read as an apostrophe:

- Paula's Choice: R_cat 10 → 11 (q3: 5 → 6).
- Cell C: total R_cat 87 → 88; mean R_cat 10.88 → 11.00; top-2 R_cat share 0.414 → 0.409.
- IL-gradient guard separation: 0.586 → 0.591 (threshold 0.10).
- **All four verdicts are unchanged:** H_Type2_emergence PARTIAL, H_Regime4_skincare FALSIFIED, H_Dissociation_substrate_generalization GENERALIZED, H_IdentityLoad_moderator NARROWED.

No other brand or answer is affected. The only other registry name with an apostrophe in the five omnibus categories is L'Oréal Paris (v0.21), and no v0.21 answer at t₁ is affected.

The paper, the data and the scores stay as published. This note records the difference. Method: the locked `score_v20.py` was re-run on the deposited Phase A and Phase B files, once as published and once with U+2019 and U+2018 replaced by U+0027 before matching. No model was called.
