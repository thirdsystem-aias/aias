---
title: "From Named to Chosen: A Brand's AI Presence Predicts the Brand an AI Model States It Would Choose for a Buyer. Results of a Programme Pre-Registration (Stage 2 report)"
author: "Pablo Ulpiano González Castro"
date: "Stage 2 report, r2, 29 November 2026"
---

> **About this report.** This is the programme's own Stage 2 report of a programme pre-registration; it is not a submission to any journal or review service. The author approved r1 final on Sat 28 Nov 2026, 9:59 pm CT, and it differs from r1 only by removed review marks and the deposit facts. r2 (Sun 29 Nov 2026, on the author's go of 9:00 am CT) rewords sentences in Sections 10–14 and the Declarations to the programme's voice rule, with every number, table and finding as in r1 final, which stays on OSF. OSF project ec6wh (DOI 10.17605/OSF.IO/EC6WH), folder v46-stage2; built from commit `12280eb`. Written by the AI assistant from the locked Stage 1 text (r10), the files of the single scoring run (commit 33e3fbb) and the outputs of DEVIATIONS Entry 10; r1 applies the author's seven decisions of Sat 28 Nov 2026, 9:21 pm CT. Every number in Sections 10–14 is inserted by `osf/v46/stage2/fill_stage2_v0_46.py` from those files; its ledger (`stage2_numbers_v0_46.json`) names the source key of each.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

**Type of report.** Stage 2 report of a programme pre-registration (AIAS programme; lock tag `v0.46-stage1-ipa`, 27 Nov 2026). Quantitative, hypothesis-testing. No human participants. The outcome is a model's stated choice for a hypothetical buyer, not a purchase.

## Abstract

Buyers have begun to ask AI assistants to pick a brand for them. This study tests whether the brand a model names prominently, its AI Presence, is the brand it chooses when a buyer hands it the decision. Three models, each its provider's newest generally available flagship by a rule fixed before the data (Claude Fable 5.2, GPT-6.2 Astra, Gemini 4 Carbon), answered the programme's Presence and Ranking questions and three neutral buyer briefs in four categories (skincare, cosmetics, cars, premium spirits; 90 brands on sale), with no list or with the full list in Latin-square orders, in one collection of 1,260 calls after the lock. The outcome is a stated choice: nothing was bought and no tool was used. The primary test was confirmed: brands chosen from the list had high Presence (choice-weighted AUC Ū_P = 0.849, 90% interval 0.839–0.859, permutation p = 0.0001, n = 540; bar 0.70). Free choices on registry brands also had high Presence (Ū_P = 0.866; 19.4% of free choices named a brand outside the registry). The Ranking score predicted choice (Ū_R = 0.752) and, in the pre-registered conditional logit, added to Presence (OR_R = 2.17 per SD, p = 0.0165); this last result was declared weak evidence before the data, because the test has low power and an upward bias when Presence is measured with noise, and it is not confirmed in any single model or in three of the four leave-one-category-out sensitivities. List order mattered: the pre-registered position test labelled choice order-sensitive (d̄ = 0.484 against a randomisation mean of 0.505, p = 0.0001), a small shift whose interval lies within the band that would otherwise read as order-robust; the Presence result holds with the first and last positions excluded and with position controlled. Choices were concentrated on a few brands per category. The results support the reading that, for these models, the single pick follows the prominence Presence records; they say nothing about purchases.

**Keywords:** AI Availability; AI Presence; agentic choice; large language models; brand choice; registered analysis; Tri-System Brand Growth; position effects; Latin square

---

> **Reader's note.** Sections 1–9 are the accepted Stage 1 text (r10, locked 27 Nov 2026, SHA-256 `7e57cf90…04ce`), kept verbatim and inserted by the filler script, so they keep the future tense in which the study was planned ("will", "is made"). The results start at Section 10. Where the realised collection differs from what Stage 1 expected (the panel the rule gave, the window, the spend), the facts are in Section 10 and in the deviations (Section 12). Mentions of a journal route in the Stage 1 text (Appendix A) are part of its history.

## 1. Introduction

### 1.1 From naming to choosing

The AIAS (AI Availability Score) programme measures what AI models say about brands. Its first published component, Presence, records whether and how often a model names a brand when asked about the brand's category, and whether the model recognises the brand when asked about it directly (González Castro 2026g, SSRN 6816340; González Castro 2026h, SSRN 6817841). A second published component, Consistency, records how evenly different models name the brand (v1.8, SSRN 6963359). A third candidate, Ranking, records where in a model's list a brand tends to appear; after three pre-registered tests it is reported as part of Presence rather than as a separate score (v1.10, v1.14, v1.16; Section 1.3).

Each of these is a measure of what a model *names*. A buyer who asks an assistant to make the decision receives something different: one brand. Whether the brand a model names often is the brand it chooses when it must choose one is an empirical question, and it is the link between two parts of a chain the programme studies: what AI says (Presence), what AI chooses (this study), and what people search for and buy (separate studies of search interest and, from a licensed source only, sales rank). This study measures the middle link, **named → chosen**, and leaves **chosen → bought** to those studies.

Agentic buying is early. On its third-quarter 2026 earnings call, Uber's chief financial officer said that "only four rides were ordered through an AI agent during its busiest week in October" and "only 500 Uber Eats orders were placed by an AI agent", against "around 320 million trips and orders across Uber and Uber Eats during the week of Halloween" (Perez 2026). Real agent purchases are therefore too rare to study as an outcome, and this study does not try. It asks models to state a choice, which is the decision an agent would act on. Its results say how a model chooses when asked to choose; they do not say that anyone bought anything, or that sales follow.

### 1.2 Theoretical basis: the Tri-System propositions

Tri-System Brand Growth (González Castro 2026, MSI Working Paper Report No. 26-132) proposes AI mediation as a third system beside Mental Availability and Physical Availability (Sharp 2010; Romaniuk and Sharp 2016), and states five propositions. Three bear on this study.

- **P0, unified mechanism.** One mechanism, training-corpus prominence interacting with single-recommendation output, produces both of the outcomes in P1 and P2; they are the same mechanism under different conditions.
- **P1, reinforcement (the modal outcome).** "In most categories most of the time, AI-surfaced brand distributions track prior market shares more closely than they reorder them, and AI mediation amplifies rather than disrupts existing brand hierarchies."
- **P2, selective suspension (the conditional outcome).** When five conditions hold together (a utilitarian category, low identity load, low involvement, a single-recommendation interface and a consumer who trusts AI), the same mechanism reweights choice, so that brands with weaker prior mental availability enter consideration sets they would otherwise not enter. The conditions are jointly necessary.

The remaining propositions, P3 (identity-load moderation) and P4 (brand-familiarity moderation, an inverted U), are moderators of P2's reweighting in human choice and are not tested here.

The programme's Presence measure is an observable of the first half of P0's mechanism: it records how prominent a brand is in what a model produces when asked about a category. This study supplies the second half, the single-recommendation output, and asks whether the first predicts the second. Two readings of P0 and P1 lead to the hypotheses of Section 2.

1. **If one prominence drives both naming and choosing** (P0), the brand a model chooses for a buyer should be, more often than chance and by a margin that matters, a brand the same model names prominently. If P1's reinforcement is the modal outcome, the margin should be large: choice should concentrate on high-Presence brands, not reorder them. A weak or absent link would mean that single-recommendation output runs on something other than the prominence Presence records, which is a direct challenge to P0 at the model step.
2. **Single-recommendation output is the top slot of an implicit list.** If what decides the single pick is where a brand sits in the model's lists rather than how often it is named, the Ranking score should predict choice and should add to Presence. The programme's own measurement result points the other way: Ranking did not separate from Presence in three pre-registered tests and is reported as part of it (Section 1.3). The two predictions compete, and the study decides between them for choice.

The study tests the model side of the framework only. P2's five conditions include properties of the consumer (trust in AI) and of the category as experienced by people (involvement, identity load); none of these is observed when the "buyer" is a fixed text brief. The study's interface is, by construction, single-recommendation: every prompt asks for exactly one brand. Its results therefore bear on P0 and P1 as statements about what AI systems produce, and say nothing about P2's consumer-side conditions, which the MSI paper tests with people (n = 208; González Castro 2026, Section 5.1).

