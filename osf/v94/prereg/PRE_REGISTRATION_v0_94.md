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
| Bar | 10 points, set here. A favorite is found at 20 |
| Lock | Tag `v0.94-prereg-r1` on origin, a deposit at OSF `ec6wh`, folder `v94`, and an anchor file, all before the first call of v0.80. The scorer refuses to run without them, and before v0.80 has its own result |

## 1. Why

A brand manager who sees that one AI names the brand and two don't wants to know which AI to work on first. The advice only makes sense if the difference lasts. If it comes from the few questions somebody asked, the next set of questions points at another AI.

Three things can look like a favorite. **Luck** is the first: with three AIs, dozens of brands and few questions, some gaps are large by accident, and whoever looks for the largest finds them. **The questions** are the second: an AI may like a brand in the answers to one writer's questions only. **A habit of the AI** is the third, and the only one worth acting on.

v0.80 will print, in each category, the brand that one AI names far more than the others, without a verdict. This study tests whether such leads last. It doesn't touch v0.80's main question, which is whether the number one stays the same, nor its second one, which is whether the AIs share a number one.

## 2. What has been seen

| Who | What was seen |
|---|---|
| Everybody | v0.80's questions, categories and rules. No answer: the collection opens on December 26, 2026 (UTC) |
| Everybody | v0.75's answers of December 23 and 24: the same three AIs, in skincare, makeup, premium spirits, hotels and car insurance, with other questions and free answers |
| The AI session that wrote this text | The published codes of v0.75, brands on our lists only. It used them to choose the cuts of 20 and 10 points and nothing else |

**What v0.75 shows.** With 18 questions to find and 18 others to test, about two brands a category were found at 20 points in one run. Of a lead of 28 points in skincare, 17 were left. In car insurance 20 of 29 were left, and in makeup, hotels and spirits 3 to 8 of about 24. Over all 36 questions and three runs, no brand of our lists led by 30 points. So big favorites are rare among the brands we follow, and we expect a small effect with large differences between categories.

**Named beforehand.** In v0.75's 36 questions, seven brands led by 15 points or more in a category that v0.80 also asks about. The study prints what happens to them:

| AI | Brand (lead in v0.75, points) |
|---|---|
| GPT-6 Astra | Eucerin (29), Cetaphil (18) |
| Claude Fable 5.2 | La Roche-Posay (18) |
| Gemini 4 Carbon | Allstate (28), Nationwide (28), Travelers (25), Progressive (16) |

## 3. Data

v0.80's codes, as its locked reader makes them and with the spellings that v0.80 joins, at a commit of its public branch that also holds its result. Nothing is read again. A question counts if all three AIs answered it. A category leaves if one of its four sets keeps fewer than 10 of its 12 questions. Every brand that an answer names can be a favorite: v0.80 has no fixed list.

The six older questions that v0.80 repeats in four categories aren't used.

## 4. The test

1. An AI's **lead** with a brand is the share of its answers that name the brand, less the higher share of the two other AIs. In a group of question sets, each set counts alike.
2. The four sets are split into two and two, in all six ways. Two sets find: every brand and AI with a lead of **20 points or more** is a find.
3. The other two sets test: the lead of the same AI with the same brand is measured again there. The sets that test took no part in the finding, so luck can't help.
4. A category's figure is the average of the leads left, over all its finds in the six splits. A category with fewer than three finds leaves.
5. The main figure is the average over categories, with a 95% interval from Student's t over categories.

| Word | Rule |
|---|---|
| **THEY REPEAT** | The whole interval is at or above 10 points |
| **THEY DON'T REPEAT** | The whole interval is below 10 points |
| **CAN'T TELL** | Anything else, or fewer than 8 categories |

**Why 10 points.** It's half of the lead that makes a find. An AI that names a brand less than one time in ten more often than the others is no reason to work on it first. It's a judgment.

If favorites are so rare that fewer than 8 categories have three finds, the word is CAN'T TELL, and the text says that there were too few favorites to test. That would be news too.

## 5. Printed beside it, with no word

- How many of the finds are still 10 points ahead in the other sets, and how many are ahead at all: how often the tip would have been right.
- The same by AI.
- The finds that were tested on questions that the AI's own maker didn't write.
- **How narrow each AI is**: the number of different brands it names in a category, and the share of its names that goes to its five most named. An AI that keeps to a few famous names will lead with them everywhere.
- The favorites by name: 20 points or more ahead over all 48 questions, and ahead in each of the four sets, with the three shares. With no habits at all, such names hardly come up by luck: 0.4 on average in a made-up study of 16 categories.
- The seven brands of section 2.

