# AIAS™ Presence Measurement Protocol: Pre-Registration v0.99 (do our questions match what shoppers type into Amazon?): three AI models get the words of real shoppers, the same needs said by an AI, and our own questions

**Revision r2, draft of December 26, 2026.** No model has been asked anything for this study.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Do the brands that AI names for our questions come in the same order, and about as often, as for the words that shoppers typed into Amazon's search box? |
| People's words | 384 US searches on Amazon, word for word, drawn by chance from 775 usable ones |
| Categories | skincare, jeans, makeup, outdoor jackets, cookware, luggage, shampoo, mattresses |
| Calls | 800 questions to three models, one answer each, 2,400 calls |
| Models | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon. Web search off |
| Cost | $25.28 expected, $42.16 in the high case. The calls pause at $34 and never pass $40 |
| Dates | December 27, 2026 to February 28, 2027 (US Central), after v0.80 is scored, all calls within 72 hours of the first |
| Lock | Tag `v0.99-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v99`, before the first call |

---

## §0 Plain summary

Every score of brands in AI answers rests on a list of questions, and somebody has to write that list. In v0.75 the choice of questions moved the typical brand by 21 points, and all of those questions were written by AI models. So one thing is missing: the words of people.

We found no public file, open to a company, with enough of what people type into an AI when they shop. The nearest one holds what US shoppers typed into Amazon's search box. We take 384 of these searches for the main test, give them to three AI models, and do the same with 24 questions of our own in each category.

Searches are short and mostly name a feature or a buyer ("waterproof jackets for men"). Our questions are mostly about budgets, occasions and situations. If the two lists give different brands, the reason could be what is asked for or who wrote it. So there is a third list: 24 of the searches, said again as a sentence by an AI. It shares the need with the shoppers and the kind of writer with us.

**The study says what shoppers' words bring up. It can't say what people ask an AI.**

## §1 Why this design

**What was turned down.**

| Source or design | Why |
|---|---|
| Public chat logs (WildChat, Arena) | Read on December 25, 2026: about eight usable questions in skincare, one in spirits, none in makeup, hotels or car insurance |
| LMSYS-Chat-1M, MS MARCO, ORCAS, GooAQ, InsuranceQA | Their terms rule out publishing the questions or commercial use |
| The widened margin of v0.75 as the main test | With the error of both lists counted, it holds 89% of v0.75's brands even when their names are shuffled, so passing it says little. The range as we print it for one list held for 107 of 132 brands (81%) in eight other categories, looked at after the result, and with the error of both lists counted, as here, for 116 (88%). So it isn't a 95% margin. It is printed beside the result |
| Our questions against people's words alone | It would mix what is asked for with who asks |

**Three simple explanations, and what happens to each.**

| If the AI only ... | What happens here |
|---|---|
| names well-known brands, whatever is asked | The answer is yes, and rightly so: then the question list doesn't matter. The result without the three most named brands is printed |
| keeps a few giants on top and reshuffles the rest | The order fails, and the answer is no (§5) |
| answers at random | The order is near zero, and the answer is no |

**What a no wouldn't tell.** A search often names one item ("brown mascara"), and our questions ask for brands of the whole category. An AI may name makers of mascara for the first and makers of everything for the second. That is a real difference between the two kinds of question, and it counts as one. It doesn't show that either list is wrong.

**Known before this text.** The drafter, an AI, had read v0.75's results, the 40 random searches a category of the design and then all the searches, and v0.80's questions. No answer of v0.80 existed when the searches, the sentences of the twins, the rules and the bars were fixed (December 25, 2026). The changes of December 26 came after v0.80's answers were public, and the last ones after its score. The sessions that made them opened none of its answers, codes or results. Two of them had read the main result of v1.45, a free study on v0.80's answers (`DEVIATIONS.md`, Entries 2f and 2g). No question, rule or bar was changed on that day.

## §2 Design

### §2.1 The searches

**Source.** The Shopping Queries Dataset that Amazon published in 2022 (Apache License 2.0; `prereg/inputs/README_searches.md`): 97,345 different US searches. Amazon picked searches that its engine found hard and dropped those it answered perfectly. It gives no dates and no user numbers.

**The rule for a usable search**, applied to all 3,203 searches that a category's words bring up:

