# AIAS™ Presence Measurement Protocol: Pre-Registration v1.05. Does a question with a special need open the door to brands outside the usual five?

**Draft r2 of December 25, 2026, before the lock.** The answers that decide this study don't exist yet. They come from v0.80, whose questions are locked and public. This study adds no question, calls no model and costs nothing.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | When a buyer states a special need, how many of the five places in the answer go to brands outside the category's five usual names, beyond what everyday questions already give them? |
| Data | v0.80's answers: 16 consumer categories, three AIs, five names an answer, web search off. 128 everyday questions and 245 with a special need |
| Main figure | The door: places of five that the usual names keep with everyday questions, less the places they keep with special needs |
| Bar | One place of five, and at least half of the door has to stay when the special needs are set against other questions by the same writers |
| Lock | Tag `v1.05-prereg-r1` on origin, a deposit at OSF `ec6wh`, folder `v105`, and an anchor file, all before the first call of v0.80. The scorer refuses to run without them, and before v0.80 has its own result |

## 1. Why

"Which shampoo brands are good?" brings much the same names each time. A brand that isn't among them hears one piece of advice everywhere: go for the specific question. Somebody who asks for a shampoo for a flaky scalp may be told other names.

It sounds right, and it hasn't been counted in the open, as far as we found. If a special need moves one place of five or more, a brand with a real specialty has a way in, and a score made of everyday questions hides it. If it moves less, the usual names hold their places there too, and the advice promises too much.

"Usual" means one thing here: among the five names that these AIs give most when the question states no need. It doesn't say that a brand is big, known or good. We don't say "smaller brands" either, because nothing here measures size.

## 2. What others and we already know

**Others** (pages and papers read on December 25, 2026, through a tool that summarizes, some of them as stored copies):

| Source | What it says | What it leaves open |
|---|---|---|
| arXiv:2609.16304 | With a broad request, two known brands (Craftsman, L.L.Bean) were never among five names. With 20 detailed requests each, they came up in 35% and 5% of the lists | Two brands, chosen because they were missing. Its larger comparison is "reported elsewhere" |
| arXiv:2611.07614 | 80 questions in Italian: a personal profile with a budget weakens the lead of popular brands somewhat (slope 0.98 to 0.80) | Three fixed profiles. A need of the product isn't separated from a profile |
| arXiv:2605.30207 | Adding a persona to eight questions changes the list. Brands in the middle of the market change most | The question stays the same, only the person changes |
| arXiv:2612.11509 | In perfumes, two broad and two narrower questions had different first names | 11 answers |
| Peec AI, in a sponsored article (Search Engine Journal, 2026) | Rephrasing hardly matters while the intent stays the same. A limit such as a budget or a feature brought fewer brands in two AI products and more in two others | How many brands, and nothing on which ones |

We found no count, over many categories, of how many places the usual names lose to a stated need. The search was short, and firms that sell AI tracking may have such figures.

**Our own results that point one way or the other.** All are public:

| Study | Result |
|---|---|
| v0.72, v0.73 | The same words asked again gave the same first name 82% to 86% of the time. Another question about the same kind of product gave it 21% to 31% of the time |
| v1.28, v1.29 | Two runs of one question share far more brands than two different questions do |
| v0.75 | The typical brand among the most named moved 21 points when other AI models wrote the questions. A look after the result found that the kind of question mattered more than who wrote it |
| v0.87 | A buying situation lifts a brand 13 points more than its closest rival (7 to 19). The bar was 10, so it's undetermined |

So we know that the questions change the names. **What isn't known is this study's figure:** how many places the usual names lose when a need is stated, set against everyday questions, and whether the need does it or the writer.

## 3. What has been seen

| Who | What |
|---|---|
| Everybody | v0.80's questions, categories and rules. No answer: the collection opens on December 26, 2026 (UTC) |
| The AI session that wrote this text and set the kinds of the questions | v0.80's questions and the published results of section 2. It opened no answer of any study, and tried no part of this design on old answers |
| The AI session that reviewed it and set the kinds again | v0.80's questions, rules and log, and this study's files. It opened no answer of any study |

There is no forecast from old answers, on purpose. Section 7 gives a judgment made in advance.

