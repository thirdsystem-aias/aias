# AIAS™ Presence Measurement Protocol: Pre-Registration v0.94. Does each AI have house favorites, and do they repeat on other questions?

**Draft r1 of December 25, 2026, before the lock.** The answers that decide this study don't exist yet. They come from v0.80, whose questions are locked and public. This study adds no question, calls no model and costs nothing.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | When one AI names a brand far more often than two others do, does it still do so on other questions? |
| Data | v0.80's answers: 16 consumer categories, 48 questions each in four sets by different writers, three AIs, five names an answer, web search off |
| Main figure | How many points of lead are left in the two question sets that weren't used to find the favorite |
| Bar | 10 points, set here. A lead is found at 20 |
| Two further rules | When a lead that lasts may be called a favorite (section 4, step 6), and the other side: does an AI that names a brand far less than both others keep doing so (step 7) |
| Lock | Tag `v0.94-prereg-r1` on origin, a deposit at OSF `ec6wh`, folder `v94`, and an anchor file, all before the first call of v0.80. The scorer refuses to run without them, and before v0.80 has its own result |

## 1. Why

A brand manager who sees that the three AIs treat the brand differently wants to know which AI to work on first. That advice only makes sense if the difference lasts. If it comes from the few questions somebody asked, the next set of questions points at another AI.

Three things can look like a favorite. **Luck** is the first: with three AIs, dozens of brands and few questions, some gaps are large by accident, and whoever looks for the largest finds them. **The questions** are the second: an AI may like a brand in the answers to one writer's questions only. **A habit of the AI** is the third, and the only one worth acting on.

A habit can be of two kinds. The AI may like the brand more than the others do. Or it may keep to a few famous names, and then it leads with every one of them. Both last, and a manager may act on both. Only the first is a favorite, so we have a rule for that word.

v0.80 will print, in each category, the brand that one AI names far more than the others, without a verdict. This study tests whether such leads last. It doesn't touch v0.80's main question, which is whether the number one stays the same, nor its second one, which is whether the AIs share a number one.

## 2. What has been seen

| Who | What was seen |
|---|---|
| Everybody | v0.80's questions, categories and rules. No answer: the collection opens on December 26, 2026 (UTC) |
| Everybody | v0.75's answers of December 23 and 24: the same three AIs, in skincare, makeup, premium spirits, hotels and car insurance, with other questions and free answers |
| The AI session that wrote this text | The published codes of v0.75, brands on our lists only. It used them to choose the cuts of 20 and 10 points and nothing else |
| The AI session that reviewed it | The same codes, for the forecast below (`review/expected_from_v0_75.py`). It added the rule for the word favorite and the other side, and changed no cut |

**What v0.75 shows.** With 18 questions to find and 18 others to test, about two brands a category were found at 20 points in one run. Of a lead of 28 points in skincare, 17 were left. In car insurance 21 of 29 were left, and in makeup, hotels and spirits 2 to 7 of about 24. Over all 36 questions and three runs, no brand of our lists led by 30 points. So big leads are rare among the brands we follow, and we expect a small effect with large differences between categories.

**What we expect, in figures.** We drew 16 categories again and again from those five, with random weights, because five say little about sixteen. The word came out CAN'T TELL in 69% of the draws, THEY REPEAT in 27% and THEY DON'T REPEAT in 4%. For the other side (step 7) it was 51%, 49% and 0%. So no answer is certain beforehand, CAN'T TELL is the likeliest, and a no would surprise us. The forecast is weak: v0.75's answers were free, and its categories and questions differ from v0.80's.

**Named beforehand.** In v0.75's 36 questions, seven brands led by 15 points or more in a category that v0.80 also asks about. The study prints what happens to them:

| AI | Brand (lead in v0.75, points) |
|---|---|
| GPT-6 Astra | Eucerin (29), Cetaphil (18) |
| Claude Fable 5.2 | La Roche-Posay (18) |
| Gemini 4 Carbon | Allstate (28), Nationwide (28), Travelers (25), Progressive (16) |

