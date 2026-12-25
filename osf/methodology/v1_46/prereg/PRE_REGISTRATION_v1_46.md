# AIAS™ Methodology: Pre-Registration v1.46 (how to count a brand): when the questions change, does a brand's share of mentions move less than its share of answers?

**Draft r1 of December 25, 2026, before the lock.** This is a **re-analysis**. The answers exist, are public, and have been used in other studies (section 2). It adds no answer, calls no model and costs nothing.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | When another set of questions is asked, does a brand's share of mentions move less than its share of answers? |
| Chosen on | v0.75, v1.29 and v1.44: skincare, makeup, premium spirits, hotels, car insurance. All seen before |
| Tested on | 1,584 archived answers in eight other categories, with two sets of questions each |
| Main figure | The move of the share of mentions divided by the move of the plain share, each measured against the spread between brands. Average over categories |
| Bar | 0.90: the move has to be 10% smaller |
| Lock | Tag `v1.46-prereg-r1` on origin, a deposit at OSF `ec6wh`, folder `methodology/v1_46`, then an anchor file. The scorer refuses to run before all three |

## 1. Why

Our score counts the share of answers that name a brand. v0.75 showed how much that number depends on the questions: with questions by two other AI models, the median brand moved 21 points. A better way of counting might take some of that away for free.

There are two things to ask of a count, and we keep them apart. **It should move little** when other questions are asked, compared with how far apart brands stand. **It should still tell brands apart.** A count that gives every brand the same number never moves and says nothing.

## 2. What has been seen

| Answers | What was seen, and by whom |
|---|---|
| v0.75, v1.29 and v1.44 in five categories | Everything. They are public and scored, and the session that wrote this text ran all seven counts on them |
| The test: v0.44's six questions and v1.28's 14 situations in six service categories | Public. Published: each brand's share in v0.44, how broadly brands are named across situations (v1.28), which pairs come together (v1.37), and that situations change who is named (v0.87) |
| The test: v1.29's two sets of 14 situations for headphones and cars | Public. Published: the average number of listed brands an answer in each of the two sets, over five categories together (`MC_ListLength` in v1.29's results). That number drives this study's figure, though the two categories aren't shown apart. Also breadth across situations, which didn't carry from one set to the other in the product categories (correlation 0.02), pairs and situations as above |
| This session, on the test answers | The numbers of answers, questions and brands, and that our reading of 6,264 cells in v0.44 agrees with its published codes in all of them. The first two lines of v1.29's table of codes were also on its screen: one answer on headphones, two brands. No brand's rate and no figure of section 4 |
| The session that reviewed this text | The names of the columns and the published files, never a rate or an average. It ran a second reader on the test answers and printed only how many codes differ: 0 of 6,960 (questions by AIs by brands) in the services and 0 of 3,360 in headphones and cars |

We know of nobody who has computed this study's figure on the test answers. The files are public, so that can't be proved. A word search of the program's texts for "share of mentions" and "share of voice" found no earlier test of this kind. "Share of voice" is the usual trade name for the count that this study calls share of mentions.

## 3. How the winner was chosen

**Seven ways of counting.** Only the brands of our lists are read. A list has 16 to 24 brands a category.

| Way | What it is |
|---|---|
| Share of answers | The part of the answers that name the brand. In use today |
| First name | The part in which it is the first listed brand |
| Weight by position | 1 for the first listed brand, 0.63 for the second, 0.50 for the third (1 ÷ log₂(1 + place)) |
| Share of mentions | Its share of answers, divided by the average number of listed brands an answer names. So: of all mentions of listed brands, the part that goes to this one |
| Share within each answer | 1 ÷ the number of listed brands in the answer, averaged over answers |
| Rank in the answer | 1 for the first of n listed brands, 1/n for the last, 0 if absent |
| Odds against the category | The log odds of the share of answers, less the category's average |

**Two criteria.**

- **Move:** the root mean square difference of a brand between two sets, divided by √2 and by the standard deviation between brands. No unit is left, so the seven can be compared.
- **Told apart:** the part of all pairs of brands whose difference is more than 1.96 standard errors, with the questions as the source of error.

**The rule.** Drop every way that tells apart over three points fewer pairs than the plain share. Of the rest, take the one that moves least, on average over five categories with one vote each. Ways within 5% of the best are level, and the one that tells more pairs apart wins.

**The comparisons.** v0.75's 36 questions against the 28 by two other AI models (three categories) and against the six in use (five); v1.44's 24 against the six, with three older AIs (three categories). A brand is in if its share of answers is 5% or more.

