# AIAS™ Presence Measurement Protocol: Pre-Registration v1.04. Who is named instead of you, and does knowing it tell more than the list of leaders?

**Draft r1 of December 25, 2026, before the lock.** The answers that decide this study don't exist yet. They come from v0.80, whose questions are locked and public. This study adds no question, calls no model and costs nothing.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Some answers leave a brand out. Does the list of who is named in them foretell, better than the category's plain list of leaders, who will be named when other questions leave that brand out? |
| Data | v0.80's answers: 16 consumer categories, 48 questions each in four sets by different writers, three AIs, five names an answer, web search off |
| Main figure | Where the two lists differ: how many points more often a name from the brand's own list comes up than the leader that isn't on that list, in the two question sets that weren't used to make the lists |
| Bar | 0 points. The plain list of leaders is the rival, and whichever list does better on other questions wins |
| Lock | Tag `v1.04-prereg-r1` on origin, a deposit at OSF `ec6wh`, folder `v104`, and an anchor file, all before the first call of v0.80. The scorer refuses to run without them, and before v0.80 has its own result |

## 1. Why

A brand manager who sees that AI left the brand out of half of the answers asks at once: who was there instead? It's easy to print three names. It's harder to say whether they mean anything.

Two things can make them empty. **The leaders** are the first. In any category a few brands are named all the time, so they are also there when yours isn't. In older answers, 73% of the names on such lists were simply the category's most named brands. **Luck** is the second. The list of one brand rests on fewer answers than the list of leaders, so it carries more accidents.

"Instead of you" means one thing here: named in an answer that doesn't name you. It doesn't say that one brand took the place of another.

So the own list has to beat a rival that costs nothing and needs no brand: the leaderboard. If it can't, a manager should look at the leaders and stop there.

## 2. What has been seen

| Who | What was seen |
|---|---|
| Everybody | v0.80's questions, categories and rules. No answer: the collection opens on December 26, 2026 (UTC) |
| Everybody | The answers of v0.75, v1.28 and v1.29 (December 2026) by the same three AIs: skincare, makeup, premium spirits, hotels and car insurance, with other questions and free answers |
| The AI session that had the idea | Those answers. With another kind of question, 65% of the three names were still among the five most named in the answers that left the brand out (40% to 90%). For the plain leaders it was 60% |
| The AI session that wrote this text | The same answers, through this study's own steps, for the forecast below, and to choose the length of the lists and the figure (`DEVIATIONS.md`, Entry 0) |
| The AI session that reviewed it | The same forecast, run again, and once more without each of the five categories (Entry 1) |

**What the older answers show.** Each time we took 48 questions, one answer from each AI, and this study's steps (`review/expected_from_old_v1_04.py`):

| Category | Brands whose two lists differ | Points for the own list | Swaps it wins |
|---|---|---|---|
| Car insurance | 50% | 28 | 83% |
| Makeup | 60% | 7 | 63% |
| Skincare | 37% | 4 | 60% |
| Hotels | 41% | 2 | 53% |
| Premium spirits | 36% | −6 | 38% |

**What we expect, in figures.** We drew 16 categories again and again from those five, with random weights. The word was YOUR LIST TELLS MORE in 52% of the draws, CAN'T TELL in 47% and THE LEADERBOARD TELLS MORE in 1%. So the result is open, and a win of the leaderboard would surprise us.

**The forecast hangs on car insurance.** Over the five categories the own list is 6.8 points ahead. Without car insurance it is 1.4 points ahead, and the draws say YOUR LIST TELLS MORE in 25%, CAN'T TELL in 70% and THE LEADERBOARD TELLS MORE in 4%. Without another category, YOUR LIST TELLS MORE comes in 43% to 87%. So if most of v0.80's 16 categories are like the other four, CAN'T TELL is the likely end.

The forecast is weak for other reasons too. The older answers were free and named 6 to 15 brands where v0.80 asks for five. And five categories say little about sixteen.

## 3. Data

v0.80's codes, as its locked reader makes them and with the spellings that v0.80 joins, at a commit of its public branch that also holds its result. Nothing is read again, and we add no spelling. A question counts if all three AIs answered it. An answer that names no brand counts too: it leaves every brand out. A category leaves if v0.80 couldn't use it, or if one of its four sets keeps fewer than 10 of its 12 questions. Every brand that an answer names can be on a list: v0.80 has no fixed one.

The older questions that v0.80 repeats in four categories aren't used.

If v0.80 has fewer than 14 usable categories, it has no result. Then the word here is NO RESULT, and we don't move the test to older answers.