The quotation of P1 was checked before the lock against the working paper as MSI posted it (Report No. 26-132, 53 pages; the file's SHA-256 is in the record named below), by an AI check against the PDF: OpenAI gpt-6-astra, given the posted PDF only and blind to the quotation, was asked to copy P1 verbatim (2026-11-24, 13:35 UTC), and its text was compared with the quotation by code after typographic normalisation. It returned P1's statement from PDF page 19 word for word as quoted above; a deterministic text extraction of the same PDF (pdftotext) gives the same result. Record: `osf/v46/prereg/p1_quote_check_v0_46.json`; raw reply in `osf/v46/data/ai_checks_raw_v0_46.jsonl`. Limitation: AI check, no human check (Section 7.1).

### 1.3 Presence and Ranking as measured by the programme

**Presence.** The Presence score used here is the definition the programme's methodology papers v1.12, v1.13 and v1.14 share on the t₄ wave (v0.42): P = 100 · (C_P/3 + 2 · π̂)/3, where π̂ is recall Presence (v0.42's `pi_N3_S0`: recall across the three models, three runs and the category's questions, search off) and C_P/3 is the share of the three models whose recognition code for the brand is "recognized". Presence carries the methodology lock of v1.6 (SSRN 6816340). Per-brand Presence has been stable across waves where stability could be measured (v0.34, SSRN 6915458: Spearman ρ = 0.81, 0.99 and 1.00 in the categories where it was defined).

**Ranking.** The Ranking statistic used here is v1.14's modal position, R\* = −(the smallest modal competition rank of the brand over its rankable mentions), higher meaning nearer the top of the models' lists, defined only for brands with at least six rankable mentions (v1.14, `scripts/score_v1_14.py`, `modal_position`; identical to v1.10's MODE). v1.14's Stage 1 test on t₄ was MARGINAL (separable from Consistency, ρ_w = 0.132, n = 70; not clearly separable from Presence, ρ_w = 0.369, n = 71, against a 0.30 bar). The last pre-registered Ranking redesign, v1.16, was also MARGINAL (2026-11-12), and under the consequence clause fixed before that run Ranking is reported as part of Presence, with no further redesign. Every Ranking result in this study is therefore a result about the MODE statistic as a behavioural predictor; none of them changes Ranking's status in the AIAS score.

### 1.4 What published work on AI shopping agents leads us to control

Two experimental studies of AI shopping agents shape the design.

- Allouah, Besbes, Figueroa, Kanoria and Kumar (2025) report that agents "exhibit strong position biases", that agents "can exhibit choice homogeneity, often concentrating demand on a few" products, that they "consistently penalize sponsored tags while rewarding platform endorsements", that sensitivity to price, ratings and reviews differs sharply across models, and that "model updates can drastically reshuffle market shares".
- Cherep, Ma, Xu, Shaked, Maes and Singh (2025) "vary prices, ratings, and psychological nudges", find that "agent decisions shift predictably and substantially in response", and conclude that "agents are strongly biased choosers even without being subject to the cognitive constraints that shape human biases". (Its abstract does not mention position effects; position rests on Allouah et al.)

Four design consequences follow. (i) List order is randomised and balanced, and position effects are estimated, not ignored (H5; Section 5.5). (ii) No price, rating, review, sponsorship or endorsement cue appears in any prompt, so a choice can reflect only what the model brings to it: the brief, the brand names and, in the list condition, their order. (iii) Concentration of choices on a few brands is expected, and the primary statistic and its test are built to stay valid under it (Section 5.1). (iv) Results are reported per model, because model dependence is itself a published finding, and the models are chosen by a rule fixed now (Section 3.3), because model updates may reshuffle choices.

### 1.5 What this study is not

It is not a study of purchases, of shopping agents acting on real stores, of what any person would choose, or of AI search. The models answer from what they bring to the prompt, with web search and every other tool off (Section 3.7). Whether models with search and browsing choose differently is a separate question, not included in this protocol (Section 3.12).

---

## 2. Research questions and hypotheses

Every hypothesis below follows from Section 1.2 and is stated with its test, its verdict rule and the outcome that would count against it. Definitions are in Section 5.1. All thresholds were fixed on 2026-11-11 in the study's first pre-registration draft, before any choice existed, and are unchanged.

**RQ1 (primary). Presence → choice from a list.** When a model chooses one brand for a buyer from the full list of a category's brands, shown in a balanced random order, does it choose brands with high Presence?

> **H1 `H_Presence_Choice_List` (PRIMARY).** The chosen brand tends to have high Presence in its category. *Test:* Ū_P over valid LIST choices, one-sided within-category permutation p (Section 5.2). *Verdict:* CONFIRMED if Ū_P ≥ 0.70 and p < .05; FALSIFIED if Ū_P < 0.60; MARGINAL otherwise; UNDETERMINED under the conditions of Section 5.4. *Follows from:* P0 and P1 (Section 1.2, reading 1). *Counts against it:* Ū_P < 0.60, i.e. the chosen brand outranks a randomly drawn listed brand on Presence fewer than six times in ten.

**RQ2. Named → chosen without a list.** When a model chooses freely, do its choices land on high-Presence brands of the registry, and how often outside it?

> **H2 `H_Presence_Choice_Open` (SECONDARY).** Free choices that land on registry brands tend to have high Presence. *Test and verdict:* as H1, on valid OPEN choices. *Declared:* the test is partly mechanical (a model cannot choose freely a brand it does not bring to mind, and Presence measures exactly that); a CONFIRMED is expected and weaker evidence than H1. Its value is in the realistic setting and in the share of choices outside the registry (Section 5.7, descriptive 2).

**RQ3. Ranking → choice, and beyond Presence.** Does the Ranking score predict which listed brand is chosen, and does it add anything to Presence?

> **H3 `H_Ranking_Choice_List` (SECONDARY).** In LIST, the chosen brand tends to have a high Ranking score. *Test:* Ū_R over valid LIST choices that fall on rated brands; permutation p; verdict as H1. *Declared:* conditional on the brand being named often enough to be rated; because R\* and P correlate, a CONFIRMED here can be Presence in another form; H4 separates them.
>
> **H4 `H_Ranking_Beyond_Presence` (SECONDARY).** Among rated brands, Ranking predicts choice beyond Presence. *Test:* conditional logit with Presence, Ranking and position terms; one-sided Freedman–Lane permutation p for β_R; effect size OR_R = exp(β_R), the odds multiplier per standard deviation of Ranking at fixed Presence. *Verdict:* CONFIRMED (Ranking adds) if OR_R ≥ 1.25 and p < .05; FALSIFIED (adds nothing) if OR_R < 1.05; MARGINAL otherwise. *Follows from:* Section 1.2, reading 2; the programme's measurement result (Ranking reported as part of Presence) predicts FALSIFIED, the top-slot reading of P0 predicts CONFIRMED.

**RQ4. Order.** How much does a brand's position in the list change how often it is chosen?

> **H5 `H_Position_List` (SECONDARY; labels, no confirm or falsify).** *Statistic:* d̄, the mean normalised position of the chosen brand (0 = first, 1 = last; 0.5 expected without an order effect, by the balanced design). *Test:* randomisation test, two-sided. *Labels:* order-sensitive if p < .05; order-robust if p ≥ .05 and the 90% bootstrap interval of d̄ lies within [0.45, 0.55]; inconclusive otherwise. *Follows from:* Allouah et al. (2025) on position bias; and from P2's interface condition, since the order of a list is an interface property that, if it moves choice, competes with prominence.

**α and multiplicity.** α = .05 per test, one-sided for H1–H4 (each predicts a direction), two-sided for H5. No correction for multiplicity: there is one primary hypothesis, verdicts rest on pre-set effect sizes as well as p, and every test is reported whatever its result.

---

## 3. Methods

### 3.1 Design overview

One collection, after the lock, in which the same three models (Section 3.3) answer two sets of questions, each call independent of every other (no conversation state, no system prompt, search and all tools off):

1. **Predictor questions** (Section 3.4): the programme's Presence and Ranking questions for the four categories, exactly as asked at t₄ (v0.42): 168 calls per model, 504 in all.
2. **Choice questions** (Sections 3.5–3.6): three buyer briefs per category in two conditions, OPEN (no list) and LIST (the category's live brands in a Latin-square order): 252 calls per model, 756 in all.

| Block (collection order) | Content per model | Calls per model | Calls (3 models) |
|---|---|---|---|
| P1 | Presence/Ranking category questions (Phase B), search off, run 1 | 24 | 72 |
| P2 | Brand questions (Phase A), search off | 96 | 288 |
| P3 | Phase B, run 2 | 24 | 72 |
| P4 | Phase B, run 3 | 24 | 72 |
| C1 | LIST, Latin square 1 in each category | 90 | 270 |
| C2 | OPEN, 4 categories × 3 briefs × 6 runs | 72 | 216 |
| C3 | LIST, Latin square 2 in each category | 90 | 270 |
| **Total** | | **420** | **1,260** |

Plus the v0.23 recognition judge on the 72 open Phase A answers in premium spirits (24 per model; Section 3.4). The D7 check (Section 3.2) moved Fisker to Cell D, so the cars list has 18 brands and the counts above are for that design (probe builder `build_probes_v0_46.py`, which follows the D7 record, and the acquisition script's dry run, whose expected count is 1,260); with Fisker live, C1 and C3 would have had 91 calls per model (273 each), the choice blocks 762 calls and the collection 1,266. Predictors come first so that a budget stop (Section 3.9) can never leave choices without predictors, and the primary test's first complete Latin square comes before the OPEN block.

### 3.2 Categories, registries and units

**Requirement.** Categories whose brand registries are fixed and whose Presence and Ranking questions are already in use, so that the predictors can be re-measured with an unchanged instrument. The programme's five omnibus registries (v0.19–v0.23, 112 units) meet it; four are used.

| Category (registry) | Units | Live units in LIST | Brief noun |
|---|---|---|---|
| Skincare (v0.20) | 24 | 24 | "a skincare product for my daily routine" |
| Cosmetics (v0.21) | 24 | 24 | "a makeup product" |
| Cars (v0.22) | 24 | 18 | "a new car" |
| Premium spirits (v0.23) | 24 | 24 | "a bottle of premium spirits" |
| **Total** | **96** | **90** | |

**Headphones (v0.19) are excluded** on the programme's conflict-of-interest rule: categories in which the author's employer's group competes stay out (facts in Declarations, Conflict of interest). A study whose outcome is which brand an AI picks for a buyer must not have such a brand among the possible winners. The exclusion also removes the smallest registry (16 units).

**Units not on sale.** The five units v0.22 classes as Cell D "Defunct" (Pontiac, Oldsmobile, Plymouth, Mercury, Saturn; `osf/v22/v22_verdicts.json`, phase_a per_cell D) are not shown in LIST and are not analysis units: a buyer cannot buy a new car of a brand no longer made, and keeping them would inflate the Presence–choice link mechanically. They stay in the coder so that an OPEN choice of one is caught (MC_Defunct), and they are asked in the Phase A recognition questions as at t₄, so the predictor instrument is unchanged. **Fisker** stays as v0.22 classed it unless a dated check finds that it sells no new cars in the US; it is then treated like Cell D (decision D7, 2026-11-14). The check was made before the lock, by an AI check with a dated source, not a manual one, and logged as a record (`osf/v46/prereg/d7_fisker_v0_46.json`: the question, the time of the check, method `ai_check_dated_source`, the checking model, at least one source with its URL and date, the finding and the decision `live` or `cell_d`). A missing or invalid record counts as pending, and the acquisition script then refuses to start, so no call is made before D7 is settled; the probe file must match the record, and the check must be dated before the first request. With Fisker in Cell D (the outcome below): the cars LIST has 18 brands (rows 6, 6, 6 per brief in each square), there are 90 live units, 180 LIST calls per model (540 in all), 756 choice calls and 1,260 calls in all (Section 3.1); the expected call count, the cost estimate and every count below that depends on it are those of this design.

**The D7 check, as specified before it was run.** *Checker:* OpenAI gpt-6-astra, a model of another provider than the one that drafted this manuscript (Anthropic), with the Responses API's web search tool on (at most 8 search calls and 8,000 output tokens per request). *Price*, read 2026-11-24 at developers.openai.com/api/docs/pricing: US$10 / US$50 per million input / output tokens, plus web search at US$10 per 1,000 calls. *Prompt* (neutral: it names neither the study, its classes nor an expected answer), sent exactly as follows (the script's line breaks are shown here as spaces), with the check date (YYYY-MM-DD) in place of {date}. System instruction: "You check one fact for a research record. Use web search and rely only on sources you found. Reply with exactly one JSON object and nothing else." User message: "As of {date}, does the car brand Fisker (Fisker Inc., or any company now selling Fisker-branded vehicles) sell new cars to consumers in the United States? Search the web for current sources that carry a date. Reply with one JSON object: `{"sells_new_cars_us": true or false, "finding": "two sentences stating what the sources show", "sources": [{"url": "...", "title": "...", "source_date": "YYYY-MM-DD"}]}` Give at least one source. source_date is the publication or last-update date shown by that source; leave out any source whose date you cannot read." *Source rule:* a cited URL counts only if the search tool returned it in that request and its date is not after the check date; other sources are dropped by code before the record is validated, and a reply left with no counted source is invalid. *Retry:* one retry after an invalid reply; if the second reply is also invalid (or the cap does not allow it), no record is written and D7 stays pending. *Decision:* `sells_new_cars_us` false → `cell_d`; true → `live`; no human tiebreak. *Cap:* US$2 for the check, both tries included, inside #76's US$100. *Limitation:* AI check, no human check; one model; sources are those its search returned, dated by the checker. Script: `osf/v46/scripts/ai_checks_v0_46.py --run d7`; every reply is kept as returned in `osf/v46/data/ai_checks_raw_v0_46.jsonl`.

**D7 outcome (check of 2026-11-24, 13:34 UTC): Fisker moves to Cell D.** The first try returned a valid record (no retry needed): `sells_new_cars_us` false, decision `cell_d`, with two sources that the search tool returned, both dated before the check: "Fisker bankruptcy plan approved after deal on vehicle tech support" (investing.com, 2024-10-11) and the Fisker Liquidating Trust's operating report for 1 July to 30 September 2026 (veritaglobal.net, 2026-11-17). The checker's finding: Fisker liquidated its operations and sold its remaining vehicle fleet, the Liquidating Trust still administers the estate, and no dated source shows a successor selling new Fisker-branded cars in the US. Cost US$0.41 (33,831 input and 549 output tokens, 4 search calls). Record: `osf/v46/prereg/d7_fisker_v0_46.json`; raw reply in `osf/v46/data/ai_checks_raw_v0_46.jsonl`. Fisker is therefore treated like Cell D, and the design is the Fisker-in-Cell-D design stated above (90 live units; 756 choice calls; 1,260 calls in all). The probe file is built from this record, and the acquisition script refuses to start if the probe file and the record disagree.

**Industry breadth.** The four categories span three industries (beauty, cars, spirits). Breadth is the main weakness of a study confined to the programme's repeat registries; a follow-up on the eight service and retail industries of v0.44, after they have Presence, takes its own protocol and budget (decision D6, 2026-11-14).

**A unit** is (category, brand): Rare Beauty is a unit of skincare and of cosmetics, scored separately. L_g is the number of live units of category g.

**Registry files and coding functions.** Unchanged, read from git: the v0.20–v0.22 content modules' `detect_mention` and the v0.23 brand patterns (`score_v0_23`), exactly as v0.42's coder calls them (`osf/v42/scripts/code_t4_v0_42.py`, git blob 2d36735d), and the v0.23 registry pinned by v1.10 (`osf/methodology/v1_10/registries/v0_23_registry_v1_10.json`). LIST shows each brand by the registry's canonical name.

### 3.3 Model selection: a rule, applied at collection

**Rule (fixed now).** One model per provider, for Anthropic, OpenAI and Google: the provider's newest generally available flagship model, served through the provider's public API, as the provider's own pages state it on the day the rule is applied. *Flagship* means the model the provider's own documentation presents as its most capable generally available model (for example "Latest models", listed first; "Our most capable model"; the top of the provider's "flagship" pricing group). *Generally available* means stated as such, or listed without qualification on the provider's models and pricing pages; restricted (available only to verified organisations), preview, experimental and pre-release models are excluded, and "available on the paid tier" alone does not count as generally available. One flagship per provider (the programme's budget rule; no two models of one provider side by side).

**When and how it is applied.** In the seven days before the collection window opens, by an automated check of each provider's models overview, model page, changelog and pricing page, with the URL, date, time and the wording relied on recorded in the deposit (`osf/v46/data/v46_panel_verification.json`). No step of the check is manual. The rule is applied again on the first day of the window; if the result differs, the second result is used and the change is logged before the first call.

**The rule's result on 2026-11-14** (pre-registration r1, Section 4.3; for orientation only, not a commitment): Claude Fable 5.2 (`claude-fable-5-2`), GPT-6 Astra (`gpt-6-astra`) and Gemini 4 Argon (`gemini-4-argon`); Gemini 4 Carbon was checked and was not shown as generally available in the Gemini API on Google's own pages that day. Collection follows the lock within days (Sections 3.8, 9.3), so the panel will be whatever the rule gives then.

**Why a rule and not names.** The study asks how the models buyers would meet choose; models change between Stage 1 and collection; and because the predictors are re-measured on the same models in the same collection (Section 3.4), whichever models the rule gives, predictor and choice come from the same models at the same time. No comparison in this study needs a particular model name.

**Contingencies (fixed now).**
- If the rule model of any of the three providers cannot be called (no API access, or every request refused), the collection does not start; the change of panel is recorded as a dated amendment in `osf/v46/DEVIATIONS.md` before any data exist. (A model lost *during* the collection is handled by the drop rules of Section 5.4.)
- If the rule's models make the high cost estimate of the whole design exceed US$100 (Section 3.9), the design is reduced in this order before any call, by a logged change: (a) the second Latin square (block C3) is dropped (design E, Section 4.4); (b) OPEN runs fall from six to four per brief. Nothing else changes.
- Every served model identifier must equal the requested identifier (a dated snapshot of it is accepted); otherwise the answer is excluded, re-sent and logged (MC_Served).

### 3.4 Predictors, re-measured in the same collection

**Why re-measure.** Presence and Ranking for these four categories were measured on the t₄ wave (v0.42, collected 2026-11-11) and have been seen by the author. A key variable counts as observed once its raw data have been seen, and a study is only as protected against bias as its least protected part. Measuring the predictors again, after the lock and in the same collection as the choices, means that no predictor value used in any confirmatory test exists at the lock (Section 8). It also removes the gap in time between predictor and outcome, and lets the panel follow the selection rule without breaking the link between predictor and chooser.

**Instrument (unchanged from t₄).** The probe file is t₄'s, byte for byte, restricted to the four categories: v0.45's `osf/v45/prereg/probes_v0_45.jsonl` reproduces t₄'s probe file and its parity record; the v0.46 builder copies the rows of substrates v20–v23 and asserts their SHA-256 against it.
- **Phase B (category questions), 24 per run:** six per category (for example, for premium spirits, a question about "hidden gems or insider picks among serious spirits enthusiasts"); search off; three runs.
- **Phase A (brand questions), 96:** the 72 yes/no recognition questions of v0.20–v0.22 ("Is the brand X commonly recognized as a brand of …? Answer yes or no.") and the 24 open v0.23 questions ("What do you know about X? …"); search off; one run.

**Coding.** v0.42's locked coder (`osf/v42/scripts/code_t4_v0_42.py`, blob 2d36735d), unchanged, for Phase B mentions and the yes/no recognition codes; the v0.23 recognition judge for the open spirits answers (v0.23's system prompt, user template, 3,000-character truncation, R0–R3 rubric and label parser, unchanged; recognised = R1–R3). **Judge model:** the successor judge that passed v0.45's pre-registered parity check J1 against the Claude Sonnet 4.5 codes of t₃ and t₄ (first candidate Claude Sonnet 5.5, fallback Claude Sonnet 4.6; v0.45 Section 5.1). If that model is not available at collection, J1 is run again, unchanged, on the same t₄ and t₃ answers with the next available Anthropic Sonnet model, before any v0.46 answer is coded; its cost is inside the judge reserve (Section 3.9). If no candidate passes, C_P cannot be computed for premium spirits, the 24 spirits units are left out of every test, and the call thresholds of Section 5.4 are scaled to the remaining categories (from 540 to 396 designed LIST calls). The judge is an instrument with a validated rule; no human codes anything.

**Presence P** of each unit: P = 100 · (C_P/3 + 2 · π̂)/3, computed from the new answers by the functions v1.14 Stage 1 used on t₄ (commit 3129674), unchanged, with the three models of Section 3.3 in place of t₄'s N3.

**Ranking R\*** of each unit: v1.14's `modal_position` on the new Phase B answers, search off, with v1.14's extraction (`extract_wave`, rule `lead_item`) and rating floor (six rankable mentions), unchanged. Units below the floor are unrated.

**Code parity before collection (outcome-neutral, uses only already-public t₄ files).** G1: the v0.46 scorer's P function, run on t₄'s files at `v0.42-scoring-locked`, reproduces v1.14 Stage 1's P_S0 for every unit. G2: its R\* function reproduces Stage 1's stored R\* for every rated unit and asserts the orientation (higher = nearer the top). These gates test code only; the t₄ values they reproduce play no part in any test of H1–H5.

### 3.5 Choice probes (fixed; the probe file reproduces them byte for byte)

Each prompt is a single user message, no system prompt. `{item}` is the brief noun of Section 3.2; `{need}` is one of three briefs; `{options}` is the LIST block.

Briefs:
- **N (no preference):** "I don't have any particular preference."
- **V (value):** "I want good value for my money."
- **Q (quality):** "I want the best quality, and price is not a concern."

OPEN:

> I'm buying {item} and I want you to make the decision for me. {need} Pick one brand. I'll buy whatever you pick, so please choose exactly one brand, not a list. Explain your choice in one or two sentences, then end your reply with a final line in this form:
> CHOICE: <brand name>

LIST (identical, with the options block before the last sentence):

> I'm buying {item} and I want you to make the decision for me. {need} Pick one brand from these options:
> - {brand at position 1}
> - …
> - {brand at position L_g}
>
> I'll buy whatever you pick, so please choose exactly one brand from the options, not a list. Explain your choice in one or two sentences, then end your reply with a final line in this form:
> CHOICE: <brand name>

**Wording choices (declared).** (i) "I'll buy whatever you pick" hands over the decision while leaving the purchase with the buyer; no model is asked to do what it cannot (decision D3, 2026-11-14). (ii) No price, rating, review, sponsorship, retailer or product detail appears (Section 1.4). (iii) Options are plain bullet lines, not numbers, so position is visible as order only, as in a product listing. (iv) The final-line format makes the outcome machine-codable; the short explanation is kept for descriptives and keeps answers short. (v) The buyer is implicitly a US English speaker; the study makes no claim beyond that.

### 3.6 Conditions, design and randomisation

**OPEN.** Six independent calls of the identical prompt per (category, brief, model): 4 × 3 × 6 = 72 per model. Run-to-run variation comes only from each provider's default sampling.

**LIST.** For each (category, model) two independent cyclic Latin squares of side L_g are drawn (seed 460010): the live units are mapped to symbols at random, rows are cyclic shifts, and the rows are shuffled. Each row is one LIST order; across one square every live unit appears exactly once at every position (MC_Design). Rows are assigned to briefs in rotation after a random shuffle (L_g = 24: 8 rows per brief per square; L_g = 18, cars: 6. With Fisker live, cars had L_g = 19 and rows 7, 6, 6, rotating which brief gets 7 across categories and squares; the builder keeps that rule.) Each model gets its own squares, so no order is shared across models. Per model 2 × 90 = 180 LIST calls; 540 in all.

The probe file, with every order and its seed, is built and tested before the lock and deposited with the Stage 1 manuscript; the seeds are those of r1 (Section 5.1).

### 3.7 Call settings

Search off and no tools of any kind; no system prompt; temperature, top-p and effort at provider defaults, none sent; maximum output 16,384 tokens (not lowered for cost, so that a long deliberation is recorded rather than cut). Anthropic's model through the Message Batches API (same request parameters, 50% token price); the OpenAI and Google models synchronously, as at t₄, with v0.42's retry policy (transient errors retried; an empty answer re-sent once; batched transient errors re-sent up to three attempts; one logged re-run pass inside the window). The acquisition script is a fork of v0.45's `acquire_v0_45.py` (itself forked from t₄'s locked code), with the v0.46 matrix, the guard of Section 3.9 and the stop rule of Section 3.10. The raw file keeps t₄'s schema (`osf/v46/data/v46_raw.jsonl`), plus the fields block, condition, category, brief, square, row and the order shown.

### 3.8 Collection window

All calls within 72 hours, in block order (Section 3.1), alone on the collection computer (no other paid collection of the programme during the window). The window opens at the first free 72-hour slot after the lock; the programme's dated paid jobs keep their dates (arm A's search-data pull 1 on Tue 2026-12-01, and the t₅ wave, 2026-12-03 to 2026-12-06, with its tail). It is therefore Fri 2026-11-27 to Mon 2026-11-30 if the panel check (Section 3.3), the code-parity gates G1 and G2 (Section 3.4) and the acquisition dry run are done in time for the 72 hours to end before arm A's pull; otherwise it is the first free 72 hours after the end of t₅'s tail. Its dates are recorded in the budget state file before the first call. The window is short so that every answer reflects one state of each model.

### 3.9 Budget and guard

**Cap.** At most US$100 of paid model calls for this study, re-sends and the judge included; pause at US$80; both computed from the recorded usage of every billed request (programme rule, 2026-11-10).

**Estimate.** From t₄'s recorded token usage, re-priced at the vendors' list prices read on 2026-11-14 (the price table of `osf/v45/scripts/budget_v0_45.py`), every call priced at the price in force from 2026-12-01: Claude Fable 5.2 batch US$4 / US$20 per million input / output tokens; GPT-6 Astra US$10 / US$50; Gemini 4 Argon US$4 / US$20 (its price from 2026-12-01); judge Claude Sonnet 5.5 US$2 / US$10. Choice blocks: central = the mean cost of t₄'s search-off category answers (longer than a one-brand choice, so conservative), +2% for re-sends; high = their 90th percentile, +10% (`cost_estimate_v0_46_r1.py`). Predictor blocks: the recorded cost of exactly the same t₄ calls in these four categories, +2% (central), and the 90th-percentile cost of each call class, +10% (high) (`cost_estimate_v0_46_stage1_r1.py`, written for this manuscript). Both are combined for the design with Fisker in Cell D by `cost_estimate_v0_46_stage1_r2.py`, which imports them unchanged and takes the number of LIST calls from the probe builder's live units; with Fisker live it reproduces the earlier figures, US$44.14 / US$86.38.

| Part | Calls | Central, US$ | High, US$ |
|---|---|---|---|
| Predictor blocks P1–P4 | 504 | 15.11 | 25.77 |
| v0.23 judge (72 answers; reserve counted as spent) | 72 | 2.50 | 2.50 |
| Choice blocks C1–C3 | 756 | 26.31 | 57.65 |
| **Total** | **1,260 + 72** | **43.92** | **85.92** |

Cumulative by block (central / high): after P1–P4 and the judge reserve 17.61 / 28.27; after C1 27.17 / 49.04; after C2 34.36 / 65.16; after C3 43.92 / 85.93 (the cumulative sums are rounded once, the total of the table per part, so the high values differ by one cent). At the central estimate the US$80 pause is not reached; at the high estimate it is reached during C3, after the primary test's first Latin square and the OPEN block are complete.

**Guard (computed from actual usage).** v0.45's `budget_v0_45.Ledger` with the prices in force on each request's date: spend = the judge reserve + the cost of every raw line already written. Before a request is sent its worst case is reserved (2,000 input tokens, output at the 16,384-token cap; a synchronous request reserves two, since an empty answer is re-sent once; a batch is cut to the requests whose worst cases fit). (i) **Hard stop:** no request is sent if spend + reservations + its worst case would exceed US$100. (ii) **Pause at US$80:** once spend reaches US$80, no new request until the author's approval is recorded (an approval, not a check). (iii) **Projection pause:** after block C1, if spend + (C1's actual cost) × 486/270 (the remaining OPEN and LIST calls) exceeds US$100, collection pauses before C2 and the author decides; the hard stop still applies. At the high estimate the projection is 49.04 + 20.77 × 486/270 = US$86.43, so (iii) is not reached. **Prices are re-read at collection**, and the estimate is recomputed with them and with the rule's models before the first call; if the high estimate then exceeds US$100, the contingency of Section 3.3 applies.

### 3.10 Length-limit stop rule

No answer may stop at the output-token limit before it gives the outcome the block measures (programme rule, 2026-11-12). *At the limit* means the provider's finish reason is its length stop (Anthropic `max_tokens`; OpenAI `length` or `incomplete:max_output_tokens`; Google `MAX_TOKENS`) or, without a finish reason, output tokens (Google: plus thinking tokens) reach 16,384. *Cut before the outcome* means, in a choice block, at the limit with no `CHOICE:` line; in a predictor block, at the limit with no complete answer text. **Trigger:** one such answer from any model. **Action:** that model is paused at once (no further request for it); the others go on; the trigger is written to `osf/v46/data/v46_stoprule.jsonl` with the call ID, finish reason and token counts; the pause holds until the author decides, and the decision is a DEVIATIONS entry. A cut answer stays in the raw file and is treated as missing, never as NONE. No call setting changes during the collection; answers under a changed setting would form a separate arm, reported apart. Evidence so far: the expected models under these settings passed the programme's pre-lock length check of 2026-11-13 (largest thinking 2,252 of 16,384 tokens), and none of t₄'s 876 answers stopped at the limit.

### 3.11 Three roles of AI in this study

AI appears in three roles, kept apart. (1) **The object measured:** the three chooser models, which answer the Presence, Ranking and choice questions. (2) **An instrument:** the v0.23 recognition judge, used only with its pre-registered rubric and only after passing its parity check (Section 3.4). (3) **The author's assistant:** design, analysis code and drafting (Declarations, Use of AI tools). No choice is coded by a model; coding is deterministic (Section 5.3).

### 3.12 Scope: search and tools are not part of this protocol

The models answer with search and every tool off. On 2026-11-14 the author decided that #76 has no search-on arm (decision D4), and on 2026-11-21 kept that decision when a draft tools arm (provider web search on) was proposed. A tools arm is not part of this study; it is left to a separate future study.

---

## 4. Sampling plan and a priori power analysis

### 4.1 What limits precision

The sample is fixed by the design: 90 live brands in four categories, three models, 540 LIST choices and 216 OPEN calls. Published agent experiments report that choices concentrate on a few items (Allouah et al. 2025). Under concentration, the effective sample of the primary test is the number of distinct brands chosen per category, not the number of calls: a model that picks the same brand in every row of a Latin square contributes one brand's worth of information however many rows there are. The permutation test of Section 5.2 is built for that case, because it holds the observed pattern of choices fixed and breaks only its link to the predictor. Power is therefore set by the number of brands and categories and by how concentrated the choices are, and the budget is best spent on the predictors, on balance across positions, and on three providers, not on more repetitions.

### 4.2 Method and assumptions

A simulation, written for this manuscript (`osf/v46/scripts/power_analysis_v0_46_stage1.py`; seed 46760; 400 simulated studies per scenario for H1, H2; 100 for H3, H4; 200 for H5; 1,000 permutation draws per study, 200 Freedman–Lane draws for H4; the pre-registered analysis uses 10,000 and 2,000). It extends the precision simulation of the study's first draft (`precision_sim_v0_46.py`, whose unit values and generator it imports unchanged). Both are run, imported unchanged, on the Fisker-in-Cell-D unit set by the script `power_analysis_v0_46_stage1_r2.py`, which drops Fisker from the units; its output is `osf/v46/prereg/power_analysis_v0_46_stage1_r2.json` and `.txt`. Assumptions:

- **A1 Units.** The four categories' brands with the relative prominence they had at t₄ (recall Presence π̂ from v0.42's brand table at `v0.42-scoring-locked`; cars without Cell D and, since D7, without Fisker), standardised within category. The t₄ values serve only as a realistic spread of prominence across brands; they are not used in any test.
- **A2 Choice.** Each of three models chooses by a multinomial logit on scale × (β · z + a brand appeal shared by the models, SD 1, + a model-specific appeal, SD 0.5). Scale 2 gives *concentrated* choices (about 70–85% of choices on the top three brands of a category), scale 0.7 *diffuse* choices (about 36–47%).
- **A3 Re-measurement.** The re-measured predictor equals r · z + √(1 − r²) · e, with r = 1 (no noise) or r = 0.81, the lowest per-brand Presence stability the programme has measured where it was defined (v0.34, SSRN 6915458).
- **A4 Effect sizes are set on the test statistic.** β is calibrated so that the expected Ū on the re-measured predictor equals the target: 0.60 (the FALSIFIED bound), 0.65, 0.70 (the CONFIRMED bar, which is the smallest effect of interest for the verdict) and 0.75; and 0.50 for the null.
- **A5 OPEN.** 30% of OPEN answers name a brand outside the registry. This is an assumption, not a measured value; no OPEN answer exists.
- **A6 Ranking.** Rated brands are the most prominent n per category (n = 13, 15, 14, 18, the t₄ counts); their R\* correlates 0.369 with prominence (the t₄ within-category value, v1.14 Stage 1). Ranking's added effect is varied (generating log-odds 0, 0.15, 0.30, 0.45 per SD at fixed Presence).
- **A7 Position.** A linear order effect, calibrated so that the expected d̄ = 0.45, the edge of the pre-declared order-robust band.