| Way | Move, against the plain share | Pairs told apart | Same order of brands in both sets |
|---|---|---|---|
| Share of answers | 1.00 | 66% | 0.53 |
| First name | 0.84 | 51% | 0.56 |
| Weight by position | 0.82 | 66% | 0.56 |
| **Share of mentions** | **0.74** | **67%** | **0.53** |
| Share within each answer | 0.73 | 63% | 0.56 |
| Rank in the answer | 0.87 | 65% | 0.56 |
| Odds against the category | 0.92 | 70% | 0.53 |

**What the reader should know about the choice.** The rule was first run without the line on level ways. It then picked the share within each answer, 0.733 against 0.741, which is no difference. That way had passed the cut on pairs told apart by 0.4 points. In seven of eleven variations the share of mentions won, so we added the line. With it, the share of mentions wins with any one category left out and with other cuts for small brands. It loses to the share within each answer if only the six in use are compared, and to the odds if only v1.44's newest AIs are. The full table is in `tuning_v1_46.json`.

So a line written after a first result decided the winner, between two ways that ran level. That can't make a yes in the test more likely: no way of counting had been run on the test answers. It did decide which of the two gets the word. We therefore print the share within each answer beside the winner, by the same steps and in all eight categories, with no word of its own. If it does better there, we say so.

**Three things this table already says.**

1. **No way of counting repairs the order of brands.** The rank correlation between two sets is 0.53 to 0.56 in all seven. The share of mentions can't change the order inside one set at all: it divides every brand by the same number. It can only help when a number from one set of questions is held against a number from another.
2. **Most of its gain isn't about long lists.** By a rough count, an answer in skincare holds 13 names with the six in use and 11 with the 36. The listed brands among them are 6.2 and 2.8. Some questions bring up brands that we don't list, and every listed brand falls together. Dividing by all names, listed or not, left more movement than dividing by listed ones in all eight comparisons with v0.75.
3. **The gain differs by category:** 0.53 in skincare and 0.96 in premium spirits.

## 4. The test

**Data.** Each category has two sets of questions, put to the same three AIs, three times each, with web search off.

| Categories | First set | Second set | AIs |
|---|---|---|---|
| Grocery, fast food, clothing and department stores, pharmacies, convenience and fuel, luxury fashion | The six questions in use (v0.44, November 24, 2026) | 14 situations (v1.28, December 6, 2026) | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon |
| High-end headphones, cars | 14 situations by a Claude model (v1.29, December 19, 2026) | 14 by an OpenAI model (v1.29, the same day) | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |

v1.28's and v1.29's questions without a situation are left out. In the services each registry's accepted names are looked for as whole words, by v0.44's rule. For headphones and cars we use v1.29's published codes (`coded_SQ`).

**Steps.**

1. For each question, the plain share of a brand is averaged over the three runs, then over the three AIs. A set's share is the average over its questions.
2. The share of mentions is that share divided by the sum of the shares of all listed brands of the category in the same set.
3. A brand is in if its plain share, averaged over the two sets, is 5% or more. A category with fewer than five such brands leaves.
4. For each count: d is a brand's difference between the two sets. The move is √(mean of d² ÷ 2) ÷ the standard deviation (n − 1) over brands of the average of the two sets.
5. The category's figure is the log of (move of the share of mentions ÷ move of the plain share). The main figure is the average over categories, with a 95% interval from Student's t, turned back from logs.
6. Pairs told apart, for each count: all questions of both sets are put together. For each pair of brands, the mean over questions of their difference is divided by its standard error (standard deviation with n − 1, over √ of the number of questions), and the pair counts if that is above 1.96 in size. For the share of mentions a question's value for a brand is v + (s − v·m) ÷ M. Here s is the brand's plain share in that question and m the sum of all listed brands' shares in that question. M is the average of m over the question's own set of the two, and v the brand's share of mentions in that same set. Only brands that are in form pairs. The figure is averaged over categories.

| Word | Rule |
|---|---|
| **CONFIRMED** | The figure is 0.90 or less, the upper end of its interval is below 1, and the share of mentions tells apart at most 3 points fewer pairs |
| **FALSIFIED** | The lower end is above 0.90: a gain of 10% is ruled out |
| **UNDETERMINED** | Anything else, or fewer than 6 categories |

An answer that is missing stops the scoring; all 1,584 are there. One question, one figure, one word. No random number is used. The bar of 0.90 is a judgment: a smaller gain isn't worth a second number in a report. The three points are the same as in the choice.

