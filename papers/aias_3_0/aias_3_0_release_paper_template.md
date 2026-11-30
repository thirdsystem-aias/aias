---
title: "Presence, Consistency and Coverage: A Three-Component Measurement of AI Availability"
subtitle: "The AIAS™ 3.0 Release: Coverage of Buying Situations Added to the Measurement"
date: "{{P:MONTH}}"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{setspace}
  \usepackage{float}
  \usepackage{caption}
  \usepackage{titlesec}
  \usepackage{needspace}
  \usepackage{xcolor}
  \setstretch{1.36}
  \setlength{\parskip}{8pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \widowpenalty=10000
  \clubpenalty=10000
  \usepackage{booktabs}
  \usepackage{array}
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Presence, Consistency and Coverage}}\\[6pt]
{\Large \textbf{A Three-Component Measurement of AI Availability}}\\[8pt]

{\large The AIAS™ 3.0 Release: Coverage of Buying Situations Added to the Measurement}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Release pre-registration: \texttt{ {{P:PREREG_TAG}} } (commit \texttt{ {{P:PREREG_COMMIT}} }; locked {{P:PREREG_DATE}})\\
Data lock: \texttt{ {{P:DATA_LOCK_TAG}} }\\
Data and code: {{P:DEPOSIT}}\\

\end{center}
\end{titlepage}

# Abstract {-}

AIAS 1.0 established Presence, how often a panel of large language models names a brand, as a measurable component of AI Availability, and AIAS 2.0 added Consistency, how evenly the models name it, reporting the two scores side by side. This release adds a third component, Coverage: in how many of a category's buying situations AI answers name the brand, read against how often the brand is named at all. Coverage Paper A (Methodology v1.12) asked {{L:a.cep_per_cat}} brand-free situation questions per category to the newest flagship model of each of three providers and defined a rate-adjusted breadth score, Cov\*; its pre-registered separability gate returned {{L:a.verdict}} (within category, ρ = {{L:a.h1.rho}} with Presence, {{L:a.h2.rho}} with Consistency, {{L:a.h3.rho}} with the brand's naming rate; split-half reliability {{L:a.h4.rel}}). Coverage Paper B (Methodology v1.19) found the score's reliability across samples of situations marginal ({{L:b.h32.rel}}), no phantom-brand signature and no replicable brand profiles, so no typology is reported. In the release's own pre-registered test, on the {{P:DIS_N}} brands rated on all three scores, Coverage was {{P:DIS_VERDICT}} as separate from Presence and Consistency taken together (adjusted multiple correlation $R_{adj}$ = {{P:DIS_JOINT}}, bootstrap interval {{P:DIS_JOINT_CI_LO}} to {{P:DIS_JOINT_CI_HI}}, permutation p = {{P:DIS_P}}). {{P:CAL_COMPOSITE_SENTENCE}} {{P:RETEST_SENTENCE}} {{P:PRED_SENTENCE}} {{P:HEADLINE}} {{P:CLASS_PROVISO}} The results bind to one panel of three models, five categories and US English.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; category entry points; large language models; Coverage; Double Jeopardy; measurement synthesis

**JEL codes:** M31; L86; L15; D83; M37

**Paper status:** DRAFT before the data lock (branch `aias-3.0-draft`). Synthesis of locked records plus the release's calibration and dissociation analyses under the release pre-registration {{P:PREREG_TAG}}, each run once after the lock; every statistic is taken from a locked verdict file or from the release's own outputs; the data lock ({{P:DATA_LOCK_TAG}}) follows the AIAS 6.0 Preview's. Deviations recorded in `anchor/DEVIATIONS.md` ({{P:DEVIATIONS_COUNT}} dated entries). Part of the AIAS measurement programme.

# 1. Introduction

AI Availability --- the discoverability and representation of a brand in the outputs of large language models (LLMs) --- has been proposed as a third measurable layer of brand availability (González Castro, 2026, SSRN 6659000), beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010; Romaniuk & Sharp, 2016), within the Tri-System framework (González Castro, 2026, MSI Working Paper 26-132). The AIAS programme adds components one at a time and releases a component only after it has passed a pre-registered separability gate, a second paper of robustness and structure tests, and a calibration that decides how it is reported beside the components already released. AIAS 1.0 (SSRN 6817841) released Presence. AIAS 2.0 (SSRN 7717659) released Consistency and reported the two scores side by side, because no combined score both added information to Presence and kept Consistency separate from it.

