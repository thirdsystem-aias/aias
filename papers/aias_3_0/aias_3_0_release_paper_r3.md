---
title: "Presence, Consistency and Coverage: A Three-Component Measurement of AI Availability"
subtitle: "The AIAS™ 3.0 Release: Coverage of Buying Situations Added to the Measurement"
author: "Pablo Ulpiano González Castro"
date: "December 2026, revised January 1, 2027"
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
  \usepackage{longtable}
  \floatplacement{figure}{H}
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Presence, Consistency and Coverage}}\\[6pt]
{\Large \textbf{A Three-Component Measurement of AI Availability}}\\[8pt]

{\large The AIAS™ 3.0 Release: Coverage of Buying Situations Added to the Measurement}\\[6pt]
{\large \textit{Corrected version: Coverage was withdrawn as a score on 22 December 2026}}\\[16pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[12pt]

Release pre-registration: \texttt{aias-3-0-prereg-r1} (commit \texttt{2545427655}; locked 2026-11-27)\\
Data lock: \texttt{aias-3-0-data-locked}\\
Data and code: OSF, osf.io/ec6wh (DOI 10.17605/OSF.IO/EC6WH), AIAS 3.0 folder\\[10pt]
December 2026 · revised 3 December (r2) 2026 and 1 January 2027 (r3)\\

\end{center}
\vspace{0.2cm}
{\small\raggedright
\textbf{Notice of revision (1 January 2027; r3).} Coverage passed the tests reported in this paper and was published as a third score on 3 December 2026. Two later registered tests of its brand order failed, and on 22 December it was withdrawn as a score. This revision says so wherever the first text treats Coverage as a standing component. Versions r1 and r2 stay available.

\vspace{0.5em}
\textbf{What changed.} Table A lists the corrected statements beside the ones first printed. Table B says how much of each claim still stands. Section 4.9 and Figure 5 are new. Figures given for the order of brands ``by Consistency'' across the change of models belong to the ratio behind the score, and now say so.

\vspace{0.5em}
\textbf{What did not change.} No stored answer and no computed value changed. Every registered verdict, the wording class (A) and the headline are kept as they were returned, as a record.\par}
\end{titlepage}

# Abstract {-}

This release tested a third component of AI Availability beside Presence, how often AI models name a brand, and Consistency, how evenly they name it. The third is Coverage: whether a brand is named across the buying situations of its category or only in a few, read against how often it is named at all. It was asked in 14 situations per category of the newest flagship model of each of three providers, for 112 brands in five categories.

The registered results are kept as a record. Coverage passed its gate, with a rank correlation of 0.055 with Presence and −0.060 with Consistency. On the 47 brands rated on all three scores, it was confirmed as separate from the other two taken together (adjusted correlation 0.000, 95% interval 0.000 to 0.431). One combined score passed its limits as a candidate. The registered headline called the three components separable.

Later tests, also registered, went the other way. Asking for five brands in place of several changed the brand order (0.128, 36 brands). A second set of 14 situations gave an order unrelated to the first (0.021, 42 brands). On that second set Coverage also moved with Presence (0.494). Coverage was withdrawn as a score on 22 December 2026, and no combined score that contains it can be adopted.

Two scores stay published. When the newest models replaced the older ones, Presence kept its brand order (0.83, 112 brands), and the ratio behind Consistency kept it only partly (0.31, 73 brands). Presence is the one to rely on.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; category entry points; large language models; Coverage; withdrawal; Double Jeopardy; measurement synthesis

**JEL codes:** M31; L86; L15; D83; M37

**Paper status:** Built after the release's data lock (aias-3-0-data-locked). Synthesis of locked records plus the release's calibration and dissociation analyses under the release pre-registration aias-3-0-prereg-r1, each run once after the lock; every statistic is taken from a locked verdict file or from the release's own outputs, except the dated corrections of revision r2, which are marked where they appear; the data lock (\mbox{aias-3-0-data-locked}) follows the AIAS 6.0 Preview's. Deviations recorded in `anchor/DEVIATIONS.md` (6 dated entries at first publication; Entries 6 and 7 record revision r2 of 3 December 2026). Revision r3 of 1 January 2027 adds the later tests and the withdrawal of Coverage. Part of the AIAS measurement programme.

# 1. Introduction

AI Availability, the discoverability and representation of a brand in the outputs of large language models (LLMs), has been proposed as a third measurable layer of brand availability (González Castro, 2026, SSRN 6659000), beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010; Romaniuk & Sharp, 2016), within the Tri-System framework (González Castro, 2026, MSI Working Paper 26-132). The AIAS programme adds components one at a time and releases a component only after it has passed a pre-registered separability gate, a second paper of robustness and structure tests, and a calibration that decides how it is reported beside the components already released. AIAS 1.0 (SSRN 6817841) released Presence. AIAS 2.0 (SSRN 7717659) released Consistency and reported the two scores side by side, because no combined score both added information to Presence and kept Consistency separate from it. Passing those steps turned out to be too weak a standard for release: none of them asked whether the brand order survives a change of wording or a second set of situations.

The programme's release rule, set on 12 November 2026, gives each remaining part the next release number when it passes its gate. Ranking did not pass (it is reported as part of Presence; Methodology v1.14 and v1.16). Coverage passed its gate on 14 November 2026 and was the third component released. It was withdrawn as a score on 22 December 2026, after the tests in Section 4.9.

Coverage carries the Ehrenberg-Bass idea of category entry points into AI answers. A buyer meets a category in situations, and the number of situations a brand is linked to is a core part of its Mental Availability (Romaniuk & Sharp, 2016). The analogue for AI answers is whether a brand is named across a category's buying situations or only in a few. The difficulty, known before any data, is Double Jeopardy: bigger brands are linked to more situations, so a raw count of situations would follow Presence, and a component built on it would repeat the failure of the programme's first Consistency instrument (Methodology v1.7), which the dispersion instrument of Methodology v1.8 replaced. Coverage Paper A therefore defined a rate-adjusted breadth, Cov\*, and tested it against Presence, Consistency and the brand's own naming rate.

This paper reports the release and what followed it. Table A gives the corrections made in revision r3, and Table B the state of each claim. Section 3 sets out the corpus, the three scores and the tests; Section 4 gives the evidence: the gate (Paper A), robustness and structure (Paper B), the calibration of three scores, the dissociation of the three, the coding sensitivity, Coverage over time, predictive validity and the later tests that led to the withdrawal; Section 5 states the AIAS 3.0 construct; Sections 6 and 7 discuss it and its limits.

\Needspace{2.4in}

**Table A. Statements corrected in revision r3, with the first printed version beside each**

