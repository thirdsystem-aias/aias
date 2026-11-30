---
title: "{{X:TITLE_PART}}: A Four-Component Measurement of AI Availability"
subtitle: "{{X:SUBTITLE}}"
date: "{{P:MONTH}}"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{setspace}
  \usepackage{float}
  \floatplacement{figure}{H}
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

{\LARGE \textbf{ {{X:TITLE_PART}} }}\\[6pt]
{\Large \textbf{A Four-Component Measurement of AI Availability}}\\[8pt]

{\large {{X:SUBTITLE}} }\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Release pre-registration: \texttt{ {{P:PREREG_TAG}} } (commit \texttt{ {{P:PREREG_COMMIT}} }; locked {{P:PREREG_DATE}})\\
Data and code: {{P:DEPOSIT}}\\

\end{center}
\end{titlepage}

# Abstract {-}

AIAS 1.0 released Presence, how often a panel of large language models names a brand; AIAS 2.0 added Consistency, how evenly the models name it; AIAS 3.0 added Coverage, in how many of a category's buying situations the answers name it. {{P:COV_CLASS_SENTENCE}} This release adds a fourth component, {{X:PART}}: {{X:DEF}}. {{X:PAPER_A}} {{X:PAPER_B}} On the same brands, models and week as AIAS 3.0's scores, {{X:PART}} was tested against Presence, Consistency and Coverage taken together. {{P:CAL_COMPOSITE_SENTENCE}} {{P:DIS_PREVIEW_SENTENCE}} {{P:PRED_SENTENCE}} {{P:HEADLINE}} The results bind to one panel of three models, five categories and US English.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; large language models; {{X:PART}}; measurement synthesis

**JEL codes:** M31; L86, L15, D83, M37

**Paper status:** {{P:PAPER_STATUS_LEAD}} Synthesis of locked records plus the release's calibration and dissociation analyses under the release pre-registration {{P:PREREG_TAG}}; every statistic is taken from a locked verdict file or from the release's own outputs at its data lock ({{P:DATA_LOCK_TAG}}); deviations recorded in `anchor/DEVIATIONS.md` (dated entries: {{P:DEVIATIONS_COUNT}}). Every {{X:PART_LC}} result is {{X:CONDITIONAL}}.

# 1. Introduction

AI Availability --- the discoverability and representation of a brand in the outputs of large language models (LLMs) --- has been proposed as a third measurable layer of brand availability (González Castro, 2026, SSRN 6659000), beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010; Romaniuk & Sharp, 2016), within the Tri-System framework (González Castro, 2026, MSI Working Paper 26-132). The AIAS programme adds components one at a time and releases a component only after it has passed a pre-registered separability gate, a second paper of robustness tests, and a calibration that decides how it is reported beside the components already released.

The programme's release rule, set on 12 November 2026, gives each remaining part the next release number when it passes its gate: AIAS 3.0 for the first, AIAS 4.0 for the second. Ranking did not pass and is reported as part of Presence. Coverage passed first and was released in AIAS 3.0. {{X:PART}} is the second part to pass, and this paper reports its release.

Section 3 sets out the corpus, the four scores and the tests; Section 4 gives the evidence: {{X:PART}}'s gate and its second test, the calibration of four scores, the dissociation of the four, {{X:PART}} over time and predictive validity; Section 5 states the AIAS 4.0 construct; Sections 6 and 7 discuss it and its limits.

# 2. Theoretical positioning

AIAS reports each component as its own score and adds a combined score only if one passes its pre-registered tests (AIAS 2.0). A new component has to add information to the components already released, taken together as well as one at a time: a part can be separate from each earlier part and still be predictable from their combination. This release applies that test, in the form the AIAS 6.0 Preview locked for its own structure analysis, to {{X:PART}} against Presence, Consistency and Coverage.

# 3. Corpus, scores and tests

## 3.1 Corpus, panel and week

The corpus is the programme's five-category omnibus: audiophile headphones, skincare, cosmetics, automotive and premium spirits, with the brand registries fixed in v0.19--v0.23, unchanged. The panel is N3, the newest generally available flagship of each of three providers at the time of the fourth wave (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon). The four scores come from one week of answers: Presence and Consistency from the fourth omnibus wave ($t_4$, v0.42), Coverage from its own situation questions to the same models in the same week, and {{X:PART}} from the same week's answers ({{X:CONDITION}}). This is AIAS 3.0's score set with one part added.

