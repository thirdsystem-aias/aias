# AIAS™ Methodology: Pre-Registration v1.39 (the jumps): when the models change, does each brand's jump come back?

**Revision r1, locked on 2026-12-23 (UTC).** It is locked once the tag `v1.39-prereg-r1` is on origin.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Between older and newest AI models each brand's naming rate jumped by its own amount in November and in December. Does the same jump appear when both generations get the same settings in the same days? |
| Type | Registered re-analysis. No model call of its own, $0. It reads archived answers and, later, the answers that v0.68 collects |
| Brands | 97 of the 112 registry brands, in five categories: those that the archive shows named at least once |
| Timing | Locked before v0.68's first answer. The tag, the anchor file and the time of v0.68's first request prove it, and the scorer checks it |
| Run | Once, after v0.68's answers are tagged and coded |

---

## 0. In plain words

When AI models are replaced, some brands are suddenly named far more and others far less. Rhode went from about one answer in twenty to almost half. A tracker has to know what such a jump is.

Our archive has two side-by-side comparisons of older and newest models, in November and in December. Brands jumped by nearly the same amount both times. But the older models had been asked with other settings than the newest: shorter answers, and sometimes a fixed temperature. In principle the settings could have made the jumps. The archive already suggests that they made little of them (section 2), so **we expect both tests to pass**. A pass repeats a known pattern under cleaner conditions. A failure would be the news.

v0.68 is about to ask both generations with the same settings. If the jumps belong to the models, the same brands should jump again by about the same amount. If the settings made them, they should shrink or vanish. We also test something practical: does a brand's own jump from an earlier comparison carry its old number over to the new models better than the average jump does?

This study is about how often brands are named. It says nothing about converting the Consistency score, which is the subject of v0.68 itself.

## 1. Timing

**This text was locked before v0.68's first answer.** v0.68 was tagged on December 23, 2026 and had sent no request when this was written.

- The anchor file is written only after this study's tag is on origin, and it carries the time.
- v0.68's raw file records when each request was sent. The scorer compares the first one with the anchor.
- If the first request came earlier than the anchor, the results are described and get no verdict.
- Both times come from the clock of the computer that runs the studies. The outside record is the date of the deposit at OSF. The one-word check of whether each model answers (v0.68 §2.2) names no brand and isn't in the raw file, so it doesn't count as a first request.

## 2. What is known

**The archive was seen in full, and it is why these tests were written.** The drafter coded and compared both archived comparisons before writing the rules. On the 97 brands (`prereg/archive_v1_39.json`):

| Between November and December, same three older and three newest models | Value |
|---|---|
| Correlation of the brands' jumps | 0.86 |
| The same without makeup, the category with the largest jumps | 0.81 |
| Average miss in December's newest rate, if every brand of a category gets November's mean jump | 9.5 points |
| How much smaller the miss is if each brand gets its own November jump | 38% |
| The same for a straight-line formula learned in November | 0% |
| The same for the best possible straight line, fitted on December itself | 5% |

So the jumps repeat when the comparison is repeated as it was. That is no longer open, and it isn't tested here.

**What else was already knowable, and what it means for this test** (found by the independent review, `DEVIATIONS.md`, Entry 1):

