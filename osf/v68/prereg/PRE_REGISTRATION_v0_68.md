# AIAS™ Presence Measurement Protocol: Pre-Registration v0.68 (same day, same settings): does a change of AI models reorder brands on Consistency?

**Revision r1, locked on 2026-12-23 (UTC).** It is locked once the tag `v0.68-prereg-r1` is on origin. No model has been asked anything for this study.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Is it the change of models that reorders brands on Consistency, or everything else that changed with it? |
| Design | The program's 30 category questions, asked twelve times of seven models in one window of 72 hours, with the same settings: 2,520 calls, search off |
| Models that decide | Older: Claude Opus 4.5, GPT-4o, Gemini 2.5 Flash-Lite. Newest: Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |
| Brands | The 112 units of five registries (v0.19 to v0.23), unchanged |
| Cost | $34.43 low, $44.69 expected, $102.46 high. The script pauses at $65 and sends nothing that could take recorded spend past $90 |
| Must run by | Last request January 6, 2027, 23:59 US Central, so that a batch of up to 24 hours still ends before January 8. OpenAI shuts GPT-4o down on January 14 |
| Lock | Tag `v0.68-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v68`, before the first call |

---

## §0 Plain summary

Consistency says how evenly a set of AI models names a brand. When we moved from the older models to the newest ones, the brands changed places on that score. We took it as a warning: start a new baseline when the models change.

Two outside readers found a hole. That comparison changed the models, and it also changed how many models there were, how many times we asked, how long an answer could be, the temperature setting and the date. So we can't say which of them moved the brands.

This study changes one thing. Three older models and three newest ones, one from each company, get the same questions with the same settings in the same three days. We ask everything in four separate rounds, so we also know how much brands move when nothing changes at all. If the order between old and new is worse than that, the models did it.

GPT-4o goes away on January 14, 2027. After that date nobody can run this test with GPT-4o.

---

## §1 Context

**The measure.** For each brand, the dispersion ratio compares how much the models differ in how often they name it with what chance would give. Consistency is 100 minus that ratio put on a 0 to 100 scale (v1.8; Preview rule in §5.1).

**What is known.** In registered tests, the brand order on the ratio carried over from the older panel to the newest at 0.306 (v0.42, between the bars of 0.30 and 0.50) and at 0.21 (0.18 after a coding correction; v0.48, failed, with four older models). On the same models it held at 0.678 over five months and 0.682 over three weeks. Post hoc, the score carried over at 0.436. With one older model per provider and one run on each side, the ratio carried over at 0.172 on average over eight possible sets. That average hides a range from −0.03 to 0.415; the three older models used here gave 0.197. The answers behind those figures still came from different days and settings.

**The settings that differed.** The older models were asked with limits of 1,024 or 2,048 tokens, with temperature 0 in premium spirits, once per question. The newest were asked with a limit of 16,384 tokens and the vendor's defaults, three times.

**Published work.** A search on 2026-12-22 found audits that compare current models with one another, that vary the buyer persona or the reasoning effort (arXiv:2605.30207), or that repeat queries over hours to weeks (arXiv:2610.19608, title and abstract listing only). Two company pages come closer. Evertune (March 2026) reports that a new small GPT model recommended about 37% fewer brands than the one before it, and doesn't give its settings or a repeat baseline. Pixelmojo (October 2026) scored one brand on an old and a new GPT model with three runs each and found a difference of 4 points or less. No study was found that asks two generations from several vendors the same brand questions in one window, with matched settings and a repeat of each, and compares the order of many brands. The search was short, so this is a statement about what was found.

**The archive was seen before the primary measure was chosen.** An earlier draft of this text justified its bar with a drop of 0.33 to 0.46. Those figures belong to the ratio. The table gives the drop from the same models to other models on the archived answers: older models from May to November, one run a side, 95% intervals that resample brands, all answers coded with this study's matcher (§4).