## 3. Data

v0.80's codes, as its locked reader makes them and with the spellings that v0.80 joins, at a commit of its public branch that also holds its result. Nothing is read again. A question counts if all three AIs answered it. A category leaves if v0.80 couldn't use it, or if one of its four sets keeps fewer than 10 of its 12 questions. Every brand that an answer names can be found: v0.80 has no fixed list.

The six older questions that v0.80 repeats in four categories aren't used.

If v0.80 has fewer than 14 usable categories, it has no result. Then the word here is NO RESULT, and we don't move the test to older answers.

## 4. The test

1. An AI's **lead** with a brand is the share of its answers that name the brand, less the higher share of the two other AIs. In a group of question sets, each set counts alike.
2. The four sets are split into two and two, in all six ways. Two sets find: every brand and AI with a lead of **20 points or more** is a find.
3. The other two sets test: the lead of the same AI with the same brand is measured again there. The sets that test took no part in the finding, so luck can't help.
4. A category's figure is the average of the leads left, over all its finds in the six splits. A brand found in several splits counts each time. A category with fewer than three finds leaves.
5. The main figure is the average over categories, with a 95% interval from Student's t over categories. The table below turns it into a word.
6. **May we say favorite?** For each find we look, in the two sets that test, at the brand's place in each AI's own order. We ask whether the AI that leads places it higher than both others do (a tie in place is no). An AI that keeps to famous names has the same order as the others, so it passes only by luck, about one time in three. The word favorite is used only if the main word is THEY REPEAT and the whole interval of this share, over the same categories, is above one half. Otherwise we write that the leads last and that an AI with a narrow list would give the same.
7. **The other side.** A find is now a brand that an AI names at least 20 points less than *both* others do. The gap that is left is measured in the other two sets, with the same steps, the same three-find rule, the same bar and the same words. The advice "look at this AI first" rests on this figure and on no other. Without it, the main figure can't carry that advice: made-up AIs with lasting leads and no lasting gaps exist, and the reverse (section 6).

| Word | Rule |
|---|---|
| **THEY REPEAT** | The whole interval is at or above 10 points |
| **THEY DON'T REPEAT** | The whole interval is below 10 points |
| **CAN'T TELL** | Anything else, or fewer than 8 categories |

**Why 10 points.** It's half of the lead that makes a find. An AI that names a brand less than one time in ten more often than the others is no reason to work on it first. It's a judgment.

If leads are so rare that fewer than 8 categories have three finds, the word is CAN'T TELL, and the text says that there were too few leads to test. That would be news too.

## 5. Printed beside it, with no word

- How many of the finds are still 10 points ahead in the other sets, and how many are ahead at all: how often the tip would have been right, and how many different brands the finds stand for. For the other side, how many are still 10 points behind, and behind at all.
- The same by AI, with the share placed higher in its own order.
- The leads left against the average of the two others. The main figure takes the higher of the two, which luck pushes up, so it runs a little low: about 5 points when nothing is there (section 6). This one runs neither way.
- The finds that were tested on questions that the AI's own maker didn't write.
- **How narrow each AI is**: the number of different brands it names in a category, and the share of its names that goes to its five most named. An AI that keeps to a few famous names will lead with them everywhere.
- The leads by name: 20 points or more ahead over all 48 questions, and ahead in each of the four sets, with the three shares. With no habits at all, such names hardly come up by luck: 0.4 on average in a made-up study of 16 categories. The same list for the brands that one AI names 20 points less than both others.
- The seven brands of section 2.

## 6. What the test can tell

Made-up AIs that name five of 40 brands, 48 questions, 16 categories, through the study's own functions, 200 studies a line. The words, the right to say favorite and the other side are times in 100.