## 4. The test

1. The four question sets are split into two and two, in all six ways. Two sets make the lists, and the other two test them. An answer counts alike, whatever its set.
2. A brand is looked at in a split if at least 10% of the answers of the first half name it, and at least 12 answers in each half leave it out.
3. **Its own list:** the three other brands named most in the answers of the first half that leave it out.
4. **The leaderboard:** the three other brands named most in all the answers of the first half. If two names are level on one of the lists, the other list decides, and after that the alphabet (names that v0.80's file of spellings doesn't hold come last). A name that none of the answers behind a list holds isn't on it, so a list can be shorter than three.
5. Often both lists hold the same names. Then there is nothing to decide. Where they differ, each name that is only on the own list is set against each name that is only on the leaderboard. We look at the answers of the second half that leave the brand out, and take the share of them that names the first, less the share that names the second. The brand's figure is the average over these pairs.
6. A category's figure is the average over its brands with two different lists, in all six splits. A brand counts once a split. A category with fewer than three such cases leaves.
7. The main figure is the average over categories, with a 95% interval from Student's t over categories.

| Word | Rule |
|---|---|
| **YOUR LIST TELLS MORE** | The whole interval is above 0 points |
| **THE LEADERBOARD TELLS MORE** | The whole interval is below 0 points |
| **CAN'T TELL** | Anything else, or fewer than 8 categories |

**Why 0.** The question is which of two lists to look at, so the better one wins, by any distance. Zero isn't what comes out when there is nothing to find. Then the own list is the leaderboard with more accidents, and it loses by 3 to 8 points (section 6). So luck works against it.

**A small win is called small.** If the word is YOUR LIST TELLS MORE and the main figure is under 5 points, every text says "by little" beside it.

**A yes that is only a matter of which AI is called that.** An AI that leaves a brand out more often than the others also has names of its own. The own list then leans toward the names that this AI likes, and it can beat the leaders of all three AIs for that reason alone. So the own list is also set against a second rival: a leaderboard in which each AI's own shares count as often as that AI leaves the brand out. If the word is YOUR LIST TELLS MORE and the 95% interval against this second rival isn't wholly above 0, every text says "only a matter of which AI" beside the word, and the row for that case in section 7 holds. The word itself doesn't change.

## 5. Printed beside it, with no word

- How many brands have two different lists.
- How often the own list wins a swap. As many is half a win.
- **Does the list hold?** The share of its three names that are among the first five in the second half's answers that leave the brand out, and the same for the leaderboard. A name is among the first five if fewer than five others beat it.
- The points against the second rival of section 4, with their interval. There too, each list decides the other's level names.
- **Does it hang on one category?** In how many categories the own list is ahead, and in which categories the word would be another one if that category were left out.
- The same test with lists of five names.
- The swaps by brand, in alphabetical order. We print no number one and no order of brands.

These figures are averages by category first and then over categories. The share of brands with two different lists and the share of a list that holds are taken over all the brands looked at, also those whose two lists are alike. A figure needs three cases in a category.

## 6. What the test can tell

Made-up AIs that name five of 40 brands, 48 questions, 16 categories, through the study's own functions, 200 studies a line. The three words are times in 100. "Only which AI" is the mark of section 4.

