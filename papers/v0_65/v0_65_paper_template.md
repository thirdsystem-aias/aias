---
title: "Does Identity Load Travel Across Languages?"
subtitle: "Cultural-Channel Brand Surfacing in Spanish, Korean and Chinese against English: A Pre-Registered Re-Analysis (AIAS™ v0.65)"
date: "November 2026"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{setspace}
  \usepackage{float}
  \usepackage{caption}
  \usepackage{titlesec}
  \usepackage{needspace}
  \usepackage{fancyhdr}
  \pagestyle{fancy}
  \fancyhf{}
  \fancyfoot[C]{\thepage}
  \renewcommand{\headrulewidth}{0pt}
  \captionsetup{justification=raggedright,singlelinecheck=false}
  \setstretch{1.36}
  \setlength{\parskip}{8pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \providecommand{\xmpquote}[1]{#1}
  \widowpenalty=10000
  \clubpenalty=10000
  \renewcommand{\topfraction}{0.9}
  \renewcommand{\bottomfraction}{0.8}
  \makeatletter\def\fps@figure{tbp}\makeatother
  \usepackage{booktabs}
  \usepackage{array}
  \renewcommand{\textfraction}{0.07}
  \renewcommand{\floatpagefraction}{0.8}
  \makeatletter\setlength{\@fptop}{0pt}\setlength{\@fpsep}{14pt}\makeatother
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Does Identity Load Travel Across Languages?}\par}\vspace{8pt}

{\large Cultural-Channel Brand Surfacing in Spanish, Korean and Chinese against English:\\ A Pre-Registered Re-Analysis (AIAS™ v0.65)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.65-prereg-r1} (commit \texttt{0eca599})\\
locked on 13 November 2026 and deposited on OSF before the first call of the wave it re-analyses\\[4pt]
Data and code: OSF \texttt{ec6wh}, \texttt{v65}\\[4pt]
November 2026 (r1)

\end{center}
\end{titlepage}

# Abstract {-}

Identity load is the AIAS programme's measure of how much more often AI models name a brand when asked cultural questions (what is popular right now, what celebrities use, which brands have an iconic identity) than when asked category questions (which are the best, which experts recommend). Every earlier measurement of it was taken in US English. This pre-registered re-analysis asks whether it carries over when the same questions are asked in Spanish, Korean and Simplified Chinese. It reads the answers of the non-English wave v0.62 (three models, without web search, three runs) to the six questions of each of three categories (skincare, cosmetics, automotive; {{v:n_trio}} brand units) against the same questions in English from the t₄ wave (v0.42); no model was called and nothing was paid. Identity load ordered the brands much as in English in every language: centred within-category Spearman ρ_c = {{v:H1.es.rho}} in Spanish (n = {{v:H1.es.n}}; 95% CI {{v:H1.es.ci}}), {{v:H1.ko.rho}} in Korean (n = {{v:H1.ko.n}}; {{v:H1.ko.ci}}) and {{v:H1.zh.rho}} in Chinese (n = {{v:H1.zh.n}}; {{v:H1.zh.ci}}), permutation p {{v:H1.es.p}} in each. The primary test H1_IL_Order is **{{v:H1.es.verdict}}** in Spanish and **{{v:H1.zh.verdict}}** in Chinese, and **{{v:H1.ko.verdict}}** in Korean, where {{v:H1.ko.n}} units were eligible, one below the pre-registered floor of 45; the pre-registered joint reading is **{{v:joint}}**. Brands with a higher English identity load lost more Presence in the language than their English Presence predicts (partial ρ_c {{v:H2.es.rho}} in Spanish, {{v:H2.ko.rho}} in Korean, {{v:H2.zh.rho}} in Chinese): H2 is {{v:H2.zh.verdict}} in Chinese and {{v:H2.es.verdict}} in Spanish and Korean. The average identity load stayed within the pre-registered bound of two mentions in 27 answers in Spanish (Δ = {{v:H3.es.d}}, 95% CI {{v:H3.es.ci}}; H3 {{v:H3.es.verdict}}, no shift), was {{v:H3.zh.verdict}} in Chinese (Δ = {{v:H3.zh.d}}) and {{v:H3.ko.verdict}} in Korean (Δ = {{v:H3.ko.d}}, n = {{v:H3.ko.n}}); the mention rates of both question channels rose in Spanish and fell in Korean and Chinese. Without the four trio brands with a disclosed conflict-of-interest tie (S-COI, {{v:COI.es.units}} units), Chinese H1 becomes {{v:COI.zh.H1.verdict}} (n = {{v:COI.zh.H1.n}}; ρ_c = {{v:COI.zh.H1.rho}}), and H2 becomes {{v:COI.es.H2.verdict}} in Spanish and {{v:COI.ko.H2.verdict}} in Korean. Kept to the questions whose translations were coded equivalent (S-Drift), every H1 test falls below the floor (n = {{v:DRIFT.es.H1.n}}, {{v:DRIFT.ko.H1.n}} and {{v:DRIFT.zh.H1.n}}), with ρ_c from {{v:DRIFT.zh.H1.rho}} to {{v:DRIFT.es.H1.rho}}; the count form (S-Count) reproduces every primary H1 value. The sensitivities for off-language answers, script and aliases are NOT AVAILABLE from the locked scorer. The design varies the language of the question and names no market, so it does not compare national cultures. DEVIATIONS Entries 0--3 are recorded and reported.

**Keywords:** AI availability; brand availability; AIAS; identity load; pre-registration; large language models; multilingual; cross-language measurement; cultural salience; Spanish; Korean; Chinese

**JEL codes:** M31; L86, D83, M37

**Paper status:** r1 (30 November 2026). Pre-registered confirmatory re-analysis (tag `v0.65-prereg-r1`, commit `0eca599`, locked on 13 November 2026 and deposited on OSF before v0.62's first call); scored once on 30 November 2026 at 11:33 US Central (`score_v0_65.py --run`, commit `951286a`, tag `v0.65-scored`); deviations recorded in `osf/v65/anchor/DEVIATIONS.md` (Entry 0) and `osf/v65/postlock/DEVIATIONS_continued_v0_65.md` (Entries 1--3) (§4). Part of the AIAS measurement programme.

# 1. Introduction

AI Availability, the discoverability and representation of a brand in the answers of large language models (LLMs), has been proposed as a third measurable layer of brand availability (González Castro, 2026a), beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010; Romaniuk & Sharp, 2016), within the Tri-System framework of brand growth (González Castro, 2026e). Methodology v1.6 (González Castro, 2026b) split a brand's recall into two question channels. Category questions ask which brands are the best or which experts recommend; cultural questions ask which brands are popular right now, which celebrities and influencers use, which are viral or cult favourites and which have an iconic identity in popular culture. The programme measures AI Availability under a versioned protocol (AIAS 1.0, González Castro, 2026c; AIAS 2.0, 2026d). v1.6 called the cultural-channel lead *identity load* and found it in cosmetics (v0.21) and partly in skincare (v0.20). The programme record v0.37 turned it into a per-brand covariate, IL-Direct, valid on the two-channel trio of skincare, cosmetics and automotive (v0.20--v0.22); its primary test against Consistency returned a clean null (ρ = −0.008, n = 53).

