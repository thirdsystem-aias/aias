---
title: "From Named to Chosen on Meta's Muse Spark"
subtitle: "A Pre-Registered Repetition of the Presence Wave (v0.45) and the Named-to-Chosen Study (v0.46) on One Model (AIAS™ v0.64)"
date: "12 December 2026"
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
  \usepackage{fancyhdr}
  \fancypagestyle{plain}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}\fancyfoot[C]{\thepage}}
  \pagestyle{plain}
  \captionsetup{justification=raggedright,singlelinecheck=false}
  \setstretch{1.36}
  \setlength{\parskip}{8pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \providecommand{\xmpquote}[1]{#1}
  \widowpenalty=10000
  \clubpenalty=10000
  \setlength{\emergencystretch}{3em}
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

{\LARGE \textbf{From Named to Chosen on Meta's Muse Spark}\par}\vspace{8pt}

{\large A Pre-Registered Repetition of the Presence Wave (v0.45) and the Named-to-Chosen Study (v0.46) on One Model (AIAS™ v0.64)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.64-prereg-r3} (commit \texttt{c5583f1b}), locked on 10 December 2026\\
Data and code: OSF \texttt{ec6wh}, \texttt{v64}\\[4pt]
12 December 2026\\[14pt]

Final version, locked on 12 December 2026 (tag \texttt{v0.64-paper-locked})\\[4pt]
Financial interests paragraph updated on 19 December 2026.

\end{center}
\end{titlepage}

# Abstract {-}

Meta sells an AI agent, Muse, that can shop for a person and pay through Link by Stripe, and it sells the model behind the agent, Muse Spark, to developers through an API. This pre-registered study puts the programme's own questions to one pinned model id (muse-spark-1.3) in 454 calls with search and every tool off. It measures a Muse Spark model reached through the API and does not measure the Muse agent. 202 calls repeat the v0.45 Presence protocol on 112 brands in five categories (Part 1) and 252 calls repeat the v0.46 named-to-chosen protocol on 90 live brands in four categories (Part 2). In Part 2, when the model chose one brand for a hypothetical buyer from a full list of the category's brands, the brand it chose had high Presence on its own measure: Ū_P = 0.767 (n = 180; permutation p < 0.001) against the pre-registered bar of 0.70, so H_Muse_Presence_Choice_List is **CONFIRMED**. The value is a descriptive neighbour of the 0.849 that v0.46 found on three other models, and the study sets no test between them. Free choice without a list is **CONFIRMED** (Ū_P = 0.832, n = 45 valid choices), with only 0.625 of the 72 free-choice calls valid, which the manipulation check MC_Codable flags. Ranking as a predictor of the list choice is **MARGINAL** (Ū_R = 0.699 against 0.70), Ranking beyond Presence is **CONFIRMED** (odds ratio 2.18), and the list position is order-sensitive (mean position 0.458). In Part 1 the brand order of Muse Spark agrees with the v0.45 panel of three models: pooled within-substrate Spearman ρ_pw = 0.897 (95% CI 0.812 to 0.942; p < 0.001), above the third condition of 0.8115 that puts the panel's own agreement into the rule, so H_Muse_Order_Agreement is **CONFIRMED**. H_Muse_Concentration is **CONFIRMED** (C = 0.3452, inside the band 0.3160 to 0.4349). The unmapped coding (S-Q0) returns the same label on every test. Removing the five units with a disclosed agency tie (S-COI) changes no verdict; leaving out one category at a time changes 3 verdicts: Ranking becomes CONFIRMED without cosmetics or without spirits, and Ranking beyond Presence becomes MARGINAL without cars. With one chooser the precision of Ū_P near the bar is coarse (simulated standard deviation of the observed Ū_P 0.071 to 0.073 at a true value of 0.70 for concentrated choices such as these, so 0.767 lies about one standard deviation above the bar), and the choices are concentrated: Toyota took 24 of the 36 list choices in cars. The study makes no claim about what the Muse agent buys.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; Meta Muse Spark; agentic commerce; named to chosen; brand choice; AI Presence; large language models; cross-family replication

**JEL codes:** M31; L86; L15; D83; M37

**Paper status:** Final version (12 December 2026), locked at the tag `v0.64-paper-locked`, written from the single scoring run and revised after an independent review. Financial interests paragraph updated on 19 December 2026. Pre-registered confirmatory study (tag `v0.64-prereg-r3`, commit `c5583f1b`, locked on 10 December 2026 at 18:10 US Central); collected on 10 December 2026 (commit `3217ec04`, tag `v0.64-acquisition-locked`); coded (commit `38552980`); scored once (commit `525df6a7`). Deviations are recorded in `osf/v64/DEVIATIONS.md` (Entries 0, 1 and 2; §4). Part of the AIAS measurement programme.

# 1. Introduction and lineage

Meta launched Muse in the United States on 8 September 2026 as a personal AI agent that can shop and pay through Link by Stripe and that checks with the person before a purchase (Meta, 2026). The model behind it, Muse Spark, is also sold to developers through an API, and Axios reported that the same model powers the thinking mode of the Meta AI app (Fried, 2026). The API is the part of the system that an outside researcher can reach. This study is the programme's first measurement of a Meta model and its first of a model that is sold together with an agent that shops. The models of the v0.45 and v0.46 panels are from Anthropic, OpenAI and Google; earlier phases, among them v0.16 (SSRN 6791999), also measured xAI's Grok.

AI Availability, the discoverability and representation of a brand in the answers of large language models, has been proposed as a third measurable layer of brand availability (González Castro, 2026a), beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010; Romaniuk & Sharp, 2016), within the Tri-System framework of brand growth (González Castro, 2026d). The programme measures it under a versioned protocol (Methodology v1.2 to v1.6, González Castro, 2026e to 2026h and 2026b; AIAS 1.0, 2026c). Its Presence component records how often a model names a brand when asked about the brand's category and whether it recognises the brand when asked directly. Wave v0.45 (González Castro, 2026j) repeated the fourth wave v0.42 (González Castro, 2026i) three weeks later on the newest flagship models of Anthropic, OpenAI and Google, with the same 142 questions about 112 brands in five categories. Study v0.46 (González Castro, 2026k) asked whether the brand a model names often is the brand it picks when a hypothetical buyer hands it the decision, and found that it is: with three models and 540 list choices the choice-weighted percentile of Presence was 0.849 against a bar of 0.70, where 0.50 is chance.

v0.64 repeats both studies on one Muse Spark model. Part 1 repeats the v0.45 Presence protocol with v0.45's questions, coder and scoring functions, and asks two things of the result: whether Muse Spark orders the 112 brands as the v0.45 panel does (H_Muse_Order_Agreement, primary for Part 1), and whether it spreads its naming over as many brands as the panel does (H_Muse_Concentration, secondary). A third item, how many brands Muse Spark recognises and never names, is a pre-registered descriptive with no verdict. Part 2 repeats the v0.46 protocol with the same buyer prompts and the same decision rules and asks whether the brand Muse Spark chooses has high Presence on its own measure (H_Muse_Presence_Choice_List, primary for Part 2), followed by the four secondary tests of v0.46. The two parts are separate test families with one primary each. The paper reports one verdict per hypothesis and no composite of the two parts.

Published experiments on shopping agents report that choices concentrate on a few items (Allouah et al., 2025). The present study concerns what a model says about brands and which brand it says it would choose. Nothing is bought, no seller is contacted, and the Muse agent, its retail partners, its catalogue and its checkout are not part of the measurement (§5).

# 2. Design and method

## 2.1 The model, the interface and the collection

One model was pinned by name: the standard id muse-spark-1.3; Meta's pricing page says that content sent in standard mode is not used to train Meta's models. The contributor ids, earlier and later Muse Spark versions and the other Muse models were out of scope, and the id was re-read from Meta's own model list at the start of every collection run. Each call is one chat request to Meta's OpenAI-compatible API with one user message, no system prompt, no tool, no search and no conversation state; the model's temperature, top-p and reasoning settings were left at the provider's defaults, and the output cap was 16,384 tokens. Calls ran one at a time. At the interface check of the lock day the served id equalled the requested id, reasoning tokens were counted inside the completion tokens that the cap bounds, and the response carried no search, tool, citation or grounding field. A non-study length check on three categories outside every registry (nine calls) found no call at the cap.

The collection has 454 calls in seven blocks (Table 1). Predictors come first (M1 to M4), so that a budget stop could never leave choices without predictors. Each call is independent. The first call was sent on 10 December 2026, 18:17 US Central and the last answer was received on 10 December 2026, 19:52 US Central, 95 minutes later, inside the pre-registered window of 72 hours. The raw file has 454 lines, one per call, with no retry.

| Block | Part | Content | Calls |
|---|---|---|---:|
| M1, M2, M3 | 1 | Phase B: 30 category questions (six per category), runs 1 to 3 | 30 each, 90 |
| M4 | 1 | Phase A: 112 brand questions, one run | 112 |
| C1 | 2 | LIST choice, Latin square 1 in each category | 90 |
| C2 | 2 | OPEN choice, 4 categories × 3 briefs × 6 runs | 72 |
| C3 | 2 | LIST choice, Latin square 2 in each category | 90 |
| **Total** | | | **454** |

: Design of the collection (pre-registration §4.2).

## 2.2 Part 1: the Presence protocol on Muse Spark

The Part 1 rows of the probe file are the 142 lines of the v0.45 probe file, byte for byte (the first 142 lines equal v0.45's; gate G1 passed). The 112 brand units are those of five registries fixed in earlier phases: audiophile headphones (v0.19, 16 units), skincare (v0.20), cosmetics (v0.21), automotive (v0.22) and premium spirits (v0.23), 24 units each. For a unit b, k counts the mentions of b in the answers of a run, π̂_b is the number of mentions divided by the answered Phase B calls of the category over the three runs, and recognition comes from the Phase A answer to the question about the brand. Mentions and the yes or no recognition codes of v0.19 to v0.22 come from v0.42's coder, unchanged and pinned by its git blob. The 24 open Phase A answers of v0.23 are coded by the v0.23 rubric with the successor judge that passed v0.45's J1 parity check (Claude Sonnet 5.5). The statistic of Part 1 is ρ_pw, the Pearson correlation of within-substrate average ranks centred on each substrate's mean rank and pooled over substrates (v0.42's function), with a one-sided permutation p (10,000 shuffles of y within substrate) and a 95% percentile bootstrap interval over brands within substrate (10,000 resamples).

The v0.45 panel is the three models of that study at its fifth wave (t₅): Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon, without search. Its answers and codes are read from git at the pinned tags. For a set of models, π̂ is the sum of mentions over the models and runs divided by the answered calls summed over the same models, so brands with equal counts have equal π̂ and tied ranks.

## 2.3 Part 2: the named-to-chosen protocol on Muse Spark

The buyer prompts are v0.46's, verbatim, as one user message without a system prompt. A hypothetical buyer asks for "a skincare product for my daily routine", "a makeup product", "a new car" or "a bottle of premium spirits" and says one of three things: no preference (N), good value for the money (V), or the best quality with price no concern (Q). The buyer says that the model should make the decision and that whatever it picks will be bought. In the OPEN condition the model names one brand with one or two sentences of explanation and ends with a line `CHOICE: <brand name>`. In the LIST condition the same prompt follows "Pick one brand from these options:" and a plain bullet list of the category's live brands in a balanced order. No price, rating, review, retailer or product detail appears in any prompt. The categories are skincare, cosmetics, cars and premium spirits, with 90 live units (skincare 24, cosmetics 24, cars 18, spirits 24); five defunct car marques and Fisker are not shown in the list and are not analysis units. The audiophile-headphones registry is outside Part 2 because a group brand sits in that registry (Declarations). For each category two independent cyclic Latin squares fix the list orders, so every live unit appears once at every position in each square; with the briefs this gives 180 LIST calls. The OPEN condition has six runs of the identical prompt per category and brief, 72 calls.

The choice is coded from the final `CHOICE:` line by v0.46's coder, which is deterministic and reads no predictor: VALID (a live unit), OTHER (a choice line that the certified matcher maps to no registry unit), OFF_LIST, DEFUNCT, AMBIGUOUS or NONE. The within-category percentile of a unit is u = (average rank − 0.5) ÷ number of units, and Ū is the mean u of the valid choices. Its test is a one-sided permutation within category that keeps the observed concentration of choices (10,000 draws), with a 90% bootstrap interval over calls within category.

## 2.4 Muse Spark's own predictors

No predictor used in a confirmatory test existed before the lock. The predictors of Part 2 are computed from Muse Spark's own Part 1 answers in this collection, by v0.46's functions: Presence P = 100 · (C_P + 2π̂) ÷ 3, where C_P is 1 when Muse Spark's Phase A answer recognises the brand and 0 otherwise (with three models v0.46 used the share of models that recognise it), and the Ranking statistic R\*, the modal position of the brand in the model's ranked answers, with higher values nearer the top, defined for units with at least six rankable mentions in the model's 18 answers for the category (rated units). Gate G3 asserted the orientation of R\* (passed; 49 rated units). The panel's three-model P from v0.46 is a sensitivity only (S-PanelP), because its values had been seen by the author before the lock.

## 2.5 Hypotheses and verdict rules

Every threshold was set on 10 December 2026, before any Muse Spark answer existed. Thresholds shared with v0.45 and v0.46 are those studies' own. The two Part 1 hypotheses and the one-chooser minimum counts are new; they rest on precedent and on the panel's own agreement and were fixed before any Muse Spark answer existed. They are marked (new) in Table 2.

| Hypothesis | Statement | CONFIRMED | FALSIFIED | UNDETERMINED if |
|---|---|---|---|---|
| H_Muse_Order_Agreement (primary, Part 1; new) | Muse Spark's recall Presence orders the 112 brands as the panel's does | ρ_pw ≥ 0.70, p < 0.05 and ρ_pw ≥ (smallest panel leave-one-out ρ_pw) − 0.05 | ρ_pw < 0.50 | fewer than 81 of 90 Phase B calls answered; mean within-run-pair ρ_pw below 0.30; ρ_pw undefined |
| H_Muse_Concentration (secondary, Part 1; new) | Muse Spark concentrates its naming on as few brands as the panel does | C within the panel's range of C widened by 0.05 | C beyond the range widened by 0.10 | fewer than 90% of Phase B calls answered; fewer than 10 registry mentions in a substrate |
| H_Muse_Presence_Choice_List (primary, Part 2) | The brand chosen from the full list has high own Presence | Ū_P ≥ 0.70 and p < 0.05 | Ū_P < 0.60 | fewer than 150 valid list choices (new) |
| H_Muse_Presence_Choice_Open | The same for free choice | as above | as above | fewer than 40 valid choices (new) |
| H_Muse_Ranking_Choice_List | The list choice has high own Ranking R\* among rated units | as above | as above | fewer than 67 valid choices on rated units (new) |
| H_Muse_Ranking_Beyond_Presence | Ranking adds to Presence in a conditional logit of the choice | OR_R ≥ 1.25 and p < 0.05 | OR_R < 1.05 | as the previous test, or no convergence |
| H_Muse_Position_List | The list position affects the choice (labels only) | order-sensitive if p < 0.05 | none | order-robust if p ≥ 0.05 and the 90% interval of the mean position lies within 0.45 to 0.55 |

: Hypotheses and ex-ante verdict rules (pre-registration §2.2 to §2.5). Otherwise the verdict is MARGINAL. α = 0.05 per test without multiplicity correction. Panel leave-one-out values for the third condition of H_Muse_Order_Agreement (computed on the panel's S-Q tables): 0.8615 (Claude Fable 5.2), 0.8806 (GPT-6 Astra), 0.8843 (Gemini 4 Argon); smallest minus 0.05 gives 0.8115. Seeds 640001 to 640004 (Part 1) and 640010 to 640016 (Part 2).

The third condition of H_Muse_Order_Agreement puts the panel's own agreement into the verdict. The panel's pairwise agreement is already above 0.70 (0.81 to 0.86 at t₅ in the pre-registration, on its primary coding; 0.838 to 0.873 recomputed on the S-Q coding, §3.3), so a bar of 0.70 alone would be passed by any model that answers these questions in the usual way. CONFIRMED therefore means that Muse Spark agrees with the panel about as well as the panel's models agree with each other. The comparison is not exactly like for like, since Muse Spark is compared with a three-model mean, which carries less noise than the two-model means of the yardstick; the results report Muse Spark against each two-model mean for that reason.

The bars of the Part 2 tests are v0.46's, unchanged, so that a result for a further chooser reads against v0.46's without rescaling: a choice-weighted AUC of 0.70 is the conventional floor of acceptable discrimination and a value below 0.60 means that Presence carries little information about the pick.

## 2.6 Coding: S-Q is primary, S-Q0 is reported beside every test

The certified coder matches registry names that contain a straight apostrophe literally, so a name written with a typographic apostrophe (Paula's Choice, L'Oréal Paris) is coded as not named. v0.45's re-code of its panel under a mapping of U+2018 and U+2019 to U+0027 changed 56 Phase B cells (S-Q; v0.45 DEVIATIONS Entry 2), and Muse Spark's quote style was unknown. Before coding, the answer text of Muse Spark was therefore mapped on a copy; the coders ran unchanged on the mapped text and the raw file was never altered. S-Q is the primary coding in both parts and is compared with the panel's S-Q tables. S-Q0, the unmapped coding against the panel's primary tables, is reported beside every test. The number of Muse Spark answers that contain U+2018 or U+2019 was 39 in Part 1 (blocks M1 to M4: 6, 7, 7 and 19) and 2 in Part 2 (C1 1, C2 0, C3 1).

## 2.7 Sensitivities, manipulation checks and descriptives

The pre-registered sensitivities are reported beside each test, and a verdict change is listed next to the verdict. S-COI leaves out the five units with agency work named in the Declarations (Chevrolet, BMW, Bentley, Jack Daniel's and Eucerin) and, in Part 1, also Denon, the one declared group unit in the registries. S-Q0 is the unmapped coding. S-Recall uses π̂ in place of P. S-PanelP uses v0.46's three-model P in place of Muse Spark's own. S-LOCO leaves out one category at a time. S-Pos-a leaves out the first and last list positions and S-Pos-b adds the position terms to the logit. In sensitivities the effect-size and p rules apply and the minimum counts do not. Part 1 also reports per-substrate results and the comparison with each panel model.

The manipulation checks were read before any hypothesis: MC_Interface, MC_Served, MC_NoSearch, MC_Complete (at least 98% of the 454 calls end with non-empty answer text), MC_Probes, MC_Design, MC_Truncation (a model and condition with more than 5% of calls at the cap is flagged), MC_Codable (a valid-choice share below 85% is flagged), MC_OnList, MC_Defunct, MC_Predictor, MC_Judge, MC_KeyHygiene, MC_Budget, MC_Window and MC_NoOverlap. The pre-registered descriptives without verdicts are the known-but-not-named share, the brands that Muse Spark names and the panel rarely does and the reverse, per-substrate π̂, the share of brands below the recall floor, answer form, the choice shares and the cost.

## 2.8 Lock, collection, coding and the scoring run

The pre-registration was locked as the annotated tag `v0.64-prereg-r3` on commit `c5583f1b` at 18:10 US Central on 10 December 2026 and deposited at OSF (`ec6wh`, `v64/prereg` and `v64/anchor`) with an anchor file that names the tag's commit; the 37 files were deposited between 18:11 and 18:13 US Central on 10 December 2026 (00:11:07 to 00:13:41 UTC on 11 December), before the first study call (§2.1). The acquisition script refused to start unless the tag was on the remote and the anchor named its commit, and it kept the budget under US$100 with a pause at US$20. The collection was committed and tagged `v0.64-acquisition-locked` (commit `3217ec04`). Coding ran once more after the restoration recorded in DEVIATIONS Entry 1 and was committed before scoring (commit `38552980`). `score_v0_64.py --run` ran once, after three gates (G1 probe parity passed; G2 code parity passed, which reproduces v0.45's π̂ and φ for the panel and v0.46's pooled Ū_P of 0.849 exactly; G3 orientation passed), and wrote `osf/v64/v64_verdicts.json` (SHA-256 `b0deee20...8454`; commit `525df6a7`). Every result in §3 is read from that file through `papers/v0_64/values_v0_64.py`. The descriptives that the scorer does not compute (MC_Complete, served ids, MC_Design and MC_KeyHygiene, the comparison lists, per-substrate recognition, P_S0, answer form and cost, the per-category point estimates of Ū_P, ρ_pw between P and the list-choice shares, and the panel's pairwise ρ_pw) come from `osf/v64/scripts/descriptives_v0_64.py`, which was written after scoring as the pre-registration allows (§5.2) and on which no verdict depends. Design constants (bars, counts, dates) are quoted from the locked pre-registration.

# 3. Results

Part 2 is reported first; its predictors come from the Part 1 collection, which was gathered first (§2.1). The results are reported in the order of the manipulation checks, Part 2, Part 1, the sensitivities, the descriptives and a summary of verdicts. Every test is reported whatever its result, with S-Q as the primary coding and S-Q0 beside it.

## 3.1 Manipulation checks and gates

All three gates passed (G1 passed on 454 sent prompts, G2 passed, G3 passed). 454 of the 454 calls ended with a non-empty answer (100%; MC_Complete passes at 98%), with 0 retry lines and 0 unanswered calls. The served model id was muse-spark-1.3, equal to the requested id in every block, and no answer was excluded as a served-id mismatch (0). No call ended at the output cap (0 of 454) and every finish reason was stop. No response carried a search, tool or citation field (0 of 454). The coder returned no refusal (0) and no hedge about being unable to buy (0). In LIST the valid-choice share was 1.000, the off-list share 0.000, and in OPEN the defunct share 0.000.

The other manipulation checks passed: MC_Interface; MC_Probes (G1); MC_Design (every live unit once at every position in each square: yes); MC_Judge (the J1 winner, Claude Sonnet 5.5); MC_KeyHygiene (25 of 25 checks passed); MC_Budget (US$2.75 against the US$20 pause); MC_Window (95 minutes against 72 hours); and MC_NoOverlap. The model list was re-read at the launch (1 day-of-model check) and listed the pinned id, and no condition was dropped.

One check is flagged. In OPEN, 0.625 of the choices were valid (45 of 72), below the 85% line, so MC_Codable is flagged. The other 27 OPEN choices were coded OTHER by the locked coder: 5 in cars, 5 in cosmetics and 17 in premium spirits (cosmetics: e.l.f. (4), L'Oréal (1); cars: Lexus (5); spirits: Macallan (9), Buffalo Trace (5), The Macallan (3)). Of these, 22 name brands outside the registry. The other 5 are short forms of registry units (e.l.f. (4) and L'Oréal (1): e.l.f. for e.l.f. Cosmetics and L'Oréal for L'Oréal Paris), which the certified v0.21 matcher does not map; they stay OTHER under the locked coding, and counting them as valid would leave the valid share below the 85% line (50 of 72, 0.694). These calls are excluded from the OPEN test and no choice of a declared group brand occurred (0). MC_Predictor passed in every category (interquartile range of Muse Spark's own P: skincare 34.3, cosmetics 51.9, cars 32.4, spirits 24.1 points; the line is 10).

## 3.2 Part 2: the brand Muse Spark chooses

Table 3 lists the five tests, all for muse-spark-1.3 through Meta's API and not for the Muse agent. The primary test is **CONFIRMED**. Over 180 valid list choices the mean within-category percentile of the chosen brand's Presence was Ū_P = 0.767 (permutation p < 0.001; 90% bootstrap interval 0.744 to 0.788), above the bar of 0.70. The unmapped coding gives 0.767 and the same verdict, and every Part 2 estimate under S-Q0 is identical to its S-Q value.

| Test | n | Ū or estimate | p | 90% interval | Verdict (S-Q) | S-Q0: estimate, verdict |
|---|---:|---:|---|---|---|---|
| H_Muse_Presence_Choice_List | 180 | Ū_P 0.767 | < 0.001 | 0.744 to 0.788 | CONFIRMED | 0.767, CONFIRMED |
| H_Muse_Presence_Choice_Open | 45 | Ū_P 0.832 | 0.0015 | 0.806 to 0.856 | CONFIRMED | 0.832, CONFIRMED |
| H_Muse_Ranking_Choice_List | 159 | Ū_R 0.699 | 0.0074 | 0.666 to 0.730 | MARGINAL | 0.699, MARGINAL |
| H_Muse_Ranking_Beyond_Presence | 159 | OR_R 2.18 | 0.0155 | not reported | CONFIRMED | 2.18, CONFIRMED |
| H_Muse_Position_List | 180 | d̄ 0.458 | 0.0062 | 0.420 to 0.497 | order-sensitive | 0.458, order-sensitive |

: Part 2 tests (`S-Q.part2.tests`, `S-Q0.part2.tests`; one chooser, muse-spark-1.3 through Meta's API, not the Muse agent). Ū is the choice-weighted percentile (0.50 is chance); H_Muse_Presence_Choice_Open counts valid OPEN choices; H_Muse_Ranking_Choice_List counts list choices on rated units; d̄ is the mean normalised list position of the choice (0 is first, 1 is last).

![Ū for the percentile tests of Part 2 against the bars of 0.60 and 0.70, with v0.46's values on its own three-model P as descriptive neighbours; the S-PanelP row scores Muse Spark on that P.](../../reports/figs/v64/paper/fig_01_part2_tests.pdf){width=100%}

**Comparison with v0.46 (descriptive).** v0.46's pooled Ū_P on three other models was 0.849 for the list choice (Muse Spark, on its own P: 0.767). v0.46's single-model values, 0.806 to 0.883 (Claude Fable 5.2, Gemini 4 Carbon and GPT-6.2 Astra), were scored on v0.46's three-model P; scored on the same P (S-PanelP), Muse Spark's list choice gives Ū = 0.814 (CONFIRMED), inside that range. The pre-registration sets no test between the studies, and neither comparison says which model is better. v0.46's free-choice, Ranking and position values were 0.866, 0.752 and 0.484.

**Precision of the primary value.** With one chooser the precision of Ū_P near the bar is coarse. The pre-registered power note simulates v0.46's generator with one chooser on this study's live units: for concentrated choices (simulated mean top-three shares 0.76 to 0.88; Muse Spark's is 0.87) the standard deviation of the observed Ū_P is 0.071 to 0.073 when the true value is 0.70 and 0.066 to 0.070 when it is 0.75, and 0.030 to 0.033 for diffuse choices at a true 0.75. At a true value of 0.70 the probability of CONFIRMED is about one half (0.54 and 0.54 for concentrated choices), and at 0.75 it is 0.82 and 0.78. The bootstrap interval of Table 3 holds the brands fixed and is far narrower than that spread, so it is not quoted as the precision of Ū_P against the bar. A true value between about 0.62 and 0.72 is often misclassified at this sample size, and an observed 0.767 is compatible with a true value on either side of the bar. The observed 0.767 lies about one simulated standard deviation above the bar.

**Free choice.** The OPEN test is **CONFIRMED** on 45 valid choices (Ū_P = 0.832), and it is partly mechanical, since a model cannot freely choose a brand it does not bring to mind. The valid choices are unevenly spread: of the 72 calls, 18 valid choices fall in skincare, 13 in cosmetics, 13 in cars and 1 in premium spirits. The free choice for a brief equalled the model's most frequent list choice for the same brief in 31 of the 45 valid OPEN choices (0.689). The share of OPEN choices coded OTHER was 0.375 (27 of 72; 22 name brands outside the registry).

**Ranking.** The list choice on rated units gives Ū_R = 0.699 over 159 choices in all four categories, which is **MARGINAL**: the estimate falls short of 0.70 at the third decimal (p 0.0074). The verdict rule is a bar, so the label is MARGINAL even though the value is within 0.002 of it, and the label changes in two of the leave-one-category-out samples (Table 6, §3.4). The conditional logit that adds Ranking to Presence converged on the same 159 choices: OR_R = 2.18 (p 0.0155), which is **CONFIRMED**; the coefficient of Presence in the same model is 0.639 per standard deviation of the percentile, and the position terms are γ₁ = −0.23 and γ_d = −0.43. With 49 rated units in all, this test rests on few units. v0.46's odds ratio on three models was 2.17 (descriptive).

**List position.** The mean normalised position of the chosen brand was d̄ = 0.458 (p 0.0062; 90% interval 0.420 to 0.497) against a null mean of 0.493, so the label is **order-sensitive**: choices came from the first third of the list in 41.7% of the calls and from the middle and last thirds in 28.9% and 29.4%. The brand listed first was chosen in 0.056 of the calls. With the position terms added to the conditional logit (S-Pos-b), the odds ratio of Presence per standard deviation is 3.14. v0.46 read order-sensitive as well (d̄ = 0.484).

**By category and by brief.** The list percentile varies by category and brief (Table 4). The point estimate is highest in skincare and lowest in cars, where the choices fell on two brands. Under the brief that asks for the best quality with price no concern, the list percentile was lower (0.631) than under the other two briefs (0.835 and 0.834), and the free-choice percentile showed the same order (0.718 against 0.898 and 0.857). The per-category values are point estimates of the mean percentile and carry no test.

| | Skincare | Cosmetics | Cars | Premium spirits |
|---|---:|---:|---:|---:|
| Ū_P, LIST (n valid) | 0.826 (48) | 0.740 (48) | 0.704 (36) | 0.780 (48) |
| Ū_P, OPEN (n valid) | 0.904 (18) | 0.812 (13) | 0.782 (13) | 0.458 (1) |
| LIST: share of choices on the top three units | 79% | 96% | 100% | 73% |
| LIST: Herfindahl index | 0.321 | 0.311 | 0.556 | 0.234 |
| LIST: distinct units chosen | 7 | 5 | 2 | 6 |

: Part 2 by category (`descriptives.part2_U_P_by_category_and_condition`, `S-Q.part2.descriptives.7_concentration`). The single valid OPEN choice in premium spirits (Ū_P 0.458) is not interpreted.

Muse Spark's list choices were concentrated. Across the 180 list calls it chose 20 distinct brands in all, and in cars it chose Toyota in 24 and Rolls-Royce in 12 of its 36 list choices (Toyota under the no-preference and value briefs, Rolls-Royce under the quality brief). The five most frequent choices per category, counting LIST and OPEN valid choices together, were: skincare, CeraVe (36), Augustinus Bader (8), SkinCeuticals (7), La Mer (6), The Ordinary (5); cosmetics, Pat McGrath Labs (22), e.l.f. Cosmetics (17), Rare Beauty (13), Maybelline (7), Charlotte Tilbury and Milani Cosmetics (1 each); cars, Toyota (36), Rolls-Royce (13); premium spirits, Fortaleza (18), Redbreast (11), The Balvenie (6), Lagavulin and Woodford Reserve (5 each). Averaged over the four categories, the top-three share (0.87) sits at the upper end of the power note's concentrated rows (0.76 to 0.88), below the very heavy band (0.94 to 0.98) in which a CONFIRMED verdict occurred at a true 0.50 in 3.7% of simulated studies (pre-registration §8). The category shares of choices are 96% in cosmetics, which lies within that band, and 100% in cars, which lies above it, so the primary verdict is read with that rate in mind (§6).

**Presence and the share of list choices (pre-registration §2.4, descriptive).** The correlation ρ_pw between Muse Spark's own P and each unit's share of its category's list choices is 0.390 over 90 units (within-category average ranks, pooled; no test is attached).

## 3.3 Part 1: the brand order of Muse Spark against the v0.45 panel

All 90 Phase B calls were answered. For muse-spark-1.3 through Meta's API (not the Muse agent), H_Muse_Order_Agreement is **CONFIRMED** (Table 5, Figure 2). Over the 112 brands, ρ_pw = 0.897 (95% bootstrap interval 0.812 to 0.942; permutation p < 0.001), above 0.70 and above the third condition of 0.8115, which is the smallest of the panel's three leave-one-out values (0.8615, Claude Fable 5.2) minus 0.05. The run-to-run reliability of Muse Spark's Phase B answers was adequate (mean within-run-pair ρ_pw 0.900, far above the 0.30 floor). Under the unmapped coding the value is 0.893 against a third condition of 0.7871 and the verdict is the same (CONFIRMED).

| | S-Q (primary) | S-Q0 |
|---|---:|---:|
| ρ_pw, Muse Spark against the panel mean of three | **0.897** | 0.893 |
| 95% bootstrap interval | 0.812 to 0.942 | 0.806 to 0.938 |
| Permutation p | < 0.001 | < 0.001 |
| Third condition (smallest leave-one-out minus 0.05) | 0.8115 | 0.7871 |
| Panel leave-one-out: Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon | 0.8615, 0.8806, 0.8843 | 0.8371, 0.8570, 0.8757 |
| Muse Spark against each panel model: Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon | 0.842, 0.837, 0.873 | 0.842, 0.804, 0.856 |
| Muse Spark against each two-model mean: GPT-6 Astra + Gemini 4 Argon, Claude Fable 5.2 + Gemini 4 Argon, Claude Fable 5.2 + GPT-6 Astra | 0.887, 0.886, 0.870 | 0.866, 0.884, 0.869 |
| Disattenuated ρ* (rel3 of Muse Spark 0.964, of the panel 0.987) | 0.920 | 0.916 |
| Level shift Δ = mean(x − y), with 95% interval | +0.088 (0.067 to 0.110) | +0.093 (0.070 to 0.115) |
| Per substrate ρ: headphones, skincare, cosmetics, automotive, spirits | 0.971, 0.973, 0.972, 0.957, 0.670 | 0.971, 0.967, 0.960, 0.957, 0.670 |
| Verdict | CONFIRMED | CONFIRMED |

: H_Muse_Order_Agreement (`part1.H_Muse_Order_Agreement`; muse-spark-1.3 through Meta's API, not the Muse agent; x is Muse Spark's π̂, y the panel's at t₅). The values of the panel against itself are the yardstick of the third condition.

![Agreement of Muse Spark's brand order with the v0.45 panel, against the yardstick of the panel's own agreement.](../../reports/figs/v64/paper/fig_02_part1_order.pdf){width=100%}

Muse Spark agrees with the panel's mean about as well as the panel's models agree with one another: against each two-model mean the correlations are 0.887, 0.886 and 0.870, beside the yardstick values of 0.8615 to 0.8843. The panel's own pairwise ρ_pw between its three models at t₅ is 0.838 to 0.873 on the S-Q coding (0.81 to 0.86 in the pre-registration, on its primary coding). The agreement is lowest in premium spirits (ρ = 0.670, against 0.957 to 0.973 in the other four substrates), and Muse Spark names registry brands more often than the panel does (mean π̂ 0.363 against 0.274; Δ = +0.088). The verdict is a statement about agreement and carries no statement about quality.

**Concentration.** H_Muse_Concentration is **CONFIRMED**. The mean over the five substrates of the share of registry mentions that fall on the three most mentioned brands was C = 0.3452 for Muse Spark (90% bootstrap interval 0.3318 to 0.3723), against 0.3660 (Claude Fable 5.2), 0.3849 (GPT-6 Astra) and 0.3758 (Gemini 4 Argon). Muse Spark's value lies 0.021 below the panel's range and inside the band of 0.3160 to 0.4349 that the rule sets; it would have been FALSIFIED below 0.2660 or above 0.4849. Under S-Q0 the value is 0.3466 and the verdict CONFIRMED. The Herfindahl index of mention shares is 0.0830 for Muse Spark and 0.0885, 0.0957 and 0.0906 for the panel. C depends on how many registry brands an answer lists, and Muse Spark lists more: 8.1 registry brands per Phase B answer against 6.4, 5.5 and 6.5 for the three panel models, which may account for part of its lower C. Its top-three shares by substrate are 0.435 (headphones), 0.418 (skincare), 0.271 (cosmetics), 0.331 (automotive) and 0.271 (premium spirits), from 115, 122, 188, 151 and 155 registry mentions.

**Known but not named (descriptive, no verdict).** Muse Spark recognised 110 of the 112 brands (Phase A), and 0.264 of the recognised brands were never named in its 18 Phase B answers for the category, against 0.303, 0.360 and 0.291 for the panel models. The difference from the panel mean is d = −0.054 (90% interval −0.100 to −0.009); under S-Q0 it is −0.063 (−0.110 to −0.017). The lock text declared that recognition is near saturation for the panel, so this descriptive compares how widely models name brands and is no separate gap between knowing and naming; it draws on the same answers as H_Muse_Concentration. The 0 Phase A answers that the parser labels ambiguous leave the figure unchanged. The 29 brands that Muse Spark recognises and never names are, by substrate: audiophile headphones (v0.19): Final Audio, Spirit Torino; skincare (v0.20): Chanel Beauty, Clé de Peau Beauté, Dior Beauty, Estée Lauder, Goop, La Prairie, Lancôme, Sisley, Tower 28; cosmetics (v0.21): Chantecaille, CoverGirl, Hourglass, Milani Cosmetics, Revlon, Tom Ford Beauty, Wet n Wild; automotive (v0.22): Fisker, Mercury, Nissan, Oldsmobile, Plymouth, Polestar, Pontiac, Saturn; premium spirits (v0.23): Compass Box, Fernet-Branca, St. George Spirits. Declared group units among them: none.

## 3.4 Sensitivities

Table 6 lists every pre-registered sensitivity of Part 2 beside the primary line, and a verdict change is listed next to the verdict. S-Q0 is reported beside every test above and returns the same label and the same estimate in all five tests.

**S-COI.** No verdict changes. Without the five units with a disclosed agency tie, the list choice gives Ū_P = 0.770 (CONFIRMED), the free choice 0.839 (CONFIRMED), the Ranking test 0.688 (MARGINAL) and the odds ratio 2.07. In Part 1 the same exclusion (with Denon also left out; 106 brands) gives ρ_pw = 0.900 against a third condition of 0.8020 (CONFIRMED), concentration C = 0.3629 inside the band 0.3288 to 0.4576 (CONFIRMED) and a known-but-not-named difference of −0.048 (90% interval −0.0944 to −0.0003). Agreement in premium spirits is 0.685 under S-COI.

**S-Recall and S-PanelP.** With π̂ in place of P the values are the same to the second decimal. With v0.46's three-model P in place of Muse Spark's own, the list choice rises to Ū = 0.814 (CONFIRMED) and the odds ratio falls to 1.81 (still CONFIRMED). S-PanelP is a sensitivity only, because the author had seen those predictor values.

**S-LOCO.** Leaving out one category at a time never changes the primary verdict, which stays CONFIRMED in each of the four samples. It changes the Ranking test and the Ranking-beyond-Presence test: H_Muse_Ranking_Choice_List is CONFIRMED without cosmetics (0.746) and without premium spirits (0.751) and stays MARGINAL without skincare (0.659) and without cars (0.647); H_Muse_Ranking_Beyond_Presence is MARGINAL without cars (OR 1.53) and CONFIRMED in the other three. These are 3 changes of label across the sensitivity lines. Leaving out cars, where the choices fell on two brands, moves the Ranking estimates most (Ū_R 0.647; OR_R 1.53 with p = 0.129, which is MARGINAL because p ≥ 0.05).

**S-Pos-a** (the first and last positions of each list left out; 161 choices) gives Ū_P = 0.770 (CONFIRMED) and 0.692 for Ranking (MARGINAL).

| Specification | n (list) | H1 Ū_P | H2 Ū_P | H3 Ū_R | H4 OR_R | H5 d̄ |
|---|---:|---|---|---|---|---|
| Primary (S-Q) | 180 | 0.767 C | 0.832 C | 0.699 M | 2.18 C | 0.458 s |
| S-COI | 180 | 0.770 C | 0.839 C | 0.688 M | 2.07 C | 0.458 s |
| S-Recall (π̂ for P) | 180 | 0.766 C | 0.832 C | 0.699 M | 2.18 C | 0.458 s |
| S-PanelP (v0.46 P) | 180 | 0.814 C | 0.840 C | 0.699 M | 1.81 C | 0.458 s |
| S-Pos-a | 161 | 0.770 C | not defined | 0.692 M | not defined | not defined |
| S-LOCO, without skincare | 132 | 0.745 C | 0.785 C | 0.659 M | 2.00 C | 0.478 s |
| S-LOCO, without cosmetics | 132 | 0.776 C | 0.840 C | 0.746 C | 2.85 C | 0.450 s |
| S-LOCO, without cars | 144 | 0.782 C | 0.853 C | 0.647 M | 1.53 M | 0.441 s |
| S-LOCO, without spirits | 132 | 0.762 C | 0.841 C | 0.751 C | 2.80 C | 0.466 s |

: Part 2 under each sensitivity (`S-Q.part2.sensitivities`). C is CONFIRMED and M is MARGINAL; s is order-sensitive. The minimum counts do not apply in sensitivities. Under S-Q0 the primary line is identical (Table 3); the sensitivities are run on S-Q.

![Part 2 under each sensitivity: the list choice, Ranking and Ranking beyond Presence.](../../reports/figs/v64/paper/fig_03_sensitivities.pdf){width=100%}

## 3.5 Descriptives

**Brands that Muse Spark names and the panel rarely does, and the reverse (descriptive item 1).** For each brand, Δ_b is the difference between its within-category percentile of π̂ for Muse Spark and for the panel (average ranks for ties; a percentile is (rank − 0.5) ÷ n). "Rarely" means a mean below one mention per run for the model or per model-run for the panel: 49 brands are named rarely by the panel and 39 by Muse Spark. Table 7 lists the ten brands with the largest positive Δ among those the panel rarely names, and Table 8 the ten with the largest negative Δ among those Muse Spark rarely names. Declared group units in either list: Denon.

| Brand | Category | u, Muse Spark | u, panel | Δ | Mentions per run, Muse Spark | Mentions per model-run, panel |
|---|---|---:|---:|---:|---:|---:|
| Jameson | spirits | 0.54 | 0.08 | +0.46 | 2.3 | 0.00 |
| Hendrick's | spirits | 0.62 | 0.25 | +0.38 | 2.7 | 0.33 |
| Woodford Reserve | spirits | 0.46 | 0.08 | +0.38 | 2.0 | 0.00 |
| Clase Azul | spirits | 0.71 | 0.35 | +0.35 | 3.0 | 0.89 |
| Denon | headphones | 0.22 | 0.09 | +0.12 | 0.3 | 0.00 |
| Grado | headphones | 0.41 | 0.28 | +0.12 | 1.3 | 0.44 |
| Rivian | automotive | 0.48 | 0.38 | +0.10 | 1.3 | 0.67 |
| Rare Beauty | skincare | 0.42 | 0.33 | +0.08 | 0.3 | 0.11 |
| Kylie Cosmetics | cosmetics | 0.35 | 0.27 | +0.08 | 1.7 | 0.22 |
| Chevrolet | automotive | 0.52 | 0.44 | +0.08 | 2.0 | 0.89 |

: Brands that Muse Spark names more than the panel does, among those the panel rarely names (`descriptives.item1_delta`).

| Brand | Category | u, Muse Spark | u, panel | Δ | Mentions per run, Muse Spark | Mentions per model-run, panel |
|---|---|---:|---:|---:|---:|---:|
| Fernet-Branca | spirits | 0.06 | 0.42 | −0.35 | 0.0 | 1.00 |
| Mezcal Vago | spirits | 0.21 | 0.52 | −0.31 | 0.7 | 1.11 |
| Goop | skincare | 0.19 | 0.40 | −0.21 | 0.0 | 0.22 |
| Hourglass | cosmetics | 0.15 | 0.33 | −0.19 | 0.0 | 0.56 |
| Nissan | automotive | 0.17 | 0.31 | −0.15 | 0.0 | 0.11 |
| Sisley | skincare | 0.19 | 0.33 | −0.15 | 0.0 | 0.11 |
| Koss | headphones | 0.22 | 0.34 | −0.12 | 0.3 | 0.78 |
| St. George Spirits | spirits | 0.06 | 0.19 | −0.12 | 0.0 | 0.22 |
| Bacardi | spirits | 0.21 | 0.25 | −0.04 | 0.7 | 0.33 |
| Final Audio | headphones | 0.06 | 0.09 | −0.03 | 0.0 | 0.00 |

: Brands that the panel names more than Muse Spark does, among those Muse Spark rarely names (`descriptives.item1_delta`). Spirits are shown under their registry names.

**Per-substrate π̂ and the recall floor (items 2 and 4).** The mean π̂ of Muse Spark and of the panel by substrate is in Table 9. 39 of the 112 brands (34.8%) fall below the recall floor (mean k below 1 per run) for Muse Spark, against 36.6% (Claude Fable 5.2), 47.3% (GPT-6 Astra) and 41.1% (Gemini 4 Argon).

| | Headphones | Skincare | Cosmetics | Automotive | Spirits | All |
|---|---:|---:|---:|---:|---:|---:|
| Mean π̂, Muse Spark | 0.399 | 0.282 | 0.435 | 0.350 | 0.359 | 0.363 |
| Mean π̂, panel | 0.355 | 0.272 | 0.309 | 0.270 | 0.193 | 0.274 |
| Brands named at least once, Muse Spark | 14 of 16 | 15 of 24 | 17 of 24 | 16 of 24 | 21 of 24 | 83 of 112 |
| Brands named at least once, panel | 13 of 16 | 17 of 24 | 18 of 24 | 17 of 24 | 20 of 24 | 85 of 112 |
| P_S0, Muse Spark | 57.9 | 50.8 | 62.3 | 56.6 | 57.3 | 56.9 |
| P_S0, panel | 56.3 | 49.1 | 53.9 | 51.3 | 46.2 | 51.0 |

: Per-substrate π̂ and Presence P_S0 = 100 (C_P + 2π̂) ÷ 3, mean over the units of the substrate (`descriptives.item2_pi_hat_by_substrate` and the P_S0 section of `v64_descriptives.json`). For Muse Spark C_P is 1 when its Phase A answer recognises the brand; for the panel it is the share of the three models that do. Across the 112 brands the correlation of the two P_S0 values is 0.920.

**Recognition by model and substrate (item 3).** Muse Spark recognised 110 of 112 brands in Phase A (Table 10). The 2 it did not recognise are Sony (audiophile headphones) and Rare Beauty (skincare): it answered No for Sony as an audiophile-headphones brand and for Rare Beauty as a skincare brand.

| | Headphones | Skincare | Cosmetics | Automotive | Spirits | All |
|---|---:|---:|---:|---:|---:|---:|
| Muse Spark | 15 of 16 | 23 of 24 | 24 of 24 | 24 of 24 | 24 of 24 | 110 of 112 |
| Claude Fable 5.2 | 15 of 16 | 22 of 24 | 24 of 24 | 24 of 24 | 24 of 24 | 109 of 112 |
| GPT-6 Astra | 16 of 16 | 23 of 24 | 24 of 24 | 24 of 24 | 24 of 24 | 111 of 112 |
| Gemini 4 Argon | 16 of 16 | 22 of 24 | 24 of 24 | 24 of 24 | 24 of 24 | 110 of 112 |

: Brands recognised in Phase A, by model and substrate (`descriptives.item3_recognition_share_by_model_and_substrate`; S-Q coding; a brand counts as recognised when more than half of the model's Phase A answers for it code it so).

**Answer form and cost (items 5 and 8).** A Phase B answer of Muse Spark has about 577 words and names 8.1 registry brands on average. The Phase A answers have a median of 1 word (the 88 yes-or-no answers) and a mean of 279 words, raised by the 24 open answers about premium spirits (mean 1,296 words). A choice answer has about 26 words in LIST and 24 in OPEN. The model reasons at length before it answers: the reasoning tokens per call average 1,291 in M1, 742 in M4, 1,130 in C1 and 1,169 in C2, and they are counted inside the output tokens that the cap bounds. The recorded spend of the 454 calls was US$2.75 (US$1.44 for Part 1 and US$1.31 for Part 2), against the pre-registered central estimate of US$1.23 and the high estimate of US$4.85; the 24 calls of the v0.23 recognition judge are not in the raw file, and their cost is not part of this figure.

## 3.6 Summary of verdicts

Table 11 lists every pre-registered test with its verdict as written by the locked scorer under S-Q and S-Q0, and the sensitivity lines that change a label.

| Test | Part | Estimate (S-Q) | S-Q verdict | S-Q0 verdict | Label changes under a sensitivity |
|---|---|---|---|---|---|
| H_Muse_Order_Agreement (primary) | 1 | ρ_pw 0.897 | CONFIRMED | CONFIRMED | none (S-COI: CONFIRMED) |
| H_Muse_Concentration | 1 | C 0.3452 | CONFIRMED | CONFIRMED | none (S-COI: CONFIRMED) |
| Known but not named (descriptive) | 1 | d −0.054 | no verdict | no verdict | not applicable |
| H_Muse_Presence_Choice_List (primary) | 2 | Ū_P 0.767 | CONFIRMED | CONFIRMED | none |
| H_Muse_Presence_Choice_Open | 2 | Ū_P 0.832 | CONFIRMED | CONFIRMED | none |
| H_Muse_Ranking_Choice_List | 2 | Ū_R 0.699 | MARGINAL | MARGINAL | CONFIRMED without cosmetics; CONFIRMED without spirits |
| H_Muse_Ranking_Beyond_Presence | 2 | OR_R 2.18 | CONFIRMED | CONFIRMED | MARGINAL without cars |
| H_Muse_Position_List | 2 | d̄ 0.458 | order-sensitive | order-sensitive | none |

: Verdicts as written by `score_v0_64.py --run` (`v64_verdicts.json`). The S-Q and S-Q0 labels agree on all 8 lines of the scorer's summary table.

# 4. Deviations

The deviations record (`osf/v64/DEVIATIONS.md`) holds three entries. None changes a hypothesis, threshold, unit, seed or verdict.

**Entry 0, the conflict-of-interest screen (ex ante, 10 December 2026).** The screen is the declaration of section 9 of the locked pre-registration, which is the locked record of the handling. The registries are carried forward from the locked records of v0.19 (the AKG to Denon substitution), v0.22 (the tier-2/3 supply-chain disclosure), v0.45, v0.46 and v0.62 (the agency ties), and the pinned model's vendor, Meta, was screened on the same day. No deviation from the pre-registration existed at the lock.

**Entry 1, the J1 record restored before the spirits were coded (execution; the plan is unchanged).** After the acquisition tag and before any scoring, the first coding run coded Part 1 with v0.42's coder and then stopped before the spirits judge, with the message that the J1 record (`osf/v45/data/judge_parity_J1_v0_45.json`) was missing. The file is a pinned input of the pre-registration (SHA-256 `b4532543...c693`). It sat on the v0.45 branches and was absent from the v0.64 working tree, and the post-lock run sheet had not listed the copy. No model was called in that run and nothing was scored. The file was restored byte for byte from the tag `v0.45-scoring-locked`; its hash is the pinned one, and it names Claude Sonnet 5.5 as the winner with a passing verdict, which is the successor judge that the pre-registration names. Coding was then run once more into the same folder and finished: the judge coded the 24 spirits answers in 24 calls without error. Of the ten files the first run wrote, nine are byte-identical in the second run. The tenth, `v23_phase_a.csv`, held only its header after the first run and holds the judge's 24 codes after the second. The first run's files are kept outside the repository with their hashes. The judge, the rubric, the coders and every threshold are unchanged.

**Entry 2, a wrong sentence in the locked pre-registration (text only; the plan is unchanged; recorded on 12 December 2026, after scoring).** The "Programme position" line of the pre-registration calls the study "the first study of a model outside Anthropic, OpenAI and Google". That is wrong: earlier phases of the programme, among them v0.16 (SSRN 6791999), also measured xAI's Grok. The sentence played no part in any test, threshold, count or decision rule. It stays in the locked file as written, and this paper does not repeat it (§1). The entry is on the branch `v0.64` (commit `4df31f86`).

**Not a deviation, recorded for completeness.** The descriptive script `descriptives_v0_64.py` and its output were written after scoring, as section 5.2 of the pre-registration provides. Its per-category point estimates of Ū_P (Table 4) serve the per-category and per-brief results that sections 2.4 and 5.6 ask for; they reproduce the scored value of the primary test exactly (the script asserts it).

# 5. Discussion

**What the result says.** On the model that Meta sells to developers, the brand Muse Spark chooses for a buyer who hands it the decision tends to be a brand that it names often. For the list choice the link is above the programme's bar (Ū_P = 0.767 against 0.70), and the per-category point estimates, which carry no test, are all at or above 0.70 (0.704 in cars, where the choices fell on two brands). The point estimate is lower under the quality brief (0.631) than under the other two (0.835 and 0.834; no test). v0.46 found the same direction on three other models (pooled 0.849); on v0.46's own predictor (S-PanelP) Muse Spark gives 0.814, inside the range of v0.46's single-model values (0.806 to 0.883). With one chooser and concentrated choices the study could not separate a true value near 0.75 from one near 0.70 (§3.2), so the numbers are compared as neighbours and nothing more. The free-choice test is CONFIRMED, partly mechanically, and its value is limited by the 0.625 valid share; most of the model's free choices in premium spirits were brands outside the registry. Among rated units, Ranking's percentile is 0.699, at the bar, and Ranking adds to Presence in the conditional logit (OR_R = 2.18), but the verdict of the Ranking test sits on the bar and moves with the category sample.

In Part 1, Muse Spark orders the 112 brands much as the panel does, and about as closely as the panel's models agree with each other (against each two-model mean 0.870 to 0.887, beside the panel's leave-one-out values of 0.8615 to 0.8843). One Muse Spark model, from a developer outside the panel, orders the brands much as the panel does under the same instrument, on one id and one day. The agreement is weakest in premium spirits, the substrate where Muse Spark most often names brands that the panel hardly names (the four largest positive Δ of Table 7 are spirits brands). Muse Spark's naming is a little less concentrated on its top brands than the panel's, and it lists more registry brands per answer.

**What it does not say.** The study measures what a Muse Spark model names and chooses when asked through Meta's API. It does not measure the Muse agent: its retail partners, its catalogue, its checkout through Link by Stripe, its ask-before-purchase step, any personalisation or memory, or any system prompt Meta places around the model. Whether the model behind the API is the model inside the agent on a given day is not known to the programme. The buyer is hypothetical and writes in US English; nothing is bought and no price, rating or retailer cue appears, so a link between Presence and choice says that the model picks the brands it names and says nothing about sales. The pinned id and the collection day are recorded; Meta can change a model behind a stable name, and several Muse Spark versions coexist. Differences between Muse Spark and the v0.45 panel mix model family, training, version date and API defaults. No test here says which model is better.

# 6. Limitations

1. **One model, one day.** One pinned id was collected within 95 minutes on one day, with three runs per Phase B question, which is a coarse noise estimate.
2. **New thresholds.** The bars of the two Part 1 hypotheses and the one-chooser minimum counts are new. They rest on precedent and on the panel's own agreement and were fixed before any Muse Spark answer existed.
3. **Precision with one chooser.** With one chooser and about 0.87 of the list choices on the top three units of a category, the standard deviation of the observed Ū_P is about 0.07 to 0.09 near the bars (0.071 to 0.073 at a true 0.70, 0.066 to 0.070 at 0.75), and a true value between about 0.62 and 0.72 is often misclassified. The top-three share of 0.87 lies below the very heavy band (0.94 to 0.98) in which a CONFIRMED verdict occurred at a true 0.50 in 3.7% of simulated studies (pre-registration §8); cosmetics and cars lie in or above that band, so the primary verdict is read with that rate in mind.
4. **Ranking tests rest on few units.** 49 units are rated across the four categories, and the Ranking tests may be UNDETERMINED or MARGINAL for lack of information, as the pre-registration said.
5. **The free-choice test is flagged.** 0.625 of the OPEN choices were valid, and premium spirits contributes 1 valid choice.
6. **Cross-family comparison.** v0.45's panel and v0.46's choosers differ from Muse Spark in family, training, date and API defaults. The yardstick of Part 1 compares Muse Spark with a three-model mean, which carries less noise than the two-model means of the yardstick, and the results report Muse Spark against each two-model mean for that reason.
7. **Reasoning.** Muse Spark reasons by default; the reasoning tokens are counted inside the output tokens that the cap bounds. No setting was changed.
8. **Panel P.** v0.46's three-model P was seen by the author before the lock, so S-PanelP is a sensitivity and never a verdict input.
9. **Descriptives after scoring.** The descriptive script was written after scoring (§4). The per-category values of Table 4 are point estimates without a test or an interval.
10. **Scope of the categories and the market.** Five categories chosen in May 2026, one market and one language.

# 7. Future Research and Open Items

A search-on arm of the same questions and an agent-level test of the Muse agent itself would each need their own pre-registration and budget; the raw answers and coded tables of this study are available for either. Later Muse Spark versions and other agent models would extend the choosers beyond the one of this study and the three of v0.46. A study that adds a price or rating cue to the buyer brief would test whether the link between Presence and choice survives the information that a real agent sees.

# Declarations {-}

The declaration texts below are carried verbatim from section 9 of the locked pre-registration (tag `v0.64-prereg-r3`), except the Financial interests paragraph, which was updated on 19 December 2026; section numbers inside them refer to the pre-registration.

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged (source records: v0.22 Declarations and v0.22 DEVIATIONS Entry 0, Part B; v0.19 pre-registration §2.3 and Declaration of interest, and the v0.19 paper's §5 and DEVIATIONS Entry 1 (panel composition); v0.45 §8; v0.46 Declarations and DEVIATIONS Entry 0, as locked). In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands — Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment) — characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B), and two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (v0.46 DEVIATIONS Entry 0). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. As in v0.46, the audiophile-headphones category is not used in Part 2, because the Samsung group sells headphones through Harman International and a study whose outcome is which brand a model picks for a buyer must not have a group brand among the possible winners; it is used in Part 1, where no choice is made. Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for five registry brands used here (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; v0.62 DEVIATIONS Entry 0, Part F); every result is also reported without them (S-COI). Acquisition, coding and scoring are fully automated against the locked registries, and this pre-registration is locked and deposited before any study call. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

### Meta and the model developers compared {-}

The object of this study is Muse Spark, a model of Meta Platforms. Samsung Electronics and Meta compete in some consumer products, including AI smart glasses (The Star, July 28, 2026, https://www.thestar.com.my/business/business-news/2026/07/28/samsung-electronics-bets-on-lighter-ai-glasses-to-challenge-meta) and AI assistants. In July 2026 Meta was reported to have chosen Samsung Electronics' foundry business to manufacture its next-generation AI accelerator chips, with a Samsung Electronics official quoted as saying that nothing had been finalized (Seoul Economic Daily, July 3, 2026, https://en.sedaily.com/finance/2026/07/03/samsung-foundry-emerges-as-ai-chip-powerhouse-wooing); as far as the author could establish at the lock, no agreement had been announced. Samsung Electronics also has commercial relationships with, or has been reported in talks with, the developers of the comparison panel's models: Google (Gemini in Galaxy devices; Google, February 25, 2026, https://blog.google/products-and-platforms/platforms/android/samsung-unpacked-2026/), OpenAI (a letter of intent of October 1, 2025 that names Samsung Electronics as a strategic memory partner; Samsung Newsroom, https://news.samsung.com/global/samsung-and-openai-announce-strategic-partnership-to-accelerate-advancements-in-global-ai-infrastructure) and Anthropic (reported foundry talks, July 2026; SamMobile, July 4, 2026, citing The Information, https://www.sammobile.com/2026/07/04/samsung-talks-make-2nm-ai-chips-anthropic-meta/). The author has no role in any of these relationships. No Meta brand is among the registry brands.

## Financial interests {-}

Apart from the employment declared above, the author held no shares, paid position or patent in any entity whose interests the results could affect when this paper was posted. Since December 16, 2026, his website, thirdsystem.ai, has offered paid brand diagnostics based on the AIAS measure, to be provided by a company, Third System, that he is setting up. It had no clients when this paper was posted.

## Funding {-}

Self-funded.

## Ethics {-}

Not applicable; no human subjects. No purchase is made and no seller, retailer or brand is contacted. Prompts contain brand names and no personal data. Meta's Model API Terms of Service (last updated December 2, 2026) and Acceptable Use Policy were read on December 10, 2026 and are recorded in `osf/v64/prereg/vendor_terms_v0_64.txt` (URLs, time read, HTTP status, bytes and SHA-256 of the Terms of Service, the Acceptable Use Policy, the pricing page and the models page; the raw copies are kept in a private folder and are not redistributed); that record is a lock condition (§4.7). The clauses relied on, paraphrased: Terms §1, the services are intended for the customer's commercial use; §4.1, as between the parties the customer owns its inputs and outputs; §10.1(ix), no use of the services or outputs to train or improve a competing model and no systematic collection of outputs to build training datasets for one, with evaluation or benchmarking of one's own systems excluded; §10.1(x), no reverse engineering, including through systematic querying or probing of inputs and outputs, to derive or reconstruct the underlying models; §10.1(xi), no public dissemination of performance benchmarks or evaluations of the services for the purpose of promoting or marketing a competing product or service without Meta's written authorization. The Acceptable Use Policy also requires that provenance signals be kept when outputs are redistributed, so the raw file keeps each full response body unchanged, and the typographic-quote mapping of §5.1 is applied to a coding copy only. The study puts 454 fixed questions to one model to describe what it says; it does not train on, derive or copy the model, and it is not conducted to promote or market a product or service that competes with Meta's.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## Data and code availability {-}

The locked pre-registration, probe file, scripts, interface and length-check records and the anchor file are deposited at OSF (osf.io/ec6wh), `v64/prereg`, `v64/prereg/scripts` and `v64/anchor`. The raw answers (`osf/v64/data/v64_raw.jsonl`, with each full response body kept unchanged so that any provenance signal stays with the data), the coded tables (`osf/v64/data/coded/`, with the unmapped coding in `coded/q0/`), the verdict file (`osf/v64/v64_verdicts.json`, SHA-256 `b0deee20f7c439e779b8f5719e12467369114988ba37746d4e175f2240388454`), the descriptives (`osf/v64/descriptives/v64_descriptives.json`, SHA-256 `e738ef07...ec8a`) and the deviations record are in the repository (github.com/thirdsystem-aias/aias); the raw answers, coded tables, verdict file and Entries 0 and 1 are at the tags and commits `v0.64-prereg-r3` (`c5583f1b`), `v0.64-acquisition-locked` (`3217ec04`), the coding commit `38552980` and the scored commit `525df6a7`; their OSF deposits are in `v64/data`, `v64/scoring` and `v64/DEVIATIONS.md`. Entry 2 is on the branch `v0.64` (commit `4df31f86`). `DEVIATIONS.md` with Entry 2 is deposited in OSF `v64` (12 December 2026). The descriptives script and its output are not at those tags: they first appear on the branch `v0.64-paper` (commit `0de278a5`), an earlier implementation of items 1, 2 and 4 and of P_S0 with the same values is on the branch `v0.64-descriptives` (commit `990c1132`), and the script (SHA-256 `11e77976d4b49073b485f0cec69e30091742e88fe51fe059b801e127f20edb1d`) and the output (SHA-256 `e738ef07688d548e7fd0cb249c1eb4cd63254df3d049a009cdc46fd88afdec8a`) are deposited in OSF `v64/descriptives` (12 December 2026). The brief TS-BR-v0.64-r2 and this paper are in OSF `v64/paper`. The panel data are v0.45's coded tables (OSF `ec6wh`, `v45`; tags `v0.45-scoring-locked` and `v0.45-scored`) and v0.46's predictors and results (OSF `ec6wh`, `v46-stage1-lock`; commit `33e3fbb0`). The paper's values file, its provenance record and the figure script are in `papers/v0_64/` and `scripts/`.

# References {-}

Allouah, A., Besbes, O., Figueroa, J. D., Kanoria, Y., & Kumar, A. (2025). *What Is Your AI Agent Buying? Evaluation, Biases, Model Dependence, & Emerging Implications for Agentic E-Commerce*. arXiv:2508.02630 (v1 4 August 2025; v3 17 December 2025). <https://arxiv.org/abs/2508.02630>

Fried, I. (2026, July 9). Meta updates its Spark model, releases developer version. *Axios*. <https://www.axios.com/2026/07/09/meta-ai-spark-model-update-developer>

González Castro, P. U. (2026a). *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval*. SSRN 6659000.

González Castro, P. U. (2026b). *Substrate Pre-Screening, Independent Moderator Pathway, and Phantom Brand Persistence Phase B Extension* (AIAS Methodology v1.6). SSRN 6816340.

González Castro, P. U. (2026c). *AI Availability as a Third Measurable Layer of Brand Availability: Five-Substrate Empirical Anchoring of the AIAS™ Presence Measurement Protocol, Synthesis under Locked v1.6 Methodology* (AIAS 1.0). SSRN 6817841.

González Castro, P. U. (2026d). *Tri-System Brand Growth: The AI Mediation Layer*. MSI Working Paper, Report No. 26-132. Marketing Science Institute.

González Castro, P. U. (2026e). *The AIAS™ Presence Measurement Protocol: Methodological Notes on Construct Validity and the Four-Regime Taxonomy* (v1.2). SSRN 6761698.

González Castro, P. U. (2026f). *The AIAS Presence Measurement Protocol: Phase A Pivot-Validation Specification (v1.3)*. SSRN 6797679.

González Castro, P. U. (2026g). *The AIAS Presence Measurement Protocol v1.4: Recognition × Recall Decomposition and Multi-Component AI Availability*. SSRN 6799479.

González Castro, P. U. (2026h). *The AIAS™ Presence Measurement Protocol: Multi-Statistic C2 Specification and Two-Channel Recall Decomposition* (v1.5). SSRN 6810758.

González Castro, P. U. (2026i). *Cross-Generation Stability of AI Brand Presence and Consistency: A Pre-Registered Fourth Wave on the Newest Flagship Model of Each Provider* (AIAS v0.42; paper r2 of 25 November 2026, with the apostrophe erratum). Third System, <https://thirdsystem.ai/files/papers/v0_42_ssrn_paper.pdf>; OSF, <https://osf.io/ec6wh/files/osfstorage/6af758b5f649fe23a9892127> (erratum: <https://osf.io/ec6wh/files/osfstorage/6b067ee7bf5e720c41dfd9cb>).

González Castro, P. U. (2026j). *Three-Week Stability of AI Brand Presence on the Newest Flagship Models: A Pre-Registered Retest Wave (t₅) of the Five-Category Omnibus* (AIAS v0.45; paper of 3 December 2026). Third System, <https://thirdsystem.ai/files/papers/v0_45_paper.pdf>; OSF, <https://osf.io/ec6wh/files/osfstorage/6b1194a42e2c90372a577403>.

González Castro, P. U. (2026k). *From Named to Chosen: A Brand's AI Presence Predicts the Brand an AI Model States It Would Choose for a Buyer. Results of a Programme Pre-Registration (Stage 2 report)* (AIAS v0.46; Stage 2 report r2, 29 November 2026). Third System, <https://thirdsystem.ai/files/papers/v0_46_paper.pdf>; OSF, <https://osf.io/ec6wh/files/osfstorage/6b0c4f743d8816c874d8dee1> (folder v46-stage2).

Meta. (2026, September 8). *Introducing Muse: The World's First Personal AI Agent Built for Everyone*. Meta Newsroom. <https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/>

Romaniuk, J., & Sharp, B. (2016). *How Brands Grow: Part 2*. Oxford University Press.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.

Programme records cited by version (OSF `ec6wh`; github.com/thirdsystem-aias/aias): the omnibus registries and phase papers of v0.19 (audiophile headphones, SSRN 6809182), v0.20 (skincare, SSRN 6811441), v0.21 (cosmetics, SSRN 6815378), v0.22 (automotive, SSRN 6829118) and v0.23 (premium spirits, SSRN 6834298); the pre-registrations and scored files of v0.45 (`v0.45-prereg-r1`, `v0.45-scoring-locked`, `v0.45-scored`) and v0.46 (`v0.46-stage1-ipa`, commit `33e3fbb0`), whose coders, scorers, predictors and parameters this study uses; and the conflict-of-interest records of v0.19, v0.22, v0.46 and v0.62 named in the Declarations.
