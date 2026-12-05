# v0.29: replacement text for the revised SSRN PDF (Dec 5, 2026 draft)

Base: branch `ssrn-rev-v0.29-dec03-r2` (e94af1d, W2, for Mon 12/14; PDF 10 pp, SHA-256 5a0386de…42d4), source `papers/v0_29/v0_29_ssrn_paper_draft.md`. "Posted" = the PDF on SSRN, OSF and the site (9 pp, 8ad745bc…6a8a); "r2" = the e94af1d build. Nothing was built here; no figure was touched. Every number is from `recompute_v0_29.out.txt` (same folder).

## Already done in r2 (W2, e94af1d), checked against the locked files and kept

| Passage (posted page) | What r2 changes | Check |
|---|---|---|
| Title page | Notice of revision (December 3, 2026) | Keep, with C1 below |
| Abstract (p. 2), §1 (pp. 2 to 3), §2.3 (p. 4) | Convergent leg = the Presence composite; discriminant leg = the recognition score C_P | Matches v25 verdict file ("Convergent validity (composite)") and C_P = 6 for all 24 brands (A15 row 2) |
| §2.1 (pp. 3 to 4) | Convergent data recorded Claude Opus 4.7 and Sonnet 4.6; discriminant data Opus 4.5 and Sonnet 4.5 | As A15 item (b) found in `osf/v24/data/v24_phase_a.csv` and `_phase_b.csv` (not re-read by this lane) |
| Figure 2 caption (p. 7) | The 0.50 line is a visual reference only | Matches the pre-registration (no convergent floor) |

## New for the Dec 14 PDF

**C1. Notice of revision** (r2 p. 1; r2 source, the `\textbf{Notice of revision (December 3, 2026).}` paragraph)
- Old (first words): `\textbf{Notice of revision (December 3, 2026).} This revision corrects how the paper describes the convergent leg inherited from v0.25.`
- New (first words): `\textbf{Notice of revision (December 3 and <day>, 2026).} This revision corrects how the paper describes the two legs it inherits.`
- Old (last sentence): `No number or verdict changes.`
- New (last sentences): `The pre-registration lists v0.17, v0.19, v0.20 and v0.21 as outside the discriminant claim, and the score used v0.26's pooled 88 brands, 63 of them from v0.19 to v0.21; Sections 2.3 and 5 now say so. With v0.16 alone ($\rho = +0.048$, $n = 25$) the gap is $C_3 = 0.693$ and the verdict is the same. No published number or verdict changes (correction note of <day> December 2026, osf.io/ec6wh/v29/).`

**C2. Section 2.3, discriminant leg** (posted p. 4; r2 p. 5)
- Old: `was tested across a pooled set ($n = 88$; including the v0.16 retrofit substrate), again by Spearman's $\rho$.`
- New: `was tested across a pooled set ($n = 88$: the v0.16 retrofit substrate with v0.19, v0.20 and v0.21), again by Spearman's $\rho$. The v0.29 pre-registration lists v0.19, v0.20 and v0.21, with v0.17, as outside the discriminant claim; the score used the pooled coefficient, and the choice went unrecorded at scoring. With v0.16 alone the coefficient is $\rho = +0.048$ ($p = 0.819$, $n = 25$), C2 still holds, and $C_3 = 0.7411 - 0.0482 = 0.693$.`

**C3. Section 5, Limitations** (posted p. 8; r2 p. 8)
- Old: `over a pooled set whose composition is fixed by v0.26 and not re-opened here.`
- New: `over a pooled set whose composition is fixed by v0.26. That set includes three substrates the v0.29 pre-registration had set outside the claim (Section 2.3); without them the verdict is the same.`

## Optional (wording only; Pablo's call)

r2 relabels the legs in the Abstract, §1 and §2.3 and leaves three later places that call the recognition part "Presence":

**C4. Figure 1 caption** (posted p. 6; r2 p. 6)
- Old: `The discriminant relationship (Presence against Amazon BSR, $\rho = -0.0002$, $n = 88$)`
- New: `The discriminant relationship (the recognition score $C_P$ against Amazon BSR, $\rho = -0.0002$, $n = 88$)`

**C5. Section 3.2, last sentences** (posted p. 5; r2 p. 5)
- Old: `Presence and sales rank are, to the resolution of the data, unrelated.`
- New: `The recognition score and sales rank are, to the resolution of the data, unrelated.`

**C6. Section 4, second paragraph** (posted p. 7; r2 p. 8)
- Old: `That Presence does not track Amazon BSR is, here, the desired outcome:`
- New: `That the recognition score $C_P$ does not track Amazon BSR is, here, the desired outcome:`

Not changed: every number (0.7411, 3.4 × 10⁻⁵, [0.398, 0.912], −0.0002, 0.998, 88, 0.7409, the 0.20 ceiling, the 0.55 forecast), all of which match the locked files; Figures 1 and 2 (the figure files). Re-read the PDF page by page after the build; the notice grows by about three lines.