```{=latex}
\begingroup\small\setstretch{1.0}
\begin{longtable}{@{}>{\raggedright\arraybackslash}p{1.45in}>{\raggedright\arraybackslash}p{1.95in}>{\raggedright\arraybackslash}p{2.75in}@{}}
\toprule
\textbf{Subject} & \textbf{First printed} & \textbf{Corrected} \\
\midrule
\endhead
Coverage & ``A third component''; ``three separable components'' & A measure that passed its first tests and failed two later ones. Withdrawn as a score on 22 December 2026 \\ \addlinespace[3pt]
Brand order when the question changes & Not tested & ``Name five brands'': 0.128 (36 brands), FALSIFIED. ``Best'' wording: 0.608 (51 brands), CONFIRMED (v1.26) \\ \addlinespace[3pt]
Brand order on other situations & Expected from split halves (0.459, MARGINAL) & A second set of 14: 0.021 (42 brands), FALSIFIED (v1.29) \\ \addlinespace[3pt]
Coverage with Presence & 0.055, CONFIRMED & 0.055 on the first set. On the second set 0.494 (45 brands), MARGINAL, and 0.561 with the apostrophe read, above the 0.50 line \\ \addlinespace[3pt]
Coverage over time & Not tested & 0.580 after three weeks (51 brands), CONFIRMED; 0.521 after five weeks (30 brands, two models), MARGINAL \\ \addlinespace[3pt]
Combined score & One candidate awaits a wave that confirms it & Cannot be adopted, since it contains Coverage. The same holds for all eight \\ \addlinespace[3pt]
Order ``by Consistency'' across models & 0.310 (0.304 corrected), 73 brands & That is the ratio φ. The value of record is 0.306. On the score itself: 0.452, 50 brands, not a registered test \\ \addlinespace[3pt]
Coverage and buying & A predictive test is registered & The test stays on record. No result exists \\ \addlinespace[3pt]
Bacardi & Presence 38.3; not rated on Consistency & 40.7 with ``Bacardí'' counted. It then has six mentions and a Consistency of 94.0 \\ \addlinespace[3pt]
Declarations & No general statement on the employer's group, or on its stake in an AI company; no financial-interests statement & Added in dated text under the original statement \\
\bottomrule
\end{longtable}
\addtocounter{table}{-1}
\endgroup
```

\Needspace{2.4in}

**Table B. The claims of this paper after revision r3**

```{=latex}
\begingroup\small\setstretch{1.0}
\begin{longtable}{@{}>{\raggedright\arraybackslash}p{0.25in}>{\raggedright\arraybackslash}p{1.75in}>{\raggedright\arraybackslash}p{1.3in}>{\raggedright\arraybackslash}p{2.75in}@{}}
\toprule
\textbf{} & \textbf{Claim} & \textbf{State} & \textbf{Why} \\
\midrule
\endhead
1 & Three components, reported as a profile & Can't stand & Two scores stay published. The registered headline (class A) is kept as a record \\ \addlinespace[3pt]
2 & Coverage is breadth across buying situations & Stands as a definition & The quantity is defined and can be computed. Its brand order depends on the questions \\ \addlinespace[3pt]
3 & Separable from Presence and Consistency & Can't stand in general & Confirmed on the first set of situations. On the second set Coverage moved with Presence \\ \addlinespace[3pt]
4 & Reliability & Can't stand & The order repeats with the same questions. It does not survive five-brand wording or new situations \\ \addlinespace[3pt]
5 & No typology and no phantom signature found & Stands & Nothing was found. That is weaker than showing that nothing is there \\ \addlinespace[3pt]
6 & Combined score & Can't stand & The candidate contains Coverage \\ \addlinespace[3pt]
-- & Presence keeps its order on the newest models & Stands & 0.827, 112 brands (v0.42) \\ \addlinespace[3pt]
-- & Consistency keeps it only partly & Stands, reworded & The figure is the ratio's. Do not compare Consistency across a change of models \\
\bottomrule
\end{longtable}
\addtocounter{table}{-1}
\endgroup
```


# 2. Theoretical positioning

Category entry points are the cues that bring a category, and then a brand, to mind in a buying situation (Romaniuk & Sharp, 2016). Their count per brand follows Double Jeopardy, so a brand's linkage is best read against what its size predicts rather than as a raw count. Cov\* follows the same logic inside each model's answers: a brand's breadth across situations is read against the breadth expected from its number of mentions alone (Section 3.3).

AIAS reports each component as its own score and adds a combined score only if one passes its pre-registered tests and a confirmation (AIAS 2.0). The Tri-System framework (MSI Working Paper 26-132) treats AI answers as a route by which brands come to mind and to hand; Coverage was meant to ask whether that route opens across a category's situations or only in some.

# 3. Corpus, scores and tests

## 3.1 Corpus and panel

The corpus is the programme's five-category omnibus: audiophile headphones, skincare, cosmetics, automotive and premium spirits, with the brand registries fixed in v0.19--v0.23, unchanged (112 brand units; Rare Beauty is one brand in two studies, so it is two units). The panel is N3, the newest generally available flagship of each of three providers (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon), search off. Presence and Consistency on N3 come from the fourth omnibus wave, $t_4$ (v0.42); Coverage comes from Paper A's own situation questions to the same models in the same week (Paper A: 900 of 900 calls answered, Claude Opus 5.5 included for continuity).

## 3.2 Presence and Consistency, and the bridge from AIAS 2.0

AIAS 2.0's scores were measured on a six-model panel that is retiring. On the newest models (v0.42), recall Presence kept the brand order of the older panel (ρ = 0.827, n = 112, CONFIRMED; first printed 0.828). The order on φ, the ratio on which the Consistency score is built, held only partly (ρ = 0.306, n = 73, MARGINAL; first printed 0.310). Both are values of record since 15 December 2026, with the typographic apostrophe read in both waves and ties ranked as ties. Earlier versions of this paper gave the second figure as the order "by Consistency". φ exists for every brand named at least once and short of every time; the score is given only from six mentions. On the score itself the agreement is $\rho_w$ = 0.452 on the 50 brands rated on both panels (D3, descriptive; no test was registered for it). One older model, Gemini 2.5 Flash, was cut off in headphones and spirits. Without those answers the value on φ falls below 0.30, which the registered rule reads as a failure (post hoc).

Consistency levels are not comparable with AIAS 2.0's published values, because the scale's maximum depends on the number of models. A Consistency score is therefore a reading of the models asked on a given date. For Presence, the within-category order on the newest models follows AIAS 2.0's published Presence at $\rho_w$ = 0.823, with a mean level 4.2 points higher (D3).

## 3.3 Coverage

Coverage Paper A fixed 14 buying situations per category, two for each of seven cue types, each asked as a brand-free question. For each brand and model, Cov\* compares the number of situations in which the brand is named with the number expected if the brand were named without regard to the situation, given the same number of mentions, and scales the difference so that situation-blind naming scores 50. Cov\* is rated only when the panel's mentions of a brand total at least 14 and at least two models name it; 51 brands met the floor. Under the release's selected rule Cov\* keeps Paper A's definition, scale and floor (Cov\* (v1.12 section 2.4), floor 14, ≥ 2 models). It rates a share of 0.455 of the brands (51 of 112); at Paper A's lower and upper sensitivity floors the share would be 0.580 and 0.321 (descriptive).

## 3.4 The release's analyses

Two analyses complete the release; each is pre-registered in aias-3-0-prereg-r1, locked on 2026-11-27 before any of its statistics existed, and each was run once by the release scorer, whose lock, input and order checks passed (MQ_Lock, MQ_Inputs, MQ_Join, MQ_Parity, MQ_SQ, MQ_Blind).

*Calibration of three scores.* As Methodology v1.9 did for two scores, the calibration asks whether any combination of the three scores both adds information to Presence and keeps each component separate. Three binary choices give 8 candidates: the Coverage statistic (Cov\* or its mid-p variant Cov\*_mid), the rule for brands below the floor (FLOOR, which leaves them unrated; or SHRINK, Cov\* shrunk towards 50 with a weight that grows with the brand's mentions), and the form (ADD3, the mean of the rated scores; or MOD3, Presence scaled by the other two). Every candidate must pass three constraints: K1, Cov\* within the candidate stays separate from Presence and from Consistency ($|\rho_w| \leq$ 0.50); K2, the combined score A must not repeat Presence ($|\rho_w(A, P)| \leq$ 0.95 over all brands); K3, brands with one or two mentions gain no more in A than in Presence plus a fixed margin. Coverage has one wave, so the candidates that pass are ranked by the split-half reliability of A over the two locked halves of the situations (Spearman--Brown stepped up). A passing candidate is reported, and by the pre-registration's default it waits for adoption until a wave that re-measures Coverage confirms it.

*Dissociation of the three scores.* On U3, the brands rated on all three scores, the primary test H3_Cov_Joint regresses the within-category ranks of Cov\* on those of Presence and Consistency together and reads the adjusted multiple correlation $R_{adj}$ against the programme's bands (separate at or below 0.30, overlapping at or above 0.50); the pairwise rows on U3 are secondary and never set the outcome alone. The AIAS 6.0 Preview locks its own Coverage tests on the same week (governing verdict G3 of the pre-registration's wording rules). Its Coverage tests are read as issued in Section 4.5, beside the release's own.