## 4. The test

**The kinds of questions.** `prereg/kinds_v1_05.csv` holds all 768 with their kind. It was made by reading the questions, before any answer existed.

| Kind | Which questions | How many |
|---|---|---|
| Everyday | Eight situations by a Claude model, the same in every category, that state no need: "My sister asked me which jeans brands are good and I had no idea what to say" | 128 |
| Special need | From the sets that GPT-6 Astra and Gemini 4 Carbon wrote: it asks for something that the product or service itself has to do, contain, fit or come with, and that not every ordinary one in the category offers. A body or a condition, a use or a place, a material or a way of making, a size, a function, a look or a taste, a type of service. An ethic counts. A price beside the need doesn't change the kind | 245 |
| Money | From the same two sets: no special need, and it says something about money or price level | 73 |
| Other | From the same two sets: neither | 12 |
| Unclear | From the same two sets: it can be read both ways. In no test | 54 |
| Left aside | Four more situations by the Claude model that could steer the choice (famous names aren't worth it, people and the environment, bad service, money is tight), and v0.80's grid, where every question names a price level | 256 |

Quality in general (lasting, dependable, comfortable, tasty), being easy to find, the buyer's age or job, an occasion, haste and not knowing the category are no special need.

**The steps.**

1. v0.80's codes are used as its locked reader makes them, with the spellings that v0.80 joins, at a commit of its public branch that also holds its result. Only the categories that v0.80 could use count. A brand counts once an answer. A question counts if all three AIs answered it. An answer that names nobody is left out. A question to which no AI names anybody leaves.
2. **The usual five** of a category are the five brands named in most answers to its everyday questions. If names are level at the end of the list, they share the places that are left, in equal parts. An everyday question is held against a list made from the other everyday questions, so that it never helps to make its own list. A question of another kind is held against each of these lists in turn, and the average counts.
3. **Places kept** in an answer: five times the share of its names that are usual ones. A question's figure is the average over its AIs, and a kind's figure the average over its questions.
4. **The door** of a category: places kept with everyday questions, less places kept with special needs. A category needs six questions of each of the two kinds.
5. The main figure is the average over categories, with a 95% interval from Student's t over categories.
6. **The same writers.** The everyday questions were written by a Claude model and the special ones by two others. Other writers could bring other names whatever they ask. So the second gap is worked out too: places kept with the money and other questions of the same two writers, less places kept with their special needs. It's taken in each category that has three or more of those questions, then averaged with its interval in the same way.

| Word | Rule |
|---|---|
| **THE DOOR OPENS** | The whole interval of the door is above one place. And the second gap exists in at least eight categories, its whole interval is above zero, and its average is at least half of the door |
| **THE DOOR STAYS NARROW** | The whole interval of the door is below one place |
| **CAN'T TELL, may be the writer or the money** | The door is above one place, but the second gap doesn't meet its rule |
| **CAN'T TELL** | Anything else, or fewer than eight categories |

**Why one place.** Brands come in whole places. If the usual names lose less than one of five, most answers to a special need still look like the everyday list. It's our choice, made before any answer.

**Why the second gap can stop a yes.** In made-up answers where the two outside writers bring brands of their own and no need does anything, the door is about as wide as with strong needs (section 6). The question is about the need, so a door that the writers alone can open is no yes. We ask for half of the door because that is where the need explains at least as much as the writer and the money do. The figure of the door is printed all the same.

**What this rule costs.** If the needs are strong and the writers differ a lot as well, the word is CAN'T TELL, because these questions can't take the two apart. The same mostly happens if prices move the names strongly too. So a CAN'T TELL of this kind doesn't say that needs do nothing. A narrow door needs no such rule: writers who differ make the door wider, so they can't be why it's narrow.

If v0.80 has fewer than 14 usable categories, it has no result. Then the word here is NO RESULT, and we don't move the test to older answers.

## 5. Printed beside it, with no word

- Places kept by each kind of question, v0.80's grid included. Its questions that ask for something that "isn't what everybody else picks" stand apart.
- The second gap of section 4, with its interval.
- The door by category and in each AI, and with the special needs of each writer alone.
- The word if one category is left out, where it would be another one.
- The word if the unclear questions count as special needs, and if they count with the money and other ones.
- **Who gets the places?** Of the names outside the usual five in answers to special needs: how many never came up in an everyday answer. And how often another AI gives the same name to the same question, beside how often it gives it to the other special questions of the category. If the first is much higher, the need points to certain brands. If they are alike, the places go around.

No brand is named in the output, and no order of brands is printed. Which brands are named most is v0.80's result.

## 6. What the test can tell

Made-up AIs that name five of 40 brands, with v0.80's 16 categories and the kinds of its questions, through the study's own functions, 200 studies a line. The three words are times in 100.

| Made-up AIs | Places kept, everyday | Places kept, special need | The door | Against the same writers' other questions | Opens | Can't tell | Stays narrow |
|---|---|---|---|---|---|---|---|
| Only fame and luck | 3.45 | 3.45 | 0.00 | 0.00 | 0 | 0 | 100 |
| Only fame, more luck | 2.32 | 2.31 | 0.01 | 0.01 | 0 | 0 | 100 |
| Only fame, much more luck | 1.35 | 1.35 | −0.01 | 0.00 | 0 | 0 | 100 |
| Every question asks for something of its own, the everyday ones too | 2.11 | 2.12 | 0.00 | −0.01 | 0 | 0 | 100 |
| Names at random | 0.63 | 0.62 | 0.00 | 0.00 | 0 | 0 | 100 |
| One AI keeps to the famous, no needs | 3.70 | 3.70 | 0.00 | 0.01 | 0 | 0 | 100 |
| Only money moves the names | 3.46 | 3.04 | 0.42 | −0.59 | 0 | 0 | 100 |
| Only the writers differ, a little | 3.44 | 2.71 | 0.73 | 0.00 | 0 | 49 | 51 |
| Only the writers differ, a lot | 3.44 | 1.73 | 1.71 | 0.01 | 0 | 100 (98 of them because of the writer or the money) | 0 |
| Only the writers differ, enormously | 3.46 | 1.32 | 2.13 | −0.01 | 0 | 100 (100 of them because of the writer or the money) | 0 |
| The writers differ a lot, and special needs are weak | 3.45 | 1.68 | 1.77 | 0.04 | 0 | 100 (100 of them because of the writer or the money) | 0 |
| The writers differ a lot, and special needs are strong | 3.46 | 1.41 | 2.04 | 0.32 | 0 | 100 (100 of them because of the writer or the money) | 0 |
| Special needs, weak | 3.44 | 3.00 | 0.44 | 0.44 | 0 | 0 | 100 |
| Special needs, weak to middling | 3.45 | 2.71 | 0.74 | 0.75 | 0 | 12 | 88 |
| Special needs, middling | 3.46 | 2.36 | 1.10 | 1.10 | 22 | 78 | 0 |
| Special needs, middling to strong | 3.46 | 2.08 | 1.38 | 1.37 | 98 | 2 | 0 |
| Special needs, strong | 3.46 | 1.72 | 1.74 | 1.73 | 100 | 0 | 0 |
| Special needs, very strong | 3.45 | 1.42 | 2.02 | 2.02 | 100 | 0 | 0 |
| Special needs, strong, and more luck | 2.31 | 1.56 | 0.74 | 0.74 | 0 | 17 | 83 |
| Special needs, strong, and the writers differ a little | 3.46 | 1.66 | 1.80 | 1.06 | 92 | 8 (8 of them because of the writer or the money) | 0 |
| Special needs, strong, and money moves the names | 3.46 | 1.66 | 1.80 | 0.79 | 23 | 77 (77 of them because of the writer or the money) | 0 |
| Special needs, strong on average, very unlike by category | 3.47 | 1.99 | 1.48 | 1.48 | 56 | 44 | 0 |
| Special needs, very strong, in half of the categories | 3.46 | 2.44 | 1.02 | 0.94 | 0 | 100 | 0 |
| Special needs, very strong, in one category of four | 3.46 | 2.95 | 0.52 | 0.47 | 0 | 58 | 42 |

**Reading.** With nothing to find, the word was never a yes, and always THE DOOR STAYS NARROW. That holds for fame, luck, an AI that keeps to the famous, and prices that move the names. With a true door of 0.74 places it's THE DOOR STAYS NARROW in 88 of 100 studies, and with 1.38 places THE DOOR OPENS in 98. So both words can come out. In between, near one place, it's mostly CAN'T TELL.

**The writer alone can open the door, and the second gap stops it.** When the two outside writers bring brands of their own whatever they ask, the usual names lose 1.71 places. Without the rule of step 6 the word would be a yes in 98 of 100 studies. With it, it's a yes in 0 and CAN'T TELL in 100. With weak needs beside such writers it's a yes in 0. If the needs are strong and the writers differ a lot, the rule stops 100 of 100: then we miss a real effect. With strong needs alone it stopped none, and 8 when the writers differed a little as well. It also stops 77 of 100 if strong needs come together with money that moves the names strongly, because the money questions then lose places for a reason of their own.

**Luck in the answers hides the door.** The same strong needs give 1.74 places when the AIs answer steadily and 0.74 when they don't, because a shaky AI also leaves its usual five with everyday questions. We measure what a buyer would see, so that is part of the answer. The places kept with everyday questions are printed for that reason.

**Few categories can't carry it.** With very strong needs in half of the categories, the word was CAN'T TELL in 100 of 100 studies. The figures by category are printed, and none has a word of its own.

## 7. What we expect, written in advance

A judgment of the AI session that wrote this text. It isn't worked out from any answer.

- **The door:** 1.4 places of five, and with 80% confidence between 0.8 and 2.1.
- **The word:** THE DOOR OPENS 35%, CAN'T TELL 58% (25% because it may be the writer or the money), THE DOOR STAYS NARROW 7%. The first draft gave a yes 60%, and a quarter of those a warning. Since the review such a yes is stopped, and the reviewing session thinks that this will happen more often than the draft did, because prices probably move the names too.
- **By category:** wider in personal care, dog food and jeans, where whole brands live from one need, and narrower in airlines, where few names exist.
- **Who gets the places:** another AI gives the same outside name to the same question at least twice as often as to the other special questions.

We'd be surprised by a door under half a place, or over three.

## 8. What each result means

| Word | For a brand manager | For our reports |
|---|---|---|
| THE DOOR OPENS | If your brand answers a special need, ask AI about that need and count it apart. Everyday questions don't show it. Whether your brand is the one that comes up has to be looked at brand by brand | Questions on the special needs a client serves get a line of their own, beside the everyday score |
| CAN'T TELL, may be the writer or the money | The usual names do lose places with these questions, and we can't say that the need is the reason. Try several kinds of question | We print both kinds and claim no reason |
| THE DOOR STAYS NARROW | The usual names keep most of their places when a need is stated. Specific questions alone won't bring in a brand that AI doesn't usually name | We don't sell the specific question as a way in |
| CAN'T TELL | Use the printed figure with its interval | The same |

**What no result can say.** That a smaller brand wins, that a page about a need gets a brand named, that anybody buys, or that the brands named really meet the need.

## 9. Other reasons that could give the same answer

| Another reason | How it shows |
|---|---|
| Other writers bring other names | The second gap stops the yes. In made-up answers where only the writers differ a lot, 0 of 100 studies said yes all the same |
| The price in the question does it | The money questions are in the second gap. If money opens the door as wide, there is no yes |
| Luck | An everyday question is held against a list that it didn't help to make, so luck is alike on both sides |
| The everyday questions resemble each other | They do: that is what makes them everyday. The door is a distance from the everyday list, and depends on it. The grid, another set of plain questions, is printed beside it |
| Fame | Fame puts the usual five there. With fame alone the door is zero |
| One category or one AI | Printed without each category and for each AI |
| Special needs asked for brands that don't fit | We count names. Nobody checked whether a brand meets the need |

## 10. Limits

1. Three AIs, one week, US English, through the developer services, search off. With search on, a specific question may bring up other pages and other names.
2. Five names an answer. A brand in sixth place isn't seen.
3. All questions were written by AI models. Real buyers may ask for other needs, or say them with less detail.
4. One AI session set the kinds, and another one set them again without seeing the first letters. It had read the totals by kind in this text. They gave the same kind to 345 of 384 questions (kappa 0.79), and the other 39 are unclear. Both are sessions of the same Claude model, so they may share a way of reading. The unclear ones are printed both ways.
5. The categories were picked by v0.80's author. There are 16 at most, and they weigh alike.
6. The special needs differ in every category, so this is an average over the needs that two AI models thought of.
7. The interval held the true average in 93% to 100% of made-up studies, line by line.

## 11. Order of events

1. A separate session has reviewed this text and the scripts on made-up answers. It set the kinds of the 384 outside questions again before it opened ours, and the questions on which the two differ became unclear. It also turned the warning about the writer into a rule that stops a yes. The table of section 6 was run again after that. `DEVIATIONS.md`, Entry 1, records it.
2. Manifest, tag on origin, deposit, anchor, before the first call of v0.80. If that isn't done in time, the study isn't locked under this text, because the answers would exist.
3. v0.80 is collected and scored under its own registration.
4. When v0.80's result is public, its second scoring program agrees with it, and the side reading and the check of its Entry 7 have run: one run of `score_v1_05.py` with the commit of v0.80's result, then `score2_v1_05.py`, a second scorer in exact fractions that has to give the same word and figures. The scorer refuses to run if the anchor is later than v0.80's first call. `LOCK_STEPS.md` has the commands.

Whatever comes out is published. A change after the lock is a dated entry in `DEVIATIONS.md`. v0.80's promise on early use covers this study: no figure goes to a client or into a sales text before v0.80's table and answers are public.

## 12. One of a group of studies

On December 25, 2026 we began a group of studies that make no new calls. They use answers that the program had collected or was about to collect, and many of them use the same ones. First there were twelve: v0.91 to v0.98 and v1.45 to v1.48. v1.04 joined them later the same day. **This one is the fourteenth.** Texts written before it say twelve or thirteen and stay as they are. From its fourth version on, the register lists this one too, with the question and state of each: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`. We will report every one, whatever it shows, including those that were stopped before a result and those that were joined with another.

This study has one main question and one rule for its result, fixed before the answers of its test existed. We don't correct the results for the number of studies, because each has a question of its own and none of them speaks for the group. The more questions we ask, the more likely it is that one gets a yes by luck. In made-up answers where there is nothing to find, this study says yes in 0% of cases (only fame and luck, 200 studies). If the writers alone differ a lot, it says yes in 0%, and in 98% the rule on the writer stops a yes. The register adds these figures up over the group, which gives the number of false yeses to expect if none of the studies had anything to find. Any text that quotes this result says that it is one of fourteen and gives the address of the register.

Studies that share answers also share their accidents: an odd week or a habit of the three models can move several of them at once. So two of them that agree don't count as two independent confirmations. v0.94, v1.04, v1.45 and v1.47 test on the same answers as this one. v1.45 asks how far a brand's share moves with the writer, and v1.47 looks at price questions. Neither counts the usual names' places, or sets special needs apart. v1.00, not collected yet, asks if the kind of buyer changes the brand. This study prints nothing by kind of buyer.

The test uses the answers of v0.80. This text was public before the first of them was collected. We score it after v0.80's own result is public and its second scoring program agrees, once, with v0.80's reader and its joins of spellings as published. If v0.80 has no result, neither does this study.

## 13. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. v0.80's registration lists the ties found, in its section 8 and in `osf/v80/prereg/ties_v0_80.csv`. All three makers of the measured models are tied to the group in some way: Samsung Electronics is an investor in Anthropic, Alphabet is one of its large customers, and Samsung SDS resells Claude and ChatGPT Enterprise. No model is flagged for that reason.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A line on special needs is a part that such a diagnostic could gain, so THE DOOR OPENS would help sell it.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. No figure is a statement about a company or its products.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design, set the kinds of the questions, and wrote this text, the scripts, the scorers and the tests. Another session of it reviewed them and set the kinds again. A Claude model wrote the everyday questions, and Claude Fable 5.2, from the same vendor, gives a third of the answers. GPT-6 Astra and Gemini 4 Carbon wrote the other questions, and also answer.

The author takes responsibility for the publication.
