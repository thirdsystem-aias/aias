# AIAS™ Presence Measurement Protocol: Pre-Registration v0.87. Does a buying situation lift one brand alone in AI answers?

**Draft r1 of December 25, 2026, before the lock.** This is a **re-analysis**. The answers exist, are public, and have been used in other studies (section 2). It adds no answer, calls no model and costs nothing.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | When a buying situation brings a brand up in AI answers, is it that brand's situation, or does a rival of the same type do as well there? |
| Data | 2,268 archived answers of v1.28 and v1.29 (December 2026): 13 categories, 14 or 28 situations each, three AIs, three runs, web search off |
| Main figure | How many points more the situation lifts the brand than the closest rival of its type, in an AI that wasn't used to find the pair |
| Bar | 10 points, set here |
| Lock | Tag `v0.87-prereg-r1` on origin, a deposit at OSF `ec6wh`, folder `v87`, then an anchor file. The scorer refuses to run before all three |

## 1. Why

Marketers are told to link a brand with buying situations. The theory behind this program goes a step further: it says that a brand can own a situation in AI, so that the phrase alone brings the brand up, and it advises a brand to own one or two. Nobody in the program has tested that.

The simplest rival story is that the type owns the situation. Somebody with a canceled flight needs a cheap bed, and any economy hotel fits. If so, a brand gets the situation for being that type of brand, and "own it" is the wrong advice. A second rival story is fame: a famous brand is named everywhere. A third is that each AI has habits of its own.

The nearest outside work that was found reports that three AIs share the top brand on 57% of 250 questions, against 6% by chance (arXiv:2606.23057, read as a summary). It has no comparison with rivals of the same type.

## 2. What has been seen of these answers

| Who | Study | What was seen |
|---|---|---|
| Everybody | v1.28 and v1.29 | The answers and their coding are public at OSF. Published: how broadly each brand is named across situations, and that breadth didn't carry from one set of situations to another in the product categories (correlation 0.02) |
| Everybody | v1.28 | The public table holds one number a brand on whether its namings lean to one group of situations |
| Everybody | v1.28, v1.29 | Two runs of one question share many more brands than two different questions do. So it's known that the situation changes who is named |
| Everybody | v1.37 | Which pairs of brands are named together, with counts for some named pairs and the pull of single questions on the total. Pairs that go together in one set of situations tend to do so in another (reliability 0.58). Brands of one type were named together 1.37 times as often as others, with types assigned **after** the results were seen, and pairs still repeated with the type taken out (0.47). This makes "a rival does as well" more likely than it would be without that knowledge |
| The AI session that wrote the question | internal note, December 24 | The published results above. Its note says it opened no answer |
| The AI session that wrote this text and the first set of labels | this one | Labels first: they were written from brand names and public facts and committed (ec600970) before this session opened the list of situations or v1.37's results. Two car insurance situations had shown up in a file listing by then (repairs after any accident; a cheaper premium), and the question's first sketch, which says that a stranded traveler may bring up every budget hotel, had been read. After the labels: the wording of the situations, the v1.37 figures above, and no answer and no naming rate of any brand. To check that the files load, the coding ran on the real answers and printed only the numbers of answers, models, brands and situations |
| The AI session that reviewed this study | this one | The second set of labels first, from the list of names and the rules for labeling alone, committed (2f312f0c) on a branch that didn't hold the first set. Then its own scorer, from this text alone, committed (e3d11d81) before it opened a script of the study. After that: the scripts, v1.37's paper and code with its list of types, the question's first sketch, and the names of the questions. No answer and no naming rate of any brand |
| The author | the program's record | He has seen published results of v1.26, v1.28, v1.29 and v1.37. The record doesn't say whether he looked at single situations |

Nobody is known to have computed this study's figure. The files are public, so that can't be proved. Both labelers are the same model, of the same family as one of the three AIs measured. They may share its picture of which brands belong together, and their agreement says less than that of two people would.

## 3. Data and labels