| Made-up AIs | Lists differ, % | Points for the own list | Swaps won, % | Against each AI's own leaders, points | Own list in the first five, % | Leaders in the first five, % | Your list | Can't tell | Leaderboard |
|---|---|---|---|---|---|---|---|---|---|
| Only fame and luck | 17 | −5.5 | 39 | −3.7 | 92 | 93 | 0 | 26 | 74 |
| Only fame, more luck | 21 | −3.2 | 41 | −2.1 | 80 | 81 | 0 | 34 | 66 |
| Only fame, less luck | 17 | −7.6 | 38 | −6.0 | 95 | 96 | 0 | 32 | 68 |
| Only fame, and every question asks for something else | 25 | −4.3 | 41 | −3.1 | 79 | 80 | 0 | 28 | 72 |
| Names at random | 34 | 0.0 | 50 | 0.0 | 17 | 17 | 2 | 96 | 2 |
| Only fame, one AI keeps to the famous | 16 | −7.4 | 36 | −4.5 | 95 | 96 | 0 | 12 | 88 |
| The writer of the questions has a taste | 24 | −5.4 | 44 | −4.0 | 65 | 66 | 0 | 59 | 41 |
| Weak habits of each AI | 17 | −5.2 | 40 | −3.5 | 92 | 93 | 0 | 30 | 70 |
| Middling habits of each AI | 19 | −4.0 | 42 | −3.2 | 93 | 93 | 0 | 50 | 50 |
| Strong habits of each AI | 27 | 0.3 | 53 | −2.8 | 93 | 93 | 4 (4 of them only which AI) | 95 | 0 |
| Two kinds of brands, weak | 20 | −4.1 | 42 | −2.5 | 91 | 92 | 0 | 54 | 46 |
| Two kinds of brands, middling | 33 | 3.6 | 58 | 4.4 | 88 | 87 | 45 | 55 | 0 |
| Two kinds of brands, strong | 56 | 13.4 | 73 | 13.4 | 84 | 75 | 100 | 0 | 0 |
| Every brand has a twin that replaces it | 29 | 2.6 | 53 | 2.5 | 86 | 86 | 32 (2 of them only which AI) | 68 | 0 |
| Every brand has a companion | 21 | −5.6 | 41 | −3.5 | 94 | 95 | 0 | 26 | 74 |
| Two kinds of brands, strong, in one category of four | 28 | −0.6 | 58 | 5.4 | 90 | 88 | 0 | 100 | 0 |
| Two kinds of brands, strong, in half of the categories | 38 | 4.2 | 65 | 9.5 | 88 | 83 | 12 (1 of them only which AI) | 88 | 0 |
| Two kinds of brands, strong, in one category of sixteen | 20 | −4.5 | 46 | −0.7 | 92 | 91 | 0 | 53 | 47 |
| Very strong habits of each AI | 43 | 8.0 | 70 | −2.0 | 94 | 90 | 98 (98 of them only which AI) | 2 | 0 |

**Reading.** Fame and luck alone never gave a yes, and gave the leaderboard the win in 66 to 88 of 100 studies. Strong kinds of brands gave a yes in 100. So both words can come out. Between them lies a wide band: when the own list is really 3.6 points better, the word is a yes in 45 of 100 studies, and with twins (2.6 points) in 32. A real gain of a few points will mostly end as CAN'T TELL.

The own list can hold very well and still tell nothing new. With only fame and luck, 92% of its names are among the first five on other questions, and so are 93% of the leaders. That is why the share that holds has no word here. Strong habits of each AI bring the own list level with the leaders (0.3 points), and it falls behind again (−2.8) once each AI's own leaders are the rival. When the habits are very strong, the word is a yes in 98 of 100 studies, and the check marked every one of them as a matter of which AI. Without that mark, such a yes would be read as news about the brand.

**The free place.** Every answer names five brands. When a brand is out, its place is free, and the others rise by arithmetic. That can't make the own list win by itself. Both names of a swap are looked at in the same answers, those that leave the brand out, so the free place lifts both. In made-up answers with only fame and luck, the three leaders rise 3.4 points when a middling brand is out, and the own list loses by 5.9 points. With the same shares and no fixed number of places, nobody rises, and it loses by 5.3 (`review/free_place_v1_04.py`, 100 studies each).

**What a yes would and wouldn't show.** A yes can come from brands that serve different kinds of buyers, or from twins that take each other's place. The test can't tell these apart: "who takes your place" and "who fits the questions that you don't fit" look the same in a count. So we never write that a rival took an answer from a brand.

**Few categories can't carry it.** If strong kinds of brands exist in one category of four, the word is CAN'T TELL in 100 of 100 studies. In one category of sixteen, it is CAN'T TELL in 53 and THE LEADERBOARD TELLS MORE in 47. The figures by category are printed, and none has a word of its own.

**Why there is a rule at all, if CAN'T TELL is so likely.** The study costs nothing, and both other words can come out: the leaderboard wins in most studies when only fame and luck are at work, and the own list does when brands serve clearly different buyers. CAN'T TELL has a use too. It says that the simple list is enough for now.

## 7. What each result means

| Word | For a brand manager | For our reports |
|---|---|---|
| YOUR LIST TELLS MORE | Look at who is named when you are left out. Where those names differ from the leaders, they come up more on other questions too, by the points printed here | The three names may be printed for a brand, with this figure and with the leaders beside them |
| YOUR LIST TELLS MORE, only a matter of which AI | See which AI leaves you out, and look at the leaders of that AI | We print each AI's own leaders, and no list "instead of you" |
| THE LEADERBOARD TELLS MORE | Look at the leaders of your category. A list made for your brand alone adds more accidents than news | We print the leaders and no list "instead of you" |
| CAN'T TELL | The simple list of leaders is enough until somebody shows more | We print the leaders. A list "instead of you" can only stand as a record of the answers, with a sentence that it isn't shown to tell more |