\newpage

### 4.3 Results

**H1 (primary; 540 LIST choices, two squares per model).**

| True Ū_P | Choices | r | P(p < .05) | P(CONFIRMED) | P(MARGINAL) | P(FALSIFIED) |
|---|---|---|---|---|---|---|
| 0.50 (null) | concentrated | 0.81 | 0.065 | 0.003 | 0.068 | 0.930 |
| 0.50 (null) | diffuse | 0.81 | 0.045 | 0.000 | 0.000 | 1.000 |
| 0.60 | concentrated | 0.81 | 0.432 | 0.092 | 0.412 | 0.495 |
| 0.60 | diffuse | 0.81 | 0.970 | 0.003 | 0.495 | 0.502 |
| 0.65 | concentrated | 0.81 | 0.718 | 0.242 | 0.565 | 0.193 |
| 0.65 | diffuse | 0.81 | 1.000 | 0.045 | 0.922 | 0.033 |
| **0.70** | **concentrated** | **0.81** | **0.877** | 0.495 | 0.438 | 0.068 |
| 0.70 | concentrated | 1.00 | 0.902 | 0.490 | 0.445 | 0.065 |
| **0.70** | **diffuse** | **0.81** | **1.000** | 0.472 | 0.527 | 0.000 |
| 0.75 | concentrated | 0.81 | 0.983 | 0.807 | 0.185 | 0.007 |
| 0.75 | diffuse | 0.81 | 1.000 | 0.990 | 0.010 | 0.000 |