| Made-up AIs | Finds a category and split | Points left | Tip right, % | Repeat | Can't tell | Don't repeat | Higher in its own order, % | May be called favorites | Other side: repeat / can't tell / don't |
|---|---|---|---|---|---|---|---|---|---|
| Only fame and luck | 0.6 | -4.5 | 7 | 0 | 3 | 97 | 26 | 0 | 0 / 59 / 41 |
| Only fame, more luck | 0.9 | -4.7 | 7 | 0 | 0 | 100 | 29 | 0 | 0 / 49 / 51 |
| Habits that change with the writer of the questions | 4.3 | -7.5 | 15 | 0 | 0 | 100 | 29 | 0 | 0 / 0 / 100 |
| Weak habits on every brand | 2.0 | 6.9 | 42 | 0 | 63 | 37 | 59 | 0 | 0 / 59 / 41 |
| Middling habits on every brand | 4.3 | 16.8 | 66 | 98 | 2 | 0 | 78 | 98 | 62 / 38 / 0 |
| Strong habits on every brand | 8.3 | 27.6 | 81 | 100 | 0 | 0 | 90 | 100 | 100 / 0 / 0 |
| Middling habits, half of them tied to the writer | 3.5 | 6.0 | 40 | 0 | 35 | 65 | 56 | 0 | 0 / 37 / 63 |
| Few brands with a strong habit | 2.0 | 25.2 | 66 | 79 | 21 | 0 | 69 | 69 | 0 / 88 / 12 |
| No habits, one AI answers with more luck | 1.4 | -0.7 | 15 | 0 | 0 | 100 | 31 | 0 | 100 / 0 / 0 |
| No habits, one AI keeps to the famous | 2.6 | 16.1 | 68 | 94 | 6 | 0 | 24 | 0 | 0 / 2 / 98 |
| No habits, one AI keeps to the famous even more | 4.5 | 30.5 | 84 | 100 | 0 | 0 | 33 | 0 | 0 / 0 / 100 |
| No habits, one AI looks past the famous | 1.1 | -2.1 | 12 | 0 | 0 | 100 | 27 | 0 | 62 / 38 / 0 |
| Strong habits in half of the categories, only fame in the others | 4.5 | 15.3 | 76 | 7 | 93 | 0 | 66 | 6 | 16 / 84 / 0 |

**Reading.** On the leads, luck and the writer of the questions never gave THEY REPEAT (0 of 200 studies in each line). Middling habits nearly always did. Weak ones stay unclear by design.

**Fame gives THEY REPEAT too.** If one AI simply keeps to famous names, its leads last, and the test says so in 94% of studies. For a manager that is still a lasting lead. It isn't a favorite, and the rule of step 6 kept the word out in all of those studies, and in all where the AI kept to the famous even more. When every brand had a middling habit or more, the rule let the word through in 98% or more.

**One side doesn't tell the other.** The AI that keeps to the famous has leads that last and gaps that don't. The AI that looks past the famous has gaps that last in 62% of studies and leads that never do. An AI whose answers scatter more has the same gaps, in 100% of studies. So each side has its own word, and a gap that lasts needn't mean that the AI dislikes a brand.

**Looking for the largest.** A find is chosen because it's large, so part of it is luck, and it shrinks when measured again. The sets that test had no part in the choice, so this can't turn luck into a yes. It can't make a no too easy by itself either, since the figure is what is left and not what was lost. What does lean toward no is the higher of two others, by up to about 5 points. The interval held the true average in 92% to 100% of studies, line by line.

## 7. What each result means

| Word on the leads | For a brand manager | For our reports |
|---|---|---|
| THEY REPEAT | If one AI names you far more than both others in one set of questions, it probably does so on other questions. The table has the names | A lead of 20 points over 24 questions may be shown as lasting, with the share of tips that came out right. It is called a favorite only under step 6 |
| THEY DON'T REPEAT | Such a lead mostly shrinks to under 10 points with other questions. Don't build on it | Leads of one AI are shown with a warning |
| CAN'T TELL | No advice either way | As above |