| Measure | Brands | Mean of eight older sets | Opus 4.5, GPT-4o, Flash-Lite (this study's set) |
|---|---|---|---|
| Ratio | all with a value | 0.40 (0.18 to 0.57) | 0.51 (0.21 to 0.76) |
| Score | named in a third of the answers (6 of 18) | 0.18 (−0.17 to 0.51) | −0.14 (−0.63 to 0.34) |
| Score | named in a ninth (2 of 18), this study's own floor | 0.37 (0.13 to 0.57) | 0.40 (0.04 to 0.73) |
| Score | the same floor, met on every side, as in this study | 0.26 (0.00 to 0.49) | 0.23 (−0.17 to 0.63) |
| Fleiss' kappa | all with a value | 0.26 (0.11 to 0.42) | 0.20 (−0.12 to 0.50) |
| Fleiss' kappa | the floor of a ninth, met on every side | 0.13 (−0.05 to 0.32) | 0.01 (−0.28 to 0.29) |

With the published coding the eight-set means are 0.34, 0.16, 0.30, 0.19, 0.26 and 0.15. So the size of the archive's drop depends on the measure, on which brands are kept and, a little, on the coding. The reasons for the primary measure and its bar are in §3.1, and neither rests on the size of a drop in this table. The choice was made with these figures in view, before any answer of this study.

**What the drafter had seen.** Every archived result above, and the archived answers' naming rates by brand, model and question, which feed the power simulation (§6). No older and newest answers from one window exist anywhere in the program.

---

## §2 Design

### §2.1 Questions

The 30 category questions of the fourth and fifth waves, word for word: six in each of headphones, skincare, cosmetics, cars and premium spirits (`probes_v0_68.jsonl`, cut from the fifth wave's file, SHA-256 `7aa246ee…323aa`; a test compares them). None names a brand. No system prompt.

### §2.2 Models and seats

Each generation has three seats, one per provider.

| Seat | Older generation | Newest generation |
|---|---|---|
| Anthropic | `claude-opus-4-5` | `claude-fable-5-2` |
| OpenAI | `gpt-4o`; stand-in `gpt-4o-mini` | `gpt-6-astra` |
| Google | `gemini-2.5-flash-lite` | `gemini-4-carbon` |

Gemini 2.5 Flash can't be used. On December 3, 2026 all 142 answers requested from `gemini-2.5-flash` came from `gemini-3.5-flash-lite` (v0.48, served-model check), although Google's pages announce no shutdown. Gemini 2.5 Flash-Lite was still answering under its own name. Claude Opus 4.5 and GPT-4o were their vendors' larger models in the program's first panel; Flash-Lite was Google's smaller one, so the change at Google is one of tier as well as of generation. "Newest" means the models of the program's current panel. OpenAI has since released GPT-6.3 Astra (December 2026), which isn't in the panel. Claude Sonnet 4.5, the panel's other Anthropic model, was retired on November 30, 2026.

**Status, read on the vendors' own pages on 2026-12-22.**

| Model | Status | Page |
|---|---|---|
| GPT-4o, GPT-4o mini | Deprecated; shutdown January 14, 2027 | developers.openai.com/api/docs/deprecations |
| Claude Opus 4.5 | Deprecated November 23, 2026; tentative retirement January 22, 2027 | platform.claude.com, model deprecations |
| Gemini 2.5 Flash-Lite | "No shutdown date announced" (copy of November 2, 2026) | ai.google.dev/gemini-api/docs/deprecations |
| Claude Fable 5.2 | Active; not sooner than November 9, 2027 | platform.claude.com, model deprecations |
| GPT-6 Astra | No deprecation notice (model page, copy of December 19, 2026) | developers.openai.com |
| Gemini 4 Carbon | No shutdown date announced (read for v0.66 on December 22, 2026) | aistudio.google.com/docs/deprecations |

**Access.** The program's logs hold answers from Claude Opus 4.5, GPT-4o, GPT-4o mini and Gemini 2.5 Flash-Lite, each under its own served ID, on December 3, 2026 (v0.48) and from the three newest on December 22, 2026 (v0.66), under the same account. No call was made to check this again.

**If a model isn't served.** Just before the first call, `check_models_v0_68.py` asks each vendor's free model list, which bills nothing. A list can show a name that another model answers for, so `acquire_v0_68.py --feasibility` then sends each model one neutral prompt ("Reply with the single word: ready") and reads the served ID. A model that isn't on the list isn't asked. The collection doesn't start if that check is missing or older than 24 hours.
1. If GPT-4o is missing or answered by another model, GPT-4o mini takes the seat. GPT-4o mini is asked in any case.
2. If a seat has nobody left, the study doesn't start, and that is recorded as NOT RUN. No other model is brought in.
3. The same rule applies after collection: a round counts only if every seat has a model with 90% of its 90 answers in it. Over the rounds that count, a model with fewer than 90% of its answers loses its seat to its stand-in, or leaves it empty. With an empty seat, or fewer than two rounds that count, every test is UNDETERMINED.
4. An answer counts only if the served ID is the requested one or a dated snapshot of it. Five wrong ones end the calls to that model, at once if they come in a row and otherwise before the next run; the others go on if its seat can still be filled, and the collection stops if it can't.

### §2.3 Settings, the same for all seven

At most 16,384 output tokens, which is also GPT-4o's own maximum. No temperature or other sampling setting is sent, so each vendor's default applies. Search off. Each call is independent. The newest models reason before they answer and the older ones mostly don't. That belongs to the model and isn't matched. Reasoning counts against the same limit; the longest archived answer of a newest model used 6,157 tokens. Both Claude models are sent through the batch service and the others live, so the way of sending is the same within each vendor and doesn't change with the generation.

### §2.4 Rounds

Each question is asked twelve times of each model: four rounds of three runs, in order. Within a run all models are asked in parallel, and the questions come in one random order (seed 680001). Claude gets one batch a model and run. Every request is sent within 72 hours of the first, and none after 2027-01-07, 05:59:59 UTC. A batch sent before the limit may end up to 24 hours later, and its answers count. In six earlier studies, 35 batches took 3 minutes at the median and 5 at most, so about four hours are expected for everything.

---

## §3 Hypotheses and rules

All correlations are rank correlations within category, with ranks centered on the category and pooled. Eight values exist per brand: four older rounds and four newest. A test uses only brands with a value in every round, and needs 25 of them.

- **Across** = the mean of the 16 correlations between an older and a newest round.
- **Again** = the geometric mean of two numbers: the mean correlation between the older rounds (six pairs) and between the newest rounds (six pairs). A negative one counts as 0. If the order didn't change and one generation were simply noisier than the other, "across" would equal this geometric mean and fall below the plain mean.
- **Drop** = again − across.

Every one of these correlations compares three runs of three models with three runs of three models. They differ only in whether the models are the same.

### §3.1 PRIMARY: `H_Model_Change`

**Statement.** With settings, number of models, number of runs and dates held equal, brand order on the Consistency score is worse across a change of models than between two askings of the same models.

**Why the score.** The study asks whether a published number can be carried over. The published number is the score, given only to brands with six mentions, and a brand without a score has no number to carry over. Below six mentions the ratio can take few values, and a primary test on the ratio would partly be about rarely named brands that never get a score (about 15 of 70 in §6). The ratio and kappa cover those brands and are named secondary tests. Kappa answers another question: whether the models name a brand in the same questions. It isn't the number that is published, it also moves with how often a brand is named, and a verdict on it would leave open whether scores can be compared across a change of models. The price of this choice is power: §6 shows that kappa detects a modest change more often.

**Rule**, on the 95% bootstrap interval of the drop (10,000 draws, seed 680010, brands resampled within category):

| Verdict | Condition |
|---|---|
| SMALL CHANGE | the interval lies above 0 and its upper end is below 0.10 |
| CONFIRMED | the interval lies above 0 and its upper end is 0.10 or more |
| FALSIFIED | the interval doesn't lie above 0, its upper end is below 0.10, and "again" is 0.40 or more |
| UNDETERMINED | anything else, an empty seat, fewer than two complete rounds, or fewer than 25 brands |

**Why 0.10.** In simulation, a world in which one brand in four loses its pattern gives a drop of about 0.12 on the score. FALSIFIED has to mean less than that. The bar doesn't come from the archive. **Why SMALL CHANGE.** Such an interval says both that the order moved and that it moved by less than the bar, so without its own word it would confirm and falsify the hypothesis at once. **Why 0.40.** If the same models hardly agree with themselves, no drop can appear, and its absence says nothing.

### §3.2 SECONDARY

| Hypothesis | Statistic | Confirmed | Falsified | Else |
|---|---|---|---|---|
| `H_Carry`: the score's order carries over to the newest models | across, score | 0.50 or more | below 0.30 | MARGINAL |
| `H_Model_Change_Item`: §3.1 on question-by-question agreement (Fleiss' kappa, §5.1) | drop, kappa | as §3.1 | as §3.1, with 0.15 for 0.10 | as §3.1 |
| `H_Model_Change_Ratio`: §3.1 on the ratio, which more brands have | drop, ratio | as §3.1 | as §3.1 | as §3.1 |
| `H_Inclusion_Carry`: the inclusion rate's order carries over | across, inclusion | 0.70 or more | below 0.50 | MARGINAL |

The bars of 0.50 and 0.30 are those of the registered tests this study re-examines. They read the point estimate, as those tests did. In simulation two askings of the same models agree at about 0.66 on the score, so 1 is out of reach, and `H_Carry` is always printed beside "again". No correction for multiple tests. Every test is reported.

**The bar for kappa.** 0.15 follows the same rule as 0.10: a world in which one brand in four loses its pattern gives a drop of about 0.17 on kappa. A bar of 0.20 taken from the score would have called that world unchanged.

**How the two are read together.** The score compares how often the models name a brand, and kappa asks whether they name it in answer to the same questions. A drop on the score without one on kappa means the models traded places while the agreement within questions held. A drop on kappa without one on the score means the counts carried over and the questions behind them didn't.

### §3.3 Descriptives, no verdict

1. **Settings.** The three older models answered these questions on December 3 with the old settings (v0.48, one run). How well does that order, on the ratio, agree with single runs now, beside single runs now with each other? This shows what settings and 20 or more days do without any change of model.
2. **The other older set**, with GPT-4o mini in OpenAI's seat.
3. **Questions only.** The newest models' names dealt out again at random within each question and run (2,000 draws, seed 680020): what "across" would be if only the questions, and how often each brand is named in them, carried the order.
4. **One set of brands.** The drop on score, ratio, kappa and Gwet's AC1, on the brands that have all of them in every round. On one set the score and the ratio give the same number, because one is the other turned round; any difference between their tests comes from the brands the score leaves out.
5. **How each follows the inclusion rate**: its rank correlation with it, by round, on that set. AC1 is there because kappa falls when a brand is named rarely or nearly always. AC1 has the opposite habit, so neither is free of how often a brand is named.
6. **Points.** The mean absolute change of a brand's score across models and again, the difference with its interval, and the mean signed change.
7. **Brands left at each step**, by category: listed, named in every round, six mentions in every round, scored in every round, in the common set.
8. **Questions as well as brands.** The interval of the drop when the six questions of a category are drawn again too (2,000 draws, the same questions for every round). It says how far the result might reach beyond these 30 questions. It isn't used for a verdict, and in simulation it is about one and a half times as wide.
9. **Names per answer**, by model and round. If one newest model simply names more brands, the score can lose its order without any change in which brands that model prefers.
10. **A floor of nine mentions**, which is one answer in six, as the published floor was for six models and one run (6 of 36). Six in 54 is one in nine.
11. Leaving out each category; leaving out one question of every category (six times); without the six tied brands (§8); on the published coding.
12. Answers that name no listed brand, refusals among them, by model.
13. Answers cut at the limit, by model, and the score and kappa without them. An answer whose limit was used up by reasoning is empty and counts as missing.

---

## §4 Coding

Rules only. No model and no person codes an answer. **No person will read or check a sample of the answers, and this is a limit of the study:** wrong and missed names are known only as far as v1.36's rules find them. The published coder of the fourth and fifth waves decides which registry brands an answer names, with typographic apostrophes read as straight ones. Two kinds of misses that v1.36 found are then added: the registry name in other typography, and a form that points to that brand alone ("Mercedes", "NYX"). v1.36's rules and its list of forms are copied unchanged from its tag. Ambiguous forms ("MAC") aren't added.

**Check done before the lock.** On the fifth wave's archived answers this code gives the published codes (12,096 of 12,096) and v1.36's corrected rates (112 of 112 brands): `coder_parity_v0_68.json`.

**Accents and apostrophes.** The published coder misses a name written with an accent that the registry lacks, such as "Bacardí". This coder removes accents and reads every kind of apostrophe, and a test does so for each registry name. Trademark signs are taken out first, because "CeraVe™" would otherwise be missed; the codes of the fifth wave and of December 3 don't change with that. The archived answers used here (December 3, and those behind §6) were coded again with it, so old and new answers go through one matcher. Only the check "on the published coding" (§3.3) uses the published matcher, on both sides.

## §5 Measures

### §5.1 Score and ratio

For one run, k is the number of a category's six questions in which a model names the brand and p is the brand's mean share over the three models. Ratio = [Σ(k − 6p)² ÷ (6p(1 − p))] ÷ 2, averaged over the runs where it exists, two at least. Score = 100 × (1 − ratio ÷ 9), for brands named at least six times in the round, and 100 for a brand named in every answer. This is the released rule for three models and three runs.

**Item-level agreement.** For one run, take a brand's 3 × 6 table of answers (model by question, 1 if named). n is the number of models that name it in a question and p its share of the 18 answers. Fleiss' kappa = 1 − Σ n(3 − n) ÷ [6 × 3 × 2 × p(1 − p)], averaged over the runs where it exists, two at least; a brand named in none or all of a run's answers has none in that run. AC1 = (Pa − Pe) ÷ (1 − Pe), with Pa = the mean over questions of [n(n − 1) + (3 − n)(2 − n)] ÷ 6 and Pe = 2p(1 − p). Two models that name a brand equally often in answer to different questions score 100 on Consistency and below 0 on kappa.

### §5.2 Missing answers

A question that one of the three models leaves unanswered in a run is dropped from that run for all three. A run that loses two questions in a category isn't used for that category. An empty answer is sent again once, and a failed request up to three times, each time the script is started. Every attempt is logged.

A refusal, or an answer that names no listed brand, is an answer: it counts as naming none of them, because that is what a buyer would get. In the archive none of 390 such answers was a refusal and three named no listed brand. The number is printed by model.

### §5.3 Scoring

`score_v0_68.py` runs once and refuses to overwrite its output.

---

## §6 What the rule can detect

Answers were drawn from naming probabilities estimated on the archive and put through the locked statistics and rule (`power_v0_68.py`; 400 worlds per row, 500 bootstrap draws). The probabilities are made a little sharper first (their log-odds × 1.3), because drawn as they stand they make single runs of the newest models agree with each other at 0.28 on the ratio, against 0.47 and 0.42 in the recorded fourth and fifth waves; sharpened, they agree at 0.43.

| Made-up world | Across | Again | Drop | Confirmed | Undetermined | Falsified | Kappa: drop | Confirmed | Undetermined | Falsified |
|---|---|---|---|---|---|---|---|---|---|---|
| Nothing changes: the new models name brands as the old ones do | 0.66 | 0.67 | 0.00 | 1% | 13% | 86% | 0.00 | 0% | 0% | 100% |
| Nine brands in ten keep their pattern | 0.62 | 0.67 | 0.04 | 7% | 47% | 46% | 0.06 | 20% | 28% | 52% |
| Three brands in four keep it | 0.54 | 0.66 | 0.12 | 34% | 56% | 10% | 0.17 | 80% | 13% | 6% |
| Half of the brands keep it | 0.40 | 0.67 | 0.27 | 84% | 16% | 0% | 0.35 | 100% | 0% | 0% |
| The change seen in the archive is all due to the models | 0.22 | 0.63 | 0.41 | 100% | 0% | 0% | 0.44 | 100% | 0% | 0% |
| Same questions and naming rates, model names dealt again | 0.27 | 0.57 | 0.30 | 98% | 2% | 0% | 0.00 | 0% | 0% | 100% |
| No brand keeps its pattern | 0.00 | 0.64 | 0.65 | 100% | 0% | 0% | 0.71 | 100% | 0% | 0% |
| Same pattern; older answers nearly fixed, newest noisy | 0.40 | 0.45 | 0.05 | 8% | 84% | 8% | 0.04 | 5% | 79% | 16% |

The left part is the score, on 50 to 56 brands in the worlds that keep most of the pattern; kappa has 65 to 70. SMALL CHANGE came out in 1% of worlds or fewer, and isn't shown. On the ratio, the world without change is falsified in 97% and the archive-based world confirmed in 100%. **The design can tell no change from a large one. It can't settle a modest one:** when one brand in four loses its pattern, the primary test is undetermined in 56% of worlds and confirms in 34%. When two in five lose it (a drop of about 0.20), it confirms in about 70% (independent review, 200 worlds). Six rounds would raise those figures to about 47% and 83% at an expected cost of $67; eight rounds, at $89, to 58% and 89%. The report must say so.

The last row is the reason for the geometric mean and for the condition on "again": the brands' pattern doesn't change there, and only the noise does. With the plain mean, a similar world was called CONFIRMED in about three cases in four (independent review, simulation of its own).

The archive-based world gives the models all the change the archive shows in naming, whatever caused it. The real drop could be smaller.

---

## §7 What each outcome would mean

| Result | What may be said | What it does to the Consistency paper |
|---|---|---|
| CONFIRMED | "With settings, runs and dates matched, changing the models reordered brands on Consistency beyond what asking again does", with the drop and its interval | The advice to reset the baseline when models change stands, now on a matched test |
| SMALL CHANGE | "Changing the models moved brand order on Consistency by less than 0.10 beyond what asking again does", with the interval | The paper says that the change is real and small. The advice to reset the baseline is dropped for the order of brands |
| FALSIFIED | "With settings matched, a change of models lowered the agreement in brand order by less than 0.10 beyond what asking again does, for brands with six mentions" | The paper must drop its warning about the score for a change of models like this one. It can't say that the settings caused the earlier drop, which was on the ratio, unless the ratio's test is falsified too |
| UNDETERMINED | The interval, and no claim either way | The confound stays a stated limit |

**The claim covers these six models and 30 questions, and brands named at least six times in every round.** A result on the ratio or on kappa alone is reported as a result on those measures, never as one on the score. If CONFIRMED comes with a clear difference in names per answer, the text says that the newer models' longer or shorter lists may be part of it.

**What no outcome shows.** Which feature of the newest models matters (size, training date, reasoning). That another set of three models would behave the same. That Consistency matters to buyers. No verdict of an earlier study changes.

**A low "again".** If the same models agree with themselves below 0.40 on the score, the report says first that a single round is too noisy to order brands, whatever the primary verdict, and FALSIFIED isn't available.

---

## §8 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands — Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment) — characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B), and two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (v0.46 DEVIATIONS Entry 0). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for five registry brands used here (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; v0.62 DEVIATIONS Entry 0, Part F); the primary result is also reported without them and Denon. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

(Wording of the v0.64 §9 declaration as locked. Left out: its list of source records, its sentences on Part 2 and on the lock. Changed: the end of the agency sentence.)

**The model vendors, and what the text above leaves out.** Samsung is an investor in Anthropic, which makes Claude Opus 4.5 and Claude Fable 5.2 (Anthropic's announcement of May 28, 2026; the amount isn't public). Alphabet, the owner of Google, is one of Samsung Electronics' five largest customers. Samsung SDS, an associate company, resells Claude and ChatGPT Enterprise. No vendor is compared with another. More car brands have a supply tie than the text above says, and Samsung SDI is an associate company (19.4%), where the text says subsidiary. `DEVIATIONS.md`, Entry 3, lists them with their sources.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A FALSIFIED result would suit that business, since scores would then be comparable across models. A CONFIRMED result would suit it in another way, since clients would need a new baseline after each change of models, and it would support a paper by the author.

**Use before publication.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public. The table of brands marks the six with a declared tie.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the study and wrote this text, the scripts and the tests. Claude Opus 4.5 and Claude Fable 5.2, from the same vendor, are measured models. No person checked the code. Two other sessions of the same model (Claude Opus 5.6), which had not written the study, reviewed it before the lock and proposed changes to the primary rule, the models, the rounds and the secondary tests (`DEVIATIONS.md`, Entry 1). A third read those changes against the code and corrected some (Entry 2).

---

## §9 Limits

1. One older and one newest model per vendor. The result describes these six. Google's older model is from its small tier.
2. GPT-4o and Claude Opus 4.5 are near the end of their service. Vendors don't say whether a model about to be retired is served exactly as before.
3. "Default settings" aren't the same numbers at every vendor, or for every model of one vendor.
4. The intervals behind the verdicts resample brands. Questions and models are treated as fixed; §3.3 items 8 and 11 show how much the questions matter.
5. The correlations share data, so the drop is estimated with less independent information than its parts suggest. The bootstrap carries this for brands only.
6. Four rounds within three days measure noise from asking again. They say nothing about change over months.
7. The matching finds the names on its list. A brand written in a way nobody listed is missed in both generations.
8. US English, five consumer categories, asked through an API.

## §10 Cost

| Model | Calls | Tokens in | Tokens out: low / expected / high | $ per million, in / out | Low | Expected | High |
|---|---|---|---|---|---|---|---|
| claude-opus-4-5 (batch) | 360 | 29 | 271 / 508 / 1,627 | 2.5 / 12.5 | $1.24 | $2.31 | $7.35 |
| gpt-4o | 360 | 27 | 363 / 681 / 2,162 | 2.5 / 10 | $1.33 | $2.47 | $7.81 |
| gpt-4o-mini | 360 | 27 | 423 / 793 / 2,759 | 0.15 / 0.6 | $0.09 | $0.17 | $0.60 |
| gemini-2.5-flash-lite | 360 | 21 | 965 / 1,810 / 6,356 | 0.1 / 0.4 | $0.14 | $0.26 | $0.92 |
| claude-fable-5-2 (batch) | 360 | 43 | 1,030 / 1,287 / 3,543 | 4 / 20 | $7.48 | $9.33 | $25.57 |
| gpt-6-astra | 360 | 26 | 683 / 854 / 2,168 | 10 / 50 | $12.39 | $15.47 | $39.12 |
| gemini-4-carbon | 360 | 51 | 1,622 / 2,027 / 2,921 | 4 / 20 | $11.75 | $14.67 | $21.10 |
| **Total** | **2,520** | | | | **$34.43** | **$44.69** | **$102.46** |

**Where the tokens come from.** Newest models: the same questions at the fifth wave, 90 answers each. Gemini 4 Carbon wasn't in that wave, so its visible answer is Gemini 4 Argon's and its thinking is Carbon's own from v1.29 (mean 794 tokens, 90th percentile 1,073, 435 answers). Older models: the same questions on December 3, with length multiplied by 1.5 (expected) and by 3 (high), because their limit is lifted. Low is 0.8 of the recorded mean for every model. High takes every call at its 90th percentile plus 10% for repeats, which can't happen on average; it is a bound, and it is above the $90 stop. If spending ran that high the collection would pause and might not finish. In v0.66 the real cost was 1.5 times the high estimate because Carbon's thinking hadn't been measured. It has been now.

**Prices** were read on the vendors' pages on December 22, 2026 and are listed with their addresses in `budget_v0_68.py`. GPT-4o mini's was read again on its own model page (copy of December 18).

**Limits in the script.** Every request reserves its worst case before it is sent. At $65 of recorded spend it pauses and waits for the author's word. No request that could take recorded spend past $90 is ever sent, approved or not. Spend is counted from the usage each vendor reports. A request that a vendor bills but never answers (a timeout, or a repeat made inside a vendor's own library) isn't counted, and the $10 between $90 and $100 is kept for that and for the seven neutral prompts. If the stop comes before a model has 90% of its answers, §2.2 rule 3 applies.

## §11 Order of events

`LOCK_STEPS.md` has the commands: tests and manifest, commit, tag, push, deposit, anchor, model list, served-model check, collection, coding, scoring. After the tag, nothing in `prereg/` or `scripts/` may change, and every script checks that. Later changes are dated entries in `DEVIATIONS.md`, with cause and effect on each verdict. Anything computed beyond this text is labelled post hoc.

**Stopping rule.** None on results. The collection ends when all calls are answered, or at the time limit or the cost limit. Nobody looks at codes or scores before it ends.

**Change log.** r1, 2026-12-22: first full text, with the drafter's own hostile review (`DEVIATIONS.md`, Entry 0, Part B), changed before the lock after an independent review (Entry 1), a second reading (Entry 2) and a check of the declared ties (Entry 3).
