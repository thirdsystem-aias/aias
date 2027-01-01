---
title: "AIAS™ 6.0 Preview (provisional): Are the Six Parts of AI Availability Separate Readings of a Brand?"
subtitle: "A Pre-Registered Structure Test of the Parts Measured So Far on the Newest Models"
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
  \setstretch{1.36}
  \setlength{\parskip}{8pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \providecommand{\xmpquote}[1]{#1}
  \widowpenalty=10000
  \clubpenalty=10000
  \renewcommand{\topfraction}{0.9}
  \renewcommand{\bottomfraction}{0.8}
  \makeatletter\def\fps@figure{H}\makeatother
  \usepackage{booktabs}
  \usepackage{array}
  \usepackage{longtable}
  \usepackage{graphicx}
  \renewcommand{\textfraction}{0.07}
  \renewcommand{\floatpagefraction}{0.8}
  \makeatletter\setlength{\@fptop}{0pt}\setlength{\@fpsep}{14pt}\makeatother
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{AIAS™ 6.0 Preview (provisional)}}\\[8pt]

{\large Are the Six Parts of AI Availability Separate Readings of a Brand?\\ A Pre-Registered Structure Test of the Parts Measured So Far on the Newest Models}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[8pt]

December 2026 · revised 3 December (r2) 2026 and 1 January 2027 (r3)\\[12pt]

Pre-registration: \texttt{aias-6-0-preview-prereg-r1} (commit \texttt{598990b8a5}; deposited on OSF before any $t_4$-based component score existed)\\
Data lock: \texttt{aias-6-0-preview-data-locked}\\
Data: OSF \texttt{ec6wh}, \texttt{aias\_6\_0\_preview}; code: github.com/thirdsystem-aias/aias\\[10pt]


\end{center}
\vspace{0.2cm}
{\small\raggedright
\textbf{Notice of revision (1 January 2027; r3).} One of the three parts that this Preview calls separate, Coverage, was withdrawn as a score on 22 December 2026, after two later registered tests of its brand order failed. The sentence that three parts are separate readings of a brand can no longer be relied on. What stands is narrower: on the newest models, Presence and Consistency showed no link.

\vspace{0.5em}
\textbf{What changed.} Table A lists the corrected statements beside the ones first printed, and Table B the state of each claim. Section 3.11 is new. The state of Ranking, Sentiment and Grounding is brought up to date.

\vspace{0.5em}
\textbf{What did not change.} No input and no computed value changed. The registered verdicts, the class (A$_k$) and the fixed headline are kept as they were returned, as a record. Versions r1 and r2 stay available.\par}
\end{titlepage}

# Abstract {-}

This provisional synthesis asked whether the parts of AI Availability measured by December 2026 are separate readings of a brand. Its plan was locked before any score on the newest models existed. It reads each part's locked score for 112 brand units in five categories, on the newest flagship model of each of three providers, and includes a part only if the part passed its own gate. Three parts entered. Presence is how often AI names a brand, Consistency is how evenly the models name it, and Coverage is across how many buying situations it is named. Every registered test met its bar, and the registered headline reads: "On the newest models, the three provisional parts measured so far are separate readings of a brand; Ranking and Grounding are under review; Sentiment is pending."

That headline can no longer be relied on. Later registered tests showed that the brand order of Coverage changes with the wording of the question and with the situations asked about, and Coverage was withdrawn as a score on 22 December 2026. Without it two parts remain. Under the plan's own rule, fewer than three parts give no verdict on structure (post hoc).

One result stands on its own. On the newest models Presence and Consistency showed no link (rank correlation −0.007, 90% interval −0.20 to 0.19, 70 brands). Ranking is now reported as part of Presence, Sentiment could not be separated from Presence, and Grounding stays outside the score after a second marginal gate. No combined score is published.

**Keywords:** AI availability; brand measurement; large language models; construct structure; discriminant validity; pre-registration

\clearpage

# 1. Introduction

AI Availability is the discoverability and representation of a brand in the outputs of large language models (LLMs). It has been proposed as a third layer of brand availability (González Castro, 2026a), beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010; Sharp & Romaniuk, 2021) and within the Tri-System framework (González Castro, 2026l). The AIAS™ programme builds the score one part at a time, each pre-registered and locked before it is used, on the Presence measurement protocol (González Castro, 2026b, 2026c, 2026d, 2026e). Presence is whether and how often models name a brand (Methodology v1.6: González Castro, 2026f), measured in five categories in AIAS 1.0 (González Castro, 2026j). Consistency is how evenly the models of a panel name it. The first Consistency instrument failed its separability test because it moved with how often a brand is named (v1.7: González Castro, 2026g). Its replacement measures the dispersion statistic $\varphi$ (v1.8: González Castro, 2026h), scaled to $C^*$ without a composite (v1.9: González Castro, 2026i). The AIAS 2.0 synthesis reported Presence and Consistency side by side and found their link under the registered bar on the retiring six-model panel (0.189, bar 0.30; González Castro, 2026k).

Four further parts were in their first tests when the plan was locked. Table A gives their state on 23 December 2026. Ranking is where a brand sits in an answer's list (Methodology v1.10, whose statistic did not clear separability from Presence, and its redesign v1.14). Sentiment is how answers describe a brand (v1.11, AI-judged), Coverage across how many buying situations a brand is named (v1.12) and Grounding what search-on answers rest on (v1.13). A last pre-registered Ranking redesign (v1.16) also returned MARGINAL against Presence on November 12, 2026. Under a consequence clause fixed before it was run, the published score reports Ranking inside Presence instead of as its own score (the v1.14 and v1.16 closing paper, *Precedence Without Separation*, <https://thirdsystem.ai/studies/v1-14-16/>). The Preview, locked the day before, reads Ranking exactly as its plan defines it: v1.14's modal position with v1.14's gate. Each Paper A tests its part against Presence and Consistency. None can test the parts against one another on the same brands, models and week, because no archived panel carries all six: the retiring panel never answered buying-situation questions and never searched.

This Preview does that test, provisionally. It comes before any Paper B and before the validated releases, and it says so in every result. Its name is the locked plan's: after the lock, the validated releases were renamed AIAS 3.0 to 5.0, and AIAS 5.0 is the final one (DEVIATIONS Entry 5). It asks whether the parts that passed their own gates are separate readings of a brand on the newest models (the structure question), and whether AIAS 2.0's Presence--Consistency separability holds off the retiring panel. It also asks which brands carry a full profile, and whether any equal-weight composite would pass the constraints v1.9 set (descriptive only). Its unfavourable outcomes are pre-specified with the same prominence as its favourable ones, including a class in which drafting pauses and the author decides the direction.

\Needspace{2.4in}

**Table A. Statements corrected in revision r3, with the first printed version beside each**