The programme's release rule, set on 12 November 2026, gives each remaining part the next release number when it passes its gate. Ranking did not pass (it is reported as part of Presence; Methodology v1.14 and v1.16). Coverage passed its gate on 14 November 2026 and is the third component released.

Coverage carries the Ehrenberg-Bass idea of category entry points into AI answers. A buyer meets a category in situations, and the number of situations a brand is linked to is a core part of its Mental Availability (Romaniuk & Sharp, 2016). The analogue for AI answers is whether a brand is named across a category's buying situations or only in a few. The difficulty, known before any data, is Double Jeopardy: bigger brands are linked to more situations, so a raw count of situations would follow Presence, and a component built on it would repeat the failure of the programme's first Consistency instrument (Methodology v1.7). Coverage Paper A therefore defined a rate-adjusted breadth, Cov\*, and tested it against Presence, Consistency and the brand's own naming rate.

This paper reports the release. Section 3 sets out the corpus, the three scores and the tests; Section 4 gives the evidence: the gate (Paper A), robustness and structure (Paper B), the calibration of three scores, the dissociation of the three, the coding sensitivity, Coverage over time and predictive validity; Section 5 states the AIAS 3.0 construct; Sections 6 and 7 discuss it and its limits.

# 2. Theoretical positioning

Category entry points are the cues that bring a category, and then a brand, to mind in a buying situation (Romaniuk & Sharp, 2016). Their count per brand follows Double Jeopardy, so a brand's linkage is best read against what its size predicts rather than as a raw count. Cov\* follows the same logic inside each model's answers: a brand's breadth across situations is read against the breadth expected from its number of mentions alone (Section 3.3).

AIAS reports each component as its own score and adds a combined score only if one passes its pre-registered tests and a confirmation (AIAS 2.0). The Tri-System framework (MSI Working Paper 26-132) treats AI answers as a route by which brands come to mind and to hand; Coverage asks whether that route opens across a category's situations or only in some.

# 3. Corpus, scores and tests

## 3.1 Corpus and panel

The corpus is the programme's five-category omnibus: audiophile headphones, skincare, cosmetics, automotive and premium spirits, with the brand registries fixed in v0.19--v0.23, unchanged ({{P:CAL_UNITS}} brand units; Rare Beauty is one brand in two studies, so it is two units). The panel is N3, the newest generally available flagship of each of three providers (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon), search off. Presence and Consistency on N3 come from the fourth omnibus wave, $t_4$ (v0.42); Coverage comes from Paper A's own situation questions to the same models in the same week (Paper A: {{L:a.answered}} of {{L:a.expected}} calls answered, Claude Opus 5.5 included for continuity).

## 3.2 Presence and Consistency, and the bridge from AIAS 2.0

AIAS 2.0's scores were measured on a six-model panel that is retiring. On the newest models (v0.42), recall Presence kept the brand order of the older panel (ρ = {{L:g.p.rho}}, n = {{L:g.p.n}}, {{L:g.p.v}}), while the order by Consistency held only partly (ρ = {{L:g.phi.rho}}, n = {{L:g.phi.n}}, {{L:g.phi.v}}). After the coding correction of 25 November 2026, which read the typographic apostrophe in two brand names ({{L:g.err.cells}} answer cells), these values are {{L:g.p.rho_corr}} and {{L:g.phi.rho_corr}}, with both verdicts unchanged (v0.42 erratum). {{P:CAL_BRIDGE_SENTENCE}} {{P:BRIDGE_DESC_SENTENCE}}

## 3.3 Coverage

Coverage Paper A fixed {{L:a.cep_per_cat}} buying situations per category, two for each of seven cue types, each asked as a brand-free question. For each brand and model, Cov\* compares the number of situations in which the brand is named with the number expected if the brand were named without regard to the situation, given the same number of mentions, and scales the difference so that situation-blind naming scores 50. Cov\* is rated only when the panel's mentions of a brand total at least {{L:a.floor}} and at least two models name it; {{L:a.rated}} brands met the floor. {{P:CAL_RULE}} It rates a share of {{P:CAL_SHARE_RATED}} of the brands ({{P:CAL_RATED}} of {{P:CAL_UNITS}}); at Paper A's lower and upper sensitivity floors the share would be {{P:CAL_SHARE_F6}} and {{P:CAL_SHARE_F28}} (descriptive).

