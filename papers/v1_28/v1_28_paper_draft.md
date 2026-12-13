---
title: "Identity Load and Coverage in AI Answers about Brands in Eight Industries"
subtitle: "A Pre-Registered Follow-Up with New Coverage Answers (AIAS™ Methodology v1.28)"
date: "13 December 2026"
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

{\LARGE \textbf{Identity Load and Coverage in AI Answers\\ about Brands in Eight Industries}}\\[8pt]

{\large A Pre-Registered Follow-Up with New Coverage Answers\\ (AIAS™ Methodology v1.28)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.28-prereg-r1} (commit \texttt{70122c54}), locked on 5 December 2026,\\
deposited on OSF (\texttt{ec6wh}, \texttt{methodology/v1\_28/}) before the first collection call\\[4pt]
Collection: 6 December 2026, 06:08 to 08:34 UTC; scored once the same day, after one stopped attempt\\
Cue-type sensitivity rows corrected on 13 December 2026 (DEVIATIONS Entry 3)\\

\end{center}
\end{titlepage}

# Abstract {-}

Coverage (Cov\*) measures across how many of a category's buying situations AI answers name a brand. A pre-registered re-analysis (AIAS Methodology v1.19) could not test whether brands that AI names mostly in cultural rather than category questions, brands with a high identity load, are named across fewer buying situations: only 26 eligible brands were rated, below the floor of 45. This follow-up asked new Coverage questions about the brands of eight US service, retail and fashion industries whose identity load can be computed from archived two-channel answers (v0.44): 112 brand-free situation questions and 8 control questions, asked three times to each of three models (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon); 1,080 of 1,080 calls were answered, at a cost of \$24.84 (\$24.94 with the pre-lock situation check). The pre-registration was locked, and its text deposited on OSF, before the first collection call.

Of 115 identity-load-eligible brands, 91, spread over all eight industries, were rated on Cov\*. The within-industry rank correlation of identity load with Cov\* was $\rho_w$ = 0.050 (permutation p = 0.672; bootstrap 95% interval −0.176 to 0.260), inside the pre-registered null band, so the primary test is **FALSIFIED**: identity load, measured under v0.44's channel labels, did not moderate Coverage in these eight industries. With Presence held constant the partial correlation was 0.028 (p = 0.813), a **CLEAN NULL**. The cue-type test, which predicted that high-identity-load brands lean towards "with whom" and "how feeling" situations, found a correlation in the opposite direction, $\rho_w$ = −0.281 (p = 0.017), short of the 0.30 band: **MARGINAL**. Pooled with v1.19's 26 brands (n = 117; not blind, because those brands' inputs were public) the primary is also FALSIFIED. Every verdict carries the pre-registered label "conditional on v1.26's FALSIFIED study verdict (Coverage wording and retest)". Of the sensitivity analyses, only leaving out the clothing industry moves the primary, to MARGINAL. The cue-type test does not hold up: re-run on each variant's own units (DEVIATIONS Entry 3), it becomes CONFIRMED_REVERSED without clothing and CONFIRMED_REVERSED without luxury fashion (also in the pooled set), and FALSIFIED in the pooled set without the units with a disclosed tie. The first scoring run stopped at a parity gate on a column name; the fix was recorded and deposited before the single completed run (DEVIATIONS Entry 2).

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; category entry points; large language models; Coverage; identity load; null result

**JEL codes:** M31; L86, L15, D83, M37

**Paper status:** Pre-registered confirmatory study with a new collection (tag `v1.28-prereg-r1`, locked before the first collection call and deposited on OSF); scored once after one stopped attempt (DEVIATIONS Entry 2); the cue-type rows of five sensitivities corrected once after scoring (Entry 3); deviations in `osf/methodology/v1_28/anchor/DEVIATIONS.md` (Entries 0 and 1) and `postlock/DEVIATIONS_continued_v1_28.md` (Entries 2 and 3). Part of the AIAS measurement programme.

# 1. Introduction

AI Availability, the discoverability and representation of a brand in the outputs of large language models (LLMs), has been proposed as a third measurable layer of brand availability (González Castro, 2026, SSRN 6659000), beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010; Romaniuk & Sharp, 2016). The AIAS programme builds its components one at a time: Presence (whether and how often models name a brand), Consistency (whether the models of a panel agree), and Coverage. Coverage Paper A (Methodology v1.12) fixed 14 brand-free buying situations, or category entry points (CEPs; Romaniuk & Sharp, 2016), per category, two for each of seven cue types, and defined Cov\*: within each model, the number of situations a brand's mentions touch against the number expected if the brand were named without regard to the situation, given its number of mentions.

Identity load is the programme's measure of how far AI names a brand for cultural rather than functional reasons. In categories whose general questions come in two channels, category questions ("best", "recommended by experts", "highest quality") and cultural questions ("popular right now", "iconic or storied identity in popular culture"), a brand's identity load is the share of cultural answers naming it minus the share of category answers naming it. v1.19's hypothesis H35 asks whether culture-led brands are named across fewer buying situations: if AI knows such a brand for what it signals rather than for the jobs it does, it should name it in fewer situations, a negative correlation of identity load with Cov\*.

