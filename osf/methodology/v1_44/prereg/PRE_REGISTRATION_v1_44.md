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
| Design | 24 other questions a category. Older and newest models on the same day in skincare, makeup and premium spirits; older models alone in hotels and car insurance. 1,872 calls, search off |
| Models | Older: Claude Opus 4.5, GPT-4o (stand-in GPT-4o mini), Gemini 2.5 Flash-Lite. Newest: Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |
| Compared with | The same brands' jumps on the six questions in use, measured on December 23, 2026 (v0.68) |
| Cost | $10.46 low, $13.44 expected, $23.90 high. The script pauses at $20 and never passes $24 |
| Must run by | Last request January 10, 2027, 23:59 US Central. OpenAI ends GPT-4o on January 14 |
| Lock | Tag `v1.44-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `methodology/v1_44`, before the first call |

---

## 0. In plain words

AI companies replace their models, and overnight some brands are named far more and others far less. To tell that apart from a real change, a tracker needs a bridge: the old and the new model answer the same questions on the same day, and each brand's jump is written down.

All our bridges used the same six questions. We don't know if a brand that jumped 20 points there would have jumped with other questions. If it does, one bridge serves every question. If it doesn't, a bridge is only good for the questions it was built on.

The archive gives a warning. Split the six in two halves of three, and the jumps from one half agree only moderately with those from the other (0.55). So part of a jump may belong to the question.

This study asks 24 other questions. After January 14, 2027 nobody can do it with GPT-4o.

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

**What to expect.** If the 24 questions behave like the six, `H_Same_Jump` and `H_Bridge_24` are both likely to be CONFIRMED (88% and 99% of made-up worlds, section 6). It isn't known that they do: the six ask for the best and the popular, and in premium spirits an archived set of situation questions put the brands in a clearly different order (0.49, v0.75 §1). No record was found of the older models being asked other questions than the six in these categories.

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
| Three older models, and GPT-4o mini as stand-in | 24 questions, 3 times | 24 questions, 3 times |
| Three newest models | 24 questions, 2 times | not asked |

**Why three categories carry the tests.** Only there do we have jumps on the six questions, from v0.68. Headphones and cars are in v0.68 too, and v0.75 has no questions for them, because of the author's ties.

**Why the older models also answer about hotels and car insurance.** Those answers can't be had after January 14. They cost about a dollar. They carry no test. Once v0.75 is scored, they show jumps in two service industries.

**Why two repeats for the newest.** Most of the noise is in the questions. A third repeat would cost about $5 more.

### 2.3 Same day, or v0.75's answers?

The newest models are answering these questions for v0.75. Using those answers would save about $10.62 of the $13.44.

| | Same day (chosen) | v0.75's answers as the newest side |
|---|---|---|
| Expected cost | $13.44 | $2.82 |
| Time between the two sides | Under 24 hours | One to two weeks |
| If a vendor changes a model in between | Both sides are asked under the same conditions, and the served ID is checked | It would look like a jump. On December 15 Google began to answer requests for one of its models with another, so this does happen |
| Depends on another study | No | On v0.75 being complete and scored |
| Made-up worlds without any jump, with brands drifting between the dates | Nothing to correct | The reliability of the jumps rises from 0 to about 0.25 by itself, since drift looks like a jump. No false CONFIRMED came of it |
| Fits a bridge as a tracker would print it | Yes: old and new on the same day | No |

The cheaper route might well have given the same answer. It would have left every result open to one objection. We take the same day, and look at the cheaper route afterwards (section 4.4): that tells future bridges whether they can save the money.

**v0.75 stays closed.** Its answers weren't opened, counted or listed for this text, and no test here uses them.

### 2.4 Settings

As in v0.68: at most 16,384 output tokens, the vendors' defaults, no system prompt, no search, independent calls, one random order of questions (seed 1440002). Claude goes through the batch service in both generations, the others live. Within a run all models are asked in parallel. Every request is sent within 24 hours of the first, from December 28, 2026 on, and none after 2027-01-11, 05:59:59 UTC. A batch sent at the last moment may end up to 24 hours later, two days before GPT-4o ends.

### 2.5 When the older models go

Read on the vendors' live pages on 2026-12-24, 03:05 UTC (December 23 in the US).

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

Intervals leave out each brand and each question in turn, of the six and of the 24, and add the variances (delete-one jackknife). **No verdict uses a random number.**

### 4.1 PRIMARY: `H_Same_Jump`

**Statement.** Brands that jumped between older and newest models on the six questions in use jump the same way on 24 other questions.

**Statistic.** The correlation between the two jumps over brands, each centered on its category.

| Verdict | Condition |
|---|---|
| CONFIRMED | 0.50 or more, lower end of the 95% interval above 0.30, and every check below at 0.50 or more |
| FALSIFIED | below 0.30, and the upper end below 0.50 |
| UNDETERMINED | anything else, an empty seat, a category with fewer than 20 usable questions, or fewer than 40 brands |

| Check for a CONFIRMED | The simpler story it stops |
|---|---|
| The correlation without each category | One category carries it |
| The correlation without each vendor | One vendor's models carry it |
| The correlation after a cubic curve in the older rate is taken out, one a category, on both sides | Fame: the newest models name often-named brands more (or less), and no brand has a jump of its own |
| Size: points of jump on the 24 for each point on the six | The direction repeats and most of the jump doesn't |

**Where the bars come from.** 0.50 and 0.30 are v1.39's, for the same statistic. v1.39 asked only 0.30 of the first two checks. In made-up worlds that let through 13% of cases where only makeup jumped and 5% where only OpenAI's models did (`checks_bar_v1_44.json`). With 0.50 it is 1% and 0% (section 6).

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

The highest correlation that section 4.1 could reach given how noisy both sets are. Reliability with 6 and 12 questions, for both sets. Each category and each vendor alone; ranks in place of rates. Of the brands that jumped ten points or more on the six, how many go the same way, and how many by ten points or more. The average difference between the two jumps in points. Agreement of the plain rates under the two sets, by generation. The three figures without brands with a declared tie, and without the ten largest jumps. Everything with GPT-4o mini in OpenAI's seat. Refusals, cut answers and answers that name no registry brand, by model. The table of the 72 brands, with ties marked.

**After v0.75 is scored** (`--later`, its own file, never a verdict): the jumps with v0.75's answers as the newest side, beside the same-day ones; and the jumps in hotels and car insurance, where that is the only newest side there is.

### 4.5 Missing answers

A question counts if every seat answered it at least once. A seat is empty if its model has under 90% of its answers in the three categories. A failed request is sent up to three times and an empty answer once more, each time the script is started, inside the 24 hours.

---

## 5. What each result means

| `H_Same_Jump` | For a tracker |
|---|---|
| CONFIRMED | A change of models moves these brands in the same direction on both kinds of question. If a score moved on the day of a change, other questions would probably have shown it too. How much they'd have shown is in the size check, which is expected to be below 1 |
| FALSIFIED | A jump seen on six questions says little about other questions. Every old jump the program has published is about its six questions, and the text beside it has to say so |
| UNDETERMINED | No claim. A bridge is used for its own questions only |

| `H_Bridge_24` | |
|---|---|
| CONFIRMED | A bridge with 24 questions is enough to order the jumps |
| FALSIFIED | 24 aren't enough. A jump is printed for its set of questions, with no claim beyond it |
| UNDETERMINED | The interval is printed, and bridges use more questions where money allows |

| `H_Old_Bridge_Helps` | |
|---|---|
| CONFIRMED | A brand's old jump may be used to carry a number on other questions across, with the average miss beside it |
| Anything else | It isn't used for that |

`H_Same_Jump` FALSIFIED with `H_Bridge_24` CONFIRMED means that the six ask for something of their own, and that other questions agree among themselves. Both low means that a jump belongs mostly to the question.

**What no result shows.** Why a brand jumped. How the next change of models will move any brand: this is one change, with one model a vendor on each side. That a jump matters to buyers or to sales. No verdict of an earlier study changes.

---

## 6. Made-up AIs: what the rules say when the truth is known

Written and run before the lock (`power_v1_44.py`, 400 worlds a row). Both sets of questions are made up, with sizes tuned so that the six look like v0.68's. Verdicts are CONFIRMED / UNDETERMINED / FALSIFIED.

| Made-up world | Same jump: mean | Verdicts | CONFIRMED without the checks | Reliability with 24: mean | Verdicts | Gain: mean | Verdicts |
|---|---|---|---|---|---|---|---|
| Like the archive: a brand's jump is partly its own, partly the question's | 0.72 | 88% / 12% / 0% | 95% | 0.83 | 99% / 1% / 0% | 17% | 18% / 82% / 0% |
| Every brand's jump is the same whatever the question | 0.92 | 100% / 0% / 0% | 100% | 0.93 | 100% / 0% / 0% | 57% | 100% / 0% / 0% |
| The jump depends more on the question than on the brand | 0.43 | 0% / 98% / 2% | 3% | 0.60 | 6% / 86% / 7% | -30% | 0% / 52% / 48% |
| The jump belongs to the question; no brand has one of its own | 0.29 | 0% / 89% / 11% | 0% | 0.42 | 0% / 34% / 66% | -54% | 0% / 16% / 84% |
| The six in use lean their own way: half of a brand's jump is shared | 0.41 | 2% / 92% / 6% | 7% | 0.83 | 100% / 0% / 0% | -17% | 0% / 52% / 48% |
| The six in use jump one way and the other questions another | 0.10 | 0% / 21% / 79% | 0% | 0.83 | 100% / 0% / 0% | -44% | 0% / 1% / 99% |
| Noise only: the newest models answer as the older ones do | 0.00 | 0% / 22% / 78% | 0% | -0.04 | 0% / 9% / 91% | -32% | 0% / 23% / 77% |
| Noise only, and the newest answers are two weeks older | 0.00 | 0% / 25% / 75% | 0% | 0.25 | 0% / 15% / 85% | -25% | 0% / 22% / 78% |
| Fame only: the newest models name the famous more and the others less | 0.66 | 0% / 100% / 0% | 89% | 0.70 | 55% / 45% / 0% | 23% | 30% / 70% / 0% |
| Fame only, the other way round | 0.77 | 0% / 100% / 0% | 100% | 0.80 | 99% / 1% / 0% | 37% | 89% / 11% / 0% |
| Fame only, in a different way in each category | 0.70 | 0% / 100% / 0% | 93% | 0.73 | 75% / 25% / 0% | 25% | 44% / 56% / 0% |
| Only OpenAI's jumps are the brands' own | 0.55 | 0% / 100% / 0% | 28% | 0.68 | 44% / 56% / 0% | -10% | 0% / 89% / 11% |
| Only makeup's jumps are the brands' own | 0.63 | 1% / 99% / 0% | 53% | 0.75 | 72% / 28% / 0% | -6% | 0% / 95% / 5% |

**How to read it.**

- **Jumps equal for all questions:** all three tests say so every time.
- **Noise only:** no false CONFIRMED in 800 worlds, in any of the three tests.
- **Jumps that depend on the question:** where no brand has a jump of its own, neither the primary test nor the bridge is ever confirmed. Where the question weighs more than the brand, the primary test ends UNDETERMINED in 98%.
- **Fame only:** the correlation alone would have confirmed in 89% to 100% of these worlds. The checks stop all of them. The two secondary tests often pass there, and section 4.2 says what that means.
- **One vendor or one category alone:** 0% and 1% false CONFIRMED.
- **The six lean their own way:** if nothing is shared, the primary test is FALSIFIED in 79%. If half of each jump is shared, it can't settle it (92% UNDETERMINED).
- **The third test is weak** in the world most like the archive: UNDETERMINED in 82%. That is the result to expect.
- **The intervals are too wide.** They held the long-run mean in 95% to 100% of worlds. So the rules err on the side of UNDETERMINED.

The sizes of the made-up jumps are the drafter's, fitted to six questions. If the 24 behave in another way, the figures change.

---

## 7. What the review before the lock found

The drafter read the study once as a hostile reader (`DEVIATIONS.md`, Entry 0, Part B). **A separate review hasn't been done yet, and the lock waits for it.** What was found and what changed:

| # | Found | Handling |
|---|---|---|
| 1 | Half of the answer was in the archive: three questions against three give 0.55 | Printed in section 1, with the expected verdicts |
| 2 | A correlation alone passes in most worlds where fame does everything | The curve check |
| 3 | v1.39's checks at 0.30 let one category through too often | All checks at 0.50 |
| 4 | v0.75's reader misses "Nars" and "rhode" | Two rules changed, with a test |
| 5 | The jump on the six has its own error, so its size on other questions looks smaller even when the truth is the same: about 0.63 in the archive-like worlds | Said here and in section 5. A size under 1 isn't read as "the jump shrinks" |
| 6 | The six were asked on December 23 and the 24 come later. A difference could be time | Each jump is taken inside a few days or one day, with both generations side by side. On the six, v1.39 found 0.91 between November and December's jumps and v0.68's. A low result here can't fully rule out time |
| 7 | Brands chosen after seeing answers | The rule takes any brand named once under either set, by any of the six models, so a brand that jumps only on the new questions counts against the statement |
| 8 | Someone could have picked 24 questions that fit the known jumps | Nobody saw an answer to them, and chance made the cut |
| 9 | Money for hotels and car insurance buys no test | Said in section 2.2. Those answers can't be bought later |
| 10 | Stopping at $24 could leave a seat empty | Runs come in order, and the expected cost is $13.44. A stop with an empty seat gives UNDETERMINED |

---

## 8. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands — Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment) — characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B), and two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (v0.46 DEVIATIONS Entry 0). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for five registry brands used here (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; v0.62 DEVIATIONS Entry 0, Part F); the primary result is also reported without them and Denon. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

(The paragraph above is v0.68 §8 as locked, word for word. In this study no question is about headphones or cars, so Denon and the car brands aren't measured; hotels and car insurance come from the registry of v0.44; "the primary result" is given without the brands listed below. Samsung SDI is an associate company, 19.4% held by Samsung Electronics, where the text says subsidiary: v0.68 DEVIATIONS, Entry 3.)

**The brands of this study** (category paragraphs of the program's statement of December 23, 2026, unchanged, as in v0.75 §8).

*Skincare and makeup.* No brand in the registry belongs to the group. Agencies of Cheil Worldwide were appointed in 2024 to run search marketing for Eucerin in several regions. Hotel Shilla held 30% of a skincare company formed with L'Oréal from 2022 until January 2025.

*Premium spirits.* No brand in the registry belongs to the group. Iris was the UK digital agency of Jack Daniel's from 2022 and was later replaced. Hotel Shilla's duty-free shops sell spirits.

*Service industries.* No brand in the registry belongs to the group. Samsung Fire & Marine insures business risks in the United States, directly and through Canopius. Samsung Bioepis supplies medicines sold by subsidiaries of CVS and Express Scripts. Agencies in Cheil Worldwide's network have worked for Nationwide, Choice Hotels, IHG, Kroger, Starbucks, Dunkin', Burger King, Subway, Domino's, Popeyes, Pizza Hut, Ross Dress for Less and Burlington. Samsung products or services are used by or linked with Walmart, Kroger, Walgreens, IHG, Hilton, Marriott and McDonald's. Several retailers in the registry sell Samsung products.

(Of the service brands, this study asks about hotels and car insurance only. The table marks Eucerin, Jack Daniel's and the eight brands that L'Oréal owns or makes under license: Lancôme, SkinCeuticals, La Roche-Posay, CeraVe, Maybelline, L'Oréal Paris, NYX and Giorgio Armani Beauty. The three figures are also given without them. Choice Hotels, IHG, Hilton, Marriott and Nationwide are in no test.)

**Ties with the makers of the models** (the paragraph approved by the author on December 23, 2026 for new studies, with the sentences on what is measured fitted to this one). Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Opus 4.5 and Claude Fable 5.2 are measured here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 2.5 Flash-Lite and Gemini 4 Carbon are measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-4o, GPT-4o mini and GPT-6 Astra are measured here. All three makers are tied to the group in some way, so no model is flagged. No maker of a model is among the answers that count, and the primary result is also given without each vendor. The list is not exhaustive.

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
4. The six and the 24 were asked at different dates (section 7, point 6).
5. GPT-4o and Claude Opus 4.5 are about to end. Vendors don't say if such a model is served as before.
6. The primary test compares two jumps that each have error, one of them from six questions only. The highest value to expect is printed beside the result.
7. The newest models reason before they answer and the older ones mostly don't. That belongs to the models.
8. Matching finds the names on its list.

## 10. Cost

| Model | Calls | Tokens out: low / expected / high | $ per million, in / out | Low | Expected | High |
|---|---|---|---|---|---|---|
| claude-opus-4-5 (batch) | 360 | 240 / 300 / 600 | 2.5 / 12.5 | $1.15 | $1.42 | $2.77 |
| gpt-4o | 360 | 240 / 300 / 600 | 2.5 / 10 | $0.92 | $1.14 | $2.22 |
| gpt-4o-mini | 360 | 290 / 360 / 720 | 0.15 / 0.6 | $0.07 | $0.08 | $0.16 |
| gemini-2.5-flash-lite | 360 | 960 / 1,200 / 2,400 | 0.1 / 0.4 | $0.14 | $0.18 | $0.35 |
| claude-fable-5-2 (batch) | 144 | 550 / 700 / 1,300 | 4 / 20 | $1.64 | $2.07 | $3.80 |
| gpt-6-astra | 144 | 330 / 450 / 850 | 10 / 50 | $2.47 | $3.33 | $6.21 |
| gemini-4-carbon | 144 | 1,400 / 1,800 / 2,900 | 4 / 20 | $4.08 | $5.23 | $8.40 |
| **Total** | **1,872** | | | **$10.46** | **$13.44** | **$23.90** |

**Where the tokens come from.** The newest models: v0.75's plan for these same questions, from recorded answers to similar ones. The older models never answered them, so their figures come from their answers to the six in skincare and makeup on December 23; high is twice that. Prices were read on the vendors' live pages on 2026-12-24 (UTC) and are read again on the day.

**Limits in the script.** Each request reserves its worst case before it is sent. The script pauses at $20 of recorded spend and waits for the author's word. It never sends a request that could take recorded spend past $24, approved or not. The dollar left under $25 covers the seven neutral prompts and anything a vendor bills without answering.

## 11. Order of events

`LOCK_STEPS.md` has the commands. After the tag, nothing in `prereg/` or `scripts/` may change, and the scripts check that. Later changes are dated entries in `DEVIATIONS.md`. Anything computed beyond this text is labelled post hoc.

**If v0.75 is scored before this is locked**, `DEVIATIONS.md` records who had seen its results. They hold no answer of an older model, so no jump can be read from them.

**Stopping rule.** None on results. Nobody reads or codes an answer before the collection ends. `score_v1_44.py` runs once and refuses to overwrite its output.