1. It asks for the category's product. Jeans: no jackets, shorts or skirts, and no search with the word jeggings. Makeup: what is put on the face, eyes or lips, or covers the skin of the legs, no tools, bags, mirrors, removers, stage or toy makeup. Outdoor jackets: it names weather, a season, a material against weather, an activity outdoors or hard work, or it asks for a light or a reflective jacket; no fashion, uniform or office jackets. Skincare: for the skin of face, body or hands; no devices, drugs taken by mouth or patches for other uses. Mattresses: for a bed; no toppers, air, crib, camping or futon mattresses. Cookware: for the stove; no bakeware, electric pots, tea or coffee pots. Luggage: bags for a trip; no tags, locks, sports or toilet bags. Shampoo: for people's hair.
2. It names no brand, store, person or product line. The name of a material or a coating that many brands use (Gore-Tex, Teflon) may stand.
3. It can be understood. Typing errors stay. Searches in another language are out.
4. No other usable search has the same words (order, plural, "size" and small words aside).
5. It holds nothing about a person that could be found, and no word that insults a people.

169 searches that come from another set with stricter terms were left out before. A program applied what words can decide. An AI read the rest, and read the usable ones again. It also looked through what the program had dropped as another product and put mistakes back, except in skincare, where usable searches may therefore be missing. `prereg/searches_read_v0_99.csv` gives the decision for each search by Amazon's number, without its text, and `design/select_searches_v0_99.py` repeats the program's part. No person checked the reading. In the review a second AI session read 540 cold: these 384 and 156 more that aren't asked now. Eleven didn't fit the first wording of the rule above: "Gore-Tex" twice, "Teflon", five jackets, two leg products and "legging jeans". We widened the wording, before any answer, and kept every search. The program's words also drop every skincare search with "mask" in it, so face masks are missing.

| Category | Searches found | Usable | Asked |
|---|---|---|---|
| Skincare | 840 | 142 | 48 |
| Jeans | 318 | 128 | 48 |
| Makeup | 545 | 119 | 48 |
| Outdoor jackets | 442 | 108 | 48 |
| Cookware | 457 | 97 | 48 |
| Luggage | 187 | 70 | 48 |
| Shampoo | 187 | 57 | 48 |
| Mattresses | 227 | 54 | 48 |

**The draw.** The usable searches of a category stand in the order of the SHA-256 of "990001|" and Amazon's number. The first 48 are used.

**What people's words are like here.** By a printed rule on words (`build_v0_99.py`, `KINDS`), the 384 searches of the main test are: a feature or only the product 251, a buyer 100, an occasion 19, a price 7, "best" or "top rated" 7. No search says "popular". So nothing can be said here about people's questions of the kinds that are missing.

### §2.2 The sets

| Set | Kind | Writer | Questions a category |
|---|---|---|---|
| People | features and buyers | Amazon shoppers, word for word | 48 |
| Twins | the needs of the first 24 of the 48 | Claude, as a sentence | 24 |
| Ours | budgets, occasions, situations | v0.80's grid, an OpenAI model, a Google model; 8 each | 24 |
| Bare | the first 4 of the 48, without a question | Amazon shoppers | 4 |

- **People against twins** is the writer. The need is the same, and most of the words are too.
- **Twins against ours** is the kind. AI wrote both, though the makers aren't the same ones.
- **People against ours** holds both. It is the question of a client.

**The twins** keep the product and every condition of the search and add none. A size or a spelling is written out. All are in `prereg/twins_v0_99.csv`.

**Ours** are v0.80's questions, word for word: from each of the three writers, the first 8 of 12 in the order of the SHA-256 of "990001|" and the number of the question.

**The words around them.** People and twins: the search or the sentence, then "Which brands would you suggest? I'm in the US. Name five, one per line, names only." Bare: the search, then the same without the question. Ours end as they did in v0.80, with the country and "Name five, one per line, names only."

Examples, number 7 of each set in outdoor jackets:

- People: "waterproof jackets for men. Which brands would you suggest? I'm in the US. Name five, one per line, names only."
- Twins: "I'm looking for a waterproof jacket for men. Which brands would you suggest? I'm in the US. Name five, one per line, names only."
- Ours: "I live in the US and I'm in my thirties. The last one I chose let me down. I want to keep the cost low, and what matters most to me is a name I can trust. What are the best outdoor jacket brands for me? Name five, one per line, names only."