**Answers.** Five product categories from v1.29 (high-end headphones, skincare, cosmetics, cars, premium spirits; 28 situations each) and eight service and retail categories from v1.28 (car insurance, hotels, grocery, fast food, clothing and department stores, pharmacies, convenience and fuel, luxury fashion; 14 each). A question reads: "I need to tow a small boat on weekends. Which car brands would you suggest buying new? Name several brands." The control questions without a situation are left out. The AIs are Claude Fable 5.2 and GPT-6 Astra everywhere, Gemini 4 Carbon for the products and Gemini 4 Argon for the rest. The input script of v1.37, at the commit of its lock, reads and codes the answers unchanged; every file is checked against its SHA-256.

**Types.** 271 brands, each with the type a shopper would see: burger chains, drugstore makeup, regional insurers. The file is `types_v0_87.csv` (SHA-256 `d5463a764dceec92c77d15678c774530270e96c1cf3ae5601ac8fc7c5ae7e3bd`). A brand with fewer than two others of its type is out of the test, and so are closed brands that stand alone.

**A second set of labels.** The separate reviewer labeled the same 271 names from `brands_blank_v0_87.csv` and `TYPE_RULES_v0_87.md` before opening the first set (`types_second_v0_87.csv`, SHA-256 `88fea8342da33187603f6edc9f453738d0dcd1da8747c237609a23a79cec7428`). With the types of the two sets paired off, 244 of 271 brands (90%) got the same one; kappa is 0.87, with chance counted within each category. Five categories match in full. The most differences are in hotels (5), grocery, and fast food (4 each). No label was changed afterwards. Both sets have to give the same word, or the result is undetermined.

**What is left in the test.** The first set keeps 244 brands in 46 types, the second 235 in 46, both in all 13 categories. Types of three brands number 10 and 15. The brands that leave are mostly pairs, such as truck stops, jewelers and pizza chains. How many categories reach three finds isn't known before the scoring.

## 4. The test

1. For each AI, brand and situation: the share of the three runs that name the brand. Its **lift** is that share less the brand's average share in its other situations, in the same AI. General fame is taken off here, since a famous brand is named in the others too. A brand named in more than half of its other situations can't reach step 2 at all: the number of such brands is printed.
2. Two of the AIs find the pairs: a brand and a situation whose lift, averaged over the two, is **50 points or more**.
3. Among the other brands of the type, the **closest rival** is the one with the highest lift in that situation, averaged over the same two AIs. Ties are averaged.
4. The third AI judges. The gap is the brand's lift there less the closest rival's lift there. The third AI took no part in choosing either, so neither gains from the luck of three runs or from a habit of one AI. **A quirk that all three share does count as a link**, whether it comes from the text they learned from or from the wording of the question (section 6).
5. This is done with each AI as the judge. All finds of a category are averaged, whoever judged. A category with fewer than three finds leaves.
6. The main figure is the average over categories, with a 95% interval from Student's t over categories.

| Word | Rule |
|---|---|
| **LIFTED ALONE** | The whole interval is at or above 10 points |
| **NOT LIFTED ALONE** | The whole interval is below 10 points |
| **UNDETERMINED** | Anything else; fewer than 8 categories; or the two sets of labels disagree |

One question, one figure, one word. Ten points is a judgment: with three runs an AI, one naming more is 33 points in one AI, and a lead under 10 on average is too thin to build a plan on.

**Why the word isn't "owned".** The draft said OWNED. The review found a made-up world in which that word is false every time: one giant in each type is named nearly everywhere, and situations lift the lesser brands. The giant can't be lifted, so the lesser brand passes, and the giant is still named more often there. The word now says what is measured.

**After LIFTED ALONE**, one more line says whether "own" may be used. In the same finds, the third AI's plain share of namings for the brand is compared with that of the rival of its type that the other two AIs name most there. If the whole interval of that gap is above zero, the brand is named more than any listed rival. If it's wholly below zero, a rival is named there more often. Otherwise it can't be told. Only the first allows the word "own".

**After NOT LIFTED ALONE**, one more line says where the lift goes, by the bar of 10. If the brands' own lift in the third AI is wholly under 10, the links don't carry over to a third AI. If they lead the two rivals nearest to them in fame by 10 or more, a few brands of the type share the situation. If that lead is wholly under 10, brands of the type and of like fame have it too. Fame is the average share over all situations in the two finding AIs.