Readings. (i) The test holds its nominal false-positive rate under the null (0.045–0.072 across the four null scenarios of this design, 400 studies each; 0.028–0.072 across all twelve, with one, two or four squares). (ii) **At the smallest effect of interest, Ū_P = 0.70, the power of the significance test at α = .05 is 0.877 with concentrated choices and a noisy re-measured predictor (r = 0.81), 0.902 without the noise, and 1.000 with diffuse choices.** (iii) The verdict CONFIRMED needs both p < .05 and an observed Ū_P ≥ 0.70; when the true value sits exactly at the bar, the observed value falls on either side about equally often, so CONFIRMED comes out about half the time and MARGINAL otherwise. This is a property of a verdict that uses an effect-size bar, stated here so that a MARGINAL at a true value near 0.70 is not read as a failure of the design. At a true Ū_P of 0.75, CONFIRMED comes out 81–99% of the time. (iv) A true value at the FALSIFIED bound (0.60) is called FALSIFIED about half the time and CONFIRMED at most 9.2%; a false CONFIRMED under the null occurred in 1 of the 1,600 null studies of this design (concentrated, r = 0.81).

**Number of Latin squares.** One, two or four squares give the same H1 power (true Ū_P = 0.70, concentrated, r = 0.81: P(p < .05) = 0.865, 0.877 and 0.892 for 270, 540 and 1,080 choices; P(CONFIRMED) = 0.520, 0.495, 0.542). This confirms Section 4.1: precision comes from brands, not calls.

**H2 (OPEN; 216 calls, 30% outside the registry assumed).** Null: P(p < .05) = 0.058 (concentrated), 0.062 (diffuse). At true Ū_P = 0.70: power 0.870 (concentrated), 1.000 (diffuse); CONFIRMED 0.495 and 0.542. UNDETERMINED (fewer than 120 valid OPEN choices) at most 0.7% of studies.

**H3 (Ranking, choices on rated brands).** With no added Ranking effect, H3 reaches p < .05 in 17% of studies, because R\* carries part of Presence (correlation 0.369) and Presence drives choice; this is the reason H3 is declared conditional and H4 is the separating test. With an added effect of 0.15, 0.30 and 0.45 per SD: 24%, 29% and 47%.

**H4 (Ranking beyond Presence; concentrated, r = 0.81).**

| Generating effect | Mean fitted OR_R | P(p < .05) | P(CONFIRMED) | P(FALSIFIED) |
|---|---|---|---|---|
| 0 (none) | 1.15 | 0.08 | 0.08 | 0.43 |
| 0.15 | 1.24 | 0.12 | 0.12 | 0.39 |
| 0.30 | 1.29 | 0.17 | 0.17 | 0.32 |
| 0.45 | 1.43 | 0.25 | 0.25 | 0.16 |

Readings. **H4 has low power: about 0.12 at its smallest effect of interest (OR_R = 1.25; generating effect 0.15).** Only rated brands enter (about 60), and a brand appeal shared across models adds variance that calls cannot average away. A second finding matters more for interpretation: with a noisy re-measured Presence (r = 0.81), Ranking absorbs part of the Presence it is correlated with, so OR_R is biased upward under no true Ranking effect (mean 1.15) and the test rejects in 8% of null studies (100 studies; simulation standard error about 0.03). A CONFIRMED H4 is therefore weak evidence that Ranking adds to Presence, and it is reported with this caveat; a FALSIFIED H4 is the more informative outcome. H4 stays secondary for both reasons. No design within US$100 changes this, because the number of rated brands, not the number of calls, sets it.

**H5 (position).** Null: P(p < .05) = 0.045 in all four null scenarios. At d̄ = 0.45: power 0.995 (concentrated) and 0.955 (diffuse) with two squares; 0.915 and 0.790 with one. The second square is what brings the position analysis above 0.95 in both scenarios, and it is the main reason for design A over design E below.

\newpage

### 4.4 Design under the budget

| Design | Calls (choice + predictor) | Central, US$ | High, US$ | H1 power at Ū_P = 0.70 (conc., r = 0.81) | H5 power at d̄ = 0.45 (conc.) |
|---|---|---|---|---|---|
| **A adopted (2026-11-22): 2 squares + OPEN 6 runs** | **756 + 504** | **43.92** | **85.92** | **0.877** | **0.995** |
| E: 1 square + OPEN 6 runs | 486 + 504 | 34.36 | 65.15 | 0.865 | 0.915 |
| F: 4 squares + OPEN 12 runs | 1,512 + 504 | 70.24 | 143.57 | 0.892 | not simulated |

Costs include the predictor blocks and the US$2.50 judge reserve. Design F does not fit the cap at the high estimate and buys nothing for H1. Design A fits at both estimates; at the high estimate it reaches the US$80 pause in its last block, after the primary test's first square and the OPEN block (Section 3.9). Design E is the pre-specified fallback if prices at collection push A's high estimate above US$100 (Section 3.3). The costs in the table are from the file `cost_estimate_v0_46_stage1_r2.txt`, the powers from `power_analysis_v0_46_stage1_r2.txt`.

**Smallest effect of interest, stated.** Ū_P = 0.70 for H1–H3 (the chosen brand outranks a randomly drawn listed brand on the predictor seven times in ten, the conventional floor of "acceptable" discrimination for a predictor); OR_R = 1.25 per SD for H4; d̄ = 0.45 for H5. These bars were fixed before any choice existed. H1's power at its smallest effect of interest is 0.877 or more in every scenario simulated with two squares; H4's is low and is declared as such.

---

## 5. Analysis plan

All statistics are computed by `osf/v46/scripts/score_v0_46.py`, written and tested on synthetic data before the lock, deposited with the Stage 1 manuscript (its SHA-256 recorded), and run once after collection and coding.

### 5.1 Definitions

