# v1.8: replacement text for the revised SSRN PDF (Dec 5, 2026 draft)

Base: branch `ssrn-rev-v1.8-dec03-r2` (6a1dbf0, W5's variant for Mon 12/28; PDF 17 pp, SHA-256 387189f0…77a0), source `papers/v1_8/v1_8_ssrn_paper_draft.md`. Pages: "posted" = the PDF on SSRN, OSF and the site (16 pp, d72aaa5e…f337); "r2" = the 6a1dbf0 build. Nothing here was built; no PDF or figure was touched. Figure 3 (`reports/figs/v1_8/chart_03_phi_j_dissociation.pdf`) stays as published, including the words printed inside it.

Two ways to carry the correction, as for v1.6 (call D3) and v1.8 (call D11):

- **Variant A (title-page notice only; the default the queue used for D3).** Edits A1 to A4 below. The body stays as first posted and the notice says which statements no longer hold.
- **Variant B (applied in the text).** A1 to A4 plus B1 to B5. Pablo's call; if B is chosen, the SSRN abstract field takes B1 too.

Every number below is from `recompute_v1_8_j.out.txt` (same folder).

## Variant A: title page (r2 p. 1)

**A1. Revision date** (r2 source line 61)
- Old: `June 2026 (revised 3 December 2026)`
- New: `June 2026 (revised 3 December 2026 and <day> December 2026)`

**A2. Erratum lead** (r2 source line 70)
- Old: `\textbf{Erratum.} The note of 30 November 2026 beside this paper (osf.io/ec6wh, methodology/v1\_8/; thirdsystem.ai/corrections/, entry 11) applies to this text, which this revision does not rewrite.`
- New: `\textbf{Erratum.} The notes of 30 November and <day> December 2026 beside this paper (osf.io/ec6wh, methodology/v1\_8/; thirdsystem.ai/corrections/, entries 11 and <N>) apply to this text, which this revision does not rewrite. One verdict changes: H\_PositionalDissociation reads FALSIFIED (item 2).`

**A3. Item (2)** (r2 source line 70)
- Old: `(2) The scorer defines the small-set contingency on $J$ (§2.3) and never computes $\rho(J, \mu)$ or tests it; recomputed, $\rho(J, \mu) = +0.19$ ($n = 74$), so the contingency wouldn't have fired, and $J$ is unaffected. The percentile rule behind the nine discordant units (§4.4) is defined only in the scorer and wasn't pre-registered; the nine units and the verdict stand.`
- New: `(2) The scorer defines the small-set contingency on $J$ (§2.3) and never computes $\rho(J, \mu)$ or tests it. It also averages $J$ only over pairs of models that both name the brand, where §2.3 and the pre-registration average over every model pair with a non-empty union. For $J$ as scored, $\rho(J, \mu) = +0.19$ ($n = 74$) and the contingency wouldn't fire. For $J$ as defined, $\rho(J, \mu) = +0.734$, so the contingency replaces $J$ with $J_{\text{adj}}$, and $\rho(\varphi, J_{\text{adj}}) = -0.744$ ($n = 74$) is past the 0.70 ceiling: H\_PositionalDissociation reads FALSIFIED (redundant). The statements in the Abstract, §1, §4.4, Figure 3 and §5 that $\varphi$ and $J$ capture distinct facets rest on $J$ as scored ($\rho(\varphi, J) = -0.403$; $-0.397$ with ties ranked as ties). The percentile rule behind the nine discordant units (§4.4) is defined only in the scorer and wasn't pre-registered.`

**A4. Closing sentence of the notice** (r2 source line 70)
- Old: `Every verdict stands, H\_MeanIndependent CONFIRMED included.`
- New: `Every other verdict stands, H\_MeanIndependent CONFIRMED included.`

Also in the revision note (r2 source line 67), add at the end: `The erratum now includes the correction of <day> December 2026 to the positional test.`

## Variant B: in the text (adds to A1 to A4)

**B1. Abstract** (posted p. 2; r2 p. 2; source line 75)
- Old: `; and $\varphi$ dissociates from a positional set-stability diagnostic ($J$; $\rho = -0.403$), confirming the two capture distinct facets.`
- New: `. A positional set-stability diagnostic ($J$), computed as pre-registered and chance-corrected under its locked contingency, moves with $\varphi$ at $\rho = -0.744$, past the 0.70 redundancy ceiling, so the pre-registered dissociation test is falsified; the first posting reported $\rho = -0.403$ from a scorer that left out the models that never named the brand.`

**B2. Section 1, last paragraph** (posted p. 4; r2 p. 4; source line 95)
- Old: `it dissociates from the positional facet $J$;`
- New: `its pre-registered dissociation from the positional facet $J$ fails under the $J$ the registration defines (Section 4.4);`

**B3. Section 4.4, whole paragraph** (posted p. 10; r2 p. 10; source line 187)
- Old: the paragraph beginning `$\varphi$ and $J$ capture distinct facets. Their rank correlation is` and ending `and $J$ reads the facet $\varphi$ cannot.`
- New: `Section 2.3 defines $J$ as the mean over every model pair with a non-empty union. On that definition $J$ couples to the recall mean, $\rho(J, \mu) = +0.734$ ($n = 74$), above the 0.50 trigger, so the pre-registered contingency replaces $J$ with $J_{\text{adj}}$. Its rank correlation with $\varphi$ is $\rho(\varphi, J_{\text{adj}}) = -0.744$ ($n = 74$), past the 0.70 redundancy ceiling, and H\_PositionalDissociation is FALSIFIED (redundant). The first posting reported $\rho(\varphi, J) = -0.403$ with nine discordant units under the scorer's percentile rule. That value came from a scorer that averaged $J$ only over the models that named the brand; for that quantity $\rho(J, \mu) = +0.194$ and the contingency would not have fired. Figure 3 draws $J$ as scored (correction note of <day> December 2026).`

**B4. Figure 3 caption** (posted p. 12; r2 p. 12; source line 189). The figure itself stays as published.
- Old: `$\varphi$ against the positional diagnostic $J$: $\rho(\varphi, J) = -0.403$, within the 0.70 redundancy ceiling, with the nine discordant units ringed.`
- New: `$\varphi$ against $J$ as the scorer computed it, over the models that named the brand: $\rho(\varphi, J) = -0.403$, with the nine discordant units ringed. Under $J$ as Section 2.3 defines it, the locked contingency applies and $\rho(\varphi, J_{\text{adj}}) = -0.744$, past the 0.70 ceiling (Section 4.4). The figure and the verdict printed in it are as first posted.`

**B5. Section 5** (posted p. 14; r2 p. 14; source line 213)
- Old: `The counts are modest: the coverage gain rests on 29 units and the positional dissociation on nine discordant units.`
- New: `The counts are modest: the coverage gain rests on 29 units. The positional dissociation test fails under the registered $J$ (Section 4.4), so the paper offers no evidence that $\varphi$ and $J$ capture distinct facets.`

Not changed in either variant: §2.3 (the definition, correct as written); §3.5's statement of the hypothesis (posted p. 7); §6's "φ and J are two coupled instruments" (posted p. 15), which the corrected result supports. The other Nov 30 erratum items in the body (0.091, the corrected CV, 0.645) are outside this draft and stay as W5's variant has them.

Source line numbers are for 6a1dbf0 and should be re-read before editing; check every page of the rebuilt PDF (pdftoppm, tiles) before upload.