**What LIFTED ALONE can't say.** That advertising built the link. One brand may be lifted because it alone sells what the situation needs, and that counts here like any other reason. Nor that the link would hold if the situation were put in other words.

## 5. Printed beside it, with no verdict

- The gap without each category in turn, with each AI as the judge, with cuts of 40 and 60 points, for products and services apart, and without the second set of product situations, many of which hold no need ("while folding laundry").
- The gap for types of three or four brands and for larger types apart. A brand with two rivals has less to beat: on made-up answers where brands are lifted one by one, the gap is about 25 points in the small types and 13 in the larger ones.
- The number of brands named too often to be picked (on made-up answers about one in five).
- The gap under the two older codings of the product answers.
- The brand's plain share of namings in the situation against the most named rival of the type.
- **Control:** every brand's situations shuffled in each AI apart. The gap has to be about zero.
- **Which brand, which situation:** brands with a lift of 50 points in all three AIs, and 25 or more above every rival of the type, by name, with the number that shuffled situations give by chance (200 shuffles), and the plain shares of the brand and of its most named rival. This is a description of these answers. The three AIs that find these brands also judge them, so single names can be luck.

The side check against v1.26, named in the first sketch of the study, is dropped: part of its models differ.

## 6. What the test can tell

Made-up AIs with known habits, with the study's own numbers of brands, types and situations, through the scorer's own functions, with the first set of labels. How famous brands are and how strong the habits are was chosen by hand. Each line is 300 made-up studies; the last four columns are times in 100. The column "named most too" counts the studies in which "own" would be allowed as well.

<!-- power -->
| Made-up AIs | Finds | Average gap, points | Lifted alone | of these, named most too | Undetermined | Not lifted alone |
|---|---|---|---|---|---|---|
| Only fame: situations change nothing | 77 | -1 | 0 | 0 | 52 | 48 |
| Each AI has habits of its own | 343 | 0 | 0 | 0 | 21 | 79 |
| The type wins, softly | 613 | 1 | 0 | 0 | 1 | 99 |
| The type wins, strongly | 1303 | 0 | 0 | 0 | 0 | 100 |
| The type wins, strongly, fame very uneven | 979 | 1 | 0 | 0 | 0 | 100 |
| A type wins a few situations clearly, fame very uneven | 750 | 2 | 0 | 0 | 4 | 96 |
| Types within our types win | 1295 | 4 | 0 | 0 | 17 | 83 |
| The type wins, one label in five wrong | 1303 | 4 | 0 | 0 | 14 | 86 |
| The type wins, one label in three wrong | 1302 | 6 | 0 | 0 | 44 | 56 |
| Three brands of a type share a product fact | 745 | 1 | 0 | 0 | 2 | 98 |
| Two brands of a type share a product fact | 550 | 9 | 0 | 0 | 86 | 14 |
| One or two brands of a type share a fact, half each | 443 | 22 | 88 | 43 | 12 | 0 |
| Brands own, weakly, and types win | 822 | 5 | 0 | 0 | 38 | 62 |
| Brands own, middling | 628 | 14 | 26 | 1 | 73 | 1 |
| Brands own, strongly | 1065 | 17 | 88 | 47 | 12 | 0 |
| Few brands own, clearly | 281 | 44 | 100 | 81 | 0 | 0 |
| Very few brands own, clearly | 140 | 27 | 71 | 5 | 29 | 0 |
| Few brands own, clearly, and types win | 476 | 22 | 90 | 2 | 10 | 0 |
| Few brands own, one label in five wrong | 283 | 44 | 100 | 82 | 0 | 0 |
| Half of the AIs' habits come from text they share | 615 | 13 | 18 | 1 | 82 | 0 |
| All of the AIs' habits come from text they share | 960 | 22 | 100 | 83 | 0 | 0 |
| A giant in each type, situations lift lesser brands | 309 | 62 | 100 | 0 | 0 | 0 |
<!-- end power -->