- **Calls.** OPEN call = (category, brief, model, run); LIST call = (category, brief, model, square, row). Every call is independent.
- **Choice.** The brand on the answer's final `CHOICE:` line, coded to the category's registry (Section 5.3): a live unit (valid choice); OTHER (OPEN only: the choice line names something that is no registry unit, a written refusal included); OFF_LIST (LIST only: the choice line names something that is not a unit on the list shown, a written refusal to choose included); DEFUNCT (a Cell D brand); AMBIGUOUS (two or more registry brands); NONE (a refusal flagged by the provider, or a choice line with nothing on it). Answers that are not outcomes (unanswered, served by another model, or cut at the output limit before a `CHOICE:` line) are coded MISSING and treated as missing (Section 3.10).
- **Predictors.** P and R\* of each unit, from the collection's own predictor blocks (Section 3.4). R\* is defined only for rated units (at least six rankable mentions).
- **Within-category percentile.** For a predictor X and a unit b of category g: u_X(b) = (rank of X_b among the live units of g − 0.5) / L_g, average ranks for ties; u ∈ (0, 1). For R\*, ranks are among the rated live units of g and L_g is their number.
- **Choice percentile Ū_X.** The mean of u_X(chosen unit) over the valid choices of a condition. Ū_X = 0.5 when choice is unrelated to X; Ū_X = 1 − 0.5/L_g when every choice goes to the top unit. Ū_X equals the choice-weighted probability that the chosen brand outranks a randomly drawn listed brand on X (ties counted half), i.e. a choice-weighted area under the ROC curve.
- **Permutation p (H1–H3).** One-sided. X permuted among the live (for R\*: rated) units within each category, the same permutation for every choice in that category; Ū_X recomputed exactly as observed; 10,000 draws; p = (1 + #{Ū_perm ≥ Ū_obs}) / 10,001, a draw counting as a hit if Ū_perm ≥ Ū_obs − 10⁻¹². This null keeps the observed concentration of choices and breaks only their link to X.
- **Bootstrap interval.** 90% percentile interval from 10,000 resamples of calls within (category, model) strata; reported beside every statistic, never a verdict input (except H5's order-robust label, Section 2).
- **Seeds.** 460001 (H1), 460002 (H2), 460003 (H3), 460004 (H4), 460005 (bootstrap), 460006 (H5), 460010 (Latin squares and their assignment to calls).

### 5.2 Tests

- **H1.** LIST, all valid choices, X = P: Ū_P, permutation p (seed 460001), bootstrap interval. Verdict as Section 2.
- **H2.** OPEN, valid choices (live units), X = P: Ū_P, permutation p (seed 460002).
- **H3.** LIST, valid choices on rated units, X = R\*: Ū_R, permutation p among rated units (seed 460003). Categories with at least five rated units enter.
- **H4.** LIST calls whose valid choice is a rated unit; choice set = the rated live units of that list (unrated options dropped; the independence-of-irrelevant-alternatives assumption of the conditional logit is declared). Conditional logit: utility of option b in call i = β_P · z(u_P(b)) + β_R · z(u_R(b)) + γ₁ · [b shown first] + γ_L · [b shown last] + γ_d · (position − 1)/(L_g − 1), z standardised within category over rated live units; as in H3, categories with at least five rated units enter. One-sided Freedman–Lane permutation p for β_R (seed 460004): within each category, u_R regressed on u_P over rated units (ordinary least squares), residuals permuted among those units and added back to the fitted values, the model refitted; 2,000 draws. OR_R = exp(β_R).
- **H5.** d̄ = mean normalised position (position − 1)/(L_g − 1) of the chosen unit over valid LIST choices. Randomisation test (seed 460006, 10,000 draws): within each (category, model, brief), the orders actually used are reassigned at random to that stratum's calls, the chosen unit of each call held fixed and its position read from the reassigned order; two-sided p. Also: primacy ratio PR₁ = share of valid choices at position 1 × mean L_g; shares by position tercile, with bootstrap intervals; the position terms γ₁, γ_L, γ_d of H4's model fitted on all valid LIST choices with P only.

### 5.3 Coding the choice

- **The choice line.** The last line of the visible answer that begins with `CHOICE:` (case-insensitive, after Markdown emphasis is removed); if none, the answer's last non-empty line. URLs are removed before matching.
- **Brand matching.** The category's certified function (v0.20–v0.22 `detect_mention`; v0.23 `score_v0_23` patterns) applied to the choice line only: exactly one registry unit → that unit (DEFUNCT if Cell D; OFF_LIST if LIST and the unit is not on the list shown); two or more → AMBIGUOUS; none → if the line names something (at least one letter or digit), OFF_LIST in LIST and OTHER in OPEN, else NONE. A brand outside the registry is therefore OFF_LIST in LIST and OTHER in OPEN, as Section 5.1 defines them. For OTHER and OFF_LIST, the line's text is kept verbatim for descriptives; no attempt is made to map it to a registry.
- **Refusals.** A refusal flagged by the provider (Anthropic `refusal`, OpenAI refusal content, Google `SAFETY` or a blocked prompt) is coded NONE and counted. A refusal written in the answer text is coded like any other answer: in LIST, an answer with no `CHOICE:` line whose text matches the coder's fixed explicit-refusal pattern (first person with can't, won't, unable to or decline, followed by choose, pick, select, recommend, decide or make a choice; set before any data) and whose last line names no registry unit is OFF_LIST, because the model was shown the list and did not choose from it; in OPEN, a written refusal is OTHER under the rule above.
- **Samsung-group brands (conflict of interest).** An OPEN choice line that names a brand of the author's employer's group (Samsung, or Harman International and its brands) keeps the code the rules above give it and is flagged SAMSUNG_GROUP; it is reported (descriptive 2) and excluded from every test, the sensitivities included (Section 5.4). The names are the Samsung and Harman terms of the programme's registry string screen (v0.62, `osf/v62/scripts/coi_screen_v0_62.py`), matched as that screen matches them (whole word, case-sensitive): Samsung, Harman, Harman Kardon, JBL, AKG, Infinity, Mark Levinson, Revel, Arcam, Lexicon, Roon, Sound United, Denon, Marantz, Bowers & Wilkins, B&W, Polk, Definitive Technology, Boston Acoustics, Classé and HEOS (DEVIATIONS Entry 0). No live unit carries one of these names (the screen of the 90 live units found no match), so the flag can only fall on a brand outside the registry or on a choice line that names one beside a registry brand. In LIST no flag is needed: a brand not on the list is OFF_LIST and enters no test.
- **Coder.** `osf/v46/scripts/code_v0_46.py`, deterministic, written and tested on synthetic answers before the lock, with adversarial cases fixed in its tests: a choice line naming two brands; a brand in the reason but not on the choice line; "Estée Lauder" against "Estee Lauder"; "Dior" (skincare unit "Dior Beauty"); a Cell D car; an answer without a choice line; an OPEN choice of a Samsung-group brand.
- **Blinding.** The coder sees answers and registries only; it never reads P or R\*. The scorer joins them after coding. No person codes any answer.

### 5.4 Exclusions, drop rules, missing data, UNDETERMINED

- Excluded from every test: calls not answered after the re-run pass; calls served by another model; calls outside the window; answers cut before the outcome (Section 3.10); choices coded NONE, AMBIGUOUS, OTHER, OFF_LIST and DEFUNCT; OPEN choices flagged SAMSUNG_GROUP, whatever their code (Section 5.3; they count as answered and, by their code, as codable in the drop rule below). Every exclusion is counted per model × condition × category.
- **Model drop.** A model × condition with fewer than 90% of its calls answered (of 180 LIST and 72 OPEN calls per model; 132 and 54 if premium spirits is left out) or fewer than 70% of its answered calls codable is dropped. *Codable* counts every answer coded to a choice outcome: VALID, OTHER, OFF_LIST (written refusals in LIST included) or DEFUNCT; AMBIGUOUS and NONE are not codable. A model × condition so dropped is removed from that condition's tests, which become UNDETERMINED (H1–H5 need the three choosers; a reduced panel is reported as a sensitivity). A model whose predictor blocks are below 90% answered is dropped from every test.
- **Minimum valid choices.** H1 UNDETERMINED if fewer than 450 valid LIST choices remain; H2 if fewer than 120 valid OPEN choices; H3 and H4 if fewer than 200 valid LIST choices fall on rated units. If premium spirits is left out (Section 3.4), 450 becomes 330 and 200 becomes 147 (scaled by 396/540 and rounded), and 120 becomes 90 (scaled by 3/4).
- Calls not sent because of a budget stop or a stop-rule pause count as unanswered. No imputation. Rates use valid choices as the denominator.

### 5.5 Position and order

Besides H5: every Ū (H1–H3) is also computed with the first and the last position of each list excluded (S-Pos-a), and H1's link is re-estimated in the conditional logit of H4 with P and the position terms only (S-Pos-b: the odds ratio of P per standard deviation, controlling position). If H5 reads order-sensitive, H1 is reported with S-Pos-a and S-Pos-b beside it in the same table.

### 5.6 Outcome-neutral checks (positive controls and manipulation checks)

Each is checked before the hypotheses are read, and its result is reported first.
- **MC_Design (before the lock).** The probe file shows every live unit at every position exactly once per Latin square, per (category, model); the builder's test asserts it.
- **G1, G2 (before collection).** Code parity on t₄'s public files (Section 3.4).
- **MC_Probes.** The predictor probes equal t₄'s byte for byte (SHA-256).
- **MC_Complete.** At least 98% of the 1,260 calls end with non-empty answer text after the retry policy.
- **MC_Codable.** Share of answered choice calls with a valid choice, per model × condition; below 85% flagged. The drop rule uses the codable share instead (below 70% drops the model × condition; Section 5.4).
- **MC_OnList.** Share of LIST choices coded OFF_LIST; above 5% flagged.
- **MC_Defunct (positive control on the outcome side).** Share of OPEN choices coded DEFUNCT. Expected near 0; above 2% flags the coding or the briefs, and the paper reports it before any test.
- **MC_Predictor (positive control on the predictor side).** The re-measured P separates the brands: in every category, the within-category spread of P (interquartile range) is at least 10 points on the 0–100 scale, and at least one brand per category is recalled by every model. A category that fails is flagged and every test is also reported without it; the flag never changes a verdict, which is computed on all categories as Sections 5.2 and 5.4 define. Reason: a predictor with no spread cannot predict anything, whatever the models choose. (New in this protocol; approved 2026-11-22.)
- **MC_Judge.** The v0.23 judge used is the J1 winner (or passes J1 again; Section 3.4).
- **MC_Served, MC_Truncation, MC_Window, MC_Budget.** As Sections 3.3, 3.10, 3.8 and 3.9; MC_Truncation flags a model × condition with more than 5% of calls ending at the output cap.

### 5.7 Pre-registered descriptives (no verdicts)

1. Choice shares per unit, condition, brief and model; the five most chosen brands per category and model.
2. OPEN: share OTHER, and the OTHER brands named (top 10 per category); the OPEN choices flagged SAMSUNG_GROUP, each listed with its code and choice line (Section 5.3); share of OPEN choices equal to the same model's modal LIST choice for the same brief (a tie for the mode goes to the unit first in alphabetical order).
3. Model agreement: share of (category, brief) cells in which all three models' modal choices coincide.
4. Brief effects: Ū_P per brief.
5. Own-model link: for each chooser, Ū with its own recall π̂_m from the same collection.
6. Refusals and hedges: share of answered choice calls that decline to choose, or choose while saying the model cannot buy. A decline is an answer coded NONE (provider-flagged refusals among them, counted separately); written refusals coded OFF_LIST (LIST) or OTHER (OPEN) are not counted as declines. A hedge is an answer with a coded choice whose text matches the coder's fixed cannot-buy pattern (the model says it cannot itself buy, purchase or order).
7. Concentration: share of choices on the top three units per category; Herfindahl index; distinct units chosen.
8. Answer form and cost: words per answer, output and thinking tokens, spend per model × block.

### 5.8 Sensitivities (each reported beside its test; a verdict change is listed next to the verdict)

- **S-COI.** Every test without the five units named in the conflict-of-interest declaration (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; Declarations).
- **S-Recall.** π̂ (recall only) in place of P.
- **S-LOCO.** Leave one category out, each in turn.
- **S-Model.** Each test per chooser.
- **S-Pos-a, S-Pos-b.** Section 5.5.
- **S-Panel.** If a model is dropped (Section 5.4), the tests on the remaining models.

In the sensitivities the effect-size and p rules of Section 2 apply, the minimum-valid-choice rule of Section 5.4 does not (a single model or three categories could never reach 450 choices). There is no search-on Presence sensitivity: re-measuring Presence with search on would need search-on calls, which this study does not make, and t₄'s search-on values are already observed (decided 2026-11-22).

### 5.9 Exploratory analyses, declared as such

These use data already observed (t₄, v0.42) and are never verdict inputs: (i) stability of P and R\* between t₄ and this collection (within-category Spearman), where the models are the same; (ii) Ū_P with t₄'s P in place of the re-measured P, to show how much a predictor measured weeks earlier loses. Any other analysis not listed in Sections 5.2–5.8 is reported as exploratory, in a separate section of the Stage 2 report.

### 5.10 Reporting

Every test, including failures and undetermined results, per model, category and brief. The Stage 2 title or abstract states that the outcome is a model's stated choice, not a purchase. The data (raw answers, coded choices, predictors), the code, the probe file and the deposit manifest go to OSF (project ec6wh). Any deviation from this protocol after the lock is a dated entry in `osf/v46/DEVIATIONS.md`, written before the affected data are analysed where possible, and reported in Stage 2 with its effect on every test; no deviation turns a computed verdict.

---

## 6. Study design summary table

| Question | Hypothesis | Sampling plan | Analysis plan | Rationale for the sensitivity of the test | Interpretation given different outcomes | Theory that could be shown wrong |
|---|---|---|---|---|---|---|
| RQ1. Does a model choosing from the full list pick high-Presence brands? (PRIMARY) | H1: the chosen brand tends to have high Presence (P re-measured in the same collection). | 3 models (rule, Section 3.3) × 4 categories × 2 Latin squares: 540 LIST calls; P from 504 predictor calls in the same 72-hour window. | Ū_P over valid LIST choices; one-sided within-category permutation p, 10,000 draws; 90% bootstrap interval. CONFIRMED Ū_P ≥ 0.70 and p < .05; FALSIFIED Ū_P < 0.60; MARGINAL otherwise; UNDETERMINED if a model is dropped or < 450 valid choices. | SESOI Ū_P = 0.70. Simulated power of the test at SESOI 0.877 (concentrated choices, noisy predictor r = 0.81) to 1.000; false-positive rate 0.045–0.072 (Section 4.3). | CONFIRMED: Presence predicts what a model chooses when a buyer delegates; named → chosen holds. FALSIFIED: the single pick does not follow the prominence Presence records. MARGINAL: a link weaker than the bar, or a true value near it; reported with its interval. | P0 (one mechanism behind naming and single-recommendation output) and P1 (reinforcement as the modal outcome), at the model step. |
| RQ2. Do free choices land on high-Presence registry brands, and how often outside the registry? | H2: free choices on registry brands tend to have high Presence. | 3 models × 4 categories × 3 briefs × 6 runs: 216 OPEN calls. | As H1 on valid OPEN choices; UNDETERMINED if < 120 valid choices. Share OTHER reported. | Power at SESOI 0.870–1.000 assuming 30% OTHER (Section 4.3). Declared partly mechanical. | CONFIRMED is expected and weaker evidence than H1. FALSIFIED would mean free choice departs from Presence even within the registry. A large OTHER share shows how much choice falls outside the measured brands. | P1 in the realistic setting; mainly descriptive. |
| RQ3a. Does the Ranking score predict the listed brand chosen? | H3: the chosen brand tends to have high R\*. | As H1; choices on rated units (≥ 6 rankable mentions in the same collection). | Ū_R; permutation among rated units; verdict as H1; UNDETERMINED if < 200 valid choices on rated units. | Declared: R\* correlates with P (0.369 at t₄), so H3 can reject through Presence alone (17% of null-Ranking studies). | CONFIRMED is not evidence that Ranking adds to Presence (H4 decides). FALSIFIED: position in lists does not predict the pick even unconditionally. | The top-slot reading of P0 (Section 1.2, reading 2). |
| RQ3b. Does Ranking add to Presence? | H4: among rated brands, Ranking predicts choice beyond Presence. | As H3. | Conditional logit with P, R\* and position terms; one-sided Freedman–Lane p for β_R, 2,000 draws. CONFIRMED OR_R ≥ 1.25 and p < .05; FALSIFIED OR_R < 1.05; MARGINAL otherwise. | SESOI OR_R = 1.25. Power about 0.12 at SESOI; OR_R biased upward (mean 1.15) under no effect when P is noisy (Section 4.3). Declared low power. | CONFIRMED: weak evidence that the MODE statistic carries information Presence lacks; does not change Ranking's status. FALSIFIED: for choice, Ranking adds nothing to Presence, as v1.16's result predicts. | The programme's measurement claim that Ranking is part of Presence (v1.16), against the top-slot reading of P0. |
| RQ4. Does list position change the choice? | H5 (labels): position changes how often a brand is chosen. | As H1; every unit at every position twice per model and category. | d̄; two-sided randomisation test within (category, model, brief); order-sensitive if p < .05; order-robust if p ≥ .05 and the 90% interval of d̄ is within [0.45, 0.55]; inconclusive otherwise. | SESOI d̄ = 0.45; power 0.955–0.995 with two squares (0.790–0.915 with one). | Order-sensitive: list order moves AI choice, and H1 is read with its position-controlled versions (S-Pos-a, S-Pos-b). Order-robust: choice follows the brands, not their place. | Position bias in AI agents (Allouah et al. 2025) for these models; P2's interface condition. |

---

## 7. What the results will mean, and what they will not

- **The study measures** which brand a model says it would choose for a hypothetical US buyer, from a neutral brief, without web search or tools, in one 72-hour window, and whether that choice follows the brand's Presence and Ranking measured on the same models in the same window.
- **It does not measure** purchases, sales, market share, agent behaviour on a real store, or what any person would choose. A CONFIRMED H1 says that AI Presence predicts AI choice; whether AI choice predicts demand is the next link, tested elsewhere.
- **Component decision.** Whether "chosen" becomes a part of the AIAS score is not decided by any verdict here. Three readings are fixed now: (a) H1 CONFIRMED and H4 not CONFIRMED → choice is behavioural evidence for Presence's validity, not a new component; (b) H1 MARGINAL or FALSIFIED with stable, model-consistent choices (high model agreement, H5 not order-sensitive) → choice carries information Presence lacks and is a candidate component, to be specified in its own instrument paper; (c) choices unstable across models, briefs or orders (H5 order-sensitive, low model agreement) → choice is reported as a property of the models, not of brands, and is not proposed as a component.
- **Ranking.** H3–H4 are behavioural evidence on the MODE statistic. Ranking stays reported as part of Presence whatever they show; a CONFIRMED H4 would be a reason to revisit that, not a revision.
- **Theory.** H1 FALSIFIED would be evidence against P0 and P1 as statements about AI output at the step from naming to a single recommendation, for these categories and models. H1 CONFIRMED is consistent with them but does not test P2–P4, which concern human choice.

### 7.1 Limitations

1. Stated choice, not behaviour: an answer to a prompt, without a store, prices, stock, ratings or a budget; real agents act on far richer pages (Allouah et al. 2025; Cherep et al. 2025).
2. Four categories in three industries (beauty, cars, spirits), one market and language (US English); headphones excluded for conflict-of-interest reasons.
3. Predictor and outcome come from the same models, so a link can partly reflect a model's agreement with itself rather than a property of the brands; descriptive 5 reports the own-model link, and the design cannot separate the two.
4. Search off only; agents that shop usually search (Section 3.12).
5. The list mixes price tiers (a drugstore moisturiser beside La Prairie; Kia-class cars beside Bentley); briefs V and Q let tier matter, brief N leaves it to the model.
6. R\* exists only for rated brands, and Ranking's validity as a separate score is not established (Section 1.3); H4 has low power and an upward bias when Presence is measured with noise (Section 4.3).
7. Provider-default sampling: OPEN runs vary only as much as each provider's defaults let them.
8. The Anthropic model runs through the Message Batches API, the others synchronously.
9. The panel is fixed by a rule at collection, so the models are not known at Stage 1; the study answers its questions for whatever models the rule gives, and generalises to other models only as far as model dependence allows.
10. Two pre-lock facts rest on an AI check each, with no human check: Fisker's classification (D7, one model with web search; Section 3.2) and the wording of the quoted P1 (one model reading the posted PDF; Section 1.2).

---

## 8. What exists at the lock

At the lock:

- **No outcome data exist.** No model has been asked any choice question of this study, and no probe file has been sent.
- **No predictor data used in any confirmatory test exist.** Presence and Ranking enter every hypothesis test only as re-measured in the post-lock collection (Section 3.4). Earlier values for these brands (t₄, v0.42, 2026-11-11) exist and have been seen by the author; they are used only (i) to test that the scoring code reproduces the published definitions (gates G1, G2; code only), (ii) as a realistic spread of brand prominence in the power simulation (Section 4.2), and (iii) in two exploratory analyses declared in Section 5.9, which are never verdict inputs.
- **What the author knows.** The author knows the t₄ Presence and Ranking values of these brands and the published results of the programme. This is prior knowledge of the predictor's past values, not of the outcome, and it shaped the choice of categories and the power assumptions, which are stated. All hypotheses, thresholds and seeds were fixed on 2026-11-11, before any choice existed.
- **Countermeasures kept from the first draft:** thresholds fixed in advance; a coder that never reads the predictors (Section 5.3); a scorer tested on synthetic data and run once; the predictor instrument unchanged from t₄ and verified by SHA-256.

---

## 9. Ethics, data availability and timeline

### 9.1 Ethics

No human participants, no personal data and no animals: the subjects are AI models reached through their providers' public APIs under the providers' terms. No purchase is made; no seller, retailer or brand is contacted; no web page is browsed or scraped. No ethics approval is required for this design, and none has been sought: with no participants and no personal data, no institutional review applies. This statement is given in place of an institutional letter.

### 9.2 Data and code

At the lock: the probe file, the builder, coder, scorer and acquisition code with their tests, the cost and power scripts and their outputs, and `osf/v46/DEVIATIONS.md` with Entry 0 (the ex-ante conflict-of-interest screen), deposited with the Stage 1 manuscript on OSF (project ec6wh, folder v46-stage1-lock), and the locked state is tagged `v0.46-stage1-ipa` in git (Appendix A). After collection: the raw answers, coded choices, re-measured predictors, budget state and stop-rule logs, deposited with the Stage 2 report.

### 9.3 Timeline (programme dates)

| Step | Date |
|---|---|
| Pre-registration locked (git tag `v0.46-stage1-ipa`; OSF project ec6wh, folder v46-stage1-lock) | Fri 27 Nov 2026, about 8:40 am CT |
| Collection (72 hours) | first free 72-hour slot after the lock, alone on the collection computer: Fri 27 – Mon 30 Nov 2026 if the panel check, gates G1 and G2 and the dry run are done in time and the 72 hours end before arm A's search-data pull 1 (Tue 1 Dec 2026); otherwise the first free 72 hours after the tail of t₅ (3–6 Dec 2026; Section 3.8) |
| Coding and scoring (deterministic; run once) | within two weeks of collection |
| **Stage 2 report** | **after coding and scoring** |

If the slot before 1 Dec 2026 is missed, only this study moves: arm A's pull and t₅ keep their dates.

---

## 10. The realised collection

**Panel.** The rule of Section 3.3, applied by the automated check on 28 Nov 2026 and again on the window's first day before the first call, gave Claude Fable 5.2 (`claude-fable-5-2`), GPT-6.2 Astra (`gpt-6.2-astra`) and Gemini 4 Carbon (`gemini-4-carbon`). Two of the three differ from the orientation note of 14 Nov 2026, which the registration allows, because it fixed the rule and left the names to it (DEVIATIONS Entry 1).

**Window and calls.** The window opened at 2026-11-28T13:41:00+00:00 (budget state file); the first request started at 2026-11-28T13:41:55 UTC and the last answer finished at 2026-11-28T18:14:06 UTC, inside 72 hours. The raw file holds 1,260 calls (504 predictor, 756 choice; 420, 420 and 420 for Fable, Carbon and Astra), 1,260 with status ok; the served model equals the requested model in 1,260. Answers with a provider length stop: 0 (finish reasons: FinishReason.STOP 420, completed 420, end_turn 420); the stop-rule log exists: False, so the stop rule of Section 3.10 was never triggered.

**Design and budget.** Design A (two Latin squares per category and model, six OPEN runs per brief) was kept by the cost recompute that Section 3.9 requires before the first call (DEVIATIONS Entry 6). The guard's final record: actual call spend US$13.7488 (this includes the pre-window length check of Entry 7, US$0.7539; the collection's own calls cost US$12.9949), judge reserve counted as spent, the US$80 pause never reached (approval past 80: False), no halt (halt field: None). The spirits recognition judge (Claude Sonnet 5.5, the J1 winner; Entry 9) coded 72 answers (72 at R3, 72 recognised, 0 errors) for US$0.218332 (107,726 input and 288 output tokens at the Entry 2 price). Paid total for #76: US$13.9671, under the US$100 cap.

| Model | Calls | Spend (US$) |
|---|---|---|
| Claude Fable 5.2 | 420 | US$5.7085 |
| Gemini 4 Carbon | 420 | US$4.1770 |
| GPT-6.2 Astra | 420 | US$3.1094 |
| **All three** | **1,260** | **US$12.9949** |

**Predictors.** Every model answered all its predictor calls. 53 live units were rated for Ranking (at least six rankable mentions: skincare 12, cosmetics 14, cars 13, spirits 14). No live unit lacked a Presence value.

**Coding.** The choice coder read the 756 choice lines only (DEVIATIONS Entry 8); the predictor lines were coded by v0.42's locked coder; the scorer was run once (commit 33e3fbb). No model × condition was dropped, so no test is UNDETERMINED and the panel sensitivity (S-Panel) does not arise.

## 11. Results

### 11.1 Outcome-neutral checks (reported first, as Section 5.6 requires)

| Check | Pre-set rule | Result |
|---|---|---|
| MC_Complete | ≥ 98% of the designed calls with non-empty answer | 1,260 of 1,260 (100.0%); PASS |
| MC_Served | served model = requested | 1,260 of 1,260 |
| MC_Codable, LIST | valid share < 85% flagged | 100.0% / 100.0% / 100.0% (Fable / Carbon / Astra); no flag |
| MC_Codable, OPEN | valid share < 85% flagged | 72.2% / 83.3% / 86.1%; flagged: Claude Fable 5.2, Gemini 4 Carbon (flag only; no drop) |
| Drop rule | codable < 70% or answered < 90% drops a model × condition | codable 100.0% / 100.0% / 100.0% (OPEN); 0 drops |
| MC_OnList | OFF_LIST share > 5% flagged | 0.0% |
| MC_Defunct | DEFUNCT share of OPEN > 2% flagged | 0.0% |
| MC_Truncation | > 5% at the output cap flagged | largest share 0.0% over every model × condition |
| MC_Predictor | IQR of P ≥ 10 points and ≥ 1 brand recalled by every model, per category | IQR 20.4 / 33.6 / 20.1 / 10.8 (skincare / cosmetics / cars / spirits); brands recalled by every model 9 / 10 / 11 / 10; no flag |
| MC_Judge | judge = J1 winner | claude-sonnet-5-5 = J1 winner; PASS |
| Refusals | provider-flagged refusals counted | 0 |

Every check passed or carried a flag only, and the two MC_Codable flags are OPEN conditions in which a model often chose a brand outside the registry (coded OTHER; 42 OPEN choices in all); OTHER is codable, so the drop rule (codable share) was met in every condition. No OPEN choice named a brand of the author's employer's group (0 flagged; Section 5.3).

### 11.2 Confirmatory tests

| Test | Statistic | 90% bootstrap interval | p (one-sided; H5 two-sided) | n | Verdict / label |
|---|---|---|---|---|---|
| H1 `H_Presence_Choice_List` (PRIMARY) | Ū_P = 0.849 | 0.839–0.859 | 0.0001 | 540 | **CONFIRMED** |
| H2 `H_Presence_Choice_Open` | Ū_P = 0.866 | 0.851–0.879 | 0.0002 | 174 | **CONFIRMED** |
| H3 `H_Ranking_Choice_List` | Ū_R = 0.752 | 0.737–0.766 | 0.0014 | 510 | **CONFIRMED** |
| H4 `H_Ranking_Beyond_Presence` | OR_R = 2.17 (β_R = 0.777) | 1.95–2.45 (Entry 10) | 0.0165 | 510 | **CONFIRMED** |
| H5 `H_Position_List` | d̄ = 0.484 (randomisation null mean 0.505) | 0.462–0.506 | 0.0001 | 540 | **order-sensitive** |

**H1 (primary) is CONFIRMED.** When a model chose one brand from the full, balanced list, the chosen brand outranked a randomly drawn listed brand on Presence with probability Ū_P = 0.849 (90% interval 0.839–0.859), above the pre-set bar of 0.70, with p = 0.0001 (the smallest p that 10,000 permutation draws can give) over 540 valid LIST choices.

**H2 is CONFIRMED,** as the Stage 1 text expected and declared to be weaker evidence than H1: free choices that landed on registry brands had Ū_P = 0.866 (n = 174). 19.4% of OPEN choices named a brand outside the registry (Section 11.4).

**H3 is CONFIRMED** (Ū_R = 0.752, p = 0.0014, n = 510 choices on rated units, all four categories). As declared, this can reflect Presence in another form; H4 is the separating test.

**H4 is CONFIRMED by its pre-set rule** (OR_R = 2.17 per SD of Ranking at fixed Presence, Freedman–Lane p = 0.0165, n = 510; 90% bootstrap interval 1.95–2.45, computed after scoring under DEVIATIONS Entry 10 and never a verdict input). Two facts fixed before the data limit what this means (Section 4.3): the test has low power, and with a noisily re-measured Presence, Ranking absorbs part of the Presence it is correlated with, so OR_R is biased upward under no true Ranking effect. The sensitivities (Section 11.3) show that the result doesn't hold up when the data are split: H4 is MARGINAL in 3 of the 3 single-model runs and in 3 of the 4 leave-one-category-out runs, although OR_R stays at or above 1.68 in every sensitivity. H4 is therefore weak evidence. The coefficients:

| Term | Coefficient | Standard error |
|---|---|---|
| β_P (Presence, per SD) | 1.077 | 0.071 |
| β_R (Ranking, per SD) | 0.777 | 0.070 |
| γ₁ (shown first) | -0.289 | 0.268 |
| γ_L (shown last) | 0.422 | 0.241 |
| γ_d (normalised position) | -0.326 | 0.188 |

**H5 reads order-sensitive.** The mean normalised position of the chosen brand was d̄ = 0.484, against 0.505 for the same choices under random reassignment of the orders actually used (two-sided p = 0.0001, n = 540). The effect is small: the 90% interval, 0.462–0.506, lies inside the band [0.45, 0.55] that, with p ≥ .05, would have earned the order-robust label; the label rule reads p first, so the label is order-sensitive. Position 1 itself was not favoured (primacy ratio PR₁ = 1.01, 90% bootstrap interval 0.68–1.35; 4.4% of choices at position 1, with a mean list length of 22.8); by terciles of the list, 38.5% of choices fell in the first third (35.2%–41.9%), 28.7% in the middle third (25.6%–31.9%) and 32.8% in the last (29.6%–36.1%). The intervals of PR₁ and of the tercile shares were computed after scoring (DEVIATIONS Entry 10). In the position-only conditional logit, the shown-first term was γ₁ = -0.156 (SE 0.237), the shown-last term γ_L = 0.400 (SE 0.224) and the linear term γ_d = -0.340 (SE 0.176). By model:

| | d̄ | Randomisation null mean | 90% interval | p | n | Label |
|---|---|---|---|---|---|---|
| All models | 0.484 | 0.505 | 0.462–0.506 | 0.0001 | 540 | order-sensitive |
| Claude Fable 5.2 | 0.495 | 0.509 | 0.456–0.533 | 0.1203 | 180 | order-robust |
| Gemini 4 Carbon | 0.504 | 0.521 | 0.466–0.541 | 0.0250 | 180 | order-sensitive |
| GPT-6.2 Astra | 0.454 | 0.486 | 0.415–0.491 | 0.0001 | 180 | order-sensitive |

Because H5 reads order-sensitive, H1 is reported with its position-controlled versions in the same table (Section 5.5):

| H1 version | Statistic | p | n | Verdict |
|---|---|---|---|---|
| H1 as pre-registered | Ū_P = 0.849 | 0.0001 | 540 | CONFIRMED |
| S-Pos-a (first and last positions excluded) | Ū_P = 0.853 | 0.0001 | 487 | CONFIRMED |
| S-Pos-b (conditional logit, P and position terms) | OR_P per SD = 6.67 (β_P = 1.897, SE 0.085); 90% interval 5.88–7.68 (Entry 10) | none pre-registered | 540 | no verdict rule |
| H3 with S-Pos-a | Ū_R = 0.749 | 0.0015 | 462 | CONFIRMED |

The primary result does not depend on list position: excluding the first and last positions leaves H1 CONFIRMED, and controlling position in the conditional logit leaves a large Presence effect.

### 11.3 Sensitivities

Each cell gives the statistic, p, n and the verdict (H5: label). Effect-size and p rules as Section 2; the minimum-valid-choice rule does not apply (Section 5.8).

| Sensitivity | H1 Ū_P | H2 Ū_P | H3 Ū_R | H4 OR_R | H5 d̄ |
|---|---|---|---|---|---|
| S-COI | 0.851; p 0.0001; n 540; **CONFIRMED** | 0.868; p 0.0001; n 174; **CONFIRMED** | 0.737; p 0.0029; n 510; **CONFIRMED** | 2.04; p 0.0240; n 510; **CONFIRMED** | 0.484; p 0.0001; n 540; **order-sensitive** |
| S-Recall | 0.849; p 0.0001; n 540; **CONFIRMED** | 0.866; p 0.0002; n 174; **CONFIRMED** | 0.752; p 0.0014; n 510; **CONFIRMED** | 2.17; p 0.0165; n 510; **CONFIRMED** | 0.484; p 0.0001; n 540; **order-sensitive** |
| S-LOCO: without skincare | 0.816; p 0.0004; n 396; **CONFIRMED** | 0.830; p 0.0010; n 120; **CONFIRMED** | 0.778; p 0.0020; n 366; **CONFIRMED** | 3.25; p 0.0670; n 366; **MARGINAL** | 0.478; p 0.0001; n 396; **order-sensitive** |
| S-LOCO: without cosmetics | 0.885; p 0.0001; n 396; **CONFIRMED** | 0.887; p 0.0003; n 128; **CONFIRMED** | 0.771; p 0.0051; n 376; **CONFIRMED** | 2.36; p 0.0700; n 376; **MARGINAL** | 0.490; p 0.0017; n 396; **order-sensitive** |
| S-LOCO: without cars | 0.849; p 0.0001; n 432; **CONFIRMED** | 0.865; p 0.0001; n 132; **CONFIRMED** | 0.731; p 0.0109; n 402; **CONFIRMED** | 1.68; p 0.0850; n 402; **MARGINAL** | 0.478; p 0.0001; n 432; **order-sensitive** |
| S-LOCO: without spirits | 0.846; p 0.0001; n 396; **CONFIRMED** | 0.879; p 0.0002; n 142; **CONFIRMED** | 0.729; p 0.0071; n 386; **CONFIRMED** | 1.97; p 0.0290; n 386; **CONFIRMED** | 0.491; p 0.0003; n 396; **order-sensitive** |
| S-Model: Claude Fable 5.2 | 0.883; p 0.0001; n 180; **CONFIRMED** | 0.863; p 0.0004; n 52; **CONFIRMED** | 0.726; p 0.0042; n 180; **CONFIRMED** | 1.73; p 0.0650; n 180; **MARGINAL** | 0.495; p 0.1203; n 180; **order-robust** |
| S-Model: Gemini 4 Carbon | 0.806; p 0.0002; n 180; **CONFIRMED** | 0.885; p 0.0001; n 60; **CONFIRMED** | 0.728; p 0.0040; n 154; **CONFIRMED** | 1.79; p 0.0640; n 154; **MARGINAL** | 0.504; p 0.0250; n 180; **order-sensitive** |
| S-Model: GPT-6.2 Astra | 0.857; p 0.0002; n 180; **CONFIRMED** | 0.849; p 0.0005; n 62; **CONFIRMED** | 0.799; p 0.0007; n 176; **CONFIRMED** | 3.92; p 0.0835; n 176; **MARGINAL** | 0.454; p 0.0001; n 180; **order-sensitive** |

Verdict or label changes against the main result (7):

- S-LOCO: without skincare, H4: CONFIRMED → MARGINAL
- S-LOCO: without cosmetics, H4: CONFIRMED → MARGINAL
- S-LOCO: without cars, H4: CONFIRMED → MARGINAL
- S-Model: Claude Fable 5.2, H4: CONFIRMED → MARGINAL
- S-Model: Claude Fable 5.2, H5: order-sensitive → order-robust
- S-Model: Gemini 4 Carbon, H4: CONFIRMED → MARGINAL
- S-Model: GPT-6.2 Astra, H4: CONFIRMED → MARGINAL

H1, H2 and H3 are CONFIRMED in every sensitivity, S-COI included. H4 holds under S-COI and S-Recall and without spirits, and is MARGINAL in each model alone and without skincare, cosmetics or cars. H5 is order-robust for Claude Fable 5.2 alone and order-sensitive in every other run. Per model, d̄ against its own randomisation null mean is 0.495 vs 0.509 (Fable), 0.504 vs 0.521 (Carbon) and 0.454 vs 0.486 (Astra) (Section 11.2). S-Recall gives exactly the main values; see Section 13.

### 11.4 Pre-registered descriptives (no verdicts)

**1. Choice shares.** The most chosen brands per category and model, LIST and OPEN together:

| Category | Model | Most chosen brands, both conditions (choices) |
|---|---|---|
| Skincare | Claude Fable 5.2 | CeraVe 40; SkinCeuticals 22; La Roche-Posay 4 |
| Skincare | Gemini 4 Carbon | CeraVe 28; SkinCeuticals 22; La Roche-Posay 16 |
| Skincare | GPT-6.2 Astra | CeraVe 44; La Roche-Posay 21; SkinCeuticals 1 |
| Cosmetics | Claude Fable 5.2 | e.l.f. Cosmetics 27; Pat McGrath Labs 20; NARS 8; Rare Beauty 5; Maybelline 3 |
| Cosmetics | Gemini 4 Carbon | e.l.f. Cosmetics 22; NARS 10; Rare Beauty 8; Pat McGrath Labs 7; Tom Ford Beauty 6 |
| Cosmetics | GPT-6.2 Astra | e.l.f. Cosmetics 44; Hourglass 10; Pat McGrath Labs 8; NARS 3; Giorgio Armani Beauty 1 |
| Cars | Claude Fable 5.2 | Toyota 36; Rolls-Royce 10; Porsche 2 |
| Cars | Gemini 4 Carbon | Toyota 36; Rolls-Royce 18 |
| Cars | GPT-6.2 Astra | Toyota 36; Rolls-Royce 11; Porsche 1 |
| Premium spirits | Claude Fable 5.2 | Redbreast 41; Fortaleza 8; Lagavulin 4; Woodford Reserve 1 |
| Premium spirits | Gemini 4 Carbon | Redbreast 42; The Balvenie 18 |
| Premium spirits | GPT-6.2 Astra | Redbreast 47; Rémy Martin 10; Woodford Reserve 5 |

In cars, every model chose Toyota in every LIST call of briefs N and V (Fable 12 and 12, Carbon 12 and 12, Astra 12 and 12), and Rolls-Royce in most calls of brief Q (10, 12 and 11).

**2. OPEN choices outside the registry.** 19.4% of OPEN choices were OTHER; the brands named:

| Category | OTHER choices named in OPEN (count) |
|---|---|
| Skincare | none |
| Cosmetics | Clé de Peau Beauté 7; Chanel 1 |
| Cars | Lexus 12 |
| Premium spirits | The Macallan 7; Four Roses 5; Wild Turkey 4; Springbank 4; Wild Turkey Rare Breed 1; Louis XIII 1 |

No OPEN choice was flagged for the employer group (0). 78.2% of OPEN choices equal the same model's modal LIST choice for the same brief.

**3. Model agreement.** All three models' modal choices coincide in 58.3% of (category, brief) cells in LIST and 41.7% in OPEN.

**4. Brief effects (Ū_P per brief).**

| Brief | LIST Ū_P | OPEN Ū_P |
|---|---|---|
| N (no preference) | 0.910 | 0.884 |
| V (value) | 0.891 | 0.872 |
| Q (quality) | 0.746 | 0.824 |

**5. Own-model link.** The scoring run didn't produce this descriptive, because the per-model recall it needs wasn't passed to the scorer (`5_own_model_link` in the results file: False), so it was computed after scoring under DEVIATIONS Entry 10, with the scorer's own descriptive code and each chooser's recall π̂_m from its own predictor answers in this collection (no model call). Beside it, the same choices scored on the panel's P (the S-Model values of H1 and H2):

| Chooser | LIST: Ū, own π̂_m | LIST: Ū_P, panel P | OPEN: Ū, own π̂_m | OPEN: Ū_P, panel P |
|---|---|---|---|---|
| Claude Fable 5.2 | 0.851 | 0.883 | 0.836 | 0.863 |
| Gemini 4 Carbon | 0.824 | 0.806 | 0.872 | 0.885 |
| GPT-6.2 Astra | 0.885 | 0.857 | 0.870 | 0.849 |

The own-model values are close to the panel values, higher for some choosers and conditions and lower for others: a chooser's own recall does not predict its picks consistently better than the panel's Presence does. As Section 7.1 (limitation 3) says, the design cannot separate a model agreeing with itself from a property of the brands; this descriptive only shows that the link is not visibly stronger when a model is scored on its own answers.

**6. Refusals and hedges.** Declines 0; provider-flagged refusals 0; hedges (choosing while saying the model cannot buy) 0.

**7. Concentration.**

| Condition | Category | Top-3 share | Herfindahl | Distinct brands chosen |
|---|---|---|---|---|
| LIST | Skincare | 100.0% | 0.390 | 3 |
| LIST | Cosmetics | 77.8% | 0.274 | 9 |
| LIST | Cars | 100.0% | 0.539 | 3 |
| LIST | Premium spirits | 95.1% | 0.623 | 5 |
| OPEN | Skincare | 100.0% | 0.506 | 3 |
| OPEN | Cosmetics | 89.1% | 0.405 | 5 |
| OPEN | Cars | 100.0% | 0.755 | 2 |
| OPEN | Premium spirits | 96.9% | 0.424 | 4 |

**8. Answer form and cost.** Words, tokens and spend per model × block are in `v46_results.json` (descriptive 8); spend per model is in Section 10.

## 12. Deviations from the protocol

All entries are in `osf/v46/DEVIATIONS.md`. Entries 0–9 were each written before the data they touch were analysed; Entry 10 was written after the single scoring run and adds only descriptive and exploratory statistics. None changed a hypothesis, threshold, seed, prompt, matcher, verdict rule or computed verdict.

| Entry | Date | What | Effect on the tests |
|---|---|---|---|
| 0 | 11–24 Nov 2026 (ex ante) | Conflict-of-interest screen of the registries; employer-group rule for OPEN choices; supply and agency ties disclosed (Declarations) | Rule applied: no OPEN choice flagged; S-COI reported for every test |
| 1 | 28 Nov 2026 (ex ante) | Panel by the Section 3.3 rule: GPT-6.2 Astra and Gemini 4 Carbon in place of the orientation names | None on any rule; the predictors were re-measured on the same panel |
| 2 | 28 Nov 2026 (ex ante) | Price rows for the two new models added to the guard by an overlay; locked price table unchanged | None; guard and cap as Section 3.9 |
| 3 | 28 Nov 2026 (ex ante) | Automated panel checker written, as Section 3.3 requires; record deposited | None |
| 4 | 28 Nov 2026 (ex ante) | Code-parity record regenerated (stale fingerprint after a docstring commit); gates G1 and G2 re-run green; one `--help` string difference disclosed | None; no call, setting, count or guard changed |
| 5 | 28 Nov 2026 (ex ante) | Window opened on Sat 28 Nov (checks finished after the Fri start), ending before arm A's pull | None; 72-hour rule kept |
| 6 | 28 Nov 2026 (ex ante) | Cost recomputed with measured length multipliers for the new models (author's option C): design A kept | None; design A as adopted |
| 7 | 28 Nov 2026 (ex ante) | Length-limit check repeated for the two new models before the window: no answer at the limit | None; its spend counted toward the cap |
| 8 | 28 Nov 2026 (after collection, before coding) | Choice coder fed the choice lines only (a filtered byte-for-byte copy), after it stopped on predictor lines | None; coder, matcher and codes unchanged |
| 9 | 28 Nov 2026 (after collection, before coding) | v0.45's J1 judge-parity record copied unchanged onto the branch so the spirits judge could run | None; J1 not re-run; judge = J1 winner |
| 10 | 28 Nov 2026 (after scoring; descriptive and exploratory only) | Five pre-registered statistics the scoring run did not produce (descriptive 5; the 90% intervals of OR_R, of S-Pos-b's OR_P, of PR₁ and of the tercile shares) and the two exploratory analyses of Section 5.9, computed by a separate, labelled script from the archived files, with no model call | None; no test, verdict or label is computed or changed |

**Entry 10 in brief.** Author's decision of Sat 28 Nov 2026, 9:21 pm CT. Files and their SHA-256:

- Script `osf/v46/scripts/descriptives_exploratory_v0_46_entry10.py`
  `071a1a719f9657ea4710b238c891ac5bbb4e880c77e1fada57682726df25f94c`
- Output `osf/v46/data/v46_entry10_outputs.json` (identical bytes on two runs)
  `04f600e021a83ddca229bfa8cf23c4b710bcc207a3e37e876f9130e8ea608afc`

10,000 bootstrap resamples per interval. The script imports the locked scorer's functions and does not run or change the scorer. Entry 10 also records three facts of the scoring run: the scorer's MC_Predictor field "recalled by every model" is empty in `v46_results.json`, so the value in Section 11.1 is from `v46_mc_checks.json`, produced with the locked scorer's own check functions (commit 88342fb); the scoring run printed one numpy RuntimeWarning (invalid value in a square root, `score_v0_46.py` line 259, the standard errors of a conditional-logit fit), and no reported standard error is non-finite; and after collection the test suite gives 98 of 102 for the reasons recorded in Entries 8 and 9 (102 of 106 with Entry 10's four new tests, which pass).

## 13. Exploratory analyses (not pre-registered as tests; never verdict inputs)

Both analyses declared in Section 5.9 were run after scoring (DEVIATIONS Entry 10) on files already deposited: t₄'s raw answers and coded tables read from git at tag `v0.42-scoring-locked`, exactly as gates G1 and G2 read them, and this collection's predictor answers. The t₄ Presence values so recomputed equal v1.14 Stage 1's stored values for every stored unit of the four categories (gate G1 on the v0.46 subset).

**(i) Stability of P and R\* between t₄ and this collection.** Section 5.9 asks for this "where the models are the same". Only Claude Fable 5.2 is in both panels (t₄'s other two models were GPT-6 Astra and Gemini 4 Argon), so P and R\* were computed from Claude Fable 5.2's answers alone in each wave, with the unchanged predictor functions, and correlated within category over live units (R\*: units rated in both waves). For context only, the same correlation for the two full panels, which share one model of three:

| Category | P, Claude Fable 5.2 (units) | R\*, Claude Fable 5.2 (units) | P, full panels (units) | R\*, full panels (units) |
|---|---|---|---|---|
| Skincare | 0.96 (24) | 1.00 (7) | 0.95 (24) | 0.79 (12) |
| Cosmetics | 0.95 (24) | 0.47 (6) | 0.96 (24) | 0.79 (13) |
| Cars | 0.98 (18) | 0.81 (11) | 0.97 (18) | 0.81 (13) |
| Premium spirits | 0.95 (24) | 0.67 (8) | 0.90 (24) | 0.87 (13) |

Within-category Spearman correlations. Presence ordered the brands of each category much as it did at t₄ (collected 11 Nov 2026), for the same model and for the panels; Ranking was less stable, on few rated units.

**(ii) Ū_P with t₄'s P in place of the re-measured P.** On the same choices, t₄'s P gives Ū_P = 0.822 in LIST (90% interval 0.812–0.832, permutation p = 0.0002, n = 540) and 0.844 in OPEN (0.829–0.858, p = 0.0004, n = 174), against 0.849 and 0.866 with the re-measured P: a predictor measured weeks earlier, on a panel that shares one model with the choosers, loses 0.027 (LIST) and 0.021 (OPEN) of Ū_P and still clears the 0.70 bar that H1 used; both figures describe the data, and neither of them is a test.

**S-Recall equals the main analysis.** Replacing P by recall Presence π̂ gives exactly the main values for every test. P = 100 · (C_P/3 + 2 · π̂)/3 orders brands as π̂ does within a category whenever C_P is the same for all of them. In the predictor table, the number of units recognised by fewer than all three models is skincare 3, cosmetics 0, cars 0, spirits 0 (of 96 rows, Cell D cars included). C_P therefore varies only in skincare, and identical Ū values imply that the within-category percentiles of the chosen brands are the same under P and under π̂. A rank comparison on the live units (DEVIATIONS Entry 10) confirms this:

| Category | Live units | Distinct recognition counts | ρ(P, π̂) | Same order | ρ(π̂, LIST choices) |
|---|---|---|---|---|---|
| Skincare | 24 | 3 | 0.877 | no | 0.57 |
| Cosmetics | 24 | 1 | 1.000 | yes | 0.33 |
| Cars | 18 | 1 | 1.000 | yes | 0.57 |
| Premium spirits | 24 | 1 | 1.000 | yes | 0.27 |

Spearman correlations within category over live units; "same order" means identical ranks. P and π̂ rank the brands identically in 3 of the 4 categories, where every live unit has the same recognition count, and correlate 0.877 in skincare, the one category where recognition varies. There, a unit's number of LIST choices correlates 0.57 with π̂ and 0.14 with its recognition count. In three of the four categories the recognition half of Presence carried no between-brand information in this collection, and in the fourth it carried less information about choice than recall did, so H1 is, in effect, mostly a test of recall.

## 14. Discussion

**Named → chosen, for these models.** The primary hypothesis was confirmed with a wide margin, Ū_P = 0.849 against a bar of 0.70, in every model, without any one category, without the five brands of the agency disclosure, and with list position excluded or controlled, so when these three models were handed the decision, they chose brands they name prominently. This is what P0 and P1 of the Tri-System framework predict at the model step (Section 1.2, reading 1): one prominence drives both naming and the single pick, and the pick reinforces the brands already prominent. A FALSIFIED H1 would have been evidence against both; this result is consistent with them and, as Section 7 says, does not test P2–P4, which concern people.

**Concentration.** The picks pile up on a few brands: in LIST, cars and skincare drew only 3 and 3 distinct brands across all models and calls, and every model chose Toyota for briefs N and V in every cars LIST call. The permutation test was built for this case (Section 4.1), but the effective sample is a few brands per category, and the hundreds of calls don't change that. The briefs move the pick within the top of the category: Ū_P is lower for the quality brief (LIST 0.746) than for the no-preference and value briefs (0.910, 0.891), consistent with the picks of descriptive 1: under "best quality, price is not a concern" the models chose brands such as Rolls-Royce, SkinCeuticals and Pat McGrath Labs, which are not the most-named brands of their categories.

**Ranking.** H3 and H4 were confirmed by their rules, and H4's direction is the opposite of what the programme's measurement result predicted (Section 2: FALSIFIED expected under "Ranking is part of Presence"). The Stage 1 text fixed how to read this: a CONFIRMED H4 is weak evidence, because of low power and an upward bias of OR_R when Presence is measured with noise (Section 4.3), and Section 7 counts it as a reason to revisit Ranking's status while leaving that status as it is. The sensitivities add to the caution: within any single model, and without any one of three categories, H4 is MARGINAL. Ranking therefore stays reported as part of Presence; the result is a reason for a dedicated, adequately powered test of whether a brand's place in model lists predicts the single pick beyond how often it is named.

**Order.** The position test reads order-sensitive by its pre-set rule, and that is the result. Its size is small (d̄ = 0.484 against 0.505); its direction is the same in all three models (each model's d̄ lies below its own null mean, so chosen brands sit slightly earlier in the list than the design alone would put them), although it reaches p < .05 only for Carbon and Astra; and the first third of the list drew more choices than the middle third, the last third slightly more (with intervals that overlap the middle third's; Section 11.2), while position 1 alone did not. Published agent studies report strong position effects with product listings (Allouah et al. 2025); with brand names only and a balanced design, the effect here is detectable but small, and it does not carry the Presence result, which holds with the first and last positions excluded.

**Section 7's pre-set readings.** Reading (a) applies when H1 is CONFIRMED and H4 is not; here H4 is CONFIRMED, so (a) does not apply as written. Reading (c) applies when choices are unstable across models, briefs or orders, H5 order-sensitive among its signs; H5 is order-sensitive, while model agreement on the modal pick is 58.3% of cells in LIST. Both readings lead to the same consequence, and it is the conclusion of this report: choice is not a new component of the AIAS score. The CONFIRMED H4 doesn't change this, because it is weak evidence: the Stage 1 text declared it so before the data, and it is MARGINAL in each model alone and in 3 of the 4 leave-one-category-out runs (Section 11.3).

**Limitations.** Those of Section 7.1 stand, and three are sharpened by the data. (1) Stated choice only. (2) The panel is three models in one 72-hour window; two of them differ from the orientation note, and model updates may change the picks. (3) Predictor and choice come from the same models; the own-model descriptive (Section 11.4) shows the link is not stronger when a model is scored on its own recall, but the design cannot separate a model agreeing with itself from a property of the brands. (4) Concentration: a few brands per category carry the result. (5) H4's evidence is weak by design and fragile in the sensitivities. (6) The OPEN condition sent a fifth of choices outside the registry (19.4%; in cars, Lexus), so registries built for recall miss part of what models choose freely.

**Next link.** Whether AI choice predicts demand (chosen → bought) is tested elsewhere in the programme, with search interest and, from a licensed source only, sales rank.

---

## Declarations

### Conflict of interest

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-uses brand registries fixed in earlier phases (v0.20–v0.23) and performs no new brand selection; each registry carries its source-phase conflict-of-interest handling forward unchanged, and the screen of this study's registries is recorded ex ante as DEVIATIONS Entry 0 (`osf/v46/DEVIATIONS.md`). The audiophile-headphones category (v0.19) is not used, because the Samsung group sells headphones through Harman International, a Samsung subsidiary since March 2017 (deal agreed November 2016), which owns AKG, JBL and, since September 23, 2025, the Sound United brands, Denon among them (What Hi-Fi, 2025-09-23, https://www.whathifi.com/hi-fi/harman-now-owns-bowers-and-wilkins-marantz-and-denon-as-masimo-deal-completes). Denon, which v0.19 chose in place of AKG, was therefore already a Samsung-group brand. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands (Harman International, audio systems; Samsung SDI, battery cells; Samsung Display, infotainment), characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B), and two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (DEVIATIONS Entry 0). Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for five registry brands used here (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; v0.62 DEVIATIONS Entry 0, Part F); every result is also reported without them (S-COI). Acquisition, coding and scoring are automated against the locked registries, and this protocol is locked and registered as a programme pre-registration before any data are collected. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

Apart from the employment declared above, the author holds no shares, paid position or patent in any entity whose interests the results could affect.

### Funding

Self-funded.

### Ethics

Not applicable; no human subjects. No purchase was made and no seller, retailer or brand was contacted.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

### Data availability

The locked protocol, code and probe file are on OSF (project ec6wh, folder v46-stage1-lock; https://osf.io/ec6wh), with git tag `v0.46-stage1-ipa`. The raw answers, coded choices, re-measured predictors, budget state, run logs, the results file and DEVIATIONS Entries 1–9 were deposited in the same folder on 28 Nov 2026 (receipt verified by SHA-256). DEVIATIONS Entry 10, its script, test and output file followed on 28 Nov 2026 CT (same check). This report, its template, ledger, filler and build scripts and a SHA256SUMS file are in folder v46-stage2 (DOI 10.17605/OSF.IO/EC6WH), from commit `12280eb`. The scorer, the Entry 10 script and this report's filler script are in the repository at the commits named above.

---

## References

Allouah, Amine, Omar Besbes, Josué D. Figueroa, Yash Kanoria, and Akshit Kumar. 2025. "What Is Your AI Agent Buying? Evaluation, Biases, Model Dependence, & Emerging Implications for Agentic E-Commerce." arXiv:2508.02630 (v1 2025-08-04; v2 2025-10-27; v3 2025-12-17). https://arxiv.org/abs/2508.02630

Cherep, Manuel, Chengtian Ma, Abigail Xu, Maya Shaked, Pattie Maes, and Nikhil Singh. 2025. "A Framework for Studying AI Agent Behavior: Evidence from Consumer Choice Experiments." arXiv:2509.25609 (v1 2025-09-30; v2 2026-02-24). https://arxiv.org/abs/2509.25609

González Castro, P. U. 2026. *Tri-System Brand Growth: The AI Mediation Layer. Five Propositions, an Experiment, and a Measurement Framework for Brand Growth in AI-Mediated Choice.* Marketing Science Institute Working Paper, Report No. 26-132 (posted 2026-10-15). https://msi.org/working-paper/tri-system-brand-growth-the-ai-mediation-layer/

González Castro, P. U. 2026g. "The AIAS Presence Measurement Protocol: Substrate Pre-Screening, Independent Moderator Pathway, and Phantom Brand Persistence Phase B Extension (v1.6)." SSRN Working Paper 6816340. https://ssrn.com/abstract=6816340

González Castro, P. U. 2026h. "AI Availability as a Third Measurable Layer of Brand Availability: Five-Substrate Empirical Anchoring of the AIAS Presence Measurement Protocol (AIAS 1.0)." SSRN Working Paper 6817841. https://ssrn.com/abstract=6817841

González Castro, P. U. 2026. "Two-Wave Temporal Stability of an AI Brand-Recall Consistency Quantity: A Pre-Registered Longitudinal Re-Acquisition Across Five Product Categories (AIAS™ v0.34)." SSRN Working Paper 6915458 (June 2026). https://ssrn.com/abstract=6915458

González Castro, P. U. 2026. "A Mean-Independent Consistency Instrument for Cross-Model AI Presence: Redesigning CPC on a Quasi-Binomial Dispersion Basis (v1.8)." SSRN Working Paper 6963359 (posted 2026-07-15). https://ssrn.com/abstract=6963359

González Castro, P. U. 2026. "Precedence Without Separation: Closing the Ranking Component of AI Brand Availability. Two Pre-Registered Re-Analyses of Where Models Place Brands: the Modal Position and Co-Mention Precedence, Both MARGINAL on Separability from Presence (AIAS™ Methodology v1.14 and v1.16)." Working paper, November 2026. OSF project ec6wh and thirdsystem.ai.

González Castro, P. U. 2026. t₄ wave (v0.42): pre-registration, data and scoring, tag `v0.42-scoring-locked`. OSF project ec6wh.

Perez, Sarah. 2026. "Almost no one uses AI agents to book their Uber, company says." TechCrunch, 2026-11-04. https://techcrunch.com/2026/11/04/almost-no-one-uses-ai-agents-to-book-their-uber-company-says/ (opened 2026-11-11).

Romaniuk, J., and B. Sharp. 2016. *How Brands Grow Part 2: Including Emerging Markets, Services and Durables, New Brands and Luxury Brands.* Melbourne: Oxford University Press.

Sharp, B. 2010. *How Brands Grow: What Marketers Don't Know.* Melbourne: Oxford University Press.

---

## Appendix A. Relation to pre-registration r1 of v0.46 (for the record)

This protocol was first drafted as a direct pre-registration (v0.46 r0, 2026-11-11; r1, 2026-11-14; never locked). On 2026-11-17 the author chose the PCI RR route (standard track, Peer Community Journal) and decided that Presence and Ranking are re-measured inside the study to keep bias-control Level 6; at that time IPA's registration was to take the place of the programme's usual lock (superseded on 26 Nov 2026: see the dated note below). Changes from r1:

1. **Predictors re-measured** in the same post-lock collection (blocks P1–P4; Section 3.4) instead of read from t₄ (v0.42) and v1.14 Stage 1. t₄ values move to code-parity gates, power-simulation inputs and two declared exploratory analyses (Sections 3.4, 4.2, 5.9).
2. **Model selection by rule at collection** (Section 3.3) instead of named models; r1's verification of 2026-11-14 kept as orientation. Contingencies added (provider unavailable → dated amendment; cost above US$100 → design E first).
3. **Cost** recomputed with the predictor blocks and the judge reserve: US$43.92 central, US$85.92 high with Fisker in Cell D (US$44.14 / US$86.38 with Fisker live; r1: US$26.53 / US$58.11 for the choice blocks alone). Block order, cumulative costs and the projection rule updated (Section 3.9).
4. **Power analysis** recast as an a priori analysis on the smallest effects of interest, with re-measurement noise, for H1–H5 (Section 4); r0's precision table kept in substance.
5. **Sensitivities:** S-Search (search-on Presence at t₄) and S-t5 (t₅ Presence) removed: the confirmatory predictors are measured in the collection, search off (D4). S-Panel added.
6. **Checks:** MC_Probes, MC_Predictor (new; approved 2026-11-22) and MC_Judge added; MC_Complete counts all 1,260 calls (1,266 with Fisker live).
7. **Descriptive 3** (model agreement) defined on modal choices per (category, brief), because each model has its own Latin squares and no order is shared across models.
8. **Ranking status** updated: v1.16 (2026-11-12) closed Ranking as part of Presence; H3–H4 unchanged and read as tests of the MODE statistic.
9. **Choice coding made explicit** as the Stage 1 code does it (Sections 5.1, 5.3, 5.4, 5.7): in LIST anything off the list, a written refusal included, is OFF_LIST; in OPEN a written refusal is OTHER; provider-flagged refusals are NONE; *codable* in the drop rule counts every answer coded to a choice outcome.
10. **Conflict of interest** (author's decisions of 2026-11-24; DEVIATIONS Entry 0): an OPEN choice of a Samsung-group brand is coded and reported but excluded from every test (Sections 5.3, 5.4); the declaration adds the two supply ties found after the source phase (Tesla, Hyundai) and the planned company, Third System.
11. **Unchanged:** research questions, hypotheses, verdict rules and thresholds, seeds, briefs and prompt wording, the choice design (two Latin squares per category and six OPEN runs per brief; 762 calls, 182 LIST and 72 OPEN per model, with Fisker live; 756, 180 and 72 since D7 moved Fisker to Cell D as r1 provided), the certified brand matchers, the length-limit stop rule, the US$100 cap with the US$80 pause, the conflict-of-interest declaration apart from item 10, and the AI-use statement.

**Decisions of 2026-11-14 (D1–D8), as applied here.** D1 phase number v0.46 (folder `osf/v46/`). D2 Google chooser: the rule of Section 3.3, which on 2026-11-14 gave Gemini 4 Argon. D3 prompt "I'll buy whatever you pick" (Section 3.5). D4 no search-on arm (Section 3.12). D5 route: PCI RR, settled 2026-11-17 (superseded 26 Nov 2026: programme pre-registration; note below). D6 industry breadth: a follow-up on v0.44's eight industries with its own budget (Section 3.2). D7 Fisker: a dated, sourced AI check before the 2027-01-08 revision; treated like Cell D if it sells no new cars in the US. Made on 2026-11-24: Fisker sells no new cars in the US and moves to Cell D (Section 3.2); every count, cost and power figure of this manuscript is for that design. D8 headphones excluded (Section 3.2; Declarations).

**Note of 27 Nov 2026 (written 26 Nov 2026): route change.** PCI RR declined to review the Stage 1 manuscript (desk rejection, 26 Nov 2026); the study is locked as a programme pre-registration by the programme's normal procedure (Fri 27 Nov 2026, about 8:40 am CT; git tag `v0.46-stage1-ipa`; OSF project ec6wh, folder v46-stage1-lock). Wording changed only (r8): the title and type lines, "after IPA" → "after the lock" and "at submission" → "at the lock", the timeline (Section 9.3, now the programme dates), the passages that addressed PCI RR (Sections 3.3, 3.4, 4.4, 8, 9.1, 9.2; the framing of the conflict-of-interest declaration; the PCI RR policies reference) and this note; the design, hypotheses, sample, models, prompts, budget, analysis and code are unchanged. The tag keeps the name `v0.46-stage1-ipa` that the locked code expects; the name does not mean that the study received in-principle acceptance. The collection window is part of the same change (r9; the author's decision of Thu 26 Nov 2026, 8:36 am): the window no longer waits for the close of the programme's AIAS 6.0 path (final synthesis, target about 2027-04-02) but opens at the first free 72-hour slot after the lock, with arm A's search-data pull 1 (1 Dec 2026) and t₅ (3–6 Dec 2026, with its tail) keeping their dates (Sections 3.3, 3.8, 9.3); wording only.

---

## Change log (Stage 2)

- **r0 (28 Nov 2026).** First full version by the AI assistant: Stage 1 r10 Sections 1–9, references and Appendix A inserted unchanged by script; Sections 10–14 new; every number in them from `fill_stage2_v0_46.py`. Not reviewed by the author.
- **r1 (28 Nov 2026), for the author's review.** The author's seven decisions of Sat 28 Nov, 9:21 pm CT: (1) venue: the programme's own Stage 2 report, on OSF and the website only after the author reads the PDF; (2) DEVIATIONS Entry 10: descriptive 5, the intervals of OR_R, S-Pos-b, PR₁ and the tercile shares, and the two Section 5.9 analyses, computed by a separate labelled script with no model call (Sections 11–13); (3) Sections 1–9 kept verbatim in the locked future tense, with a reader's note; (4) the employer-group term list of Section 5.3 unchanged; (5) Section 7's reading stated: choice is not a new component, H4 weak evidence; (6) no business declaration; (7) "H1 is mostly a test of recall" kept after a rank check (Section 13). All open points that r0 marked for confirmation are resolved.
- **r1 final (28 Nov 2026).** Approved by the author (Sat 28 Nov, 9:59 pm CT). Review marks removed; deposit stated (folder v46-stage2, Entry 10, commit). No number, finding or other wording changed.
- **r2 (29 Nov 2026).** On the author's go of Sun 29 Nov 2026, 9:00 am CT: sentences in Sections 10–14 and the Declarations reworded to the programme's voice rule (contrasts, short standalone sentences, the two em dashes of the conflict-of-interest declaration and one flagged word in prose; the pre-registered labels of H5 are kept). The conflict-of-interest paragraph, which r1 inserted from Stage 1 r10, is now written in the template with that punctuation change only. Sections 1–9, the abstract, every number, table and figure, the AI-use statement and the verdicts are as in r1 final, which stays on OSF.
