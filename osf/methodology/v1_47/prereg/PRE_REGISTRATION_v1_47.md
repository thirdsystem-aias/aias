# AIAS™ Methodology: Pre-Registration v1.47 (a share for each price): do our own low price and pay more questions predict a brand's share on other writers' price questions?

**Draft r2 of 2026-12-25, before the lock.** The study it takes its test answers from, v0.80, hasn't asked its first question.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Take how often three AI models name a brand on our own questions about a low price, and on those of a buyer ready to pay more. Does that predict the brand's share on other writers' questions about the same price better than its average over all our questions does? |
| Chosen on | Answers of v0.75, v1.44, v1.28 and v1.29, all public and seen before |
| Tested on | Answers of v0.80, which don't exist yet: 16 categories, our 24 questions, and 24 questions by two other makers' models |
| Bar | The figure for the same price has to take away more than a tenth of the average's miss, and beat one figure for all brands |
| Beside it | Does a small model do better than that plain average? |
| Cost | None. No model is asked anything for this study |
| Lock | Tag `v1.47-prereg-r1` on origin, then a deposit at OSF `ec6wh`, folder `methodology/v1_47`, before v0.80's first call |

---

## 0. In plain words

A brand's share in AI answers depends on what people ask. In v0.75 a typical brand moved 21 points when somebody else wrote the questions. A client could reasonably ask: "What is our share among buyers who watch their money, and among buyers ready to pay more?"

The simplest answer is to split our own questions by price and count each part alone. That's five questions on a low price and four of a buyer ready to pay more. Each figure then rests on fewer questions than the brand's average, which has 24. So the split helps only if price moves brands by more than the few questions cost, and only if it does so in other people's words too.

We test that on questions that others wrote and on answers that nobody has. If the split wins clearly, we can report two shares side by side. If it doesn't, we say so and stay with one. **The test is about price and nothing else a question can ask for.**

A small statistical model could do the same job with all 24 questions. On older answers it did worse than the simple split, so it comes second.

## 1. The figure, and the model beside it

**Same price.** A brand's figure for low price is its plain average over our own questions on a low price. Its figure for buyers ready to pay more is the plain average over our own questions of that kind.

A question's share is the mean of the three AI models' answers (named or not). All three answer every question that counts.

**The model, for the second test:**

> share of brand b on question q = level of b + the parts of b for what q asks for

There are six things a question can ask for (traits), each yes or no: a low price; ready to pay more; a name to trust; found in any state; unlike what others pick; a buyer of sixty or more. The levels and parts are found by least squares over our questions, category by category and brand by brand. The parts are held back: the sum of their squares, times 1, is added to what is minimized. The level isn't held back. The share on a set of questions is the mean over its questions, each kept between 0 and 1.

**Left out of the model on purpose.** Being in a hurry, having been let down and being in one's thirties: in v0.75 they moved brands little or no more than chance would.

## 2. What has been seen, and what hasn't

- **Seen:** all answers of v0.75, v1.44, v1.28 and v1.29, by the drafter and by earlier sessions. The question, the figure 1 for holding back, and the margin were chosen on them (section 3).
- **Read:** v0.80's public questions, before the word lists of section 4 were written. They were written to fit these questions. No answer to them existed.
- **Not seen by anybody:** v0.80's answers. Its first call is planned for December 26, 2026, 00:05 US Central. This text has to be locked before. The scorer compares the time of this study's anchor with that of the first call, and refuses if the anchor is later.
- v0.80 has its own main question, whether the number one stays when another writer asks. This study doesn't answer it, prints no first brand, and is scored only after v0.80 has its own result.
- v0.80's log (Entry 7) announces another second use of the same answers, a check of a margin. This one is separate, and runs after that check.

## 3. What the older answers say

`scripts/tune_v1_47.py` repeats v0.80's situation: 12 grid questions, one run, three AI models, drawn 300 times in each of five categories. The older answers are free text, and v0.80 asks for five names. So everything is worked out twice: with every brand of our list that an answer names (4.1 on average), and with the first five of them only (3.5).