| Word on the other side | For a brand manager | For our reports |
|---|---|---|
| THEY REPEAT | An AI that names you far less than both others probably does so on other questions too. If you work on one AI first, that one is a sound choice | We may say which AI to look at first, with the share of tips that came out right |
| THEY DON'T REPEAT | Don't pick an AI to work on because of one set of questions | Nobody is told which AI to work on |
| CAN'T TELL | No advice either way | As above |

**What no result can say.** Why an AI has a favorite, how to become one, whether work on an AI changes what it names, or that naming leads to sales. Or that a maker favors a brand on purpose.

## 8. Limits

1. Three AIs, one week, US English, through the developer services, search off. The apps that people use may differ.
2. Five names an answer. A brand that one AI always puts sixth has a share of zero, and a small difference in liking can look large.
3. All questions come from AI models or from a rule built on an AI model's words.
4. The six splits use the same answers in turn. That steadies a category's figure. The interval rests on the categories, 16 at most, which v0.80's author picked.
5. The categories count alike, whether they have three finds or thirty.
6. Each question is asked once. A lead over 24 questions moves by about 10 points through luck alone, which is why the finds are tested on other questions.

## 9. Order of events

1. A separate session reviews this text and the scripts, on made-up answers and v0.75's published codes.
2. Manifest, tag on origin, deposit, anchor, before the first call of v0.80. If that isn't done in time, the study isn't locked under this text, because the answers would exist.
3. v0.80 is collected and scored under its own registration.
4. When v0.80's result is public, its second scoring program agrees with it, and the side reading and the check of its Entry 7 have run: one run of `score_v0_94.py` with the commit of v0.80's result, then `score2_v0_94.py`, a second scorer in exact fractions that has to give the same words and figures. Its main test was written from this text alone. The scorer refuses to run if the anchor is later than v0.80's first call. `LOCK_STEPS.md` has the commands.

Whatever comes out is published. A change after the lock is a dated entry in `DEVIATIONS.md`. v0.80's promise on early use covers this study: no figure goes to a client or into a sales text before v0.80's table and answers are public.

## 10. One of a group of studies

On December 25, 2026 we began a group of twelve studies that make no new calls: v0.91 to v0.98 and v1.45 to v1.48. They use answers that the program had collected or was about to collect, and many of them use the same ones. This is one of them. Each has one main question and one rule for its result, fixed before the answers of its test were read for that question. A public register lists all twelve with their question and state: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`. We will report every one, whatever it shows, including those that were stopped before a result and those that were joined with another.

We don't correct the results for the number of studies, because each has a question of its own and none of them speaks for the group. The more questions we ask, the more likely it is that one gets a yes by luck. In made-up answers where there is nothing to find, this study says yes in 0% of cases (only fame and luck, 200 studies), for the leads and for the other side. If one AI keeps to famous names, it says yes on the leads in 94%. That is a lasting lead, and the rule of section 4, step 6, keeps the word favorite out of it. The register adds these figures up over the group, which gives the number of false yeses to expect if none of the twelve had anything to find. Any text that quotes this result says that it is one of twelve and gives the address of the register.

Studies that share answers also share their accidents: an odd week or a habit of the three models can move several of them at once. So two of them that agree don't count as two independent confirmations.

The test uses the answers of v0.80. This text was public before the first of them was collected. We score it after v0.80's own result is public and its second scoring program agrees, once, with v0.80's reader and its joins of spellings as published. If v0.80 has no result, neither does this study.

## 11. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. v0.80's registration lists the ties found, in its section 8 and in `osf/v80/prereg/ties_v0_80.csv`. Of the seven brands of section 2, that list marks Eucerin, Cetaphil and Nationwide. All three makers of the measured models are tied to the group in some way: Samsung Electronics is an investor in Anthropic, Alphabet is one of its large customers, and Samsung SDS resells Claude and ChatGPT Enterprise. No model is flagged for that reason.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A result of THEY REPEAT, on either side, would help sell advice by AI.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. Brand names identify the brands. No figure is a statement about a company or its products.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the scripts, both scorers and the tests. Claude Fable 5.2, from the same vendor, gives a third of the answers.

The author takes responsibility for the publication.