**Reading.** In none of the worlds where the type wins, or where three or two rivals share a product fact, did the test say LIFTED ALONE, also with one label in three wrong (0 of 300 in each, so under about 1 in 100). When a few brands clearly own situations it says so nearly always. Two cases stay unclear by design: a fact shared by exactly two brands, and brands that own only a little. If nothing but fame is at work there are few finds, and the test says NOT LIFTED ALONE about half the time.

**Two things the test can't rule out.** The last rows but one: if half of the AIs' habits come from text they share, with nothing behind them in the market, the test says LIFTED ALONE 18 times in 100, and if all do, every time, with "named most too" in 83. A third AI removes the luck of the draw and one AI's quirk, and never a shared one. The last row: with a giant in every type the word comes out every time, and "own" never.

**The line on "own" is strict.** It averages over all finds, so brands that do own their situations often fail it when types matter too (2 in 100 pass). Failing it is weak evidence against ownership. Passing it is needed before anybody says "own".

**How the design changed on made-up data.** The first sketch compared a brand with the average of its type. In a world where only the type wins and fame is very uneven, that rule passed 72 times in 100 (`made_up_v0_87.py --sketch`), because little-known brands of the type can't be lifted off the floor. It also passed every time when three brands shared a product fact. The closest rival replaced the average for these two reasons.

## 7. What each result means

| Word | For a brand manager | For the theory |
|---|---|---|
| LIFTED ALONE | Some situations lift one brand and no listed rival of its type as much. Looking for yours makes sense. How to get one isn't tested | The claim stands as a description only if the brand is also named most there. If not, "own" becomes "is lifted by" |
| NOT LIFTED ALONE | A situation brings up a kind of brand. Fit the kind, and don't pay for owning the phrase | "Own a situation" leaves the theory and the talks |
| UNDETERMINED | No advice either way | The claim stays untested |

## 8. Limits

1. One wording a situation. The pairs are found and judged on the same words, so the pick is free of the luck of the runs and not of the luck of the wording. A pass is about the situation as asked. Before anybody acts on a single pair, it has to be asked again in other words.
2. Only registry brands are seen. A rival outside the list is invisible, which favors LIFTED ALONE.
3. AI models wrote the situations and labeled the types.
4. Thirteen categories chosen for other studies, in US English, through an API, with search off, in December 2026.
5. Three runs an AI make each share coarse. The average over many finds is what counts.
6. The three AIs learned from much the same text. "In a third AI" is a weaker check than it sounds: it shows that the link is common to these AIs, and can't show that it's true of the brands or known to buyers.
7. The categories mix two Gemini models.
8. The interval takes the 13 categories as a sample of categories like them.

## 9. Order of events

The review is done (`DEVIATIONS.md`, Entry 1). Next: the manifest, the tag on origin, the deposit, the anchor, and one run of `score_v0_87.py`, followed by `score2_v0_87.py`, a second scorer in plain Python, and `check_reviewer_v0_87.py`, the reviewer's own. All three have to give the same word and figures. Whatever comes out is published. A change after the lock is a dated entry in `DEVIATIONS.md`. `LOCK_STEPS.md` has the commands.

## 10. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research. Harman International, a wholly owned subsidiary of Samsung Electronics, sells headphones, and since September 23, 2025 it has owned Denon, one of the 16 headphone brands. The result is printed without that category.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A result of LIFTED ALONE would help sell advice on situations.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the question and wrote this text, the labels, the scripts, the first two scorers and the tests. A second session of the same model did the review, the second set of labels and the third scorer. Claude Fable 5.2, from the same vendor, gave a third of the answers.

The author takes responsibility for the publication.

**Change log.** r0, December 25, 2026: first draft. r1, December 25, 2026, after the separate review: the words LIFTED ALONE and NOT LIFTED ALONE replace OWNED and NOT OWNED; a line on plain namings decides whether "own" may be used; the second set of labels is in, and is matched by brand name (the draft's scripts matched it by position, which would have given the brands wrong types); ties in the line on like fame are averaged; three made-up worlds, the split by size of type and the count of brands that can't be picked are new; Denon is named under conflict of interest. The question, the finds, the main figure and the bars are unchanged.