Average distance between predicted and seen share, in points, over brands that at least a tenth of our answers name:

| Predicted | Same price | Brand's average | Model | Same price, first five | Brand's average, first five | Model, first five |
|---|---|---|---|---|---|---|
| Our own wording, low price | 7.8 | 19.3 | 9.1 | 8.2 | 19.0 | 9.4 |
| Our own wording, ready to pay more | 8.0 | 17.8 | 8.9 | 7.8 | 17.4 | 9.0 |
| Low price, asked of three older AI models | 9.9 | 18.6 | 10.5 | 10.0 | 18.4 | 10.4 |
| Ready to pay more, asked of three older AI models | 10.4 | 20.5 | 11.9 | 10.4 | 19.8 | 12.0 |
| **Other writers, a low price (one question a category)** | 19.4 | 32.7 | 22.4 | 18.0 | 31.3 | 22.6 |
| Other writers, no word on price | 18.3 | 16.5 | 15.8 | 16.9 | 14.6 | 14.5 |

In the last row, "same price" is the average of our questions on a middle price.

1. **The simple split did best on every price row**, better than the model. That's why it is the main test. An earlier draft of this text had it the other way round (`DEVIATIONS.md`, Entry 1).
2. **It did better than the brand's average on the other writers' low price question in all five categories.** So the drafters expect CONFIRMED. Five questions are thin ground, and for buyers ready to pay more there's no question by another writer at all.
3. On questions with no word on price the split doesn't help. The brand's average did a little better.
4. **Counting only five names changes little.** Misses move by about two points or less. In the test itself our questions and the others' both ask for five names, so shares of five are predicted from shares of five. Only the figure for holding back and the margin come from free text. Holding back by 1 did best in both counts, out of eight values.

**The margin** comes from the first five names. Half width = 0.96 × √( p(1 − p) ), with p, the figure for the same price, kept between 0.1 and 0.9. It is meant to hold 90% of brands. For a brand named in half of the answers that's **48 points either way**. The number of questions isn't in it: in the older answers more questions didn't make the miss smaller.

## 4. The test answers and their traits

**Our own questions:** v0.80's grid (12 a category) and the 12 situations that Claude wrote. **The others':** the 12 questions a category written by GPT-6 Astra and the 12 by Gemini 4 Carbon.

**The rule for price, in words.**

- *Low price:* the person asks for low or limited cost ("on a tight budget", "affordable", "without spending a fortune", "modest budget").
- *Ready to pay more:* the person asks for the expensive end, or says that paying more or any price is fine ("luxury", "I can spend a little more", "money is no object").
- *Neither:* a middle price ("mid-range", "moderate budget"), as in the grid, whatever else the question says. Also a question in which somebody else pays, one that only mentions a fee or a price, and one that says what matters more than price.

*Sixty or more* (used by the model only): the person who will use it is in their sixties or older, retired, a senior or an elderly parent.

**How it was applied.** The grid's traits come from its fixed sentences. For the rest a program looks for words (`scripts/code_traits_v1_47.py`), with five exceptions printed there with their reasons. It never reads an answer. A separate session of Claude coded the 384 questions of the other makers by hand, from the questions and the names of the traits, before it saw the program's codes or word lists. It had read how many questions each price had in all. They agreed on 383 of 384 for low price, 383 of 384 for paying more and all 384 for age. The two differences were settled by writing the rule out: "mid-priced ... without spending a fortune" is a middle price, and a company that pays for the seat makes nobody ready to pay more. The result for all 768 questions, with their text, is in `prereg/traits_v1_47.csv`.

**Best, popular, critics.** Many questions use the word "best", and a third of our grid ends with "What are the best ... for me?". It always comes with a need or a price, and none of the 48 asks for the best of a category as such, for what's popular or for what critics say. So this study says nothing on such questions.

**The price groups.** In each category the others' questions on a low price (5 to 10, 116 in all) are one group, and those of buyers ready to pay more (1 to 5, 48 in all) another. A group counts from three questions on, in the others' set and in ours. With all answers in, low price counts in 16 categories and ready to pay more in 11.