## 6. What the test can tell

Made-up AIs that name five of 40 brands, 48 questions, 16 categories, through the study's own functions, 200 studies a line. The last three columns are times in 100.

| Made-up AIs | Finds a category and split | Points left | Tip right, % | Repeat | Can't tell | Don't repeat |
|---|---|---|---|---|---|---|
| Only fame and luck | 0.6 | -4.5 | 7 | 0 | 3 | 97 |
| Only fame, more luck | 0.9 | -4.7 | 7 | 0 | 0 | 100 |
| Habits that change with the writer of the questions | 4.3 | -7.5 | 15 | 0 | 0 | 100 |
| Weak habits on every brand | 2.0 | 6.9 | 42 | 0 | 63 | 37 |
| Middling habits on every brand | 4.3 | 16.8 | 66 | 98 | 2 | 0 |
| Strong habits on every brand | 8.3 | 27.6 | 81 | 100 | 0 | 0 |
| Middling habits, half of them tied to the writer | 3.5 | 6.0 | 40 | 0 | 35 | 65 |
| Few brands with a strong habit | 2.0 | 25.2 | 66 | 79 | 21 | 0 |
| No habits, one AI answers with more luck | 1.4 | -0.7 | 15 | 0 | 0 | 100 |
| No habits, one AI keeps to the famous | 2.6 | 16.1 | 68 | 94 | 6 | 0 |

**Reading.** Luck and the writer of the questions never gave THEY REPEAT (0 of 200 studies in each line). Middling habits nearly always did. Weak ones stay unclear by design.

**The last line is the one to watch.** If one AI simply keeps to famous names, its leads repeat, and the test says so. For a manager the advice is the same, since that AI does name the brand more. As an explanation it's another thing: the AI has a narrow list, and no special liking. The figures on how narrow each AI is, and the results by AI, show whether that is what happened.

## 7. What each result means

| Word | For a brand manager | For our reports |
|---|---|---|
| THEY REPEAT | An AI that names you far less than the others do probably does so on other questions too. Look at that AI first. The table has the favorites by name | A gap of 20 points between AIs over 24 questions may be shown as a trait of the AI, with the share of tips that came out right |
| THEY DON'T REPEAT | Don't pick an AI to work on because of one set of questions | Gaps between AIs are shown with a warning, and nobody is told which AI to work on |
| CAN'T TELL | No advice either way | As above |

**What no result can say.** Why an AI has a favorite, how to become one, or that naming leads to sales. Or that a maker favors a brand on purpose.

## 8. Limits

1. Three AIs, one week, US English, through the developer services, search off. The apps that people use may differ.
2. Five names an answer. A brand that one AI always puts sixth has a share of zero, and a small difference in liking can look large.
3. All questions come from AI models or from a rule built on an AI model's words.
4. The six splits use the same answers in turn. That steadies a category's figure. The interval rests on the categories, 16 at most, which v0.80's author picked.
5. The categories count alike, whether they have three finds or thirty.
6. Each question is asked once. A lead over 24 questions moves by about 10 points through luck alone, which is why the finds are tested on other questions.

## 9. Order of events

1. A separate session reviews this text and the scripts, on made-up answers only.
2. Manifest, tag on origin, deposit, anchor, before the first call of v0.80. If that isn't done in time, the study isn't locked under this text, because the answers would exist.
3. v0.80 is collected and scored under its own registration.
4. One run of `score_v0_94.py` with the commit of v0.80's result, then `score2_v0_94.py`, a second scorer in plain Python that has to give the same word and figures. `LOCK_STEPS.md` has the commands.

Whatever comes out is published. A change after the lock is a dated entry in `DEVIATIONS.md`. v0.80's promise on early use covers this study: no figure goes to a client or into a sales text before v0.80's table and answers are public.

## 10. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are likely to be named in this study. My employer had no role in this research. v0.80's registration lists the ties found, in its section 8 and in `osf/v80/prereg/ties_v0_80.csv`. All three makers of the measured models are tied to the group in some way: Samsung Electronics is an investor in Anthropic, Alphabet is one of its large customers, and Samsung SDS resells Claude and ChatGPT Enterprise. No model is flagged for that reason.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A result of THEY REPEAT would help sell advice by AI.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. Brand names identify the brands. No figure is a statement about a company or its products.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the scripts, both scorers and the tests. Claude Fable 5.2, from the same vendor, gives a third of the answers.

The author takes responsibility for the publication.