| Fact in the archive | Value |
|---|---|
| Older answers behind the jumps that ended by themselves, so the old limit on length changed nothing | 169 of 180 |
| Older answers cut by the limit, all from Gemini 2.5 Flash-Lite: headphones 7, premium spirits 4 | 11 of 180 |
| Categories where the older models had a fixed temperature | premium spirits only |
| Gemini 4 Carbon, the model that replaces Argon in v0.68, on 24 of the same 30 questions (v0.46, November 28, three runs, the newest models' settings) | already asked |
| November's jumps with December's, once Carbon takes Argon's place in December (83 brands, no headphones): correlation, size, gain | 0.84, 0.73, 37% |
| Verdicts that the rules of section 5 would give on that line | CONFIRMED and CONFIRMED |

So in skincare, makeup and cars the settings barely differed in effect, and Google's change of model is mostly known too. **The expected result is CONFIRMED on both tests.** What stays open is small: whether the older models answer in the same way with a higher limit, without a fixed temperature in spirits, and three weeks later. No answer of v0.68 exists.

**A simpler number does better.** In December, taking November's newest rate as it stood missed by 2.9 points on average. The older rate plus the brand's own jump missed by 5.9. Whoever has a side-by-side comparison already has the new number and should use it. The second test only asks if a brand's own jump beats the average jump.

**A test that was dropped.** The first draft asked if a formula could replace a side-by-side comparison, with a bar of 20%. The last row shows that even the best line reaches 5% on these brands. The test couldn't pass, so it is a description now. `H_Own_Jump_Helps` takes its place.

**Outside work.** Cacioli (arXiv:2604.27405) counts single test items that change between model versions and finds movement in both directions under a small average gain. It doesn't link scales. School testing solves the same problem with a bridge: both versions of a test are given at the same time, as NAEP did in 2004. A short search found no bridge study for brands in AI answers.

## 3. Data

| Comparison | Older models | Newest models | Answers a brand, older and newest |
|---|---|---|---|
| Archive, November 2026 | third wave: Claude Opus 4.5, GPT-4o, Gemini 2.5 Flash-Lite | fourth wave: Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon | 18 and 54 |
| Archive, December 3, 2026 | overlap round of v0.48, the same three | fifth wave, the same three | 18 and 54 |
| v0.68, the fresh test | the same three | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon | 216 and 216 |

The same 30 questions every time, six a category, search off. v0.68's counts come from its locked plan: 6 questions × 12 runs × 3 models. Its newest models are the ones it calls newest. Google's newest model has changed since the archive, from Argon to Carbon, and one check deals with that (section 5.2). Section 2 has what is known of Carbon.

**Brands.** A brand is in the test if one of these six models named it at least once in the archive. That is 98, and Mercury is taken out: its one mention is about the Mercury astronauts (section 8). The rule was applied before any answer of v0.68. The 15 other brands have no jump to come back.

**If GPT-4o loses its seat in v0.68** (under 90% of its 360 answers), GPT-4o mini takes it, and also takes it in the archive, where it answered both times.

**What this study doesn't take from v0.68.** v0.68 leaves out rounds that are too incomplete and can still give a verdict on two of its four. This study reads all twelve runs and needs 90% of the 360 answers of every seat, so if v0.68 stops early this study is UNDETERMINED. v0.68's own verdicts play no part here: an UNDETERMINED there, or a "too noisy", changes nothing in this rule, and the report says it next to the result.

## 4. Measures

**Naming rate.** The share of answers that name the brand, for each model; then the mean of the three models of a generation.

**Jump.** The newest models' rate minus the older models' rate. The archive's jump is the mean of November's and December's.

**Where v0.68's rates come from.** File `osf/v68/data/v68_coded.csv` on branch `v0.68` at origin; columns `substrate`, `brand`, `model`, `call_id` and `mentioned`. `mentioned` is what v0.68's locked coder found, over all coded answers. **Nothing is recoded.** As a check, the scorer runs that coder again on the raw answers tagged `v0.68-acquisition-locked` and stops if one code differs. The four archived rounds were coded with the same coder, so old and new answers go through one set of names.

## 5. Tests

### 5.1 PRIMARY: `H_Jump_Travels`

**Statement.** With settings and dates matched, brands jump between the older and the newest models as they did in the archive.

**Statistic.** The correlation of the archive's jumps with v0.68's jumps over the 97 brands, each centered on its category.

| Verdict | Condition |
|---|---|
| CONFIRMED | 0.50 or more, and every check of 5.2 is met |
| FALSIFIED | below 0.30, and the upper end of the 95% interval below 0.50 |
| UNDETERMINED | anything else, an empty seat, or fewer than 60 brands |

The interval comes from 10,000 draws of brands within category (seed 296201) and is always quoted with the estimate.

### 5.2 Checks that a CONFIRMED has to survive

| Check | Needed | What it stops |
|---|---|---|
| Each category left out in turn | 0.30 | Makeup alone carrying the result |
| Each vendor left out in turn | 0.30 | One vendor's models alone carrying it. Google's newest model has also changed |
| The jumps after a cubic curve in the older rate is taken out, one curve a category, on both sides | 0.50 | A change of scale. If the newest models only made strong brands stronger, or weaker, jumps would agree without belonging to any brand |
| Size: how many points a brand jumps in v0.68 for each point of its archived jump | 0.50 | Jumps that come back in the right order but mostly shrunk, because the settings had made most of them |

The first draft had none of these. They were added before the lock, after made-up worlds showed what the correlation alone lets through (section 6).

### 5.3 SECONDARY: `H_Own_Jump_Helps`

**Statement.** A brand's own archived jump carries its older rate over to the newest models better than the category's mean jump does.

**Statistic.** In v0.68, the newest rate is guessed twice from the older rate: with the category's mean archived jump added, and with the brand's own. The gain is how much smaller the average miss is with the second.

| Verdict | Condition |
|---|---|
| CONFIRMED | gain of 20% or more, and its 95% interval above 0 (10,000 draws of brands within category, seed 296202) |
| FALSIFIED | gain below 10%, and the upper end of the 95% interval below 20% |
| UNDETERMINED | anything else, an empty seat, or fewer than 60 brands |

No correction for two tests. Both are reported.

### 5.4 Printed without a verdict

The gain of a straight line learned on the archive, and of the best line for v0.68 itself; each category; each vendor's seat; ranks in place of rates; the results without brands with a declared tie, without brands under 5% or over 95% in both generations of the archive, and without the ten largest archived jumps; how many of those ten go the same way again; the published coder's column; the mean and the spread of the jumps on both sides; the average miss if the archive's newest rate is used as it is; how far the older and the newest models' rates each moved since the archive, by seat, which shows on which side a jump was lost; the table of the 97 brands.

A category leaves both tests if one of the six models has under 90% of its 72 answers there. A seat is empty if its model has under 90% of its 360 answers.

## 6. What the rules can detect

400 made-up worlds a row, scored with the locked code (`scripts/power_v1_39.py`, `prereg/power_v1_39.json`). The first ten rows keep the archive and make up v0.68's answers. The last eight make up everything.

| Made-up world | Correlation | Primary: CONFIRMED | UNDETERMINED | FALSIFIED | CONFIRMED on the correlation alone | Gain | Second test: CONFIRMED | FALSIFIED |
|---|---|---|---|---|---|---|---|---|
| Every archived jump comes back | 0.90 | 100% | 0% | 0% | 100% | 53% | 100% | 0% |
| Three quarters of each jump come back | 0.85 | 100% | 0% | 0% | 100% | 38% | 99% | 0% |
| Half of each jump comes back; the settings made the rest | 0.74 | 58% | 42% | 0% | 100% | 6% | 5% | 26% |
| A quarter comes back | 0.50 | 0% | 100% | 0% | 50% | -48% | 0% | 100% |
| The settings made all of it | 0.00 | 0% | 0% | 100% | 0% | -84% | 0% | 100% |
| Brands jump as much as before, but other brands | 0.07 | 0% | 3% | 97% | 0% | -27% | 0% | 100% |
| Only the jumps in makeup come back | 0.60 | 2% | 98% | 0% | 97% | -12% | 0% | 86% |
| Only Google's jumps come back | 0.58 | 0% | 100% | 0% | 90% | -15% | 0% | 97% |
| Only OpenAI's jumps come back | 0.66 | 0% | 100% | 0% | 100% | -6% | 0% | 90% |
| Only Anthropic's jumps come back | 0.26 | 0% | 34% | 66% | 0% | -59% | 0% | 100% |
| No jump of any brand's own; one shift for all | 0.05 | 0% | 2% | 98% | 0% | -55% | 0% | 100% |
| No jump of any brand's own; the scale is stretched | 0.57 | 2% | 98% | 0% | 84% | 2% | 3% | 49% |
| No jump of any brand's own; the scale is squeezed | 0.53 | 1% | 99% | 0% | 67% | -4% | 1% | 74% |
| No jump of any brand's own; each category's scale changes in its own way | 0.54 | 4% | 90% | 6% | 62% | -3% | 9% | 60% |
| The same, and the scale is stretched too | 0.66 | 19% | 80% | 1% | 89% | 14% | 40% | 24% |
| No jump of any brand's own; the scale is stretched very much | 0.77 | 32% | 68% | 0% | 100% | 32% | 93% | 0% |
| Small jumps of the brands' own | 0.53 | 30% | 69% | 1% | 69% | -4% | 0% | 71% |
| Large jumps of the brands' own | 0.87 | 100% | 0% | 0% | 100% | 48% | 100% | 0% |

**How to read it.**

- If the archive's jumps come back, whole or for three quarters, both tests say so almost every time.
- Where only one category or one vendor brings its jumps back, the primary test says CONFIRMED in 2% of worlds or fewer. The correlation alone would have said it in up to 100%.
- Where no brand has a jump of its own, one change of scale for all gives a false CONFIRMED in 2% or fewer, and a change that differs by category in 4%. **Strong changes of scale still pass too often:** 19% and 32% in the two rows built for that. In the archive the correlation after the curves are taken out is 0.80, far from the bar.
- The second test can pass without any jump of a brand's own (93% in the row with the strongest stretch). It says that a brand's own past jump predicts better than an average. Alone, it doesn't say why.
- If half of each jump comes back, the primary test is close to a coin toss, which is where a bar of 0.50 on size puts it. The second test then mostly ends UNDETERMINED: a brand's old jump is too large to be used.
- Small jumps of the brands' own are found about one time in three. The test is made for large ones.

The random moves in these worlds are the drafter's guesses.

## 7. What each result means

| `H_Jump_Travels` | `H_Own_Jump_Helps` | For a tracker |
|---|---|---|
| CONFIRMED | CONFIRMED | As expected, these brands moved again in the same way with equal settings. Don't compare a naming rate from before a change of models with one from after it. If both sets were asked side by side, use the new set's own number. An older number of a brand that was in that comparison can be moved across with the brand's own jump, always with the average miss printed beside it. A brand that wasn't in it can't be converted |
| CONFIRMED | anything else | The same brands move, and an old jump isn't shown to work as a correction. Don't convert. Ask both sets side by side at every change and start the line again |
| FALSIFIED | FALSIFIED or UNDETERMINED | The archive's jumps didn't come back. Don't convert old numbers, and don't describe the archive's jumps as belonging to the models |
| UNDETERMINED | any | No claim. Don't compare across a change of models, and don't convert, as today |

A combination that isn't in the table is reported as it is. A FALSIFIED can't tell the settings from other things that changed after December 3. Since the old limits touched few answers, the settings would be an unlikely cause outside headphones and spirits. The figures by seat and by generation show which models moved.

A CONFIRMED is always reported with the words "as the archive led us to expect". It is never called a discovery or a forecast that came true.

**What no result shows.** Why a brand jumped. How the next change of models will move any brand: the archive and v0.68 hold the same change, with two of the three newest models the same. What other models or other questions would do. That a jump matters to buyers. No verdict of an earlier study changes.

## 8. The names behind the join

No sales, search or survey figure is used. Two joins matter.

**Models.** `prereg/models_v1_39.csv` gives, for each model and date, the name asked for and the name that answered. All 14 rows agree. Gemini 2.5 Flash isn't used: in December another model answered in its place.

**Brands.** All rounds go through one coder, so a spelling can't count on one side only. `prereg/names_v1_39.csv` lists the accepted spellings, and `prereg/lines_v1_39.csv` gives one counted line for each brand, date and generation (340 lines). The AI model that wrote the kit read all of them. No person has.

| Found | Handling |
|---|---|
| Mercury: the only line is about the Mercury astronauts | Out of the test |
| Models that name a product ("Ford Mustang", "Dior Prestige", "Monkey 47") count for the brand | Kept, as in every wave |
| Clase Azul is often named as a brand to avoid | Kept, because the measure is naming |
| Every other line names the brand it was counted for | |
| The independent review read or searched every counted line of 41 brands whose names are also words, people or owners. Two of December's answers count Ford only for Henry Ford, and one of November's counts Bacardi only as another brand's owner | Kept. That is at most two of the 54 answers behind a brand's rate on one date, and v0.68's coder does the same |

The scorer stops if one of the 112 registry brands is missing, renamed, or has fewer coded answers than its category, or if v0.68's codes hold a brand that isn't in the table.

## 9. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-uses answers against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands — Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment) — characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B), and two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (v0.46 DEVIATIONS Entry 0). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for five registry brands used here (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; v0.62 DEVIATIONS Entry 0, Part F); both results are also reported without them, Denon and the other brands with a tie named below. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

(Wording of v0.68 §8 as locked. Changed: "re-asks questions" to "re-uses answers" at the start, and the end of the agency sentence.)

**Added by a later check** (v0.68 DEVIATIONS Entry 3, December 23, 2026). Samsung is an investor in Anthropic, which makes Claude Opus 4.5, Claude Fable 5.2 and the Claude model that wrote this study. Alphabet, the owner of Google, is one of Samsung Electronics' five largest customers. Samsung SDS, an associate company, resells Claude and ChatGPT Enterprise. Samsung SDI is an associate company (19.4%), where the text above says subsidiary. At least 13 of the 24 car brands have or had a supply tie, and eight skincare and makeup brands belong to L'Oréal or are made by it under license, with which Hotel Shilla, a Samsung affiliate, had a joint company until January 2025. Cheil Worldwide, a Samsung affiliate, sells AI-visibility services. The results are also reported without the 25 brands named in that entry or in v0.68 §8. These searches weren't exhaustive.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. If every change of models needs a new side-by-side round, it could sell more of them. If one correction carries over, its older numbers keep their value. So he has an interest in either result.

**Use before publication.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before its result is public.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the study and wrote this text, the scripts and the tests. Claude Opus 4.5 and Claude Fable 5.2, from the same vendor, are measured models. No person checked the code or the name tables.

## 10. Limits

1. Three older and three newest models, and 30 questions. The questions are the same in the archive and in v0.68, so the result says nothing about others.
2. The archive's older rates rest on 36 answers a brand. Noise there lowers the correlation and the size a little.
3. v0.68 changes the settings of the older models and comes three weeks later. Both can weaken a jump.
4. Brands of one owner or kind may move together. The intervals treat brands as independent.
5. A few large movers weigh most in a correlation. The result without the ten largest is printed.
6. A jump near 0% or 100% has little room.
7. The rules were written with the archive in view, and the archive makes a pass likely. v0.68 is a fresh sample of answers from a pattern that is largely known.

## 11. Order of events

Tests and manifest; commit; tag; push; deposit at OSF `ec6wh`, folder `methodology/v1_39`; anchor file. Then v0.68 collects, tags and codes its answers by its own plan. Then `scripts/score_v1_39.py --run`, once. After the tag nothing in `prereg/` or `scripts/` may change, and the scorer checks that, the files of v0.68 included. Later changes are dated entries in `DEVIATIONS.md`. Anything computed beyond this text is labelled post hoc.

If v0.68 is not run, or ends without a tag on its answers, this study is NOT RUN, and that is recorded.
