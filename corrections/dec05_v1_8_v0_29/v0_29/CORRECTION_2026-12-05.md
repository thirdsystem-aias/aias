# v0.29 Presence construct-validity baseline: correction, 5 December 2026

DRAFT for Pablo (lane draft of Sat Dec 5, 2026; nothing posted). Goes on OSF beside the paper as `v29/CORRECTION_2026-12-05.md` (the paper sits in `v29/papers/`); change the date in the file name and in this heading to the upload day, and delete this paragraph, before it goes up.

Paper: *The Presence Component Is Construct-Valid: A Convergent-Discriminant (Campbell-Fiske) Baseline* (v0.29; SSRN 6870778; OSF `v29/papers/v0_29_ssrn_paper.pdf`; the same PDF on thirdsystem.ai). The paper stays as published. Page numbers are PDF page indices of the posted PDF (9 pages, SHA-256 8ad745bc…6a8a).

Source: an audit of 3 December 2026 that recomputed v0.25, v0.26 and v0.29 from their locked inputs, and a recompute for this note that reads only the locked verdict files (v0.25 at cc36d7a, v0.26 at f89bb13, v0.29 at 191a793, each equal to its OSF copy) and the v0.29 pre-registration at tag v0.29-prereg-r1 (a66c8d8) (program repository, branch `corrections-v1-8-v0-29-dec05`, `corrections/dec05_v1_8_v0_29/recompute_v0_29.py`).

**No number and no verdict changes.** Every number the paper prints matches the locked files: the convergent ρ = 0.7411 (p = 3.4 × 10⁻⁵, n = 24, 95% interval [0.398, 0.912]), the discriminant ρ = −0.0002 (p = 0.998, n = 88), the gap C3 = 0.7409, and H_CV_Baseline CONFIRMED. The corrections below are about how the paper describes its two inherited legs.

## 1. The convergent leg (Abstract; Sections 1, 2.1 and 2.3; pp. 2 to 4)

The paper says the convergent leg correlated the recognition score C_P with Google Trends. In v0.25 every one of the 24 brands has C_P = 6 of 6, so C_P can't be correlated there. The 0.7411 correlates the three-part Presence composite, which in that registry varies only through its two recall parts, with Google Trends. The discriminant leg does correlate C_P (with Amazon Best Sellers Rank). So the two coefficients the gap compares come from two forms of Presence: the composite on the convergent side and its recognition part on the discriminant side.

Section 2.1 names the model panel as Claude Opus 4.5, Claude Sonnet 4.5, GPT-4o, GPT-4o-mini, Gemini 2.5 Flash and Gemini 2.5 Flash Lite, "held fixed across the program". The discriminant leg's data record that panel. The convergent leg's Presence data, which v0.25 took from the v0.24 corpus, record Claude Opus 4.7 and Claude Sonnet 4.6 in place of the two Claude models.

## 2. The discriminant set and the pre-registration (Sections 2.3 and 5; pp. 4 and 8)

The pre-registration says two things about the discriminant set. It names "Amazon BSR set (incl. v0.16 retrofit; v0.26 locked list only)" as the registry, and it lists `DISCRIMINANT_EXCLUSIONS = ["v0.17", "v0.19", "v0.20", "v0.21"]` as "Substrates explicitly OUT of the baseline claim". The scorer took v0.26's pooled coefficient over 88 brands, and 63 of those 88 come from v0.19, v0.20 and v0.21. Neither the paper nor the verdict file records the choice. Read literally, the exclusion list leaves v0.16 (kitchen knives) alone: ρ = +0.048, p = 0.819, n = 25 (v0.26 verdict file). On that set C2 still holds (|ρ| < 0.20, not significant) and C3 = 0.7411 − 0.0482 = 0.693, so H_CV_Baseline reads CONFIRMED either way. This note records the choice as a deviation; the published verdict uses the pooled 88.

## 3. Figure 2 (p. 7)

Figure 2 draws a line labelled "convergent floor (0.50)". The pre-registration sets no convergent floor, as Section 2.4 says; the line is a visual reference only. The same line is in the report (OSF `v29/reports/v29_cv_baseline_report.pdf`, p. 4). The figure stays as published.

## 4. What v0.29 quotes from v0.25 and v0.26

The interval v0.29 gives for the convergent coefficient, [0.398, 0.912], is the one in v0.25's verdict file. The v0.25 paper prints [0.47, 0.89] for the same coefficient, which no locked file gives; that is a matter for v0.25's own correction. v0.29's figures from v0.26 (ρ = −0.0002, p = 0.998, n = 88) match v0.26's verdict file. The errors found in the v0.26 paper's text (the group sizes, printed as 78 and 10 where the verdict file has 74 and 14; three category descriptives; one brand's C_P) are corrected in v0.26's own revision (built 3 December 2026, to be posted with its correction note) and touch no number v0.29 quotes. That revision also describes v0.25's coefficient as the Presence composite, as item 1 does here.

## 5. Declaration of interest

The corrected declaration went to SSRN for the paper's record on 3 December 2026, and the revised PDF carries it word for word. It is logged with the other SSRN declaration corrections of that day.

## Where this is recorded

A new entry in the corrections log (thirdsystem.ai/corrections/) and a dated note under the abstract on thirdsystem.ai/studies/v0-29/. Items 1 and 3 are also worked into the revised PDF built on 3 December 2026 for SSRN; item 2 joins them in the same revision.