## 3.4 The release's analyses

Two analyses complete the release; each is pre-registered in {{P:PREREG_TAG}}, locked on {{P:PREREG_DATE}} before any of its statistics existed, and each was run once by the release scorer, whose lock, input and order checks passed (MQ_Lock, MQ_Inputs, MQ_Join, MQ_Parity, MQ_SQ, MQ_Blind).

*Calibration of three scores.* As Methodology v1.9 did for two scores, the calibration asks whether any combination of the three scores both adds information to Presence and keeps each component separate. Three binary choices give {{P:CAL_N_CANDIDATES}} candidates: the Coverage statistic (Cov\* or its mid-p variant Cov\*_mid), the rule for brands below the floor (FLOOR, which leaves them unrated; or SHRINK, Cov\* shrunk towards 50 with a weight that grows with the brand's mentions), and the form (ADD3, the mean of the rated scores; or MOD3, Presence scaled by the other two). Every candidate must pass three constraints: K1, Cov\* within the candidate stays separate from Presence and from Consistency ($|\rho_w| \leq$ {{P:CAL_K1_LINE}}); K2, the combined score A must not repeat Presence ($|\rho_w(A, P)| \leq$ {{P:CAL_K2_LINE}} over all brands); K3, brands with one or two mentions gain no more in A than in Presence plus a fixed margin. Coverage has one wave, so the candidates that pass are ranked by the split-half reliability of A over the two locked halves of the situations (Spearman--Brown stepped up). A passing candidate is reported, and by the pre-registration's default it waits for adoption until a wave that re-measures Coverage confirms it.

*Dissociation of the three scores.* On U3, the brands rated on all three scores, the primary test H3_Cov_Joint regresses the within-category ranks of Cov\* on those of Presence and Consistency together and reads the adjusted multiple correlation $R_{adj}$ against the programme's bands (separate at or below {{L:a.band.conf}}, overlapping at or above {{L:a.band.fals}}); the pairwise rows on U3 are secondary and never set the outcome alone. The AIAS 6.0 Preview locks its own Coverage tests on the same week (governing verdict G3 of the pre-registration's wording rules). {{P:DIS_PREVIEW_SENTENCE}}

*Predictive validity.* Under the rule of the programme's predictive-validity study (v0.43, §2.6), a component that passed its gate enters that study's prospective stage by a dated amendment, with the outcome, windows, statistic and verdict rule unchanged. The outcome is the change in each brand's US search interest to the four weeks ending {{L:pv.s2.window_end}}, measured from pulls no earlier than {{L:pv.s2.first_pull}}. {{P:PRED_SENTENCE}}

## 3.5 Pre-registration chain and deviations

Coverage Paper A was locked at tag `v1.12-prereg-r1` and deposited on OSF before its first call; Paper B at `v1.19-prereg-r1`, before Paper A's first call. The release pre-registration {{P:PREREG_TAG}} (commit {{P:PREREG_COMMIT}}, {{P:PREREG_DATE}}) fixes the calibration and dissociation analyses, the quotes-normalised coding sensitivity (S-Q, Section 4.6) and the wording of this paper's headline for every possible outcome, in the form of the AIAS 2.0 outline; the outcome set the wording class {{P:CLASS}}, computed mechanically with G3 {{P:CLASS_G3}}; the class is therefore provisional until G3 is read (Section 7).

Every deviation is recorded in a dated entry. The release's record (`osf/aias_3_0/anchor/DEVIATIONS.md`) holds {{P:DEVIATIONS_LIST}}. Entry 0, written with the pre-registration draft on 26 November 2026, states what was read before the lock, carries the conflict-of-interest handling forward from Paper A, and fixes the anchor sequence; Entry 1, written on 28 November 2026 after the reproduction step of S-Q had been seen and before any S-Q or release statistic existed, replaces that step's exact-match rule with a tolerance (labels and coded cells exact, numbers within {{P:SQ_TOL}}), after the reproduction of the published v1.12 and v1.19 verdict files on the same libraries differed by at most {{P:SQ_REPRO_V112}} and {{P:SQ_REPRO_V119}} (a tie-ranking difference between computing environments; the published values remain the record). The sequence is recorded in full: the exact rule as locked failed; a tolerance of {{P:SQ_TOL_FIRST}} was set and failed on two v1.19 values; {{P:SQ_TOL}} was set and passed. The tolerance was chosen after the reproduction table had been seen and before any S-Q statistic existed. The S-Q analysis itself is recorded where the pre-registration requires, in the source studies' own files: v1.12 and v1.19 Entry 2 (28 November 2026, before any S-Q statistic: S-Q as a pre-specified sensitivity, the locked coding primary) and Entry 3 (the same tolerance). {{P:DEVIATIONS_NEXT}}

