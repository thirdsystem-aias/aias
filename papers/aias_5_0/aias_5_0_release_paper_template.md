---
title: "{{P:N_SCORES_CAP}} Parts of AI Availability, Validated: The AIAS 5.0 Release"
subtitle: "Calibration, Stability over Three Months and Predictive Validity of the AIAS Scores"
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

{\LARGE \textbf{{{P:N_SCORES_CAP}} Parts of AI Availability, Validated}}\\[6pt]
{\Large \textbf{The AIAS™ 5.0 Release}}\\[8pt]

{\large Calibration, Stability over Three Months and Predictive Validity of the AIAS Scores}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Release pre-registration: {{P:PREREG_ID}} (tag \texttt{ {{P:PREREG_TAG}} }; registered {{P:PREREG_DATE}})\\
Data and code: {{P:DEPOSIT}}\\

\end{center}
\end{titlepage}

# Abstract {-}

AIAS 1.0 released Presence, AIAS 2.0 Consistency and AIAS 3.0 Coverage; AIAS 4.0 added {{P:PART4_NAME}}. This final validated release adds {{P:PART5_NAME}} ({{P:PART5_SENTENCE}}) and tests the measurement as a whole. {{P:N_SCORES_CAP}} scores are calibrated together and compared on the same brands: {{P:CAL_COMPOSITE_SENTENCE}} {{P:DIS_SENTENCE}} A third wave on the same three models, about three months after the first, tests stability: recall Presence kept its brand order at ρ = {{P:T6_PRES_RHO}} (n = {{P:T6_PRES_N}}, {{P:T6_PRES_V}}). Predictive validity is read prospectively against the change in US search interest to the four weeks ending {{L:pv.s2.window_end}}: {{P:PRED_S2_SENTENCE}} {{P:DISC_SENTENCE}} {{P:HEADLINE}} The results bind to one panel of three models, five categories and US English.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; large language models; validation; predictive validity; stability; measurement synthesis

**JEL codes:** M31; L86, L15, D83, M37

**Paper status:** {{P:PAPER_STATUS_LEAD}} Synthesis of locked records plus the release's calibration, dissociation, stability and validity analyses under the release pre-registration {{P:PREREG_ID}}; every statistic is taken from a locked verdict file or from the release's own outputs at its data lock ({{P:DATA_LOCK_TAG}}); deviations recorded in `anchor/DEVIATIONS.md` ({{P:DEVIATIONS_COUNT}} dated entries). Part of the AIAS measurement programme.

# 1. Introduction

AI Availability, the discoverability and representation of a brand in the outputs of large language models, has been proposed as a third measurable layer of brand availability (González Castro, 2026, SSRN 6659000), beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010; Romaniuk & Sharp, 2016), within the Tri-System framework (González Castro, 2026, MSI Working Paper 26-132). The AIAS programme adds parts one at a time and releases a part only after it passes a pre-registered separability gate, a second paper of robustness tests, and a calibration that decides how it is reported beside the parts already released.

The programme's release rule, set on 12 November 2026, gives each remaining part the next release number when it passes its gate, and makes AIAS 5.0 the last validated release. Ranking is reported as part of Presence (Methodology v1.14 and v1.16). Coverage passed its gate ({{L:cov.verdict}}, Methodology v1.12) and is AIAS 3.0's part. Grounding's first gate returned {{L:gr.gate}} (Methodology v1.13) and is re-tested in its Paper B (Methodology v1.22). Sentiment's first instrument did not pass (the separability leg against Presence was {{L:se.h2.v}}, Methodology v1.20); its last redesign (Methodology v1.21) is confirmed on the {{L:se.redesign.data}} wave. {{P:PART5_SENTENCE}}.

This paper reports the release. Section 3 sets out the corpus, the {{P:N_SCORES}} scores and the tests; Section 4 gives the evidence: the calibration of {{P:N_SCORES}} scores, their dissociation, stability over three months, predictive validity and discriminant validity; Section 5 states the AIAS 5.0 construct; Sections 6 and 7 discuss it and its limits.

# 2. Theoretical positioning

Each AIAS part reads one way in which AI answers can make a brand come to mind and to hand: how often it is named (Presence), how evenly different models name it (Consistency), across how many buying situations (Coverage), from which sources (Grounding) and in what tone beside its rivals (Sentiment). The Ehrenberg-Bass view predicts that most such readings follow size (Double Jeopardy), so a part is kept only where it carries information that Presence does not. AIAS reports each part as its own score and adds a combined score only if one passes its pre-registered tests (AIAS 2.0: class {{L:z.class}}, no composite). A validated release adds what a measurement needs beyond separability: stability over time, a link to later behaviour, and separation from the established measures of Mental and Physical Availability.