```{=latex}
\begingroup\small\setstretch{1.0}
\begin{longtable}{@{}>{\raggedright\arraybackslash}p{1.35in}>{\raggedright\arraybackslash}p{2.0in}>{\raggedright\arraybackslash}p{2.8in}@{}}
\toprule
\textbf{Subject} & \textbf{First printed} & \textbf{Corrected} \\
\midrule
\endhead
The headline & ``The three provisional parts measured so far are separate readings of a brand'' & Kept as the registered wording. It can no longer be relied on, because Coverage was withdrawn \\ \addlinespace[3pt]
H\_Structure & CONFIRMED (three parts) & CONFIRMED as registered. Without Coverage two parts remain, and the plan's rule (fewer than three) gives UNDETERMINED (post hoc) \\ \addlinespace[3pt]
Presence and Coverage & +0.055, CONFIRMED & Holds for the first set of situations. On a second set 0.494 (45 brands), MARGINAL, and 0.561 with the apostrophe read (v1.29) \\ \addlinespace[3pt]
Coverage & Provisional; added to the published score by AIAS 3.0 & Published on 3 December, withdrawn on 22 December. Five-brand wording 0.128, second situations 0.021, both FALSIFIED (v1.26, v1.29) \\ \addlinespace[3pt]
Average of the parts & Would pass the three constraints & The average contains Coverage, so the check has no use \\ \addlinespace[3pt]
Ranking & Under review & Reported as part of Presence (v1.14, v1.16) \\ \addlinespace[3pt]
Sentiment & Pending & The last redesign still moved with Presence (0.382, 72 brands; MARGINAL). By the rule locked for it, not separable (v1.21) \\ \addlinespace[3pt]
Grounding & Under review & Marginal again after a second wave (0.322 with Presence, 44 brands; v1.22). Outside the score \\ \addlinespace[3pt]
Coverage and Grounding & −0.304, between the bands & −0.276 with the missed names counted (34 brands), with a 90\% interval of −0.61 to 0.08 \\ \addlinespace[3pt]
Consistency across models & ``Partly continues the published series'' & The test was on the ratio φ (0.306, 73 brands). On the score: 0.452, 50 brands, descriptive. Do not compare levels \\ \addlinespace[3pt]
Declarations & No general statement on the employer's group, or on its stake in an AI company; no financial-interests statement & Added in dated text under the original statement \\
\bottomrule
\end{longtable}
\addtocounter{table}{-1}
\endgroup
```

\Needspace{2.4in}

**Table B. The claims of this Preview after revision r3**

```{=latex}
\begingroup\small\setstretch{1.0}
\begin{longtable}{@{}>{\raggedright\arraybackslash}p{0.25in}>{\raggedright\arraybackslash}p{1.9in}>{\raggedright\arraybackslash}p{1.2in}>{\raggedright\arraybackslash}p{2.7in}@{}}
\toprule
\textbf{} & \textbf{Claim} & \textbf{State} & \textbf{Why} \\
\midrule
\endhead
1 & Three parts are separate readings of a brand & Can't stand & One of the three was withdrawn \\ \addlinespace[3pt]
2 & Presence and Consistency stay apart on the newest models & Stands, narrower & −0.007 on 70 brands, one wave, three models. It says that no link was found. In eight other industries: 0.019, 85 brands (v0.44) \\ \addlinespace[3pt]
3 & Coverage is distinct from both & Can't stand in general & It depends on which situations are asked about \\ \addlinespace[3pt]
4 & An average of the parts would pass the checks & Can't stand & It contains Coverage \\ \addlinespace[3pt]
5 & Full profiles lean to well-named brands & Stands & Every rating floor needs mentions \\ \addlinespace[3pt]
6 & Presence keeps its order from the older models & Stands & 0.823 on the score, 112 units; 0.827 on the naming rate (v0.42) \\
\bottomrule
\end{longtable}
\addtocounter{table}{-1}
\endgroup
```


# 2. Method

The method is the locked pre-registration (Section 2.8); section numbers in parentheses refer to it. The Preview collects nothing and makes no model call: it reads each part's locked score and computes statistics locally.

## 2.1 Units, panel, wave and condition

The units are the 112 brand units of the five omnibus registries (v0.19 audiophile headphones, 16; v0.20 skincare, v0.21 cosmetics, v0.22 automotive and v0.23 premium spirits, 24 each), unchanged since the first wave. A brand named in two registries is two units (§2). The panel, N3, is the newest generally available flagship of each of three providers: Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon. The wave is $t_4$, the fourth omnibus wave (v0.42); Coverage comes from v1.12's own collection on the same three models in the same week, and the two are treated as one wave ("the $t_4$ week"). Presence, Consistency, Ranking, Sentiment and Coverage are read from search-off answers; Grounding is defined on search-on answers. Every score is oriented so that higher means more of the reading; signs are reported and separability verdicts use $\lvert\rho\rvert$.

## 2.2 The six parts and where they are read

The Preview computes no part's score; it reads each unit-level score, its rated flag and its gate verdict from the part's locked output, checks the file's hash against the part's own record, and never imputes a unit a part leaves unrated (§3).

Table: The six parts as the Preview reads them (§3; provisional).

| Part | Score | Read from |
|:------------|:--------------------------------------------------------|:--------------------------|
| Presence | $P = 100\,(C_P/3 + 2\hat\pi)/3$ on N3, search off | v0.42 brand and coded tables; recomputed with v1.14's locked function as a parity check |
| Consistency | $C^* = 100\,(1 - \varphi/9)$ on N3, rated with at least six mentions | as Presence |
| Ranking | $R^*$, v1.14's modal position (higher = nearer the top), rated at six rankable mentions | v1.14 Stage 1 (and Stage 2 when it exists) |
| Sentiment | $S$, v1.11's AI-judged score applied to the $t_4$ answers, only if that application is separately pre-registered, locked and scored | the $t_4$ Sentiment study's output |
| Coverage | Cov\*, v1.12's breadth across 14 buying situations against a situation-blind null | v1.12's unit table and verdicts |
| Grounding | $G^* = 100 \times$ own-domain share of grounded search-on answers, rated at six | v1.13's verdict file |

## 2.3 Reading each part's gate and the included set

Each part enters in the state its own gate gives it (§4.1). Ranking: v1.14's final gate after its retest (Stage 2) if it exists; otherwise its Stage 1 interim verdict, read as SEPARABLE → PASS, retest pending; MARGINAL → MARGINAL; FAIL → FAIL; UNDETERMINED → UNDETERMINED. Sentiment: FAIL if any of v1.11's primary hypotheses H1--H5 is FALSIFIED, else UNDETERMINED if any is UNDETERMINED, else PASS (AI-judged, human-label check pending) if all are CONFIRMED (a pending H5 does not block), else MARGINAL. Without a locked and scored Sentiment score on the $t_4$ answers the part is not on the Preview's panel and is reported beside the profile from the legacy panel. Coverage and Grounding: their Paper A gate as last issued.

Table: What the Preview does with each gate state (§4.2; provisional).

| Gate state | In the profile | Label | Structure tests |
|:---------------------|:------------------|:------------------------------------|:--------------------------------------|
| PASS | shown | provisional | included |
| PASS, retest pending | shown | provisional; retest pending | included |
| PASS, AI-judged | shown | provisional; AI-judged, human-label check pending | included |
| MARGINAL | a band below it | under review: the marginal leg named | computed and printed as descriptive; not counted in any verdict |
| FAIL | not shown | none (a sentence: negative result) | excluded |
| UNDETERMINED | not shown | not determined, with the cause | excluded |
| NOT RUN | not shown | pending | completed in a dated addendum when the score exists, before the paper lock |