Methodology v1.19 pre-registered that test on Paper A's answers and could not run it: Paper A rated only 26 brands of its two-channel categories that were also identity-load eligible, below the pre-registered floor of 45 units (v0.37's power floor), so all three identity-load tests were UNDETERMINED. Coverage was the binding constraint: no re-analysis of Paper A's answers could rate more than 27 such brands (v1.25). This study (v1.28) therefore collects **new Coverage answers** about the 159 brands of the eight industries of v0.44, whose two-channel general answers from the same three models already exist, and runs v1.19's locked test, unchanged except for two stated changes, on the brands that are both eligible and rated. Because the Coverage answers did not exist when the study was locked, the primary test is confirmatory; v1.19's 26 brands (the trio registries v0.20 to v0.22, with identity load from their t4 wave, v0.42), whose inputs are public, enter only a pooled secondary test labelled "not blind".

The study reports every pre-registered test, including those that went against the hypothesis, with every sensitivity analysis and data-quality check, and the problem that stopped the first scoring run (§2.6).

# 2. Pre-registered design

## 2.1 Units and inputs

The units are the 159 brands of v0.44's eight registries: car insurance (INS), hotel chains (HOT), grocery store chains (GRO), fast-food chains (QSR), clothing and department store chains (APR), pharmacies (PHA), convenience store and gas station chains (CVF) and luxury fashion brands (FAS). A company present in two industries is two units, as in v0.44.

**Identity load** is computed, as v1.19 §6.2 defines it, from v0.44's archived general answers of the same three models (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon; recorded as panel N3), three runs, collected on 24 November 2026: $\text{IL}_b = k_{b,\text{cult}}/n_{\text{cult}} - k_{b,\text{cat}}/n_{\text{cat}}$, where $k$ counts the answered calls of a channel that name brand $b$ and $n$ the answered calls of that channel in $b$'s industry. The category channel is v0.44's three category questions (best; recommended by experts or reviewers; highest quality or most reliable); the cultural channel is its three cultural questions (popular right now; the most loyal customers; iconic or storied identity in popular culture). One cultural question ("most loyal customers") is not one of the programme's earlier cultural templates; a pre-registered sensitivity drops it. A brand is eligible when it is named in some but not all of these answers ($0 < \hat\pi_b < 1$).

**Coverage** is Paper A's Cov\*, computed by Paper A's code, unchanged, on the new answers: a brand is rated when the panel's Coverage answers name it at least 14 times and at least two of the three models name it. Mentions are coded by v0.44's certified coder, unchanged. **Presence** $P$ is Paper A's $P_{N3}$, from v0.44's recognition and general answers. The **excess situation profile** is v1.19's: for each cue type, the observed share of a brand's mentions in that cue type's situations minus the share expected under situation-blind naming.

Two changes from v1.19 were stated before the lock. **C1:** identity load and $\hat\pi$ are computed as exact fractions and converted to a double once, because v1.19's floating-point arithmetic can rank brands with exactly equal identity loads apart; v1.19's arithmetic is reported beside every test (S-IL-float). C1 was chosen after v1.19's result was known; on v1.19's own inputs it changes the rank of 2 of the 26 paired units. **C2:** an industry with fewer than 5 rated, eligible units leaves the test; the test is UNDETERMINED below 45 units or with fewer than 3 such industries.

## 2.2 New Coverage collection