# 3. Corpus, scores and tests

## 3.1 Corpus and panel

The corpus is the programme's five-category omnibus: audiophile headphones, skincare, cosmetics, automotive and premium spirits, {{L:cov.units}} brand units, with the registries fixed in v0.19--v0.23, unchanged. The panel is N3, the newest generally available flagship of each of three providers at the first wave, search off for the scores. Three waves on N3 carry the release: $t_4$ (v0.42), $t_5$ (v0.45, from {{L:t5.window}}) and $t_6$ ({{P:T6_PREREG_ID}}, targeted for {{L:t6.target}}), each the same {{L:t5.calls}} calls. {{P:T6_PANEL_SENTENCE}}

## 3.2 The {{P:N_SCORES}} scores

Presence and Consistency are computed as in AIAS 2.0 on N3; on the newest models Presence kept the older panel's brand order (ρ = {{L:g.p.rho}}, n = {{L:g.p.n}}; {{L:g.p.rho_corr}} after the coding correction of 25 November 2026). Coverage is Cov\*, rated for {{L:cov.rated}} brands. {{P:PART4_NAME}} and {{P:PART5_NAME}} are scored by their own locked instruments.

## 3.3 The release's analyses

Each analysis is pre-registered in {{P:PREREG_ID}}, registered before its inputs were read.

*Calibration of {{P:N_SCORES}} scores.* As for two scores (Methodology v1.9) and three (AIAS 3.0), the calibration asks whether any combination of the scores both adds information to Presence and keeps each part separate. Candidates: {{P:CAL_N_CANDIDATES}}. Discovery on the archived waves $t_4$ and $t_5$; confirmation on $t_6$.

*Dissociation of {{P:N_SCORES}} scores.* Every pair and each score against the other {{P:N_OTHERS}}, on the same brands, models and week.

*Stability over three months.* The $t_6$ wave repeats $t_4$'s design on the same model IDs, with the programme's stability bar (confirmed at ρ of {{L:t5.bar.conf}} or more, falsified below {{L:t5.bar.fals}}).

*Predictive validity.* The programme's prospective study (v0.43, Stage 2) reads November scores against the change in US search interest to the four weeks ending {{L:pv.s2.window_end}}, from pulls no earlier than {{L:pv.s2.first_pull}}; each released part enters by a dated amendment. Monthly snapshots from {{L:pv.snap.first}} are stored for a separate reading. {{P:PRED_SNAP_SENTENCE}} {{P:KEEPA_SENTENCE}}

*Discriminant validity.* {{P:DISC_SENTENCE}}

## 3.4 Pre-registration chain

From January 2027 every new pre-registration is filed on OSF Registries and its data, code and papers are deposited on Zenodo, linked from the registration. The release pre-registration {{P:PREREG_ID}} ({{P:PREREG_DATE}}) fixes the analyses and the wording of this paper's headline for every possible outcome; the outcome set the wording class {{P:CLASS}}. Deviations: {{P:DEVIATIONS_COUNT}} dated entries.

# 4. Evidence

## 4.1 Calibration of {{P:N_SCORES}} scores

{{P:CAL_COMPOSITE_SENTENCE}} The best candidate ranked brands with a correlation of {{P:CAL_RHO_AP}} to Presence. The reference is AIAS 2.0's no-composite result: on the older panel the descriptive combined score ranked brands at {{L:z.nocomp.rho}} to Presence, against a line of {{L:z.nocomp.k2}}.

{{P:FIG_CALIBRATION}}

## 4.2 {{P:N_SCORES_CAP}} scores on the same brands

{{P:DIS_SENTENCE}} Verdict: {{P:DIS_VERDICT}} ({{P:DIS_N}} brands rated on all {{P:N_SCORES}}). For reference, Coverage was separate from Presence at ρ = {{L:cov.h1.rho}} and from Consistency at {{L:cov.h2.rho}} (Paper A bands: separate at $|\rho_w| \leq$ {{L:cov.band.conf}}), and Grounding's leg against Coverage was ρ = {{L:gr.cov.rho}} (n = {{L:gr.cov.n}}).

{{P:FIG_DISSOCIATION}}

## 4.3 Stability over three months