**Brands.** A brand is judged if at least 10% of the answers to our own questions name it. Names are read by v0.80's own reader and joins. A brand that only the others' questions bring up isn't judged, by the model or by its rivals.

## 5. Tests

**Miss.** The distance between the predicted and the seen share, averaged over the judged brands of a group, then over the category's groups.

**Cut.** 1 − (sum of a figure's misses over categories) ÷ (sum of its rival's), and 0 if the rival never misses. The 95% interval leaves out one category at a time: with n categories and the n cuts that each leave one out, the standard error is the root of (n − 1)/n times the sum of their squared distances from their own mean, and the interval is the cut plus and minus Student's t with n − 1 degrees of freedom times this error.

| Test | CONFIRMED | FALSIFIED | Else |
|---|---|---|---|
| **MAIN `H_Same_Price`**: the figure for the same price against the brand's average | The interval of the cut is above 0.10, and that of the cut against the category's average is above 0 | The first interval is below 0.10, or the second below 0 | UNDETERMINED |
| SECOND `H_Model_Adds`: the model against the figure for the same price | Interval above 0 | Interval below 0 | UNDETERMINED |
| THIRD `H_Margin`: the margin of section 3, around the figure for the same price | Share of judged brands and groups inside it, by category; the interval of the mean over categories is above 0.80 | Interval below 0.80 | UNDETERMINED |

*Brand's average:* its share over all our 24 questions. *Category's average:* the mean of these averages over the judged brands, the same figure for every brand. A difference that equals the margin's half width is inside it.

**Why a tenth.** A smaller gain wouldn't pay for a second figure that has to be explained. It's a choice, made before any answer.

**The second test counts only if the first is CONFIRMED.** A model can beat the figure for the same price and still be worse than the brand's average (section 6).

**A figure for one brand.** We print the margin that would have held 90% of brands and groups. If it's over 20 points, every text says that the figure is too rough for one brand. We expect that. It is no test.

**Too little.** A question counts if all three models have a usable answer to it; an answer that names nobody is usable. A category needs 20 of our 24 questions and at least one price group. With fewer than 12 categories all three labels are UNDETERMINED. A category that v0.80 can't use is out here too. If v0.80 has no result or fewer than 14 usable categories, this study prints NO RESULT, and the test doesn't move to older answers. Figures equal to a bar count as on the wrong side of it. Shares are rounded to nine places before the 10% rule. No label uses a random draw. No correction for three tests.

**Printed beside, without a label.** The model against the brand's average; all 24 questions of the others, each with the figure of its own price; those with no word on price; each price group alone; without each model; each other maker alone; from the grid alone; every category; every brand.

## 6. What simpler AIs would do

Made-up AIs answer the 48 questions through their real traits, and the study's own rules read them (`scripts/made_up_v1_47.py`, 300 worlds a row, 40 brands a category, five names an answer). The size of every pull is assumed. In % of worlds: confirmed / undetermined / falsified.

