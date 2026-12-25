# AIAS™ Methodology: Pre-Registration v1.45 (several writers): do questions by three writers miss less than as many questions by one?

**Revision r1, locked on 2026-12-25 (UTC).** It is locked once the tag `v1.45-prereg-r1` is on origin.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | A brand's score is its share of AI answers. With 12 questions to spend, does it miss less if three writers give four each than if one writer gives all twelve? |
| Worked out on | v0.75's published answers, all of them seen before (section 2) |
| Tested on | v0.80's answers: 16 categories, 48 questions each in four sets by three makers, three models. None had been collected when this text was written |
| Main test | Twelve questions by three writers have to miss less than 24 by one of them |
| New calls, cost | None, $0 |
| Lock | Tag `v1.45-prereg-r1` on origin, a deposit at OSF `ec6wh`, folder `methodology/v1_45`, and an anchor file, all public before v0.80's first call |

---

## 0. In plain words

We ask AI models shopping questions and count how often each brand is named. Somebody has to write the questions. In v0.75 a brand's share often moved far when another AI model had written them, and more questions by the same writer didn't cure it.

So we think that a client's run should have several writers. This study tests it. v0.80 asks questions in four sets, by three makers, in 16 categories. We leave one set out and look at how far others miss its shares. We do it twice with 12 questions: all from one of the other three sets, and four from each of the three.

The mixed set should miss less. Our bar asks for more than that: 12 mixed questions have to miss less than 24 by one writer would, so the mix has to be worth more than twice the calls.

Each writer here also has its own kind of question. So whatever comes out is about writers together with the kinds of question they write.

## 1. Why it matters

v0.75 found that two brands near the middle are level unless they are 68 points apart with six questions, and 56 with 36. Most of that comes from who wrote the questions (`style`, 0.149). On paper several writers shrink it:

| Questions in all | 1 writer | 2 writers | 3 writers | 4 writers |
|---|---|---|---|---|
| 6 | 68 | 57 | 52 | 50 |
| 12 | 61 | 48 | 43 | 40 |
| 24 | 58 | 43 | 37 | 34 |
| 36 | 56 | 42 | 35 | 32 |

Points between two brands near one half; 1.96 × √(0.5 × (0.559 ÷ questions + 0.149 ÷ writers)), with every question asked three times.

**The same calls, spent otherwise.** Six questions asked six times and 36 asked once cost about the same. By this calculation the smallest gap is 68 points for the six by one writer, 56 for the 36 by one writer, and 36 for the 36 by three. Repeating a question buys little. This line is a calculation. v0.80 asks each question once, so it can't be tested here. It takes in study v1.48, which was joined with this one before either was registered.

The whole table hangs on how large the style is beside the chance in the questions. That is known from three categories and three sets. This study looks at 16 categories and four other sets.

## 2. What the old answers say (tuning; exploratory)

`tune_v1_45.py` reads v0.75's public files at commit `75099f7c`, and `tune_v1_45.json` holds every number. The answers had been seen: v0.75 is scored and published, and its style was worked out from them. **This section tests nothing.**