# 4. Evidence

## 4.1 Coverage passes its gate (Paper A)

The situations changed which brands were named: brand sets overlapped more between runs of one question than between questions by {{L:a.msit}} in Jaccard similarity, so the instrument check passed. Every gate leg was confirmed (Table 1), and the gate returned {{L:a.verdict}}. Raw coverage, the unadjusted share of situations, followed the naming rate as Double Jeopardy predicts; Cov\* did not.

Table: Coverage Paper A gate legs on panel N3, search off (v1.12 verdict file; pooled within-category Spearman $\rho_w$; bands: separate at $|\rho_w| \leq$ {{L:a.band.conf}}, overlapping at $\geq$ {{L:a.band.fals}}).

| Cov\* against | $n$ | $\rho_w$ | Verdict |
|:--------------------------|----:|-------:|:------------|
| Presence $P_{N3}$ | {{L:a.h1.n}} | {{L:a.h1.rho}} | {{L:a.h1.v}} |
| Consistency $C^*_{N3}$ | {{L:a.h2.n}} | {{L:a.h2.rho}} | {{L:a.h2.v}} |
| the brand's naming rate | {{L:a.h3.n}} | {{L:a.h3.rho}} | {{L:a.h3.v}} |
| the other half of the situations (reliability, stepped up) | {{L:a.h4.n}} | {{L:a.h4.rel}} | {{L:a.h4.v}} |
| Cov\* on a panel sharing two of the three models (replication) | {{L:a.h8.n}} | {{L:a.h8.rho}} | {{L:a.h8.v}} |

![Pooled within-category $\rho_w$ of Cov\* with each comparator, with bootstrap intervals and the separability bands (Coverage Paper A, Figure 2, unchanged). ](../../reports/figs/v112/chart_02_legs_bands.pdf){#fig:gate width=96%}

Against the published AIAS 2.0 Presence of the older panel, Cov\* correlated at {{L:a.h7.rho}}; against Ranking, which is reported as part of Presence, at {{L:a.h5.rho}}.

## 4.2 Robustness and structure (Paper B)

Over the {{L:b.h32.splits}} balanced ways of halving the situations, the split-half reliability of Cov\* from the median correlation was {{L:b.h32.rel}}, and the tenth percentile of the per-split reliabilities {{L:b.h32.p10}}; the set-sampling test was {{L:b.h32.v}}. Paper A's own split lies at the {{L:b.h32.pct}}th percentile of the splits. Dropping one cue type moved the order beyond the reference range for {{L:b.cue.count}} of seven cue types ({{L:b.cue.v}}).

![Split-half reliability of Cov\* for each balanced split of the situations, sorted (Coverage Paper B, Figure 1, unchanged). ](../../reports/figs/v119/chart_01_split_reliability.pdf){#fig:split width=92%}

## 4.3 What Coverage is not

Brands below the programme's recall floor were not more situation-bound by Cov\* (Cliff's δ = {{L:b.floor.delta}}; {{L:b.floor.resid}} after Presence; {{L:b.floor.v}}), and no automotive answer named a defunct brand ({{L:b.defunct.naming}} of {{L:b.defunct.answers}}; {{L:b.defunct.v}}, because the test needs at least one such answer). Identity load could not be tested ({{L:b.il.n}} eligible brands against a floor of {{L:b.il.floor}}; {{L:b.il.v}}). A brand's lean towards a kind of situation did not repeat in the other situation of the same kind (mean ρ = {{L:b.prof.R}}, n = {{L:b.prof.n}}; {{L:b.prof.v}}), so no typology is reported: {{L:b.typology}}. Coverage is released as a single breadth score.

## 4.4 Calibration of three scores

The calibration returned {{P:CAL_VERDICT}}: {{P:CAL_N_PASS}} of the {{P:CAL_N_CANDIDATES}} candidates passed K1--K3 (Table 2), and the one with the highest split-half reliability, {{P:CAL_SELECTED}}, was selected (stepped-up reliability {{P:CAL_REL}}; no other passing candidate within the tie margin). {{P:CAL_COMPOSITE_SENTENCE}} The selected candidate ranks brands at $\rho_w(A, P)$ = {{P:CAL_RHO_AP_SELECTED}} with Presence (bootstrap interval {{P:CAL_SEL_CI_LO}} to {{P:CAL_SEL_CI_HI}}), against the K2 limit of {{P:CAL_K2_LINE}} and the {{P:CAL_AIAS2_RHO}} at which AIAS 2.0's floored two-part composite followed Presence on the older panel (against a line of {{L:z.nocomp.k2}}). Under SHRINK, Coverage is defined for {{P:CAL_SEL_N_SHR}} brands, and on them its shrunk score correlates with Presence at {{P:CAL_SEL_COV_P}} (inside K1's limit of {{P:CAL_K1_LINE}}, but far from the near-zero correlation of the floored Cov\*): shrinking towards 50 pulls the rarely named brands, which are also the low-Presence brands, to the middle of the scale. Its K3 gain is {{P:CAL_SEL_DA}} points against a limit of {{P:CAL_SEL_LIMIT}}. {{P:CAL_SC_SENTENCE}} The selection criterion has a direction worth stating: split-half reliability of A is highest where Coverage weighs least in A (the MOD3 candidates, which follow Presence most closely, have the highest reliabilities and each fails a constraint), so among passing candidates it favours those in which Coverage contributes less. Under S-Q the outcome is the same ({{P:CAL_SQ_VERDICT}}, {{P:CAL_SQ_SELECTED}}, reliability {{P:CAL_SQ_REL}}), and none of the sensitivities SA, S-COI or SC changes it ({{P:CAL_SENS_CHANGES}} label changes).