*Predictive validity.* Under the rule of the programme's predictive-validity study (v0.43, §2.6), a component that passed its gate enters that study's prospective stage by a dated amendment, with the outcome, windows, statistic and verdict rule unchanged. The outcome is the change in each brand's US search interest to the four weeks ending 2027-03-06, measured from pulls no earlier than 2027-03-10. Coverage's predictive test, against the later change in US search interest, is registered in the programme's prospective predictive-validity study (v0.43, amendment deposited 2026-11-27); its result is due no earlier than 12 March 2027 and is not part of this release. The registration predates the withdrawal of Coverage and stays on record.

## 3.5 Pre-registration chain and deviations

Coverage Paper A was locked at tag `v1.12-prereg-r1` and deposited on OSF before its first call; Paper B at `v1.19-prereg-r1`, before Paper A's first call. The release pre-registration aias-3-0-prereg-r1 (commit 2545427655, 2026-11-27) fixes the calibration and dissociation analyses, the quotes-normalised coding sensitivity (S-Q, Section 4.6) and the wording of this paper's headline for every possible outcome, in the form of the AIAS 2.0 outline; the outcome set the wording class A, computed mechanically at the data lock with G3 DISTINCT.

Every deviation is recorded in a dated entry. The release's record (\texttt{osf/aias\_3\_0/anchor/\allowbreak DEVIATIONS.md}) holds Entry 0 (ex ante); Entry 1 (ex post); Entry 2 (ex post, descriptive); Entry 3 (ex post, descriptive); Entry 4 (ex post, descriptive); Entry 5 (ex post), and since revision r2 Entries 6 and 7 (ex post, 3 December 2026). Entry 0, written with the pre-registration draft on 26 November 2026, states what was read before the lock, carries the conflict-of-interest handling forward from Paper A, and fixes the anchor sequence; Entry 1, written on 28 November 2026 after the reproduction step of S-Q had been seen and before any S-Q or release statistic existed, replaces that step's exact-match rule with a tolerance (labels and coded cells exact, numbers within 0.01), after the reproduction of the published v1.12 and v1.19 verdict files on the same libraries differed by at most 0.0045 and 0.0060 (a tie-ranking difference between computing environments; the published values remain the record). The sequence is recorded in full: the exact rule as locked failed; a tolerance of 0.005 was set and failed on two v1.19 values; 0.01 was set and passed. The tolerance was chosen after the reproduction table had been seen and before any S-Q statistic existed. The S-Q analysis itself is recorded where the pre-registration requires, in the source studies' own files: v1.12 and v1.19 Entry 2 (28 November 2026, before any S-Q statistic: S-Q as a pre-specified sensitivity, the locked coding primary) and Entry 3 (the same tolerance). Entry 2 records that the release runs did not overlap the v0.46 collection (its last collection call ended about 7 h 55 min before the first release run; its one later model step, a judge run, about 4 h 55 min before); no effect on inference. Entry 3 adds that two earlier pieces of release work on the same day, the refused first S-Q run with its read-only diagnostics and a check of tied ranks, ran while that collection or its judge step was running; they made no model calls and wrote only scratch files. Entry 4 explains why the read-only count quoted in the pre-registration differs from the number of cells the S-Q run changed (Section 4.6). Entry 5, written before any G3 existed, fixes that a class B headline would print the release's own $R_{adj}$. None of these entries changes a rule, a value or a verdict. Entries 6 and 7, written after publication, record this revision (r2): Entry 6 the corrected conflict-of-interest declaration, Entry 7 the text and figure changes listed in the notice of revision; neither changes a rule, a value or a verdict.

# 4. Evidence

Sections 4.1 to 4.6 report the registered analyses as they were returned at the data lock of 3 December 2026. Section 4.9 reports the later tests that changed their meaning.

## 4.1 Coverage passes its gate (Paper A)

The situations changed which brands were named: brand sets overlapped more between runs of one question than between questions by 0.406 in Jaccard similarity, so the instrument check passed. Every gate leg was confirmed (Table 1), and the gate returned PASS. Raw coverage, the unadjusted share of situations, followed the naming rate as Double Jeopardy predicts; Cov\* did not.

Table: Coverage Paper A gate legs on panel N3, search off, and the panel replication, a secondary test outside the gate (v1.12 verdict file; pooled within-category Spearman $\rho_w$; bands: separate at $|\rho_w| \leq$ 0.30, overlapping at $\geq$ 0.50).

| Cov\* against | $n$ | $\rho_w$ | Verdict |
|:--------------------------|----:|-------:|:------------|
| Presence $P_{N3}$ | 51 | 0.055 | CONFIRMED |
| Consistency $C^*_{N3}$ | 47 | −0.060 | CONFIRMED |
| the brand's naming rate | 51 | 0.046 | CONFIRMED |
| the other half of the situations (reliability, stepped up) | 42 | 0.646 | CONFIRMED |
| Cov\* on a panel sharing two of the three models (replication; secondary test, outside the gate) | 51 | 0.853 | CONFIRMED |

