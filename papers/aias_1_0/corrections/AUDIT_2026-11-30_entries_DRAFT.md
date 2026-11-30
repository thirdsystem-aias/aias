# AIAS 1.0 synthesis: independent audit of Nov 30, 2026, checked entries (DRAFT, not posted)

Status: draft for Pablo's decision. Nothing here is on OSF, SSRN or the website. The published PDF and every published figure stay unchanged; these are erratum items in the format of `ERRATUM_2026-11-25.md` and draft rows for the corrections log (`claude/corrections-log-r1-final.md`).

Checked against: AIAS 1.0 r2 PDF (`_worktrees/aias1-ssrn-rev/papers/aias_1_0/aias_1_0_synthesis_paper_r2_2026-11-25.pdf`, 28 pp, SHA-256 680f51c4…7ad67; pdftotext), `osf/v20/v20_verdicts.json`, `osf/v21/phase_a_results.csv` / `phase_b_results.csv`, `prereg/v0_20_registry.json`, `prereg/v0_20_prereg.md`, `osf/methodology/v1_6/prereg/aias_v1_6_outline.md`, `osf/methodology/v1_6/scoring/score_v1_6.py`, `osf/methodology/v1_6/scoring/v1_6_retrospective_v0_20.json`, `osf/methodology/v1_6/reference_vocabs/cosmetics_v021.json`, `osf/v16/PRE_REGISTRATION_v0_16.md`, `osf/v16/analysis/canonical_scoring.csv`, the audit's recompute script (`/tmp/aud/audit_recompute.py`, rerun: every per-brand R_cat / R_cult and every per-cell δ and CI reproduces the verdict files exactly). Page numbers are the printed page numbers of r2; r2 changed only p. 1 and the Declarations, but check them against the 27-page original (c3974144…) before posting.

## Verdict summary

| # | Finding | Verdict | Changes a public statement? |
|---|---|---|---|
| 1 | §4.4: CeraVe, La Roche-Posay, Eucerin "do not concentrate" in canonical Recall | Confirmed | No (body text) |
| 2 | §4.4 cell labels: A described as clinical, C as mass | Confirmed | No |
| 3 | v0.20 H_IdentityLoad_Direct reported PARTIAL | Confirmed | Yes (site: v0.37 abstract quotes "v0.20 skincare PARTIAL"; also the v1.6 paper) |
| 4 | §5.4 "Type 1 surfaces in the v0.20 and v0.21 prestige cells" | Confirmed (v0.20 half) | No |
| 5 | Phantom vocabulary "includes prior-phase emergents"; Glossier anchor circular | Confirmed | Yes (abstract, quoted on the site: "validity anchor passes with margin") |
| 6 | v0.21 "first phase prospectively pre-registered" for Type 2 | Confirmed | No |
| 7 | Iwachu multi-cell list names kitchenware, omits skincare | Confirmed | No |
| 8 | Quadrants overlap; saturation cannot confirm dissociation | Confirmed | No (abstract wording can stand) |
| 9 | "IL-gradient operates substrate-wide" on three channel-pure phantom brands | Judgement call | No |
| 10 | v0.20 moderator "carrying directionally" | Confirmed | No |
| 11 | v0.16 "first documented instance" of discourse-language carry-forward | Confirmed | No |
| 12 | Citation should be Romaniuk & Sharp, How Brands Grow Part 2 (Revised) | Confirmed | No |
| 13 | Figure refs 4/5 swapped; 7.13/−3.13 vs 7.12/−3.12; La Mer "her" | Confirmed (presentation; "her" is style) | No |

## Draft erratum items (continue the numbering of ERRATUM_2026-11-25.md)

### D. Skincare (v0.20) and the dissociation quadrants