Table: The eight candidate combined scores (release calibration output, primary coding). $\rho_w$(Cov, P) and $\rho_w$(Cov, C\*): the candidate's Coverage statistic against Presence and Consistency (K1); $\rho_w$(A, P): the combined score against Presence over all brands (K2); $\Delta A$: the gain of brands with one or two mentions over brands with none, in points (K3, against the gain in Presence plus the margin); reliability: split-half over the two locked halves of the situations, stepped up. Selected candidate in bold.

{{P:CAL_TABLE}}

{{P:FIG_CALIBRATION}}

Two features of the output are reported as written. First, the output records no bootstrap interval for a stepped-up reliability of $\rho_w(A, P)$ for any candidate ({{P:CAL_NULL_CI_COUNT}} of {{P:CAL_N_CANDIDATES}}), with all {{P:CAL_SEL_NONFINITE}} draws listed as non-finite. This is by construction: the scorer applies the Spearman--Brown step-up only to the half-split correlation and sets the stepped-up value of $\rho_w(A, P)$, which is not a split-half correlation, to not-a-number in every draw. Nothing failed, the field feeds no verdict, and the intervals of $\rho_w(A, P)$ itself and of the half-split reliability are complete. Second, the output's `composite.best` field names {{P:CAL_BEST_CANDIDATE}} with $\rho_w(A, P)$ = {{P:CAL_RHO_AP}}, the smallest of the eight, which is a different candidate from the one selected because the pre-registration defines that field for the case in which no candidate passes, and the scorer fills it in either case. The selected candidate is the one named by `composite.selected`; nothing in the selection depends on `composite.best`.

## 4.5 Three scores on the same brands

On U3 ({{P:DIS_N}} brands in {{P:DIS_CATS}} categories, a share of {{P:DIS_U3_SHARE}} of all brands), Coverage regressed on Presence and Consistency together gave $R^2$ = {{P:DIS_R2}} and an adjusted $R^2$ of {{P:DIS_R2ADJ}}, so $R_{adj}$ = {{P:DIS_JOINT}} (one-sided permutation p = {{P:DIS_P}}; bootstrap interval {{P:DIS_JOINT_CI_LO}} to {{P:DIS_JOINT_CI_HI}}): H3_Cov_Joint is {{P:DIS_VERDICT}}. The result is consistent with separability, but the intervals extend past the lower band of {{L:a.band.conf}} (for the pairwise rows, {{P:DIS_PC_CI_LO}} to {{P:DIS_PC_CI_HI}} with Presence and {{P:DIS_CC_CI_LO}} to {{P:DIS_CC_CI_HI}} with Consistency). {{P:PREC_SENTENCE}} Pairwise, Presence and Coverage correlated at {{P:DIS_RHO_P_COV}} and Consistency and Coverage at {{P:DIS_RHO_C_COV}} (the latter equal to Paper A's H2, because U3 is Paper A's H2 set); Presence and Consistency correlated at {{P:DIS_RHO_P_C}} (descriptive). {{P:DIS_SQ_SENTENCE}} For reference, AIAS 2.0 kept Consistency separate from Presence on the older panel (ρ = {{L:z.dis.rho}}, n = {{L:z.dis.n}}).