The included set $K$ is Presence and Consistency plus every part in a PASS row; $k = \lvert K\rvert \le 6$. If v0.42's drop rule removes any N3 model in the search-off condition, no structure test is run (§4.3). A gate that changes before the paper lock (v1.14's final gate, a v1.13 re-issue, Sentiment Paper B, a first score of a part not run) produces a dated addendum by the same rules (§4.4). Where a rule needs an order it is the programme order: Presence, Consistency, Ranking, Sentiment, Coverage, Grounding (§4.5).

## 2.4 Structure tests

**Pairwise separability (S-tests, §6.2).** Every pair of $K$ is tested with the within-category rank correlation $\rho_w$ on the units rated on both. Where a part's Paper A has already tested exactly the same statistic on the same units, its verdict is carried and the Preview's recomputation must equal it within $10^{-9}$; every other pair is the Preview's own primary test. The Presence--Consistency pair is named H\_PC\_N3. Verdicts use the programme's bands: $\lvert\rho_w\rvert \le 0.30$ CONFIRMED, $\ge 0.50$ FALSIFIED, MARGINAL between, UNDETERMINED below the floor.

**Incremental separability (I-tests, §6.3).** For each part $X$ of $K$ after Presence, on the units rated on $X$ and on every earlier member of $K$, the centred within-category ranks of $X$ are regressed on those of the earlier members. $R^2_{\text{adj}} = 1 - (1 - R^2)(n - c)/(n - c - j)$ with $c$ categories and $j$ predecessors, and $R_{\text{adj}} = \sqrt{\max(0, R^2_{\text{adj}})}$ is read with the same bands. A one-sided permutation $p$ is reported. The pairwise tests catch a single overlap; the incremental test catches a combination of earlier parts.

**Component status (§6.4).** A part is NOT DISTINCT if an S-test with an earlier member of $K$ or its I-test is FALSIFIED (a falsified pair marks only its later member). It is DISTINCT if all of them are CONFIRMED, UNDETERMINED if neither and at least one is UNDETERMINED, and PARTLY DISTINCT otherwise. Presence is the anchor.

**H\_Structure (§6.5, the headline test).** With $d$ the number of members of $K$ that are DISTINCT or PARTLY DISTINCT (Presence counted DISTINCT) and $u$ the number UNDETERMINED, H\_Structure is UNDETERMINED if the panel is incomplete, $k < 3$ or $k - u < 3$. It is CONFIRMED if every member after Presence is DISTINCT, FALSIFIED if $d \le 2$ and $u = 0$, and PARTIAL otherwise. The headline wording of each outcome was fixed before any $t_4$ score existed (§6.6): class A (CONFIRMED, $k = 6$), A$_k$ (CONFIRMED, $k < 6$), B (PARTIAL), C (FALSIFIED: drafting pauses and the author decides the direction) and U (UNDETERMINED).

## 2.5 Conventions

$\rho_w$ is the pooled within-category Spearman correlation with ranks centred on each category's mean rank, computed with v1.10's locked function. A category enters a statistic only with at least five units; a statistic is UNDETERMINED with fewer than 30 units pooled or fewer than three categories. Permutation $p$ values use 10,000 within-category draws (two-sided for S-tests, one-sided for I-tests); 90% bootstrap intervals (units resampled within category, 2,000 draws) are reported and never enter a verdict. There is no multiplicity correction: verdicts rest on fixed effect-size bands (§13).

## 2.6 No composite; the descriptive composite check and the bridge

Following AIAS 2.0, the parts are reported side by side and no 0--100 composite is computed (§7). As a descriptive check only, the mean of each brand's rated parts in $K$ is tested against v1.9's constraints: separation (H\_Structure and H\_PC\_N3 not FALSIFIED), added information ($\lvert\rho_w(A_K, P)\rvert \le 0.95$) and no windfall for barely named brands (5-point margin). Nothing is adopted. The AIAS 2.0 legacy profile ($t_3$, six-model panel) is printed beside the N3 profile, never pooled with it; only rank statistics bridge the two, because $C^*$ on three models is scaled differently (§7.3).

## 2.7 Descriptives and sensitivity analyses

Descriptives (§10) are the score distributions per part (D1), the full matrix of $\rho_w$ on pairwise-complete sets and on the complete-profile set (D2), and the eigenvalues and effective number of dimensions of that matrix with a parallel analysis (D3). Next come the per-unit profile table (D4) and the bridge (D5). The others are the retests where $t_5$ allows (D6), the search-on profile (D7), the composite check (D8) and the coverage tables (D9). Sensitivities never change a verdict. They are SA without the COI-flagged unit (Declarations), SB uncentred ranks, SC leave one category out and SD every S-test on the complete-profile set. SE is without Sentiment, SF Ranking by v1.10's mean normalised position, SG Sentiment from the legacy panel and SH the search-on variants.

## 2.8 Pre-registration, order of operations and deviations

The analysis plan, its scorer and tests were locked at tag `aias-6-0-preview-prereg-r1` (November 11, 2026), and the plan was deposited on OSF, before any $t_4$-based component score existed; the scorer and its tests are in the programme's GitHub repository at that tag. The scorer checks at run time that every $t_4$-based score file (v0.42's brand table, v1.14's Stage 1 output, v1.12's unit table and v1.13's verdict file) was committed after that tag (MQ\_Blind) and labels the Preview's own tests on a late input exploratory. The scorer runs once, after the data lock, and refuses without the lock record. The deviations record (`osf/aias_6_0_preview/anchor/DEVIATIONS.md`) holds Entry 0 and the clarifications C1–C6, all written before the lock, and nine entries after it (Entries 1–9).

# 3. Results

## 3.1 Inputs and checks

Every unit table carried the same 112 unit keys one to one (MQ\_Join). Presence and Consistency recomputed from v0.42's files with v1.14's locked function equalled v1.14's values on all 93 units it lists (MQ\_Parity). Every hash record that chains the components' files agreed, and the lock record (tag, anchor and every locked file) was verified (MQ\_Lock). Every $t_4$-based score file (v0.42's brand table, v1.14's Stage 1 output, v1.12's unit table and v1.13's verdict file) was committed after the pre-registration tag (MQ\_Blind); the raw $t_4$ answers and v0.42's coded tables, from which those files are computed, were committed before it.
All three N3 models passed v0.42's drop rule in the search-off condition (MQ\_Panel).

*Note, dated December 3, 2026 (outside the locked plan).* Every Presence and Consistency input is v0.42's coding as locked (tag `v0.42-scoring-locked`), and the Ranking, Coverage and Grounding scores were also computed before the correction that follows. The v0.42 erratum of November 25, 2026 found that the coder did not recognise Paula's Choice and L'Oréal Paris when a model wrote the name with a typographic apostrophe, so 46 brand-answer cells were coded "not named". The Preview reads the coding as its lock defines it; AIAS 3.0 (Section 4.6) reports the corrected coding beside the primary one for Coverage, and Section 3.10 below gives this Preview's tests under the corrected coding. No verdict changes.