11. (Audit #2) The paper states that the v0.20 panel was constructed across "heritage / clinical / dermatologist-anchored skincare (Cell A), celebrity-DTC skincare (Cell B), and mass / drugstore skincare (Cell C)" (§4.4, p. 13).

    Correction: in the locked v0.20 registry (prereg/v0_20_registry.json, tag v0.20-prereg-r1) Cell A is "Prestige" (medium IL: Estée Lauder, Lancôme, La Mer, Sisley, Dior Beauty, Chanel Beauty, La Prairie, Clé de Peau Beauté) and Cell C is "Clinical / dermatologist-recommended" (low IL: SkinCeuticals, La Roche-Posay, Paula's Choice, CeraVe, The Ordinary, Cetaphil, Eucerin, Bioderma). The paper's own Figure 3 legend and its La Mer paragraph (p. 14, "Cell A — Prestige") use the registry labels.

12. (Audit #1) The paper states that "clinical / heritage skincare brands such as CeraVe, La Roche-Posay, and Eucerin do not concentrate in the canonical-channel Recall the way prestige cosmetics brands do", and places the Cell A canonical pole in "mass" (§4.4, p. 13).

    Correction: the clinical brands are v0.20's Cell C, and that cell carries the substrate's canonical-channel Recall: mean R_cat 10.875 of 18 against 0.375 in Cell A (Prestige) and 1.625 in Cell B. CeraVe has R_cat = 18, La Roche-Posay 17 and SkinCeuticals 18; Eucerin has 3 (osf/v20/v20_verdicts.json, phase_b per_brand). The prestige cell (A) is the one that does not concentrate in canonical Recall. The statement that the IL signal lies in the Cell B versus Cell C contrast stands; the reason given for it is reversed.

13. (Audit #10) The paper states that at v0.20 "H_IdentityLoad_moderator returned NARROWED …, with the within-phase IL signature carrying directionally with prediction" (§4.4, p. 13).

    Correction: v0.20's own moderator leg returned FALSIFIED (not on panel inadequacy), which is why the joint returned NARROWED, and the deposited IL signature check is negative (mean C_P C 6.00, A 5.25, B 4.25; monotonic_c_a_b = false) (osf/v20/v20_verdicts.json, hypotheses.H_IdentityLoad_moderator). The within-phase signature did not carry directionally.

14. (Audit #3) The paper reports v0.20's H_IdentityLoad_Direct under v1.6 retrospective scoring as PARTIAL (§4.4, p. 13–14; Figure 4; §5.5, p. 19, "carries the moderator directionally in Cell B").

    Correction: the locked v1.6 verdict matrix (aias_v1_6_outline.md, Increment 2, tag v1.6-prereg-r1) gives PARTIAL only when "direction matches in both focal cells (A, B)". In v0.20, Cell A δ = +0.75 (CI [−0.25, +2.12]) is in the wrong direction (the prediction is δ < 0), so PARTIAL does not apply; nor do CONFIRMED, FALSIFIED (no focal CI excludes zero in the wrong direction) or INDETERMINATE. The matrix has no verdict for this configuration. The scorer (score_v1_6.py, final else branch) labels any such case PARTIAL ("Mixed signal … no clear FALSIFIED or CONFIRMED path"), and that label went into v1_6_retrospective_v0_20.json, the v1.6 paper and this paper. The correct report is "not classifiable under the locked matrix (Cell A direction against prediction)". The numbers (Cell A +0.75, Cell B +3.75 [+2.25, +5.25], Cell C −2.50) are unchanged. The same label appears in the v1.6 paper (SSRN 6816340) and is quoted in the v0.37 paper's abstract; see the note on public statements below.

15. (Audit #4) The paper states that "Type 1 surfaces in the v0.20 and v0.21 prestige cells" (§5.4, p. 19).

    Correction: v0.20's only Type 1 case (R_cat ≥ 5 ∧ R_cult ≤ 2) is Cetaphil (R_cat = 6, R_cult = 2), in Cell C (Clinical). v0.21's two Type 1 cases, Bobbi Brown (8, 0) and Laura Mercier (5, 0), are in Cell A (Prestige), as stated.

16. (Audit #7) The paper states that Iwachu has "multi-cell distribution in three of [the five families] (kitchenware §4.1, indie fragrance §4.2, cosmetics §4.5 …)" (§5.4, p. 19).

    Correction: kitchenware has one Iwachu case (v0.17; v0.16 measured no Recognition; item 6 above), so it cannot be multi-cell. The three families with multi-cell Iwachu cases are indie fragrance (v0.18, two of three cells), skincare (v0.20, 11 cases in all three cells) and cosmetics (v0.21, 13 cases in all three cells). The count of three stands; the list is wrong.

17. (Audit #8) The paper presents Iwachu, Type 1 and Type 2 as three patterns that "occupy the Recognition × Recall plane" (§5.4, p. 19), and states that v0.21's uniform Recognition saturation "confirmed the dissociation in the limit case" (§5.2, p. 18).

    Correction: the definitions overlap. Iwachu (C_P ≥ 5 ∧ R_cat ≤ 2) and Type 2 (R_cat ≤ 2 ∧ R_cult ≥ 5) share brands: every Type 2 case in v0.20 (La Mer, Rhode, Augustinus Bader) and in v0.21 (Rare Beauty, Huda Beauty, Kylie Cosmetics, e.l.f. Cosmetics) is also an Iwachu case. Under uniform saturation (every brand C_P = 6) the Iwachu rule reduces to R_cat ≤ 2, and Type 2 is a subset of it. With no variation in Recognition, v0.21 shows Recall varying among fully recognized brands; it cannot by itself confirm a dissociation between the two components. The three patterns are labels on overlapping regions, not three disjoint quadrants.

### E. Cosmetics (v0.21) and Phantom Brand Persistence

18. (Audit #5) The paper states that the Phantom reference vocabulary is "the union of the panel, a pre-registered top-50 market-share list, and prior-phase Phase B emergents cross-validated by the market-share list", with "the v0.20 Phase B logs suppl[ying] the cross-validated-emergent input" (§3, p. 6), and that "the validity anchor passed with margin (Glossier R_phantom = 12 ≥ required 6)" (Abstract, p. 2; §4.5, p. 16; §5.6, p. 20).

    Correction: the locked vocabulary (methodology/v1_6/reference_vocabs/cosmetics_v021.json, v1.6-prereg-r1) has an empty cross-validated-emergents list (`cross_validated_emergents: []`); it is the 24 panel brands plus the 50-brand market-share list, on which Glossier appears. The validity anchor is not independent of the data it checks: the file states that K = 6 was "anchored to" Glossier appearing in v0.21's q6 answers for all six models, and that is so (osf/v21/phase_b_results.csv). A brand named by all six models in one question has R_phantom ≥ 6 by construction, so the check could not fail. H_PhantomBrandPersistence CONFIRMED stands as computed (six off-panel brands at R_phantom ≥ 6), but the validity check adds no evidence; §5.6 already calls v0.21 the calibration substrate, and the test of the construct is the prospective phases (v0.22 on).

19. (Audit #6) The paper states that v0.21 "was the first phase prospectively pre-registered to test Type 2 emergence in a high-IL substrate cell against an EMERGED threshold of 3 Cell B cases" (§4.5, p. 15; again p. 17).

    Correction: v0.20 pre-registered the same test as its primary hypothesis (prereg/v0_20_prereg.md §6.1, "H_Type2_emergence — PRIMARY, NOVEL FOR v0.20"; Type 2 cases in Cell B ≥ 3 → EMERGED, 1–2 → PARTIAL), on a high-IL Cell B, and returned PARTIAL. v0.21 was the second phase to test it and the first to clear the threshold.

### F. Kitchenware, references and presentation

20. (Audit #11) The paper states that "v0.16 produced … the program's first documented instance of substrate-language carryforward" (§4.1, p. 8).

    Correction: v0.16 re-tested a finding first reported in v0.8 (Discourse-Language Knives, SSRN 6728000). Its pre-registered H_Discourse_Language_carryforward asks whether "the v0.8 Discourse-Language Bias finding on knives … holds under v1.2 protocol" and returned CARRY-FORWARD CONFIRMED (ρ = 0.197 and −0.149 at the two waves; osf/v16/PRE_REGISTRATION_v0_16.md, osf/v16/analysis/canonical_scoring.csv). v0.16 is the first replication of the finding under v1.2, not its first documentation.

21. (Audit #12) The paper cites "Sharp, B., & Romaniuk, J. (2021). How Brands Grow Part 2: Including Emerging Markets, Services and Durables, New Categories and Brand Purpose (revised edition)" (References, p. 25; in text as "Sharp & Romaniuk, 2021", pp. 2, 3, 4 and Figure 1, and p. 21).

    Correction: Romaniuk, J., & Sharp, B. (2021). How Brands Grow Part 2 (Revised edition): Including Emerging Markets, Services, Durables, B2B and Luxury Brands. Oxford University Press (ISBN 9780190330026). In-text citations read "Romaniuk & Sharp, 2021".

22. (Audit #13) Presentation; numbers unchanged. (a) The figure references are swapped: the per-cell δ chart is Figure 4 (the text on p. 14 says "Figure 5"), and the Type 2 transition chart is Figure 5 (the text on p. 15 says "Figure 4"). (b) The unrounded v0.21 values are δ = +7.125 (Cell B) and −3.125 (Cell A); the text rounds them half up (+7.13, −3.13) and the Figure 4 labels round them half to even (+7.12, −3.12). Both are roundings of the same values. (c) La Mer is referred to as "her" (p. 14); it is a brand.

### Judgement call, not proposed as an erratum item unless Pablo wants it

- (Audit #9) "The channel signatures track the brands' Identity Load … establishing that the IL-gradient mechanism operates substrate-wide rather than panel-internally" (§4.5, pp. 16–17; §5.6, p. 20). The counts are right (Estée Lauder 13/0, Clinique 6/0, Glossier 0/12 channel-pure; Urban Decay 8/5, Too Faced 3/6, Make Up For Ever 6/1 mixed). But the off-panel brands had no Identity Load tier assigned in advance, three of six are mixed, and Glossier is the calibration brand of item 18. "Establishing" overstates it; "consistent with, for three of six brands assigned tiers after the fact" is what the data support. Suggested wording if included: "The channel signatures of three of the six brands are consistent with the IL gradient; the off-panel brands had no pre-assigned IL tier, so this is descriptive."

## Statements in public places (abstract, conclusion, website)

The paper has no Conclusion section (§7 is Future research). Items 11–17 and 19–22 are body text only. Two items touch public statements:

| Item | Public statement | Recommended default |
|---|---|---|
| 18 (Phantom vocabulary, Glossier anchor) | Abstract: "validity anchor passes with margin"; the abstract is quoted verbatim on the website (content/abstracts.json "AIAS 1.0", /studies/aias-1-0/) | Leave the abstract as published (house rule: abstracts stay as published). Add item 18 to a dated erratum note on OSF and one sentence to the existing dated correction note on /studies/aias-1-0/: "The Glossier validity check could not fail, because the threshold was set from Glossier's own count; the phantom-brand result stands as a count." Correct the r3 abstract at the next SSRN revision. |
| 14 (v0.20 H_IdentityLoad_Direct "PARTIAL") | Website: the v0.37 paper's abstract (content/abstracts.json) says "v0.20 skincare PARTIAL"; the label originates in the v1.6 paper (SSRN 6816340) and its retrospective file | Leave both abstracts as published. Correct it in the AIAS 1.0 erratum (item 14) and add a dated note beside the v1.6 paper on OSF (where the scorer and label originate), with a one-line pointer from the v0.37 page. No rescoring and no change to v1.6's scorer file; the note records that the configuration is outside the locked matrix. |

## Draft corrections-log row (becomes a row only on the day the note is posted)

| # | Date and time (CT) | Study / paper | What was wrong | What changed | Numbers changed? | Where | Reason class | Source record |
|---|---|---|---|---|---|---|---|---|
| (next) | (posting day) | AIAS 1.0 synthesis (SSRN 6817841): third erratum note (independent audit, Nov 30) | (D) v0.20 cell labels swapped and the clinical brands' canonical Recall reversed; v0.20 moderator said to carry directionally (leg FALSIFIED); v0.20 H_IdentityLoad_Direct labelled PARTIAL outside the locked matrix; Type 1 and Iwachu cell lists; overlapping quadrants presented as disjoint. (E) Phantom vocabulary said to include prior-phase emergents (list empty); Glossier validity check circular; v0.21 called the first prospective Type 2 test. (F) v0.16 called the first documentation of a v0.8 finding; Romaniuk & Sharp citation; figure numbers and rounding | Dated erratum note, items 11–22 (one judgement item left out); PDF unchanged; site note sentence on /studies/aias-1-0/; v1.6 note for item 14 | No (data, scores and counts unchanged; one verdict label, v0.20 H_IdentityLoad_Direct, PARTIAL → not classifiable under the locked matrix) | OSF aias_1_0/paper/ (new note); methodology/v1_6/paper/ (note); website /studies/aias-1-0/ | Description or citation error (11–13, 15–21); Rule applied wrongly (14); Presentation (22) | This file; branch aias1-audit-nov30; audit recompute script; v20_verdicts.json, v0_20_registry.json, v0_20_prereg.md §6.1, aias_v1_6_outline.md line 63, score_v1_6.py final else branch, cosmetics_v021.json |

## Side finding (not in the audit; for the record)

The v0.21 pre-registration (prereg/v0_21_prereg.md line 33) describes v0.20's Type 2 cases as "Glossier R_cult = 9, Rhode R_cult = 8" with Augustinus Bader a boundary case; the v0.20 verdict file has Rhode (0, 7) and Augustinus Bader (0, 7) as the two Cell B cases and Glossier at (0, 3). The synthesis paper uses the verdict-file values, so it is unaffected; the v0.21 pre-registration text is wrong on this point.