Recall Presence from $t_4$ to $t_6$: ρ = {{P:T6_PRES_RHO}}, n = {{P:T6_PRES_N}}, {{P:T6_PRES_V}}. Consistency: ρ = {{P:T6_CONS_RHO}}, {{P:T6_CONS_V}}. Drift beyond run-to-run noise: {{P:T6_DRIFT_V}}. {{P:T6_PARTS_SENTENCE}} Coverage's reliability across samples of situations was {{L:cov.splitrel}} (Paper B), and the short-term wave carried {{L:t5.no_cov}}.

{{P:FIG_STABILITY}}

## 4.4 Predictive validity

On past data, the Presence hypothesis was {{L:pv.s1.presence}} and the Consistency hypothesis {{L:pv.s1.consistency}} (v0.43, Stage 1). Prospectively, the primary Presence test was {{P:PRED_S2_PRESENCE_V}}. {{P:PRED_S2_SENTENCE}} {{P:PRED_SNAP_SENTENCE}} {{P:KEEPA_SENTENCE}}

## 4.5 Discriminant validity

{{P:DISC_SENTENCE}}

# 5. The AIAS 5.0 construct

*Claim 1 --- {{P:N_SCORES}} parts, reported as a profile.* {{P:HEADLINE}}

*Claim 2 --- each part is separable.* Governed by each part's gate and the release's dissociation study ({{P:DIS_VERDICT}}).

*Claim 3 --- stability.* {{P:T6_PRES_V}} for Presence over three months. {{P:T6_PARTS_SENTENCE}}

*Claim 4 --- validity beyond separability.* {{P:PRED_S2_SENTENCE}} {{P:DISC_SENTENCE}}

*Claim 5 --- combined score.* {{P:CAL_COMPOSITE_SENTENCE}}

*Claim 6 --- Sentiment's status.* {{P:LABELS_SENTENCE}}

# 6. Discussion

{{P:HEADLINE}} {{P:PART5_SENTENCE}}. {{P:LABELS_SENTENCE}}

# 7. Limitations

One panel of three models, one per provider, in US English, on five categories whose brands were fixed in May 2026; the same model IDs are not proof of the same models across waves. {{P:T6_PANEL_SENTENCE}} Predictive validity rests on one outcome (search interest) over one horizon. {{P:KEEPA_SENTENCE}} {{P:LABELS_SENTENCE}}

# 8. Future research

Non-English panels, panel-construction sensitivity and the programme's final construct-validity synthesis follow this release.

# Declarations {-}

## Conflict of interest {-}

This release selects no brands and makes no collection of its own beyond the third wave on the newest models, whose pre-registration states its handling; it reads the records of the five category studies and of each part's papers, whose conflict-of-interest declarations apply unchanged. The declaration is reproduced from Coverage Paper A (Methodology v1.12, revision of November 2026).

{{L:coi.v112}}

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. The study queries large language models under their public interfaces.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## Data and code availability {-}

Release pre-registration: {{P:PREREG_ID}}. Outputs, data lock and deviations record: {{P:DEPOSIT}}. Records deposited by 19 February 2027 stay at OSF `ec6wh`. Code: github.com/thirdsystem-aias/aias, tag {{P:PREREG_TAG}}.

# References {-}

González Castro, P. U. (2026). *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval*. SSRN 6659000.

González Castro, P. U. (2026). *Tri-System Brand Growth: The AI Mediation Layer*. MSI Working Paper, Report No. 26-132. Marketing Science Institute.

González Castro, P. U. (2026). *AI Availability as a Third Measurable Layer of Brand Availability* (AIAS 1.0). SSRN 6817841.

González Castro, P. U. (2026). *Presence and Consistency: A Two-Component Measurement of AI Availability. The AIAS™ 2.0 Synthesis*. SSRN 7717659.

González Castro, P. U. (2026). *Coverage of Buying Situations in AI Answers about Brands* (AIAS™ Methodology v1.12). Third System; OSF `ec6wh/methodology/v1_12`.

González Castro, P. U. (2026). *Cross-Generation Stability of AI Brand Presence and Consistency* (v0.42). Third System; OSF `ec6wh/v42`.

González Castro, P. U. (2026). *AI Availability Scores and Later Change in Brand Search Interest* (v0.43). Third System; OSF `ec6wh/v43`.

Romaniuk, J., & Sharp, B. (2016). *How Brands Grow: Part 2*. Oxford University Press.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.