## 3.2 The three released scores

Presence, Consistency and Coverage enter exactly as AIAS 3.0 released them. {{P:COV_CLASS_SENTENCE}} On the newest models, Presence kept the brand order of AIAS 2.0's panel (ρ = {{L:g.p.rho}}, n = {{L:g.p.n}}) and Consistency kept it only partly (ρ = {{L:g.phi.rho}}, n = {{L:g.phi.n}}); after the coding correction of 25 November 2026 these are {{L:g.p.rho_corr}} and {{L:g.phi.rho_corr}}, with both verdicts unchanged (v0.42 erratum).

## 3.3 {{X:PART}}

{{X:PART}} is {{X:DEF}}. {{P:CAL_RULE}} {{X:PREVIEW_NOTE}}

## 3.4 The release's analyses

Each analysis is pre-registered in {{P:PREREG_TAG}}, locked {{X:LOCK_WHEN}} and before any of the release's own statistics existed.

*Calibration of four scores.* As Methodology v1.9 did for two scores and AIAS 3.0 for three, the calibration asks whether any combination of the four both adds information to Presence and keeps each component separate, without crediting brands for one or two mentions. The candidates ({{P:CAL_N_CANDIDATES}}) and the rules are those of the release pre-registration.

*Dissociation of the four scores.* On the brands rated on all four, the ranks of {{X:SYM}} within category are regressed on the ranks of Presence, Consistency and Coverage together, and the adjusted correlation is read against the programme's bands. {{X:PART}} against Coverage is read separately, because no gate governs that pair. {{P:DIS_PREVIEW_SENTENCE}}

*Predictive validity.* Under the rule of the programme's predictive-validity study (v0.43, §2.6), a component that passed its gate enters that study's prospective stage by a dated amendment, with the outcome, windows, statistic and verdict rule unchanged. The outcome is the change in each brand's US search interest to the four weeks ending {{L:pv.s2.window_end}}, measured from pulls no earlier than {{L:pv.s2.first_pull}}. {{P:PRED_SENTENCE}}

## 3.5 Pre-registration chain

{{X:PART}}'s studies ({{X:VERSIONS}}) were each locked before the answers they test existed. The release pre-registration {{P:PREREG_TAG}} (commit {{P:PREREG_COMMIT}}, {{P:PREREG_DATE}}) fixes the calibration and dissociation analyses and the wording of this paper's headline for every possible outcome, in the form of the AIAS 2.0 outline; the outcome set the wording class {{P:CLASS}}. Dated deviation entries: {{P:DEVIATIONS_COUNT}}.

# 4. Evidence

## 4.1 {{X:PART}} passes its gate

{{X:PAPER_A}}

{{X:FIG_A_LINE}}

{{X:PAPER_B}} The gate was issued on {{P:PART_GATE_DATE}}: {{P:PART_GATE}}.

## 4.2 {{X:PART}} over time

{{P:PART_RETEST_SENTENCE}}

## 4.3 Calibration of four scores

{{P:CAL_COMPOSITE_SENTENCE}} Against Presence, the combined score named here ranked brands with a correlation of {{P:CAL_RHO_AP}}. {{X:SYM}} is rated for a share of {{P:CAL_SHARE_RATED}} of the brands under the selected rule. AIAS 2.0's no-composite result is the reference: on the older panel the descriptive combined score ranked brands at {{L:z.nocomp.rho}} to Presence, against a line of {{L:z.nocomp.k2}}.

{{P:FIG_CALIBRATION}}

## 4.4 Four scores on the same brands

Against Presence, Consistency and Coverage together, {{X:PART}} gave an adjusted correlation of {{P:DIS_JOINT}} ({{P:DIS_N}} brands rated on all four). Verdict: {{P:DIS_VERDICT}}. Pairwise on the same brands, {{X:PART}} correlated at {{P:DIS_RHO_P_X}} with Presence and {{P:DIS_RHO_C_X}} with Consistency. {{P:DIS_RHO_COV_X}} {{X:OVERLAP_NOTE}} {{P:DIS_PREVIEW_SENTENCE}}

{{P:FIG_DISSOCIATION}}

