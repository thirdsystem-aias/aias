# Methodology papers v1.6, v1.7, v1.8: independent audit of Nov 30, 2026, checked entries (DRAFT, not posted)

Status: draft for Pablo's decision. Nothing here is on OSF, SSRN or the website. The published PDFs and every published figure stay unchanged; these are erratum items and draft rows for the corrections log (`claude/corrections-log-r1-final.md`), in the format of `papers/aias_1_0/corrections/AUDIT_2026-11-30_entries_DRAFT.md` (branch audit-aias20-v040-nov30). Items 1 to 4 overlap with AIAS 1.0 erratum items 11, 12 and 14 on that branch: the same errors originate in the v1.6 paper and its scorer, and are listed here so the v1.6 paper gets its own note.

Checked against (all byte-identical to the committed sources; checked with `cmp`):
- v1.6: tag v1.6-prereg-r1 (f10616a, 2026-05-22 22:38:11 −0400), `methodology/v1_6/aias_v1_6_outline.md`; commit 13f2b65 (2026-05-22 23:03:42 −0400): `osf/methodology/v1_6/scoring/score_v1_6.py`, `.../v1_6_retrospective_v0_20.json` and `_v0_21.json` (scoring_timestamp 2026-05-23T02:49Z = 22:49 −0400), `.../reference_vocabs/cosmetics_v021.json`, `prereg/v0_20_registry.json`, `prereg/v0_21_registry.json`, `osf/v20/phase_{a,b}_results.csv`; `osf/v21/phase_{a,b}_results.csv` (first committed a785b27).
- v1.7: tags v1.7-prereg-r1/r2/r3 (7d94ac3 / f75552d / ce731c3, 2026-06-04 08:07–08:56 −0400), `prereg/v1_7_cpc_consistency_content.py`; branch v1.7-cpc-lock / v1.8: `osf/methodology/v1_7/data/v1_7_cpc.csv` (first committed 66febd0, 2026-06-04 09:55), `papers/v1_7/v1_7_ssrn_paper_draft.md`; commit 6d6b3b2 (2026-06-03 15:33 −0400): `osf/v30/data/v30_cpc.csv`.
- v1.8: tags v1.8-prereg-r4 (16ae2ae, 2026-06-17 21:36), v1.8-results-r1 (85d2202, 21:54); branch origin/v1.8 (f856db5): `prereg/v1_8_consistency_instrument_content.py`, `scripts/score_v1_8.py`, `osf/methodology/v1_8/v1_8_instrument_table.csv`, `.../v1_8_verdicts.json`, `papers/v1_8/v1_8_ssrn_paper_draft.md`.
- Published PDFs: website origin/main (1677e79) `public/files/papers/v1_{6,7,8}_ssrn_paper.pdf` (identical to the auditor's copies). Page numbers below are PDF page indices (pdftotext).
- Website text: origin/main `content/abstracts.json`, `content/plain.json`, `content/methodology.json`.

Recompute: separate scripts in `verify/` (`recompute_v16.py`, `recompute_v17.py`, `recompute_v18.py`; each takes the folder holding the inputs above). They do not import the program's scorers. v1.6: accent-stripped, word-boundary brand match over the 36 Phase B responses, bootstrap as locked (10,000, percentile, seed 1621 + ord(cell)). v1.7: CV from `r_per_model`. v1.8: φ from `k_per_model` (M = F = 6), Spearman with and without float ties resolved (values rounded to 1e-10).

## Verification pass (Nov 30, independent recompute)

| Item | Verdict | Evidence |
|---|---|---|
| 1 | CONFIRMED | v0.20 Cell A (Prestige) per-brand (R_cat, R_cult): Estée Lauder (1, 0), La Mer (2, 7), Sisley (0, 2); Lancôme, Dior Beauty, Chanel Beauty, La Prairie, Clé de Peau Beauté all (0, 0). Post-attrition n = 3 < 5 → INDETERMINATE (outline lines 65, 171). The scorer sets n = registry size and never applies attrition |
| 2 | CONFIRMED | Cell A δ = +0.75 [−0.25, +2.125]: not CONFIRMED/PARTIAL (both need A δ < 0), not FALSIFIED (A CI includes 0). PARTIAL came from score_v1_6.py's final `else` ("Mixed signal … no clear FALSIFIED or CONFIRMED path"), which is not in the locked matrix; reason string in v1_6_retrospective_v0_20.json |
| 3 | CONFIRMED | v0.21 n = 8: A −3.125 [−6.00, −0.25] (as published). Chantecaille (0, 0) drops: A n = 7, δ −3.571 [−6.571, −0.571]. B unchanged +7.125 [+4.75, +10.25]. Cell C: CoverGirl, Revlon, Wet n Wild, Milani (0, 0), n = 4 → gradient "not evaluable"; CONFIRMED stands on focal cells |
| 4 | CONFIRMED | v1.6 §3.4 (PDF p. 10) calls Cell A "heritage/clinical (CeraVe, La Roche-Posay, Eucerin …)" and Cell C "mass/drugstore (Cetaphil, Neutrogena …)"; §5 "skincare's clinical/dermatologist Cell A". Registry: A = Prestige, C = Clinical / dermatologist-recommended; Neutrogena is on no v0.20 cell |
| 5 | CONFIRMED | Tag f10616a 22:38 contains only the outline. Scoring 22:49 (both retrospective JSONs). Scorer and cosmetics_v021.json first enter git at 13f2b65, 23:03, 25 min after the tag and 14 min after scoring; the vocabulary file declares `lock_state: v1.6-prereg-r1` though it is not in that commit |
| 6 | CONFIRMED | v30_cpc.csv (6d6b3b2, Jun 3) holds `cpc_raw` (CV) for the same v0.20–v0.22 brands; v1.7 r1 locked Jun 4. The r1 statement itself cites "the set validated in the v0.30 CPC pilot", and r3 says the computation "reconciles with osf/v30/data/v30_cpc.csv at max|delta| = 2.2e-16" |
| 7 | CONFIRMED | v1_7_cpc.csv: Lancôme C_P 6, Chanel Beauty 3, Dior Beauty 3 (recomputed from v20_a.csv: 6, 3, 3). In-market 67, defined 38 (57%), N/A 29 (43%), N/A with C_P = 6: 23 → 23/67 = 34%; six N/A brands have C_P 0–5 |
| 8 | CONFIRMED | Locked r1–r3 `falsified_if`: "A material fraction of in-market brands return N/A -> floor is mis-set." Paper §3.3 (PDF p. 5): "Under the pre-registered reading, the high undefined fraction reports this gap as a finding rather than signalling a mis-set floor." |
| 9 | CONFIRMED | 38 defined brands: CV/(1/√mean) median 0.467, IQR 0.34–0.64, range 0–1.35; 7 of 38 (18%) within ±25% of the curve. ρ(CV, mean) = −0.766 reproduces |
| 10 | CONFIRMED | φ reproduces the table exactly (84 defined, 29 low-recall). Published 0.091 = Pearson of concatenated uncentered within-framing ranks (84 + 84 + 29, the 84-set entered twice): +0.0907. Per-framing centred (z-scored) pooling: −0.054. Per framing: −0.082 (84), +0.107 (29); with float ties resolved −0.065 and +0.107. Verdict (|ρ| ≤ 0.50) unchanged on every version |
| 11 | CONFIRMED | `TRIG_J` (score_v1_8.py line 86) is defined and never used. Recomputed ρ(J, μ) = +0.194 (n = 74), below 0.50, so the contingency would not have fired. Locked r4 says only "≥1 identified discordant brand"; the percentile rule (|Δ pct-rank| ≥ 0.50, scorer `discordant_set`) appears only in the scorer, not in the prereg, the deviations log or the paper's §3.5 |
| 12 | CONFIRMED | v0.22 units in the instrument table (24): Mercedes-Benz … Saturn (automakers only). No Harman, Samsung SDI or Samsung Display unit exists in any substrate; the one Samsung-group unit is Denon (v0.19, Harman-owned since September 23, 2025; note of 10 November 2026). COI placement complies (Samsung is named only in Declarations); the wording does not match the canonical v0.22 phrasing (see item 12) |
| 13 | CONFIRMED | `cpc_corr_defined` = True for all 84 φ-defined units; `cpc_raw_defined` for 55. The paper's own §4.3 says the corrected CV "is defined for the same 84 units". v1_7_cpc.csv (Jun 4) holds CV for 38 of the 55 CV-defined v1.8 units, equal to the v1.8 table to 1.1e-16, 13 days before the v1.8 lock (Jun 17) |

## Verdict summary

| # | Finding | Verdict | Changes a public statement? |
|---|---|---|---|
| 1 | v1.6: v0.20 H_IdentityLoad_Direct should be INDETERMINATE (Cell A n_post_attrition = 3) | Confirmed | Yes: v1.6 abstract ("For v0.20, Increment 2 returns PARTIAL", PDF p. 3; website content/abstracts.json v1.6, /studies/v1-6/); also quoted in the v0.37 abstract |
| 2 | v1.6: PARTIAL assigned by an unregistered "Mixed signal" branch | Confirmed | Yes (same abstract sentence) |
| 3 | v1.6: v0.21 Cell A after attrition; Cell C gradient not evaluable | Confirmed (verdict stands) | Yes, wording only: abstract "Cell A δ = −3.13 … Cell C δ = +1.00 satisfies the monotonic-gradient check" (PDF p. 2; website abstracts.json) |
| 4 | v1.6 §3.4 / §5 v0.20 cell labels; Neutrogena | Confirmed | No (body) |
| 5 | v1.6 scorer and vocabulary committed after tag and after scoring | Confirmed | Yes, arguably: abstract says the top-50 market-share list was "pre-registered" and the tag "locks the three increment specifications before retrospective scoring is run" (website abstracts.json v1.6) |
| 6 | v1.7 "locked before any consistency value was computed" | Confirmed | No (§1, §2.2 body; site text "the test we set in advance" stays true) |
| 7 | v1.7 Chanel/Dior not at full recognition; 43% vs 34% | Confirmed | No (§3.3 body and r3 prereg record; abstract "concentrated among prestige labels" stands) |
| 8 | v1.7 §3.3 reading contradicts the locked falsified_if | Confirmed | No (body; verdict FALSIFIED on site is unchanged) |
| 9 | v1.7 Fig. 4 "points track the Poisson curve" | Confirmed | Yes, wording: abstract "dispersion follows the Poisson relation" (website abstracts.json v1.7); coupling itself (ρ = −0.77) stands |
| 10 | v1.8 pooled 0.091 computation | Confirmed (verdict unchanged) | Yes: abstract figure 0.091 (website abstracts.json v1.8; OSF README) |
| 11 | v1.8 J contingency never computed; percentile rule not locked | Confirmed (verdicts unchanged) | Yes, minor: website content/methodology.json v1.8 PositionalDissociation rule "(percentile rule)" presents the rule as locked |
| 12 | v1.8 Declarations: Samsung subsidiaries "scored" | Confirmed | No (Declarations body) |
| 13 | v1.8 "corrected CV cannot reach"; "no CV value computed before lock" | Confirmed | Yes: abstract "29 low-recall brands the corrected CV cannot reach" (website abstracts.json v1.8). plain.json ("29 rarely named brands the old one couldn't score") is correct as written (raw CV) |

## Draft erratum items

### A. Protocol v1.6 (SSRN 6816340)

1. (Audit #1, #2) The paper reports v0.20's H_IdentityLoad_Direct under retrospective scoring as PARTIAL: "Cell A δ = +0.75 (CI overlaps 0) is against prediction … so the verdict path is PARTIAL rather than FALSIFIED" (Abstract, PDF p. 3; §3.4 table and text, p. 10; §5).

    Correction: the locked verdict matrix (aias_v1_6_outline.md, Increment 2 and Locked decision 9, tag v1.6-prereg-r1) gives PARTIAL only when "direction matches in both focal cells (A, B)"; Cell A δ = +0.75 is in the wrong direction, and its CI [−0.25, +2.12] includes zero, so neither PARTIAL, CONFIRMED nor FALSIFIED applies. The matrix resolves the case earlier: INDETERMINATE when "brand-level n_post_attrition < 5 in any focal cell", attrition removing a brand with zero mentions across all 18 canonical and 18 cultural responses. Five of the eight Cell A brands (Lancôme, Dior Beauty, Chanel Beauty, La Prairie, Clé de Peau Beauté) have R_cat = R_cult = 0, so Cell A's post-attrition n is 3. The scorer (score_v1_6.py) never applied attrition, so the guard did not fire, and its final `else` branch ("Mixed signal … no clear FALSIFIED or CONFIRMED path"), which has no counterpart in the locked matrix, returned PARTIAL. The correct verdict is INDETERMINATE. The deposited δ values at n = 8 are unchanged. Same correction as AIAS 1.0 erratum item 14.

2. (Audit #3) The paper states that for v0.21 "Increment 2 returns CONFIRMED … (Cell A δ = −3.13, 95% CI excludes 0 …; Cell C δ = +1.00 satisfies the monotonic-gradient check)" (Abstract, p. 2; §3.4, p. 10).

    Correction: the verdict stands, but the figures are computed before attrition. Chantecaille has no mentions; after attrition Cell A n = 7, δ = −3.57, CI [−6.57, −0.57] (still excludes zero). Four Cell C brands (CoverGirl, Revlon, Wet n Wild, Milani Cosmetics) have no mentions, so Cell C's post-attrition n is 4; under the locked rule the gradient check is then "not evaluable" and the verdict "resolves on focal cells only". CONFIRMED rests on Cells A and B; the paper's claim that Cell C passed the monotonic-gradient check is not supported under the locked rule.

3. (Audit #4) The paper describes v0.20 Cell A as "heritage/clinical skincare brands (CeraVe, La Roche-Posay, Eucerin and the cell's other panel members)" and Cell C as "mass/drugstore skincare names (Cetaphil, Neutrogena, and the cell's other panel members)" (§3.4, p. 10), and §5 refers to "skincare's clinical/dermatologist Cell A".

    Correction: in the locked registry (prereg/v0_20_registry.json) Cell A is "Prestige" (Estée Lauder, Lancôme, La Mer, Sisley, Dior Beauty, Chanel Beauty, La Prairie, Clé de Peau Beauté) and Cell C is "Clinical / dermatologist-recommended" (SkinCeuticals, La Roche-Posay, Paula's Choice, CeraVe, The Ordinary, Cetaphil, Eucerin, Bioderma). Neutrogena is not on the v0.20 panel. The "canonical-channel pole shifts from prestige to mass" reading should read "… to clinical". Same error as AIAS 1.0 erratum items 11–12.

4. (Audit #5) The paper states that the tag "locks the three increment specifications before retrospective scoring is run" and that the Phantom vocabulary uses "a pre-registered top-50 market-share list" (Abstract, pp. 2–3; §4.2).

    Correction: the tag v1.6-prereg-r1 (f10616a, 22:38 −0400 on 22 May 2026) contains only the outline. The retrospective scoring ran at 22:49 (scoring_timestamp in both retrospective files). The scorer (score_v1_6.py), which encodes the verdict logic including the unregistered "Mixed signal" branch of item 1, and the cosmetics reference vocabulary with its top-50 list were first committed at 13f2b65 (23:03), after the scoring. The vocabulary file states `lock_state: v1.6-prereg-r1`, but it is not in that commit. The specification text was locked before scoring; the list and the scorer were not.

### B. v1.7 CPC Consistency (SSRN 6878818)

5. (Audit #6) The paper states that "the protocol therefore pre-registered an independence criterion before any value was computed" (§1) and that "methodology was locked at git commit before any consistency value was computed" (§2.2, PDF p. 4).

    Correction: CV-based CPC values for the same three substrates (v0.20–v0.22) had been computed and committed in the v0.30 pilot on 3 June 2026 (osf/v30/data/v30_cpc.csv, commit 6d6b3b2), the day before the v1.7 lock (tag v1.7-prereg-r1, 4 June). The registration itself names "the set validated in the v0.30 CPC pilot", and its r3 record reconciles the v1.7 computation with that file to 2.2e-16. The lock preceded the v1.7 scoring run, not the first computation of the values.

6. (Audit #7) The paper states that "prestige labels such as Lancôme, Chanel, and Dior Beauty register full recognition across the panel yet draw nearly no spontaneous recall" (§3.3, p. 5); the r3 registration record adds that "43% of in-market brands [are] recognized-but-not-recalled".

    Correction: Lancôme has C_P = 6; Chanel Beauty and Dior Beauty have C_P = 3 of 6 (v1_7_cpc.csv; Phase A recomputed). Of 67 in-market brands, 29 (43%) are undefined, but only 23 (34%) are undefined while fully recognized (C_P = 6); six have C_P between 0 and 5. 43% is the undefined rate, not the recognized-but-not-recalled rate. Examples at full recognition with zero recall include Lancôme and La Prairie.

7. (Audit #8) The paper states that "under the pre-registered reading, the high undefined fraction reports this gap as a finding rather than signalling a mis-set floor" (§3.3, p. 5).

    Correction: the locked falsification reading (prereg/v1_7_cpc_consistency_content.py, H_CPC_Defined, unchanged r1–r3) is "A material fraction of in-market brands return N/A -> floor is mis-set." The recognition–recall reading was added in the r3 post-computation record. The verdict (FALSIFIED) is unchanged; the interpretation is a post-hoc reading and should be labelled as such.

8. (Audit #9) The paper states that each brand's CV plotted against mean recall shows that "the points track the curve" of the Poisson prediction CV = 1/√mean (Figure 4 caption, p. 9), and that "dispersion follows the Poisson relation" (Abstract; §3.4).

    Correction: on the 38 defined brands the ratio CV/(1/√mean) has median 0.47 (interquartile range 0.34–0.64); 7 of 38 lie within ±25% of the curve. The points fall well below the curve: dispersion is roughly half the Poisson value (under-dispersed). The monotone coupling (ρ(CV, mean) = −0.77) holds and the falsification stands; the claim that the points follow the Poisson curve does not.

### C. v1.8 Mean-Independent Consistency Instrument (SSRN 6963359)

9. (Audit #10) The paper reports "pooled |ρ(φ, μ)| = 0.091" (Abstract; §1; §4.1; Figure 1 caption; pp. 2, 4, 8, 9).

    Correction: 0.091 is the Pearson correlation of within-framing ranks concatenated without centring, with the 84-unit set entered twice (once for v0.34, once for v0.35, which §3.2 says are the same set) and the 29-unit stratum once. It is positive although the 84-unit correlation is negative. Pooling standardised within-framing ranks gives −0.054. The per-framing values are −0.082 (84 units) and +0.107 (29); resolving floating-point ties in φ (52 distinct raw values, 43 after rounding to 1e-10) gives −0.065 and +0.107. Every version is far inside the 0.50 ceiling: H_MeanIndependent stays CONFIRMED.

10. (Audit #11) The paper states that a "pre-registered contingency, fixed in advance, guards against small-set bias: should |ρ(J, μ)| exceed 0.50, J is replaced by … J_adj" (§2.3), and that "the percentile-divergence rule identifies nine units" (§4.4, p. 9–10).

    Correction: the scorer defines the trigger (`TRIG_J`, score_v1_8.py) but never computes ρ(J, μ) or tests it. Recomputed, ρ(J, μ) = +0.19 (n = 74), so the contingency would not have fired; J is unaffected. The locked registration (v1.8-prereg-r4) requires only "≥ 1 identified discordant brand"; the percentile rule (|consistency-oriented percentile rank of φ − that of J| ≥ 0.50) is defined only in the scorer and is not in the registration or the deviations log. The nine discordant units and the verdict stand, but the rule was not pre-registered.

11. (Audit #12) The Declaration of interest states that "in the automotive substrate (v0.22), the brand set contains Harman International, Samsung SDI, and Samsung Display as tier-2/3 Samsung subsidiaries; these were retained and scored under the same automated procedure as every other unit" (Declarations, p. 15).

    Correction: none of the three is a unit. The v0.22 brand set is 24 automakers (Mercedes-Benz … Saturn; v1_8_instrument_table.csv). The one Samsung-group unit in the five substrates is Denon (v0.19), owned since September 23, 2025 by Harman International, a wholly owned subsidiary of Samsung Electronics, as the note of 10 November 2026 records; Harman International, Samsung SDI and Samsung Display are suppliers to v0.22 brands and never units. The canonical v0.22 disclosure (v0.22 Declarations §COI; v0.22 DEVIATIONS Entry 0, Part B) is that Samsung subsidiaries Harman International (audio systems), Samsung SDI (battery cells) and Samsung Display (infotainment) hold tier-2/3 component-supply relationships with several registry brands; non-competitive, no brand-level overlap, no operational restriction on registry composition. Placement complies with the program's COI rule (Samsung appears only in Declarations); the content does not match the source record and should be conformed to it.

12. (Audit #13) The paper states that φ "is therefore defined into the low-recall segment where the corrected CV is not" and "extends defined coverage to 29 low-recall brands the corrected CV cannot reach" (Abstract, pp. 2, 4), and that "no φ, J, or CV value was computed before the lock was anchored" (§3.6, p. 8).

    Correction: the mean-corrected CV (CPC_corr) is defined for all 84 φ-defined units (v1_8_instrument_table.csv, `cpc_corr_defined`), as §4.3 itself states. The 29-unit gain is over the raw, floor-bearing CV (CPC_raw, 55 units). And CV values for 38 of the 55 CV-defined units (v0.20–v0.22) were computed and committed in v1.7 (osf/methodology/v1_7/data/v1_7_cpc.csv, 4 June 2026) and match the v1.8 table to 1e-16; the v1.8 registration cites the v1.7 coupling (0.77). No φ or J value predates the lock; CV values do.

## Statements in public places (abstract, website)

| Item | Public statement | Recommended default |
|---|---|---|
| 1 (v0.20 PARTIAL) | v1.6 abstract (website content/abstracts.json "v1.6", /studies/v1-6/); v0.37 abstract quotes "v0.20 skincare PARTIAL" | Leave abstracts as published; dated note beside the v1.6 paper on OSF; one sentence on /studies/v1-6/ |
| 2 (v0.21 Cell C gradient) | v1.6 abstract: "Cell C δ = +1.00 satisfies the monotonic-gradient check" | Same note; verdict unchanged |
| 4 (pre-registered list) | v1.6 abstract: "pre-registered top-50 market-share list"; "locks … before retrospective scoring is run" | Same note |
| 8 (Poisson) | v1.7 abstract: "dispersion follows the Poisson relation" | Leave abstract; dated note on OSF v1.7; verdict unchanged |
| 9 (0.091) | v1.8 abstract (website abstracts.json "v1.8"; OSF methodology/v1_8 README) | Leave abstract; dated note; verdict unchanged |
| 10 (percentile rule) | website content/methodology.json v1.8 test rule "(percentile rule)" | Add "(defined in the scorer, not pre-registered)" via a dated note beside the test, as for B9 |
| 12 (corrected CV) | v1.8 abstract: "29 low-recall brands the corrected CV cannot reach" | Leave abstract; dated note ("raw CV", not "corrected CV"). plain.json wording is correct |

Items 3, 5, 6, 7, 11 are body text only.

## Draft corrections-log rows (become rows only on the day the notes are posted)

| # | Date and time (CT) | Study / paper | What was wrong | What changed | Numbers changed? | Where | Reason class | Source record |
|---|---|---|---|---|---|---|---|---|
| (next) | (posting day) | Protocol v1.6 (SSRN 6816340): erratum note (independent audit, Nov 30) | v0.20 H_IdentityLoad_Direct labelled PARTIAL by an unregistered scorer branch; locked attrition rule gives INDETERMINATE (Cell A n = 3). v0.21 figures pre-attrition and Cell C gradient "not evaluable" under the locked rule. v0.20 cell labels swapped; Neutrogena not on panel. Scorer and vocabulary committed after the tag and after scoring | Dated note beside the paper on OSF (methodology/v1_6) and on /studies/v1-6/ | Verdict: v0.20 PARTIAL → INDETERMINATE; v0.21 CONFIRMED stands (Cell A after attrition −3.57 [−6.57, −0.57]) | OSF methodology/v1_6 note; /studies/v1-6/ | Verdict-rule error; description error; pre-registration timing | aias_v1_6_outline.md (f10616a); score_v1_6.py, retrospective JSONs (13f2b65); verify/recompute_v16.py |
| (next) | (posting day) | v1.7 CPC Consistency (SSRN 6878818): erratum note | "Locked before any consistency value was computed" (v0.30 pilot computed them on Jun 3); Chanel and Dior at C_P = 3, not full recognition; 43% is the undefined rate (fully recognized and undefined: 34%); §3.3 reading contradicts the locked falsified_if; Figure 4 points lie at about half the Poisson curve | Dated note beside the paper on OSF (methodology/v1_7) | No (verdicts stand) | OSF methodology/v1_7 note | Claim stronger than the evidence; description error | prereg/v1_7_cpc_consistency_content.py (r1–r3); osf/v30/data/v30_cpc.csv (6d6b3b2); v1_7_cpc.csv; verify/recompute_v17.py |
| (next) | (posting day) | v1.8 Consistency instrument (SSRN 6963359): erratum note | Pooled 0.091 computed on uncentred concatenated ranks (centred −0.054; per framing −0.082 / −0.065 with ties resolved); J small-set contingency never computed (ρ(J, μ) = +0.19, would not fire); discordance percentile rule not pre-registered; "corrected CV cannot reach" should be raw CV; CV values predate the lock (v1.7); Declarations misstate the v0.22 Samsung disclosure (suppliers, not scored units) | Dated note beside the paper on OSF (methodology/v1_8) and beside the PositionalDissociation test in Methodology; Declarations conformed to the v0.22 source record in any revision | No (all verdicts stand) | OSF methodology/v1_8 note; Methodology test row | Computation description; pre-registration discipline; input error (disclosure) | v1_8 prereg r4 (16ae2ae); score_v1_8.py; v1_8_instrument_table.csv; v1_7_cpc.csv; v0.22 Declarations §COI; verify/recompute_v18.py |