**What no result can say.** Why a brand is left out, that a rival took its place, how to get back in, or that being named leads to sales.

## 8. Limits

1. Three AIs, one week, US English, through the developer services, search off. The apps that people use may differ.
2. Five names an answer. When a brand is in, only four places are left for the others, so the others gain a little when it's out. That lifts both lists (section 6).
3. All questions come from AI models or from a rule built on an AI model's words.
4. The six splits use the same answers in turn, and the brands of a category share answers. That is why the interval rests on the categories, 16 at most, which v0.80's author picked.
5. The categories count alike, whether they have three cases or a hundred. One with very different figures widens the interval a lot, as car insurance did in the older answers.
6. The own list rests on fewer answers than the leaderboard. A CAN'T TELL or a win of the leaderboard speaks about lists from this many answers (72 a half, less those that name the brand). With many more, an own list could do better.
7. Brands in under 10% of the answers aren't looked at. Their own list is nearly the leaderboard. Brands that are nearly always named aren't either.
8. The interval held the true average in 92% to 100% of made-up studies, line by line.

## 9. Order of events

1. A separate session reviews this text and the scripts, on made-up answers (done: `DEVIATIONS.md`, Entry 1).
2. Manifest, tag on origin, deposit, anchor, before the first call of v0.80. If that isn't done in time, the study isn't locked under this text, because the answers would exist.
3. v0.80 is collected and scored under its own registration.
4. When v0.80's result is public, its second scoring program agrees with it, and the side reading and the check of its Entry 7 have run: one run of `score_v1_04.py` with the commit of v0.80's result, then `score2_v1_04.py`, a second scorer in exact fractions that has to give the same word and figures. The scorer refuses to run if the anchor is later than v0.80's first call. `LOCK_STEPS.md` has the commands.

Whatever comes out is published. A change after the lock is a dated entry in `DEVIATIONS.md`. v0.80's promise on early use covers this study: no figure goes to a client or into a sales text before v0.80's table and answers are public.

## 10. One of a group of studies

On December 25, 2026 we began a group of studies that make no new calls. They use answers that the program had collected or was about to collect, and many of them use the same ones. First there were twelve: v0.91 to v0.98 and v1.45 to v1.48. **This one joined later the same day, as the thirteenth.** The register's first two versions, v0.80's Entry 8 and the registrations of the other studies were written before that. They say twelve and stay as they are. From its third version on, the register lists this one too, with the question and state of each: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`. We will report every one, whatever it shows, including those that were stopped before a result and those that were joined with another.

This study has one main question and one rule for its result, fixed before the answers of its test existed. We don't correct the results for the number of studies, because each has a question of its own and none of them speaks for the group. The more questions we ask, the more likely it is that one gets a yes by luck. In made-up answers where there is nothing to find, this study says yes in 0% of cases (only fame and luck, 200 studies). It says yes in 2% if the names come at random, where the two lists really are equal. If each AI has very strong habits, it says yes in 98%, and that yes carries the mark "only a matter of which AI". The register adds these figures up over the group, which gives the number of false yeses to expect if none of the studies had anything to find. Any text that quotes this result says that it is one of thirteen and gives the address of the register.

Studies that share answers also share their accidents: an odd week or a habit of the three models can move several of them at once. So two of them that agree don't count as two independent confirmations. v0.94, v1.45 and v1.47 test on the same answers as this one.

The test uses the answers of v0.80. This text was public before the first of them was collected. We score it after v0.80's own result is public and its second scoring program agrees, once, with v0.80's reader and its joins of spellings as published. If v0.80 has no result, neither does this study.

## 11. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. v0.80's registration lists the ties found, in its section 8 and in `osf/v80/prereg/ties_v0_80.csv`. All three makers of the measured models are tied to the group in some way: Samsung Electronics is an investor in Anthropic, Alphabet is one of its large customers, and Samsung SDS resells Claude and ChatGPT Enterprise. No model is flagged for that reason.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A list of who is named instead of a brand is a part that such a diagnostic could gain, so YOUR LIST TELLS MORE would help sell it.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. Brand names identify the brands. No figure is a statement about a company or its products.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the scripts, both scorers and the tests. One session wrote both scorers. Another one wrote a third from this text alone, before it opened the scripts, and all three agree on made-up answers. Claude Fable 5.2, from the same vendor, gives a third of the answers.

The author takes responsibility for the publication.