| Made-up AI | Same price | Model adds | Margin holds | Miss: same price | Brand's average | Category's average | Model | Cut | Margin needed |
|---|---|---|---|---|---|---|---|---|---|
| fame alone | 0 / 0 / 100 | 50 / 50 / 0 | 100 / 0 / 0 | 10.0 | 7.6 | 23.9 | 9.5 | -0.31 | 22 |
| fame, and each question has its own answer | 0 / 0 / 100 | 86 / 14 / 0 | 100 / 0 / 0 | 18.2 | 14.2 | 17.4 | 17.0 | -0.28 | 39 |
| each writer moves the brands, price does nothing | 0 / 0 / 100 | 82 / 18 / 0 | 0 / 84 / 15 | 25.9 | 22.3 | 24.5 | 23.4 | -0.16 | 58 |
| price counts only in our own wording | 0 / 0 / 100 | 100 / 0 / 0 | 0 / 40 / 60 | 25.7 | 15.1 | 21.8 | 21.5 | -0.71 | 57 |
| price counts a third as much for other writers | 0 / 0 / 100 | 100 / 0 / 0 | 41 / 59 / 0 | 20.0 | 16.2 | 22.5 | 16.7 | -0.23 | 47 |
| price counts half as much for other writers | 0 / 70 / 30 | 100 / 0 / 0 | 95 / 5 / 0 | 17.7 | 17.8 | 23.5 | 15.2 | 0.00 | 42 |
| like the archive | 100 / 0 / 0 | 3 / 94 / 4 | 100 / 0 / 0 | 14.2 | 23.1 | 26.8 | 14.3 | 0.38 | 36 |
| like the archive, the others' questions are about a use | 88 / 12 / 0 | 23 / 77 / 0 | 100 / 0 / 0 | 15.4 | 20.8 | 23.1 | 14.8 | 0.26 | 37 |
| price counts half as much everywhere | 0 / 82 / 18 | 80 / 20 / 0 | 100 / 0 / 0 | 17.3 | 18.0 | 23.7 | 15.7 | 0.04 | 39 |
| price counts more | 100 / 0 / 0 | 0 / 8 / 92 | 100 / 0 / 0 | 11.3 | 27.1 | 29.6 | 13.2 | 0.58 | 32 |
| price decides only what the famous get | 0 / 2 / 98 | 91 / 9 / 0 | 100 / 0 / 0 | 18.0 | 16.3 | 20.5 | 16.1 | -0.11 | 39 |
| price counts, and little else | 100 / 0 / 0 | 0 / 0 / 100 | 100 / 0 / 0 | 5.5 | 34.0 | 37.3 | 10.1 | 0.84 | 18 |
| one AI of three follows the price | 0 / 1 / 99 | 94 / 6 / 0 | 100 / 0 / 0 | 17.0 | 15.3 | 21.1 | 15.1 | -0.11 | 37 |
| price counts in every second category only | 0 / 100 / 0 | 42 / 58 / 0 | 100 / 0 / 0 | 16.5 | 19.1 | 24.4 | 15.4 | 0.14 | 38 |
| names at random | 0 / 0 / 100 | 95 / 5 / 0 | 100 / 0 / 0 | 9.9 | 7.3 | 7.1 | 9.3 | -0.34 | 21 |

**What these rows teach.** No AI that goes by fame, by its own answer to each question, by chance or by the writer of the questions passes the main test: 0 of 300 worlds in each of those rows. Neither does one that reacts to price only in our own wording, which is why the test uses other writers. If price moves brands as in the older answers, the test says CONFIRMED in nearly all worlds. If it moves them half as much, or in half of the categories, the answer is mostly UNDETERMINED.

**FALSIFIED doesn't mean that price does nothing.** Four or five questions make a rough figure. If price counts a third as much in other people's words, or if only one AI of the three follows it, the average of all 24 questions does better. The result is about which figure to use.

**What it can't tell.** Why a brand goes up when money is tight. The AI may know its prices, or may only have read that it is cheap. A pass says that the pattern is there and carries over to other words.

**A single brand's figure is out of reach.** In every world in which price moves brands about as in the older answers, the margin needed is over 30 points. It falls under 20 only where price decides nearly everything.

**The interval.** In these rows it held the row's own mean cut in 93% to 100% of worlds.

## 7. What each ending means

| Ending | Text |
|---|---|
| CONFIRMED | Our own questions of the same price predict a brand's share on other writers' price questions clearly better than the brand's average does. |
| FALSIFIED | Our own questions of the same price take away less than a tenth of the miss of the brand's average, or do no better than one figure for all brands. |
| UNDETERMINED | The study can't say whether our own questions of the same price take away a tenth of the miss or more. |
| NO RESULT | v0.80 has no result, so this study has none. |

Beside CONFIRMED stands one of these:

- *Second test CONFIRMED:* a small model does better still.
- *Second test FALSIFIED:* a small model does worse, so the plain average is enough.
- *Second test UNDETERMINED:* a small model may do as well, so we use the plain average, the simpler one.