**Printed beside it, with no verdict.** The result without each category in turn, and without headphones and cars together. With every brand named at least once, and with brands from 10%. The share within each answer in all eight categories (section 3). The two moves in every category, and the number of listed brands an answer in each set with its standard error, so that a reader can see where the gain comes from (section 6). In the six services, all seven ways on both criteria, so that a reader can see if another one would have won there.

## 5. Why v0.80 isn't the test

v0.80 has four sets of questions by three makers in 16 categories, and no answer to them existed when this text was written. It would be the better test if its questions allowed one. They ask for exactly five names and every name counts. So each full answer has five mentions, the share of mentions is the plain share divided by five, and the two counts move alike by arithmetic. A count over a list of brands fixed beforehand could differ, and v0.80 has no such list. This study uses nothing from v0.80 and says nothing on its question, whether the number one stays the same.

## 6. What the test can tell

Made-up AIs with known habits, with the eight categories' numbers of brands and questions, through the scorer's own functions (`power_v1_46.py`, 1,000 made-up studies a line). The strength of each habit was set by hand. The last three columns are times in 100.

| Made-up AIs | Figure | Confirmed | Undetermined | Falsified |
|---|---|---|---|---|
| 1. The sets don't differ; questions favor different brands | 0.97 | 0 | 11 | 89 |
| 2. Same, and questions differ a little in how many listed brands they bring up | 0.91 | 21 | 61 | 18 |
| 3. Same, and they differ much in it | 0.86 | 56 | 42 | 2 |
| 4. One set brings up a few more listed brands | 0.78 | 95 | 5 | 0 |
| 5. One set brings up many more listed brands | 0.59 | 100 | 0 | 0 |
| 6. Many more, and each set favors its own brands | 0.70 | 100 | 0 | 0 |
| 7. More in the six services only, not in headphones and cars | 0.75 | 98 | 2 | 0 |
| 8. Each set favors its own brands, equally many | 0.97 | 0 | 15 | 85 |
| 9. One set lifts famous brands and drops the others | 0.86 | 70 | 28 | 2 |
| 10. Many more, all of them famous | 0.49 | 56 | 44 | 0 |

**A no can happen, and so can a yes.** If questions differ only in which brands they favor, the test says FALSIFIED in 85 to 89 of 100 and never CONFIRMED (lines 1 and 8). If one set brings up more listed brands than the other, it says CONFIRMED in 95 or more (lines 4 to 7).

**Is the 56 in line 3 a false yes?** To our question, no. There the two sets are of one kind, and by chance one of them has more questions that bring up many listed brands. The plain share moves for that reason, and the share of mentions takes it away: 14% less movement. That is what it is for. But it would be a false yes to another question: whether it corrects for **who wrote** the questions. So a CONFIRMED says nothing on writers, and no text of ours will say that it does. Two things help to tell the cases apart:

- The printed number of listed brands an answer, set by set. If the two sets differ by less than about two standard errors of their difference, chance between questions is enough to explain the gain.
- More questions. With four times as many, both ways move half as much in line 3 (the plain share 0.18 in place of 0.35), and the ratio stays 0.86. In line 5 the plain share still moves nearly as much as before (0.79, from 0.84). So where chance is the cause, asking more is a cure too.

**Three more limits of the test.** If the true gain is just short of the bar, 0.91, it still says CONFIRMED in 21 of 100 (line 2). If one set brings up famous brands in particular, the share of mentions moves less and tells fewer pairs apart, which holds back the word in 44 of 100 (line 10). And the 95% interval is somewhat too narrow: over these ten lines it holds the average of the made-up studies in 84 to 97 of 100, least where the two counts move nearly alike.

## 7. What each result means

| Word | In plain words |
|---|---|
| CONFIRMED | To hold a brand's number against one from other questions, the share of mentions is the steadier of the two. That says nothing on who wrote the questions (section 6). We would print it for that use alone, and never without the share of answers and the number of listed brands an answer beside it. The order of brands, the margins of v0.75 and Presence stay as they are |
| FALSIFIED | The gain seen in five categories didn't carry over. We keep the plain share and add nothing |
| UNDETERMINED | We keep the plain share |

**What the share of mentions hides from a manager.** Say a brand is in 40% of answers, and an answer names five listed brands. Its share of mentions is 8%.

| What changes | Share of answers | Share of mentions |
|---|---|---|
| AI now lists ten brands, ours as often as before | 40%, the same | 4%, as if the brand had lost half |
| AI now names all listed brands half as often, ours included, because it names others that aren't on our list | 20%, in half as many answers | 8%, as if nothing had happened |

