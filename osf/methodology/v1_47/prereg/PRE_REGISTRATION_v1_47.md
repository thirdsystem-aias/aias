# AIAS™ Methodology: Pre-Registration v1.47 (a score for a stated mix of questions): can a brand's share under new questions be predicted from what the questions ask for?

**Draft r1 of 2026-12-25, before the lock.** The study it takes its test answers from, v0.80, hasn't asked its first question.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Take how often three AI models name a brand on our own questions, and what each question asks for. Can that predict the brand's share on other people's questions about price better than the brand's average does? |
| Chosen on | Answers of v0.75, v1.44, v1.28 and v1.29, all public and seen before |
| Tested on | Answers of v0.80, which don't exist yet: 16 categories, our 24 questions to fit on, 24 questions by two other makers' models to predict |
| Bar | The model has to take away more than a tenth of the average's miss, and beat the category's average |
| Cost | None. No model is asked anything for this study |
| Lock | Tag `v1.47-prereg-r1` on origin, then a deposit at OSF `ec6wh`, folder `methodology/v1_47`, before v0.80's first call |

---

## 0. In plain words

A brand's share in AI answers depends on what people ask. In v0.75 a typical brand moved 21 points when somebody else wrote the questions. A client could reasonably ask: "What is our share among buyers who watch their money, and among buyers ready to pay more?"

One way to answer is a small model. Each brand has a level, and each thing a question asks for adds or takes away something for that brand. With these parts one could work out a share for any stated mix of questions, the way a poll is weighted to the population.

We test that idea on questions that others wrote and on answers that nobody has. If the model wins clearly, the idea stays alive. If it doesn't, we drop it and say so. We also test whether a model is needed at all: it may be enough to average our own questions of the same kind.

## 1. The model, on one page

> share of brand b on question q = level of b + the parts of b for what q asks for

There are six things a question can ask for (traits), each yes or no: a low price; ready to pay more; a name to trust; found in any state; unlike what others pick; a buyer of sixty or more.

The levels and parts are found by least squares over our questions, category by category and brand by brand. The parts are held back: the sum of their squares, times 1, is added to what is minimized. The level isn't held back. So a part that rests on few questions shrinks toward zero. **The share on a set of questions is the mean over its questions, each kept between 0 and 1.**

A question's share is the mean of the three models' answers (named or not). All three answer every question that counts, so a model's habits are the same on both sides, and the model needs no term for them.

**Left out on purpose.** Being in a hurry, having been let down and being in one's thirties: in v0.75 they moved brands little or no more than chance would. Asking for the best, for what's popular or for what critics say: those questions are in the six of today, and v0.80 has none among its 48.

## 2. What has been seen, and what hasn't

- **Seen:** all answers of v0.75, v1.44, v1.28 and v1.29, by the drafter and by earlier sessions. The traits, the figure 1 for holding back, and the margin were chosen on them (section 3).
- **Read:** v0.80's public questions, before the word lists of section 4 were written. They were written to fit these questions. No answer to them existed.
- **Not seen by anybody:** v0.80's answers. Its first call is planned for December 26, 2026, 00:05 US Central. This text has to be locked before.
- v0.80 has its own main question, whether the number one stays when another writer asks. This study doesn't answer it, prints no first brand, and is scored only after v0.80 has its own result.
- v0.80's log (Entry 7) announces another second use of the same answers, a check of a margin. This one is separate.

## 3. What the older answers say

`scripts/tune_v1_47.py` repeats v0.80's situation: 12 grid questions, one run, three models, drawn 300 times in each of five categories. Average distance between predicted and seen share, in points, over brands that at least a tenth of the fitted answers name:

| Predicted | Brand's average | Model |
|---|---|---|
| Grid questions on a low price, same words | 19.3 | 9.1 |
| Grid questions, ready to pay more, same words | 17.8 | 8.9 |
| The same two, asked of three older AI models | 18.6 and 20.5 | 10.5 and 11.9 |
| **Other writers, a low price (one question a category)** | **31.8** | **21.7** |
| Other writers, none of the six traits | 16.2 | 15.4 |

Three things follow. Price moves brands a lot, and part of that carries over to other people's words. On questions with none of the traits the model adds next to nothing. And **the plain average of our own questions on a low price missed by 19.1 points on the other writers' low price questions, less than the model.** So a simple rule may do the same work, and section 5 tests it.

Holding back by 1 did best of eight values, and 0.5 to 2 are close (`prereg/tuning_v1_47.json`).

**The margin** comes from the same answers. Half width = 1.658 × √( p(1 − p) × (0.287 + 0.078 ÷ questions) ), with p kept between 0.1 and 0.9. It is meant to hold 90% of brands. For a brand named in half of the answers that's **about 45 points either way**. More questions hardly help, because most of the miss comes from who writes them.

## 4. The test answers and their traits