Fourteen buying situations per industry, two for each cue type (why, when, where, while, with whom, with what, how feeling), were drafted under Paper A's rules (one first-person sentence of at most 20 words, no brand, retailer or segment label, and no Presence frame), each followed by the question sentence "Which {noun} in the US would you suggest? Name several.", with one control question per industry (the question sentence alone): 120 probes. The sentence departs from Paper A's "Which {noun} brands would you suggest? Name several brands." in two ways: it adds the market cue "in the US" (the registries are US chains, and v0.44's identity-load questions carried the same cue), and it closes with "Name several." because v0.44's nouns name companies and chains. Neither form was tested by Paper A or by v1.26 (Limitation 10). Before the lock the probes had no alias match against any of the 159 brands' aliases (MC_BrandFree), and a check by a model of a second provider (15 calls in two rounds, \$0.10, before the lock) passed after the failing situations were redrafted. Each probe was asked three times to each model with provider default settings and a 16,384-token cap: 1,080 calls (1,008 situation and 72 control calls), 360 per model. The hard cost cap was \$100.

## 2.3 Tests

All four tests (Table 1) are computed by v1.19's locked function `h35()`, imported unchanged with its seeds. Permutation p-values permute, within industry, the partner of identity load (Cov\* or the excess share) in the primary and cue-type tests, and identity load itself in the partial (10,000 draws, two-sided). $\alpha$ = 0.05 per test with no multiplicity correction (programme convention). A within-industry bootstrap 95% interval (10,000 draws) is reported beside each correlation as a descriptive; it never changes a verdict.

Table: Pre-registered tests (pre-registration §5). $\rho_w$: Spearman correlation of centred within-industry ranks.

| Test | Tier | Statistic | Rule |
|:------------------|:-----------|:------------------------------|:----------------------------------------|
| H35_IL_Coverage | primary (confirmatory) | $\rho_w$(IL, Cov\*) on the new units | CONFIRMED: $\rho_w \leq -0.30$, $p < .05$ (CONFIRMED_REVERSED if positive); FALSIFIED: $|\rho_w| < 0.15$; MARGINAL otherwise; UNDETERMINED below 45 units or 3 industries |
| H35_IL_Robust | secondary | partial $\rho$ of IL and Cov\* given $P$ | partial band CONFIRMED / MIDDLE / NULL ($|\cdot| \geq 0.30$ with $p < .05$ / between / $< 0.15$); a FALSIFIED primary with a NULL partial is a CLEAN NULL; a MARGINAL primary makes the cell MARGINAL |
| H35_IL_CueType | secondary | $\rho_w$(IL, excess in with whom + how feeling) | as the primary, with the predicted sign positive |
| H35 pooled | secondary, not blind | the primary on the new units plus v1.19's trio units | as the primary; categories: three trio categories and eight industries |

The study's prediction, recorded before any answer existed and carried from v1.19, was that the primary would lean MARGINAL or FALSIFIED; no lean was recorded for the cue-type test. The pre-registration fixed the wording of a FALSIFIED primary: "Identity load, measured under v0.44's channel labels, did not moderate Coverage in these eight industries." It is not a general null for identity load.

**Labels.** Labels are attached mechanically to every verdict and never change one. Because v1.26, the programme's study of Coverage question wording and retest, had been scored before this study, its study verdict is read from its locked verdict file; it was FALSIFIED, so every verdict here carries the label "conditional on v1.26's FALSIFIED study verdict (Coverage wording and retest)". The other labels (two-model panel; identity load below its reliability floor) did not apply: no model was dropped, and identity load was reliable (§3.5).

## 2.4 Sensitivity analyses and checks

Sensitivity analyses run through the same `h35()` and never change a verdict: **S-COI**, without the twelve units with a disclosed tie (Declarations; DEVIATIONS Entry 0; for the pooled test also the four trio tie brands Eucerin, Chevrolet, BMW and Bentley); **S-Floor6**, Cov\* rated at a floor of 6 mentions; **S-LOCO**, leaving out one industry at a time (eight variants; eleven for the pooled test); **S-IL-noq5**, identity load without the "most loyal customers" question; **S-IL-float**, v1.19's floating-point identity load; **S-Cov-ties**, near-equal Cov\* values tied; **S-Alias**, without common-word brand names (for example Progressive, Travelers, Subway, Gap, Coach) more than 25% of whose case-sensitive matches begin a sentence of prose; and, for the pooled test only, **S-Q**, the trio part on the coding that reads typographic apostrophes. S-IL-N3 and S-Replacement apply only if a model is dropped or replaced; none was.

The data-quality checks are those of pre-registration §6.1. One is a gate: an industry that fails **MC_Situation** (Paper A's rule: mean $J_{\text{within}} - J_{\text{between}} \geq 0.10$ and mean $J_{\text{between}} \leq 0.60$, where $J$ is the Jaccard overlap of the brands named in two answers) leaves every test. **MC_IL_Reliability** computes identity load per run and steps the mean between-run $\rho_w$ up to three runs (Spearman-Brown); below 0.50 every verdict would be labelled not interpretable. The rest are reported as flags.

## 2.5 Order of lock, collection and scoring

The pre-registration was locked on commit `70122c54` (Saturday 5 December 2026, 13:30 CT) and tagged `v1.28-prereg-r1`; its pre-registration and lock manifest (the SHA-256 of all 37 locked files) were deposited on OSF (`ec6wh`, `methodology/v1_28/`) on 5 December 2026, 28 files in all. The locked scorer and kit, the dry runs and the four imported files are pinned by the manifest's hashes but were not deposited; the anchor record matched the 28 deposited files to the tagged commit before the first collection call. The collection ran in the pre-registered main window on Sunday 6 December 2026, from 06:08 to 08:34 UTC (first call started, last call finished): 1,080 of 1,080 calls answered, the served model equal to the requested one on 1,080 calls, no guard stop, \$24.84 billed on the calls and \$24.94 with the pre-lock situation check (15 calls in two rounds, \$0.10, outside the 1,080). The raw answers (SHA-256 `b1b0496b`…) were committed before scoring. No identity-load value, channel split or correlation for a v0.44 brand was computed before the scoring run (pre-registration §7, §11). All parity gates passed in the completed run, among them G-P2 (v1.19's 51 eligible and 26 paired trio units reproduced), G-P3 ($\hat\pi$ of the 159 v0.44 units equal to v0.44's published values) and G-P5 (Paper A's Cov\* reproduced for its 112 units).

## 2.6 Deviations

Four dated entries exist; none changes a hypothesis, statistic, band, floor, seed or registered unit, or a registered verdict.

**Entry 0 (ex ante, before the lock).** The conflict-of-interest screen of the 159 units. It found twelve units with a disclosed agency tie, which S-COI removes, and supply or partnership relationships that are disclosed and kept (Declarations).

**Entry 1 (ex ante, at the lock).** The provider of Gemini 4 Argon announced that the model would be shut down on 15 December 2026, with requests routed to another model. On the author's approval at the lock, both collection windows were moved to close before that date (main window 6 to 9 December, fallback 10 to 14 December, UTC). Nothing else in the design changed. The collection used the main window.

**Entry 2 (after the collection; the scoring run).** The first scoring run started at 09:07 UTC on 6 December (commit `47bc97d`), wrote its exactly-once record and stopped at parity gate G-P3 with a `KeyError`: the scorer read v0.44's published unit table by a column named `substrate`, but that table names the column `industry` (same eight codes, 159 rows). The dry runs had tested G-P3 only on synthetic rows. No gate result, Cov\*, identity load, correlation or verdict was written or printed; the attempt's record is kept unchanged in `outputs_attempt1_20261206/`. Under the pre-registration's rule (a failed gate stops the run; the fix is a dated DEVIATIONS entry first; never a silent re-run), the entry was written, its fix approved by the author, and the entry deposited on OSF before a second run. The locked scorer was left byte-identical; a separate wrapper (`score_v1_28_entry2.py`, SHA-256 `3b46f07e`…) checks the locked scorer's hash, imports it unchanged and supplies the `industry` value as `substrate` to the locked gate, whose rule (159 units, tolerance $10^{-12}$) is unchanged. Its synthetic tests (10, all passing) and a structure-only check of every input (288 checks passed, no value computed) preceded the run. The completed run started at 2026-12-06 21:06 UTC on the same raw file (commit `0dc3efe`; Python 3.14.4, numpy 2.4.4, scipy 1.17.1); its record names Entry 2. This is the run reported here. The stopped attempt was the first contact with the data, so the reported run is the second; its in-memory steps (coding, the panel decision and v0.44's identity-load counts for the gate) were not kept, and its log holds only the traceback.

**Entry 3 (after the scoring; a correction).** An independent check of the first draft of this paper found that the locked scorer applied five sensitivities (S-COI, S-Floor6, S-Cov-ties, S-LOCO and S-Alias) to the Cov\* input only, so their cue-type rows ran on the registered units (§3.4). On the author's approval of 13 December 2026, a separate script (`correction_entry3_v1_28.py`, SHA-256 `1d4e5494`…) checked the locked scorer's hash, imported it unchanged and re-ran those cue-type rows once, from 21:29 to 21:36 UTC on 13 December (commit `778878a`), with the locked seeds and no seed of its own. A marker written before the run prevents a second run. The locked scorer, the verdict file and the unit table were not changed. The output (`postlock/correction_entry3_v1_28.json`, SHA-256 `8198d876`…) is the source of the corrected rows in §3.4 and Figure 4.

# 3. Results

All three models stayed on the panel (0 dropped, none replaced), every industry passed MC_Situation (0 failed), and 97 of the 159 new units were rated on Cov\*. Of the 115 identity-load-eligible units, 91 were also rated, in all eight industries (Table 2), well above the floor of 45.

Table: Units in the test and the situation check, by industry. $n$: rated and identity-load eligible. MC_Situation passes at $J_{\text{within}} - J_{\text{between}} \geq 0.10$ and $J_{\text{between}} \leq 0.60$. Registry share: share of the 126 situation answers per industry that name at least one registry brand.

| Industry | $n$ | $J_{\text{within}} - J_{\text{between}}$ | $J_{\text{between}}$ | Registry share |
|:----------------------------|---:|---:|---:|---:|
| Car insurance (INS) | 10 | 0.297 | 0.510 | 1.000 |
| Hotel chains (HOT) | 10 | 0.405 | 0.423 | 1.000 |
| Grocery chains (GRO) | 6 | 0.414 | 0.416 | 1.000 |
| Fast food (QSR) | 14 | 0.510 | 0.331 | 1.000 |
| Clothing and department stores (APR) | 14 | 0.357 | 0.425 | 1.000 |
| Pharmacies (PHA) | 11 | 0.269 | 0.570 | 1.000 |
| Convenience and fuel (CVF) | 11 | 0.370 | 0.467 | 1.000 |
| Luxury fashion (FAS) | 15 | 0.465 | 0.215 | 0.960 |
| **Total** | **91** | | | |

## 3.1 Primary test (H35_IL_Coverage)

Across the 91 brands, the within-industry rank correlation of identity load with Cov\* was $\rho_w$ = 0.050, with a two-sided permutation p of 0.672 (Figure 1). The estimate lies inside the null band ($|\rho_w| < 0.15$), so H35_IL_Coverage is **FALSIFIED** under the pre-registered rule. In the pre-registered wording: identity load, measured under v0.44's channel labels, did not moderate Coverage in these eight industries. The bootstrap 95% interval, −0.176 to 0.260, excludes the predicted value of $-0.30$ and every value below it, but it reaches beyond $\pm 0.15$ on both sides, so the data do not rule out a weak association in either direction.

![Centred within-industry ranks of identity load (horizontal) and Cov\* (vertical) for the brands in the primary test, coloured by industry.](../../reports/figs/v128/chart_01_il_cov_ranks.pdf){#fig:primary width=100%}

## 3.2 Holding Presence constant (H35_IL_Robust)

If Presence drove both measures, a raw null could mask an association beneath it. With Presence held constant, the partial correlation of identity load with Cov\* was 0.028 (p = 0.813; bootstrap 95% interval −0.197 to 0.245), in the NULL band. With the FALSIFIED primary, H35_IL_Robust's cell is a **CLEAN NULL** (Figure 2).

![The primary and the partial rank correlation with their bootstrap 95% intervals, against the null band and the confirmation band.](../../reports/figs/v128/chart_02_estimates_bands.pdf){#fig:robust width=100%}

## 3.3 Cue-type test (H35_IL_CueType)

v1.19 predicted that culture-led brands would lean towards social and emotional situations ("with whom", "how feeling"). The correlation of identity load with the brand's excess share in those four situations was $\rho_w$ = −0.281 (p = 0.017, n = 91; Figure 3): negative, against the predicted sign, and below 0.30 in size, so H35_IL_CueType is **MARGINAL**. The p-value is below 0.05, but under the locked bands a correlation between 0.15 and 0.30 in size is MARGINAL whatever its p. This secondary result is reported as it fell; it was not predicted in this direction and is not interpreted as a finding. Its sensitivities are in §3.4; they show that it does not hold up.

![Centred within-industry ranks of identity load and of the excess share in the with-whom and how-feeling situations.](../../reports/figs/v128/chart_03_il_cue_ranks.pdf){#fig:cue width=100%}

## 3.4 Sensitivity analyses and the pooled test

The verdict file records each sensitivity analysis as its three verdict words and its number of units; it does not record their correlations, so none is reported here. For the primary test and the H35_IL_Robust cell, every variant but one returns the registered words (Figure 4), FALSIFIED and CLEAN NULL, for S-COI (n = 81), S-Floor6 (n = 104), S-Cov-ties (n = 91; MC_CovTies found 0 exactly equal and 0 near-equal pairs, so it equals the primary), S-IL-float (n = 91; C1 changed no verdict), S-IL-noq5 (n = 90) and seven of the eight S-LOCO variants. Leaving out clothing and department stores (S-LOCO-APR, n = 77) moves the primary to **MARGINAL** and so, by the matrix, the robust cell to MARGINAL. So the null in the primary depends in part on one industry: without it the estimate leaves the null band, without reaching the 0.30 band with p < 0.05; its direction is not in the verdict file. S-Alias removed no new unit: among the ten common-word brands the largest share of prose-initial matches was 10.0% (Farmers Insurance), below the 25% threshold, so the scorer recorded no separate new-unit variant; the pooled S-Alias equals the pooled test.

**The cue-type column of the sensitivities (DEVIATIONS Entry 3).** The locked scorer applied S-COI, S-Floor6, S-Cov-ties, S-LOCO and S-Alias to the Cov\* input only. It did not remove the variant's units from the cue-type test, so under those variants the test ran on the registered units, and the cue-type words that the verdict file gives for them repeat the registered test. The pre-registration says that each test is also run without one category at a time and without the tie units, so those rows were not the ones it specifies. Entry 3 re-ran the cue-type rows of these five variants once, through the locked scorer and its seeds, with each variant's units applied to every input of the test: the units a variant removes leave identity load, Presence and the excess profiles, and S-Floor6, which lowers the rating floor, adds units. Its parity check passed: the rebuilt inputs reproduce the registered test and the scoring run's recorded words exactly. The primary and the robust cell are not affected, and S-IL-float and S-IL-noq5, which replace identity load for every test, needed no correction. Four of the 27 corrected rows change their word. Without clothing and department stores the cue-type correlation is $\rho_w$ = −0.302 (n = 77, p = 0.017), **CONFIRMED_REVERSED**; without luxury fashion, −0.442 (n = 76, p = 0.0001), **CONFIRMED_REVERSED**. In the pooled set without luxury fashion it is −0.351 (n = 102, p = 0.0010), **CONFIRMED_REVERSED**, and without the units with a disclosed tie it is −0.133 (n = 104, p = 0.253), **FALSIFIED**. The other 23 rows stay MARGINAL. So the cue-type result doesn't hold up: the correlation against the prediction gets stronger without clothing or luxury fashion, and it's gone in the pooled set without the units with a disclosed tie. The verdict file stays the record of the scoring run (pre-registration §8); the corrected rows are reported beside it, and Figure 4 outlines them.

**Pooled test (not blind).** On the 117 units of the new set and v1.19's trio, labelled "not blind: 26 of its units have public inputs", the primary is **FALSIFIED**, the robust cell CLEAN NULL and the cue-type test MARGINAL. For the primary and the robust cell, every pooled sensitivity returns the same words except S-LOCO-APR (n = 103), where the primary is MARGINAL; leaving out a trio category (v0.20, v0.21, v0.22) and the S-Q coding change no word. The pooled cue-type rows are in the corrected column above. The pooled verdict is reported beside the primary and never stands in for it; the two agree. The pooled test also mixes four differences between its parts (question wording, coder, the time between identity-load and Coverage answers, and the cultural question q5; pre-registration §12).

![Verdict words of the three tests under each sensitivity analysis, for the new units and for the pooled set, with the number of units. Outlined cue-type cells are the corrected rows of DEVIATIONS Entry 3 (each variant's own units); every other cell is as in the verdict file.](../../reports/figs/v128/chart_04_verdict_grid.pdf){#fig:sens width=100%}

## 3.5 Data-quality checks

All eight industries passed MC_Situation with room (Table 2; Figure 5): the situations changed which brands were named. Identity load was stable across v0.44's three runs: the between-run correlations were 0.919, 0.883 and 0.909 (mean 0.904), 0.966 stepped up to three runs, far above the floor of 0.50, so no verdict carries the reliability label. MC_Complete was 100.0% (1,080 of 1,080 answered). No answer ended at the token cap (MC_Truncation 0.0%, 0.0% and 0.0% for Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon). MC_RegistryShare was 0.960 in luxury fashion and 1.000 in the other seven industries (flag below 0.50). MC_NamingRate, the correlation of Cov\* with the brand's naming rate on the 97 rated new units, was −0.056, near zero (a label only, no gate). MC_OddChar flagged 0 answers. The alias audit (MC_Alias) is in the verdict file; it changes no code.

![Paper A's situation check per industry (left) and the agreement of identity load between v0.44's runs (right), with the pre-registered thresholds.](../../reports/figs/v128/chart_05_checks.pdf){#fig:checks width=100%}

# 4. Discussion

v1.19 left the identity-load question open for lack of rated brands. With new Coverage answers, 91 brands in eight industries and a reliable identity-load measure, the pre-registered test ran and fell in the null band, as the study's own lean expected: in these industries, brands that the models name more in cultural than in category questions were not, on this test, named across fewer buying situations. The primary null survives holding Presence constant (a clean null), the conflict-of-interest exclusions, a lower rating floor, v1.19's own arithmetic, the removal of the one cultural question not taken from the programme's templates, and the addition of v1.19's trio brands.

Two results keep the null from being read as strong evidence of no association. First, the bootstrap interval runs from −0.176 to 0.260: it excludes the predicted moderate negative correlation but not a weak one of either sign, and the pre-registration's own simulations, at 60 and 79 units with a true correlation of about $-0.2$, returned FALSIFIED in 5 and 6 of 10 worlds (this study has 91 units). Second, leaving out clothing and department stores moves the primary out of the null band, so the result is not uniform across industries. The cue-type correlation ran against its prediction (culture-led brands leaned, if anything, away from social and emotional situations); it is MARGINAL, a secondary test, and would need its own pre-registered test before any reading. Its sensitivities do not hold it steady: it is CONFIRMED_REVERSED without clothing or without luxury fashion and FALSIFIED in the pooled set without the units with a disclosed tie (§3.4).

The finding is scoped by its measurement. Identity load here is v0.44's channel contrast in service, retail and luxury-fashion industries, where v0.44 itself judged the programme's identity-load cells specific to beauty and premium goods. The result says that this contrast, reliable as it is across runs, does not predict Coverage in these industries; it does not show that cultural identity is irrelevant to the situations in which AI names a brand.

# 5. Limitations

1. **Construct scope.** Identity load was validated on the programme's two-channel trio (skincare, cosmetics, automotive); MC_IL_Reliability shows that it is stable in the new industries; it doesn't show that it measures the same thing there. One cultural question differs from the trio's templates (S-IL-noq5 checks it).
2. **Coverage in new industries.** Paper A's separability gate was not re-run for these industries; MC_Situation and MC_NamingRate check the instrument there. v0.44's coder counts no hotel sub-brand, so hotel answers that list sub-brands name no registry unit.
3. **Time gap.** Identity load comes from answers of 24 November 2026, Coverage from answers of 6 December 2026.
4. **Situation sets.** The 112 situations were drafted by one procedure, with a model from the same provider as one panel model (Claude Fable 5.2), and checked by one model from the same provider as another (GPT-6 Astra), with no human check. One situation in car insurance uses the words "farm" and "country", which appear in three registry names; it was kept under the pre-registered rule.
5. **Power.** At 91 units a FALSIFIED is weak evidence of no effect; the bootstrap interval is reported beside it.
6. **Conditional label.** Every verdict carries the label "conditional on v1.26's FALSIFIED study verdict (Coverage wording and retest)": the Coverage instrument's wording-and-retest study returned FALSIFIED as its study verdict. The label records that dependence; it changes no verdict here.
7. **Sensitivity detail.** The verdict file records the sensitivity analyses as verdict words and unit counts only, so the size and direction of the S-LOCO-APR shift in the primary are not in the verdict file; this paper reports only the scored words. For the cue-type column the verdict file's rows for five variants repeat the registered test, because the locked scorer did not remove the variants' units from it; DEVIATIONS Entry 3 re-ran those rows once, and §3.4 and Figure 4 give the corrected rows. The corrected cue-type result does not hold up, and Entry 3 re-ran no test of the primary or of the H35_IL_Robust cell.
8. **Scoring.** The first scoring run stopped at a gate and the reported run is the second contact with the data (DEVIATIONS Entry 2); the stopped run wrote no statistic, and the fix changed only the column name read by one gate. The cue-type rows of five sensitivities were corrected after the scoring (Entry 3).
9. US English, one market, one condition (S0); no multiplicity correction (programme convention).
10. **Question wording.** The question sentence departs from Paper A's in two ways (the market cue "in the US"; "Name several." for "Name several brands."). Neither form was tested by Paper A or by v1.26, which tests wording and left the market cue for a later study.

# 6. Future research

A test of identity load in the categories where it was validated needs more rated trio brands, which needs more situations per cue type or more runs in a new Coverage collection there. The industry dependence seen in S-LOCO-APR and the sign of the cue-type correlation can be pre-registered as tests of their own on a new collection; neither should be read from these data.

# Declarations {-}

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study collects new answers about the brand registries of v0.44 (eight industries, fixed in that phase) and re-analyses archived answers about those registries and about the v0.20 to v0.22 registries; it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply to the omnibus registries. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' \$16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. No v0.19 or v0.23 unit enters any v1.28 test; the v0.19 and v0.23 items are kept so that this declaration matches the Coverage record of v1.12, v1.19 and v1.26. For the v0.44 registries, the source phase's screen (v0.44 DEVIATIONS Entry 0) found no registry brand owned by a Samsung-group company; it checked the owners named by the registry sources against a list of Samsung-group companies and brands and did not open an ownership filing for each brand. Items of record: in the pharmacy registry, Samsung Bioepis, a Samsung affiliate, supplies private-label biosimilars to subsidiaries of the companies behind two registry units, Cordavis (CVS Caremark, CVS Health; unit CVS Pharmacy) and Quallent (Express Scripts; unit Express Scripts). Following the handling of the supply relationships disclosed in v0.22, this relationship is characterized as non-competitive with no brand-level overlap, and no operational restriction on registry composition was imposed. Two other pharmacy units belong to retailers (Walmart, Costco) that also sell Samsung products. Samsung affiliates operate in three of the eight industries outside the US market (insurance: Samsung Fire & Marine and Samsung Life; hotels: Hotel Shilla; fashion: Samsung C&T); none of their brands is in the registries, and whether their stores sell any registry brand was not screened by the source phase. Whether Cheil Worldwide, a Samsung-affiliated advertising company, serves any v0.44 registry brand was not screened by the source phase (client lists are not public). A screen of the 159 v0.44 registry units for this study, by the method of v0.62 DEVIATIONS Entry 0, Part F (v1.28 DEVIATIONS Entry 0, December 3, 2026), found no ownership tie and found agency work for eleven registry brands (twelve units, because Kroger is a unit in grocery and in pharmacy) by Cheil Worldwide or by Iris or McKinney, agencies of the Cheil network (years from dated reports where one exists, otherwise from a third-party client list read on December 3, 2026): Nationwide (McKinney, 2009 to about 2016; Cheil acquired McKinney in 2012), Choice Hotels (McKinney, 2018 to 2024), IHG Hotels & Resorts (Iris, from 2008, listed as current on a third-party client list read on December 3, 2026), Kroger (McKinney, from 2008, listed as current on the same list), Starbucks (Iris, creative agency for Europe, the Middle East and Africa, 2017 to 2023), Dunkin' (Cheil Worldwide, Korea, 2012), Burger King (Cheil Worldwide, Korea, 2015 and 2017), Subway (McKinney, 2011 to 2012, around Cheil's acquisition of McKinney in August 2012), Domino's (Iris, UK, 2014 to 2017), Popeyes (McKinney, US creative agency of record from 2023 to July 2026) and Pizza Hut (Iris, UK, appointed in 2018 and listed to 2024). These are agency relationships, not ownership. While searching for agency work, the screen also met supply or partnership relationships with three registry companies, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics America supplied smartphones for 740,000 Walmart store associates (2021); Whisk, acquired by Samsung Next in 2019 and now Samsung Food, added The Kroger Co. to its recipe-shopping service (2020); and Samsung hospitality televisions equip a hotel of IHG Hotels & Resorts (2026). No search for supply relationships was run, so this list is not exhaustive. The Shilla Duty Free, operated by Hotel Shilla, runs a Chanel boutique at Incheon International Airport; a retail channel is disclosed and not treated as a tie. Searches on December 5, 2026 for the Korean distributor or operator of each of the 40 fashion and apparel registry brands named no Samsung affiliate; The Shilla Duty Free lists several of these brands for sale, a retail channel disclosed and not treated as a tie. This screen did not search every registry brand with every agency of the Cheil network, so it is not exhaustive. Industries in which Samsung Electronics competes, or whose US companies are its device and network customers (telecom, media and streaming), were not selected for v0.44, nor were pharmaceutical manufacturers, among which a Samsung affiliate markets biosimilars. Acquisition, coding, and scoring are fully automated against the locked registries; the pre-registration was locked and deposited before any v1.28 call; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

The pre-registration's check of the situation questions (15 calls in two rounds, \$0.10, by a model outside the panel that read the situations and no panel answer) came before the lock; its answers are not part of this study's data.

## Financial interests {-}

Apart from the employment declared above, when this paper was written the author held no shares, paid position or patent in any entity whose interests the results could affect; he plans to form a company, Third System, that would offer paid brand diagnostics based on the AIAS measure from 2027.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. The study analyses answers that large language models gave under their public interfaces.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## Data and code availability {-}

The locked pre-registration, its lock manifest, the deviation log's anchor file, the probes and the pre-lock records (`prereg/`, `anchor/`; 28 files, deposited on 5 December 2026 before the first collection call), the raw answers, collection log and availability record, the scorer with its tests and the dry runs (`data/`, `scripts/`, `tests/`, `dryrun/`), the coded mention tables, the verdict file, the unit table, the exactly-once record and the alias audit (`outputs/`, `data/coded/`), and the stopped attempt's record (`outputs_attempt1_20261206/`) are deposited at OSF (osf.io/ec6wh), `methodology/v1_28/`. The continued deviation log (Entries 2 and 3), Entry 2's wrapper and structure check, and Entry 3's correction script, tests, result file and run-once marker are in `postlock/` of the same folder. This paper, with the scripts that fill it, is in `paper/`, and its figures, with their builder, are in `figures/`. v0.44's identity-load answers are in v0.44's deposit (`v44/`), Paper A's in `methodology/v1_12/`, and v1.19's in `methodology/v1_19/`. The pre-registered code is in the programme's GitHub repository (github.com/thirdsystem-aias/aias) at tag `v1.28-prereg-r1`.

# References {-}

González Castro, P. U. (2026). *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval*. SSRN 6659000.

González Castro, P. U. (2026). *Coverage of Buying Situations in AI Answers about Brands: Instrument, Cross-Category Baseline and Separability Gate for a Third Component of AI Availability (AIAS™ Methodology v1.12)*. Third System, <https://thirdsystem.ai/studies/v1-12/>; OSF, <https://osf.io/ec6wh/> (methodology/v1_12/paper).

González Castro, P. U. (2026). *Situation Sampling, Phantom Brands, Identity Load and Brand Profiles in AI Coverage Answers: A Pre-Registered Confirmatory Re-Analysis of Coverage Paper A (AIAS™ Methodology v1.19)*. OSF, <https://osf.io/ec6wh/> (methodology/v1_19).

Methodology chain: v1.2 (SSRN 6761698), v1.3 (SSRN 6797679), v1.4 (SSRN 6799479), v1.5 (SSRN 6810758), v1.6 (SSRN 6816340), v1.7 (SSRN 6878818).

Romaniuk, J., & Sharp, B. (2016). *How Brands Grow: Part 2*. Oxford University Press.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.

Programme records cited by version, as the locked pre-registration names them (OSF `ec6wh`; github.com/thirdsystem-aias/aias): the omnibus registries of v0.19 (audiophile headphones, SSRN 6809182), v0.20 (skincare, SSRN 6811441), v0.21 (cosmetics, SSRN 6815378), v0.22 (automotive, SSRN 6829118) and v0.23 (premium spirits, SSRN 6834298); the $t_4$ wave of the trio, v0.42; the eight-industry registries and answers of v0.44; the identity-load power floor of v0.37; the count of Coverage-rated two-channel brands of v1.25; the Coverage wording and retest study v1.26; and the conflict-of-interest screen of v0.62 (DEVIATIONS Entry 0, Part F). HARMAN press release, Business Wire, September 23, 2025, <https://www.businesswire.com/news/home/20250923135384/en/HARMAN-Completes-Sound-United-Acquisition-to-Expand-Premium-Audio-Leadership>.