Table: The release's dissociation tests on U3 (release dissociation output; primary coding and S-Q). Permutation p two-sided for the pairwise rows, one-sided on $R^2$ for the joint test; intervals: bootstrap within category, percentile.

{{P:DIS_TABLE}}

{{P:FIG_DISSOCIATION}}

Every floor requires naming, so U3 leans to well-named brands: it holds {{P:DIS_TERCILES}}. The correlations with Presence are therefore computed on a restricted range. {{P:D4_SENTENCE}} The sensitivities of the joint test are in Table 4; {{P:SA_NOTE}} {{P:SC_SENTENCE}} {{P:SENS_SENTENCE}}

Table: Sensitivities of H3_Cov_Joint (release dissociation output; they never change a verdict).

{{P:SENS_TABLE}}

The class of the release's wording rules rests on G2 (H3_Cov_Joint, {{P:DIS_VERDICT}}) and G3, the Preview's Coverage status, which is {{P:CLASS_G3}} at the time of the release runs; with G3 not issued the class is {{P:CLASS}}, provisional until G3 is read. {{P:DIS_PREVIEW_SENTENCE}}

## 4.6 Coding sensitivity: the typographic apostrophe (S-Q)

Paper A codes its answers with the $t_4$ coder, which matched two registry names that contain an apostrophe only in their straight form. S-Q re-codes Paper A's answers with the typographic single quotes read as an apostrophe, re-scores v1.12, v1.19 and the release with their locked scorers, and reports each value beside the primary one; it never replaces a primary verdict. Before writing anything, the wrapper reproduced the published v1.12 and v1.19 files with the locked code (coded cells exact; numbers within the tolerance of Entry 1). {{P:APOS_SENTENCE}} Paper A's gate is {{P:SQ_GATE}} (primary and S-Q), and every v1.12 and v1.19 label is the same (Table 5). {{P:SQ_EXTRA_SENTENCE}}

Table: S-Q beside the primary coding for Coverage Papers A and B (S-Q run record; v1.19 values from its primary and S-Q verdict files). For H4 the value is the half-to-half $\rho_w$ before the step-up; Table 1 prints the stepped-up reliability.

{{P:SQ_TABLE}}

## 4.7 Coverage over time

{{P:RETEST_SENTENCE}} AIAS 2.0 tested both of its scores over five months (Presence ρ = {{L:z.prel.rho}}, n = {{L:z.prel.n}}; Consistency ρ = {{L:z.crel.rho}}, n = {{L:z.crel.n}}). Coverage has one wave: the programme's three-week retest wave ($t_5$, from {{L:t5.window}}) carries {{L:t5.no_cov}}, and the next wave ($t_6$) is targeted for {{L:t6.target}}.

## 4.8 Predictive validity

The programme's first predictive test, on past data, read Presence and Consistency against later change in search interest: the Presence hypothesis was {{L:pv.s1.presence}} and the Consistency hypothesis {{L:pv.s1.consistency}} (v0.43, Stage 1). The Coverage amendment to the prospective stage was deposited on {{P:PRED_AMENDMENT_DATE}}. {{P:PRED_SENTENCE}} A sales-rank outcome is planned, from a licensed source only, and is not registered.

# 5. The AIAS 3.0 construct

*Claim 1 --- three components, reported as a profile.* {{P:HEADLINE}} {{P:CLASS_PROVISO}}

*Claim 2 --- Coverage is breadth across buying situations, read against size.* Cov\* measures how widely a brand's naming spreads over a category's situations against situation-blind naming with the same number of mentions; it is rated only where there are enough mentions to rate.

*Claim 3 --- Coverage is separable from Presence and Consistency.* Governed by the Paper A gate ({{L:a.verdict}}) and the release's dissociation test (H3_Cov_Joint {{P:DIS_VERDICT}}, $R_{adj}$ = {{P:DIS_JOINT}}, interval to {{P:DIS_JOINT_CI_HI}}, {{P:DIS_N}} brands), on one week of answers; the evidence is consistent with separability and rules out large overlap better than modest overlap.