**Fitted on:** v0.80's grid (12 questions a category) and the 12 situations that Claude wrote. **Predicted:** the 12 questions a category written by GPT-6 Astra and the 12 by Gemini 4 Carbon.

**Traits.** The grid's come from its fixed sentences. Of the 12 situations, one says that money is tight and one is about a father of 74. For the other makers' questions a program looks for words on price and age (`scripts/code_traits_v1_47.py`), with five exceptions printed there with their reasons. It never reads an answer. The result for all 768 questions, with their text, is in `prereg/traits_v1_47.csv`. The other three traits aren't coded there: hardly any of those questions asks for them.

**The two stated mixes.** In each category the others' questions on a low price (5 to 10, 117 in all) are one group, and those of buyers ready to pay more (1 to 5, 48 in all) another. A group counts from three questions on. Price is the only trait that the others' questions mention often enough to be tested.

**Brands.** A brand is judged if at least 10% of the answers to our own questions name it. Names are read by v0.80's own reader and joins. A brand that only the others' questions bring up isn't judged, by the model or by its rivals.

## 5. Tests

**Miss.** The distance between the predicted and the seen share, averaged over the judged brands of a group, then over the category's groups.

**Cut.** 1 − (sum of the model's misses over categories) ÷ (sum of the rival's). The 95% interval leaves out one category at a time: with n categories and the n cuts that each leave one out, the standard error is the root of (n − 1)/n times the sum of their squared distances from their own mean, and the interval is the cut plus and minus Student's t with n − 1 degrees of freedom times this error.

| Test | CONFIRMED | FALSIFIED | Else |
|---|---|---|---|
| **MAIN `H_Traits_Help`** | The interval of the cut against the brand's average is above 0.10, and that of the cut against the category's average is above 0 | The first interval is below 0.10, or the second below 0 | UNDETERMINED |
| SECOND `H_Beats_Same_Kind`: a model is needed. Rival: the plain average of our own questions of the same kind (low price for low price, pay more for pay more) | Interval above 0 | Interval below 0 | UNDETERMINED |
| THIRD `H_Margin`: the margin of section 3 holds | Share of judged brands and groups inside it, by category; the interval of the mean over categories is above 0.80 | Interval below 0.80 | UNDETERMINED |

*Brand's average:* its share over all our 24 questions. *Category's average:* the mean of these averages over the judged brands, the same figure for every brand.

**Why a tenth.** A smaller gain wouldn't pay for a model that has to be explained. It's a choice, made before any answer.

**The second test counts only if the first is CONFIRMED.** A model can beat the plain average of a kind and still be worse than the brand's average (section 6).

**A figure for one brand.** We print the margin that would have held 90% of brands and groups. If it's over 20 points, every text says that the prediction is too rough for one brand's figure. We expect that. It is no test.

**Too little.** A category needs 20 of our 24 questions answered by all three models. With fewer than 12 categories all three labels are UNDETERMINED. Figures equal to a bar count as on the wrong side of it. Shares are rounded to nine places before the 10% rule. No label uses a random draw. No correction for three tests.

**Printed beside, without a label.** All 24 questions of the others as they are; those with no word on price; each price group alone; without each model; each other maker alone; fitted on the grid alone; every category; every brand.

## 6. What simpler AIs would do

Made-up AIs answer the 48 questions through their real traits, and the study's own rules read them (`scripts/made_up_v1_47.py`, 300 worlds a row, 40 brands a category, five names an answer). The size of every pull is assumed. In % of worlds: confirmed / undetermined / falsified.

