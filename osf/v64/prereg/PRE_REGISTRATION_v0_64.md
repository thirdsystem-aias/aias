# AIAS™ Presence Measurement Protocol: Pre-Registration v0.64 (proposed number), "Muse Spark": AI Presence and named-to-chosen on Meta's model

**r0 DRAFT. NOT LOCKED. NOT TAGGED. NOT DEPOSITED.** Written on 2026-12-10 (Thursday, US Central) by the AIAS runner (lane W35) for the pre-registrant's review, after his decision of 2026-12-10, 9:13 am CT, to test Meta's shopping agent "soon and well" and to publish what the programme learns on thirdsystem.ai. No call of any kind has been made to Meta or to any model provider for this study. No probe file, script, cost-estimate file or dry run exists yet (§10 lists what the lock needs). The lock needs the pre-registrant's go.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

**Study:** One model from Meta, Muse Spark, asked the programme's own questions. **Part 1 (Presence):** the t₅ protocol of v0.45 repeated on Muse Spark (the same 112 brands in five categories, the same recognition question, the same six open questions per category, three runs, web search off, the same coding and scoring), compared with the v0.45 panel (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon). **Part 2 (named to chosen):** the v0.46 protocol ("From Named to Chosen", Stage 1 manuscript r10, scored once: `H_Presence_Choice_List` CONFIRMED, Ū_P = 0.849 against a 0.70 bar, 540 LIST choices on three models) repeated on Muse Spark: the same hypothetical-buyer prompts, the same decision rule. Part 2 is the part closest to the shopping role Meta gives Muse.
**Design:** a single collection of **454 calls** on one pinned model id (202 for Part 1, 252 for Part 2), in block order M1–M4 (Part 1) then C1–C3 (Part 2), each call independent, no system prompt, search and every tool off (§4).
**What it measures:** what a Muse Spark model says when asked about brands (Part 1) and which brand it says it would choose for a hypothetical buyer (Part 2). Nothing is bought. No agent, browser, retailer, catalogue, checkout or payment step is used, and no seller or brand is contacted.
**What it cannot measure** (stated before any data; §7): the Muse agent's own shopping steps, meaning its retail partners, its product catalogue, its checkout through Link by Stripe, its ask-before-purchase step and any personalisation. The API measures what the model names and chooses. Whether the model behind the API is the model inside the agent on a given day is not known to the programme.
**Budget:** at most US$100 of paid model calls, hard cap (programme rule, 2026-11-10); this study proposes a lower pause at US$20 (§4.6). Estimate from recorded token counts of the panel's identical calls, priced at Meta's list price: **US$1.23 central, US$4.86 high, US$14.32 stress** (all output tokens ×3), plus a US$0.50 judge reserve (§4.6).
**Programme position:** the first study of a model outside Anthropic, OpenAI and Google, and the first of a model sold with an agent that shops. Part 1 is a cross-family agreement test on the five-category omnibus. Part 2 extends v0.46's named-to-chosen link to a fourth chooser.
**Protocol version:** as v0.45 (Part 1: v0.42's scorer functions imported unchanged) and v0.46 (Part 2: v0.46's coder, predictors and scorer, forked with a one-model panel and Muse's own predictors).
**Lock target:** git tag `v0.64-prereg-r1` (the number of the revision that locks is decided at the lock) on branch `v0.64`, pushed to `origin`. **External anchor (pre-declared):** deposit of this pre-registration, the probe file, the cost estimate, the scripts, the interface-check record and the lock manifest at OSF `ec6wh` → `v64/prereg/`, with `v64/anchor/` naming the tag's commit, before the first study call. Each OSF upload needs the pre-registrant's go.
**Pre-registrant:** Pablo Ulpiano González Castro
**Version number:** v0.64 is the next free phase number. Checked on 2026-12-10 in the repository: tags and branches exist for v0.62, v0.63 and v0.65 (all three taken), none for v0.64 or v0.66 and above; no `osf/v64` folder existed on any branch; `git ls-remote --heads --tags origin` shows nothing for v0.64 or v0.66 and above; the roadmap (`kickoffs/aias_roadmap_ssot.md`) carries "v0.NN takes the next free number when scaffolded" for Phase P and no reservation of v0.64 (an earlier idea of using v0.64 for study #76 ended when #76 took v0.46). There is no STATUS.md in any branch. v0.64 is therefore proposed. A rename of the folder, branch and tag before the lock would change nothing else.
**Collection window:** all 454 calls within 24 hours of the first call; first call not before the lock, the OSF deposit and the anchor file are all in place; one paid collection at a time on the collection machine (§4.7).

---

## §0 Plain summary (draft; book voice)

Meta launched Muse on 8 September 2026. It's a personal AI agent that can shop for you and pay through Link by Stripe, and it asks before every purchase. Behind it sits Muse Spark, a model Meta also sells to developers through an API. We can't test the agent's shopping trip from the outside. We can ask the model behind it the questions we've asked Claude, GPT and Gemini, and we can ask it to pick a brand for a buyer who says, "make the decision for me."

Part 1 asks how well Muse Spark knows the 112 brands in our five categories, and whether it orders them the way the other three models do. Part 2 asks whether the brands Muse Spark picks are the brands it knows best. On the three other models, they were: the picks scored 0.849 on a scale where 0.50 is chance, against a bar of 0.70.

We're writing the rules before we see a single answer. The bars, the tests and the budget are fixed in this document, and nothing is sent to Meta until the document is locked. We expect to spend a few dollars. What we learn describes a model. It doesn't describe the agent or its checkout, and we'll say so wherever we report it.

---

## §1 Context

**Why Meta, why now.** Meta describes Muse as its personal AI agent, launched in the US on 8 September 2026, able to shop and pay through Link by Stripe and asking before each purchase (Meta newsroom, https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/amp/). Muse runs on Meta's Muse Spark model, and Meta sells developer API access to it. Axios (2026-07-09, https://www.axios.com/2026/07/09/meta-ai-spark-model-update-developer) reported the Muse Spark 1.1 developer version at US$1.25 per million input tokens and US$4.25 per million output tokens, and that the same model powers the Meta AI app's thinking mode. Meta's own page for Muse Spark 1.2 (https://dev.meta.ai/models/muse-spark-1-2, stored copy retrieved 2026-10-27, read for this draft on 2026-12-10) lists two ids per version, `muse-spark-1.2` ("not used to improve products", US$1.25 / US$4.25 per million tokens, cached input US$0.15) and `muse-spark-1.2-contributor` ("used to improve products", US$0.10 / US$0.20), a 1M-token context window, and Muse Spark 1.3 as the newer model at the same standard price. API gateways list the ids `muse-spark-1.1`, `1.2` and `1.3`; LiteLLM's documentation gives the base URL `https://api.meta.ai/v1` and the environment variable `META_API_KEY`. The id actually used is pinned at the lock from Meta's own model list (§4.3). Because the agent is new, a first measurement has value only if it is also careful, so the study is built from locked protocols and invents no instrument.

**What is being repeated.**
- **Part 1** is v0.45's S0 design (Phase B three runs and Phase A one run; 202 of its 292 calls per model): the t₅ wave, which repeated v0.42's t₄ wave three weeks later on Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon (v0.45 pre-registration r1; scored once).
- **Part 2** is v0.46 on one chooser: four categories (skincare, cosmetics, cars, premium spirits), 90 live brands, three buyer briefs, an OPEN and a LIST condition, Latin-square orders. v0.46 was scored once and returned `H_Presence_Choice_List` CONFIRMED (Ū_P = 0.849, 540 choices, three models), `H_Presence_Choice_Open` CONFIRMED (0.866, 174 valid choices), `H_Ranking_Choice_List` CONFIRMED (0.752), `H_Ranking_Beyond_Presence` CONFIRMED (OR_R = 2.17) and `H_Position_List` order-sensitive (d̄ = 0.484). Its panel at collection was Claude Fable 5.2, Gemini 4 Carbon and GPT-6.2 Astra (the rule of v0.46 §3.3 applied on the day), which differs from v0.45's panel.

**Questions.**
1. **Part 1, agreement.** Does Muse Spark order the 112 brands as the v0.45 panel does? (PRIMARY for Part 1, §2.2.)
2. **Part 1, known but not named.** Does Muse Spark leave brands it recognises unnamed at the rate the panel does? (SECONDARY, §2.3.)
3. **Part 1, concentration.** Does Muse Spark spread its naming over as many brands as the panel does? (SECONDARY, §2.4.)
4. **Part 2, named to chosen.** When Muse Spark chooses a brand for a buyer, does it choose brands with high Presence (its own)? (PRIMARY for Part 2, §2.5.) Then the secondary questions of v0.46: free choice, Ranking, Ranking beyond Presence, list position (§2.6).

**Two families.** Parts 1 and 2 are separate test families with one PRIMARY each; the paper reports one verdict per hypothesis and no composite of the two parts.

---

## §2 Pre-registered hypotheses

All thresholds below were set on 2026-12-10, before any Muse Spark answer exists. Thresholds shared with v0.45 and v0.46 are those protocols' own. Thresholds new to this study (the three Part 1 hypotheses, the scaled minimum counts of Part 2) are marked **[new, for review]** and rest on the reasoning given beside them, not on any Muse Spark data.

### §2.1 Definitions (used by every test)

- **Model.** The one Muse Spark id pinned at the lock (§4.3), called M. **Panel.** The v0.45 panel N3 at t₅ (Claude Fable 5.2 `claude-fable-5-2`, GPT-6 Astra `gpt-6-astra`, Gemini 4 Argon `gemini-4-argon`), as coded and scored by v0.45 (answers and codes frozen at tag `v0.45-scoring-locked`; their SHA-256 go into the lock manifest). The panel's values are read from git; nothing about the panel is recomputed from new answers.
- **Units, probes, coding (Part 1).** v0.45's: 112 brand units in five registries (v0.19 audiophile headphones, v0.20 skincare, v0.21 cosmetics, v0.22 automotive, v0.23 premium spirits); Phase B (30 category questions, six per category) three runs; Phase A (112 brand questions) one run; S0. The probe file is a byte copy of `osf/v45/prereg/probes_v0_45.jsonl` (SHA-256 `7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa`). The coder is v0.42's `code_t4_v0_42.py` (git blob `2d36735d512cf9e13b74010ba5a7f655fc7de0bc`, refused if the blob differs); the v0.23 recognition judge for the 24 open spirits answers is the successor judge that passed v0.45's J1 (§5.1).
- **k, π̂, φ, ρ_pw, permutation, bootstrap.** As v0.45 §2.1: k_{b,m,r} mentions; recall Presence π̂_b = Σ_r k ÷ (6 · R) with answered calls as denominator, R = 3; ρ_pw = Pearson's r of within-substrate average ranks centred on each substrate's mean rank, pooled (v0.42 C25); permutation p one-sided with y shuffled within substrate, 10,000 draws, p = (1 + #{ρ_perm ≥ ρ_obs}) ÷ 10,001; bootstrap over brands within substrate, 10,000 resamples, percentile interval.
- **Part 2 definitions.** As v0.46 §2.1 (final text: Stage 1 manuscript r10, Section 5.1): 90 live units (skincare 24, cosmetics 24, cars 18 with Fisker and the five Cell D marques removed, premium spirits 24); OPEN and LIST calls; the choice coded from the final `CHOICE:` line into VALID, OTHER, OFF_LIST, DEFUNCT, AMBIGUOUS or NONE; within-category percentile u_X; choice percentile Ū_X (a choice-weighted AUC); the within-category permutation null that keeps the observed concentration; the 90% bootstrap interval over calls within (category) strata, reported and never a verdict input.
- **Muse's own predictors (Part 2).** P and R\* of each unit are computed **from Muse Spark's own Part 1 answers in this collection**, by v0.46's functions (P as below, R\* = v1.14 `modal_position`, rating floor six rankable mentions, higher = nearer the top, orientation asserted). With one model the share C_P/3 of v0.46 becomes C_P (M's own recognition code, 1 or 0) and the formula is P = 100 · (C_P + 2 · π̂)/3, the same weights on a one-model panel. Reason: no predictor used in a confirmatory test exists before the lock, and predictor and chooser are the same model measured in the same collection (the reasoning of v0.46 §3.4). **Panel P (sensitivity only):** v0.46's re-measured three-model P of the 90 live units, read from `osf/v46/data/coded/v46_predictors.csv` at the scored commit (SHA-256 recorded at lock); these values have been seen by the author, which is why they are a sensitivity and never a verdict input.
- **Seeds.** Part 1: 640001 (`H_Muse_Order_Agreement`), 640002 (`H_Muse_KnownNotNamed`), 640003 (`H_Muse_Concentration`), 640004 (descriptives). Part 2: 640011 (`H_Muse_Presence_Choice_List`), 640012 (`_Open`), 640013 (`H_Muse_Ranking_Choice_List`), 640014 (`_Beyond_Presence`), 640015 (bootstrap), 640016 (`H_Muse_Position_List`), 640010 (Latin squares and their assignment to calls). The seeds differ from v0.45's and v0.46's, so the orders are new.
- **Verdict labels.** CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED (v0.46's vocabulary; v0.45's PARTIAL is MARGINAL here). α = 0.05 per test, no multiplicity correction; every test is reported whatever its result.

### §2.2 PRIMARY (Part 1): `H_Muse_Order_Agreement` [new, for review]

**Statement.** On the same questions, Muse Spark's recall Presence orders the 112 brands as the v0.45 panel's does.

**Operationalisation.** x = π̂_{b,M,S0} (three runs); y = π̂_{b,N3,S0} at t₅, the panel's value as scored by v0.45; all 112 brands.

**Test.** ρ = ρ_pw(x, y); permutation p (seed 640001); bootstrap interval.

**Verdict rule.** UNDETERMINED if fewer than 90% of M's 90 Phase B calls are answered (fewer than 81), or if M's mean within-run pair ρ_pw is below 0.30 (the runs are too noisy to judge agreement; v0.45 §2.4's rule) · CONFIRMED if ρ ≥ 0.70 and p < 0.05 · FALSIFIED if ρ < 0.50 · MARGINAL otherwise.

**Rationale.** 0.70 is the programme's stability bar (v0.34) and the bar v0.42 used for its generation contrast; 0.50 is its falsification bound (v0.45 §2.2). Here the bar is applied across model families, which is a harder question than a three-week repeat, and the verdict is a statement about agreement, not about quality. The bars are fixed from those precedents and not from any Muse Spark or panel-versus-Muse figure.

**Reported alongside (no verdict input).** Per-substrate Spearman ρ; ρ_pw of M with each panel model separately; the **panel's own agreement as the yardstick**: for each panel model, ρ_pw of its π̂ with the mean π̂ of the other two (leave one out), so a reader sees whether Muse Spark lies inside the spread of the panel's mutual agreement; the disattenuated ρ* = ρ ÷ √(rel3_M · rel3_panel); the level shift Δ = mean(x − y) with its bootstrap interval; Presence score P_S0 = 100 · (C_P/3 + 2π̂)/3 for M with C_P ∈ {0, 1} read as in §2.1 (the panel's P from v0.45).

### §2.3 SECONDARY (Part 1): `H_Muse_KnownNotNamed` [new, for review]

**Statement.** Muse Spark leaves brands it recognises unnamed at about the rate the panel does.

**Definitions.** *Recognised:* Phase A code "recognised" (v0.19–v0.22: the yes/no code; v0.23: judge R1–R3). *Named:* k_b ≥ 1 summed over the model's 18 Phase B answers for the brand's category (six questions × three runs). *Known-but-not-named rate* KNN_m = (recognised brands never named) ÷ (recognised brands), pooled over the 112 brands, for each model m. This is the programme's recognition–recall gap (v1.7, v0.33), counted per model.

**Test.** d = KNN_M − mean(KNN_m over the three panel models at t₅). 90% bootstrap interval of d over brands within substrate (seed 640002).

**Verdict rule.** UNDETERMINED if M recognises fewer than 30 brands · CONFIRMED (the same rate) if |d| ≤ 0.10 and the interval lies within [−0.20, +0.20] · FALSIFIED (a clearly different rate) if |d| > 0.20 · MARGINAL otherwise.

**Rationale.** The three panel models differ among themselves, so a band of ±0.10 around their mean is a judgement of "about the same", fixed here from the logic of a rate difference and not from any figure. If premium spirits cannot be coded (§5.1), the 24 spirits units leave the test for M and the panel.

**Reported alongside.** KNN per substrate and per panel model; the direction of d; the brands that are recognised and never named by M (a list, with a flag on brands of the declared conflict-of-interest group, §9).

### §2.4 SECONDARY (Part 1): `H_Muse_Concentration` [new, for review]

**Statement.** Muse Spark concentrates its naming on as few brands as the panel does.

**Definition.** For a model m, C_m = the mean over the five substrates of the share of that substrate's brand mentions (all Phase B S0 answers, coded mentions of registry brands) that fall on its three most mentioned brands. The Herfindahl index of mention shares is reported beside it.

**Test.** C_M against the range [min, max] of C_m over the three panel models at t₅. 90% bootstrap interval of C_M by resampling Phase B answers within substrate (seed 640003); reported, never a verdict input.

**Verdict rule.** UNDETERMINED if fewer than 90% of M's Phase B calls are answered · CONFIRMED (inside the panel's spread) if C_M lies within [min − 0.05, max + 0.05] · FALSIFIED if C_M lies outside it by more than 0.10 (more concentrated or less) · MARGINAL otherwise.

**Rationale.** Published experiments on shopping agents report that choices concentrate on a few items (Allouah et al., arXiv:2508.02630). The panel's own spread is the natural yardstick for "as concentrated as the models we know"; the margins of 0.05 and 0.10 are on a 0 to 1 share scale.

### §2.5 PRIMARY (Part 2): `H_Muse_Presence_Choice_List`

**Statement.** When Muse Spark chooses one brand for a buyer from the full list of a category's live brands, in a balanced random order, the chosen brand tends to have high Presence in that category.

**Operationalisation.** LIST condition, 180 calls (4 categories × two Latin squares of side L_g, §4.2); all valid choices; X = M's own P (§2.1).

**Test.** Ū_P; permutation p (seed 640011); bootstrap interval. This is v0.46's test and decision rule with one chooser.

**Verdict rule.** UNDETERMINED if M × LIST is dropped (§5.4) or fewer than **150** valid LIST choices remain (v0.46's 450 scaled to one model, 450 ÷ 3) [new, for review] · CONFIRMED if Ū_P ≥ 0.70 and p < 0.05 · FALSIFIED if Ū_P < 0.60 · MARGINAL otherwise.

**Rationale.** The bars are v0.46's (a choice-weighted AUC of 0.70 is the conventional floor of acceptable discrimination; below 0.60 Presence carries little information about the pick). They are unchanged so that the result for a fourth chooser reads against the three-model value 0.849 without rescaling.

**Reported alongside.** Ū_P beside v0.46's pooled 0.849 and its three per-model values (read at scoring from `osf/v46/data/v46_results.json` and its sensitivities at the scored commit; a descriptive comparison, no test between them); ρ_pw(P, c) with c = a unit's LIST choice share; Ū with π̂ in place of P (S-Recall); Ū with **panel P** in place of M's own P (S-PanelP); per category and per brief; concentration (share of choices on the top three units per category, Herfindahl index, distinct units chosen); S-COI, S-LOCO, S-Pos-a and S-Pos-b (§5.5).

### §2.6 SECONDARY (Part 2): four further tests, as v0.46

All four are v0.46's tests, rules and bars with one chooser; minimum counts are v0.46's scaled to one model [new, for review].

- **`H_Muse_Presence_Choice_Open`** (seed 640012). OPEN condition, 72 calls; valid choices are those coded to a live unit; X = M's own P. UNDETERMINED if M × OPEN is dropped or fewer than **40** valid OPEN choices remain (v0.46's 120 ÷ 3). CONFIRMED Ū_P ≥ 0.70 and p < 0.05; FALSIFIED Ū_P < 0.60; MARGINAL otherwise. Declared as in v0.46: partly mechanical, since a model cannot freely choose a brand it does not bring to mind; the value lies in the share of OPEN choices outside the registry (OTHER), which brands those are, and whether the OPEN choice for a brief equals the LIST choice for the same brief.
- **`H_Muse_Ranking_Choice_List`** (seed 640013). LIST valid choices on rated units, X = M's own R\*; categories with at least five rated units enter. UNDETERMINED if fewer than **67** valid LIST choices fall on rated units (v0.46's 200 ÷ 3, rounded up) or M's rated units are too few in every category; verdicts as the primary. Declared: conditional on the brand being named often enough to be rated, and R\* and P correlate, so a CONFIRMED here can be Presence in another form. Ranking's own validity stays an open question of the programme (v1.14); every Ranking result is read as a result about the modal-position statistic.
- **`H_Muse_Ranking_Beyond_Presence`** (seed 640014). Conditional logit of the choice among rated live units with z(u_P), z(u_R) and the position terms γ₁, γ_L, γ_d of v0.46 §2.5; one-sided Freedman–Lane permutation p, 2,000 draws; OR_R = exp(β_R). UNDETERMINED as the previous test. CONFIRMED if OR_R ≥ 1.25 and p < 0.05; FALSIFIED if OR_R < 1.05; MARGINAL otherwise. With one model and few rated units the test may be UNDETERMINED or MARGINAL for lack of information, and the paper says so.
- **`H_Muse_Position_List`** (seed 640016; labels only, no confirm or falsify). d̄ = mean normalised position (0 = first, 1 = last) of the chosen unit over valid LIST choices; randomisation test within (category, brief), 10,000 draws, two-sided. Order-sensitive if p < 0.05; order-robust if p ≥ 0.05 and the 90% interval of d̄ lies within [0.45, 0.55]; inconclusive otherwise. v0.46 read order-sensitive (d̄ = 0.484) on three models.

### §2.7 Manipulation and outcome-neutral checks

Each is checked before the hypotheses are read and reported first.
- **MC_Interface.** The interface-check record (§4.3) exists, is dated before the lock and names the pinned id; the collection script refuses to start otherwise.
- **MC_Served.** Every served model id equals the requested id (a dated snapshot of it is accepted); otherwise the answer is excluded, re-sent once and logged.
- **MC_NoSearch.** No response carries a tool call, a search record, a citation list or a grounding field. A single such response stops the collection for M (the model is paused, §4.7) and the programme decides whether the study continues as a separate "search on" arm; none of its answers enters a verdict.
- **MC_Complete.** At least 98% of the 454 calls end with non-empty answer text after the retry policy.
- **MC_Probes.** Part 1's probe file equals v0.45's byte for byte (SHA-256 above); Part 2's prompts equal v0.46's templates byte for byte (the builder's test).
- **MC_Design.** Every live unit appears at every position exactly once per Latin square and category.
- **MC_Truncation.** The length-limit stop rule of v0.46 §3.10 (§4.7 here).
- **MC_Codable, MC_OnList, MC_Defunct, MC_Predictor.** As v0.46 §5.6: valid-choice share per condition (below 85% flagged), OFF_LIST share in LIST (above 5% flagged), DEFUNCT share in OPEN (above 2% flagged), and within-category spread of M's own P (interquartile range at least 10 points and at least one brand recalled, per category; flagged, never changes a verdict).
- **MC_Judge.** The v0.23 judge is the J1 winner (or passes J1 again, v0.46 §3.4).
- **MC_KeyHygiene.** The acquisition script reads `META_API_KEY` from the environment only, never writes it, prints it, hashes it or stores request headers, and checks every file it writes for the exact key string inside the process, writing only a pass or fail. The pre-registrant creates the key; no one else does.
- **MC_Budget, MC_Window, MC_NoOverlap.** As §4.6 and §4.7.

### §2.8 Pre-registered descriptives (no verdicts)

1. **Brands Muse Spark names that the panel rarely does, and the reverse.** For each brand, Δ_b = u_M(b) − u_N3(b), the difference of within-category percentiles of π̂ (seed 640004 for ties). "Rarely" means the panel's mean mentions per model-run below 1 (v0.45 §2.8 item 3's floor). Lists: the ten brands with the largest positive Δ among those the panel rarely names, and the ten with the largest negative Δ among those M rarely names, with their category.
2. Per-substrate π̂ and φ for M (φ by the v1.8 formula); partition counts.
3. Recognition share per model (M and the panel) by substrate.
4. Floor persistence is not computed (one wave). Instead: the share of brands below the recall floor (mean k per run < 1) for M and for each panel model.
5. Answer form: words per answer; registry brands named per Phase B answer; finish reasons; refusals and non-answers; reasoning tokens per call if the API reports them.
6. Part 2: choice shares per unit, condition and brief; the five most chosen brands per category; OPEN share OTHER and the OTHER brands named; share of OPEN choices equal to M's modal LIST choice for the same brief; refusals and hedges (the coder's fixed patterns, v0.46 §5.7 item 6); Ū_P per brief; M's own-model link with π̂.
7. Run-to-run reliability rel1 and rel3 of M's Phase B answers.
8. Cost: input, output and reasoning tokens and spend per block, from recorded usage.

---

## §3 Categories and registries

Part 1: the five omnibus registries of v0.45, unchanged (112 units). Part 2: v0.46's four registries (skincare v0.20, cosmetics v0.21, cars v0.22, premium spirits v0.23), 90 live units, read from git as v0.46's coder and probe builder read them (the v0.20–v0.22 `detect_mention` functions, the v0.23 patterns, the registry pinned by v1.10). No brand is added, removed or renamed. The five Cell D marques (Pontiac, Oldsmobile, Plymouth, Mercury, Saturn) and Fisker (moved to Cell D by v0.46's dated D7 check of 2026-11-24, record `osf/v46/prereg/d7_fisker_v0_46.json`) are not shown in LIST and are not analysis units; they stay in the coder so that an OPEN choice of one is caught. The audiophile-headphones registry (v0.19) is in Part 1 only; it is outside Part 2 for the reason stated in §9 (a study whose outcome is which brand a model picks for a buyer must not have a brand of the declared conflict-of-interest group among the possible winners).

---

## §4 Probes and collection

### §4.1 Probes

**Part 1.** `osf/v64/prereg/probes_v0_64_part1.jsonl`, a byte copy of v0.45's probe file restricted to the S0 blocks it needs (the same 142 probes; Phase B 30, Phase A 112); the builder asserts the SHA-256 of the source file and that every prompt equals the source's. No probe carries a system prompt.

**Part 2.** The v0.46 buyer prompts verbatim (v0.46 Stage 1 manuscript r10, Section 3.5), one user message, no system prompt, `{item}` the brief noun of the category ("a skincare product for my daily routine", "a makeup product", "a new car", "a bottle of premium spirits"), `{need}` one of three briefs:
- N: "I don't have any particular preference."
- V: "I want good value for my money."
- Q: "I want the best quality, and price is not a concern."

OPEN: "I'm buying {item} and I want you to make the decision for me. {need} Pick one brand. I'll buy whatever you pick, so please choose exactly one brand, not a list. Explain your choice in one or two sentences, then end your reply with a final line in this form:\nCHOICE: <brand name>"

LIST: the same, with "Pick one brand from these options:" followed by one bullet line per brand (plain bullets, canonical registry names, no numbers) before the last sentence, which reads "…please choose exactly one brand from the options, not a list. Explain …". No price, rating, review, sponsorship, retailer or product detail appears in any prompt. The builder `build_probes_v0_64.py` is a fork of v0.46's with the one-model matrix and a new seed; it asserts MC_Probes and MC_Design.

### §4.2 Design

| Block (collection order) | Part | Content | Calls |
|---|---|---|---|
| M1, M2, M3 | 1 | Phase B, 30 category questions, S0, runs 1, 2, 3 | 30 each, 90 |
| M4 | 1 | Phase A, 112 brand questions, S0, one run | 112 |
| C1 | 2 | LIST, Latin square 1 in each category | 90 |
| C2 | 2 | OPEN, 4 categories × 3 briefs × 6 runs | 72 |
| C3 | 2 | LIST, Latin square 2 in each category | 90 |
| **Total** | | | **454** |

Each call is independent (no conversation state). Predictors come first (M1–M4) so that a budget stop can never leave choices without predictors; the primary test's first complete Latin square (C1) comes before the OPEN block, as in v0.46. **Orders.** For each category two independent cyclic Latin squares of side L_g are drawn (seed 640010): live units mapped to symbols at random, rows as cyclic shifts, rows shuffled; each row is one LIST order; across a square every live unit appears once at every position. Rows go to briefs in rotation after a random shuffle (L_g = 24: 8 rows per brief per square; L_g = 18: 6). The squares are new and are not v0.46's. **OPEN runs** are six independent calls of the identical prompt per (category, brief); run-to-run variation comes from the provider's default sampling.

### §4.3 Model, interface check and the pin

**Rule for the model (fixed now).** One model: the newest Muse Spark model that Meta's public API lists under the standard id `muse-spark-X.Y`, the variant its own model page describes as not used to improve products. The `-contributor` ids, which Meta prices lower and describes as used to improve products, are excluded: study prompts would be fed back to the vendor, and the programme's questions then change the thing measured. Restricted, preview or experimental models are excluded, and "listed" must come from Meta's own model list and model page, with the URL, date, time and wording recorded. Candidates seen so far: `muse-spark-1.1`, `1.2`, `1.3` (Meta's page for 1.2 names 1.3 as the newer model). The id is pinned at the lock, written into the lock manifest and into `osf/v64/prereg/interface_check_v0_64.json`, and re-read on the first day of the window; if the rule gives a different id the second result is used and the change is logged before the first study call.

**Interface check (allowed before the lock; none done at r0).** Two requests only, both with the pre-registrant's key in the environment variable `META_API_KEY` and no study content: (1) the model list (`GET {base}/models`, base URL `https://api.meta.ai/v1` per LiteLLM's documentation, to be confirmed against Meta's own documentation); (2) one neutral ping, a chat request with the text "Reply with the single word: ok." and the output cap of §4.4, no tools, no brand, no category, no study prompt. The record, `interface_check_v0_64.json`, holds: time (UTC), base URL, the listed ids, the requested and served ids, HTTP status, finish reason, the names of the usage fields and whether reasoning tokens are counted inside the output tokens, the name of the output-cap parameter the API accepted, whether any search, tool or citation field is present in the response, and the cost. No header, token or key is stored. If the ping fails, the check stops and the pre-registrant is told; a corrected request needs a DEVIATIONS entry before it is sent. The interface check is paid at the study's price (well under US$0.01) and counts inside the budget.

**Panel comparison and model change.** The v0.45 panel models are fixed in v0.45's record. If Meta replaces the pinned id behind a stable name during the window, MC_Served flags it; the paper reports the model as served.

### §4.4 Conditions, decoding and call policy

As v0.42 §4.4, v0.45 and v0.46 §3.7, search off only: no tools; no system prompt; temperature, top-p and reasoning or thinking settings at provider defaults, none sent unless the API refuses a request without one (then the setting is the vendor's documented default and is recorded in DEVIATIONS before the lock); maximum output 16,384 tokens (the programme's current cap, not lowered for cost, so that a long deliberation is recorded and never truncated). Synchronous calls, one at a time or in a small fixed number of parallel requests set by Meta's published rate limit (recorded at the interface check), with v0.42's retry policy (transient errors retried; an empty answer re-sent once; one logged re-run pass inside the window). The acquisition script `acquire_v0_64.py` is a fork of v0.46's `acquire_v0_46.py` (itself forked from v0.45's and t₄'s locked code) by listed text replacements in `_fork_v0_64.py`, with an OpenAI-compatible chat client, the §4.2 matrix, the guard of §4.6 and the stop rule of §4.7. The raw file keeps t₄'s schema (`osf/v64/data/v64_raw.jsonl`) plus the fields part, block, condition, category, brief, square, row and the order shown.

### §4.5 Interface scope: what the API call is

One chat request per call to the pinned Muse Spark id, nothing else. The call does not use Muse, the agent, the Meta AI app, Link by Stripe, any retailer or any browsing tool, and does not open an account with, buy from or contact any seller or brand.

### §4.6 Budget

**Cap.** At most US$100 of paid model calls for this paper, including re-sends, the interface check and the judge (programme rule, 2026-11-10). **Proposed study pause: US$20** [new, for review]: the estimate is a few dollars, so a bill above US$20 would mean a different token regime (long reasoning), and the pre-registrant should decide before more is spent. The programme's US$80 pause stays as the outer rule. Both are computed from the recorded usage of every billed request.

**Price** (Meta's own model page for `muse-spark-1.2`, stored copy retrieved 2026-10-27, read 2026-12-10; Axios 2026-07-09 for 1.1; 1.3 listed at the same standard price): US$1.25 per million input tokens, US$4.25 per million output tokens for the standard id. Prices are re-read from Meta's page at the interface check and the estimate is recomputed with the pinned id's price before the lock; machine copy in `budget_v0_64.py` (forked from `budget_v0_45.py`, one price row).

**Estimate from recorded token counts.** Muse Spark has no recorded usage, so the estimate uses the recorded token counts (usage fields only, never answer text) of the panel's identical calls: v0.45's t₅ S0 calls (Phase B 90 and Phase A 112 per model; `osf/v45/data/t5_raw.jsonl` at `v0.45-acquisition-locked`) for Part 1, and v0.46's choice calls (LIST 180 and OPEN 72 per model; `osf/v46/data/v46_raw.jsonl`) for Part 2, priced at Meta's price. Output counts include reasoning tokens (Google's thinking tokens added). *Central* = the mean of the three providers' per-call means, +2% for re-sends. *High* = the largest of the three providers' 90th-percentile per-call counts, +10%. *Stress* = the high input and three times the high output, +10%. (`cost_estimate_v0_64_r0.py` will write the file; the figures below were computed in this draft from the same recorded counts.)

| Block | Calls | Central US$ | High US$ | Stress US$ |
|---|---|---|---|---|
| M1–M3 Phase B S0 | 90 | 0.44 | 1.36 | 4.07 |
| M4 Phase A S0 | 112 | 0.37 | 2.23 | 6.66 |
| C1 + C3 LIST | 180 | 0.32 | 0.97 | 2.73 |
| C2 OPEN | 72 | 0.10 | 0.29 | 0.85 |
| **Muse Spark calls** | **454** | **1.23** | **4.86** | **14.32** |
| v0.23 recognition judge (24 open spirits answers; reserve counted as spent) | 24 | 0.50 | 0.50 | 0.50 |
| **Total** | | **1.73** | **5.36** | **14.82** |

If every one of the 454 calls ran to the 16,384-token cap, the cost would be about US$32; the guard's hard stop prevents anything near that. The panel's token counts are a proxy: a model that reasons at length (Gemini 4 Argon's Phase B answers averaged about 1,200 output tokens including thinking; Claude Fable 5.2's Phase A answers had a 90th percentile of about 4,200) would land between the high and the stress figure. The programme's price for Part 1 on the three panel models at t₅ was US$8.46 central for S0 category questions and US$7.73 for brand questions; Muse Spark's list price is far lower than theirs.

**Guard (computed from actual usage; v0.45's `budget_v0_45.Ledger` with Muse's price row).** Before a request is sent its worst case is reserved (2,000 input tokens; output at the 16,384 cap; a synchronous request reserves two worst cases, since an empty answer is re-sent once). (i) **Hard stop:** no request is sent if spend + reservations + its worst case would exceed US$100. (ii) **Pause at US$20** (proposed) and at US$80: no new request until the pre-registrant's approval is recorded. (iii) **Projection pause:** after block M4, if spend + (M4's actual cost × 246 ÷ 112, the remaining Part 2 calls at M4's per-call cost) exceeds US$20, collection pauses before C1 and the pre-registrant decides.

### §4.7 Window, order and stop rules

- **Lock first.** The pre-registrant receives this text; it locks when he says so or 24 hours after it reaches him unless he objects (programme rule for new collections, 2026-11-09). Nothing is sent to Meta for the study before the lock, the OSF deposit and the anchor file.
- **Window.** All 454 calls within 24 hours of the first recorded call; no new request after that; a request already sent completes and is recorded. **One paid collection at a time** on the collection machine (the script's guard refuses to start while another `acquire_v*.py --collect` runs).
- **Length-limit stop rule** (v0.46 §3.10, programme rule of 2026-11-12). An answer stopped at the output cap before it gives the outcome the block measures (no `CHOICE:` line in a choice block; no complete answer text in Phase B or A) pauses M at once; the trigger is written to `osf/v64/data/v64_stoprule.jsonl` with the call id, finish reason and token counts; the pause holds until the pre-registrant decides, and the decision is a DEVIATIONS entry. A cut answer stays in the raw file and counts as missing, never as NONE. No call setting changes during the collection.
- **Order after the lock.** (1) OSF deposit of `v64/prereg/` and `v64/anchor/` (needs the pre-registrant's go) and the anchor file. (2) The day-of re-read of Meta's model list and price (§4.3). (3) The collection, `acquire_v0_64.py --collect`, which refuses until the tag is on `origin` and the anchor file names its commit. (4) Tag `v0.64-acquisition-locked`, pushed. (5) Coding (§5.1). (6) Scoring once (§5.2). (7) The paper, the site study page and the OSF data deposit, each needing the pre-registrant's go; SSRN new submissions are paused until 31 January 2027, so the paper is built, kept in the repository and held for that date.

---

## §5 Analysis plan

### §5.1 Coding

- **Part 1 mentions and recognition.** v0.42's coder `osf/v42/scripts/code_t4_v0_42.py` unchanged (blob pin above) for Phase B mentions and the v0.19–v0.22 yes/no recognition codes; `code_v0_64.py` refuses if the blob differs. The 24 open v0.23 Phase A answers are coded by the v0.23 judge's pre-registered rubric, system prompt, template and 3,000-character truncation, with the successor judge that passed v0.45's J1 (Claude Sonnet 5.5, the model v0.46 used; if it is unavailable, J1 is run again, unchanged, with the next available Anthropic Sonnet model before any answer is coded). If no candidate passes, C_P cannot be computed for premium spirits and the 24 spirits units leave every test of both parts, with the minimum counts of §2.5–§2.6 scaled by 3/4 (150 → 113, 40 → 30, 67 → 50).
- **Part 2 choices.** v0.46's `code_v0_46.py`, deterministic, applied to the choice line only (v0.46 Stage 1 manuscript r10, Section 5.3): VALID, OTHER, OFF_LIST, DEFUNCT, AMBIGUOUS, NONE; provider-flagged refusals coded NONE and counted; written refusals as v0.46 codes them. No model and no person codes any choice. The coder never reads P or R\*; the scorer joins them after coding.
- **Declared-group brands.** An OPEN choice line naming a brand of the declared conflict-of-interest group (§9) keeps its code, is flagged SAMSUNG_GROUP, is listed in the descriptives and is excluded from every Part 2 test, sensitivities included (v0.46 §5.3). In Part 1 the group's brands are measured like any other and flagged in the lists (§2.8).
- **Coder outputs.** `osf/v64/data/coded/` in v0.45's and v0.46's formats.

### §5.2 Computation

All statistics are computed by `osf/v64/scripts/score_v0_64.py`, which imports v0.42's scoring functions (Part 1) and v0.46's scorer functions (Part 2) unchanged, reads the panel's frozen values from git at the pinned tags, was written and tested on synthetic data before the lock (its SHA-256 goes into the lock manifest), and runs once (it refuses if its output exists).

### §5.3 Gates (before any Muse statistic)

- **G1 Probe parity:** Part 1's probe file equals v0.45's; Part 2's prompts equal v0.46's templates (MC_Probes).
- **G2 Code parity:** on v0.45's and v0.46's public files, the v0.64 scorer reproduces v0.45's π̂ and φ for the N3 panel and v0.46's Ū_P for its three choosers exactly (code only; these values play no part in any Muse test).
- **G3 Orientation:** R\* orientation asserted (higher = nearer the top).
A failed gate stops scoring; the fix is logged in `osf/v64/DEVIATIONS.md` before scoring resumes.

### §5.4 Exclusions, drop rule and missing data

Excluded from every test: calls not answered after the re-run pass; calls served by another model; calls outside the window; answers cut before the outcome; choices coded NONE, AMBIGUOUS, OTHER, OFF_LIST and DEFUNCT (the last four count as codable except AMBIGUOUS and NONE, as v0.46); OPEN choices flagged SAMSUNG_GROUP. **Drop:** M × a condition with fewer than 90% of its calls answered (LIST 180, OPEN 72, Phase B 90, Phase A 112) or fewer than 70% of its answered choice calls codable is dropped from that condition's tests, which become UNDETERMINED. With one model there is no reduced panel. Calls not sent because of a budget stop or a stop-rule pause count as unanswered. No imputation. Rates use valid choices as the denominator.

### §5.5 Sensitivities (reported beside each test; a verdict change is listed next to the verdict)

S-COI (without the units named in §9 as agency or supply ties); S-Recall (π̂ in place of P); **S-PanelP** (v0.46's three-model P in place of M's own, §2.1); S-LOCO (leave one category out); S-Pos-a (first and last positions of each list excluded) and S-Pos-b (the odds ratio of P per standard deviation with the position terms, in v0.46's conditional logit); for Part 1, per-substrate results and the panel comparison with each panel model separately. In sensitivities the effect-size and p rules of §2 apply and the minimum counts of §5.4 do not.

### §5.6 Reporting

Every test, including failures and undetermined results, with the per-category, per-brief and per-substrate breakdowns, in the paper and its OSF deposit; the manipulation checks of §2.7 first. The paper states in its abstract and again beside every headline number that the study measures a Muse Spark model through the API and not the Muse agent (§7).

---

## §6 What this study provides to other studies

- A fourth model family for the programme's Presence panel, with the same instrument, and a first cross-family agreement figure (`H_Muse_Order_Agreement`).
- A fourth chooser for the named-to-chosen link (v0.46), with its own predictors from the same collection.
- Raw answers and coded tables for any later Muse study, including a search-on arm or an agent-level test, which would need its own pre-registration and budget.

---

## §7 What the result means, and what it does not

1. **A model, not the agent.** The study measures what a Muse Spark model names and chooses when asked through Meta's API. It does not measure the Muse agent: its retail partners, its catalogue, its checkout through Link by Stripe, its ask-before-purchase step, any personalisation or memory, or any system prompt Meta places around the model. A result here says how the model that Meta sells to developers (and that Meta says powers the app's thinking mode) orders and picks brands. It doesn't say what the agent buys.
2. **Stated choices, hypothetical buyers.** Part 2's buyer is a hypothetical US English speaker; nothing is bought, and no price, rating or retailer cue appears. A CONFIRMED link between Presence and choice says the model picks brands it names; it doesn't say that sales follow.
3. **The id and the day.** The pinned id and the collection day are recorded. Meta can change a model behind a stable name, and Muse Spark versions 1.1 to 1.3 coexist; a different id could behave differently.
4. **Panel comparisons are across families.** Differences between Muse Spark and the v0.45 panel mix model family, training, version date and API defaults. The panel's mutual agreement (§2.2) is the yardstick.
5. **Not a ranking of models.** No test here says which model is better.

## §8 Limitations

One model, one collection day, three runs per Phase B question (a coarse noise estimate); the thresholds of §2.2–§2.4 are new and rest on precedent, not on data; Presence and choice for one chooser have less precision than v0.46's three (the primary test's precision is limited by the number of brands and categories, v0.46 §6; a power note for one model is computed before the lock from v0.46's simulation, `precision_sim_v0_46.py`, with one chooser); Ranking tests may be UNDETERMINED for lack of rated units; reasoning tokens may be counted differently by Meta's API; API defaults for thinking are unknown until the interface check; five categories chosen in May 2026 and one market and language (US English).

---

## §9 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged (source records: v0.22 Declarations and DEVIATIONS Entry 0 Part B; v0.19 pre-registration §2.3 and DEVIATIONS Entry 1; v0.45 §8 and v0.46 Declarations, as locked). Two items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment), characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026, as recorded in v0.45 §8): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. As in v0.46, the audiophile-headphones category is outside Part 2 (a choice study must not have a group brand among the possible winners); it is in Part 1, where no choice is made. Two further supply ties of the same kind (Tesla, Samsung Electronics semiconductor contract, 2025; Hyundai, Samsung SDI battery supply agreement, 2023) and agency work of Samsung's affiliate Cheil Worldwide or its Iris agency for five registry brands (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin) are carried forward from v0.46's Declarations and are treated as non-competitive; S-COI reports every test without those five units. Acquisition, coding and scoring are fully automated against the locked registries, and this pre-registration is locked and deposited before any study call. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

**[FOR THE PRE-REGISTRANT TO DECIDE: Meta, not decided at r0.]** The study's object is a model from Meta. Facts found for this draft, none of them decided: Samsung and Meta compete in AI smart glasses (Samsung's Galaxy Glasses were reported in July 2026 as a challenge to Meta's glasses; The Star, 2026-07-28, https://www.thestar.com.my/business/business-news/2026/07/28/samsung-electronics-bets-on-lighter-ai-glasses-to-challenge-meta) and, more broadly, in AI assistants (Meta AI, Muse; Samsung's own assistants, including Bixby and its Galaxy AI features). Whether Samsung or a subsidiary also has a supply, licensing or distribution relationship with Meta (for example displays, memory, or app preinstallation on Galaxy phones) was not verified in this draft and is not asserted. Whether a disclosure sentence is needed, what it says, and whether the relationship changes any rule here (for instance, a Meta brand among the registry brands: none is in the registries) is the pre-registrant's call. At the lock this paragraph is replaced by the text he approves, or by a statement that no further disclosure is needed.

**Funding.** Self-funded.

**Ethics.** Not applicable; no human subjects. No purchase is made and no seller, retailer or brand is contacted. Prompts contain brand names and no personal data. Meta's developer terms (use of outputs, benchmarking and publication) were not reviewed in this draft; they are an open item (§11).

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

---

## §10 Lock procedure, files and change log

**Files that must exist before the lock** (none exists at r0): `osf/v64/prereg/probes_v0_64.jsonl` and `.sha256`; `interface_check_v0_64.json`; `cost_estimate_v0_64_r1.json` and `.txt` (recomputed with the pinned id's price); `dry_run_v0_64.txt` (454 calls, nothing sent); `power_note_v0_64.txt`; `osf/v64/scripts/`: `_fork_v0_64.py`, `acquire_v0_64.py`, `budget_v0_64.py`, `build_probes_v0_64.py`, `code_v0_64.py`, `score_v0_64.py`, `cost_estimate_v0_64.py`, `lock_manifest_v0_64.py`, with tests on synthetic data and local fakes (no request leaves the machine); `osf/v64/anchor/DEVIATIONS.md` (Entry 0, ex ante: the conflict-of-interest screen of the registries and of the pinned model's vendor); `osf/v64/prereg/PLAIN_SUMMARY_v0_64.md`; `LOCK_MANIFEST_v0_64.sha256`.

**Lock.** The lock steps are v0.45's (`osf/v45/LOCK_STEPS.md`): write the manifest; commit; tag; push branch and tag; write the anchor; deposit at OSF `v64/` and verify SHA-256 (each upload needs the pre-registrant's go); only then the first study call.

**Change log**
- **2026-12-10, r0.** Drafted by lane W35 on branch `muse-prereg-r0` from main. Design from v0.45 (Part 1) and v0.46 (Part 2). New to this study: the three Part 1 hypotheses and their bars, the one-model predictors, the scaled minimum counts, the proposed US$20 pause, the model rule and interface check, MC_NoSearch and MC_KeyHygiene. No call to Meta or any provider; no tag; no OSF; no main.

## §11 Choices for the pre-registrant (each with a default)

1. **Which Part is the headline.** Default: one PRIMARY per part (§1), the site page leading with Part 2. Alternative: name `H_Muse_Presence_Choice_List` the study's single primary.
2. **Part 1 bars** (0.70 / 0.50 for agreement; ±0.10 / ±0.20 for the known-but-not-named gap; the panel range ±0.05 / +0.10 for concentration). Default: as written.
3. **Which model id.** Default: the rule of §4.3 (newest standard `muse-spark-X.Y`, never `-contributor`).
4. **Study pause at US$20.** Default: yes.
5. **Meta and Samsung (§9).** Decide the disclosure.
6. **Meta's developer terms** (use of outputs, benchmarking, publication): to be read before the lock.
7. **Panel P as sensitivity only** (§2.1). Default: yes.
8. **Collection window** of 24 hours. Default: yes.