## 3.2 The state of each part

Presence is the published AIAS component and Consistency its second (AIAS 2.0). Ranking, Sentiment, Coverage and Grounding are provisional: the profile shows each with the state of its first test; none has completed its validation. The table below gives each part's gate as its own study issued it and the state the Preview reads from it.

*Note, dated December 3, 2026.* AIAS 3.0, released the same day as this Preview, adds Coverage to the published score; its data lock followed this Preview's, and it cites this Preview's Coverage tests (its governing verdict G3). The labels here are those of this Preview's data lock.

*Note, dated December 23, 2026.* AIAS 3.0 no longer adds Coverage to the published score: it was withdrawn on December 22, 2026. The table below keeps the states read at the data lock. Section 3.11 gives the states today.

Table: Gate states read at the data lock (§4.1--4.2; provisional). Included set $K$: Presence, Consistency and Coverage.

| Part | Its own gate | State read | Label | In profile |
|:---------------|:-------------------------|:---------------|:------------------------|:------------|
| Presence | AIAS 1.0 (published) | always included | published AIAS component | yes |
| Consistency | AIAS 2.0 | always included | AIAS 2.0 component | yes |
| Ranking | v1.14 final gate MARGINAL | MARGINAL | under review | under review |
| Sentiment | no output | NOT RUN | pending | no |
| Coverage | v1.12 gate PASS | PASS | provisional | yes |
| Grounding | v1.13 gate MARGINAL | MARGINAL | under review | under review |