And one on the third test: the margin held / didn't hold / we can't tell.

**For a client.** *Confirmed:* two shares can be reported side by side, low price and ready to pay more, as a picture of the category, with the margin beside every brand. *Falsified or undetermined:* we don't offer shares by price. No ending supports a weighted score for a stated mix of buyers, because only price is tested.

## 8. Limits

1. Only price is tested. Need, occasion, the best, the popular and critics may work differently. More than half of the others' questions say nothing on price, and there the split isn't expected to help. That figure is printed beside the result.
2. AI models wrote all the questions. No real shopper's question is in them, and nobody knows the true mix.
3. The groups are small, some with three questions, so part of every miss is luck. It hits the model and its rivals alike and makes the cut look smaller.
4. The word lists were written by the drafter after reading the questions. A separate session coded the others' questions too (section 4), but it was the same AI model, and no person coded them.
5. Five names an answer, three models, search off, US English, a few days of December 2026.
6. The older answers behind the margin are free text, cut to the first five names that are on our lists. An AI asked for five names may choose others, so the margin may not fit. The main test doesn't use it.
7. Two of the three makers' models wrote questions that they also answer. Claude wrote our own questions and answers them too.
8. Ready to pay more has three or more questions in only 11 of 16 categories, so the result leans on low price. Each price is printed alone.

## 9. Order of events

Lock before v0.80's first call. The scoring waits until v0.80's own result is on origin, its second scoring program agrees, and its side reading and the check of its Entry 7 have run. Then one run of `score_v1_47.py`, and `score2_v1_47.py`, a second program. If they differ, nothing is published until the cause is found and written in `DEVIATIONS.md`. Whatever comes out is published. The scorer prints no order of brands.

If this can't be locked before v0.80's first call, the study stops.

**One of a group of studies.** On December 25, 2026 we began a group of twelve studies that make no new calls: v0.91 to v0.98 and v1.45 to v1.48. They use answers that the program had collected or was about to collect, and many of them use the same ones. This is one of them. Each has one main question and one rule for its result, fixed before the answers of its test were read for that question. A public register lists all twelve with their question and state: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`. We will report every one, whatever it shows, including those that were stopped before a result and those that were joined with another.

We don't correct the results for the number of studies, because each has a question of its own and none of them speaks for the group. The more questions we ask, the more likely it is that one gets a yes by luck. In made-up answers where there is nothing to find, this study says yes in 0% of cases (0 of 300 worlds in each row where price does nothing in other writers' words, section 6). The register adds these figures up over the group, which gives the number of false yeses to expect if none of the twelve had anything to find. Any text that quotes this result says that it is one of twelve and gives the address of the register.

Studies that share answers also share their accidents: an odd week or a habit of the three models can move several of them at once. So two of them that agree don't count as two independent confirmations.

The test uses the answers of v0.80. This text was public before the first of them was collected. We score it after v0.80's own result is public and its second scoring program agrees, once, with v0.80's reader and its joins of spellings as published. If v0.80 has no result, neither does this study.

## 10. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. The ties with brands are listed in v0.80's registration, section 8. The makers of the three AI models have ties with the group too: Samsung Electronics is an investor in Anthropic, Google's owner is one of its largest customers, and Samsung SDS resells Claude and ChatGPT Enterprise. The same section gives the details.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. CONFIRMED would help sell shares by price.

**No early use.** No figure of this study goes to a client or into a sales text before the paper and the full table are public.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the word lists, the scorers and the tests. A separate session of the same model reviewed the kit before the lock, coded the questions again, wrote the second scorer from the text and changed the main test (`DEVIATIONS.md`, Entry 1). Claude Fable 5.2, from the same vendor, gives a third of the answers.

The author takes responsibility for the publication.

**Change log.** r1, December 25, 2026: first full text. r2, the same day, after a separate review: the figure for the same price is the main test, the model the second; the rule for price in words; five names; what happens if v0.80 has no result.
