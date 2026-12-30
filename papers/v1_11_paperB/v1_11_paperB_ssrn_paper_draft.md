---
title: "Do People Agree with an AI Sentiment Judge?"
subtitle: "A Pre-Registered Human-Label Validation of the AIAS™ v1.11 Valence Judge (Sentiment, Paper B)"
date: "December 2026"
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
  \widowpenalty=10000
  \clubpenalty=10000
  \usepackage{booktabs}
  \usepackage{array}
  \usepackage{longtable}
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Do People Agree with an AI Sentiment Judge?}}\\[8pt]

{\large A Pre-Registered Human-Label Validation of the AIAS™ v1.11 Valence Judge\\ (Sentiment, Paper B)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.11-paperB-prereg-r1} (2026-11-11) and amendment \texttt{v1.11-paperB-prereg-r2} (2026-12-02), both deposited on OSF before any label existed\\
Data and code: OSF \texttt{ec6wh}, \texttt{methodology/v1\_11/paperB}\\

\end{center}
\end{titlepage}

# Abstract {-}

The AIAS measurement programme scores the tone of AI answers toward a named brand with an AI judge (Claude Opus 5.5, the v1.11 Sentiment instrument), and labels that score provisional until people confirm it. This pre-registered study asked 17 labellers, 7 branding graduate students and 10 paid online raters, to rate the tone of 518 archived AI answer windows on the judge's own five-point scale, under the judge's own written rules, with every window rated by two people. The pre-registered gate required the human labels to be reliable before the judge could be judged against them (ordinal Krippendorff's $\alpha \ge 0.667$). They were not: agreement between two labellers on the same window was $\alpha = 0.27$ (95% CI 0.17 to 0.34; 442 windows), so the study's verdict is INCONCLUSIVE and v1.11 Sentiment stays provisional. The judge agreed with a single labeller at $\alpha = 0.45$ (0.38 to 0.51), better than labellers agreed with each other (difference +0.17, 95% CI +0.09 to +0.24), and its mean score did not differ from the human mean (bias $-1.0$ points on a 0 to 100 scale, 95% CI $-2.4$ to $+0.5$). The two rater groups differed sharply: students agreed with each other at $\alpha = 0.42$, paid online raters at $\alpha = 0.03$, and the judge agreed with students at $\alpha = 0.60$. Almost every label sat between neutral and strongly favourable (21 of 978 labels were negative), a restricted range that holds $\alpha$ down. An exploratory second part found that labellers' ratings of how much a brand says about its buyer tracked the brand's AI Identity Load (Spearman $\rho = 0.44$, permutation $p = 0.034$, 24 brands). The study does not show that the judge is wrong; it shows that this human benchmark was too unreliable to show that it is right.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; brand sentiment; LLM-as-judge; inter-rater agreement; Krippendorff's alpha; human annotation; crowdsourcing

**JEL codes:** M31, L86, D83, M37, C83

\clearpage

# 1. Introduction

The AIAS programme measures whether, and how, AI assistants make a brand available to the people who ask them for advice (González Castro, SSRN 6659000). Its first components record whether answers name a brand (Presence; methodology v1.2 to v1.6) and how evenly the models of a panel do so (Consistency; v1.7 and v1.8). The framework places these measures in a third layer of brand availability, beside mental and physical availability (MSI Working Paper Report No. 26-132). Neither component records how an answer describes the brand once it names it. Methodology v1.11 adds that: an AI judge reads each mention window, the sentences of an answer that name the target brand, and rates its tone toward the brand on a five-point valence scale from $-2$ (strongly unfavourable) to $+2$ (strongly favourable).

A score produced by an AI judge needs a human reference before it can carry weight. LLM judges agree with people well on some tasks and poorly on others (Zheng et al., 2023), and agreement among people is itself not guaranteed: annotation by paid online workers can agree less with trained coders than an LLM does (Gilardi, Alizadeh and Kubli, 2023). v1.11 therefore marked its Sentiment score as provisional and handed the validation to a separate, pre-registered study: this one. Paper A has since reported the instrument itself (AIAS Methodology v1.11, scored under the successor reply rule v1.20): two judges from different providers agreed, and the score was stable over months, but it failed its separability gate against Presence and was not added to the AIAS score. Whether the judge reads tone the way people do matters either way, for any redesigned Sentiment measure and for any use of the judge's ratings. The design was fixed before any label existed (r1, 2026-11-11; amendment r2, 2026-12-02): people label the same windows the judge rated, with the judge's own instructions and scale, and the judge is compared with them only if the people first agree with each other well enough to serve as a benchmark.

The answer this paper reports is that they did not. The gate failed, so the pre-registered verdict is INCONCLUSIVE and Sentiment stays provisional. The descriptive results that come with that verdict are still informative about the judge, about the two kinds of human labeller, and about what a future validation needs.

# 2. Method

## 2.1 Units

The sample is the 518 mention windows of the v1.11 Paper B draw (`human_sample_v1_11_paperB_r1.csv`, SHA-256 `94d120f4…`): 198 windows from the five omnibus categories at three waves (block F: audiophile headphones, automotive, cosmetics, premium spirits, skincare) and 320 windows from eight earlier category studies (block E: household goods retail, personal finance apps, premium facial skincare, premium kitchen knives, premium olive oil, premium tea, project management software, running shoes). The windows come from eleven answering models; their median length is 33 words. Every window is a judged unit of the frozen v1.11 unit table, so the judge's rating of each exists from the v1.11 run. The 48 long brand-description answers of v1.11's draw were not labelled (v1.11 DEVIATIONS Entry 2).

## 2.2 Labellers

Labellers saw what the judge saw: the target brand, the category, the question the assistant was answering, the text type and the window, verbatim. They never saw the answering model, the wave, any judge output or any AIAS score. The guide gave them the judge's rules and valence scale word for word (14 of 14 lines identical to `judge_prompt_v1_11.md`).

The original design (r1) planned volunteers from the SVA MPS Branding Class of 2027. Too few signed up for full double coding, so amendment r2, locked before any label existed, added paid raters recruited on Prolific (United States residents, fluent in English, approval rate 95% to 100%, at least 100 earlier submissions, desktop or laptop). As run, 8 students and 10 Prolific raters received one packet each (codes R01 to R08 and R09 to R18). Packets followed one seeded rule (seed 111023): 1,036 labels, 57 or 58 windows per packet, every window in two different packets.

Each labeller answered four questions per window: tone (+2 to $-2$, or "Not about this brand"), whether the window holds both praise and criticism, where the judgment comes from (no judgment, the AI's own voice, quoted sources, both), and how sure they were. Tone is the primary variable. An optional second part asked, for each brand met in the packet, whether the labeller knows it and how much buying it says about the buyer.

## 2.3 Hypotheses and decision rules

All statistics are Krippendorff's $\alpha$ (Krippendorff, 2004; 2011; Hayes and Krippendorff, 2007), ordinal metric unless stated, with 95% percentile bootstrap intervals over units (2,000 resamples, seed 111024; all labels of a resampled unit move together). The $\alpha$ code was tested on synthetic data and on Krippendorff's (2011) published worked example (nominal 0.743, ordinal 0.815, interval 0.849, all reproduced) before any label was read. "Not about this brand", and a judge output with `refers_to_brand` false, carry no valence.

- **V0 (gate).** $\alpha_{HH}$, agreement between the two human labels of a window, must reach 0.667, with at least 200 windows carrying two human valences. If not, V1 to V3 are descriptive and the verdict is INCONCLUSIVE.
- **V1 (primary).** $\alpha_{JH}$ on pairs (judge valence, one human valence), and $\Delta = \alpha_{JH} - \alpha_{HH}$ on the same windows. CONFIRMED if $\alpha_{JH} \ge 0.667$ and the lower 95% bound of $\Delta \ge -0.10$; MARGINAL if one holds; FAILED if neither.
- **V2 (bias).** $B$ = mean over windows of the judge's unit score minus the mean human unit score, unit score $u = 25(v + 2)$. No bias if the 95% interval lies within $\pm 5$ points.
- **V3 (secondary).** Nominal $\alpha$ between the judge's `evaluative` flag and the labeller's source answer (any answer but "No judgment"), threshold 0.667.

Only V1 CONFIRMED with V0 passed would remove the provisional label from v1.11 Sentiment.

## 2.4 Exclusions

A labeller is excluded for submitting after the cut-off (end of 2026-12-14, New York time), withdrawing (until 2026-12-28), or straight-lining (the same tone on 95% or more of their windows). One student packet (R04) was submitted 14 hours after the cut-off and is excluded; its 58 windows keep their other label. No labeller withdrew and none straight-lined (the highest share of one tone was 65%). Windows that both labellers marked "Not about this brand" leave V0 to V2 (4 windows). Windows the judge failed to rate leave V1 to V3 (17 windows), and the judge marked 7 further windows as not about the brand.

The analysis therefore uses 978 labels from 17 labellers: 405 from 7 students and 573 from 10 Prolific raters. All departures from the registered plan are listed in `DEVIATIONS_paperB_postlock.md` and summarised in Section 5.

# 3. Results

## 3.1 Registered verdicts

Table 1 gives the four registered statistics. The gate failed: two labellers rating the same window agreed at $\alpha_{HH} = 0.27$, far below 0.667. Under the registered rule Paper B is INCONCLUSIVE, and V1 to V3 are reported descriptively.

| Statistic | Estimate | 95% CI | Windows / pairs | Rule | Verdict |
|---|---|---|---|---|---|
| V0: $\alpha_{HH}$ (human–human) | 0.265 | 0.173 to 0.345 | 442 windows | $\ge 0.667$ | FAIL |
| V1: $\alpha_{JH}$ (judge–human) | 0.448 | 0.384 to 0.507 | 919 pairs | $\ge 0.667$ | not met |
| V1: $\Delta = \alpha_{JH} - \alpha_{HH}$ | +0.168 | +0.092 to +0.243 | 428 windows | lower bound $\ge -0.10$ | met |
| V1 overall | | | | | MARGINAL |
| V2: bias $B$ (points, 0 to 100) | $-0.97$ | $-2.42$ to $+0.48$ | 491 windows | within $\pm 5$ | no bias |
| V3: evaluative flag, nominal $\alpha$ | 0.464 | 0.396 to 0.526 | 941 pairs | $\ge 0.667$ | not met |
| **Paper B** | | | | V0 failed | **INCONCLUSIVE** |

: Registered verdicts (judge J1, Claude Opus 5.5). $\Delta$ uses the 428 windows that enter $\alpha_{HH}$ and carry a judge valence; on those windows $\alpha_{HH} = 0.275$ and $\alpha_{JH} = 0.443$.

The descriptive picture is consistent across the statistics. The judge agreed with a single labeller better than two labellers agreed with each other, by a margin whose whole interval lies above zero. Its average rating matched the human average within about one point on the 0 to 100 scale. Neither the judge nor the labellers reached the 0.667 level that would count as reliable.

![Agreement on the tone of the same window (ordinal Krippendorff's $\alpha$), by who is compared, with 95% bootstrap intervals over windows. The shaded zone is the pre-registered reliability level (0.667 and above).](../../reports/figs/v111B/brief/brief_fig_01_agreement.pdf){#fig:agreement width=100%}

## 3.2 Students and Prolific raters

Amendment r2 asked for agreement within and across the two rater types (Table 2 and Figure 1). The difference is large: students agreed with each other at $\alpha = 0.42$, Prolific raters at $\alpha = 0.03$, no better than chance. The within-type values differ by more than 0.10, which the amendment requires the paper to state as a limitation. The judge agreed with students at $\alpha = 0.60$ and with Prolific raters at $\alpha = 0.34$. Mean valence was almost the same in both groups (students 0.87, Prolific raters 0.89, judge 0.84 on the $-2$ to $+2$ scale): the groups did not differ in level, only in how consistently they placed individual windows.

| Pairs of labels | $\alpha$ (ordinal) | Windows |
|---|---|---|
| Student with student | 0.421 | 68 |
| Prolific with Prolific | 0.026 | 141 |
| Student with Prolific | 0.333 | 233 |
| Judge with students | 0.597 | |
| Judge with Prolific raters | 0.338 | |

: Agreement by rater type (descriptive; amendment r2 §C).

The student-only figures rest on 68 doubly labelled windows and carry wide uncertainty; they are not a substitute for the registered test.

## 3.3 The range of the labels

Labels were concentrated at the favourable end of the scale: of 978 labels, 438 were +1, 278 were 0, 216 were +2, 14 were $-1$, 7 were $-2$ and 25 were "Not about this brand". AI answers about brands are mostly favourable, so the sample contains little negative tone. When almost all values fall in three adjacent categories, expected disagreement is small and $\alpha$ is low even when labellers rarely disagree by much. On the interval metric, which weighs a one-step disagreement lightly, $\alpha_{HH}$ was 0.256 and $\alpha_{JH}$ 0.424, so the result does not depend on the choice of metric. Forty-eight windows (11% of those with two valences) had labels that differed in sign or by two or more steps.

## 3.4 Secondary analyses

**Second judge.** GPT-6.1 Sol rated 234 of the windows. On those windows $\alpha_{HH} = 0.17$, $\alpha_{JH} = 0.40$ (0.31 to 0.49), $\Delta = +0.21$ (+0.10 to +0.33), bias +1.2 points ($-0.9$ to +3.2): the same pattern as the primary judge.

**By block and category.** $\alpha_{HH}$ was 0.17 on the omnibus windows (block F, 170 windows) and 0.28 on the early-category windows (block E, 272 windows); $\alpha_{JH}$ was 0.38 and 0.44. Within categories (31 to 38 doubly labelled windows each, so every value is imprecise), $\alpha_{HH}$ ranged from about 0 (cosmetics) to 0.50 (premium kitchen knives), and $\alpha_{JH}$ exceeded $\alpha_{HH}$ in 11 of 13 categories.

**Other flags.** Agreement on whether a window is about the brand at all was nominal $\alpha = 0.46$ between labellers and the judge; agreement on whether a window mixes praise and criticism was $-0.06$. Fifty-eight labels gave a non-zero tone with "No judgment" as the source, against the judge's rule that non-evaluative text is neutral; they are kept as given.

**Judging rule.** The registered analysis uses the v1.11 run's outcomes under v1.11's reply rule, which left 17 windows without a judge rating. Paper A scored the same stored replies under its successor rule (v1.20), which accepts a reply that holds exactly one complete, valid block; under that rule all 518 windows have a rating. Re-run with the v1.20 outcomes (non-registered), $\alpha_{JH} = 0.447$, $\Delta = +0.169$ (+0.091 to +0.245, 440 windows), bias $-1.07$ points ($-2.49$ to $+0.33$), and every verdict is unchanged.

**Sensitivity.** Without the 3 windows whose text names AKG or JBL (see Declarations), every statistic moves by less than 0.01 and every verdict is unchanged. A non-registered check that includes the late student packet (R04) gives $\alpha_{HH} = 0.29$ and $\alpha_{JH} = 0.46$, again with the same verdicts.

**Labels marked sure.** On the 297 windows where both labellers said they were sure, $\alpha_{HH}$ was 0.33, higher than overall but still well below the gate.

## 3.5 Exploratory: identity in people's eyes and in the AI's

The second part asked labellers, for each brand they knew, how much buying it says about who they are and how much it tells other people about the buyer (1 to 5 each). For the 24 brands that at least three labellers rated and that carry an AI Identity Load from the locked v1.6 pathway (IL-Direct, the cultural-minus-category recall difference used in v0.37; available for skincare, cosmetics and automotive only), the mean human score tracked IL-Direct: Spearman $\rho = 0.44$, permutation $p = 0.034$ (10,000 permutations, seed 111026). Luxury car marques scored high on both measures (Bentley, Rolls-Royce, Jaguar, Cadillac); mass brands scored low on both (Toyota, Honda, Maybelline); Tesla was the clearest exception, high for people and near zero for the AI measure. The analysis was registered as exploratory, has no verdict, rests on few brands, and could not be split by rater type (4 and 5 qualifying brands). It is reported as a lead for future work on Identity Load, not as a validation of it.

## 3.6 Who drove the low agreement (non-registered)

This section was added after the results were known and is descriptive only; it changes no verdict. Each labeller's agreement with the judge, and three markers of attention that do not use the judge or the other labellers, are in Table 3. Every student agreed with the judge at between 0.37 and 0.77. The Prolific raters spread much wider: four agreed as well as the students (0.56 to 0.77), two at 0.31 and 0.37, and four at or below 0.21, two of them below zero (R09, R10). R04 is the excluded late packet, shown for completeness.

| Labeller | Type | $\alpha$ with judge | Pairs | Rule breaks | Most common Q2 answer | Most common Q3 answer |
|---|---|---|---|---|---|---|
| R01 | Student | 0.75 | 50 | 0% | 81% | 74% |
| R02 | Student | 0.37 | 55 | 0% | 93% | 45% |
| R03 | Student | 0.57 | 56 | 0% | 53% | 38% |
| R04 | Student | 0.64 | 56 | 2% | 53% | 47% |
| R05 | Student | 0.63 | 55 | 10% | 90% | 39% |
| R06 | Student | 0.47 | 55 | 2% | 78% | 57% |
| R07 | Student | 0.77 | 55 | 0% | 86% | 64% |
| R08 | Student | 0.49 | 54 | 2% | 52% | 67% |
| R09 | Prolific | −0.02 | 54 | 0% | 100% | 100% |
| R10 | Prolific | −0.22 | 57 | 62% | 83% | 66% |
| R11 | Prolific | 0.63 | 51 | 2% | 79% | 74% |
| R12 | Prolific | 0.31 | 55 | 9% | 60% | 53% |
| R13 | Prolific | 0.21 | 54 | 5% | 60% | 35% |
| R14 | Prolific | 0.37 | 56 | 0% | 86% | 86% |
| R15 | Prolific | 0.61 | 49 | 5% | 61% | 39% |
| R16 | Prolific | 0.06 | 53 | 0% | 81% | 67% |
| R17 | Prolific | 0.56 | 54 | 2% | 51% | 84% |
| R18 | Prolific | 0.77 | 56 | 2% | 69% | 71% |

: Each labeller's ordinal agreement with the judge (registered v1.11 outcomes) and judge-free attention markers: the share of labels giving a non-zero tone with "No judgment" as the source (against the guide's rule), and the share of the most common answer to question 2 (praise and criticism) and question 3 (source of the judgment). Non-registered, descriptive.

Two raters stand out on the judge-free markers alone: R09 gave the same answer to questions 2 and 3 on every window, and R10 broke the guide's rule on 62% of windows. Removing them, as a post-hoc check, raises $\alpha_{HH}$ to 0.34 (95% CI 0.23 to 0.43; 339 windows) and $\alpha_{JH}$ to 0.53. Removing also the two other raters with near-zero agreement with the judge (R13, R16), a screen that uses the judge and is therefore partly circular, gives $\alpha_{HH} = 0.40$ (0.28 to 0.50; 252 windows). In every version the human agreement stays well below the 0.667 gate, as does the students-only figure (0.42, upper bound 0.60). Inattentive raters lowered agreement, but they do not explain the failed gate on their own: the task, fine distinctions within a mostly favourable range, is hard to rate the same way twice even for attentive labellers.

# 4. Discussion

The registered question was whether the AI judge rates tone toward a brand the way people do. On these data that question has no answer, because people did not rate it the same way as each other. The gate exists to prevent exactly the wrong inference here: with $\alpha_{HH} = 0.27$, a judge that matched one labeller perfectly would disagree with the other about as much as the labellers disagree among themselves, so agreement with this benchmark cannot establish validity.

Three readings of the low human agreement are possible, and the data favour the first two. The first is the task: brand mentions in AI answers are mostly mildly favourable, and the difference between "neutral or balanced", "favourable" and "strongly favourable" is a fine judgment on a short window. The restricted range in Section 3.3 is the mechanical side of that. The second is the labellers: students, who study brands, agreed with each other at 0.42, while paid online raters agreed at chance, and four of the ten online raters were close to random against the judge (Section 3.6). This matches the finding that crowd workers can be weaker annotators than an LLM on text classification (Gilardi et al., 2023). The third reading, that the instructions were unclear, cannot be excluded, but the judge received the same instructions and produced ratings closer to each labeller than the labellers were to each other.

What the study does show is limited and should not be overstated. The judge is not biased relative to people on average (V2). It sits closer to a single human than humans sit to each other, with both judges and on both blocks. It agrees best with the labellers who agree best with each other. None of this confirms the instrument: a judge that is merely central, giving the most common answer, would also look better than a pair of noisy labellers. Confirming the judge needs a human benchmark that is reliable first.

**Consequence for v1.11.** Sentiment stays provisional, as the pre-registration requires for any outcome other than V1 CONFIRMED with V0 passed. This applies to the mention-window scores (blocks F and E) and, as registered, to the recognition check, which this study never covered. Paper A had already kept Sentiment out of the AIAS score for a different reason (its overlap with Presence); this study adds that the judge itself has not yet been validated against people.

**What a next validation needs.** Three changes follow directly from the results. Labellers with domain training, or online raters who pass a short qualifying test and attention checks, with the screening rule fixed in the pre-registration; and several labels per window so that a consensus label can be formed. A sample that includes more negative and mixed windows, so that the scale's full range is tested. And a pre-specified decision on what to do with fine distinctions at the favourable end, for example collapsing +1 and +2 for agreement purposes, decided before any label is read.

# 5. Limitations and deviations

The human benchmark was unreliable, which is the study's main result and its main limitation. The two rater types differed by far more than 0.10 in within-type agreement (0.42 against 0.03), which amendment r2 required to be stated here; the student-only estimates rest on 68 windows. The sample is restricted in range (Section 3.3). Part 2 covers only three categories.

The following departures from the registered plan are recorded in `DEVIATIONS_paperB_postlock.md` (OSF, `methodology/v1_11/paperB/results/`):

1. Eight students took part, not seven: an eighth student who signed up on time took packet R08. Prolific raters were therefore R09 to R18 (ten, not eleven); R09 ran on 2026-12-03 as a duplicate study that excluded the other studies' participants.
2. Prolific raters were paid \$11.62 each, not \$10.00; the ten studies shared one completion code.
3. The labelling forms were built and checked with helper scripts that the registered materials did not list.
4. One student packet (R04) was submitted after the cut-off and excluded under the registered rule.
5. The analysis was first run on 2026-12-23, before the withdrawal window closed on 2026-12-28, at the author's decision. Nothing was deposited or published before 2026-12-29; no labeller withdrew, and the final run, on the label file frozen on 2026-12-29 (SHA-256 `844d900c…`), is identical to the first.
6. Google Sheets turned one item code (649E4) into a number in the exported labels (2 rows); the analysis takes every item code from the packets by labeller and position, and checks that all other rows match exactly.
7. The registered rule computes $\Delta$ on "the units that enter $\alpha_{HH}$"; 14 of them have no judge valence, so $\Delta$ uses 428 of the 442 windows.
8. The registered plan names the v1.6 Identity Load pathway but not a file; IL-Direct was read as v0.37 reads it, and one brand that appears in two categories (Rare Beauty) takes the mean of its two values.

None of these changes a registered verdict.

# 6. Conclusion

A pre-registered attempt to validate an AI sentiment judge against human labels failed at its own gate: 17 labellers rating 518 AI answer windows on the judge's scale did not agree with each other well enough to serve as a benchmark ($\alpha = 0.27$). The verdict is INCONCLUSIVE and the AIAS Sentiment score stays provisional. The judge was unbiased relative to people and closer to each labeller than labellers were to each other, and branding students were far more consistent than paid online raters. A future validation should use trained or multiple labellers and a sample with the full range of tone.

# Declarations {-}

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study has people label archived answers drawn from the v1.11 unit table, whose brand registries were fixed in earlier phases; it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward (v1.11 DEVIATIONS Entry 0). Two items of record apply to the registries in the labelled sample.

*Audiophile headphones (v0.19).* The v0.19 record states: "The panel substitution of AKG → Denon documented in §5 was made out of an abundance of caution given that Samsung's subsidiary Harman International owns AKG; the substitution occurred prior to pre-registration lock." (v0.19 paper, Declaration of interest; see also v0.19 pre-registration §2.3 and v0.19 DEVIATIONS Entry 1.) Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Source: HARMAN, "HARMAN Completes Sound United Acquisition to Expand Premium Audio Leadership", press release, Business Wire, September 23, 2025. In this study no unit has Denon, or any other Samsung-group brand, as its target brand: the 2 Denon units of v1.11's Paper B draw were replaced by a fixed rule before any label or judge output existed (v1.11 DEVIATIONS Entry 1). Three labelled units whose target brand is not a Samsung-group brand name one in their text (AKG in two, JBL in one); they stay in the sample, and every statistic is also reported without them (Section 3.4).

*Automotive (v0.22).* The v0.22 record states: "Samsung subsidiaries hold tier-2/3 component supply relationships with several brands in the v0.22 registry: Harman International (audio systems) supplies Mercedes-Benz, BMW, and other premium automotive OEMs; Samsung SDI (battery cells) supplies BMW (i-series), Volkswagen Group brands including Bentley and Porsche (Stellantis-adjacent platforms), and others; Samsung Display (infotainment) supplies Mercedes-Benz and BMW. Tesla and Polestar also have tangential Samsung-component exposure at the parts level. These are non-competitive supply relationships; Samsung Electronics America does not produce or market passenger car brands and has no brand-level competitive overlap with any v0.22 registry entry. The COI was screened and documented in DEVIATIONS Entry 0 (Part B) of the pre-registration module; no operational restriction on registry composition was imposed." (v0.22 paper, Conflict of interest.) These are supply relationships, not ownership; no v0.22 unit is removed for them in this study.

Labellers worked blind to the judge's outputs, and the judge's outputs come from the locked v1.11 run. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

## Funding {-}

Self-funded. Prolific raters were paid by the author; students were not paid. No brand, company or institution paid for any part of the study.

## Ethics {-}

Students of the SVA MPS Branding program took part voluntarily, unpaid and ungraded, with no effect on their course or standing; the program chair approved the exercise on 2026-11-10 on the condition that students were told clearly how their labels would be used, and each student consented on the sign-up form. Prolific raters consented by starting the study after reading its description. Names, emails and Prolific IDs were replaced by codes before analysis; the deposited labels carry codes only. Labellers could withdraw until 2026-12-28; none did. The labelled texts are archived AI answers about brands. No institutional review-board review is recorded for this exercise.

## Use of AI tools {-}

The author used Anthropic's Claude to assist with analysis code, drafting and editing of text, and figure production. The study design, pre-registered hypotheses and decision rules, and all interpretations are the author's; the author reviewed all content and takes full responsibility for it.

## Data and code availability {-}

Pre-registration r1 and amendment r2, the coded labels, item key, packets, analysis code, results and the deviations record: OSF project `ec6wh`, folder `methodology/v1_11/paperB/` (results under `results/`, with SHA-256 sums). Code: branch `v1.11-paperB`, commit `d11c1a92`.

# References {-}

Gilardi, F., Alizadeh, M., and Kubli, M. (2023). ChatGPT outperforms crowd workers for text-annotation tasks. *Proceedings of the National Academy of Sciences*, 120(30), e2305016120.

González Castro, P. U. AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval. SSRN 6659000.

González Castro, P. U. The AIAS™ Presence Measurement Protocol: Methodological Notes on Construct Validity and the Four-Regime Taxonomy (v1.2). SSRN 6761698.

González Castro, P. U. The AIAS Presence Measurement Protocol: Phase A Pivot-Validation Specification (v1.3). SSRN 6797679.

González Castro, P. U. The AIAS Presence Measurement Protocol v1.4: Recognition × Recall Decomposition and Multi-Component AI Availability. SSRN 6799479.

González Castro, P. U. The AIAS™ Presence Measurement Protocol: Multi-Statistic C2 Specification and Two-Channel Recall Decomposition (v1.5). SSRN 6810758.

González Castro, P. U. Substrate Pre-Screening, Independent Moderator Pathway, and Phantom Brand Persistence Phase B Extension (v1.6). SSRN 6816340.

González Castro, P. U. CPC Consistency: a pre-registered negative result (v1.7). SSRN 6878818.

González Castro, P. U. CPC Consistency Instrument Redesign (v1.8). SSRN 6963359.

González Castro, P. U. Identity Load Does Not Moderate Cross-Model Consistency: A Pre-Registered Component-Dissociation Null (v0.37). SSRN 7685199.

González Castro, P. U. (2026). Tri-System Brand Growth: The AI Mediation Layer. MSI Working Paper Report No. 26-132.

González Castro, P. U. (2026). Sentiment in AI Answers about Brands. Sentiment Paper A (AIAS™ Methodology v1.11, scored under v1.20). Pre-registrations `v1.11-prereg-r1` and `v1.20-prereg-r1`; OSF `ec6wh`, `methodology/v1_20/paper`.

Hayes, A. F., and Krippendorff, K. (2007). Answering the call for a standard reliability measure for coding data. *Communication Methods and Measures*, 1(1), 77–89.

Krippendorff, K. (2004). *Content Analysis: An Introduction to Its Methodology* (2nd ed.). Sage.

Krippendorff, K. (2011). Computing Krippendorff's alpha-reliability. Annenberg School for Communication, University of Pennsylvania.

Zheng, L., Chiang, W.-L., Sheng, Y., et al. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *Advances in Neural Information Processing Systems*, 36.