| Made-up AI | Traits help | Beats same kind | Margin holds | Miss: model | Brand's average | Category's average | Same kind | Cut | Margin needed |
|---|---|---|---|---|---|---|---|---|---|
| fame alone | 0 / 0 / 100 | 50 / 50 / 0 | 100 / 0 / 0 | 9.5 | 7.6 | 23.9 | 10.0 | -0.25 | 21 |
| fame, and each question has its own answer | 0 / 0 / 100 | 82 / 18 / 0 | 100 / 0 / 0 | 16.9 | 14.2 | 17.4 | 18.1 | -0.19 | 36 |
| each writer moves the brands, price does nothing | 0 / 0 / 100 | 82 / 18 / 0 | 34 / 66 / 0 | 23.4 | 22.4 | 24.5 | 26.0 | -0.05 | 48 |
| price counts only in our own wording | 0 / 0 / 100 | 100 / 0 / 0 | 13 / 87 / 0 | 21.6 | 15.0 | 21.8 | 25.7 | -0.43 | 48 |
| price counts a third as much for other writers | 0 / 26 / 74 | 100 / 0 / 0 | 99 / 1 / 0 | 16.7 | 16.2 | 22.5 | 20.0 | -0.04 | 38 |
| price counts half as much for other writers | 18 / 82 / 0 | 100 / 0 / 0 | 100 / 0 / 0 | 15.2 | 17.8 | 23.5 | 17.7 | 0.14 | 35 |
| like the archive | 100 / 0 / 0 | 3 / 95 / 2 | 100 / 0 / 0 | 14.3 | 23.0 | 26.8 | 14.2 | 0.38 | 32 |
| like the archive, the others' questions are about a use | 100 / 0 / 0 | 24 / 76 / 0 | 100 / 0 / 0 | 14.8 | 20.8 | 23.1 | 15.4 | 0.29 | 33 |
| price counts half as much everywhere | 13 / 86 / 0 | 80 / 20 / 0 | 100 / 0 / 0 | 15.7 | 18.0 | 23.6 | 17.3 | 0.13 | 34 |
| price counts more | 100 / 0 / 0 | 0 / 10 / 90 | 100 / 0 / 0 | 13.2 | 27.1 | 29.7 | 11.3 | 0.51 | 31 |
| price decides only what the famous get | 0 / 33 / 67 | 92 / 8 / 0 | 100 / 0 / 0 | 16.0 | 16.2 | 20.5 | 17.9 | 0.01 | 34 |
| price counts, and little else | 100 / 0 / 0 | 0 / 0 / 100 | 100 / 0 / 0 | 10.1 | 34.0 | 37.3 | 5.5 | 0.70 | 23 |
| one AI of three follows the price | 0 / 27 / 73 | 94 / 6 / 0 | 100 / 0 / 0 | 15.1 | 15.2 | 21.1 | 17.0 | 0.01 | 32 |
| names at random | 0 / 0 / 100 | 96 / 4 / 0 | 100 / 0 / 0 | 9.3 | 7.3 | 7.1 | 9.9 | -0.27 | 19 |

**What these rows teach.** No AI that goes by fame, by its own answer to each question, or by the writer of the questions passes the main test. Neither does one that reacts to price only in our own wording: that's why the test uses other writers. If price moves brands as in the older answers, the test says CONFIRMED in nearly all worlds. If it moves them half as much, mostly UNDETERMINED.

**What it can't tell.** Why a brand goes up when money is tight. The AI may know its prices, or may only have read that it is cheap. A pass says that the pattern is there and carries over to other words.

**A single brand's figure is out of reach.** In no world in which price moves brands was the needed margin 20 points or less on average. Even where price decides nearly everything it was 23.

## 7. What each ending means

| Ending | Text |
|---|---|
| CONFIRMED | Knowing what a question asks for makes a brand's share on other people's questions clearly easier to predict than its average does. |
| FALSIFIED | Knowing what a question asks for takes away less than a tenth of the miss, or doesn't beat the category's average. The idea is dropped. |
| UNDETERMINED | The study can't say whether knowing what a question asks for takes away a tenth of the miss or more. |

Beside CONFIRMED stands one of these:

- *Second test CONFIRMED:* the model also beats the plain average of our own questions of the same kind.
- *Second test FALSIFIED:* the plain average of our own questions of the same kind does better, so no model is needed.
- *Second test UNDETERMINED:* the plain average of our own questions of the same kind may do as well, so we use that, the simpler one.

And one on the third test: the margin held / didn't hold / we can't tell.

**For a client.** *Confirmed:* shares can be reported by kind of question, such as low price and ready to pay more, as a picture of the category, with the margin beside every brand. *Falsified or undetermined:* we don't offer a score for a stated mix. In every case a weighted score hides more than two shares side by side.

## 8. Limits

1. Only price is tested. Need, occasion and critics may work differently. More than half of the others' questions say nothing on price, so on all 24 together the model may add little, whatever the main test says. That figure is printed beside it.
2. AI models wrote all the questions. No real shopper's question is in them, and nobody knows the true mix.
3. The groups are small, some with three questions, so part of every miss is luck. It hits the model and its rivals alike and makes the cut look smaller.
4. The word lists were written by the drafter after reading the questions. No second person or session coded them.
5. Five names an answer, three models, search off, US English, a few days of December 2026.
6. The older answers used to choose the model are free answers; v0.80 asks for five names. The margin may not fit.
7. Two of the three makers' models wrote questions that they also answer.

## 9. Order of events

Lock before v0.80's first call. After v0.80's own result is public: one run of `score_v1_47.py`, then `score2_v1_47.py`, a second program in plain Python. If they differ, nothing is published until the cause is found and written in `DEVIATIONS.md`. Whatever comes out is published. If this can't be locked before v0.80's first call, `DEVIATIONS.md` says when it was, and every text repeats it.

## 10. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. The ties with brands and with the makers of the three models are listed in v0.80's registration, section 8.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. CONFIRMED would help sell a score by kind of question.

**No early use.** No figure of this study goes to a client or into a sales text before the paper and the full table are public.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the word lists, both scorers and the tests, in one session. Claude Fable 5.2, from the same vendor, gives a third of the answers.

The author takes responsibility for the publication.

**Change log.** r1, December 25, 2026: first full text.