## 4.5 Predictive validity

The programme's first predictive test, on past data, read Presence and Consistency against later change in search interest: the Presence hypothesis was {{L:pv.s1.presence}} and the Consistency hypothesis {{L:pv.s1.consistency}} (v0.43, Stage 1). The {{X:PART}} amendment to the prospective stage was deposited on {{P:PRED_AMENDMENT_DATE}}. {{P:PRED_SENTENCE}}

# 5. The AIAS 4.0 construct

*Claim 1 --- four components, reported as a profile.* {{P:HEADLINE}}

*Claim 2 --- what {{X:PART}} is.* {{X:PART}} is {{X:DEF}}.

*Claim 3 --- {{X:PART}} is separable from the released components.* Governed by {{X:PART}}'s gate ({{P:PART_GATE}}) and the release's dissociation study ({{P:DIS_VERDICT}}).

*Claim 4 --- stability.* {{P:PART_RETEST_SENTENCE}}

*Claim 5 --- combined score.* {{P:CAL_COMPOSITE_SENTENCE}}

*Status.* {{X:PART}} is a {{X:LABEL}}. No component is called validated: stability over months and predictive validity are untested for the parts added after AIAS 2.0.

# 6. Discussion

{{X:PART}} adds a reading that the three released scores do not give. The evidence that it is separate rests on its gate and on one week of answers for the four-score tests. {{P:APOS_SENTENCE}}

# 7. Limitations

{{X:LIMIT}} The four scores come from one week of answers on one panel of three models, in US English and five categories; every floor requires naming, so the brands rated on all four lean to well-named brands. Behavioural validity: {{P:PRED_SENTENCE}} {{P:APOS_SENTENCE}}

# 8. Future research

{{X:FUTURE}} The next release, AIAS 5.0, adds the remaining part if its gate passes, and the programme's validation track tests stability over months and predictive validity.

# Declarations {-}

## Conflict of interest {-}

This release selects no brands and makes no new collection; it reads the records of the studies it synthesises, each with its own conflict-of-interest declaration. The declaration of Coverage Paper A (Methodology v1.12, revision of November 2026) covers all five registries and every item of record, and is reproduced here unchanged; the declarations of {{X:PART}}'s studies ({{X:VERSIONS}}) state the same items for the same registries.

{{L:coi.v112}}

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. The study queries large language models under their public interfaces.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## Data and code availability {-}

Release pre-registration, outputs, data lock and deviations record: {{P:DEPOSIT}}. Component studies: OSF `ec6wh`, `methodology/` (Coverage v1.12 and v1.19; {{X:PART}} {{X:VERSIONS}}). Code: github.com/thirdsystem-aias/aias, tag {{P:PREREG_TAG}}.

# References {-}

González Castro, P. U. (2026). *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval*. SSRN 6659000.

González Castro, P. U. (2026). *Tri-System Brand Growth: The AI Mediation Layer*. MSI Working Paper, Report No. 26-132. Marketing Science Institute.

González Castro, P. U. (2026). *AI Availability as a Third Measurable Layer of Brand Availability* (AIAS 1.0). SSRN 6817841.

González Castro, P. U. (2026). *Presence and Consistency: A Two-Component Measurement of AI Availability. The AIAS™ 2.0 Synthesis*. SSRN 7717659.

González Castro, P. U. (2026). *Presence, Consistency and Coverage: A Three-Component Measurement of AI Availability* (AIAS 3.0). Third System.

González Castro, P. U. (2026). *One Score or Two? Calibrating a Presence and Consistency Composite for AI Brand Availability* (AIAS™ Methodology v1.9). Third System; OSF `ec6wh`.

González Castro, P. U. (2026). *Coverage of Buying Situations in AI Answers about Brands* (AIAS™ Methodology v1.12). Third System; OSF `ec6wh/methodology/v1_12`.

{{X:REF}}

González Castro, P. U. (2026). *Cross-Generation Stability of AI Brand Presence and Consistency* (v0.42). Third System; OSF `ec6wh/v42`.

González Castro, P. U. (2026). *AI Availability Scores and Later Change in Brand Search Interest* (v0.43). Third System; OSF `ec6wh/v43`.

Romaniuk, J., & Sharp, B. (2016). *How Brands Grow: Part 2*. Oxford University Press.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.