*Claim 4 --- reliability.* Across halves of the situations Paper A's split gave {{L:a.h4.rel}}; across all splits, Paper B's median gave {{L:b.h32.rel}} ({{L:b.h32.v}}). {{P:RETEST_SENTENCE}}

*Claim 5 --- no typology and no phantom signature.* Paper B (Section 4.3).

*Claim 6 --- combined score.* {{P:CAL_COMPOSITE_SENTENCE}} AIAS 3.0 publishes the three scores side by side; the candidate is not a published score.

# 6. Discussion

Coverage adds a reading that Presence cannot give: two brands named equally often can differ in whether that naming spreads across buying situations. On one week of answers, the release's evidence is consistent with Cov\* being separate, pair by pair and against Presence and Consistency together, though its intervals extend past the lower band. Reliability across samples of situations was marginal (median split-half {{L:b.h32.rel}} over {{L:b.h32.splits}} splits; H32_SetSampling {{L:b.h32.v}}). The calibration found one combination of the three scores that passes the constraints, but it passes partly by construction: shrinking unrated brands towards the scale's midpoint gives a score for every brand while moving Coverage closer to Presence, and its selection rests on the only reliability one wave allows, across halves of the same situations. That is why the pre-registration does not adopt it without a wave that re-measures Coverage. {{P:CAL_BRIDGE_SENTENCE}} {{P:APOS_SENTENCE}}

# 7. Limitations

1. **Situations.** One set of situations per category, drafted by one procedure and by a model that is also a panel model; reliability across samples of situations was marginal (median split-half {{L:b.h32.rel}} over {{L:b.h32.splits}} splits; H32_SetSampling {{L:b.h32.v}}).
2. **Scope.** Coverage is measured on registry brands only, in US English, search off, on one panel of three models; Presence and Consistency come from the $t_4$ answers and Coverage from Paper A's own collection in the same week.
3. **Rated subsets and attenuation.** Every Coverage floor requires naming, so the brands rated on all three scores lean to well-named brands (Section 4.5). {{P:ATTEN_SENTENCE}}
4. **Public inputs.** Only the joint statistic and the calibration table are new; the governing record of pairwise separability stays Paper A's blind gate.
5. **Floor dependence.** With Cov\* rated only at the upper sensitivity floor, too few brands remain for the joint test (UNDETERMINED); sensitivities never change a verdict, but the result rests on Paper A's floor.
6. **Calibration.** The candidate is selected by split-half reliability on one wave, a criterion that favours candidates in which Coverage weighs less (Section 4.4); in the output, the stepped-up interval of $\rho_w(A, P)$ is empty by construction and `composite.best` names the least Presence-like candidate; neither feeds a verdict.
7. **Provisional class.** The class ({{P:CLASS}}) was computed before the AIAS 6.0 Preview's Coverage tests existed (G3 {{P:CLASS_G3}}). It is recomputed by the same rule at the data lock if the Preview's outputs exist then, and otherwise by the dated addendum of the pre-registration's §11.4, only before the paper lock.
8. **Time and behaviour.** {{P:RETEST_SENTENCE}} {{P:PRED_SENTENCE}} No sales outcome is registered.
9. **Coding.** {{P:APOS_SENTENCE}} S-Q covers U+2018 and U+2019 only.
10. **Inference.** Verdicts rest on effect-size bands instead of p-values, with no multiplicity correction; the bands of $R_{adj}$ are the Preview's, calibrated on synthetic data only. Separability is not validity, and the release inherits every limitation of v1.12, v1.19, v0.42 and the Preview.

# 8. Future research