Ranking is MARGINAL: v1.14's final gate after its retest was MARGINAL (separation from Presence: H1\_Sep\_Presence, $\rho_w$ = 0.369; separation from search-on Presence: H4\_Sep\_Presence\_S1, $\rho_w$ = 0.496). Under §4.2 Ranking is labelled under review and is not in $K$. Its correlations with the members of $K$ are printed as descriptive rows (§3.6) and count in no verdict, and it is excluded from the composite check.
No Sentiment score on the $t_4$ answers was locked and scored by the data lock, so Sentiment is NOT RUN: it is not on the Preview's panel and enters no structure test. The plan's fallback, v1.11's score on the legacy panel reported beside the profile (sensitivity SG), is pending: v1.11 issued no verdict file, because its judge stage halted under its own pre-registered rule. This departs from §3.4 and W2 of the plan (DEVIATIONS Entry 1): no legacy-panel reading can be printed. A Sentiment score locked before the paper lock would have entered by dated addendum (§4.4). After it, Sentiment goes to its validated release. (The paper lock is this paper's publication on December 3, 2026; no separate tag marks it.)
*Exploratory note, dated November 25, 2026 (outside the locked plan): two later Sentiment studies stay outside this Preview's inputs and results. They are v1.20 (a re-scoring of v1.11's judge replies) and v1.21 (a redesigned measure, locked on November 24, 2026, before any $t_5$ answer existed).* *Added December 3, 2026: v1.20 has since been published. Sentiment as v1.20 measured it failed its Paper A separability gate against Presence (H2\_Sep\_Presence FALSIFIED; $\rho_w$ = 0.501 at $t_3$), so it is reported on its own and not carried into a release.*
Coverage passed its Paper A gate and is in the profile as provisional.
Grounding's Paper A gate was MARGINAL (separation from Presence: H1\_Sep\_Presence, $\rho_w$ = 0.307 (search on) and 0.395 (search off), $n$ = 42); its H3\_Run\_Reliability leg was UNDETERMINED; it is under review (§3.6) and enters no verdict.
Presence is labelled “continues the published series” (v0.42's bridge test on $\hat\pi$); Consistency is labelled “partly continues the published series”. That label rests on φ, the ratio behind the score (0.306, 73 brands). It does not describe the score itself.

## 3.3 Presence and Consistency on the newest models (H\_PC\_N3)

Over 70 units rated on both, $\rho_w(P, C^*)$ was −0.007 (90% interval −0.201 to 0.195): H\_PC\_N3 is CONFIRMED. Presence and Consistency stay separable on the newest models, in the registered wording. In plainer terms, no link was found, and links up to about 0.2 in either direction are compatible with the data.

## 3.4 Pairwise and incremental separability

The two tables below give every S-test and every I-test of $K$, and Figure 1 the pairwise correlations against the bands.

Table: Pairwise separability (S-tests) among the members of $K$ (provisional): $\rho_w$, 90% bootstrap interval, units, categories, two-sided permutation $p$, verdict and its source (a Paper A's carried verdict or the Preview's own test).

| Pair | $\rho_w$ | 90% interval | $n$ | Cat. | $p$ | Verdict | Source |
|:--------------------------|------:|--------------:|----:|----:|------:|:---------|:--------------------------|
| Presence × Consistency | −0.007 | −0.201, +0.195 | 70 | 5 | 0.9563 | CONFIRMED | Preview |
| Presence × Coverage | +0.055 | −0.221, +0.305 | 51 | 5 | 0.7272 | CONFIRMED | v1.12 H1\_Sep\_Presence |
| Consistency × Coverage | −0.060 | −0.343, +0.230 | 47 | 5 | 0.7159 | CONFIRMED | v1.12 H2\_Sep\_Consistency |

Table: Incremental separability (I-tests): each part against all earlier members of $K$ together (provisional).

| Part | Earlier members | $n$ | $R^2$ | $R_{\text{adj}}$ | $p$ | Verdict |
|:---------------|:------------------------|----:|-----:|-----:|------:|:---------|
| Consistency | Presence | 70 | 0.000 | 0.000 | 0.9563 | CONFIRMED |
| Coverage | Presence and Consistency | 47 | 0.006 | 0.000 | 0.8968 | CONFIRMED |

![Within-category rank correlation of every pair of included parts, with the separability bands; parts under review in the lower band, as points without an interval (provisional). ](../../reports/figs/aias6/chart_01_pairwise.pdf){#fig:pairs width=100%}

## 3.5 Component status and H\_Structure

Status of the members of $K$ (§6.4): Presence DISTINCT; Consistency DISTINCT; Coverage DISTINCT.
Every member of $K$ after Presence is DISTINCT: H\_Structure is CONFIRMED ($k$ = 3, $d$ = 3).

**Headline (wording fixed in §6.6, class A$_k$).** On the newest models, the three provisional parts measured so far are separate readings of a brand; Ranking and Grounding are under review; Sentiment is pending. The fixed wording says “provisional parts”. Presence and Consistency are published; Coverage is the provisional one. Since December 22, 2026 this headline can no longer be relied on (Section 3.11).

Table: Component status (§6.4; provisional).

| Member | Status |
|:---------------|:-----------------|
| Presence | DISTINCT (anchor) |
| Consistency | DISTINCT |
| Coverage | DISTINCT |

## 3.6 Parts under review

Parts in the MARGINAL row are outside $K$ and outside every verdict. Their correlations with the members of $K$ are printed here as descriptive (§4.2, §6.5).

Table: Descriptive correlations of the parts under review with the members of $K$ (provisional; no verdict counts; under the corrected coding of Section 3.10 the Coverage with Grounding row moves into the separate band).

| Pair | $\rho_w$ | $n$ | Cat. | $\lvert\rho_w\rvert$ (no verdict) |
|:---------------------------|------:|----:|----:|:---------------------|
| Presence × Ranking | +0.369 | 71 | 5 | between 0.30 and 0.50 |
| Consistency × Ranking | +0.132 | 70 | 5 | at most 0.30 |
| Ranking × Coverage | −0.063 | 47 | 5 | at most 0.30 |
| Presence × Grounding | +0.395 | 42 | 5 | between 0.30 and 0.50 |
| Consistency × Grounding | +0.049 | 40 | 5 | at most 0.30 |
| Coverage × Grounding | −0.304 | 33 | 5 | between 0.30 and 0.50 |

The Presence × Ranking row is the same statistic as Ranking's own leg H1\_Sep\_Presence in §3.2: the Preview's recomputation equals v1.14's value ($\rho_w$ = 0.369, $n$ = 71).

## 3.7 The composite check (descriptive)

Descriptively, the equal-weight mean $A_K$ of each brand's rated parts in $K$ would pass v1.9's constraints. K1 (separation) passes; K2 (adds information) passes, with $\rho_w(A_K, P)$ = 0.813; K3 (no windfall) passes, with a difference of 2.1 points for barely named brands against 6.7 allowed (the same difference in Presence plus 5 points). On the 47 units of the complete-profile set, $\rho_w(A_K, P)$ = 0.830. Nothing is adopted (§7). The mean contains Coverage, so after its withdrawal the check has no use.

## 3.8 Dimensions, bridge and coverage of the profile (descriptive)

On the 47 units of the complete-profile set, the effective number of dimensions of the included parts' rank correlations was 2.95 of three (D3). The eigenvalues were 1.15, 1.03 and 0.83. The 95th percentiles of the within-category permutation null were 1.46, 1.10 and 0.91, and none of the eigenvalues was above them. No shared factor stood out above chance. Against the AIAS 2.0 legacy profile ($t_3$, six-model panel), the within-category rank correlation of Presence was 0.823 (112 units), with a mean level shift of +4.2 points (90% interval +2.9 to +5.6). For $C^*$ it was 0.452 (50 units), without a level comparison (D5).

47 units carry every part of $K$ (the complete-profile set). Their median Presence was 66.7, against 45.7 over all 112 units: the set leans to well-named brands, which sensitivity SD examines (D9). The per-unit profile is the deposited `profile_aias_6_0_preview.csv` (D4): every part with its rated flag and its label, so a part under review carries that label there. The complete-profile set is listed by category in the appendix. Retests from $t_4$ to $t_5$ (D6): Ranking, v1.14's H3\_Retest\_Reliability as issued ($\rho$ = 0.848, $n$ = 67, CONFIRMED); Presence, Consistency and Grounding, none ($t_5$ values not supplied, §11.3); Coverage and Sentiment, none by design. The rank correlations among the search-on variants (D7) and the full matrix on the complete-profile set (D2) are in the appendix.

![Number of included parts rated per unit, by category (provisional). ](../../reports/figs/aias6/chart_02_profile_coverage.pdf){#fig:cov width=74%}

## 3.9 Sensitivity analyses

No sensitivity analysis changed H\_Structure or H\_PC\_N3.

Table: H\_Structure and H\_PC\_N3 under the sensitivity analyses (provisional; reported beside the verdicts; the primary verdicts stand).

| Sensitivity | H\_Structure | H\_PC\_N3 | Note |
|:-------------------------------------------|:---------------------|:---------------------|:-------------------------------------|
| SA: without the COI-flagged unit | CONFIRMED | CONFIRMED |  |
| SB: uncentred ranks | CONFIRMED | CONFIRMED |  |
| SC: leave one category out | CONFIRMED in all five | CONFIRMED in all five |  |
| SD: S-tests on the complete-profile set | -- | CONFIRMED | S-tests only (next table) |
| SE: without Sentiment | -- | -- | not applicable: Sentiment is not in K |
| SF: Ranking by v1.10's MNP | -- | -- | not applicable: Ranking is not in K |
| SG: Sentiment, legacy panel | -- | -- | pending: v1.11 issued no verdict file |
| SH: search-on variants | CONFIRMED | CONFIRMED |  |

Table: Sensitivity SD: every S-test on the complete-profile set, beside the primary test (provisional; descriptive).

| Pair | $\rho_w$ | $n$ | Verdict | $\rho_w$, SD | $n$, SD | Under SD |
|:--------------------------|------:|----:|:---------|------:|-----:|:---------|
| Presence × Consistency | −0.007 | 70 | CONFIRMED | +0.144 | 47 | CONFIRMED |
| Presence × Coverage | +0.055 | 51 | CONFIRMED | +0.039 | 47 | CONFIRMED |
| Consistency × Coverage | −0.060 | 47 | CONFIRMED | −0.060 | 47 | CONFIRMED |

## 3.10 The corrected apostrophe coding (sensitivity, dated December 3, 2026)

This section is outside the locked plan and exploratory under its rule W5 (DEVIATIONS Entry 9). After publication, the Preview's structure tests were run again with the locked scorer's own function, seeds and permutation counts, and with the parts' states as published, on inputs coded with the typographic apostrophe read: Presence, Consistency and Ranking from the $t_4$ answers as the v0.42 erratum corrects them, Coverage from v1.12's pre-specified S-Q table, and Grounding with Paula's Choice rated (its corrected count reaches the floor). No verdict, component status, H\_Structure outcome or wording class changes, and the complete-profile set gains one unit (48 against 47, L'Oréal Paris). One descriptive row crosses a band: Coverage with Grounding moves into the separate band.

Table: The Preview's tests as locked and under the corrected apostrophe coding (provisional; exploratory sensitivity, computed December 3, 2026; the primary verdicts stand). Within-category $\rho_w$ or $R_{adj}$ with $n$ in parentheses.

| Test | As locked | Corrected coding | Reading |
|:-------------------------------|------------:|------------:|:------------------|
| S-test P × C\* (H\_PC\_N3) | −0.007 (70) | +0.008 (71) | CONFIRMED, same |
| S-test P × Cov\* | +0.055 (51) | +0.130 (51) | CONFIRMED, same |
| S-test C\* × Cov\* | −0.060 (47) | −0.016 (48) | CONFIRMED, same |
| I-test C\* on P | 0.000 (70) | 0.000 (71) | CONFIRMED, same |
| I-test Cov\* on P and C\* | 0.000 (47) | 0.000 (48) | CONFIRMED, same |
| P × R\* (descriptive) | +0.369 (71) | +0.368 (72) | same band |
| C\* × R\* (descriptive) | +0.132 (70) | +0.099 (71) | same band |
| R\* × Cov\* (descriptive) | −0.063 (47) | −0.081 (48) | same band |
| P × G\* (descriptive) | +0.395 (42) | +0.405 (43) | same band |
| C\* × G\* (descriptive) | +0.049 (40) | +0.085 (41) | same band |
| Cov\* × G\* (descriptive) | −0.304 (33) | −0.276 (34) | into the separate band |

## 3.11 What later tests change (dated December 23, 2026)

This section is outside the locked plan.

**Coverage.** Two registered studies asked for Coverage again. Its order repeated with the same questions three weeks later (0.580, 51 brands) and with a "best" wording (0.608, 51 brands). It did not hold when the answer was fixed at five brands (0.128, 36 brands; v1.26, FALSIFIED), nor on a second set of 14 situations per category (0.021, 42 brands; v1.29, FALSIFIED). On that second set its correlation with Presence was 0.494 (45 brands; MARGINAL), against the 0.055 that this Preview carries from the first set. The programme withdrew Coverage as a score on December 22, 2026.

**The structure test.** The registered result is H\_Structure CONFIRMED with $k$ = 3. If Coverage is taken out, $K$ holds Presence and Consistency alone. The locked rule needs at least three members and gives UNDETERMINED below that (§6.5). This reading is post hoc, and the registered verdict stands beside it. In substance, the question in the title has no answer yet for more than two parts.

**The other parts.** Ranking twice fell short of its bar for separation from Presence and is reported inside it. Sentiment was measured again on the newest answers with a redesigned instrument. It was reliable, and within categories it still moved with Presence (0.382, 72 brands), so by the rule locked for that study it is reported as not separable (v1.21). Grounding was measured on a second wave: brands kept their order (0.760, 38 brands), the link with Presence was 0.322 with search on, and the gate stayed marginal (v1.22).

**Presence and Consistency.** The same absence of a link was found in eight service and retail industries on the same three models (0.019, 85 brands; v0.44, CONFIRMED). This is the one part of the Preview's structure result that later data support.

# 4. Discussion

One separation survives: on the newest models, how often a brand is named and how evenly the models name it showed no link. The first version said more. It called three parts separate, and one of them did not hold as a measure.

The plan could not have caught this. It tested whether the parts differ from one another, and a part whose brand order is mostly noise will differ from everything. A structure test should therefore admit a part only after its own order has survived a change of wording and a second sample of questions. Separability is not validity, and it is not reliability either.

No part beyond Presence and Consistency is in the published score. Presence is the score to rely on. Consistency is a reading of the models asked on a given date.

Three features bound the reading. It is one wave on three models, and the profile mixes two collections and two search conditions within one week. Every rating floor also requires a brand to be named, so the brands that carry a full profile lean to well-named brands (median Presence 66.7 against 45.7). The correlations with Presence are therefore computed on a restricted range; sensitivity SD (§3.9) shows the effect.

# 5. Limitations

One wave carries the structure tests; $t_5$ adds only Ranking's retest, and no other retest was supplied. Three models, one per provider, at provider-default settings: model generation and serving settings are confounded. Five categories, 112 units, US English, registries fixed in May 2026. Every rating floor requires a brand to be named, so the complete-profile set leans to well-named brands and correlations with Presence are computed on a restricted Presence range. Coverage comes from its own collection a few days after the $t_4$ answers on the same models, and Grounding from search-on answers, the others from search-off answers. Sentiment has no score on this panel. Ranking's statistic was chosen after its archived values were seen; $t_4$ and $t_5$ are its first confirmatory data. The incremental test's bands are new and could be calibrated only on synthetic data. Up to fifteen pairs and five incremental tests (here three and two) are read with fixed bands and no multiplicity correction, so CONFIRMED is demanding. The 90% intervals of Presence × Coverage (−0.221 to +0.305) and Consistency × Coverage (−0.343 to +0.230) reach past 0.30, so those CONFIRMED verdicts rest on the point estimates at $n$ = 51 and 47. Separability is not validity: no part is tested against behaviour here, and brand size was not measured. The later wave ($t_5$) has since repeated Presence (0.968 over three weeks; v0.45), and Coverage failed two later tests (Section 3.11). The Preview inherits every source's limitations and cannot repair a component. Its inputs were coded before the v0.42 erratum of November 25, 2026 on the typographic apostrophe; Section 3.10 gives the corrected-coding reading (dated note).

# 6. Future Research

The plan foresaw validated releases that would each add a part. AIAS 3.0 added Coverage on December 3, 2026, and the score was withdrawn on December 22. No other part has passed its gate. A structure test with more than two parts would need a new part that passes tests of wording, question sample and time first. The more urgent study concerns the two scores that remain. It would compare them with buyers' own recall, with distribution and with market share for the same brands.

# Declarations {-}

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This synthesis performs no brand selection and no collection: it reads scores that locked component studies compute on the five omnibus registries fixed in earlier phases, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply to the registries used. *Audiophile headphones (v0.19).* The v0.19 record states: "The panel substitution of AKG → Denon documented in §5 was made out of an abundance of caution given that Samsung's subsidiary Harman International owns AKG; the substitution occurred prior to pre-registration lock." (v0.19 paper, Declaration of interest; v0.19 pre-registration §2.3; v0.19 DEVIATIONS Entry 1.) Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Source: HARMAN, "HARMAN Completes Sound United Acquisition to Expand Premium Audio Leadership", press release, Business Wire, September 23, 2025. In this synthesis Denon remains in the registry and in the primary analysis, as in every component study; every structure statistic is also reported without the Denon unit (sensitivity SA). In this Preview Denon is rated on Presence alone, so it enters no structure test and SA equals the primary analysis. *Automotive (v0.22).* Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands (Harman International: audio systems; Samsung SDI: battery cells; Samsung Display: infotainment). The source phase characterized them as non-competitive, with no brand-level competitive overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). These are supply relationships with no ownership involved; no v0.22 brand is removed. Correction (December 3, 2026): as first published on December 3, 2026, this item left out two automotive supply relationships that the conflict-of-interest screen of v0.62 (DEVIATIONS Entry 0, Part F, November 11, 2026) found beyond the v0.22 record. They are handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' \$16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Tesla and Hyundai stay in every analysis. *Marketing affiliate (v0.62).* Cheil Worldwide is a Samsung affiliate. Cheil or its agency Iris has done advertising, public-relations or search-marketing work for five registry brands (conflict-of-interest screen of v0.62, DEVIATIONS Entry 0, Part F). They are Chevrolet (for GM Korea, 2017), BMW (UK consumer public relations, 2018) and Bentley (experiential agency of record in the Americas from 2021), and also Jack Daniel's (UK digital agency from 2022, since replaced) and Eucerin (search marketing for Beiersdorf from 2024). These five brands stay in every analysis as locked; the pre-registration specifies no sensitivity analysis without them. These are agency relationships, not ownership. Agency accounts change and are not fully public, so the screen is not exhaustive. Correction (December 3, 2026): as first published, this item gave a shareholding percentage for Cheil Worldwide that the program's record takes from Wikipedia alone (v0.62 DEVIATIONS Entry 0, Part F); the figure is removed. No statistic or verdict of this Preview changes. All statistics are computed automatically from locked inputs under the pre-registration. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

Correction (December 24, 2026): Samsung SDI is an associate of Samsung Electronics, so "subsidiaries" is wrong for it; Harman International and Samsung Display are subsidiaries. The group also sells headphones, so it competes in that category. I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research. Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Claude models are measured in this study, and Claude was used to prepare the paper.

## Financial interests {-}

Apart from the employment declared above, the author held no shares, paid position or patent in any entity whose interests the results could affect when this revision was posted. Since December 16, 2026, his website, thirdsystem.ai, has offered paid brand diagnostics based on the AIAS measure, to be provided by a company, Third System, that he is setting up. It had no clients when this revision was posted. Third System is independent of the School of Visual Arts.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. The Preview analyses scores computed from responses of large language models queried under their public interfaces. Any human labelling that validates Sentiment would be governed by its own pre-registration.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. For the revision of January 1, 2027, Claude Opus 5.6 drafted the text. The author takes responsibility for the publication.

## Data and code availability {-}

Materials are deposited at OSF (osf.io/ec6wh), `aias_6_0_preview/`: the locked pre-registration, the synthetic precision note, the lock manifest (which records the SHA-256 of the scorer and its tests), the deviations record, the anchor record and the scorer's outputs (`results_aias_6_0_preview.json`, `gates_aias_6_0_preview.json`, the per-unit profile `profile_aias_6_0_preview.csv` and the input log `inputs_read_aias_6_0_preview.json`). The scorer and its tests are in the programme's GitHub repository (github.com/thirdsystem-aias/aias) at tags `aias-6-0-preview-prereg-r1` and `aias-6-0-preview-data-locked`; the figure sources (`scripts/build_charts_aias6.py`) are on its branch `aias-6.0-preview-build`.

## Earlier notice of revision (r2, 3 December 2026) {-}

This is revision r2 of the Preview first published on December 3, 2026 (r1). No input, statistic, verdict, component status or wording class of the locked analysis changes; DEVIATIONS Entries 8 and 9 record the revision. The changes are:

1. *Conflict of interest.* The declaration is conformed to the programme's record (v1.26 pre-registration, section 10; v0.62 DEVIATIONS Entry 0, Part F), with dated corrections: it adds the two automotive supply relationships that the v0.62 screen found beyond the v0.22 record (Tesla and Hyundai), states that the agency ties are not ownership and that the screen is not exhaustive, and removes a shareholding percentage that the record takes from Wikipedia alone.
2. *Coding note and Section 3.10.* Section 3.1 and the Limitations now say that every input was coded before the v0.42 erratum on the typographic apostrophe. Section 3.10 is new: the Preview's tests under the corrected coding, an exploratory sensitivity in which no verdict, status or class changes and the Coverage with Grounding row moves into the separate band; Table 7's caption points to it.
3. *AIAS 3.0 and the release names.* Dated notes in the Abstract, Section 3.2 and Section 6 say that AIAS 3.0, released the same day, adds Coverage to the published score, that the "provisional parts" of the fixed wording include the published Presence and Consistency, and that the name "6.0 Preview" is the locked plan's while AIAS 5.0 is the final validated release.
4. *Sentiment.* The dated exploratory note in Section 3.2 adds v1.20's published outcome; Section 6 and the Ethics statement no longer presume that a Sentiment Paper B follows; Section 3.2 says that the paper lock is this paper's publication.
5. *Checks and deposits.* Sections 2.8 and 3.1 describe MQ\_Blind as the check of the four $t_4$-based score files, as the scorer runs it; Data and code availability, Section 2.8 and the title page no longer place the scorer and its tests on OSF; Data and code availability names the data-lock tag and says where the figure sources are.
6. *Smaller points.* The Discussion counts three bounding features, not two; Section 3.7 states the no-windfall allowance; references are added for the component, wave and release papers the Preview reads; the title page names the data lock.

# References {-}

González Castro, P. U. (2026a). *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval*. SSRN 6659000.

González Castro, P. U. (2026b). *The AIAS™ Presence Measurement Protocol: Methodological Notes on Construct Validity and the Four-Regime Taxonomy* (v1.2). SSRN 6761698. (The four regimes in the title have since been retired. Nothing here rests on them.)

González Castro, P. U. (2026c). *The AIAS Presence Measurement Protocol: Phase A Pivot-Validation Specification (v1.3)*. SSRN 6797679.

González Castro, P. U. (2026d). *The AIAS Presence Measurement Protocol v1.4: Recognition × Recall Decomposition and Multi-Component AI Availability*. SSRN 6799479.

González Castro, P. U. (2026e). *The AIAS™ Presence Measurement Protocol: Multi-Statistic C2 Specification and Two-Channel Recall Decomposition* (v1.5). SSRN 6810758.

González Castro, P. U. (2026f). *Substrate Pre-Screening, Independent Moderator Pathway, and Phantom Brand Persistence Phase B Extension* (AIAS Methodology v1.6). SSRN 6816340.

González Castro, P. U. (2026g). *Consistency without Independence: A Pre-Registered Test of Coefficient-of-Variation as the Consistency Component of AIAS™* (v1.7). SSRN 6878818.

González Castro, P. U. (2026h). *A Mean-Independent Consistency Instrument for Cross-Model AI Presence: Redesigning CPC on a Quasi-Binomial Dispersion Basis* (AIAS Methodology v1.8). SSRN 6963359.

González Castro, P. U. (2026i). *One Score or Two? Calibrating a Presence and Consistency Composite for AI Brand Availability: A Pre-Registered Calibration with Blind Five-Month Confirmation (AIAS™ Methodology v1.9)*. Third System, <https://thirdsystem.ai/studies/v1-9/> (PDF: <https://thirdsystem.ai/files/papers/v1_9_ssrn_paper.pdf>); OSF, <https://osf.io/ec6wh/files/osfstorage/6af1fd459966c813ee53ba87>.

González Castro, P. U. (2026j). *AI Availability as a Third Measurable Layer of Brand Availability: Five-Substrate Empirical Anchoring of the AIAS™ Presence Measurement Protocol --- Synthesis under Locked v1.6 Methodology* (AIAS 1.0). SSRN 6817841.

González Castro, P. U. (2026k). *Presence and Consistency: A Two-Component Measurement of AI Availability. The AIAS™ 2.0 Synthesis*. OSF `ec6wh/aias_2_0`.

González Castro, P. U. (2026l). *Tri-System Brand Growth: Mental, Physical, and AI Availability in Brand Architecture*. MSI Working Paper, Report No. 26-132. Marketing Science Institute.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.

Sharp, B., & Romaniuk, J. (2021). *How Brands Grow Part 2: Including Emerging Markets, Services, Durables, New and Luxury Brands* (revised ed.). Oxford University Press.

Programme records cited by version (OSF `ec6wh`; github.com/thirdsystem-aias/aias): the pre-registrations of Methodology v1.10 (Ranking, tag `v1.10-prereg-r2`), v1.11 (Sentiment, tag `v1.11-prereg-r1`), v1.12 (Coverage, tag `v1.12-prereg-r1`), v1.13 (Grounding, tag `v1.13-prereg-r1`), v1.14 (Ranking redesign, tag `v1.14-prereg-r2`, re-locked before any $t_4$ answer; clarification C3), v1.16 (Ranking, last redesign, tag `v1.16-prereg-r1`; closing paper with v1.14, *Precedence Without Separation*, <https://thirdsystem.ai/studies/v1-14-16/>), v1.20 (Sentiment, re-scoring of v1.11's judge replies, tag `v1.20-prereg-r1`) and v1.21 (Sentiment, redesigned measure, tag `v1.21-prereg-r1`); the $t_4$ wave, v0.42 (tag `v0.42-prereg-r1`); the omnibus registries of v0.19 (audiophile headphones, SSRN 6809182), v0.20 (skincare, SSRN 6811441), v0.21 (cosmetics, SSRN 6815378), v0.22 (automotive, SSRN 6829118) and v0.23 (premium spirits, SSRN 6834298); the conflict-of-interest screen of v0.62 (tag `v0.62-prereg-r1`, DEVIATIONS Entry 0, Part F).

Component, wave and release papers cited by version (González Castro, 2026; Third System and OSF `ec6wh`): *Coverage of Buying Situations in AI Answers about Brands: Instrument, Cross-Category Baseline and Separability Gate for a Third Component of AI Availability* (Methodology v1.12), <https://thirdsystem.ai/studies/v1-12/>; *Grounding: What Search-On AI Answers about Brands Retrieve* (Methodology v1.13), <https://thirdsystem.ai/studies/v1-13/>; *Precedence Without Separation: Closing the Ranking Component of AI Brand Availability* (Methodology v1.14 and v1.16), <https://thirdsystem.ai/studies/v1-14-16/>; *Sentiment in AI Answers about Brands* (Methodology v1.11, scored under v1.20), <https://thirdsystem.ai/studies/v1-20/>; *Cross-Generation Stability of AI Brand Presence and Consistency* (v0.42, revised with its erratum of November 25, 2026), OSF `ec6wh/v42`; *Three-Week Stability of AI Brand Presence on the Newest Flagship Models* (v0.45, the $t_5$ wave), <https://thirdsystem.ai/studies/v0-45/>; *Presence, Consistency and Coverage: A Three-Component Measurement of AI Availability* (AIAS 3.0, released December 3, 2026), <https://thirdsystem.ai/studies/aias-3-0/>.

Later studies cited in revision r3 (González Castro, 2026; Third System and OSF `ec6wh`): v1.26, Coverage question wording and retest; v1.29, Coverage on a second set of situations; v1.21, redesigned Sentiment; v1.22, Grounding on a second wave; v0.44, eight service and retail industries; v0.45, three-week stability.

HARMAN, "HARMAN Completes Sound United Acquisition to Expand Premium Audio Leadership", press release, Business Wire, September 23, 2025, <https://www.businesswire.com/news/home/20250923135384/en/HARMAN-Completes-Sound-United-Acquisition-to-Expand-Premium-Audio-Leadership>.

\setstretch{1.05}
\setlength{\intextsep}{5pt plus 2pt minus 2pt}
\setlength{\parskip}{4pt}
\clearpage

# Appendix: pre-registered descriptives {-}

Table: Score distributions per part over the 112 units (D1; provisional): rated units, median, interquartile range, range.

| Part | Rated | Median | IQR | Range |
|:---------------|-----:|------:|------------:|-------------:|
| Presence | 112 | 45.7 | 34.6 to 65.4 | 0.0 to 100.0 |
| Consistency | 70 | 94.5 | 88.6 to 97.6 | 53.4 to 100.0 |
| Ranking | 71 | −3.0 | −5.0 to −2.0 | −9.0 to −1.0 |
| Sentiment | 0 | -- | -- | -- |
| Coverage | 51 | 22.4 | 16.5 to 27.3 | 3.5 to 50.0 |
| Grounding | 42 | 6.5 | 0.0 to 19.5 | 0.0 to 60.0 |

Table: Units by the number of included parts on which they are rated (0 to $k$), by category (D9; provisional).

| Category | 0 | 1 | 2 | 3 |
|:--------------|----:|----:|----:|----:|
| Headphones | 0 | 4 | 2 | 10 |
| Skincare | 0 | 11 | 6 | 7 |
| Cosmetics | 0 | 8 | 5 | 11 |
| Automotive | 0 | 10 | 6 | 8 |
| Spirits | 0 | 5 | 8 | 11 |

Table: Rank correlations among the members of $K$ on pairwise-complete sets and on the complete-profile set (D2; provisional; descriptive).

| Pair | $\rho_w$, pairwise-complete | $n$ | $\rho_w$, complete-profile set | $n$ |
|:--------------------------|--------------------:|----:|-----------------------:|----:|
| Presence × Consistency | −0.007 | 70 | +0.144 | 47 |
| Presence × Coverage | +0.055 | 51 | +0.039 | 47 |
| Consistency × Coverage | −0.060 | 47 | −0.060 | 47 |

Table: The search-on profile: rank correlations of $P_{S1}$, $C^*_{S1}$, $R^*_{S1}$ and $G^*$ (D7; provisional; descriptive).

| Pair | $\rho_w$ | 90% interval | $n$ | Cat. |
|:---------|------:|--------------:|----:|----:|
| $P_{S1}$ × $C^*_{S1}$ | +0.161 | −0.052, +0.355 | 66 | 5 |
| $P_{S1}$ × $R^*_{S1}$ | +0.496 | +0.278, +0.655 | 65 | 5 |
| $P_{S1}$ × $G^*$ | +0.307 | +0.013, +0.552 | 42 | 5 |
| $C^*_{S1}$ × $R^*_{S1}$ | +0.271 | +0.051, +0.461 | 65 | 5 |
| $C^*_{S1}$ × $G^*$ | −0.087 | −0.351, +0.210 | 42 | 5 |
| $R^*_{S1}$ × $G^*$ | +0.292 | −0.050, +0.571 | 42 | 5 |

\begingroup\footnotesize
**The complete-profile set by category (D9, §8; provisional).** Headphones (10): Audeze, Audio-Technica, Beyerdynamic, Dan Clark Audio, Focal, HiFiMan, Meze, Sennheiser, Sony, Stax; Skincare (7): CeraVe, Cetaphil, Eucerin, La Roche-Posay, Paula's Choice, SkinCeuticals, The Ordinary; Cosmetics (11): Bobbi Brown, Charlotte Tilbury, Fenty Beauty, Laura Mercier, MAC Cosmetics, Maybelline, NARS, NYX Professional Makeup, Pat McGrath Labs, Rare Beauty, e.l.f. Cosmetics; Automotive (8): BMW, Chevrolet, Ford, Honda, Hyundai, Mercedes-Benz, Toyota, Volkswagen; Spirits (11, v0.23 registry codes): S02, S05, S09, S11, S13, S14, S15, S17, S19, S20, S22.\par
\endgroup