The second line is the worse one: a loss to a newcomer that we don't follow wouldn't show. So the share of mentions can't stand alone in a report, and it doesn't say how often an answer names the brand. It is steadier because it leaves something out, and here is what it leaves out.

## 8. Rival explanations and limits

1. **Fame.** The six in use ask for the best and the most popular, so they bring up famous brands, and our lists hold famous brands. A CONFIRMED may describe our lists as much as the count. In headphones and cars both sets are situations, and the result is printed without each category in turn. In the services the six are held against situations, so the sets differ in kind and in number, and a gain there may not hold between two sets of the same kind.
2. **The share of mentions depends on the list.** Add a brand to the list, and everybody's share falls. It can't be compared between categories or between lists. The plain share has neither problem.
3. **Mix of categories.** Six of the eight are shops, restaurants and fashion houses from one study, and none of them resembles the five used for the choice. The six are close to one another, so eight categories may be worth fewer.
4. **Shared habits.** Three AIs that learned from much the same text answered everything. AI models wrote the situations.
5. **The date.** In the services the two sets are 12 days apart, with the same model names. A change of model would count as a move for both ways of counting.
6. The two ways use the same answers, so the test compares two readings of one set of data. It says nothing on whether either is closer to what buyers do.

## 9. Order of events

Next: the manifest, the tag on origin, the deposit, the anchor, and one run of `score_v1_46.py`, followed by `score2_v1_46.py`, a second scorer in plain Python that shares no function with the first except the loading of the answers. The same AI session wrote both, so together they guard against slips and less against a misreading. `score3_v1_46.py` guards against that. Another session wrote it from this text alone, with its own reader, and committed it before opening the other scripts (`review/score_blind_v1_46.py`). It read one word of section 4, step 6, in another way, which changed the word in 21 of 80 made-up studies. The step is now spelled out, and all three agree on made-up answers. They have to give the same word and the same figures to nine decimals. Whatever comes out is published. A change after the lock is a dated entry in `DEVIATIONS.md`. `LOCK_STEPS.md` has the commands.

## 10. One of a group of studies

On December 25, 2026 we began a group of twelve studies that make no new calls: v0.91 to v0.98 and v1.45 to v1.48. They use answers that the program had collected or was about to collect, and many of them use the same ones. This is one of them. Each has one main question and one rule for its result, fixed before the answers of its test were read for that question. A public register lists all twelve with their question and state: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`. We will report every one, whatever it shows, including those that were stopped before a result and those that were joined with another.

We don't correct the results for the number of studies, because each has a question of its own and none of them speaks for the group. The more questions we ask, the more likely it is that one gets a yes by luck. In made-up answers where there is nothing to find, this study says yes in 0% of cases (section 6, line 1), and in 21% if the true gain is just short of the bar (line 2). The register adds these figures up over the group, which gives the number of false yeses to expect if none of the twelve had anything to find. Any text that quotes this result says that it is one of twelve and gives the address of the register.

Studies that share answers also share their accidents: an odd week or a habit of the three models can move several of them at once. So two of them that agree don't count as two independent confirmations.

These answers had been read before for other questions (section 2). This is a new analysis of old answers. We chose the part used for the test by a rule, all categories with two sets of questions that weren't used for the choice, before computing the outcome on it. That protects against tuning on the test part. It doesn't make the answers unseen.

## 11. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. Harman International, a wholly owned subsidiary of Samsung Electronics, sells headphones, and since September 23, 2025 it has owned Denon, one of the 16 headphone brands. Harman International, Samsung SDI and Samsung Display supply parts to several of the car brands. The result is also printed without headphones and cars.

**Ties with the makers of the models.** Samsung Electronics, the parent of the author's employer, is an investor in Anthropic. Anthropic's Claude models gave a third of the answers, wrote questions of the test and prepared this study. Alphabet, the owner of Google, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds shares, resells Claude and OpenAI's ChatGPT Enterprise. The sources are in v0.75's `DEVIATIONS.md`, Entry 2.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A steadier number would help that offer.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the scripts, both scorers and the tests. Claude Fable 5.2, from the same vendor, gave a third of the answers. A second session of the same model reviewed the study before the lock and changed this text (`DEVIATIONS.md`, Entry 1).

The author takes responsibility for the publication.

**Change log.** r1, December 25, 2026: first text, corrected after a review on the same day, before the lock.