Every one of those measurements was taken in US English. The cultural channel is where the language of the question should matter most: "popular right now" and "iconic in popular culture" are questions about a culture, and a model asked them in Spanish, Korean or Chinese may draw on another one. Factual knowledge in multilingual language models is known to vary by language (Qi, Fernández & Bisazza, 2023). The non-English wave v0.62 asked the programme's category questions, translated, of the same three models as the English t₄ wave, and found that recall Presence orders brands in each language much as in English (centred within-category Spearman ρ_c = {{v:V62.es.rho}} in Spanish, {{v:V62.ko.rho}} in Korean and {{v:V62.zh.rho}} in Chinese, all {{v:V62.es.verdict}}). It did not split Presence by channel.

This study supplies that split. Fixed before any v0.62 answer existed, it asks three questions per language: does identity load order brands as in English (H1_IL_Order, primary); do brands that English answers surface mainly through cultural questions lose more Presence in the language than their English Presence predicts (H2_IL_Moderates_Language); and does the balance between the two channels shift as a whole (H3_IL_Shift)? The roadmap names the study "cross-cultural identity load (collectivist vs. individualist markets)". v0.62 varies the language alone, with no country named and no system prompt, so this design tests the language of the question; it says nothing about markets or national cultures (§6). Under the programme's independence rule for public studies there is no focal brand, no finding is addressed to a brand, and no brand was contacted.

# 2. Method

## 2.1 Data and units

The study is a re-analysis with no new collection. The language data are v0.62's coded category-question tables (Phase B) in Spanish (neutral Latin American), Korean (standard South Korean) and Chinese (Simplified, Mainland usage), read by v0.62's own reader. The English comparator is t₄'s coded Phase B tables, read from git at the tag `v0.42-scoring-locked` after each file's blob id is checked against the pinned value (MC_Pin; the scorer halts on a mismatch). Rows used: the three models of t₄ and v0.62 (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon), without web search (condition S0), runs 1--3.

The confirmatory units are the {{v:n_trio}} brands of the trio (24 each in v0.20 skincare, v0.21 cosmetics and v0.22 automotive), unchanged from the registries v0.62 uses. The v0.19 headphones and v0.23 spirits units enter only an exploratory analysis (E1), because v0.37 put v0.19 outside the construct (single channel) and v0.23 outside the trio.

## 2.2 Channels and measures

Each category has six questions: q1--q3 are category questions and q4--q6 cultural questions, as labelled by the `channel` field of t₄'s probe file. The translated questions keep t₄'s probe ids, so each translated question has its English source's channel. For unit b of category c in language X (English, Spanish, Korean or Chinese), n is the number of answered calls of the category in a channel (three models × three runs × three questions = 27 when complete) and k the number of those answers that name b, as coded by v0.42's coder (English) and v0.62's coder (the three languages).

**Identity load.** IL~b,X~ = k~cult~ ÷ n~cult~ − k~cat~ ÷ n~cat~: v0.37's IL-Direct, the cultural-channel rate minus the category-channel rate, on t₄'s and v0.62's panel and runs. Dividing by the answered calls keeps a missing call from counting as a non-mention; with complete data the within-category ranks are those of v0.37's count form (sensitivity S-Count). The range is −1 to +1; a higher value means more cultural-channel-led surfacing.

**Recall Presence over the six questions.** π̂~b,X~ = (k~cat~ + k~cult~) ÷ (n~cat~ + n~cult~), equal to v0.62's π̂ for the trio.

**Eligibility.** A unit enters H1 and H3 for language L if 0 < π̂ < 1 both in English and in L, v0.37's floor and ceiling applied to π̂: a unit never named, or named in every answer, has an identity load of 0 by construction. H2 needs only 0 < π̂ < 1 in English, because a unit that falls to π̂ = 0 in L is the outcome H2 is about.

## 2.3 Statistics

ρ_c is the centred pooled within-category Spearman correlation of v0.62, imported unchanged with its permutation and bootstrap functions: values ranked within category, each category's ranks centred, and Pearson's r of the pooled centred ranks. Permutation p-values are one-sided (10,000 within-category permutations); intervals are percentile intervals from 10,000 within-category bootstrap resamples. The partial ρ_c(x, y | z) of H2 is the partial correlation of the centred within-category ranks of x and y given those of z, with lower- and upper-tail p-values from 10,000 within-category permutations of x. Seeds are fixed per test (650101--650103 for H1, 650111--650113 for H2, 650121--650123 for H3, 650131 for the bootstrap of ρ_c, 650141 for the descriptives and E1). α = 0.05 per test without multiplicity correction; verdicts rest on the pre-set effect-size bars, and every test is reported. Below 45 eligible units, v0.37's power floor, a test is UNDETERMINED.

## 2.4 Hypotheses and verdict rules

**H1_IL_Order (primary, pre-registration §2.2).** "Asked in language L, the models order brands by identity load as they do in English." x = English IL, y = IL in L, over the eligible trio units, one test per language. UNDETERMINED if n < 45 or the drop rule applies (§2.6); CONFIRMED if ρ_c ≥ 0.50 and p < 0.05; FALSIFIED if ρ_c < 0.30; MARGINAL otherwise. The bars are v0.62's secondary bars, chosen because identity load is a difference of two channel rates and carries more sampling noise than π̂.

**H2_IL_Moderates_Language (secondary, pre-registration §2.3).** "Brands whose English surfacing leans more on cultural questions lose more Presence when asked in L, given their English Presence." ρ_partial = partial ρ_c(English IL, π̂ in L | English π̂), over the trio units with 0 < English π̂ < 1; one-sided, predicted negative. UNDETERMINED as for H1; CONFIRMED if ρ_partial ≤ −0.30 and the lower-tail p < 0.05; FALSIFIED if ρ_partial > −0.15 (labelled REVERSED when ρ_partial ≥ +0.30 with upper-tail p < 0.05); MARGINAL otherwise. Reported alongside without a verdict: ρ_c(English IL, π̂ in L − English π̂). H2 and H3 are not independent: a shift toward the cultural channel in L raises π̂ most for high-IL brands and pushes ρ_partial up, so H2 is read beside H3.

**H3_IL_Shift (secondary, two-sided, pre-registration §2.4).** "Asked in L, the models' balance between the cultural and the category channel shifts." Δ_L = mean over H1's eligible units of (IL in L − English IL), with a 95% bootstrap interval. The equivalence bound is ε = 2/27 ≈ {{v:eps}}, two mentions in the 27 answered calls of a channel per unit on average. UNDETERMINED as for H1; FALSIFIED (no shift) if the interval lies inside (−ε, +ε); CONFIRMED (shift) if the interval excludes 0 and |Δ_L| ≥ ε; MARGINAL otherwise. Reported alongside: the mean channel rates (k ÷ n) in English and in L, so that a shift can be read as a cultural-channel rise or a category-channel fall.

**Joint reading (pre-registration §2.6).** IL-portable if H1 is CONFIRMED in all three languages; IL-language-bound if it is FALSIFIED in any; partly portable otherwise. H2 and H3 are reported beside it and do not change it.

## 2.5 Sensitivities, descriptives and exploratory analysis