![Pooled within-category $\rho_w$ of Cov\* with each comparator, with bootstrap intervals and the separability bands (Coverage Paper A, Figure 2, unchanged). ](../../reports/figs/v112/chart_02_legs_bands.pdf){#fig:gate width=96%}

Against the published AIAS 2.0 Presence of the older panel, Cov\* correlated at −0.020; against Ranking, which is reported as part of Presence, at −0.063.

## 4.2 Robustness and structure (Paper B)

Over the 64 balanced ways of halving the situations, the split-half reliability of Cov\* from the median correlation was 0.459, and the tenth percentile of the per-split reliabilities 0.172; the set-sampling test was MARGINAL. Paper A's own split lies at the 93.75th percentile of the splits. Dropping one cue type moved the order beyond the reference range for 1 of seven cue types (CONFIRMED).

![Split-half reliability of Cov\* for each balanced split of the situations, sorted (Coverage Paper B, Figure 1, unchanged). ](../../reports/figs/v119/chart_01_split_reliability.pdf){#fig:split width=92%}

## 4.3 What Coverage is not

Brands below the programme's recall floor were not more situation-bound by Cov\* (Cliff's δ = −0.062; 0.062 after Presence; FALSIFIED), and no automotive answer named a defunct brand (0 of 126; UNDETERMINED, because the test needs at least one such answer). Identity load could not be tested (26 eligible brands against a floor of 45; UNDETERMINED). A brand's lean towards a kind of situation did not repeat in the other situation of the same kind (mean ρ = −0.022, n = 44; FALSIFIED), so no typology is reported: NO TYPOLOGY (profiles do not replicate); structure reported descriptively. Coverage was released as a single breadth score.

## 4.4 Calibration of three scores

The calibration returned CANDIDATE COMPOSITE: 3 of the 8 candidates passed K1--K3 (Table 2), and the one with the highest split-half reliability, ADD3 | Cov\* | SHRINK, was selected (stepped-up reliability 0.961; no other passing candidate within the tie margin). One combined score (ADD3 | Cov\* | SHRINK) passed the calibration's constraints on one week of answers; it was reported as a candidate, to be adopted only if a wave that re-measured Coverage confirmed it. With Coverage withdrawn, it cannot be adopted. The selected candidate ranks brands at $\rho_w(A, P)$ = 0.847 with Presence (bootstrap interval 0.736 to 0.899), against the K2 limit of 0.95 and the 0.969 at which AIAS 2.0's floored two-part composite followed Presence on the older panel (against a line of 0.95). Under SHRINK, Coverage is defined for 84 brands, and on them its shrunk score correlates with Presence at −0.447 (inside K1's limit of 0.50, but far from the near-zero correlation of the floored Cov\*): shrinking towards 50 pulls the rarely named brands, which are also the low-Presence brands, to the middle of the scale. Its K3 gain is 2.9 points against a limit of 6.7. Leaving one category out, the same candidate is selected each time; its K1 correlations range from −0.494 to −0.421 (with Presence) and −0.108 to 0.201 (with Consistency), and its $\rho_w(A, P)$ from 0.823 to 0.885. The selection criterion has a direction worth stating: split-half reliability of A is highest where Coverage weighs least in A (the MOD3 candidates, which follow Presence most closely, have the highest reliabilities and each fails a constraint), so among passing candidates it favours those in which Coverage contributes less. Under S-Q the outcome is the same (CANDIDATE COMPOSITE, ADD3 | Cov\* | SHRINK, reliability 0.960), and none of the sensitivities SA, S-COI or SC changes it (0 label changes).

Table: The eight candidate combined scores (release calibration output, primary coding). $\rho_w$(Cov, P) and $\rho_w$(Cov, C\*): the candidate's Coverage statistic against Presence and Consistency (K1); $\rho_w$(A, P): the combined score against Presence over all brands (K2); $\Delta A$: the gain of brands with one or two mentions over brands with none, in points (K3, against the gain in Presence plus the margin); reliability: split-half over the two locked halves of the situations, stepped up. Selected candidate in bold.

| Candidate | $\rho_w$(Cov, P) | $\rho_w$(Cov, C\*) | K1 | $\rho_w$(A, P) | K2 | $\Delta A$ | K3 | Reliability | All |
|:----------------------|-----:|-----:|:--:|-----:|:--:|-----:|:--:|-----:|:--:|
| ADD3 \| Cov\* \| FLOOR | 0.055 | −0.060 | yes | 0.813 | yes | 2.1 | yes | 0.940 | yes |
| MOD3 \| Cov\* \| FLOOR | 0.055 | −0.060 | yes | 0.964 | no | 0.4 | yes | 0.989 | no |
| **ADD3 \| Cov\* \| SHRINK** | −0.447 | 0.131 | yes | 0.847 | yes | 2.9 | yes | 0.961 | yes |
| MOD3 \| Cov\* \| SHRINK | −0.447 | 0.131 | yes | 0.955 | no | 1.3 | yes | 0.971 | no |
| ADD3 \| Cov\*_mid \| FLOOR | 0.124 | 0.106 | yes | 0.778 | yes | 2.4 | yes | 0.937 | yes |
| MOD3 \| Cov\*_mid \| FLOOR | 0.124 | 0.106 | yes | 0.983 | no | 0.4 | yes | 0.991 | no |
| ADD3 \| Cov\*_mid \| SHRINK | −0.545 | 0.021 | no | 0.810 | yes | 2.3 | yes | 0.952 | no |
| MOD3 \| Cov\*_mid \| SHRINK | −0.545 | 0.021 | no | 0.937 | yes | 1.2 | yes | 0.967 | no |

![Rank correlation $\rho_w$(A, P) of each of the eight candidate combined scores with Presence over all brands, with bootstrap intervals; vertical line: the K2 limit; open marker: a candidate that fails a constraint. Source: release calibration output.](../../reports/figs/aias3/fig_01_calibration.pdf){#fig:cal width=94%}

Two features of the output are reported as written. First, the output records no bootstrap interval for a stepped-up reliability of $\rho_w(A, P)$ for any candidate (8 of 8), with all 10,000 draws listed as non-finite. This is by construction: the scorer applies the Spearman--Brown step-up only to the half-split correlation and sets the stepped-up value of $\rho_w(A, P)$, which is not a split-half correlation, to not-a-number in every draw. Nothing failed, the field feeds no verdict, and the intervals of $\rho_w(A, P)$ itself and of the half-split reliability are complete. Second, the output's `composite.best` field names ADD3 | Cov\*_mid | FLOOR with $\rho_w(A, P)$ = 0.778, the smallest of the eight, which is a different candidate from the one selected because the pre-registration defines that field for the case in which no candidate passes, and the scorer fills it in either case. The selected candidate is the one named by `composite.selected`; nothing in the selection depends on `composite.best`.

## 4.5 Three scores on the same brands

On U3 (47 brands in 5 categories, a share of 0.420 of all brands), Coverage regressed on Presence and Consistency together gave $R^2$ = 0.006 and an adjusted $R^2$ of −0.044, so $R_{adj}$ = 0.000 (one-sided permutation p = 0.893; bootstrap interval 0.000 to 0.431): H3_Cov_Joint is CONFIRMED. The result is consistent with separability, but the intervals extend past the lower band of 0.30 (for the pairwise rows, −0.298 to 0.345 with Presence and −0.412 to 0.280 with Consistency). The pre-registered precision note (synthetic, 4,000 replications per cell) gives, at n = 47 with these bands, a CONFIRMED verdict with probability 0.945 when there is no true overlap, 0.670 when the true $R^2$ is 0.09 and 0.205 when it is 0.25 (FALSIFIED 0.283): a CONFIRMED verdict at this n rules out large overlap better than modest overlap. Pairwise, Presence and Coverage correlated at 0.039 and Consistency and Coverage at −0.060 (the latter equal to Paper A's H2, because U3 is Paper A's H2 set); Presence and Consistency correlated at 0.144 (descriptive). With the apostrophe read (S-Q), U3 holds 48 brands, $R_{adj}$ = 0.000 (one-sided permutation p = 0.948) and the verdict is CONFIRMED; Presence and Coverage correlate at 0.048 and Consistency and Coverage at −0.016, both CONFIRMED. For reference, AIAS 2.0 kept Consistency separate from Presence on the older panel (ρ = 0.189, n = 54).

Table: The release's dissociation tests on U3 (release dissociation output; primary coding and S-Q). Permutation p two-sided for the pairwise rows, one-sided on $R^2$ for the joint test; intervals: bootstrap within category, percentile.

| Test | Statistic | $n$ | Value | $p_{perm}$ | 95% interval | Verdict | S-Q value | S-Q verdict |
|:-------------|:-------------------|---:|-----:|-----:|:-----------|:-----|-----:|:-----|
| H3_Cov_Joint (primary) | Cov\* on P and C\* together, $R_{adj}$ | 47 | 0.000 | 0.893 | 0.000 to 0.431 | CONFIRMED | 0.000 | CONFIRMED |
| H3_Cov_P_U3 | Cov\* with P, $\rho_w$ | 47 | 0.039 | 0.814 | −0.298 to 0.345 | CONFIRMED | 0.048 | CONFIRMED |
| H3_Cov_C_U3 | Cov\* with C\*, $\rho_w$ | 47 | −0.060 | 0.719 | −0.412 to 0.280 | CONFIRMED | −0.016 | CONFIRMED |
| D_PC_U3 (descriptive) | P with C\*, $\rho_w$ | 47 | 0.144 | 0.373 | −0.159 to 0.412 | none | 0.162 | none |

![The release's tests on the brands rated on all three scores (U3): $R_{adj}$ of Cov\* on Presence and Consistency together and the three pairwise $\rho_w$, with bootstrap intervals, primary coding and S-Q; shaded: separate at or below the lower band. Source: release dissociation output.](../../reports/figs/aias3/fig_02_dissociation.pdf){#fig:dis width=94%}

Every floor requires naming, so U3 leans to well-named brands: it holds 1 of 37 brands in the lowest Presence tercile, 13 of 37 in the middle one and 33 of 38 in the highest. The correlations with Presence are therefore computed on a restricted range. By category, the medians on U3 (Presence, Consistency, Coverage) are headphones 70.4, 97.1, 23.3 (n = 10); skincare 79.0, 94.7, 15.2 (n = 7); cosmetics 76.5, 91.9, 26.2 (n = 11); automotive 66.0, 97.0, 19.0 (n = 8); spirits 53.1, 89.6, 21.9 (n = 11) (D4). No rated brand exceeds 50 on Cov\*: the highest is 50.0. The sensitivities of the joint test are in Table 4; Denon is not rated on Consistency or Coverage, so SA leaves U3 and every release statistic unchanged; 3 of the 6 COI-flagged units are in U3, so S-COI removes 3 brands from it. Leaving one category out (SC), $R_{adj}$ stays at 0.000 and every verdict holds; $\rho_w$ ranges from −0.073 to 0.117 for Presence with Coverage, −0.221 to −0.002 for Consistency with Coverage and −0.008 to 0.215 for Presence with Consistency. The sensitivities change no verdict (rule W9) but are reported as computed: with Cov\* rated only from 28 mentions (SF), U3 falls to 25 brands in 3 categories, below the floor of the pre-registration's section 2, and H3_Cov_Joint is UNDETERMINED there, as are the two pairwise rows (3 label changes, all under that floor and all to UNDETERMINED); under S-Q the same floor leaves 30 brands and the joint test CONFIRMED.

Table: Sensitivities of H3_Cov_Joint (release dissociation output; they never change a verdict).

| Sensitivity | $n$ | Categories | $R_{adj}$ | $p_{perm}$ | Verdict |
|:------------------|---:|---:|-----:|-----:|:-----|
| SA, without Denon (not rated; U3 unchanged) | 47 | 5 | 0.000 | 0.893 | CONFIRMED |
| S-COI, without the six COI-flagged units (3 in U3) | 44 | 5 | 0.000 | 0.885 | CONFIRMED |
| SB, uncentred ranks (pairwise rows) | 47 | 5 | 0.000 | 0.897 | CONFIRMED |
| SD, Cov\* from the continuity panel C3 | 50 | 5 | 0.000 | 0.959 | CONFIRMED |
| SE, Cov\*_mid in place of Cov\* | 47 | 5 | 0.000 | 0.533 | CONFIRMED |
| SF, Cov\* floor 6 | 56 | 5 | 0.000 | 0.764 | CONFIRMED |
| SF, Cov\* floor 28 | 25 | 3 | n/a | n/a | UNDETERMINED |
| SC, leave one category out (range) | | | 0.000 to 0.000 | | CONFIRMED |

The class of the release's wording rules rests on G2 (H3_Cov_Joint, CONFIRMED) and G3, the Preview's Coverage status, which is DISTINCT at the data lock; the class is A. Read as issued (primary coding; results file at 5445c5dde4), the Preview's S-tests of Coverage are: with Presence $\rho_w$ = 0.055 (CONFIRMED, n = 51); with Consistency $\rho_w$ = −0.060 (CONFIRMED, n = 47); its I-test on the earlier members of the included set (P, C), $R_{adj}$ = 0.000 (one-sided permutation p = 0.897, n = 47), CONFIRMED; H_PC_N3 is CONFIRMED; and Coverage's component status, G3, is DISTINCT. These verdicts belong to the Preview. With G2 CONFIRMED they give wording class A (Section 3.5).

## 4.6 Coding sensitivity: the typographic apostrophe (S-Q)

Paper A codes its answers with the $t_4$ coder, which matched two registry names that contain an apostrophe only in their straight form. S-Q re-codes Paper A's answers with the typographic single quotes read as an apostrophe, re-scores v1.12, v1.19 and the release with their locked scorers, and reports each value beside the primary one; it never replaces a primary verdict. Before writing anything, the wrapper reproduced the published v1.12 and v1.19 files with the locked code (coded cells exact; numbers within the tolerance of Entry 1). Reading the typographic apostrophe in two brand names (a pre-specified sensitivity analysis) changes no Coverage verdict and no verdict of this release. Under that reading 41 brand-answer cells of the Coverage collection change, all from not named to named (Paula's Choice 30; L'Oréal Paris 11; models gemini-4-argon, gpt-6-astra), out of 398 answers that contain a typographic quote. Paper A's gate is PASS and PASS (primary and S-Q), and every v1.12 and v1.19 label is the same (Table 5). The run also reports what §10.2 asks for: the other apostrophe-like characters (U+02BC, U+2032, U+FF07, U+201B) occur 0 times and are not mapped; and H7's comparator, AIAS 2.0's published Presence, is kept as published, because no S-Q table of $t_3$ is locked. The 26 November read-only count quoted in §10.2 gave 40 answers under a different text rule; the run changed 41 cells, each a distinct answer (DEVIATIONS Entry 4 sets out the difference); no verdict depends on the count.

*Correction (3 December 2026).* As first published, this section also said that Ranking's position extractor (v1.14), checked read-only on the 30 answers it covers, holds 0 of them in its rank table, so the miss cannot reach the Ranking values H5 reads. That is wrong. The check compared the answers' call identifiers with the rank table's, which carry a `t4::` prefix, so it could match none. Keyed correctly, all 30 answers are in the rank table and none of them lists the brand: v1.14's extractor shares the miss, and under the corrected coding the Ranking value that H5 reads ($R^*$ with search off) changes for four brands, and one more brand, L'Oréal Paris, gets a value. The S-Q value of H5 in Table 5 keeps $R^*$ as published; with $R^*$ also corrected, H5 reads \mbox{−0.081} (n = 48), and its label stays CONFIRMED. This is a sensitivity reading computed on 3 December 2026 with the locked scorers (DEVIATIONS Entry 7); no verdict changes.

Table: S-Q beside the primary coding for Coverage Papers A and B (S-Q run record; v1.19 values from its primary and S-Q verdict files). For H4 the value is the half-to-half $\rho_w$ before the step-up; Table 1 prints the stepped-up reliability.

| Study | Test | Statistic | Primary | S-Q | Value primary | Value S-Q |
|:---|:----------------|:-----------|:-----|:-----|-----:|-----:|
| v1.12 | paper\_A\_verdict |  | PASS | PASS |  |  |
| v1.12 | H1\_Sep\_Presence | $\rho_w$ | CONFIRMED | CONFIRMED | 0.055 | 0.130 |
| v1.12 | H2\_Sep\_Consistency | $\rho_w$ | CONFIRMED | CONFIRMED | −0.060 | −0.016 |
| v1.12 | H3\_Sep\_NamingRate | $\rho_w$ | CONFIRMED | CONFIRMED | 0.046 | 0.136 |
| v1.12 | H4\_Reliability | $\rho_w$ (half to half, before step-up) | CONFIRMED | CONFIRMED | 0.477 | 0.480 |
| v1.12 | H5\_Sep\_Ranking | $\rho_w$ | CONFIRMED | CONFIRMED | −0.063 | −0.047 |
| v1.12 | H6\_Sep\_Sentiment |  | INACTIVE | INACTIVE |  |  |
| v1.12 | H7\_Sep\_Presence\_Legacy | $\rho_w$ | CONFIRMED | CONFIRMED | −0.020 | 0.031 |
| v1.12 | H8\_Panel\_Replication | $\rho_w$ | CONFIRMED | CONFIRMED | 0.853 | 0.830 |
| v1.12 | MC\_Situation |  | passed | passed |  |  |
| v1.19 | H32\_CueType | cue types beyond range | CONFIRMED | CONFIRMED | 1 | 1 |
| v1.19 | H32\_SetSampling | median split-half | MARGINAL | MARGINAL | 0.459 | 0.429 |
| v1.19 | H34\_Defunct\_Occupancy | answers naming a defunct brand | UNDETERMINED | UNDETERMINED | 0 | 0 |
| v1.19 | H34\_Floor\_BeyondPresence | δ after Presence | FALSIFIED | FALSIFIED | 0.062 | 0.086 |
| v1.19 | H34\_Floor\_Signature | Cliff's δ | FALSIFIED | FALSIFIED | −0.062 | −0.062 |
| v1.19 | H35\_IL\_Coverage | eligible brands | UNDETERMINED | UNDETERMINED | 26 | 26 |
| v1.19 | H35\_IL\_CueType |  | UNDETERMINED | UNDETERMINED |  |  |
| v1.19 | H35\_IL\_Robust\_cell |  | UNDETERMINED | UNDETERMINED |  |  |
| v1.19 | H36\_Profile\_Replication | mean $\rho_w$ | FALSIFIED | FALSIFIED | −0.022 | −0.015 |
| v1.19 | H36\_Typology\_cell |  | NO TYPOLOGY | NO TYPOLOGY |  |  |

## 4.7 Coverage over time

When this paper was first published, Coverage had been measured in one week of answers. It has since been asked again twice, with the questions of Paper A. After three weeks its order held at $\rho_w$ = 0.580 (n = 51, 95% interval 0.28 to 0.76; v1.26, CONFIRMED). After five weeks, on the two models that could be compared, it was 0.521 (n = 30; v1.29, MARGINAL). Both are far below the retests of Presence. AIAS 2.0 tested its two scores over five months (Presence ρ = 0.956, n = 112; Consistency ρ = 0.648, n = 52; first printed 0.954 and 0.647).

## 4.8 Predictive validity

The programme's first predictive test, on past data, read Presence and Consistency against later change in search interest: the Presence hypothesis was FALSIFIED and the Consistency hypothesis UNDETERMINED (v0.43, Stage 1). The Coverage amendment to the prospective stage was deposited on 2026-11-27. Coverage's predictive test, against the later change in US search interest, is registered in the programme's prospective predictive-validity study (v0.43, amendment deposited 2026-11-27); its result is due no earlier than 12 March 2027 and is not part of this release. The amendment was registered before Coverage was withdrawn. No sales outcome is registered.

## 4.9 Later registered tests of Coverage's brand order

A score that ranks brands has to rank them in much the same way when the question is reworded or when other situations of the same category are asked about. The release plan required neither test. Its closest check, on halves of the same situations, was marginal. Two studies ran it afterwards, each registered before its answers existed (Figure 5).

**Wording (v1.26, 5 December 2026).** The 70 situations of Paper A were asked again in three wordings, in 2,700 calls. Asking for the "best" brands kept the order (0.608, n = 51; CONFIRMED). "Name five brands" did not (0.128, n = 36, 95% interval −0.28 to 0.55; FALSIFIED). Answers to the five-brand question named fewer brands, 2.95 against 4.26 per answer, and fewer brands reached the rating floor. The study verdict is FALSIFIED.

**Situations (v1.29, 19 December 2026).** A second set of 14 situations per category was written by a language model under the rules of the first set. No person reviewed it, and it stands in for a set by human authors that the programme had promised. Across the 42 brands rated on both sets, the two orders agreed at 0.021 (95% interval −0.32 to 0.38; FALSIFIED). The plan expected a falsified label in 17% to 23% of collections in a simple model, and in 45% to 57% in a simulation built from Paper A's answers, even if both sets came from the same pool of situations. One such result is therefore weak evidence that the pool changed. It is enough to show that the order on one set of 14 situations does not carry to another.

**Presence (v1.29).** On the second set, Coverage and Presence correlated at 0.494 (n = 45; MARGINAL), and at 0.561 with the typographic apostrophe read, above the 0.50 line. The near-zero value of Paper A (0.055) holds for the first set of situations only.

![Agreement between the brand order of Coverage in Paper A and in later versions of the same measurement, with 95% bootstrap intervals. Dashed line: the registered bar of 0.50.](../../reports/figs/aias_3_0_r3/chart_coverage_order.pdf){#fig:order width=100%}

Taken together, a brand's Coverage repeats when the same questions are asked again and can change when they are not. The programme withdrew it as a score on 22 December 2026. In its place it publishes, for each category, a table of which situations bring up which brands, with no score and no order.

# 5. The AIAS 3.0 construct

The six claims are printed in their registered wording, because that wording was fixed before the results. The state of each on 23 December 2026 follows it.

*Claim 1. Three components, reported as a profile.* On the newest models, AI Availability is measured on three separable components — Presence, Consistency and Coverage — reported side by side, from one week of answers. (Wording class A.) *State: can't stand.* Two scores are published, Presence and Consistency.

*Claim 2. Coverage is breadth across buying situations, read against size.* Cov\* measures how widely a brand's naming spreads over a category's situations against situation-blind naming with the same number of mentions; it is rated only where there are enough mentions to rate. *State: stands as a definition.*

*Claim 3. Coverage is separable from Presence and Consistency.* Governed by the Paper A gate (PASS) and the release's dissociation test (H3_Cov_Joint CONFIRMED, $R_{adj}$ = 0.000, interval to 0.431, 47 brands), on one week of answers; the evidence is consistent with separability and rules out large overlap better than modest overlap. *State: can't stand in general.* It held on the first set of situations. On the second, Coverage moved with Presence.

*Claim 4. Reliability.* Across halves of the situations Paper A's split gave 0.646; across all splits, Paper B's median gave 0.459 (MARGINAL). Coverage has been measured in one week of answers (November 2026). Whether a brand's Coverage holds over time has not been tested: the three-week repeat wave carries no Coverage block, and no Coverage retest is part of this release. *State: can't stand.* The order did not survive a five-brand wording or a second set of situations.

*Claim 5. No typology and no phantom signature found.* Paper B (Section 4.3); one of its two phantom-brand tests could not be run, because no automotive answer named a defunct brand. *State: stands.*

*Claim 6. Combined score.* One combined score (ADD3 | Cov\* | SHRINK) passed the calibration's constraints on one week of answers; it is reported as a candidate and is not adopted until a wave that re-measures Coverage confirms it. AIAS 3.0 publishes the three scores side by side; the candidate is not a published score. *State: can't stand.* The candidate contains Coverage.

# 6. Discussion

The idea behind Coverage remains sound: two brands named equally often can differ in whether that naming spreads across buying situations. The answers do change with the situation. What failed is the step from there to a score that ranks brands.

The first text warned of the weak point. Reliability across samples of situations was marginal (median split-half 0.459), and the calibration's candidate passed partly by construction. It still released the score. The lesson for the programme is about order: a component should face a change of wording and a second sample of questions before it is published, because separability from existing scores says nothing about whether its own ranking is stable. A noisy score is also easy to find separate, since noise correlates with nothing.

For practice, the situations themselves are the useful output. A brand can see in which situations it is named and in which it is absent. It should not compare its Coverage with a competitor's.

For the two scores that remain, the change of models is the harder test. Presence keeps its order. Consistency has to be read for the models and the date behind it.

# 7. Limitations

1. **Situations.** One set of situations per category, drafted by one procedure and by a model that is also a panel model; reliability across samples of situations was marginal (median split-half 0.459 over 64 splits; H32_SetSampling MARGINAL).
2. **Scope.** Coverage is measured on registry brands only, in US English, search off, on one panel of three models; Presence and Consistency come from the $t_4$ answers and Coverage from Paper A's own collection in the same week.
3. **Rated subsets and attenuation.** Every Coverage floor requires naming, so the brands rated on all three scores lean to well-named brands (Section 4.5). Correlations with Cov\* are attenuated by its marginal reliability across samples of situations (median split-half 0.459; H32_SetSampling MARGINAL), and C\* sits near its ceiling on U3 (21 of 47 brands at 95 or above, 6 at 100), which restricts its range; both make low correlations easier to obtain, so a low value is weaker evidence of separation than its size suggests.
4. **Public inputs.** Only the joint statistic and the calibration table are new; the governing record of pairwise separability stays Paper A's blind gate.
5. **Floor dependence.** With Cov\* rated only at the upper sensitivity floor, too few brands remain for the joint test (UNDETERMINED); sensitivities never change a verdict, but the result rests on Paper A's floor.
6. **Calibration.** The candidate is selected by split-half reliability on one wave, a criterion that favours candidates in which Coverage weighs less (Section 4.4); in the output, the stepped-up interval of $\rho_w(A, P)$ is empty by construction and `composite.best` names the least Presence-like candidate; neither feeds a verdict.
7. **Class at the data lock.** The class was first computed at the release runs, before the AIAS 6.0 Preview's Coverage tests existed (G3 not issued); it was recomputed by the same rule at the data lock (aias-3-0-data-locked) with G3 DISTINCT, giving class A. Both are on record in the values file; nothing else was redone.
8. **Time and behaviour.** Coverage has been measured in one week of answers (November 2026). Later retests are in Sections 4.7 and 4.9. Coverage's predictive test, against the later change in US search interest, is registered in the programme's prospective predictive-validity study (v0.43, amendment deposited 2026-11-27); its result is due no earlier than 12 March 2027 and is not part of this release. No sales outcome is registered.
9. **Coding.** Reading the typographic apostrophe in two brand names (a pre-specified sensitivity analysis) changes no Coverage verdict and no verdict of this release. Under that reading 41 brand-answer cells of the Coverage collection change, all from not named to named (Paula's Choice 30; L'Oréal Paris 11; models gemini-4-argon, gpt-6-astra), out of 398 answers that contain a typographic quote. S-Q covers U+2018 and U+2019 only.
10. **Inference.** Verdicts rest on effect-size bands instead of p-values, with no multiplicity correction; the bands of $R_{adj}$ are the Preview's, calibrated on synthetic data only. Separability is not validity, and the release inherits every limitation of v1.12, v1.19, v0.42 and the Preview.
11. **Release standard.** No test of wording or of a second set of situations was required before release (Section 4.9).
12. **Name matching.** Brands are found by a script that looks for listed names, and no person checked a sample. In these answers it missed "Bacardí" written with an accent. With it counted, the brand's Presence is 40.7 (published: 38.3) and it would be rated on Consistency, at 94.0.

# 8. Future research

A set of situations written by people with category knowledge, with buyer weights, would test the idea better than the set used in v1.29. Any new breadth measure would need its own registration, with wording and situation tests first. No other part has passed its gate: Sentiment could not be separated from Presence (v1.21), and Grounding's gate stayed marginal after a second wave (v1.22).

# Declarations {-}

## Conflict of interest {-}

This release selects no brands and makes no new collection; it reads the records of Coverage Papers A and B, whose conflict-of-interest declaration is reproduced here from Paper A (Methodology v1.12, revision of November 2026). The correction of December 3, 2026 below adds two supply relationships that Papers A and B also left out.

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. Samsung does not market brands in skincare, cosmetics, passenger cars or premium spirits. In audiophile headphones, Samsung's subsidiary Harman International owns brands in the category; v0.19 substituted Denon for AKG before its pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. This study performs no new brand selection: it uses the registries fixed in v0.19–v0.23, and each keeps its source-phase handling. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells) and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Source: HARMAN press release, Business Wire, September 23, 2025. Every gate statistic is also reported without Denon (sensitivity S10). Cheil Worldwide, a Samsung affiliate, or its agency Iris has done advertising, public-relations or search-marketing work for five registry brands: Chevrolet (for GM Korea, 2017), BMW (UK consumer public relations, 2018), Bentley (experiential agency of record in the Americas from 2021), Jack Daniel's (UK digital agency from 2022, since replaced) and Eucerin (search marketing for Beiersdorf from 2024) (conflict-of-interest screen of v0.62, DEVIATIONS Entry 0, Part F). These five brands stay in every analysis as locked. Correction (December 3, 2026): as first published on December 3, 2026, this declaration left out two automotive supply relationships that the same screen found beyond the v0.22 record. They are handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' \$16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Tesla and Hyundai stay in every analysis, and S-COI, the check without tie units, removes only Denon and the five agency-tie brands, following the handling decided for that screen on November 12, 2026 (v0.62 DEVIATIONS Entry 0, Part G). The five ties to Cheil Worldwide and Iris named above are agency relationships, not ownership. Agency accounts change and are not fully public, so this screen is not exhaustive. The declaration as first published also gave a shareholding percentage for Cheil Worldwide that the program's record takes from Wikipedia alone (v0.62 DEVIATIONS Entry 0, Part F); the figure is removed. No statistic or verdict of this release changes. The situation questions name no brand; headphone situations stay inside audiophile listening, because consumer, sport and true-wireless uses are where Samsung-owned brands compete. Brands outside the registries named in answers, which may include Samsung-owned brands, are not scored and their mentions are not counted. Acquisition, coding and scoring are automated against the locked registries, and the pre-registration was locked and deposited before any v1.12 call. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

In this release Denon and the five brands above stay in every analysis; the dissociation and calibration are also reported without Denon (SA) and without all six (S-COI), with the same verdicts. Denon is not rated on Consistency or Coverage, so SA leaves U3 and every release statistic unchanged; 3 of the 6 COI-flagged units are in U3, so S-COI removes 3 brands from it.

Correction (December 24, 2026): Samsung SDI is an associate of Samsung Electronics, so "subsidiaries" is wrong for it; Harman International and Samsung Display are subsidiaries. The group also sells headphones, so it competes in that category. I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research. Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Claude models are measured in this study, and Claude was used to prepare the paper.

## Financial interests {-}

Apart from the employment declared above, the author held no shares, paid position or patent in any entity whose interests the results could affect when this revision was posted. Since December 16, 2026, his website, thirdsystem.ai, has offered paid brand diagnostics based on the AIAS measure, to be provided by a company, Third System, that he is setting up. It had no clients when this revision was posted. Third System is independent of the School of Visual Arts.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. The release analyses scores computed from responses of large language models queried under their public interfaces.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. For the revision of January 1, 2027, Claude Opus 5.6 drafted the text and drew Figure 5. The author takes responsibility for the publication.

## Data and code availability {-}

\sloppy

Release pre-registration, outputs, data lock and deviations record: OSF, osf.io/ec6wh (DOI 10.17605/OSF.IO/EC6WH), AIAS 3.0 folder. Coverage Paper A: OSF `ec6wh`, `methodology/v1_12/`; Paper B: OSF `ec6wh`, `methodology/v1_19/`. Code: github.com/thirdsystem-aias/aias, tag \mbox{aias-3-0-prereg-r1}.

\fussy

## Earlier notice of revision (r2, 3 December 2026) {-}

This is revision r2 of the paper first published on 3 December 2026 (r1). No data, statistic, verdict, wording class or headline changes. The changes are:

1. *Conflict of interest.* The declaration is conformed to the programme's record (v1.26 pre-registration, section 10; v0.62 DEVIATIONS Entry 0, Parts F and G), with a dated correction: it adds the two automotive supply relationships that the v0.62 screen found beyond the v0.22 record (Tesla and Hyundai), states that the agency ties are not ownership and that the screen is not exhaustive, and removes a shareholding percentage that the record takes from Wikipedia alone. S-COI and its results are unchanged.
2. *Section 4.7.* AIAS 2.0's five-month retest values (0.954 and 0.647, as AIAS 2.0 published them before its erratum of 30 November 2026) are kept and printed beside the corrected values of that erratum (0.956 and 0.648).
3. *Table 1.* The panel replication is marked as a secondary test outside the gate, as Paper A's pre-registration lists it.
4. *Limitation 3.* Coverage's reliability is described by Paper B's result (marginal; median split-half 0.459), as the release's wording rules require for every sentence on Cov\*'s reliability; r1 called it moderate.
5. *Claim 5.* The claim now reads "found" and states that one of Paper B's two phantom-brand tests could not be run.
6. *Abstract.* One sentence adds that the named combined score is the most reliable of the 3 of 8 candidates that passed.
7. *References.* Entries added for the AIAS 6.0 Preview, the five omnibus phase papers, the v0.42 and AIAS 2.0 errata, the v0.62 screen and the HARMAN release; Methodology v1.8, listed in r1 but not cited, is now cited in Section 1.
8. *Figure 3.* The value label 0.937 now sits left of its interval, clear of the reference lines, and the K2 and AIAS 2.0 labels sit above the first row; the plotted values are unchanged.
9. *Section 4.6.* A dated correction replaces the r1 statement that the apostrophe miss cannot reach the Ranking values H5 reads: v1.14's extractor shares the miss, and with its values corrected H5 reads \mbox{−0.081} (n = 48), still CONFIRMED.
10. *Layout and record.* Two lines that ran past the right margin (Section 3.5 and Data and code availability) now break inside the margin; the title page's spacing is fixed; the PDF carries its author; Section 3.5 and the paper status name DEVIATIONS Entries 6 and 7, which record this revision, and the paper status names the dated corrections as the one exception to its rule that every statistic comes from a locked file or the release's outputs.

# References {-}

González Castro, P. U. (2026). *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval*. SSRN 6659000.

González Castro, P. U. (2026). *Tri-System Brand Growth: The AI Mediation Layer*. MSI Working Paper, Report No. 26-132. Marketing Science Institute.

González Castro, P. U. (2026). *The AIAS™ Presence Measurement Protocol: Methodological Notes on Construct Validity and the Four-Regime Taxonomy* (v1.2). SSRN 6761698. (The four regimes in the title have since been retired. Nothing here rests on them.)

González Castro, P. U. (2026). *The AIAS Presence Measurement Protocol: Phase A Pivot-Validation Specification (v1.3)*. SSRN 6797679.

González Castro, P. U. (2026). *The AIAS Presence Measurement Protocol v1.4: Recognition × Recall Decomposition and Multi-Component AI Availability*. SSRN 6799479.

González Castro, P. U. (2026). *The AIAS™ Presence Measurement Protocol: Multi-Statistic C2 Specification and Two-Channel Recall Decomposition* (v1.5). SSRN 6810758.

González Castro, P. U. (2026). *Substrate Pre-Screening, Independent Moderator Pathway, and Phantom Brand Persistence Phase B Extension* (AIAS Methodology v1.6). SSRN 6816340.

González Castro, P. U. (2026). *Consistency without Independence: A Pre-Registered Test of Coefficient-of-Variation as the Consistency Component of AIAS™* (v1.7). SSRN 6878818.

González Castro, P. U. (2026). *A Mean-Independent Consistency Instrument for Cross-Model AI Presence: Redesigning CPC on a Quasi-Binomial Dispersion Basis* (AIAS Methodology v1.8). SSRN 6963359.

González Castro, P. U. (2026). *One Score or Two? Calibrating a Presence and Consistency Composite for AI Brand Availability: A Pre-Registered Calibration with Blind Five-Month Confirmation (AIAS™ Methodology v1.9)*. Third System, <https://thirdsystem.ai/studies/v1-9/>; OSF, <https://osf.io/ec6wh/files/osfstorage/6af1fd459966c813ee53ba87>.

González Castro, P. U. (2026). *Coverage of Buying Situations in AI Answers about Brands: Instrument, Cross-Category Baseline and Separability Gate for a Third Component of AI Availability* (AIAS™ Methodology v1.12). Third System, <https://thirdsystem.ai/studies/v1-12/>; OSF `ec6wh/methodology/v1_12`.

González Castro, P. U. (2026). *Situation Sampling, Phantom Brands, Identity Load and Brand Profiles in AI Coverage Answers* (AIAS™ Methodology v1.19). Third System, <https://thirdsystem.ai/studies/v1-19/>; OSF `ec6wh/methodology/v1_19`.

González Castro, P. U. (2026). Coverage question wording and retest (AIAS™ Methodology v1.26). Third System, <https://thirdsystem.ai/studies/v1-26/>; OSF `ec6wh/methodology/v1_26`.

González Castro, P. U. (2026). Coverage on a second set of buying situations (AIAS™ Methodology v1.29). Third System, <https://thirdsystem.ai/studies/v1-29/>; OSF `ec6wh/methodology/v1_29`.

González Castro, P. U. (2026). Sentiment, redesigned measure (v1.21), and Grounding, second wave (v1.22). Third System; OSF `ec6wh/methodology`.

González Castro, P. U. (2026). *Precedence Without Separation* (AIAS Methodology v1.14 and v1.16). Third System; OSF `ec6wh/methodology/v1_14_16`.

González Castro, P. U. (2026). *Cross-Generation Stability of AI Brand Presence and Consistency* (v0.42). Third System; OSF `ec6wh/v42`.

González Castro, P. U. (2026). *AI Availability Scores and Later Change in Brand Search Interest* (v0.43). Third System; OSF `ec6wh/v43`.

González Castro, P. U. (2026). *AI Availability as a Third Measurable Layer of Brand Availability: Five-Substrate Empirical Anchoring of the AIAS™ Presence Measurement Protocol --- Synthesis under Locked v1.6 Methodology* (AIAS 1.0). SSRN 6817841.

González Castro, P. U. (2026). *Presence and Consistency: A Two-Component Measurement of AI Availability. The AIAS™ 2.0 Synthesis*. SSRN 7717659.

González Castro, P. U. (2026). *AIAS™ 6.0 Preview (provisional): Are the Six Parts of AI Availability Separate Readings of a Brand?* Third System, <https://thirdsystem.ai/studies/aias-6-0-preview/>; OSF `ec6wh`, folder `aias_6_0_preview` (data lock `aias-6-0-preview-data-locked`).

HARMAN (2025). *HARMAN Completes Sound United Acquisition to Expand Premium Audio Leadership*. Press release, Business Wire, September 23, 2025.

Programme records cited by version (OSF `ec6wh`; github.com/thirdsystem-aias/aias): the omnibus registries and phase papers of v0.19 (audiophile headphones, SSRN 6809182), v0.20 (skincare, SSRN 6811441), v0.21 (cosmetics, SSRN 6815378), v0.22 (automotive, SSRN 6829118) and v0.23 (premium spirits, SSRN 6834298); the v0.42 erratum of 25 November 2026 (OSF `v42/ERRATUM_2026-11-25.md`); the AIAS 2.0 erratum of 30 November 2026 (OSF `aias_2_0/ERRATUM_2026-11-30.md`); the conflict-of-interest screen of v0.62 (tag `v0.62-prereg-r1`, DEVIATIONS Entry 0, Parts F and G).

Romaniuk, J., & Sharp, B. (2016). *How Brands Grow: Part 2*. Oxford University Press.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.
