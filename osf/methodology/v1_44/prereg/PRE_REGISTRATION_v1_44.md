# AIAS™ Methodology: Pre-Registration v1.44 (the bridge on other questions): when AI models change, does a brand jump the same way whatever is asked?

**Revision r1, DRAFT of 2026-12-23.** It becomes locked once the tag `v1.44-prereg-r1` is on origin. No model has been asked anything for this study.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Between older and newest AI models each brand's naming rate jumps by its own amount. Is that jump the same with other questions than the six in use? |
| Design | 24 other questions a category. Older and newest models on the same day in skincare, makeup and premium spirits; older models alone in hotels and car insurance. The six in use are asked again on that day. 1,596 calls, search off |
| Models | Older: Claude Opus 4.5, GPT-4o (stand-in GPT-4o mini), Gemini 2.5 Flash-Lite. Newest: Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |
| Compared with | The same brands' jumps on the six questions in use, measured on December 23, 2026 (v0.68). The six asked again on the day show if time has moved them |
| Cost | $12.71 low, $16.26 expected, $23.46 high. The script pauses at $20 and never passes $24 |
| Must run by | Last request January 10, 2027, 23:59 US Central. OpenAI ends GPT-4o on January 14 |
| Lock | Tag `v1.44-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `methodology/v1_44`, before the first call |

---

## 0. In plain words

AI companies replace their models, and overnight some brands are named far more and others far less. To tell that apart from a real change, a tracker needs a bridge: the old and the new model answer the same questions on the same day, and each brand's jump is written down.

All our bridges used the same six questions. We don't know if a brand that jumped 20 points there would have jumped with other questions. If it does, one bridge serves every question. If it doesn't, a bridge is only good for the questions it was built on.

The archive gives a warning. Split the six in two halves of three, and the jumps from one half agree only moderately with those from the other (0.55). So part of a jump may belong to the question.

This study asks 24 other questions. After January 14, 2027 it can't be done for this change of models, because GPT-4o ends. The next chance is the next change.

---

## 1. Context

**What is known.** In v1.39 the jumps came back when the same six questions were asked again (0.91, 0.85 to 0.95). That says nothing about other questions.

**What v0.68's answers already say** (`prereg/archive_look_v1_44.json`; exploratory, seen by the drafter before the rules were written; three categories, 68 brands named at least once).

| On the six questions in use | Value |
|---|---|
| Jumps from three of the six against the other three, median of the ten ways to split them | 0.55 (0.18 to 0.61) |
| Reliability of a jump measured with 6 questions: how alike two sets of six would order the jumps | 0.64 |
| The same with 12, and with 24 questions of that kind (calculated) | 0.78, 0.88 |
| With 6 questions, by category: skincare, makeup, premium spirits | 0.73, 0.68, 0.48 |
| With 6 questions, by vendor: Anthropic, OpenAI, Google | 0.38, 0.75, 0.59 |
| Reliability of the naming rate itself with 6 questions, older and newest models | 0.89, 0.81 |

**So a jump is measured less well than a rate.** Two numbers go into it, and each has its own error.

**What to expect.** If the 24 questions behave like the six, `H_Same_Jump` and `H_Bridge_24` are both likely to be CONFIRMED (90% and 96% of made-up worlds, section 6). It isn't known that they do: the six ask for the best and the popular, and in premium spirits an archived set of situation questions put the brands in a clearly different order (0.49, v0.75 §1). No record was found of the older models being asked other questions than the six in these categories.

**Published work.** The searches made for v1.39 and v0.75 on December 23, 2026 found no study that measures the change of brands between two generations of models with different sets of questions. They were short, and no new search was made for this text.

---

## 2. Design

### 2.1 Questions

24 of the 36 grid questions of v0.75 in each category, word for word (`prereg/probes_v1_44.jsonl`, all printed in `questions_v1_44.md`). Example:

> I live in the US and don't know much about skincare. I need to choose this week. I want to keep the cost low, and what matters most to me is quality. Which skincare brands would you recommend? Name several.

**The cut.** v0.75 has nine questions for each of four needs. For each need, one of the other four parts (occasion, budget, buyer, wording) loses one of its three levels, and with it three questions. Each part loses a level once a category. Chance decides which (seed 1440001). Nobody picked a question, and in every category each need keeps six.

**Why v0.75's.** They were drawn by chance from a fixed grid, they're public, and v0.75 will say how much brands' rates move between them.

### 2.2 Who is asked what

| | Skincare, makeup, premium spirits | Hotels, car insurance |
|---|---|---|
| Three older models, and GPT-4o mini as stand-in | 24 questions, 3 times; the six in use, 3 times | 24 questions, once |
| Three newest models | 24 questions, once; the six in use, 2 times | not asked |

**Why three categories carry the tests.** Only there do we have jumps on the six questions, from v0.68. Headphones and cars are in v0.68 too, and v0.75 has no questions for them, because of the author's ties.

**Why the older models also answer about hotels and car insurance.** Those answers can't be had after January 14. They cost about 35 cents. They carry no test. Once v0.75 is scored, they show jumps in two service industries.

**Why the six again on the same day.** December's six and January's 24 differ in two things: the questions and the date. Without this, a low result could be either. The main comparison keeps December's six, which have twelve repeats on each side; January's are too few to take their place.

**Why one repeat of the 24 for the newest.** It pays for the six. Most of the noise is in the questions: in made-up worlds like the archive, the primary test is CONFIRMED about as often as with two.

**Why hotels and car insurance once.** With three repeats, a run in which every answer is as long as v0.68's 90th percentile would pass the $24 stop ($24.46), and with two it wouldn't leave room for the last requests. No test uses these answers, and a second repeat adds little.

### 2.3 Same day, or v0.75's answers?

The newest models are answering the 24 questions for v0.75. Using those answers, and leaving out the six, would save about $13 of the $16.26.

| | Same day (chosen) | v0.75's answers as the newest side |
|---|---|---|
| Expected cost | $16.26 | about $3 |
| Time between the two sides | Under 24 hours | One to two weeks |
| If a vendor changes a model in between | Both sides are asked under the same conditions, and the served ID is checked | It would look like a jump. On December 15 Google began to answer requests for one of its models with another, so this does happen |
| Depends on another study | No | On v0.75 being complete and scored |
| Made-up worlds without any jump, with brands drifting between the dates | Nothing to correct | The reliability of the jumps rises from 0 to about 0.16 by itself, since drift looks like a jump. No false CONFIRMED came of it |
| Fits a bridge as a tracker would print it | Yes: old and new on the same day | No |

The cheaper route might well have given the same answer. It would have left every result open to one objection. We take the same day, and look at the cheaper route afterwards (section 4.4): that tells future bridges whether they can save the money.

**v0.75 stays closed.** Its answers weren't opened, counted or listed for this text, and no test here uses them.

### 2.4 Settings

As in v0.68: at most 16,384 output tokens, the vendors' defaults, no system prompt, no search, independent calls, one random order of questions (seed 1440002). Claude goes through the batch service in both generations, the others live. The calls go out in five blocks: everybody once; the older models again; hotels and car insurance; the newest models' second repeat of the six; the older models' third repeat. Within a block the models are asked in parallel. After the third block every test can be scored, so a stop for money cuts repeats only, as long as answers don't run more than about a fifth above the high case of section 10. Far longer ones could cut the second block, and the study would then end UNDETERMINED. Every request is sent within 24 hours of the first, from December 28, 2026 on, and none after 2027-01-11, 05:59:59 UTC. A batch sent at the last moment may end up to 24 hours later, two days before GPT-4o ends.

### 2.5 When the older models go

Read on the vendors' live pages on 2026-12-24, 03:05 UTC (December 23 in the US), and Google's again at 03:40 UTC.

| Model | What the page says | Page |
|---|---|---|
| GPT-4o, and its snapshots 2024-08-06 and 2024-11-20 | Deprecated, notice of October 14, 2026; shutdown date **January 14, 2027** | developers.openai.com/api/docs/deprecations |
| GPT-4o mini | The same date | the same |
| Claude Opus 4.5 | Deprecated November 23, 2026; tentative retirement **January 22, 2027** | platform.claude.com/docs/en/about-claude/model-deprecations |
| Gemini 2.5 Flash-Lite | "not deprecated and remains available through the API until further notice"; **no date announced**; access needs earlier use of a Gemini 2.5 model, which the program's logs show | aistudio.google.com/docs/deprecations |

**If a model isn't served.** The rules of v0.68 hold: a free model list, then one neutral prompt a model to read which model answers, within 24 hours of the first call. GPT-4o mini takes GPT-4o's seat if that one is missing. If a seat has nobody, the study is NOT RUN. An answer counts only if the served ID is the requested one or a dated snapshot of it.

---

## 3. Measures

**Naming rate.** The share of a model's answers to a question that name the brand; then the mean over questions and over the three models of a generation.

**Jump.** The newest models' rate minus the older models' rate, on the same questions.

**Brands.** All 72 registry brands of the three categories. A brand is in the tests if any of the six models named it at least once, under the six questions or under the 24. The others didn't move, because they were never there.

**Reliability of a jump.** With e the variance of brand by question in the jumps, and t the variance of the brands' own jumps, reliability with Q questions = t ÷ (t + e/Q). It is the correlation to expect between the jumps from two sets of Q questions. t and e are added up over the three categories.

**Reading.** v0.75's reader decides which brands an answer names. No model and no person codes an answer. Two rules of its list were changed here before any answer, because five answers of v0.68 showed that it misses "Nars" and "rhode" in those spellings. v0.68's answers to the six questions were read again with this reader, so both sets go through one list. Of 36,288 brand-by-answer cells, 118 differ from v0.68's own codes: 86 are MAC and 25 L'Oréal Paris, whose short forms v0.68 left out; six are St. George; and one is the word "patron", which v0.68 had taken for Patrón (`reader_check_v1_44.json`). No person checks a sample, and that is a limit.

---

## 4. Tests

**Intervals.** Each brand is left out in turn, and each question, of December's six and of the 24 (delete-one jackknife). The noise of one brand on one question is in both, so for the primary and the third test it is taken out once:

> V = V_brands + max(0, V_questions − V_cells)

V_cells is the sum over brands and questions of (g × e)² ÷ (Q(Q − 1)), with e what is left of a jump after the means of the brand and of the question are taken out, and g how much the statistic moves with that brand's mean jump (on Fisher's scale for the correlation). This is the usual correction for clustering in two directions. The bridge's interval keeps the plain sum. **No verdict uses a random number.**

### 4.1 PRIMARY: `H_Same_Jump`

**Statement.** Brands that jumped between older and newest models on the six questions in use jump the same way on 24 other questions.

**Statistic.** The correlation between the two jumps over brands, each centered on its category.

| Verdict | Condition |
|---|---|
| CONFIRMED | 0.50 or more, lower end of the 95% interval above 0.30, and every check below at 0.50 or more |
| FALSIFIED | below 0.30, the upper end below 0.50, and December's jumps on the six agree at 0.70 or more with those of the same six on the day |
| UNDETERMINED | anything else, an empty seat, a category with fewer than 20 usable questions, or fewer than 40 brands |

**Two UNDETERMINED that say something.** They stay UNDETERMINED, and the scorer prints a note.

- 0.50 or more with a good interval, and only the curve check fails: "jumps repeat on the other questions, and the older rate alone may explain them".
- Low enough for FALSIFIED, and the six on the day don't agree with December's at 0.70 (or fewer than five of the six were answered in a category): "the date can't be ruled out".

| Check for a CONFIRMED | The simpler story it stops |
|---|---|
| The correlation without each category | One category carries it |
| The correlation without each vendor | One vendor's models carry it |
| The correlation after a cubic curve in the older rate is taken out, one a category, on both sides | Fame, as far as the older rate shows it: the newest models name often-named brands more (or less), and no brand has a jump of its own |
| Size: points of jump on the 24 for each point on the six | The direction repeats and most of the jump doesn't. **About 0.64 is expected even if every jump is fully shared,** because six questions measure it with error |

**Where the bars come from.** 0.50 and 0.30 are v1.39's, for the same statistic. v1.39 asked only 0.30 of the first two checks. In made-up worlds that let through 12% of cases where only makeup jumped and 6% where only OpenAI's models did (`checks_bar_v1_44.json`). With 0.50 it is 1% and 0% (section 6). 0.70 for the six on the day is the reviewer's: with nothing changed that figure is 0.90, and 0.85 or more in 95% of made-up worlds.

### 4.2 SECONDARY: `H_Bridge_24`

**Statement.** A bridge of 24 questions gives jumps that another 24 of the same grid would repeat.

| Verdict | Condition on the reliability of a jump with 24 questions |
|---|---|
| CONFIRMED | 0.70 or more, and lower end above 0.50 |
| FALSIFIED | upper end below 0.70 |
| UNDETERMINED | anything else, as above |

The bars are those of v0.75 for a set of questions. This test doesn't say why a jump repeats. Fame alone can pass it.

### 4.3 SECONDARY: `H_Old_Bridge_Helps`

**Statement.** The jump measured on the six carries a brand's older rate on other questions to the newest models better than the category's average jump does.

**Statistic.** The newest rate on the 24 is guessed from the older rate on the 24, once with the category's mean jump on the six added and once with the brand's own. The gain is how much smaller the average miss is with the second.

| Verdict | Condition (v1.39's bars) |
|---|---|
| CONFIRMED | gain of 20% or more, and interval above 0 |
| FALSIFIED | gain under 10%, and upper end under 20% |
| UNDETERMINED | anything else, as above |

No correction for three tests. All are reported.

### 4.4 Printed without a verdict

The highest correlation that section 4.1 could reach given how noisy both sets are. Reliability with 6 and 12 questions, for both sets. Each category and each vendor alone; ranks in place of rates. Of the brands that jumped ten points or more on the six, how many go the same way, and how many by ten points or more. The average difference between the two jumps in points. The six on the day against December's six, and against the 24; the same for the plain rates, by generation. Agreement of the plain rates under the two sets, by generation. The three figures without brands with a declared tie, and without the ten largest jumps. Everything with GPT-4o mini in OpenAI's seat. Refusals, cut answers and answers that name no registry brand, by model. The table of the 72 brands, with ties marked.

**After v0.75 is scored** (`--later`, its own file, never a verdict): the jumps with v0.75's answers as the newest side, beside the same-day ones; and the jumps in hotels and car insurance, where that is the only newest side there is.

### 4.5 Missing answers

A question counts if every seat answered it at least once. A seat is empty if its model has under 90% of its answers to the 24 in the three categories, counting the first two repeats of the older models and the only one of the newest. A failed request is sent up to three times and an empty answer once more, each time the script is started, inside the 24 hours. The 24 hours start with the first recorded request, even a failed one. There is no second try after them.

---

## 5. What each result means

| `H_Same_Jump` | For a tracker |
|---|---|
| CONFIRMED | **Jumps repeat on other questions, and the older rate doesn't explain it.** It doesn't show that the jump is the brand's own. Fame measured elsewhere, or price, could explain it: no check on these data can stop those two stories (section 6). It holds for the group of brands. It doesn't say that one brand's 30 points would have been 30 on other questions |
| UNDETERMINED, only the curve fails | Jumps repeat on other questions and may be fame. To a client who asks "would other questions have shown it?" the answer is probably yes |
| FALSIFIED | A jump seen on six questions says little about other questions, and the date doesn't explain it. Every old jump the program has published is about its six questions, and the text beside it has to say so |
| UNDETERMINED otherwise | No claim. A bridge is used for its own questions only |

| `H_Bridge_24` | |
|---|---|
| CONFIRMED | A bridge with 24 questions is enough to order the jumps |
| FALSIFIED | 24 aren't enough. A jump is printed for its set of questions, with no claim beyond it |
| UNDETERMINED | The interval is printed, and bridges use more questions where money allows |

| `H_Old_Bridge_Helps` | |
|---|---|
| CONFIRMED | A brand's old jump may be used to carry a number on other questions across, with the average miss beside it |
| Anything else | It isn't used for that |

This third test only matters for old numbers that can't be asked again. Whoever has asked both generations the new questions already has the answer.

`H_Same_Jump` FALSIFIED with `H_Bridge_24` CONFIRMED means that the six ask for something of their own, and that other questions agree among themselves. Both low means that a jump belongs mostly to the question.

**What no result shows.** Why a brand jumped. How the next change of models will move any brand: this is one change, with one model a vendor on each side. That a jump matters to buyers or to sales. No verdict of an earlier study changes.

---

## 6. Made-up AIs: what the rules say when the truth is known

Written and run before the lock (`power_v1_44.py`, 400 worlds a row). Both sets of questions are made up, with sizes tuned so that the six look like v0.68's. Verdicts are CONFIRMED / UNDETERMINED / FALSIFIED.

| Made-up world | Same jump: mean | Verdicts | CONFIRMED without the checks | Reliability with 24: mean | Verdicts | Gain: mean | Verdicts |
|---|---|---|---|---|---|---|---|
| Like the archive: a brand's jump is partly its own, partly the question's | 0.71 | 90% / 10% / 0% | 99% | 0.80 | 96% / 4% / 0% | 16% | 37% / 60% / 3% |
| Every brand's jump is the same whatever the question | 0.90 | 100% / 0% / 0% | 100% | 0.89 | 100% / 0% / 0% | 54% | 100% / 0% / 0% |
| The jump depends more on the question than on the brand | 0.44 | 1% / 94% / 6% | 19% | 0.57 | 2% / 83% / 15% | -28% | 0% / 9% / 91% |
| The jump belongs to the question; no brand has one of its own | 0.29 | 0% / 58% / 42% | 2% | 0.40 | 0% / 32% / 68% | -51% | 0% / 0% / 100% |
| The six in use lean their own way: half of a brand's jump is shared | 0.40 | 2% / 85% / 14% | 12% | 0.80 | 97% / 3% / 0% | -17% | 0% / 19% / 81% |
| The six in use jump one way and the other questions another | 0.11 | 0% / 12% / 88% | 0% | 0.80 | 96% / 4% / 0% | -41% | 0% / 0% / 100% |
| Noise only: the newest models answer as the older ones do | 0.01 | 0% / 100% / 0% | 0% | -0.05 | 0% / 9% / 91% | -21% | 0% / 0% / 100% |
| Noise only, and the newest answers are two weeks older | 0.00 | 0% / 100% / 0% | 0% | 0.16 | 0% / 7% / 93% | -18% | 0% / 0% / 100% |
| Fame only: the newest models name the often named more and the others less | 0.62 | 0% / 100% / 0% | 93% | 0.62 | 10% / 85% / 5% | 20% | 54% / 44% / 1% |
| Fame only, the other way round | 0.73 | 0% / 100% / 0% | 100% | 0.72 | 66% / 34% / 0% | 33% | 93% / 7% / 0% |
| Fame only, in a different way in each category | 0.65 | 0% / 100% / 0% | 95% | 0.64 | 18% / 80% / 2% | 22% | 58% / 42% / 0% |
| Only OpenAI's models give brands jumps of their own | 0.53 | 0% / 99% / 0% | 50% | 0.63 | 15% / 83% / 2% | -10% | 0% / 43% / 56% |
| Only brands in makeup have jumps of their own | 0.63 | 1% / 99% / 0% | 71% | 0.73 | 60% / 40% / 1% | -4% | 2% / 67% / 31% |

**How to read it.**

- **Jumps equal for all questions:** all three tests say so every time.
- **Noise only:** no false CONFIRMED in 800 worlds, in any of the three tests. The primary test says UNDETERMINED there, because the jumps on the six don't come back on the day either. That can't well happen here, since v1.39 saw them come back at 0.91.
- **Jumps that depend on the question:** where no brand has a jump of its own, neither the primary test nor the bridge is ever confirmed. Where the question weighs more than the brand, the primary test ends UNDETERMINED in 94%.
- **Fame only:** the correlation alone would have confirmed in 93% to 100% of these worlds. The checks stop all of them. The two secondary tests often pass there, and section 4.2 says what that means.
- **One vendor or one category alone:** 0% and 1% false CONFIRMED.
- **The six lean their own way:** if nothing is shared, the primary test is FALSIFIED in 88%. If half of each jump is shared, it mostly can't settle it (85% UNDETERMINED).
- **The third test is weak** in the world most like the archive: UNDETERMINED in 60%, CONFIRMED in 37%.
- **The intervals** held the long-run mean in 92% to 98% of worlds for the primary and the third test, and in 95% to 100% for the bridge, whose interval is a little wide.

### 6.1 Simple stories that no check here can stop

The review asked for other simple stories in which no brand has a jump of its own (400 worlds a row).

| Made-up world | Same jump: mean | Verdicts of the primary test |
|---|---|---|
| Outside fame, which the older rate reflects only in part (r 0.62), weaker | 0.77 | 97% / 3% / 0% |
| Outside fame, stronger | 0.88 | 100% / 0% / 0% |
| The newest models skip the cheapest brands, weaker | 0.71 | 93% / 7% / 0% |
| The newest models skip the cheapest brands, stronger | 0.85 | 100% / 0% / 0% |
| The newest models drop little-known names | 0.34 | 0% / 97% / 2% |

**Outside fame and price pass the primary test nearly every time.** The older rate shows only part of them, so the curve can't take them out. That is why section 5 words a CONFIRMED as "jumps repeat".

### 6.2 What the date can do

Everything is shared between the two sets in the first three rows, and something changes between December and the day.

| Made-up world | Same jump: mean | Verdicts of the primary test | The six in December with the six on the day |
|---|---|---|---|
| Small drift of the newest models | 0.69 | 82% / 18% / 0% | 0.88; 0.70 or more in 100% |
| Large drift | 0.58 | 38% / 62% / 0% | 0.76; 0.70 or more in 84% |
| Google changes its newest model without saying so | 0.61 | 51% / 49% / 0% | 0.80; 0.70 or more in 97% |
| None of a jump shared, and a large drift | 0.11 | 0% / 30% / 70% | 0.75; 0.70 or more in 80% |

A small drift costs little. A large one, or a model changed without notice, can cost a CONFIRMED. It produced no false FALSIFIED in these worlds. The check needs large changes before it reacts.

### 6.3 How much has to be shared

| Made-up world | Same jump: mean | Verdicts of the primary test |
|---|---|---|
| 100% of a jump shared | 0.72 | 92% / 8% / 0% |
| 85% of a jump shared | 0.62 | 56% / 44% / 0% |
| 70% of a jump shared | 0.52 | 16% / 83% / 1% |
| 50% of a jump shared | 0.40 | 2% / 84% / 13% |
| 25% of a jump shared | 0.25 | 0% / 45% / 55% |
| 0% of a jump shared | 0.10 | 0% / 10% / 90% |

So CONFIRMED means roughly that most of a jump is shared, and the middle has no verdict. **A result near 0.30 isn't evidence of a shared jump:** where no brand has a jump of its own, 0.29 comes out, because rates near 0% and 100% have little room to move.

### 6.4 Brands that move together

If brands of one price tier rise and fall together from question to question, the primary test is CONFIRMED in 66% of archive-like worlds in place of 90%, and its interval still holds the long-run mean in 95%. The review found signs of this in v0.68's premium spirits (first component 0.49 of the leftover variance against 0.35 by chance, P = 0.001; skincare P = 0.10, makeup P = 0.07). That is why questions stay in the interval.

### 6.5 Where the sizes come from

The drafter set the sizes of the made-up worlds by a random search of 700 steps against seven figures of v0.68's answers (`tune_search_v1_44.py`), and rounded the result. Other sizes fit about as well: run again after the review's changes, the search stops at slightly different ones. The sizes are fitted to six questions. If the 24 behave in another way, the figures change.

---

## 7. What the reviews before the lock found

The drafter read the study once as a hostile reader (`DEVIATIONS.md`, Entry 0, Part B). A separate session then reviewed it (Entry 1). **It is the same AI model as the drafter, so it may share its blind spots. No person checked the code.** Every change came before the lock and before any call.

**The drafter's own**

| Found | Handling |
|---|---|
| Half of the answer was in the archive. The drafter had seen the jumps on the six, the 0.55 of three questions against three, and v1.39's result before writing the rules | Printed in section 1, with the expected verdicts |
| A correlation alone passes in most worlds where fame does everything | The curve check |
| v1.39's checks at 0.30 let one category through too often. The bar was raised after seeing made-up worlds | All checks at 0.50 |
| v0.75's reader misses "Nars" and "rhode" | Two rules changed, with a test |
| Brands chosen after seeing answers | Any brand named once under either set counts, so one that jumps only on the new questions counts against the statement |
| Someone could have picked 24 questions that fit the known jumps | Nobody saw an answer to them, and chance made the cut |

**The separate review**

| Found | Handling |
|---|---|
| **The intervals were wrong.** They counted the noise of one brand on one question twice, and held the long-run mean in 97% to 100% of made-up worlds where 95% was promised | Corrected (section 4). They now hold it in 92% to 98% |
| **A low result couldn't be told from the date** | The six are asked again on the day, and FALSIFIED needs them to agree with December's |
| **Two simple stories pass the primary test:** outside fame, and price | Printed in section 6.1. CONFIRMED is worded as "jumps repeat" |
| Brands of a kind move together by question in premium spirits | Section 6.4 |
| A second try would have started the money at zero | There is no second try |
| Two ties were missing from section 8, a pointer to sources too, and a changed paragraph was called approved | Corrected |
| "Nobody can do it after January 14" was too strong | Corrected in section 0 |
| A stop for money could have emptied a seat | New order of the calls (section 2.4) |
| The estimate used planned lengths | Priced again with v0.68's recorded answers (section 10) |

**A second look** by another session of the same model checked the changes with code of its own and found them in order (Entry 1c). It asked for a clearer run sheet, a check for keys, and one correction: where a brand's two jumps are equal, rounding gave the difference a sign at random, which could move the ends of the third test's interval by up to 0.02. Such pairs are now ties. The primary test and the bridge didn't change.

**Still open to a reader's doubt.** The bars of 0.50 and 0.30 are v1.39's and leave a wide middle. In premium spirits the six ask about collectors, competitions and critics, and nothing like the 24. If the 24 behave like the six, the result to expect is CONFIRMED on the first two tests.

---

## 8. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands — Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment) — characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B), and two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (v0.46 DEVIATIONS Entry 0). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for five registry brands used here (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; v0.62 DEVIATIONS Entry 0, Part F); the primary result is also reported without them and Denon. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

(The paragraph above is v0.68 §8 as locked, word for word. In this study no question is about headphones or cars, so Denon and the car brands aren't measured; hotels and car insurance come from the registry of v0.44; "the primary result" is given without the brands listed below. Samsung SDI is an associate company, 19.4% held by Samsung Electronics, where the text says subsidiary: v0.68 DEVIATIONS, Entry 3.)

**The brands of this study** (category paragraphs of the program's statement of December 23, 2026, unchanged, as in v0.75 §8).

*Skincare and makeup.* No brand in the registry belongs to the group. Agencies of Cheil Worldwide were appointed in 2024 to run search marketing for Eucerin in several regions. Hotel Shilla held 30% of a skincare company formed with L'Oréal from 2022 until January 2025.

*Premium spirits.* No brand in the registry belongs to the group. Iris was the UK digital agency of Jack Daniel's from 2022 and was later replaced. Hotel Shilla's duty-free shops sell spirits.

*Service industries.* No brand in the registry belongs to the group. Samsung Fire & Marine insures business risks in the United States, directly and through Canopius. Samsung Bioepis supplies medicines sold by subsidiaries of CVS and Express Scripts. Agencies in Cheil Worldwide's network have worked for Nationwide, Choice Hotels, IHG, Kroger, Starbucks, Dunkin', Burger King, Subway, Domino's, Popeyes, Pizza Hut, Ross Dress for Less and Burlington. Samsung products or services are used by or linked with Walmart, Kroger, Walgreens, IHG, Hilton, Marriott and McDonald's. Several retailers in the registry sell Samsung products.

Barbarian, an agency of Cheil Worldwide, was named global digital agency of Cetaphil in November 2020. An agency directory lists Galderma, Cetaphil's owner, as a client of McKinney, also part of Cheil, since 2025. (Added on December 23, 2026, after a check for v0.75 found the tie; sources in `DEVIATIONS.md`, Entry 1b. **It awaits the author's yes.** When that work ended wasn't found.)

Cheil India took on the shopper marketing of one hair color line of L'Oréal Paris in April 2013. From March 2018, CoverGirl products could be tried on with the camera of Samsung's Galaxy S9 phones. Iris worked for Johnnie Walker in 2010 and again no later than September 2014, before Cheil bought its first stake in that agency. (Added on December 23, 2026, when the lists were compared with one checked table of ties for all studies; sources in `DEVIATIONS.md`, Entry 1d. **They await the author's yes.** L'Oréal Paris is marked for it; the other two aren't.)

Cheil Worldwide, a Samsung affiliate, sells AI-visibility services. (Sentence of v1.39, section 9; source in v0.68 DEVIATIONS, Entry 3. Of all ties, it is the closest to the subject of this study.)

(Of the service brands, this study asks about hotels and car insurance only. Hotel Shilla runs hotels outside the registry. The table marks Eucerin, Cetaphil, Jack Daniel's and the eight brands that L'Oréal owns or makes under license: Lancôme, SkinCeuticals, La Roche-Posay, CeraVe, Maybelline, L'Oréal Paris, NYX and Giorgio Armani Beauty. The table says beside each mark what stands behind it and when. The three figures are also given without them. Choice Hotels, IHG, Hilton, Marriott and Nationwide are in no test.)

**Ties with the makers of the models** (the paragraph of v0.75 §8, which the author approved for new studies on December 23, 2026 with a general yes. The sentences on what is measured were changed for this study, and **the changed sentences await his yes**: `DEVIATIONS.md`, Entry 2. Sources: v0.75 DEVIATIONS, Entry 2). Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Opus 4.5 and Claude Fable 5.2 are measured here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 2.5 Flash-Lite and Gemini 4 Carbon are measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-4o, GPT-4o mini and GPT-6 Astra are measured here. All three makers are tied to the group in some way, so no model is flagged. No maker of a model is among the answers that count, and the primary result is also given without each vendor. The list is not exhaustive.

Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. If a bridge of 24 questions holds, it can be sold at each change of models. If one old bridge serves all questions, older numbers keep their value. If jumps belong to the question, clients need more questions. So he has an interest in any result, and the rules were fixed first.

**Use before publication.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. The table describes AI answers of given dates and is no statement about any company or its products.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the study and wrote this text, the scripts and the tests. Claude Opus 4.5 and Claude Fable 5.2, from the same vendor, are measured models. No person checked the code.

---

## 9. Limits

1. One change of models, one model a vendor on each side. Google's older model is from its small tier.
2. The 24 questions come from one grid written by an AI model: one buyer in the US who describes a need. Real buyers' questions may differ more.
3. Three categories, all consumer goods, carry the tests.
4. December's six and the 24 were asked at different dates. The six on the day show large changes only.
5. GPT-4o and Claude Opus 4.5 are about to end. Vendors don't say if such a model is served as before.
6. A pass can't tell a brand's own jump from fame measured elsewhere or from price.
7. The primary test compares two jumps that each have error, one of them from six questions only. The highest value to expect is printed beside the result.
8. The newest models reason before they answer and the older ones mostly don't. That belongs to the models.
9. Matching finds the names on its list.

## 10. Cost

| Model | Calls | Tokens out in v0.68, mean / 90th percentile: skincare and makeup; premium spirits | $ per million, in / out | Low | Expected | High |
|---|---|---|---|---|---|---|
| claude-opus-4-5 (batch) | 318 | 285 / 363; 624 / 1,110 | 2.5 / 12.5 | $1.54 | $1.54 | $2.31 |
| gpt-4o | 318 | 287 / 480; 529 / 645 | 2.5 / 10 | $1.15 | $1.15 | $1.70 |
| gpt-4o-mini | 318 | 359 / 638; 744 / 859 | 0.15 / 0.6 | $0.09 | $0.09 | $0.14 |
| gemini-2.5-flash-lite | 318 | 1,190 / 1,716; 2,070 / 2,556 | 0.1 / 0.4 | $0.18 | $0.18 | $0.25 |
| claude-fable-5-2 (batch) | 108 | 700 / 951; 3,341 / 5,281 | 4 / 20 | $2.18 | $3.43 | $5.19 |
| gpt-6-astra | 108 | 481 / 689; 1,812 / 2,608 | 10 / 50 | $3.34 | $5.03 | $7.21 |
| gemini-4-carbon | 108 | 1,561 / 1,945; 3,556 / 5,325 | 4 / 20 | $4.22 | $4.83 | $6.66 |
| **Total** | **1,596** | | | **$12.71** | **$16.26** | **$23.46** |

**Where the figures come from.** v0.68 asked the same seven models with the same limits. **Expected** takes every answer to be as long as v0.68's average in its category, which is cautious: answers to questions like the 24 have been shorter, above all in premium spirits. **Low** uses v0.75's planned lengths for the newest models on the 24. **High** takes every single answer to be as long as v0.68's 90th percentile, which can't happen on average. Hotels and car insurance are priced like skincare and makeup. Prices were read on the vendors' live pages on 2026-12-24 (UTC) and are read again on the day.

**The high case fits.** $23.46 and the reserve of the last request ($0.34) stay under $24. If the longest planned lengths of v0.75 came on top, the bill would be $26.04. The script would then stop at $24 and cut repeats of the fourth and fifth blocks.

**Limits in the script.** Each request reserves its worst case before it is sent. The script pauses at $20 of recorded spend and waits for the author's word, which he can give in advance. It never sends a request that could take recorded spend past $24, approved or not. The dollar left under $25 covers the seven neutral prompts and anything a vendor bills without answering.

## 11. Order of events

`LOCK_STEPS.md` has the commands. After the tag, nothing in `prereg/` or `scripts/` may change, and the scripts check that. Later changes are dated entries in `DEVIATIONS.md`. Anything computed beyond this text is labelled post hoc.

**If v0.75 is scored before this is locked**, `DEVIATIONS.md` records who had seen its results. They hold no answer of an older model, so no jump can be read from them.

**Stopping rule.** None on results. Nobody reads or codes an answer before the collection ends. `score_v1_44.py` runs once and refuses to overwrite its output.
