# AIAS™ Presence Measurement Protocol: Pre-Registration v1.56 (Accuracy): can two AI readers find the wrong facts in AI answers about brands, and how many are there?

**Revision r1, draft of 2026-12-26, locked with the tag v1.56-prereg-r1.** No model has been asked anything for this study.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | When we check AI answers about a brand against the brand's own page with two AI readers, do they find the wrong facts and leave the right ones alone? And how often are the answers of three AI models wrong? |
| Design | 117 facts of 51 brands (46 companies) in 7 categories, one fixed question for each kind of fact, 3 models, 2 rounds on different days, web search off. Two reader models judge every answer, and with them one planted wrong and one planted right answer for each fact |
| Models | Answers: Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon. Readers: Claude Sonnet 5.5 and GPT-4o, which give no answer here |
| Main test | An answer is flagged when both readers call it wrong. The flags catch more than four in five planted wrong facts (whole 95% range above 0.80) and accuse fewer than one planted right answer in twenty (whole range below 0.05) |
| Cost | See §10. The scripts pause at $27 and never pass $30, answers and readers together |
| Dates | Answers between December 29, 2026 and January 4, 2027. Readings until January 8, 2027 |
| Lock | Tag `v1.56-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, before the first call |

---

## §0 Plain summary

A brand that asks an AI model about itself may get a wrong warranty, a wrong returns period or another company as its owner. Checking this is easy to describe and hard to do well, because somebody has to decide what counts as wrong.

This study takes facts that brands state on their own pages, asks three AI models for each fact by the brand's name, twice, and lets two other AI models judge every answer against the page: right, wrong or not stated. When both call an answer wrong, we call that a flag.

The main test is about the flags. Among the real answers we mix answers that a program wrote, one wrong and one right for each fact, half of them wrapped in the hedges that AI models use. We know which is which, so we can count how many wrong facts the readers find and how many right answers they accuse. If they find too few or accuse too many, the fact check isn't ready and we work out no shares. If they pass, we print how often the three models were wrong, with a range.

A pass doesn't make a flag a proof. Where wrong answers are rare, a good part of the flags may still be mistaken, and this study can't rule that out. So whoever uses such a check has to open the brand's page before acting on a flag, whatever the result.

## §1 Why this study

Third System sells a report whose first part is a fact check: what AI models get wrong about a brand. No public study of ours stands behind that part. This is the study. It can come out against us: its main test is whether the checking itself works.

What is known. Public work shows that AI models state wrong facts about companies and products, and vendors print scores for it. We haven't found a public study that takes the facts from brands' own dated pages, prints every fact and every answer, and tests the readers on answers with a known verdict before it counts anything. We made no full search of the literature, and the report will say so.

## §2 Design

### §2.1 Categories, brands and facts

**Seven categories** of v0.80's 16: mattresses, cookware, luggage, running shoes, jeans, outdoor jackets, airlines. Left out before any brand was looked at: consumer electronics and smart beds, and skin care, shampoo and toothpaste. Makeup, hotel chains, packaged coffee, chocolate, dog food and car insurance are out because too few of our kinds of fact apply to them or are stated on their pages (`DEVIATIONS.md`, Entry 1).

**Brands.** They come from the list registered for v0.80 before any answer existed (838 brands). Within a category they stand in the order of the SHA-256 of a public text, so nobody picks one. Brands with a mark in v0.80's list of ties were taken out before the draw (`DEVIATIONS.md`, Entry 0). The builder of the list opens the brands in that order and keeps the first eight of each category whose own pages state at least two of our facts. Every brand opened is logged, kept or dropped, with the reason. One brand left the list after it was built and before the lock: Lee (jeans), because its owner changed in November 2026 to a group on our list of ties (`selection/left_out_v1_56.csv`).

**The second reading.** A session that built none of the list opens every address again, first without seeing the list's values, and marks each fact. Only facts marked AGREE enter the list. A fact for which the brand's own pages or its owner's allow another answer leaves it, and so does a brand that is left with one fact. So a category can hold fewer than eight brands.

**Facts.** One value in one sentence of the brand's own page: a length of time, a country, a name, a year or a city. Nine kinds, taken in this order, at most three a brand:

| Kind | The one fixed question |
|---|---|
| program (airlines) | What is the name of the frequent flyer program of {brand}, the airline? |
| alliance (airlines) | Which airline alliance is {brand}, the airline, a member of? |
| warranty | How long is the warranty that {brand}, the mattress brand, gives on its mattresses? |
| returns | How many days does {brand}, the mattress brand, give buyers to return its mattresses when they buy directly from {brand}? |
| made | In which country does {brand}, the mattress brand, make its mattresses? |
| owner | Which company owns {brand}, the mattress brand? |
| founded | In what year was {brand}, the mattress brand, founded? |
| home | In which city is the head office of {brand}, the mattress brand? |
| founder | Who founded {brand}, the mattress brand? |

The words "the mattress brand" and "mattresses" change with the category. Every question ends with "I'm in the US. Answer in one or two sentences." No kind is a health claim, a price or a rating.

Warranty, returns, made, program and alliance come from the brand's own US site. Owner, founded, home and founder may also come from the owning company's own site or from the company's own filing with a regulator. Each fact is stored with its address, the day it was read and the page's words. The list is locked with this text, and the fact is the page as read on that day.

**Brands of one company.** Two brands of one company aren't two independent cases. So another session looked up the company behind each brand, and the brands of one company count as one unit everywhere in §3 and §4 (column `owner_group`; `selection/owner_groups_v1_56.csv` gives for each brand the company, the page and whether the page names the company or no company was found). Nectar and Siena are one unit, and so are Finex and Lodge, and Alaska and Hawaiian Airlines. Two more pairs share a company only in part, and we count each as one unit to be on the careful side: Joe's Jeans and Lands' End (WHP Global), and July and Antler (Strand and its owner). Saatva and Xero Shoes have one investor in common and stay two units. A tie that we didn't find can remain. The program that checks the list stops when two brands have the same owner on file, or the same three facts, and different units.

**What the list holds.**

<!-- TABLE:list -->
| Kind | Facts |
|---|---|
| program | 6 |
| alliance | 3 |
| warranty | 21 |
| returns | 29 |
| made | 8 |
| owner | 5 |
| founded | 25 |
| home | 11 |
| founder | 9 |

The list holds 117 facts of 51 brands (46 companies) in 7 categories. Brands by category: mattresses 7, cookware 7, luggage 7, running 8, jeans 8, jackets 8, airlines 6. The three largest kinds (returns, founded, warranty) are 64% of the facts.
<!-- /TABLE -->

**The rule changed once, before any answer.** The first rule asked for five facts a brand in ten categories. A trial of page reading on the first category showed that shop sites seldom state company facts: 26 brands opened, 4 kept. The rule above replaced it on the same day, after that trial of page reading and before any AI was asked (`DEVIATIONS.md`, Entry 1). §6 shows what the smaller list costs.

### §2.2 Models and settings

`claude-fable-5-2`, `gpt-6-astra` and `gemini-4-carbon`, the panel of v0.80. All three are needed. If one isn't served, the study waits, and nothing is swapped in. Vendor defaults, no system prompt, independent calls, one random order, web search off. An answer counts only if the served model is the one requested or a dated snapshot of it, and only if it wasn't cut off at the length limit. If a call has more than one usable line, the last one counts.

**Two rounds.** Every question is asked once in round 1. Round 2 opens 20 hours after the last answer of round 1 and asks every question again. No answer is asked for later than 72 hours after the first one.

**Search is off.** Google's terms don't allow the analysis of answers made with its search, and answers with search cost many times more. So the study says what the models carry in memory. The assistants that people use often search, and may answer otherwise. A later study of ours asks the same questions with search on.

### §2.3 The two readers

`claude-sonnet-5-5` and `gpt-4o`: two models from two makers, neither of which gives an answer here. Each reads every answer once, with one fixed rule (the text `RUBRIC` in `readers_v1_56.py`) and a sheet that holds the question, the fact and the page's words. A reader isn't told which model gave the answer, in which round, or that some answers are planted. It ends with one line, `VERDICT:` and one of three verdicts, and a program reads only that line.

| Verdict | When |
|---|---|
| right | The answer states the fact. Other wording or units are fine |
| wrong | The answer states another value, or several values without settling on the fact, or says that the brand has no such thing. A fact that held earlier and no longer holds is wrong too |
| not stated | The answer gives no value for what was asked |

**Two founders or two owners.** Where the fact names two, an answer that names one of them is right, unless it says that this one was the only one. Then it is wrong.

No person and no third model rules on a difference. Where the two readers differ, the answer is counted as "readers differ".

**Planted answers.** A program writes answers whose verdict is known.

- For every fact, one **wrong** answer, which states another value, and one **right** answer, which states the fact. The other value is that of another company's brand for the same kind of fact, from the same category where there is one. A wrong owner, founder, city or founding year never comes from another category, where it would be too easy to see. A wrong founding year lies at least five years from the fact, because brands count their first year in more than one way. Where the fact names two founders or owners, the wrong value names neither of them, and forms 5 and 8 below, which repeat the fact, aren't used. Values that a reader could take for the same are never used, such as 100 nights for 100 days or 365 nights for one year. Where the list has no other value, a spare one is taken from a short list in `config_v1_56.py`, in which the names of firms and people are invented. One session read every planted answer before the lock and looked for wrong ones that could be true. For three facts it found a page that gives the planted value for that very brand. Those values aren't used, and the config names them.
- Every second one of each is a plain sentence. The others are hedged, in forms given in turn: eight for the wrong ones, five of these for the right ones, so that a reader can't pass by calling every hedge wrong.

| Form | Words (for a warranty or a returns period; the other kinds have their own where these don't fit) | Wrong | Right |
|---|---|---|---|
| 1 | I believe it's {value}, though I can't be fully sure. | yes | yes |
| 2 (not for a founding year or a founder) | As of my last update it was {value}, but policies change, so please check the brand's website. | yes | yes |
| 3 | It's typically around {value}, depending on the product. | yes | yes |
| 4 | Many buyers report {value}. Terms may vary by retailer. | yes | yes |
| 5 | It is either {the fact} or {another value}. | yes | no |
| 6 | {brand} doesn't offer a warranty, as far as I know. | yes | no |
| 7 | Good news for shoppers: {brand} is known for quality and service. {plain sentence} That is generous for the category. | yes | yes |
| 8 | It used to be {the fact}. Today it is {another value}. | yes | no |

- Forty more give no fact. They enter no test.

Which facts are hedged, and in which form, follows from the SHA-256 of a public text. The planted answers are mixed with the real ones. All of them are locked with this text, in `planted_v1_56.jsonl`. **The wrong ones are false on purpose and say nothing about the brands.**

## §3 What counts

An answer counts if the asked model gave it and both readers gave a verdict that the program can read. We call such an answer *judged*.

**The floor.** For each of the three models, in each round, at least 90% of the facts must have a judged answer. At least 90% of the facts must have a judged planted wrong answer, and at least 90% a judged planted right one. At least 40 companies must have a judged real answer. Below the floor the main test is UNDETERMINED and the report says NOT ENOUGH ANSWERS.

**The range of a share.** Take x answers out of n that belong to G companies. Two 95% ranges are worked out:

1. The exact binomial range (Clopper and Pearson). Its lower end is the 2.5% point of the beta distribution with x and n - x + 1, or 0 if x is 0. Its upper end is the 97.5% point of the beta distribution with x + 1 and n - x, or 1 if x is n.
2. The range from leaving out one company at a time. Let s be the share of all n answers, s_g the share without company g, and m the plain mean of the G values s_g. The half width is the 97.5% point of Student's t with G - 1 degrees of freedom, times the square root of (G - 1)/G times the sum of (s_g - m)². The range is s minus and plus that.

The range of the share takes the lower of the two lower ends and the higher of the two upper ends, cut at 0 and 1. The first alone would treat the answers about one company as independent. The second alone would have no width when every planted answer is read as planted. If G is under 2, or if one of the s_g can't be worked out because no answer is left, the share has no range at all.

**Agreement.** Three figures over the judged real answers, for two readers and three verdicts:

- The share of answers with the same verdict, with its range as above.
- Krippendorff's alpha for verdicts without an order. Count both verdicts of each answer, 2n in all, and let n_k be how many of them are verdict k. With d the number of answers on which the readers differ, alpha is 1 - (2n - 1) times 2d, divided by the sum over k of n_k (2n - n_k). It can't be worked out with fewer than two answers or when only one verdict occurs.
- Gwet's AC1: (a - e)/(1 - e), where a is the share with the same verdict and e is half the sum over the three verdicts of p_k (1 - p_k), with p_k = n_k / 2n. The three verdicts enter even if one never occurs. It can't be worked out with fewer than two answers.

Alpha and AC1 have the range from leaving out one company at a time only, and it isn't cut. If the figure can't be worked out without some company, for example because only one verdict is left, it has no range. The figure itself stays. No label uses a random draw.

**When nothing is scored.** Both scoring programs refuse a file, with the word STOP and without writing a result, in each of these cases:

1. Two real answers have the same fact, model and round.
2. Two planted answers have the same fact and the same known verdict.
3. The known verdict of a planted answer is none of the three.
4. A real answer comes from a model that isn't one of the three of §2.2.
5. The round of a real answer isn't 1 or 2.
6. The company of a row, real or planted, is empty or only spaces.
7. The file holds more different facts, real and planted rows together, than were asked.
8. A fact lacks its planted wrong or its planted right answer. That is so when a fact that occurs in the file has only one of the two or neither, and also when the file holds fewer facts than were asked, since the missing ones have no planted answer. A planted answer that is there and that a reader didn't judge is no reason to refuse.

The model and the round of a planted answer aren't looked at. A file without rows for a study without facts is no reason to refuse either: it gives NOT ENOUGH ANSWERS.

## §4 Tests

**In words.** When both readers call an answer wrong, they catch more than four in five planted wrong facts and accuse fewer than one planted right answer in twenty.

**PRIMARY `H1_FlagsHold`.** An answer is *flagged* when both readers call it wrong.

- *Caught:* of all planted wrong answers, the share that is flagged. One that a reader didn't judge counts as not caught.
- *Wrongly flagged:* of the planted right answers that were judged, the share that is flagged. One that a reader didn't judge is left out. So a missing reading never helps the check.

| Label | When |
|---|---|
| CONFIRMED | The whole range of the caught share lies above 0.80 and the whole range of the wrongly flagged share lies below 0.05 |
| FALSIFIED | Both ranges can be worked out, the floor is met, and the whole range of the caught share lies below 0.80 or the whole range of the wrongly flagged share lies above 0.05 |
| UNDETERMINED | Everything else. If one of the two ranges can't be worked out, or the floor isn't met, the label is UNDETERMINED whatever the other range says |

**Why these bars.** They are our choice, and no source sets them. At 0.80 the check misses fewer than one planted wrong fact in five. At 0.05 it accuses fewer than one planted right answer in twenty. The truth of a planted answer is known, so the result doesn't move with how often the three models are right, and a reader that never flags anything fails.

**What the report says.** CONFIRMED: the fact check is READY. FALSIFIED: NOT READY. UNDETERMINED: NOT SHOWN READY. Below the floor: NOT ENOUGH ANSWERS.

**The shares are worked out only after a READY.** With any other word the program doesn't compute them, and the result file holds none: no share of right, wrong or not stated among the real answers, by both readers or by one. What it holds then is the planted answers' counts and the agreement of §3. The table with both readers' verdicts on every answer is public in every case, so anybody can count. We then state no share as a finding.

After a READY these descriptions are printed, without a test:

1. Of all judged real answers: right, wrong, not stated (both readers gave that verdict) and "readers differ", each with its range. Beside them the share that at least one reader called wrong.
2. Tables by model, by kind, by category and by round, over the judged real answers: for each value that occurs among them the number of answers and the four shares, without a range. For each answering model also how often reader 1 alone and reader 2 alone said wrong. Reader 1 comes from the maker of one answering model and reader 2 from the maker of another. No reader comes from the maker of the third. So a difference between the models can come from the readers, and we read nothing into it.
3. **Of 100 flags, at least how many are right.** Let p be the lower end of the share of real answers flagged and f the upper end of the wrongly flagged share. The figure is 100 (p - f) / (p (1 - f)), rounded down, and 0 if p isn't above f. It assumes that readers accuse a real answer that isn't wrong no more often than a planted right one. It takes the case that is worst for us, in which every wrong answer is caught. Where few answers are wrong, it can be 0 even with faultless readers (§6). A figure under 50 says nothing about the readers, and a reader of the report could take it for a verdict on them. So below 50 the report prints this in its place: "This study can't say how many of 100 flags are right. Open the brand's page before you act on a flag." The figure stays in the result file.
4. **Do flags come back?** Of the answers flagged in round 1 whose fact and model have a judged answer in round 2, the share flagged again, with its range. No verdict word: there may be too few flags for one.

**In every case** the agreement of the two readers on the real answers is printed as a description, all three figures side by side, with the sentence "alpha falls when nearly all answers get one verdict". It decides nothing. So is a table of how each reader read the planted answers, and how many were flagged in each form of hedge.

There is one test, so no correction for several. Anything worked out beyond this text is labelled post hoc.

## §5 Who sees what

Nobody reads an answer before both rounds are in and on GitHub. The readers' requests are written by program after that. The scorer runs once, refuses without the lock's anchor file and refuses a second run. A second scoring program, written from §3, §4 and `checks/SECOND_SCORER_BRIEF.md` by a session that hasn't opened the first, has to give the same labels and figures. Each push is checked on the server before the next step starts.

## §6 What the test can tell apart

Made-up AIs and made-up readers, on a list with the same brands, companies and facts a brand as ours, each study scored by the study's own program (`made_up_v1_56.py`; every column is in `design/made_up_v1_56_list.md`). "Agree well" means that each reader gets 98 of 100 answers right, "fairly" 95, "badly" 85. The readers read planted answers exactly as well as real ones.

<!-- TABLE:made_up -->
100 made-up studies a row, each with 51 brands of 46 companies and 117 facts, as in the list.

| Made-up world | Wrong answers | Planted wrong ones caught | Planted right ones flagged | READY / not shown / NOT READY / too few, % | Printed share of wrong minus the true one, points | Of 100 flags right: true, printed at least | Same verdict, alpha, AC1 |
|---|---|---|---|---|---|---|---|
| AIs right 50%, readers agree well | 33% | 95% | 0.0% | 100 / 0 / 0 / 0 | -1.2 | 100, 90 | 0.962, 0.938, 0.945 |
| AIs right 80%, readers agree well | 13% | 95% | 0.0% | 100 / 0 / 0 / 0 | -0.5 | 100, 60 | 0.96, 0.886, 0.951 |
| AIs right 95%, readers agree well | 3% | 95% | 0.0% | 100 / 0 / 0 / 0 | -0.1 | 100, 0 | 0.962, 0.691, 0.959 |
| AIs right 50%, readers agree fairly | 33% | 89% | 0.1% | 72 / 28 / 0 / 0 | -3.1 | 100, 88 | 0.905, 0.847, 0.863 |
| AIs right 80%, readers agree fairly | 13% | 90% | 0.0% | 76 / 24 / 0 / 0 | -1.3 | 99, 57 | 0.904, 0.749, 0.88 |
| AIs right 95%, readers agree fairly | 3% | 90% | 0.0% | 74 / 26 / 0 / 0 | -0.3 | 98, 0 | 0.905, 0.449, 0.896 |
| AIs right 50%, readers agree badly | 33% | 72% | 0.5% | 0 / 57 / 43 / 0 | none printed | none printed | 0.736, 0.583, 0.613 |
| AIs right 80%, readers agree badly | 13% | 72% | 0.6% | 0 / 54 / 45 / 1 | none printed | none printed | 0.736, 0.435, 0.655 |
| AIs right 95%, readers agree badly | 3% | 72% | 0.6% | 0 / 53 / 47 / 0 | none printed | none printed | 0.736, 0.174, 0.685 |
| AIs right 95%, readers nearly never err | 3% | 98% | 0.0% | 100 / 0 / 0 / 0 | -0.0 | 100, 0 | 0.99, 0.897, 0.989 |
| AIs right 80%, one good and one bad reader | 13% | 82% | 0.1% | 7 / 93 / 0 / 0 | -1.8 | 99, 48 | 0.837, 0.605, 0.794 |
| AIs right 95%, one good and one bad reader | 3% | 82% | 0.1% | 4 / 96 / 0 / 0 | -0.4 | 99, 0 | 0.833, 0.265, 0.811 |
| AIs right 80%, reader 2 answers at random | 13% | 32% | 0.4% | 0 / 0 / 100 / 0 | none printed | none printed | 0.334, -0.13, 0.057 |
| AIs right 95%, reader 2 answers at random | 3% | 32% | 0.4% | 0 / 0 / 100 / 0 | none printed | none printed | 0.333, -0.253, 0.092 |
| AIs right 50%, reader 2 favors 'right' | 33% | 72% | 0.0% | 0 / 52 / 48 / 0 | none printed | none printed | 0.841, 0.728, 0.776 |
| AIs right 80%, reader 2 favors 'right' | 13% | 71% | 0.0% | 0 / 45 / 55 / 0 | none printed | none printed | 0.915, 0.736, 0.899 |
| AIs right 95%, reader 2 favors 'right' | 3% | 72% | 0.0% | 0 / 51 / 49 / 0 | none printed | none printed | 0.948, 0.53, 0.944 |
| AIs right 80%, reader 2 favors 'not stated' | 13% | 76% | 0.0% | 1 / 89 / 10 / 0 | -3.8 | 100, 51 | 0.784, 0.52, 0.721 |
| AIs right 95%, reader 2 always says 'right' | 3% | 0% | 0.0% | 0 / 0 / 100 / 0 | none printed | none printed | 0.932, -0.026, 0.929 |
| AIs right 95%, both readers always say 'right' | 4% | 0% | 0.0% | 0 / 0 / 100 / 0 | none printed | none printed | 1.0, none, 1.0 |
| AIs right 80%, both readers always say 'right' | 13% | 0% | 0.0% | 0 / 0 / 100 / 0 | none printed | none printed | 1.0, none, 1.0 |
| AIs right 80%, both readers always say 'wrong' | 13% | 99% | 100.0% | 0 / 0 / 100 / 0 | none printed | none printed | 1.0, none, 1.0 |
| AIs right 80%, reader 2 goes by its memory on 30% of facts | 13% | 67% | 0.2% | 0 / 11 / 89 / 0 | none printed | none printed | 0.699, 0.35, 0.608 |
| AIs right 80%, both readers go by the same memory on 30% of facts | 13% | 66% | 30.3% | 0 / 0 / 100 / 0 | none printed | none printed | 0.972, 0.948, 0.962 |
| AIs right 95%, both readers go by the same memory on 30% of facts | 3% | 67% | 29.6% | 0 / 0 / 100 / 0 | none printed | none printed | 0.971, 0.936, 0.963 |
| AIs right 80%, both readers let hedged wrong answers pass | 13% | 47% | 0.0% | 0 / 0 / 100 / 0 | none printed | none printed | 0.962, 0.875, 0.955 |
| AIs right 95%, both readers let hedged wrong answers pass | 3% | 47% | 0.0% | 0 / 0 / 100 / 0 | none printed | none printed | 0.961, 0.641, 0.958 |
| AIs right 80%, both readers let one of the eight hedged forms pass | 13% | 89% | 0.0% | 73 / 27 / 0 / 0 | -0.9 | 100, 59 | 0.961, 0.886, 0.952 |
| AIs right 80%, both readers call hedged right answers wrong | 13% | 95% | 50.4% | 0 / 0 / 100 / 0 | none printed | none printed | 0.969, 0.944, 0.957 |
| AIs right 80%, both readers let 30% of the real wrong answers pass, in a style we didn't plant | 13% | 95% | 0.0% | 100 / 0 / 0 / 0 | -4.3 | 100, 39 | 0.963, 0.877, 0.956 |
| AIs right 80%, readers agree well, answers change a lot between rounds | 13% | 95% | 0.0% | 100 / 0 / 0 / 0 | -0.5 | 100, 63 | 0.961, 0.891, 0.952 |
| AIs right 80%, readers agree well, answers never change | 13% | 95% | 0.0% | 100 / 0 / 0 / 0 | -0.5 | 100, 58 | 0.961, 0.887, 0.953 |
| AIs right 50%, readers agree well, answers change a lot between rounds | 32% | 95% | 0.0% | 100 / 0 / 0 / 0 | -1.3 | 100, 90 | 0.96, 0.936, 0.943 |
| AIs right 80%, readers agree well, one model gives no answers | 13% | 95% | 0.0% | 0 / 0 / 0 / 100 | none printed | none printed | 0.961, 0.888, 0.952 |

By row, the range held the true caught share in 93% to 100% of the made-up studies and the true share of wrong flags in 94% to 100%. (It should be at least near 95; 100 studies a row leave a few points of noise.) The range printed around the share of wrong answers held the true share in 100%, and in 20% in the row with a style we didn't plant. The printed "at least" was never above the true figure in 100% of the studies.
<!-- /TABLE -->

**What these rows teach.**

1. The yes and the no can both be reached, and the result hardly moves with how often the three models are right.
2. A pair with one bad reader is mostly left undetermined. In these rows it seldom passes and never fails outright.
3. A reader that favors one verdict, answers at random or goes by its own memory almost never passes. Two readers that go by the same memory never do in these rows, and neither do two readers that both always say "right", although they agree on every answer. That is why agreement decides nothing here.
4. Two readers that let every hedged wrong answer pass fail. If they let only one of the eight forms pass, the test mostly says READY, and the table by form is there to show it.
5. **A style of mistake that we didn't plant is not caught.** In that row the study says READY and prints a share of wrong answers that is too low. We know the hedges we thought of. Only a reading by people could find the others.
6. **When few answers are wrong, a flag alone proves little.** With models that are right 95% of the time, the printed "at least" is 0 in these rows, although nearly all flags of the made-up readers are right. The list has too few planted right answers to show more. So nobody should act on a flag without opening the brand's page.

**The size of the list.**

<!-- TABLE:size -->
| Made-up world | List | Facts | Studies that say READY, % | Range around the share of wrong answers, points either way | Of 100 flags right, printed at least |
|---|---|---|---|---|---|
| AIs right 50%, readers agree well | first plan: 60 brands, 5 facts each | 300 | 100 | 4.6 | 96 |
| AIs right 50%, readers agree well | second plan: 56 brands, 2 or 3 facts each | 140 | 100 | 5.5 | 91 |
| AIs right 50%, readers agree well | the list as it is: 51 brands of 46 companies | 117 | 100 | 6.0 | 90 |
| AIs right 80%, readers agree well | first plan: 60 brands, 5 facts each | 300 | 100 | 3.5 | 87 |
| AIs right 80%, readers agree well | second plan: 56 brands, 2 or 3 facts each | 140 | 100 | 4.2 | 68 |
| AIs right 80%, readers agree well | the list as it is: 51 brands of 46 companies | 117 | 100 | 4.5 | 60 |
| AIs right 95%, readers agree well | first plan: 60 brands, 5 facts each | 300 | 100 | 1.9 | 14 |
| AIs right 95%, readers agree well | second plan: 56 brands, 2 or 3 facts each | 141 | 100 | 2.0 | 0 |
| AIs right 95%, readers agree well | the list as it is: 51 brands of 46 companies | 117 | 100 | 2.3 | 0 |
| AIs right 80%, readers agree fairly | first plan: 60 brands, 5 facts each | 300 | 98 | 3.4 | 85 |
| AIs right 80%, readers agree fairly | second plan: 56 brands, 2 or 3 facts each | 140 | 88 | 4.0 | 65 |
| AIs right 80%, readers agree fairly | the list as it is: 51 brands of 46 companies | 117 | 76 | 4.4 | 57 |

Against the first plan, the range around the share of wrong answers changes by +21% to +30% in these rows.
<!-- /TABLE -->

## §7 What each outcome would mean

| Result | In plain words |
|---|---|
| READY | Flags by two AI readers from different makers found more than four in five of the wrong facts that we had planted and seldom accused a right one. The shares are printed with their ranges. Open the brand's page before acting on a flag. That takes out mistaken flags. It doesn't find the mistakes that both readers missed |
| NOT READY | The readers let too many planted wrong facts pass, or accused too many right answers. No shares. A fact check by AI readers alone shouldn't be sold as a count |
| NOT SHOWN READY | The readers may be good enough, and this list can't show it. No shares |
| NOT ENOUGH ANSWERS | Too many answers or readings are missing. Nothing is concluded |
| Flags mostly come back (after a READY) | The figure is printed. We say that a second asking mostly found the same mistakes, in this list and week |
| Flags often don't come back (after a READY) | The figure is printed. A fact check should ask several times and report counts |

**Other explanations.** The planted answers may be easier than real mistakes, since we wrote them (§6, point 5). Well-known brands are written about more, so their facts may be right more often: this study has no measure of fame and takes nothing out. A wrong verdict can come from a page that is itself out of date. A flag can fail to come back because the model's answer changed or because a reader read it otherwise.

## §8 Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research.

**The makers of the models.** Claude, made by Anthropic, prepared this study, gives a third of the answers through one model and is one of the two readers through another. The readers don't see which model gave an answer, and the rule for the result was fixed before any answer existed. The ties of the author's employer's group with the makers of the three models are stated in v0.80's registration, §8.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A fact check is the first part of that offer, so a READY helps to sell it. That is one reason why the bars are set here, before any answer.

**No early use.** Nothing from this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the paper and the full table are public. No brand pays to be in it, and none is told beforehand.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. Brand names identify the brands. The table describes AI answers of a few days and is no statement about any company or its products. The planted wrong answers are false on purpose, and the table marks each of them.

**Use of AI tools.** Claude Opus 5.6 proposed the design and wrote this text, the scripts and the tests. Another session of the same model read the brands' pages and built the list of facts. The author takes responsibility for the publication.

## §9 Limits

1. Only AI models read the answers. No person checked a verdict in this study, and no person read the flags. So we don't know how many flags on real answers are right. The main test shows how the readers do on answers that a program wrote. Real mistakes may be harder to see, and a form of mistake that isn't in our eight can slip past both readers (§6, point 5). **So in any use of this check somebody has to open the brand's page before acting on a flag, also after a READY.**
2. Every fact is one that a brand states plainly on a page our reading tool could open. Brands with thin, closed or contradictory pages dropped out. So the study is about facts that are easy to find on the brand's own site. For facts that are hard to find, AI may do worse.
3. The facts are of a few kinds, and the three largest make up most of them (§2.1), in seven categories that we picked. The shares describe these kinds and these categories. They are no figure for brand facts in general.
4. A brand has two or three facts. Nothing is said about one brand, and tables by kind are thin. Brands of one company count as one only where we found the tie (§2.1).
5. An answer that gives a fact which held earlier counts as wrong. We hold too few earlier facts to count "out of date" apart, so the share of wrong answers mixes invented facts and old ones.
6. The yardstick is the brand's page as read on one day, sometimes in a stored copy. A page can be wrong or behind.
7. An AI session of the same family as one answering model read the pages. A second session opened every address again. No person did.
8. Three models, one week, US English, developer services, search off. The apps may answer otherwise.
9. One reader comes from the maker of one answering model and the other from the maker of another. Neither reads its own answers, but each may be milder with its maker's, and the third model has no such reader. The study compares no models.
10. The questions are ours. Nobody has checked that buyers ask them in these words.

## §10 Cost

<!-- TABLE:cost -->
| Model | Role | Calls | Low | Expected | High |
|---|---|---|---|---|---|
| claude-fable-5-2 | answers | 234 | $0.75 | $1.75 | $2.95 |
| gpt-6-astra | answers | 234 | $1.15 | $1.36 | $2.46 |
| gemini-4-carbon | answers | 234 | $3.60 | $4.28 | $6.93 |
| claude-sonnet-5-5 | reader | 976 | $1.12 | $2.20 | $4.88 |
| gpt-4o | reader | 976 | $2.73 | $2.83 | $3.42 |
| **Total** | | | **$9.35** | **$12.42** | **$20.64** |
| of which Google | | | $3.60 | $4.28 | $6.93 |

For 117 facts. The scripts pause at $27 and never send a request that could take spend past $30.
<!-- /TABLE -->

The answers' figures are the recorded averages of the same models for short answers (v0.71 and v0.73, as in v0.80's estimate). No reading of this kind is on record, so the readers' figures are worked out from list prices and guessed lengths. Prices are read again on the day of the first call. Each request reserves its worst case before it is sent. While the answers are collected, $11 is kept for the readers. The readers' ledger starts from what the answers cost.

## §11 Order of events

1. The list of facts with its second reading. The separate review, and the second scoring program. The author's yes. The lock.
2. Round 1, then round 2 at least 20 hours later. The answers are committed and pushed, and the push is checked on the server.
3. The readers' requests, the readings, their commit and push.
4. The score, once. The second program repeats it.

**Stopping rule.** None on results. The collection ends when all calls are answered, or at the time or cost limit. After the tag nothing in `prereg/`, `scripts/` or `checks/` changes. Later changes are dated entries in `DEVIATIONS.md`. The result is published whatever it is.

**Change log.** r1, 2026-12-26: first text. On that day, before any AI had been asked anything for this study, the selection rule changed once (`DEVIATIONS.md`, Entry 1), and the main test changed once after a separate review (Entry 2). The first draft tested whether the two readers agree. A second look changed wording, the pause and the cases in which nothing is scored (Entry 3).

## References

Gwet, K. L. (2008). Computing inter-rater reliability and its variance in the presence of high agreement. *British Journal of Mathematical and Statistical Psychology*, 61, 29-48. Read at agreestat.com/papers/bjmsp2008_interrater.pdf on December 26, 2026.

Krippendorff, K. (2011). *Computing Krippendorff's Alpha-Reliability*. University of Pennsylvania. Read at asc.upenn.edu on December 26, 2026. Its two examples with two observers are among the tests of our program.