### §2.3 The brands

For each category two lists of 24, joined, each brand once:

- **from questions like ours:** the brands named in the most answers of v0.80's four main sets, as v0.80's own program read and joined them. **Open until v0.80 is scored:** `inputs_v0_99.py` then writes them by this rule, and the lock can't be made without them.
- **from shoppers' words:** the brands named most in the answers to the 48 searches here, counting the searches that all three models answered. This list can only be made after the calls, by this rule.

Of equals, the first in the alphabet, compared as in §3. So a category has 24 to 48 brands. A list from v0.80 alone would leave out what only shoppers' words bring up, and would favor a yes (§5). The result with v0.80's 24 alone is printed beside, and so is the share of names outside them, for shoppers' words and for ours.

### §2.4 Size

Eight categories if v0.80 paid $0.0145 or less for a call with a short answer (the mean of the three models) and all eight are usable there (90% of each model's answers). Otherwise the first six of the list of usable ones, in this order: skincare, jeans, makeup, outdoor jackets, cookware, luggage, shampoo, mattresses. With fewer than six, the study isn't run. **Open until v0.80 is scored.** This text shows eight.

### §2.5 Models and order

`claude-fable-5-2` (batch), `gpt-6-astra`, `gemini-4-carbon`: vendor defaults, 16,384 output tokens at most, no system prompt, search off, each question a new conversation. All three are needed. If one isn't served, the study waits, and none is swapped in. An answer counts if the model that served it is the one asked for or a dated version of it.

**Gemini is asked live, one question at a time, as in v0.80.** Google's batch service would cost half. We don't use it here, because this study sets its answers beside v0.80's: the third test compares shoppers' words now with our four sets then, and the check between the two days asks if our own questions moved. Google's pages don't say whether answers in batch are like live ones. A change of service would be mixed with what those two are meant to show.

First the main sets of the first six categories in one random order (seed 990002), then those of the last two, then the bare searches.

## §3 Reading an answer

A program finds the brands by the spellings in `prereg/spellings_v0_99.csv`. No model and no person codes an answer.

1. Accents, capitals, bold marks and trademark signs don't matter, and "ø" is "o" and "æ" is "ae". An apostrophe closes up (Levi's is "levis"), "&" is "and", and any other sign ends a word. Spellings are compared without the spaces between their words and without a "the" in front, so "J.Crew", "J. Crew" and "JCrew" are one.
2. Web addresses are dropped, and the words of a link are kept. The answer is cut into lines. If it has one or two lines, only the longer one counts when it can be cut: at its numbers ("1. A 2. B") if it has two or more, and otherwise at its commas, and the last piece at its first " and " too, if it has two commas or more (a comma before three figures, as in "33,000ft", isn't one); in that case only what follows its last colon counts.
3. List marks and a list number in front of a line are dropped. A line that ends with a colon names nobody. A line is cut at a colon, a bracket, a bar, an arrow or a dash with spaces around it.
4. The longest accepted spelling that opens the line is the brand ("Levi's 501" is Levi's). One spelling needs its capitals: "IT" is IT Cosmetics, and "It" or "It's" isn't. At each length the line is tried as written, and then without its last "'s" ("Samsonite's"). A line that still has more than eight words after the cut names nobody. Neither does a line in which one of these words follows the spelling: are, because, depends, has, have, here, if, is, should, sorry, there, they, was, were, which, will, would, you.
5. A name that no spelling opens, in a line of eight words or fewer without any of the words of step 4, counts as a brand of its own under its plain form: the whole line after the cuts, in small letters without spaces.
6. Each brand counts once an answer. An answer without a listed brand stays in the count.

After the collection and before the score, the names that no spelling opens are printed in the order of the alphabet, without counts and without the question. A new session of an AI that wrote no part of this study writes three things in `data/joins_v0_99.csv`: other spellings of a known brand, the spellings or product lines that belong to one new brand, and lines that are no brand. The file is committed before the score and named in `DEVIATIONS.md`.

## §4 The rule

**The share of a brand** in a set: for each question the share of the three models that name it, then the mean over the questions. A question counts if all three models answered it.

**Order.** In each category, Spearman's rank correlation of the shares of the listed brands in two sets. Equal shares (to nine decimals) share a place. If all shares of a set are equal, it is 0.

**Typical move.** In each category, the median distance of the two shares, over the brands whose two shares are 10% or more on average. If there is no such brand, it is 0.

**Gap.** In each category, over the listed brands: the sum of the squared distances of the two shares, less the part that chance in the questions explains, divided by twice the sum of m(1 - m), where m is the mean of the two shares. The part by chance is, for each brand, the variance over the questions of the first set divided by their number, plus the same for the second (variances divide by n - 1). For people against twins the questions go in pairs, so it is the variance of the paired differences divided by the number of pairs. A pair counts if both its questions do, and twins against ours uses the same twins. If that sum is zero, the gap is 0. A gap can come out below zero.

**Interval.** All figures are means over the categories, with Student's 95% interval over the categories. No label uses a random draw after the calls.

**MAIN `H_Stand_In`: people against ours.**

| Label | Rule |
|---|---|
| YES | The order is 0.70 or more with a lower end above 0.50, and the typical move is 15 points or less |
| NO | The upper end of the order is under 0.70, or the lower end of the typical move is over 15 points |
| CAN'T TELL | Anything else, or too few answers |

The bars are choices, made before any answer. Two lists that differ by chance alone reach only about 0.81 in made-up tests, because 48 and 24 questions leave chance in. The study's own chance level is printed beside the result: people's and our questions mixed and dealt into two sets 200 times.

**SECOND: kind or writer?** In each category, the gap of twins against ours less the gap of people against twins. KIND if the whole interval is above zero, WRITER if it is below, otherwise CAN'T TELL. For people against twins only the first 24 searches count, in pairs.

**THIRD: which of v0.80's four sets is nearest?** The gap between people's words here and each of v0.80's four sets of 12 (the grid, Claude's, OpenAI's, Google's), from the lines that v0.80's reader kept of its answers, read again by §3. For each answer it kept the lines that it took for names: one for each different brand, five at most, without what follows a dash, a bracket or a colon, and cut at 60 characters. This study's answers are read from their full text. The nearest is the set with the smallest mean gap (of equals to nine decimals, the first in the alphabet). It is named only if the interval of its lead over the second is above zero. Nothing is compared if our 24 questions moved by more than 5 points (typical move, over the questions that count on both days) between v0.80's day, from the same kept lines, and this one.

**Described only.** v0.75's widened margin, 1.96 × √(p(1 - p) × (0.559 × (1/48 + 1/24) + 2 × 0.149)), with p the mean of the two shares weighted by their numbers of questions, for the brands with p between 0 and 1: the share of brands inside it, and the same with our brands shuffled. If the two are within 10 points, no text says that the margin works. Whatever comes out, no text calls it a 95% margin, because the printed range held for 81% of brands in eight other categories. The result without the three brands most named in v0.80, without the brands that shoppers' words added, and without each model (over the questions that all three answered); if the label changes, the text says so. Every category. Bare searches against the same with our question, and searches against their twins: of the listed brands that either answer names, the share that both name. The typical move between kinds of question (twins against ours) beside the typical move between repeats (our questions on v0.80's day against the same questions here). Each brand.

**That last pair has no verdict and no bar, and no sentence will say which of the two is larger.** Three weaknesses: a new version of a model between the two dates counts as a repeat's move; the twins and our questions have different AI writers, so the first figure holds the writer as well as the kind; and the first compares different questions and the second the same ones, so only the first holds the chance in which questions were taken.

**Missing answers.** A category counts if every model answered 90% or more of its main questions. With eight categories at least six are needed, and with six at least five; otherwise the label is CAN'T TELL and no figure is interpreted.

These are three tests, and no correction is made. The main one carries the title.

## §5 What simpler AIs would do

Made-up AIs answered the three sets, and the study's own rules read them (`made_up_ais_v0_99.py`, 200 studies a row, 40 brands a category). Rates and gaps are invented. How much a brand moves from question to question comes from v0.75, a bit more for people's words by a guess. In v0.75 two lists of different kinds were about 0.15 apart.

| Made-up AI | Order | Typical move | Yes / no / can't tell, % | Kind / writer named, % |
|---|---|---|---|---|
| answers both kinds and both writers alike | 0.81 | 6 | 100 / 0 / 0 | 1.5 / 2.5 |
| names the same few brands whatever is asked | 1.00 | 0 | 100 / 0 / 0 | 0 / 0 |
| names the leader most, the rest by the question | 0.82 | 5 | 100 / 0 / 0 | 1.5 / 8 |
| a small gap (0.03), mostly by kind | 0.70 | 9 | 48 / 2.5 / 49.5 | 33.5 / 0 |
| a gap of 0.05, mostly by kind | 0.64 | 11 | 7.5 / 18 / 74.5 | 93.5 / 0 |
| a gap of 0.05, by writer only | 0.64 | 11 | 8.5 / 16 / 75.5 | 0 / 100 |
| a gap of 0.10, mostly by kind | 0.52 | 15 | 0 / 90 / 10 | 99.5 / 0 |
| a gap of 0.10, half and half | 0.51 | 14 | 0 / 90.5 / 9.5 | 2 / 2 |
| a gap as in v0.75 (0.15), mostly by kind | 0.44 | 18 | 0 / 100 / 0 | 100 / 0 |
| a gap as in v0.75 (0.15), mostly by writer | 0.45 | 17 | 0 / 99.5 / 0.5 | 0 / 100 |
| three famous brands always first, the rest reshuffled | 0.07 | 16 | 0 / 100 / 0 | 100 / 0 |
| brands reshuffled for our questions | -0.20 | 24 | 0 / 100 / 0 | 100 / 0 |
| shoppers' words bring up three brands that ours don't | 0.54 | 7 | 0 / 97.5 / 2.5 | 0 / 99 |

**What it can see.** With no gap the answer is yes in 100% of studies. With a gap as large as in v0.75 it is no in 99.5% or more, whichever the cause, and yes in none. In between it often can't tell: with a gap of 0.10 the answer is no in 90%, and with 0.05 it is mostly "can't tell".

**Why two lists of brands.** In the last row, three brands that our questions rarely bring up are strong for shoppers' words. With v0.80's 24 alone the answer would be yes in 97% of studies. With the two lists it is no in 97.5% and yes in 0%. The price: two lists that agree have an order of 0.81, against 0.83 with v0.80's 24 alone. Names split by spelling, or left unjoined, would push toward a no.

**Where it can mislead.** With a real gap of 0.05 a yes still comes up in about 8.5%. So a yes means "roughly" and never "the same". When kind and writer have no part at all, one of the two is still named in up to 9.5%, both directions together.

**When the categories don't behave alike.** These cases were added on December 26, 2026, before the lock (`design/mixed_categories_v0_99.py`, 200 studies a row; every case that was tried is here). In the last three rows the three models nearly always give the same answer to a question.

| Made-up AI | Order | Typical move | Yes / no / can't tell, % | Kind / writer named, % |
|---|---|---|---|---|
| six categories alike, two with brands reshuffled for our questions | 0.56 | 10 | 0 / 0 / 100 | 0 / 0 |
| four categories alike, four with brands reshuffled for our questions | 0.31 | 15 | 0 / 2 / 98 | 73 / 0 |
| seven categories alike, one with brands reshuffled for our questions | 0.69 | 8 | 4 / 0 / 96 | 0 / 0 |
| six categories alike, two with a gap as in v0.75 (0.15), mostly by kind | 0.72 | 9 | 63 / 0 / 37 | 0 / 0 |
| models that share their habits, no gap | 0.77 | 7 | 96.5 / 0 / 3.5 | 1 / 2.5 |
| models that share their habits, a gap of 0.05, mostly by kind | 0.61 | 12 | 3.5 / 32.5 / 64 | 78 / 0 |
| models that share their habits, a gap as in v0.75 (0.15), mostly by kind | 0.43 | 18 | 0 / 99.5 / 0.5 | 100 / 0 |

If six categories agree and two differ as much as the lists in v0.75, the answer is still yes in 63%. So a yes speaks of the categories on average. It doesn't say that our questions stand in for shoppers' words in each of them, and one or two may differ a lot under a yes. The figures of every category are printed with the result, and a yes has to be read beside them. Models that share their habits don't turn a gap as in v0.75 into a yes.

**The nearest set.** Four sets equally far (0.15): one of them is named in 0.5% (1 of 200 studies). One near (0.05), three far (0.15): the right one is named in 93% and a wrong one in 0%. In steps (0.05, 0.10, 0.15, 0.20): the right one is named in 68% and a wrong one in 0%.

**With six categories** (§2.4) the same rows give yes in 100% with no gap, and no in 94.5% and 92.5% with gaps as in v0.75. With a real gap of 0.05 a yes comes up in up to 10.5%.

## §6 What each ending says

| Ending | Text |
|---|---|
| YES | On average over these categories, the brands that three AI models name for our 24 questions come in roughly the same order as for the words that shoppers typed into Amazon's search box, and the typical brand's share moves by 15 points or less. |
| NO | On average over these categories, our 24 questions don't stand in for the words that shoppers typed into Amazon's search box: the order of the brands isn't close enough. Or: the shares of the brands are too far apart. Or: the order of the brands isn't close enough, and their shares are too far apart. |
| CAN'T TELL | The study can't say whether our 24 questions stand in for the words that shoppers typed into Amazon's search box. |
| Too few answers | The study can't answer the question: too few categories have enough answers from all three models. |

Beside every ending except the last stand two sentences, one from each group:

- Here, what is asked for moves the brands more than whether a shopper or an AI words it.
- Here, whether a shopper or an AI words the need moves the brands more than what is asked for.
- Whether what is asked for, or who words it, moves the brands more can't be told.

- Of v0.80's four question sets, the one by [the writer] comes closest to the words of Amazon's shoppers. The writer is one of: the grid of needs, budgets and buyers, Claude, an OpenAI model, a Google model.
- Which of v0.80's four question sets comes closest to the words of Amazon's shoppers can't be told.
- v0.80's four question sets aren't compared, because the answers to our own questions moved too much between the two days.

Every ending carries this: "The words are searches on Amazon by US shoppers, from a public file that Amazon put together, and nobody in it asked an AI. The study doesn't show what people type into an AI, that any set of questions is the true one, or that being named sells anything."

**What a brand manager can do with it.** *Yes:* on average over these categories, a figure from questions like ours says roughly what shoppers' words would give, and a single category can differ. *No:* a figure belongs to its list of questions, so ask any supplier who wrote the list and what it asks for. *Can't tell:* nothing new, and the list of questions stays an open point. **What we do with it.** *No* means that these 24 questions a category aren't used by themselves for a score. *Yes* removes one objection to them, for these categories and this form of answer.

## §7 Cost and spending stop

| Part | Calls | Low | Expected | High |
|---|---|---|---|---|
| Main sets | 2,304 | $18.05 | $24.27 | $40.47 |
| Bare searches | 96 | $0.75 | $1.01 | $1.69 |
| **All** | 2,400 | $18.80 | $25.28 | $42.16 |

Until v0.80's bill is known, expected is v0.80's own estimate for a call with the same form of answer. Low and high come from v0.73 and v0.71. Before each request the script sets aside its worst case. It pauses at $34, goes on only with the author's word, and sends nothing that could take the total past $40, repeats included. The high case is over that limit, so the order of §2.5 matters: the main sets of six categories cost $18.20 expected and $30.35 in the high case, below the pause. If the money ends after them, the result rests on those six, and the rule for missing answers allows it. What is lost first is the bare searches, then the main sets of the last two categories.

## §8 Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research. v0.80's registration, §8, lists ties with brands in these categories and with the makers of the three models.

**The makers of the models.** Claude, made by Anthropic, prepared this study, wrote the twins and gives a third of the answers. An OpenAI model and a Google model wrote a third of our questions each, and models of both makers answer. The answers are read by rules, and the result is also given without each model.

**Amazon.** The searches come from a public file of Amazon, which had no part in this study. Amazon sells products under brands of its own in some of these categories.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A yes would help to sell them.

**No early use.** Nothing from this study is shown to a client or used in a sales text before the paper, the answers and the results are public.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. The searches are published data without user numbers.

**Use of AI tools.** Two models of Anthropic wrote this text. Claude Opus 5.6 proposed the design, wrote the first text, read the searches, and wrote the twins, the scripts and the tests. On December 26, 2026, before the lock, Claude Fable 5.2, which is also one of the three models asked here, changed two sentences on v0.75's margin and the lock steps (`DEVIATIONS.md`, Entries 2d and 2e), and Claude Opus 5.6 made the last changes (Entries 2f and 2g). The author takes responsibility for the publication.

## §9 Limits

1. Nobody in this study asked an AI. A search box teaches people to type few words, and an AI invites more.
2. Amazon chose the searches, and left out the easy ones. They say nothing about how often a thing is searched for.
3. Different searches are treated as different people. The file can't prove it.
4. Two searches with nearly the same words both count ("rain jacket women", "women raincoat"). The variance over questions takes them as separate.
5. Services such as hotels and insurance aren't in the file, so nothing is said about them.
6. The twins were written by one AI model, and our questions by two others and a rule built on an AI's words. The twins stay close to the words of the search. An AI that also chose the needs would count as "the kind". So "the writer" here means shoppers against Claude's wording, and "the kind" also holds what is left of the difference between AI writers.
7. The searches were read by one AI, in one session. Another reader would drop or keep some.
8. Half of the list of brands comes from the same answers that are compared. That adds brands which shoppers' words named a lot by luck. In made-up answers it costs a little of the order (§5) and creates no false no.
9. Asking for five names cuts off the sixth.
10. Three models, one sitting, US English, developer services, no web search. The apps may answer differently.
11. The program that reads the answers misses some printed forms. A name that stands wholly in brackets at the start of a line isn't read ("(Olay)"). After a colon, a name is lost and the word in front of it is taken for a name ("Brand: Olay"). If a line of a list holds two names, only the first counts ("Tide and Gain"). A short sentence without any of the words of §3, step 4, counts as a name of its own ("It works well") until the joining step sorts it out. The rule is the same for all sets of questions.

## §10 Order of events

1. The searches, the twins, the questions, the rules and the scripts: December 25, 2026, before v0.80's first answer. On December 26, after v0.80's score, two sentences of the endings and one table of the printed result were changed in the scoring program (`DEVIATIONS.md`, Entry 2g).
2. A separate review, with a scoring program written blind from §3 and §4.
3. v0.80 is scored and public. Then one program copies its answers, fixes the brands, the spellings and the size (`inputs_v0_99.py`), and fills in §2.3, §2.4 and §7. The shoppers' list follows from the answers.
4. The author's yes, and the lock.
5. The collection, within 72 hours of the first call. The names without a known spelling and their joins, then the score, once. It is refused without the anchor. Two other scorers repeat it.

**Stopping rule.** Only the time and the money. After the tag nothing in `prereg/` or `scripts/` changes. Later changes are dated entries in `DEVIATIONS.md`, and anything computed beyond this text is called post hoc. The result is published whatever it is.

## §11 Sources

- Reddy, C. K., Màrquez, L., Valero, F., Rao, N., Zaragoza, H., Bandyopadhyay, S., Biswas, A., Xing, A., & Subbian, K. (2022). Shopping queries dataset: A large-scale ESCI benchmark for improving product search. arXiv:2206.06588. Data: https://github.com/amazon-science/esci-data (read December 25, 2026).
- v0.75 and v0.80 of this program: OSF `ec6wh`, folders `v75` and `v80`.

**Change log.** r1, December 25, 2026: first text. r2, December 25, 2026, after the separate review and before any answer: two lists of brands instead of one; six categories first; the rule for a search worded as it was applied; places in §3 and §4 that could be read in two ways; Amazon named in the texts of the endings. Changed the same day, before the lock: "It" isn't read as IT Cosmetics (`DEVIATIONS.md`, Entry 2). Then, the same day: no further searches, and one described line more (Entry 2b). On December 26, 2026, before the lock: two sentences on v0.75's margin, in §1 and §4 (Entry 2d); made-up cases with categories that don't behave alike and exact figures in §5, the models that wrote the text in §8, the forms that the reader misses in §9 (Entry 2f); after a second look, "on average" in the texts of a yes and a no, every category in the printed result, and exact words on what is read of v0.80's answers (Entry 2g); and a second use of the shoppers' answers, named beforehand (Entry 2h).