Three sets are full enough: a grid of 36 questions (a rule on a Claude model's words), 14 situations by a Claude model, 14 by an OpenAI model. The six questions in use are a fourth kind ("the best", "the most popular"). A miss is the typical distance, in points, between a brand's share and its share under the set left out, for brands named in 10% of answers or more in skincare, makeup and premium spirits.

| Recipe | 6 questions | 12 | 24 |
|---|---|---|---|
| One of three sets | 24.7 | 23.2 | 22.4 |
| Two of three, half each | 22.2 | 20.6 | 19.7 |
| One of four sets (the six in use added) | 26.7 | 25.2 | 24.4 |
| Two of four | 24.0 | 22.3 | 21.4 |
| Three of four | 23.0 | 21.2 | 20.3 |

- **Writers beat questions.** Six questions from two sets missed less (22.2) than 24 from one (22.4), and so did six from three sets (23.0 against 24.4). With 12 questions the mix missed less in each of the three categories.
- **A mix isn't always the best.** For the grid's shares, the Claude model's 12 situations alone missed 18.3, and the mix with OpenAI's 24.5. A writer who happens to be close beats a mix. Nobody knows beforehand who that is.
- **Inside one set, spread the needs and the budgets.** Twelve grid questions that all ask about one need missed 27.4, and 23.4 when spread over the needs. For budgets it was 29.1 and 23.3. Occasion, buyer and wording made no such difference (22.8 to 23.7).
- **Writer and kind can't be parted.** The six in use and the grid come from the same maker and lie far apart. So "writer" here means a writer with that writer's kind of question.
- Style was 0.111 over the five categories: skincare 0.055, makeup 0.198, premium spirits 0.127, car insurance 0.124, hotels about 0. (v0.75's 0.149 was worked out in another way on three categories.) In hotels a mix would bring nothing.

**The rule taken from it.** As many writers as can be had, the same number of questions from each, every writer's questions spread over needs and budgets, each question asked once. Nothing else is tuned, and the test takes no number from these answers.

## 3. The test on v0.80

**The answers.** v0.80 (tag `v0.80-prereg-r1`) asks 48 questions in each of 16 categories, 12 from each of four sets: a grid, a Claude model, an OpenAI model and a Google model. Three models answer each once, with five names. The grid and the Claude set share a maker. Its questions are public and were read for this text.

**What is read.** `v80_coded.csv` and, if there is one, `joins_v0_80.csv`, on the branch `v0.80` once its own result is public. Rows are matched by category, set, question and model, whatever their order. The joins are applied as v0.80 applies them: the file gives a name as the answers print it, the codes put a ~ in front of a name outside v0.80's list, an empty brand is no brand, and a joined brand counts once an answer. No answer is read or coded again. The six extra questions in four categories aren't used.

**Shares.** For a brand and a question, the share is the number of the three models that named it, divided by three. A question counts if all three answered it. An answer that names nobody is an answer. A category needs 90% of each model's 48 answers, as in v0.80, 8 questions that count in every set, and 4 brands. A brand counts if its mean share over the four sets, each with the same weight, is 10% or more; exactly 10% is enough. With fewer than 14 categories the result is UNDETERMINED.

**Misses.** Each set is left out in turn, and T is a brand's mean share in it. For the three other sets, m is the brand's mean share, v the variance between its questions (divided by the count less one), and n the number of questions.

- *One writer:* (m − T)², mean over the three.
- *Mixed 12:* a third of each set's questions. The mean over every possible draw is (mean of the three m − T)² + the sum over the three sets of v × (1 ÷ (n ÷ 3) − 1 ÷ n) ÷ 9. So nothing is drawn.
- *Mixed 6:* the same with a sixth of each set.
- *Doubling:* v ÷ (2n), mean over the three. One writer's squared miss would fall by this much, on average, with twice the questions. v0.80 asks 12 a set, so the 24 are calculated and weren't asked.

Each is averaged over the brands and the four left-out sets of a category.

| Hypothesis | Number, for each category | CONFIRMED | FALSIFIED | Else |
|---|---|---|---|---|
| **PRIMARY `H_Writers`**: three writers are worth more than twice the questions | (one writer − mixed 12 − doubling) ÷ one writer | 95% interval of the mean above 0 | below 0 | UNDETERMINED |

The interval is Student's, over the categories. No label uses a random draw.

**One test.** With every set left out in turn, some of this is arithmetic. Averaging three sets always takes a third off the squared miss, before the chance in the questions is paid. With 12 questions in every set, the number is 1/3 less 7/72 of one ratio: the variance between questions, divided by one writer's squared miss. So the study tests one thing: whether writers differ enough, beside the chance in their questions, for the mix to pay.

Two more numbers hang on the same ratio, with other multiples, and are printed with their intervals and **without a verdict**:

- *The same number of questions:* (one writer − mixed 12) ÷ one writer, with 4/72. It is about 0 when writers don't differ (a little under it in made-up answers), and above 0 as soon as they do.
- *Half the questions:* (one writer − mixed 6) ÷ one writer, with 10/72. It asks whether six mixed questions miss less than 12 by one writer.

They are no further evidence. An earlier draft gave the second one a verdict of its own (`DEVIATIONS.md`, Entry 2).

**Why this bar.** "Any gain at all" would be too easy, since writers never agree perfectly. The other way to steady a score is to ask more, and that costs twice the calls. If three writers bring less than that, more questions are the surer way to a steadier score. The bar is hard on purpose, and it asks more than a user of the mix needs: at the same number of questions a mix costs no extra calls. So a result under the bar doesn't say that a mix is useless.

In terms of style, the bar is one sixteenth of kappa, so 0.03. v0.75's style is over three times that. It holds for 12 questions against 24. With fewer questions the mix would need writers who differ more (one eighth of kappa for 6 against 12), and with more questions less (one thirty-second for 24 against 48).

**How much is possible.** The set left out has a leaning of its own that no recipe can foretell. Even if writers differed without limit, the mix would cut the miss in points by 18% at most. A cut from 24 to 21 points is a large one here. It isn't the fall of section 1, which compares two brands with each other over many writers.

**Printed beside them, without a verdict.** The misses in points, for each category too. The two numbers above. The closest single writer, picked after the fact. Style and kappa in these answers, and the table of section 1 made from them. Style for each pair of sets, with the pair that shares a maker. All three numbers without each set (then two sets give six each), without each model, without the brands that v0.80 marks for a tie, and with 5% and 20% in place of 10%. These keep the categories of the main test.

## 4. What the test can detect

Made-up AIs that name the five brands they like most, out of 18 to 44. Liking is fame, plus the model, the writer, the question and chance (`made_up_v1_45.py`, 400 worlds a row). "Same number of questions" is the mean of the first number without a verdict: how much smaller the mix's squared miss is than that of one writer's 12. Labels in % (confirmed / undetermined / falsified).

| World | Style | Miss, one / mixed 12 / mixed 6 | Same number of questions | `H_Writers` |
|---|---|---|---|---|
| Fame and chance alone | 0.00 | 9.5 / 9.5 / 11.7 | -2% | 0 / 0 / 100 |
| Questions differ, writers don't | 0.00 | 11.9 / 11.9 / 14.6 | -2% | 0 / 0 / 100 |
| The same, two writers with narrow sets | 0.00 | 11.5 / 11.3 / 13.7 | 1% | 0 / 0 / 100 |
| Writers don't differ, each model leans its own way on its maker's questions | 0.01 | 13.6 / 12.9 / 15.3 | 8% | 0 / 0 / 100 |
| Writers differ a little | 0.02 | 14.2 / 13.5 / 15.9 | 9% | 0 / 3 / 97 |
| Writers differ exactly at the bar | 0.03 | 16.0 / 14.7 / 16.9 | 14% | 6 / 94 / 0 |
| Writers differ somewhat | 0.07 | 19.3 / 17.1 / 19.0 | 21% | 100 / 0 / 0 |
| Writers differ about as in v0.75 | 0.13 | 24.2 / 20.8 / 22.3 | 26% | 100 / 0 / 0 |
| The same, two sets by one maker lean alike | 0.11 | 22.8 / 19.8 / 21.4 | 24% | 100 / 0 / 0 |
| Writers differ far more | 0.28 | 32.9 / 27.6 / 28.6 | 30% | 100 / 0 / 0 |
| Writers differ in 8 of the 16 categories | 0.07 | 19.1 / 17.0 / 18.8 | 12% | 0 / 100 / 0 |

Fame doesn't pass for a gain. When writers agree, the mix misses as much as one writer. With writers who differ a little the test is falsified although the mix has a squared miss 9% smaller with the same number of questions (13.5 points against 14.2), and the texts of section 5 are written for that. A model that leans its own way on the questions of its maker looks like a small difference between writers and gave no yes; the results without each model would show it. If writers matter in half of the categories only, the answer is UNDETERMINED, and the table by category shows why. The 95% interval held the row's mean in 92% to 96% of worlds with one kind of category.

**What we expect.** With v0.75's style the test is CONFIRMED. v0.80 differs: five names in place of a free answer, and sets that hold many kinds of question. Both could bring the style under the bar. In hotels it was near zero.

## 5. What each outcome would mean

| Result | What we write | What a client is told |
|---|---|---|
| CONFIRMED | Twelve questions by three writers, each with its own kind of question, missed less than 24 by one of them would, by calculation. We can't say whether the writers or the kinds of question did it | Your questions come from three sources that work in different ways, the same number from each. For steadiness that is worth more than twice as many from one source |
| FALSIFIED | Twelve questions by three writers, each with its own kind of question, missed more than 24 by one of them would, by calculation. We print beside it how the mix did with the same number of questions, and we can't say whether writers or kinds of question matter | Money for a steadier score goes into more questions first. Whether sharing them among several sources helps a little is in the table, and it costs no extra calls |
| UNDETERMINED | We can't say whether 12 questions by three writers, each with its own kind of question, are worth more than 24 by one. The table by category is printed | No advice from this study on several sources against more questions |
| No result of v0.80 | This study has none either | Nothing |

In every case the texts say "writers and the kinds of question they write" at first mention.

**Other explanations.** A gain can come from the writers, from the kinds of question they like, or from the wording, and this study can't tell which. All the sets come from AI models or from a rule on an AI model's words, and each maker's model also answers. No shopper wrote a question, and a mixed set may miss real shoppers' questions as much as any other.

**What no outcome shows.** That a share is right, or that it predicts sales.

**No early use.** v0.80 promises that nothing from it reaches a client or a sales text before its full table, answers and results are public. That holds here too.

## 6. One of a group of studies

On December 25, 2026 we began a group of twelve studies that make no new calls: v0.91 to v0.98 and v1.45 to v1.48. They use answers that the program had collected or was about to collect, and many of them use the same ones. This is one of them. Each has one main question and one rule for its result, fixed before the answers of its test were read for that question. A public register lists all twelve with their question and state: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`. We will report every one, whatever it shows, including those that were stopped before a result and those that were joined with another.

We don't correct the results for the number of studies, because each has a question of its own and none of them speaks for the group. The more questions we ask, the more likely it is that one gets a yes by luck. In made-up answers where there is nothing to find, this study says yes in 0% of cases (400 worlds in which writers don't differ), and in 6% if the gain is exactly as large as the bar. The register adds these figures up over the group, which gives the number of false yeses to expect if none of the twelve had anything to find. Any text that quotes this result says that it is one of twelve and gives the address of the register.

Studies that share answers also share their accidents: an odd week or a habit of the three models can move several of them at once. So two of them that agree don't count as two independent confirmations.

The test uses the answers of v0.80. This text was public before the first of them was collected. We score it after v0.80's own result is public and its second scoring program agrees, once, with v0.80's reader and its joins of spellings as published. If v0.80 has no result, neither does this study.

**What had been seen.** The AI model that drafted this text (Claude) had read v0.75's results and answers, v1.44's registration, and v0.80's registration, questions and scripts. A second session of the same model reviewed the kit and wrote the third scorer. It had read v0.80's registration, log and scripts, and no answer. The scripts compare the time of the anchor with v0.80's first call and refuse to score if the anchor is later.

**Its neighbors.** v0.80 compares mixed lists of 12 with one writer's for the brand that comes first (its §4), and a check of a printed margin compares its four sets (its `DEVIATIONS.md`, Entry 7). Both run first. This study measures shares only, and prints no order of brands and no number one.

## 7. Scoring

`score_v1_45.py` runs once, after the anchor and v0.80's result, and writes the commit it read. `score2_v1_45.py` then works out the three numbers with other arithmetic (every pair of questions, no shared function). The same AI session wrote both, and wrote the first one first, so a misreading of this text could be in both. There was one: neither applied v0.80's joins of spellings. A third program, `score3_v1_45.py`, found it. Another session wrote it from this text alone, in exact fractions, and froze it before it opened the others (`DEVIATIONS.md`, Entries 1 and 2). It checks the numbers beside the test too. If two programs differ, nothing goes out until the cause is found and written there.

## 8. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. v0.80's registration (§8) marks the brands with a known tie, and the results are also given without them.

**Ties with the makers of the models.** Samsung Electronics is an investor in Anthropic. Anthropic's Claude models wrote or worded two of the four sets, give a third of the answers and prepared this study. Alphabet, the owner of Google, is one of the largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds shares, resells OpenAI's ChatGPT Enterprise. The sources are in v0.80's `DEVIATIONS.md`, Entry 0.

**Financial interests.** Third System, the author's research entity, offers paid brand diagnostics. A result here changes how they are made.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the scripts and the tests. The author takes responsibility for the publication.

## 9. Order of events

After the tag nothing in `prereg/` or `scripts/` changes, and the scripts check it. Later changes are dated entries in `DEVIATIONS.md`. Anything worked out beyond this text is labelled post hoc. Whatever comes out is published.