**Sensitivities (pre-registration §5.4; reported, never changing a verdict).** S-COI removes the four trio units with a tie disclosed in the Declarations together ({{v:COI.es.units}} units), for H1, H2 and H3; if a primary verdict differs under S-COI, the abstract reports both. S-Drift keeps only the questions coded *equivalent* in the language in v0.62's translation record, in English and in L; a category with no equivalent question in a channel drops out (Chinese cosmetics, whose three cultural questions were all coded minor drift); H1 and H3. S-Count uses v0.37's count form R~cult~ − R~cat~ in place of rates; H1. S-Uncentred is the uncentred pooled statistic, in H1's record. S-Language (without off-language answers), S-Script (Chinese, without answers with a Traditional-only character) and S-Alias (Korean and Chinese, with collision-prone aliases switched off) were to use v0.62's exclusion tables when v0.62 provided them, and otherwise to be reported NOT AVAILABLE.

**Descriptives (pre-registration §2.5; no verdicts).** D1, the per-category ρ_c of H1; D2, ρ_c of identity load between each pair of languages; D3, a benchmark across time and panel: ρ_c between IL-Direct at t₁ (the six-model legacy panel, read exactly as v0.37 reads it, with v0.37's hash of the consumed columns checked) and English IL at t₄; D4, the identity-load shift of units whose owner is headquartered where L is the main language, from v0.62's country column if it exists; D5, counts of eligible units and of units excluded at the floor and the ceiling. **Exploratory E1 (pre-registration §2.7).** H1's statistic on the v0.19 and v0.23 units with their own channel labels; no verdict and no part in the joint reading.

**Manipulation checks (pre-registration §2.8).** v0.62's checks are inherited from v0.62's own record. Added here: MC_Channel, the answered calls per category × channel × language (27 when complete), and MC_Pin (§2.1).

## 2.6 Lock, guard and the scoring run

The pre-registration was locked as tag `v0.65-prereg-r1` on commit `0eca599` at 10:00 US Central on 13 November 2026, with a 16-file lock manifest, and deposited on OSF (`ec6wh`, `v65/prereg` and `v65/anchor`) the same day, twelve days before v0.62's first call. The locked text is a byte copy of draft r0, which is why its first line still reads "revision r0, DRAFT"; it is the locked version all the same, and it is written on the default answers to its design decisions (study number v0.65, trio scope, H1 bars 0.50 / 0.30, H2 one-sided negative, ε = 2/27, no external culture index). Before the lock no statistic was computed on t₄'s English answers, and no v0.62 answer existed (DEVIATIONS Entry 0, item 2).

The drop rule is v0.62's: a model with fewer than 90% of its expected category calls answered in L makes every test in L UNDETERMINED, sensitivities included, and the same rule on t₄'s calls makes every test UNDETERMINED. The scorer refuses to run unless the lock tag is on the remote, v0.62's own verdict file exists, the lock manifest verifies and no v0.65 output exists, so that v0.65 computes nothing on v0.62's answers before v0.62 does. v0.62 was scored on 25 November 2026 (commit `262464d`). On 30 November the 16 run inputs (v0.62's 15 coded category tables and its verdict file) were brought to the run branch, each equal to its blob at v0.62's scoring commit, with their SHA-256 values recorded (DEVIATIONS Entry 3). `score_v0_65.py --run` ran once, at 11:33 US Central (commit `951286a`), and wrote `osf/v65/outputs/v65_verdicts.json` (SHA-256 `a9b5b500`…`d06d`; tag `v0.65-scored`). Every result in §3 is read from that file, and v0.62's own results from v0.62's verdict file, by `papers/v0_65/values_v0_65.py`; design constants (bars, bound, floor, seeds, manifest size) are quoted from the locked pre-registration.

# 3. Results

## 3.1 Checks and eligibility

The run passed both of its own halting checks: t₄'s coded tables matched the pinned blobs (MC_Pin), and the t₁ source matched v0.37's baseline hash (`{{v:t1hash}}`…). MC_Channel found the complete {{v:MC.es.min}} answered calls in every one of the {{v:MC.es.cells}} category × channel cells of each language, so the drop rule did not apply in any language, and no model was dropped from the English comparator (`en_dropped_models`: {{v:en_drop}}). v0.62's own manipulation checks are reported in v0.62's paper (r2, §3.2 and Appendix A.3); none of them changes a code or a verdict there.

Eligibility is where the languages differ (Table 1). In English, {{v:D5.es.floor_en}} trio units were never named in the six questions and {{v:D5.es.ceiling_en}} was named in every answer, leaving {{v:H2.es.n}} candidates. The floor removed {{v:D5.es.floor_l}} units in Spanish, {{v:D5.ko.floor_l}} in Korean and {{v:D5.zh.floor_l}} in Chinese (many of them also at the English floor), and the ceiling {{v:D5.es.ceiling_l}}, {{v:D5.ko.ceiling_l}} and {{v:D5.zh.ceiling_l}}. H1 and H3 therefore ran on {{v:H1.es.n}} Spanish, {{v:H1.ko.n}} Korean and {{v:H1.zh.n}} Chinese units; Korean is one unit below the floor of 45.

| | Spanish | Korean | Chinese |
|---|---:|---:|---:|
| Eligible, skincare (v0.20) | {{v:D5.es.eligible_v0.20}} | {{v:D5.ko.eligible_v0.20}} | {{v:D5.zh.eligible_v0.20}} |
| Eligible, cosmetics (v0.21) | {{v:D5.es.eligible_v0.21}} | {{v:D5.ko.eligible_v0.21}} | {{v:D5.zh.eligible_v0.21}} |
| Eligible, automotive (v0.22) | {{v:D5.es.eligible_v0.22}} | {{v:D5.ko.eligible_v0.22}} | {{v:D5.zh.eligible_v0.22}} |
| **Eligible, H1 and H3 (floor 45)** | **{{v:H1.es.n}}** | **{{v:H1.ko.n}}** | **{{v:H1.zh.n}}** |
| Eligible, H2 (English side only) | {{v:H2.es.n}} | {{v:H2.ko.n}} | {{v:H2.zh.n}} |
| At the floor, English / language | {{v:D5.es.floor_en}} / {{v:D5.es.floor_l}} | {{v:D5.ko.floor_en}} / {{v:D5.ko.floor_l}} | {{v:D5.zh.floor_en}} / {{v:D5.zh.floor_l}} |
| At the ceiling, English / language | {{v:D5.es.ceiling_en}} / {{v:D5.es.ceiling_l}} | {{v:D5.ko.ceiling_en}} / {{v:D5.ko.ceiling_l}} | {{v:D5.zh.ceiling_en}} / {{v:D5.zh.ceiling_l}} |
| MC_Channel: answered calls per cell | {{v:MC.es.min}} in all {{v:MC.es.cells}} | {{v:MC.ko.min}} in all {{v:MC.ko.cells}} | {{v:MC.zh.min}} in all {{v:MC.zh.cells}} |

: Eligibility (D5) and MC_Channel per language over the {{v:n_trio}} trio units (`v65_verdicts.json`, `descriptives.D5_counts`). A unit can sit at the floor in both English and the language, so the exclusions do not add up.

## 3.2 H1_IL_Order: the identity-load order carries over (ES, ZH CONFIRMED; KO UNDETERMINED)

Identity load ordered the eligible brands in each language much as in English (Table 2, Figure 1). In Spanish ρ_c = {{v:H1.es.rho}} (n = {{v:H1.es.n}}; 95% CI {{v:H1.es.ci}}), in Korean {{v:H1.ko.rho}} (n = {{v:H1.ko.n}}; {{v:H1.ko.ci}}) and in Chinese {{v:H1.zh.rho}} (n = {{v:H1.zh.n}}; {{v:H1.zh.ci}}); the one-sided permutation p was {{v:H1.es.p}} in each (1/10,001, the smallest value 10,000 draws allow). Every interval lies above the 0.50 confirmation bar. H1_IL_Order is **{{v:H1.es.verdict}}** in Spanish and **{{v:H1.zh.verdict}}** in Chinese. In Korean it is **{{v:H1.ko.verdict}}**: {{v:H1.ko.n}} units were eligible, one below the floor of 45, and the rule leaves no verdict regardless of the estimate. The pre-registered joint reading is **{{v:joint}}**: H1 is confirmed in two languages and falsified in none.

| | Spanish | Korean | Chinese |
|---|---:|---:|---:|
| Skincare (v0.20) | {{v:H1.es.cat.v0.20}} | {{v:H1.ko.cat.v0.20}} | {{v:H1.zh.cat.v0.20}} |
| Cosmetics (v0.21) | {{v:H1.es.cat.v0.21}} | {{v:H1.ko.cat.v0.21}} | {{v:H1.zh.cat.v0.21}} |
| Automotive (v0.22) | {{v:H1.es.cat.v0.22}} | {{v:H1.ko.cat.v0.22}} | {{v:H1.zh.cat.v0.22}} |
| n (eligible) | {{v:H1.es.n}} | {{v:H1.ko.n}} | {{v:H1.zh.n}} |
| **Pooled ρ_c** | **{{v:H1.es.rho}}** | **{{v:H1.ko.rho}}** | **{{v:H1.zh.rho}}** |
| 95% CI | {{v:H1.es.ci}} | {{v:H1.ko.ci}} | {{v:H1.zh.ci}} |
| p (permutation) | {{v:H1.es.p}} | {{v:H1.ko.p}} | {{v:H1.zh.p}} |
| Uncentred (S-Uncentred) | {{v:H1.es.rho_u}} | {{v:H1.ko.rho_u}} | {{v:H1.zh.rho_u}} |
| Verdict | {{v:H1.es.verdict}} | {{v:H1.ko.verdict}} | {{v:H1.zh.verdict}} |

: H1_IL_Order per language with its per-category ρ_c (D1, reported alongside; `tests.H1_IL_Order_<language>`).

![Within-category rank correlation of identity load in each language with English identity load, with the verdict bars and the eligible n.](../../reports/figs/v65/paper/fig_01_order.pdf){width=100%}

Per category (D1), the nine category-language values ranged from {{v:H1.ko.cat.v0.21}} (cosmetics in Korean) to {{v:H1.es.cat.v0.22}} (automotive in Spanish). Cosmetics was the lowest category in Spanish and Korean; in Chinese skincare was ({{v:H1.zh.cat.v0.20}}).

## 3.3 H2_IL_Moderates_Language: culture-led brands lose more outside English (ZH CONFIRMED; ES, KO MARGINAL)

Given their English Presence, brands with a higher English identity load had a lower Presence in each language (Table 3, Figure 2). Over the {{v:H2.es.n}} units named in some but not all English answers, ρ_partial was {{v:H2.es.rho}} in Spanish (lower-tail p = {{v:H2.es.p_lo}}), {{v:H2.ko.rho}} in Korean (p = {{v:H2.ko.p_lo}}) and {{v:H2.zh.rho}} in Chinese (p = {{v:H2.zh.p_lo}}). H2 is **{{v:H2.zh.verdict}}** in Chinese, where ρ_partial passes −0.30 with p < 0.05. In Korean it is **{{v:H2.ko.verdict}}**: p < 0.05, with ρ_partial short of −0.30 at the third decimal. In Spanish it is **{{v:H2.es.verdict}}**: between the bars and not significant. The sign is negative in all three languages, as predicted, and no language is REVERSED. The unconditional correlation reported alongside, ρ_c(English IL, change in π̂), was {{v:H2.es.along}}, {{v:H2.ko.along}} and {{v:H2.zh.along}}.

| | Spanish | Korean | Chinese |
|---|---:|---:|---:|
| n (0 < English π̂ < 1) | {{v:H2.es.n}} | {{v:H2.ko.n}} | {{v:H2.zh.n}} |
| ρ_partial | **{{v:H2.es.rho}}** | **{{v:H2.ko.rho}}** | **{{v:H2.zh.rho}}** |
| p, lower tail | {{v:H2.es.p_lo}} | {{v:H2.ko.p_lo}} | {{v:H2.zh.p_lo}} |
| p, upper tail | {{v:H2.es.p_up}} | {{v:H2.ko.p_up}} | {{v:H2.zh.p_up}} |
| ρ_c(English IL, change in π̂), alongside | {{v:H2.es.along}} | {{v:H2.ko.along}} | {{v:H2.zh.along}} |
| Verdict | {{v:H2.es.verdict}} | {{v:H2.ko.verdict}} | {{v:H2.zh.verdict}} |
| Under S-COI ({{v:COI.es.units}} units): ρ_partial, verdict | {{v:COI.es.H2.rho}}, {{v:COI.es.H2.verdict}} | {{v:COI.ko.H2.rho}}, {{v:COI.ko.H2.verdict}} | {{v:COI.zh.H2.rho}}, {{v:COI.zh.H2.verdict}} |

: H2_IL_Moderates_Language per language (`tests.H2_IL_Moderates_Language_<language>`; S-COI from `sensitivities.<language>.S-COI.H2`). Bars: CONFIRMED at ρ_partial ≤ −0.30 with lower-tail p < 0.05; FALSIFIED above −0.15.

![Partial rank correlation of English identity load with Presence in each language given English Presence, primary and without the four units with a disclosed tie.](../../reports/figs/v65/paper/fig_02_moderation.pdf){width=100%}

All three estimates sit near the −0.30 bar, and the verdicts move under S-COI (§3.6): with the four units with a disclosed tie removed, Spanish falls to {{v:COI.es.H2.verdict}} ({{v:COI.es.H2.rho}}) and Korean rises to {{v:COI.ko.H2.verdict}} ({{v:COI.ko.H2.rho}}), while Chinese stays {{v:COI.zh.H2.verdict}} ({{v:COI.zh.H2.rho}}). The pre-registered direction holds in every line; the strength of the evidence per language does not hold across specifications.

## 3.4 H3_IL_Shift: no net move between the channels in Spanish (ES FALSIFIED; ZH MARGINAL; KO UNDETERMINED)

The mean identity load hardly moved (Table 4, Figure 3). In Spanish Δ_L = {{v:H3.es.d}} (95% CI {{v:H3.es.ci}}); the interval lies inside ±{{v:eps}}, so H3 is **{{v:H3.es.verdict}}**: no shift beyond two mentions in 27 answers. In Chinese Δ_L = {{v:H3.zh.d}} ({{v:H3.zh.ci}}); the interval contains zero but reaches beyond −{{v:eps}}, so H3 is **{{v:H3.zh.verdict}}**. In Korean Δ_L = {{v:H3.ko.d}} ({{v:H3.ko.ci}}), on the same {{v:H3.ko.n}} units as H1, so H3 is **{{v:H3.ko.verdict}}**. Read without a verdict, the Korean interval excludes zero on the side of the category channel while the estimate stays inside the bound.

| | Spanish | Korean | Chinese |
|---|---:|---:|---:|
| n (as H1) | {{v:H3.es.n}} | {{v:H3.ko.n}} | {{v:H3.zh.n}} |
| Δ_L (IL in L − English IL) | **{{v:H3.es.d}}** | **{{v:H3.ko.d}}** | **{{v:H3.zh.d}}** |
| 95% CI | {{v:H3.es.ci}} | {{v:H3.ko.ci}} | {{v:H3.zh.ci}} |
| Category channel rate, English → L | {{v:H3.es.rate.cat.en}} → {{v:H3.es.rate.cat.l}} | {{v:H3.ko.rate.cat.en}} → {{v:H3.ko.rate.cat.l}} | {{v:H3.zh.rate.cat.en}} → {{v:H3.zh.rate.cat.l}} |
| Cultural channel rate, English → L | {{v:H3.es.rate.cult.en}} → {{v:H3.es.rate.cult.l}} | {{v:H3.ko.rate.cult.en}} → {{v:H3.ko.rate.cult.l}} | {{v:H3.zh.rate.cult.en}} → {{v:H3.zh.rate.cult.l}} |
| Verdict | {{v:H3.es.verdict}} | {{v:H3.ko.verdict}} | {{v:H3.zh.verdict}} |

: H3_IL_Shift per language with the mean channel rates (k ÷ n) over the eligible units, reported alongside (`tests.H3_IL_Shift_<language>`). ε = 2/27 ≈ {{v:eps}}.

![Mean difference in identity load between each language and English with its bootstrap interval, against the equivalence bound.](../../reports/figs/v65/paper/fig_03_shift.pdf){width=100%}

## 3.5 Channel rates: both channels move with the language (reported alongside H3)

The channel rates show why the balance held while the level moved (Figure 4). In Spanish both rates rose, the category rate by {{v:H3.es.rate.cat.diff}} and the cultural rate by {{v:H3.es.rate.cult.diff}}. In Korean both fell, by {{v:H3.ko.rate.cat.diff}} and {{v:H3.ko.rate.cult.diff}}, and in Chinese by {{v:H3.zh.rate.cat.diff}} and {{v:H3.zh.rate.cult.diff}}. The direction matches v0.62's level shift in recall Presence over all 112 units ({{v:V62.es.dL}} in Spanish, {{v:V62.ko.dL}} in Korean, {{v:V62.zh.dL}} in Chinese). In Korean the cultural rate fell further than the category rate, which is the move behind Korean's negative Δ_L; in Chinese the two falls were closer.

![Mean mention rate of the eligible units in the category and the cultural questions, English against each language.](../../reports/figs/v65/paper/fig_04_channels.pdf){width=100%}

## 3.6 Sensitivities

**H1 (Table 5, Figure 5).** No sensitivity line falsifies H1 or moves it to MARGINAL; every ρ_c is between {{v:DRIFT.zh.H1.rho}} and {{v:DRIFT.es.H1.rho}}. Verdicts move only through the floor of 45. Under S-COI ({{v:COI.es.units}} units) Spanish stays {{v:COI.es.H1.verdict}} (n = {{v:COI.es.H1.n}}, ρ_c = {{v:COI.es.H1.rho}}), Korean stays {{v:COI.ko.H1.verdict}} (n = {{v:COI.ko.H1.n}}) and Chinese becomes **{{v:COI.zh.H1.verdict}}** (n = {{v:COI.zh.H1.n}}, ρ_c = {{v:COI.zh.H1.rho}}); under the abstract rule of pre-registration §5.4 both Chinese verdicts are in the abstract. Under S-Drift every language falls below the floor and is {{v:DRIFT.es.H1.verdict}}: Spanish keeps {{v:DRIFT.es.frames.n}} of the 18 questions (n = {{v:DRIFT.es.H1.n}}), Korean {{v:DRIFT.ko.frames.n}} (n = {{v:DRIFT.ko.H1.n}}) and Chinese {{v:DRIFT.zh.frames.n}} (n = {{v:DRIFT.zh.H1.n}}), Chinese without cosmetics, as pre-registered. S-Count reproduces the primary H1 values exactly in each language, as expected with complete data (§2.2).

| Specification | Language | n | ρ_c | 95% CI | p | Verdict |
|---|---|---:|---:|---|---|---|
| Primary | Spanish | {{v:H1.es.n}} | {{v:H1.es.rho}} | {{v:H1.es.ci}} | {{v:H1.es.p}} | {{v:H1.es.verdict}} |
|  | Korean | {{v:H1.ko.n}} | {{v:H1.ko.rho}} | {{v:H1.ko.ci}} | {{v:H1.ko.p}} | {{v:H1.ko.verdict}} |
|  | Chinese | {{v:H1.zh.n}} | {{v:H1.zh.rho}} | {{v:H1.zh.ci}} | {{v:H1.zh.p}} | {{v:H1.zh.verdict}} |
| S-COI | Spanish | {{v:COI.es.H1.n}} | {{v:COI.es.H1.rho}} | {{v:COI.es.H1.ci}} | {{v:COI.es.H1.p}} | {{v:COI.es.H1.verdict}} |
|  | Korean | {{v:COI.ko.H1.n}} | {{v:COI.ko.H1.rho}} | {{v:COI.ko.H1.ci}} | {{v:COI.ko.H1.p}} | {{v:COI.ko.H1.verdict}} |
|  | Chinese | {{v:COI.zh.H1.n}} | {{v:COI.zh.H1.rho}} | {{v:COI.zh.H1.ci}} | {{v:COI.zh.H1.p}} | {{v:COI.zh.H1.verdict}} |
| S-Drift | Spanish | {{v:DRIFT.es.H1.n}} | {{v:DRIFT.es.H1.rho}} | {{v:DRIFT.es.H1.ci}} | {{v:DRIFT.es.H1.p}} | {{v:DRIFT.es.H1.verdict}} |
|  | Korean | {{v:DRIFT.ko.H1.n}} | {{v:DRIFT.ko.H1.rho}} | {{v:DRIFT.ko.H1.ci}} | {{v:DRIFT.ko.H1.p}} | {{v:DRIFT.ko.H1.verdict}} |
|  | Chinese | {{v:DRIFT.zh.H1.n}} | {{v:DRIFT.zh.H1.rho}} | {{v:DRIFT.zh.H1.ci}} | {{v:DRIFT.zh.H1.p}} | {{v:DRIFT.zh.H1.verdict}} |
| S-Count | Spanish | {{v:COUNT.es.H1.n}} | {{v:COUNT.es.H1.rho}} | {{v:COUNT.es.H1.ci}} | {{v:COUNT.es.H1.p}} | {{v:COUNT.es.H1.verdict}} |
|  | Korean | {{v:COUNT.ko.H1.n}} | {{v:COUNT.ko.H1.rho}} | {{v:COUNT.ko.H1.ci}} | {{v:COUNT.ko.H1.p}} | {{v:COUNT.ko.H1.verdict}} |
|  | Chinese | {{v:COUNT.zh.H1.n}} | {{v:COUNT.zh.H1.rho}} | {{v:COUNT.zh.H1.ci}} | {{v:COUNT.zh.H1.p}} | {{v:COUNT.zh.H1.verdict}} |
| S-Language | Spanish, Korean, Chinese | | | | | {{v:S-Language.es}} |
| S-Script | Chinese (Spanish, Korean: {{v:S-Script.es}}) | | | | | {{v:S-Script.zh}} |
| S-Alias | Korean, Chinese (Spanish: {{v:S-Alias.es}}) | | | | | {{v:S-Alias.ko}} |

: H1_IL_Order under each specification: eligible n, ρ_c, bootstrap 95% CI, one-sided permutation p and the verdict as written by the locked scorer (`sensitivities.<language>`).

![Within-category rank correlation of identity load with English under each specification, by language; hollow markers fall below the floor of 45 units.](../../reports/figs/v65/paper/fig_05_sensitivity.pdf){width=100%}

**H2 and H3 (Table 6).** Under S-COI, H2 is {{v:COI.es.H2.verdict}} in Spanish ({{v:COI.es.H2.rho}}, p = {{v:COI.es.H2.p_lo}}), {{v:COI.ko.H2.verdict}} in Korean ({{v:COI.ko.H2.rho}}, p = {{v:COI.ko.H2.p_lo}}) and {{v:COI.zh.H2.verdict}} in Chinese ({{v:COI.zh.H2.rho}}, p = {{v:COI.zh.H2.p_lo}}), against MARGINAL, MARGINAL and CONFIRMED in the primary run. H3 stays {{v:COI.es.H3.verdict}} in Spanish; Chinese H3 becomes {{v:COI.zh.H3.verdict}} with its H1 (n = {{v:COI.zh.H3.n}}). Under S-Drift every H3 line is below the floor. The Korean S-Drift estimate, {{v:DRIFT.ko.H3.d}} ({{v:DRIFT.ko.H3.ci}}), is the one line whose point value passes the bound, toward the category channel; it carries no verdict.

| Test | Specification | Language | n | Estimate (95% CI) | Verdict |
|---|---|---|---:|---|---|
| H2 | Primary | Spanish | {{v:H2.es.n}} | {{v:H2.es.rho}} (lower-tail p {{v:H2.es.p_lo}}) | {{v:H2.es.verdict}} |
|  |  | Korean | {{v:H2.ko.n}} | {{v:H2.ko.rho}} (lower-tail p {{v:H2.ko.p_lo}}) | {{v:H2.ko.verdict}} |
|  |  | Chinese | {{v:H2.zh.n}} | {{v:H2.zh.rho}} (lower-tail p {{v:H2.zh.p_lo}}) | {{v:H2.zh.verdict}} |
|  | S-COI | Spanish | {{v:COI.es.H2.n}} | {{v:COI.es.H2.rho}} (lower-tail p {{v:COI.es.H2.p_lo}}) | {{v:COI.es.H2.verdict}} |
|  |  | Korean | {{v:COI.ko.H2.n}} | {{v:COI.ko.H2.rho}} (lower-tail p {{v:COI.ko.H2.p_lo}}) | {{v:COI.ko.H2.verdict}} |
|  |  | Chinese | {{v:COI.zh.H2.n}} | {{v:COI.zh.H2.rho}} (lower-tail p {{v:COI.zh.H2.p_lo}}) | {{v:COI.zh.H2.verdict}} |
| H3 | Primary | Spanish | {{v:H3.es.n}} | {{v:H3.es.d}} ({{v:H3.es.ci}}) | {{v:H3.es.verdict}} |
|  |  | Korean | {{v:H3.ko.n}} | {{v:H3.ko.d}} ({{v:H3.ko.ci}}) | {{v:H3.ko.verdict}} |
|  |  | Chinese | {{v:H3.zh.n}} | {{v:H3.zh.d}} ({{v:H3.zh.ci}}) | {{v:H3.zh.verdict}} |
|  | S-COI | Spanish | {{v:COI.es.H3.n}} | {{v:COI.es.H3.d}} ({{v:COI.es.H3.ci}}) | {{v:COI.es.H3.verdict}} |
|  |  | Korean | {{v:COI.ko.H3.n}} | {{v:COI.ko.H3.d}} ({{v:COI.ko.H3.ci}}) | {{v:COI.ko.H3.verdict}} |
|  |  | Chinese | {{v:COI.zh.H3.n}} | {{v:COI.zh.H3.d}} ({{v:COI.zh.H3.ci}}) | {{v:COI.zh.H3.verdict}} |
|  | S-Drift | Spanish | {{v:DRIFT.es.H3.n}} | {{v:DRIFT.es.H3.d}} ({{v:DRIFT.es.H3.ci}}) | {{v:DRIFT.es.H3.verdict}} |
|  |  | Korean | {{v:DRIFT.ko.H3.n}} | {{v:DRIFT.ko.H3.d}} ({{v:DRIFT.ko.H3.ci}}) | {{v:DRIFT.ko.H3.verdict}} |
|  |  | Chinese | {{v:DRIFT.zh.H3.n}} | {{v:DRIFT.zh.H3.d}} ({{v:DRIFT.zh.H3.ci}}) | {{v:DRIFT.zh.H3.verdict}} |

: H2 (estimate ρ_partial, with its lower-tail permutation p) and H3 (estimate Δ_L, with its bootstrap 95% CI) under S-COI and S-Drift beside the primary lines (`sensitivities.<language>`). S-Drift and S-Count are not pre-registered for H2; S-Count is not pre-registered for H3.

**Not available.** The locked scorer does not wire v0.62's exclusion tables, so S-Language is NOT AVAILABLE in all three languages, S-Script in Chinese and S-Alias in Korean and Chinese; S-Script does not apply to Spanish and Korean, nor S-Alias to Spanish, which has no alias table. v0.62 wrote alias tables (`osf/v62/data/s_alias_ai`, `s_alias_off`), but v0.65's locked text did not fix their file names and the locked scorer does not read them, so the run reports these lines as locked (DEVIATIONS Entry 3). Any later use of them is a labelled post-hoc sensitivity. The questions kept by S-Drift were: Spanish {{v:DRIFT.es.frames}}; Korean {{v:DRIFT.ko.frames}}; Chinese {{v:DRIFT.zh.frames}}.

## 3.7 Descriptives and the exploratory analysis

The three languages agree with one another about as closely as each agrees with English (Table 7). Between pairs of languages (D2), ρ_c was {{v:D2.es-ko.rho}} for Spanish and Korean (n = {{v:D2.es-ko.n}}), {{v:D2.es-zh.rho}} for Spanish and Chinese (n = {{v:D2.es-zh.n}}) and {{v:D2.ko-zh.rho}} for Korean and Chinese (n = {{v:D2.ko-zh.n}}). The benchmark across time and panel (D3), between v0.37's IL-Direct on the six-model legacy panel at t₁ and English identity load on the three-model panel at t₄, was ρ_c = {{v:D3.rho}} (n = {{v:D3.n}}). The language values of H1 are of the same size as English identity load's own agreement across a change of panel and of time, which this study does not separate from language (limitation 4). The home-language descriptive (D4) is {{v:D4.status}}: v0.62 built no country column before its lock (v0.62 paper, Appendix A.5). On the v0.19 and v0.23 units, outside the construct, the exploratory E1 statistic was {{v:E1.es.rho}} in Spanish (n = {{v:E1.es.n}}), {{v:E1.ko.rho}} in Korean (n = {{v:E1.ko.n}}) and {{v:E1.zh.rho}} in Chinese (n = {{v:E1.zh.n}}).

| Descriptive or exploratory item | n | ρ_c |
|---|---:|---:|
| D2 Spanish--Korean | {{v:D2.es-ko.n}} | {{v:D2.es-ko.rho}} |
| D2 Spanish--Chinese | {{v:D2.es-zh.n}} | {{v:D2.es-zh.rho}} |
| D2 Korean--Chinese | {{v:D2.ko-zh.n}} | {{v:D2.ko-zh.rho}} |
| D3 English t₁ (legacy panel) against English t₄ | {{v:D3.n}} | {{v:D3.rho}} |
| E1 Spanish (headphones {{v:E1.es.cat.v0.19}}, spirits {{v:E1.es.cat.v0.23}}; CI {{v:E1.es.ci}}) | {{v:E1.es.n}} | {{v:E1.es.rho}} |
| E1 Korean (headphones {{v:E1.ko.cat.v0.19}}, spirits {{v:E1.ko.cat.v0.23}}; CI {{v:E1.ko.ci}}) | {{v:E1.ko.n}} | {{v:E1.ko.rho}} |
| E1 Chinese (headphones {{v:E1.zh.cat.v0.19}}, spirits {{v:E1.zh.cat.v0.23}}; CI {{v:E1.zh.ci}}) | {{v:E1.zh.n}} | {{v:E1.zh.rho}} |
| D4 home language | | {{v:D4.status}} |

: Descriptives D2--D4 and exploratory E1 (`descriptives`, `exploratory`); no verdicts. E1 permutation p < 0.001 in each language.

## 3.8 Summary of verdicts

Table 8 lists every pre-registered test with its verdict as written by the locked scorer.

| Test | Spanish | Korean | Chinese |
|---|---|---|---|
| H1_IL_Order (primary) | {{v:H1.es.verdict}} ({{v:H1.es.rho}}) | {{v:H1.ko.verdict}} (n {{v:H1.ko.n}}) | {{v:H1.zh.verdict}} ({{v:H1.zh.rho}}) |
| H2_IL_Moderates_Language | {{v:H2.es.verdict}} ({{v:H2.es.rho}}) | {{v:H2.ko.verdict}} ({{v:H2.ko.rho}}) | {{v:H2.zh.verdict}} ({{v:H2.zh.rho}}) |
| H3_IL_Shift | {{v:H3.es.verdict}} ({{v:H3.es.d}}) | {{v:H3.ko.verdict}} (n {{v:H3.ko.n}}) | {{v:H3.zh.verdict}} ({{v:H3.zh.d}}) |
| Joint reading (pre-registration §2.6) | {{v:joint}} | | |

: Verdicts as written by `score_v0_65.py --run` (`v65_verdicts.json`), with ρ_c for H1, ρ_partial for H2 and Δ_L for H3, or the eligible n where the floor of 45 decides. Bars: H1 ρ_c ≥ 0.50 with p < 0.05; H2 ρ_partial ≤ −0.30 with p < 0.05; H3 interval against ±2/27. Under S-COI, Chinese H1 is {{v:COI.zh.H1.verdict}}, Spanish H2 {{v:COI.es.H2.verdict}} and Korean H2 {{v:COI.ko.H2.verdict}} (§3.6).

# 4. Deviations

The deviations record holds four entries: Entry 0 in `osf/v65/anchor/DEVIATIONS.md`, written with draft r0 before the lock, and Entries 1--3 in `osf/v65/postlock/DEVIATIONS_continued_v0_65.md`, because the first file is pinned by the lock manifest. None changes a hypothesis, threshold, unit set, seed or scored verdict.

| Entry | Date | What it records | Used in |
|---|---|---|---|
| 0 | 12 Nov | Ex ante. Study number and base; what was read before the lock (no identity-load statistic on t₄'s answers; no v0.62 answer existed); the conflict-of-interest handling carried from v0.62; two changes made on synthetic data while drafting (ε from 1/27 to 2/27; the drop rule extended to every sensitivity of a language); items not done at r0 (S-Language, S-Script and S-Alias not wired). | §2.5, §2.6, §3.6 |
| 1 | 13 Nov | The lock ran at 10:00 US Central instead of about 6:45 because of a service outage. A record only. | §2.6 |
| 2 | 13 Nov | Entry 1 was first appended to the pinned file, which made the lock manifest fail to verify; it was moved to the continuation file and the pinned file restored. A record only. | §4 |
| 3 | 30 Nov | Ex ante, before the run: the 16 run inputs brought from v0.62's scoring commit with their SHA-256 values; S-Language, S-Script and S-Alias reported NOT AVAILABLE as locked, any later use labelled post hoc. | §2.6, §3.6 |

: DEVIATIONS Entries 0--3 (`osf/v65/anchor/DEVIATIONS.md`, `osf/v65/postlock/DEVIATIONS_continued_v0_65.md`).

# 5. Discussion

Asked in Spanish, Korean or Chinese, the three models surfaced the trio's brands through the cultural and the category questions in much the same proportions, brand by brand, as in English. Where a brand's English answers lean on "popular right now" and "iconic in popular culture", its answers in the other languages lean the same way. The correlations are high in all three languages, and of the same size as the agreement of English identity load with itself across a change of panel and of time (D3). The verdict rule confirms the order in Spanish and Chinese and leaves Korean undetermined by one unit; the Korean estimate is close to the other two, and its interval clears the confirmation bar, but the floor is a pre-registered rule and Korean is reported as undetermined. For identity load as the programme defines it, an English measurement is therefore a fair guide to the order of brands in these three languages, for these three categories and for questions that name no market.

The balance between the channels held as well. Spanish shows no shift beyond the bound, and the Chinese and Korean estimates are small. Both channels moved with the language: up in Spanish, down in Korean and Chinese, the same direction as v0.62's level shift in Presence. Since H3 found no large cultural shift, the dependence of H2 on H3 noted in the pre-registration has little room to act here.

H2 is the study's one directional claim, and its evidence is mixed. In every language and every line the sign is the predicted one: brands that English answers surface mainly through cultural questions keep less of their Presence outside English than their English Presence predicts. The size sits at the bar. The primary run confirms it in Chinese only, and removing four units moves Spanish and Korean in opposite directions. The direction is consistent; its strength in any one language is not settled by 51 units.

Two limits bear directly on these readings. The cultural questions translate less cleanly than the category questions, and S-Drift, which keeps only the equivalent ones, leaves every test below the floor; its correlations stay high, but carry no verdict. And Korean and Chinese mentions rest on v0.62's alias table, whose effect on identity load this run could not test, because S-Alias is not available.

# 6. Limitations

1. **The design varies the language alone.** v0.62 names no country, sends no system prompt and uses the same three US-developed models in every language. A difference between languages describes how these models answer in that language; it does not describe what users in any country receive, and it is no measured difference between collectivist and individualist cultures. No culture index is attached.
2. **Translation.** The cultural questions translate less cleanly than the category questions. On translation-equivalent questions only (S-Drift) every test falls below the floor, and Chinese cosmetics drops out. The translations were made by a model and checked by other models only, without native review (v0.62).
3. **Coding by language.** Korean and Chinese mentions rest on v0.62's alias table, mostly unconfirmed on brand sites before its lock; a brand under-counted in one channel and not the other would move its identity load. S-Alias, S-Script and S-Language are NOT AVAILABLE from the locked scorer (DEVIATIONS Entry 3).
4. **Time and language are confounded.** t₄ was collected in mid-November 2026 and v0.62 on 25 November 2026. D3 shows English identity load's own stability across time and panel, which is of the same size as the language agreement.
5. **Small trio, one panel.** {{v:n_trio}} units, three models and three runs. Eligibility left Korean one unit below the floor of 45, and S-COI and S-Drift fall below it in several languages.
6. **Identity load is defined on the trio.** v0.19 and v0.23 enter only as exploratory E1.
7. **H2 is not independent of H3,** and its sign prediction is this study's own hypothesis; no earlier result predicts it. Its verdicts change under S-COI.
8. **Items not computed.** The home-language descriptive (D4) is NOT AVAILABLE; the optional list of the ten units with the largest change in identity load per language (pre-registration §5.5) is not computed by the locked scorer and is not reported.
9. **No buyer persona,** as in v0.62: every question is asked without a description of the asker.

# 7. Future Research and Open Items

This version of the paper leaves out S-Alias and S-Script, which can be computed from v0.62's alias-off tables as labelled post-hoc sensitivities, as Entry 3 allows; they would show how much of the Korean and Chinese identity load rests on aliases. A wave whose questions name a market would separate language from market, which v0.62 kept apart by design. The scored English t₅ wave would separate time from language. A home-language descriptive needs a country-of-origin column built from cited sources before a lock. H2 in particular needs more units: a wave with more brands per category, or more runs per channel, would show whether the negative partial correlation holds at strength in every language.

# Declarations {-}

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-analyses the answers that v0.62 collected in Spanish, Korean and Chinese, beside the English answers of the t₄ wave, against brand registries fixed in earlier phases (v0.19--v0.23; its confirmatory tests use v0.20--v0.22); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Two items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands, through Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment); these relationships were characterized in the source phase as non-competitive, with no brand-level overlap, and as imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, used here only in an exploratory analysis, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. One of the three languages is Korean, and South Korea is Samsung Electronics' home market: answers in Korean, as in any language, may name Samsung-group brands that are not registry units; such names are never coded or scored, because coding counts only the registry units. The conflict-of-interest screen of v0.62 (v0.62 DEVIATIONS Entry 0, Part F) found further ties. Cheil Worldwide, a marketing company of the Samsung group in which Samsung Electronics holds 28.43%, or its agency Iris has done advertising, public-relations or search-marketing work for five registry brands: Chevrolet (for GM Korea, 2017), BMW (UK consumer public relations, 2018), Bentley (experiential agency of record in the Americas from 2021), Jack Daniel's (UK digital agency from 2022, since replaced) and Eucerin (search marketing for Beiersdorf from 2024). Four of them (Chevrolet, BMW, Bentley and Eucerin) are units of this study's confirmatory tests and Jack Daniel's of its exploratory analysis; as in v0.62, all five are kept in every analysis, and every confirmatory result is also reported without the four trio brands (sensitivity S-COI, {{v:COI.es.units}} units); under it the Chinese primary test is undetermined (§3.6). Samsung Electronics supplies semiconductors to Tesla under a contract running from 2025 to 2033, and Samsung SDI supplies batteries to Hyundai under an agreement of 2023; like the supply relationships of record, these are non-competitive and impose no restriction on the registries. Hotel Shilla, a Samsung affiliate, operates duty-free shops that sell brands of several registry categories among many others. The analysis is fully automated against the locked registries and v0.62's locked coding, and the pre-registration was locked and deposited before the first v0.62 call. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

## Funding {-}

Self-funded.

## Ethics {-}

Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## Data and code availability {-}

The locked pre-registration with its scorer, deviations record (Entry 0) and anchor file is deposited at OSF (osf.io/ec6wh), `v65/prereg` and `v65/anchor`. The verdict file (`osf/v65/outputs/v65_verdicts.json`), the run-inputs record (`osf/v65/postlock/RUN_INPUTS_v0_65.sha256`) and DEVIATIONS Entries 1--3 are deposited at OSF, `v65/outputs` and `v65/postlock`, and are in the repository (github.com/thirdsystem-aias/aias, tag `v0.65-scored`); this paper and its two-page brief are in `v65/paper`. The language data are v0.62's coded tables (OSF `ec6wh`, `v62`) and the English comparator is t₄'s coded tables at the tag `v0.42-scoring-locked` (OSF `ec6wh`, `v42`). The paper's values file, its provenance record and the figure scripts are in `papers/v0_65/` and `scripts/`.

# References {-}

González Castro, P. U. (2026a). *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval*. SSRN 6659000.

González Castro, P. U. (2026b). *Substrate Pre-Screening, Independent Moderator Pathway, and Phantom Brand Persistence Phase B Extension* (AIAS Methodology v1.6). SSRN 6816340.

González Castro, P. U. (2026c). *AI Availability as a Third Measurable Layer of Brand Availability: Five-Substrate Empirical Anchoring of the AIAS™ Presence Measurement Protocol --- Synthesis under Locked v1.6 Methodology* (AIAS 1.0). SSRN 6817841.

González Castro, P. U. (2026d). *Presence and Consistency: A Two-Component Measurement of AI Availability. The AIAS™ 2.0 Synthesis*. OSF `ec6wh/aias_2_0`.

González Castro, P. U. (2026e). *Tri-System Brand Growth: The AI Mediation Layer*. MSI Working Paper, Report No. 26-132. Marketing Science Institute.

Qi, J., Fernández, R., & Bisazza, A. (2023). Cross-lingual consistency of factual knowledge in multilingual language models. In *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing* (pp. 10650--10666). Association for Computational Linguistics.

Romaniuk, J., & Sharp, B. (2016). *How Brands Grow: Part 2*. Oxford University Press.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.

Programme records cited by version (OSF `ec6wh`; github.com/thirdsystem-aias/aias): the omnibus registries and phase papers of v0.19 (audiophile headphones, SSRN 6809182), v0.20 (skincare, SSRN 6811441), v0.21 (cosmetics, SSRN 6815378), v0.22 (automotive, SSRN 6829118) and v0.23 (premium spirits, SSRN 6834298); v0.37, the per-brand identity-load moderator IL-Direct (OSF `ec6wh/v37`); the English t₄ wave v0.42 (pre-registration `v0.42-prereg-r1`, OSF `ec6wh/v42`), whose coded tables are the English comparator; and the non-English wave v0.62 (pre-registration `v0.62-prereg-r1`, OSF `ec6wh/v62`; paper r2, 25 November 2026), whose coded tables, coder, statistics and parameters this study uses.