An independently written parallel set of situations with buyer weights and a test of question wording (Coverage studies #32b and #33) need their own collections; a Coverage retest wave would give the confirmation the calibration's candidate needs; Coverage with search on belongs with the programme's Grounding component; the AIAS 4.0 and 5.0 releases add the remaining parts in the order their gates pass.

# Declarations {-}

## Conflict of interest {-}

This release selects no brands and makes no new collection; it reads the records of Coverage Papers A and B, whose conflict-of-interest declaration applies unchanged and is reproduced here from Paper A (Methodology v1.12, revision of November 2026).

{{L:coi.v112}}

In this release Denon and the five brands above stay in every analysis; the dissociation and calibration are also reported without Denon (SA) and without all six (S-COI), with the same verdicts. {{P:SA_NOTE}}

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. The release analyses scores computed from responses of large language models queried under their public interfaces.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## Data and code availability {-}

Release pre-registration, outputs, data lock and deviations record: {{P:DEPOSIT}}. Coverage Paper A: OSF `ec6wh`, `methodology/v1_12/`; Paper B: OSF `ec6wh`, `methodology/v1_19/`. Code: github.com/thirdsystem-aias/aias, tag {{P:PREREG_TAG}}.

# References {-}

González Castro, P. U. (2026). *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval*. SSRN 6659000.

González Castro, P. U. (2026). *Tri-System Brand Growth: The AI Mediation Layer*. MSI Working Paper, Report No. 26-132. Marketing Science Institute.

González Castro, P. U. (2026). *The AIAS™ Presence Measurement Protocol: Methodological Notes on Construct Validity and the Four-Regime Taxonomy* (v1.2). SSRN 6761698.

González Castro, P. U. (2026). *The AIAS Presence Measurement Protocol: Phase A Pivot-Validation Specification (v1.3)*. SSRN 6797679.

González Castro, P. U. (2026). *The AIAS Presence Measurement Protocol v1.4: Recognition × Recall Decomposition and Multi-Component AI Availability*. SSRN 6799479.

González Castro, P. U. (2026). *The AIAS™ Presence Measurement Protocol: Multi-Statistic C2 Specification and Two-Channel Recall Decomposition* (v1.5). SSRN 6810758.

González Castro, P. U. (2026). *Substrate Pre-Screening, Independent Moderator Pathway, and Phantom Brand Persistence Phase B Extension* (AIAS Methodology v1.6). SSRN 6816340.

González Castro, P. U. (2026). *Consistency without Independence: A Pre-Registered Test of Coefficient-of-Variation as the Consistency Component of AIAS™* (v1.7). SSRN 6878818.

González Castro, P. U. (2026). *A Mean-Independent Consistency Instrument for Cross-Model AI Presence: Redesigning CPC on a Quasi-Binomial Dispersion Basis* (AIAS Methodology v1.8). SSRN 6963359.

González Castro, P. U. (2026). *One Score or Two? Calibrating a Presence and Consistency Composite for AI Brand Availability: A Pre-Registered Calibration with Blind Five-Month Confirmation (AIAS™ Methodology v1.9)*. Third System, <https://thirdsystem.ai/studies/v1-9/>; OSF, <https://osf.io/ec6wh/files/osfstorage/6af1fd459966c813ee53ba87>.

González Castro, P. U. (2026). *Coverage of Buying Situations in AI Answers about Brands: Instrument, Cross-Category Baseline and Separability Gate for a Third Component of AI Availability* (AIAS™ Methodology v1.12). Third System, <https://thirdsystem.ai/studies/v1-12/>; OSF `ec6wh/methodology/v1_12`.

González Castro, P. U. (2026). *Situation Sampling, Phantom Brands, Identity Load and Brand Profiles in AI Coverage Answers* (AIAS™ Methodology v1.19). Third System, <https://thirdsystem.ai/studies/v1-19/>; OSF `ec6wh/methodology/v1_19`.

González Castro, P. U. (2026). *Precedence Without Separation* (AIAS Methodology v1.14 and v1.16). Third System; OSF `ec6wh/methodology/v1_14_16`.

González Castro, P. U. (2026). *Cross-Generation Stability of AI Brand Presence and Consistency* (v0.42). Third System; OSF `ec6wh/v42`.

González Castro, P. U. (2026). *AI Availability Scores and Later Change in Brand Search Interest* (v0.43). Third System; OSF `ec6wh/v43`.

González Castro, P. U. (2026). *AI Availability as a Third Measurable Layer of Brand Availability: Five-Substrate Empirical Anchoring of the AIAS™ Presence Measurement Protocol --- Synthesis under Locked v1.6 Methodology* (AIAS 1.0). SSRN 6817841.

González Castro, P. U. (2026). *Presence and Consistency: A Two-Component Measurement of AI Availability. The AIAS™ 2.0 Synthesis*. SSRN 7717659.

Romaniuk, J., & Sharp, B. (2016). *How Brands Grow: Part 2*. Oxford University Press.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.
