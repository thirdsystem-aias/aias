# AIAS™ Presence Measurement Protocol: Pre-Registration v0.81: does DeepSeek name the same brands as three US models?

**Revision r1, reviewed, not locked. Written on 2026-12-24 (US Central).** It is locked once the tag `v0.81-prereg-r1` is on origin. DeepSeek has been asked nothing for this study, and no answer of v0.80 exists yet.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Are the brands that DeepSeek names further from those of three US models than those three are from each other? |
| Design | The 816 questions of v0.80, byte for byte, asked of DeepSeek twice: 1,632 calls. Its first answers are compared with v0.80's |
| Model | `deepseek-flash`, served by DeepSeek-V4.1-Flash-1214 on December 24, 2026 |
| Compared with | Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon, as collected for v0.80 |
| Cost | $0.50 low, $1.48 expected, $4.91 high. The script pauses at $5 and never passes $10 |
| Dates | After v0.80's last call, from December 27, 00:00 UTC, to December 31, 2026 (US Central), within 72 hours |
| Lock | Tag `v0.81-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v81`, before v0.80's first answer |

---

## §0 Plain summary

Three AI models from US companies get 816 shopping questions in v0.80. This study asks DeepSeek the same ones. Then it looks at how often each brand is named, in 16 categories.

US models don't agree fully with each other either. So the test is a comparison: is DeepSeek further from the three than they are from one another? If it is, by a margin fixed here, the report says so. It won't say why. In the program's older answers, small and older US models were also further away, so a distance alone says nothing about China. And one of any four AIs has to be the furthest from the rest. If the four were four of a kind, that would be DeepSeek one time in four, by luck.

## §1 Context

The program hasn't measured DeepSeek before. DeepSeek is made in China, is used through an app and a low-priced service, and its weights are public. Whether it names the same brands to a US shopper is an open question for the program.

**What was known before the rules were fixed.** The drafter compared older published answers of the program with the measure of §3. Among the same three US models, the likeness of a pair was between 0.63 and 1.00 in single categories (December 19, five categories, 28 questions each), and 0.91 on average. Older and smaller US models were compared with today's three on answers of December 23 (five categories, only six questions each):

| US model | Gap to today's three (§3) |
|---|---|
| Claude Opus 4.5 | 0.00 |
| Gemini 2.5 Flash Lite | 0.05 |
| GPT-4o | 0.12 |
| GPT-4o mini | 0.16 |

These are rough figures. They matter all the same: a US model can be as far away as anything this study is likely to find.

## §2 Design

### §2.1 Questions

`osf/v80/prereg/probes_v0_80.jsonl`, SHA-256 `5ef24f40dbeae28e59436ba2e3b4a9046d6311fd9fd46cc409f23168859a3947`, as locked in v0.80. 768 questions (16 categories, 48 each, in four sets of 12) ask for five names and carry the test. The other 48 belong to v0.80's bridge to earlier tables. They are asked to keep the two data sets parallel, and here they only serve to describe the length of free answers.

v0.80 isn't changed by this study. DeepSeek doesn't enter its ranking, its tests or its files.

### §2.2 The model

DeepSeek's price page of December 24, 2026 lists two models, `deepseek-flash` (V4.1-Flash-1214) and `deepseek-v4-pro` (V4-Pro-0813).

**Flash is used.** DeepSeek's release note of December 14 says that this version runs in its web page, its app and its developer service. It is the newest one, and its weights are public. For Pro the vendor's pages disagree: the note of September 10 says that its requests go to Flash from September 14, and the price page still lists it with a version of its own. A second DeepSeek model would answer another question, so there is one.

| | v0.80's three models | DeepSeek here |
|---|---|---|
| Access | Each maker's developer service | The same, `api.deepseek.com` |
| Settings | Vendor defaults, at most 16,384 output tokens, no system prompt | The same. The default is thinking on, at the level "high". Temperature has no effect in that mode. The number of thinking tokens is kept, their text isn't |
| Web search | Off | Off: no search tool is sent |
| Answers a question | One | Two. The first is used in the test |
| Name of the model | A name that a dated version can stand behind | The same. The vendor's pages show no dated name to ask for, so its change log is read before the first and after the last call |
| Order | One random order | Another random order for each run (seed 810011), 16 calls at the same time |
| Batch | Claude's calls go in batches | DeepSeek's pages offer none |

**What differs from the app.** The app may add its own instructions, a search and other settings. The vendor's pages read for this study don't say which mode the app starts in. So the study describes the developer service and doesn't claim to show what an app user reads.

**Where it runs.** DeepSeek's privacy policy says that it stores data in the People's Republic of China. Its terms are governed by the law of mainland China, give the rights in the answers to the customer and allow academic research. The questions hold no personal data.

**The weights.** They are on Hugging Face under the MIT license (`deepseek-ai/DeepSeek-V4.1-Flash-1214`, revision `1589ebaad349c28fa53ee02584ff0b48c1728522`, about 510 GB). The study records that address and revision and doesn't copy the files. Nobody can check from outside that the service runs these exact weights.

Pages read on December 24, 2026, through a reading tool that summarizes; some were stored copies: api-docs.deepseek.com/quick_start/pricing, /updates, /news/news260910, /news/news261214, /guides/thinking_mode, /quick_start/rate_limit, /api/create-chat-completion; the open platform's terms and the privacy policy on cdn.deepseek.com; the model's page on huggingface.co.

### §2.3 Which model answered

An answer counts if the service names the model `deepseek-flash` or `deepseek-v4.1-flash`, with or without `-1214`. The first call goes alone. If it comes back under another name, nothing more is sent. If the change log shows a new version during the collection, the answers after its date are left out and the entry in `DEVIATIONS.md` says so.

## §3 Main test

**Reading.** v0.80's reader, rules and file of spellings, unchanged. No model and no person codes an answer.

**Same length.** For each question the four answers are cut to the length of the shortest, in the order given. A question to which one of the four names nobody doesn't count.

**Likeness of two AIs in a category.** For each AI, take how often it names each brand. The likeness is the cosine of the two lists of rates: 1 if both name the same brands in the same proportions, 0 if they share none. Chance makes any two lists from 48 questions look less alike than they are. So every product is taken over pairs of different questions only:

> x(A, B) = mean over all ordered pairs of different questions p, q of the number of brands that A names in p and B names in q
>
> likeness(A, B) = x(A, B) ÷ √( x(A, A) × x(B, B) )

Values slightly over 1 can occur and are kept.

**Gap of a category.** The mean likeness of the three pairs of US models, less the mean likeness of DeepSeek with each of the three. Above zero, DeepSeek is further away.

**PRIMARY `H_Further`.** The mean gap over the categories, with a 95% Student interval. The category is the unit.

| Label | Rule |
|---|---|
| CONFIRMED | All four: the interval is above 0; the mean gap is 0.05 or more; of the four AIs, DeepSeek has the lowest mean likeness to the three others; asked twice, DeepSeek gives at least 0.50 of the same names |
| FALSIFIED | The interval is below 0.05 |
| UNDETERMINED | Anything else |

**Why 0.05.** If the three US models are alike at 0.93, DeepSeek has to be at 0.88 or lower. It is a judgment. In the table of §1, Gemini 2.5 Flash Lite was about that far away.

**Why the last two conditions.** One of the three US models may be the odd one, and then DeepSeek isn't. And an AI that answers mostly by chance looks different without having other favorites. The three US models gave 0.90 of the same names when asked twice (five-name lists of v0.73). Below 0.50 the study can't tell "different" from "noisier" and says so.

**Details for a second program.** Same names, asked twice: names in both answers ÷ the longer of the two lists, uncut; a mean over questions, then over categories. All rates in §4 come from the answers cut to the shortest, except lengths and owners, which use the full lists. Brands level at the fifth place count in part.

**What counts.** A category needs 43 of its 48 questions. With fewer than 14 categories the result is UNDETERMINED. No label uses a random draw.

**Reported beside it. None of these changes the label:**

- the same test with DeepSeek's second answers, without each set of questions, and without names that only one of the four AIs gives;
- the gap with each US model left out;
- the same test with v0.80's joins of spellings added (§5);
- **the best case for spelling.** Take the names outside the file of spellings that DeepSeek alone gives, the most frequent first (level: by the alphabet). Each is counted for the brand that the three name most ahead of DeepSeek (the difference of the rates; level: the first in the alphabet), among the brands that DeepSeek never gives in the same answer, if one is ahead. Then the test is run again. If it is still confirmed, spelling can't be the reason.

If the result is CONFIRMED and one of these isn't (for a US model left out: a gap under 0.05 or an interval that reaches 0), the headline says so. The program prints which.

**The same rule for the others.** The rule is also applied with each of the three US models in DeepSeek's place, and the result is printed in the same table. They answered once, so the condition on two answers is taken as met. If one of them is the one further away, the report says that as prominently as it would for DeepSeek.

## §4 Descriptive looks, no test

1. **The five most named.** For each pair of AIs, how many of the five brands each names most are the same.
2. **Names far from the others.** Brands that DeepSeek names at least 20 points more, or less, often than each of the three US models, in both of its runs. The same count is given for each US model (one run), so that a reader sees how many such names any of them has.
3. **Chinese owners and origins.** The share of all names given, by AI, that belong to brands founded in mainland China or controlled from there; the same for Hong Kong; and brands whose largest shareholder is a Chinese company without control. `prereg/owners_v0_81.csv` lists 16 entries with a public source each. The drafter picked the candidates from v0.80's file of names, so a brand may be missing. New names are looked up after the calls from the list of §5, which has no counts, and added with a source before scoring.
4. **Length.** Names in an answer, answers without a name, words in a free answer.
5. **Names nobody else gives.** For each AI, the share of its names that are outside the file of spellings after the joins and that no other AI gives. A much higher share for DeepSeek is a sign of unjoined spellings, or of brands of its own.

Radisson isn't in the table. In the Americas, Choice Hotels owns it since 2022; elsewhere a Chinese group does. Samsonite, listed in Hong Kong, isn't either, because no source read here names a Chinese owner in control.

## §5 Who sees what

The reader is a program that gets the text of an answer and its category. It doesn't get the name of the AI, and a test checks that the same text is read alike whoever gave it.

Spellings are joined by a session of Claude that wrote no part of this kit. It gets one alphabetical list of the names that aren't in the file, from all four AIs together, without counts and without the AI, and joins them all from the start. v0.80's own list and joins aren't shown to it and aren't used in the main test: they come from the US models alone, so they would show whose names are left, and would give the US spellings a second pass that DeepSeek's don't get. The joins are committed before anything is scored.

This step matters more here than in v0.80. In made-up answers where one in ten of DeepSeek's spellings stayed unjoined, the test was confirmed in 81.2% of worlds although nothing else was different. The file itself was built from answers of US models. Taking out the names that one AI alone gives doesn't repair this, because the known brand is still missing from DeepSeek's answers (§6). The best case for spelling does (§3).

## §6 What the test can tell apart

Made-up AIs, 16 categories, 48 questions, 40 brands, 400 worlds a row (`design/made_up_ais_v0_81.py`). The three are set to be as alike as in the archive.

| Fourth AI | Three among themselves | Gap (5th to 95th) | Same names, asked twice | Conf. / undet. / fals., % |
|---|---|---|---|---|
| A fourth AI like the three | 0.90 | 0.00 (-0.02 to 0.02) | 0.89 | 0.0 / 4.0 / 96.0 |
| The four have the same taste; only chance differs | 1.00 | 0.00 (0.00 to 0.00) | 0.89 | 0.0 / 0.0 / 100.0 |
| A copy of one of the three, answering anew | 0.90 | -0.03 (-0.05 to -0.02) | 0.89 | 0.0 / 0.0 / 100.0 |
| Names three brands | 0.90 | 0.00 (-0.02 to 0.03) | 0.89 | 0.0 / 13.5 / 86.5 |
| Names one to five brands | 0.90 | 0.00 (-0.02 to 0.02) | 0.89 | 0.0 / 9.0 / 91.0 |
| Follows fame alone | 0.90 | 0.02 (0.00 to 0.04) | 0.88 | 0.2 / 22.5 / 77.2 |
| Follows what the three have in common | 0.91 | -0.06 (-0.09 to -0.04) | 0.89 | 0.0 / 0.0 / 100.0 |
| Like the three, chance 3 times as large | 0.90 | 0.00 (-0.02 to 0.01) | 0.70 | 0.0 / 1.2 / 98.8 |
| Like the three, chance 6 times as large | 0.91 | 0.00 (-0.02 to 0.02) | 0.47 | 0.0 / 3.5 / 96.5 |
| Like the three, chance 10 times as large | 0.90 | 0.04 (0.01 to 0.06) | 0.30 | 0.0 / 86.5 / 13.5 |
| Like the three, chance 15 times as large | 0.90 | 0.10 (0.07 to 0.12) | 0.20 | 0.0 / 100.0 / 0.0 |
| One of the three is the odd one (taste x 2), the fourth isn't | 0.84 | -0.03 (-0.05 to -0.01) | 0.89 | 0.0 / 0.0 / 100.0 |
| Every AI has its own degree of oddness, the fourth by luck | 0.89 | 0.00 (-0.06 to 0.09) | 0.89 | 9.8 / 13.8 / 76.5 |
| One spelling in ten isn't joined | 0.90 | 0.09 (0.04 to 0.15) | 0.89 | 81.2 / 18.0 / 0.8 |
| Really different: taste x 1.25 | 0.91 | 0.02 (0.01 to 0.04) | 0.89 | 1.5 / 43.0 / 55.5 |
| Really different: taste x 1.5 | 0.91 | 0.04 (0.02 to 0.08) | 0.89 | 32.8 / 52.8 / 14.5 |
| Really different: taste x 2 | 0.91 | 0.09 (0.06 to 0.13) | 0.90 | 96.5 / 3.5 / 0.0 |
| Really different: taste x 3 | 0.90 | 0.19 (0.13 to 0.25) | 0.90 | 100.0 / 0.0 / 0.0 |
| Really different (x 3) in 4 of 16 categories | 0.90 | 0.05 (0.01 to 0.10) | 0.89 | 22.0 / 64.8 / 13.2 |
| Really different (x 1.5) and chance 3 times as large | 0.90 | 0.04 (0.02 to 0.07) | 0.70 | 22.0 / 60.8 / 17.2 |

**False alarms.** With a fourth AI like the three, a copy of one, one that follows fame, one that gives fewer names or one with up to six times as much chance, "confirmed" came up in 0.2% of worlds at most. AIs with far more chance than that fail the fourth condition.

**Other made-up AIs, by the reviewer.** A second simulation shares no code with the first: other fame, questions with three hidden traits, the measure and the rule written again (`design/second_look_v0_81.py`, 45 brands, 400 worlds a row).

| Fourth AI | Gap | Same names, asked twice | Conf. / undet. / fals., % | Confirmed without lone names, % | Confirmed in the best case for spelling, % |
|---|---|---|---|---|---|
| Of the same kind as the three | 0.00 | 0.86 | 0.0 / 2.2 / 97.8 |  |  |
| Smaller: chance x 3, half the attention to the question, fame counts 1.3 times | -0.01 | 0.68 | 0.0 / 0.2 / 99.8 |  |  |
| Smaller still: chance x 5, fame counts 1.6 times, 3 to 5 names | -0.02 | 0.50 | 0.0 / 0.0 / 100.0 |  |  |
| Smaller, and a taste of its own (x 1.5) | 0.02 | 0.69 | 2.0 / 31.8 / 66.2 |  |  |
| Only noisier: chance x 8 | 0.04 | 0.29 | 0.0 / 97.0 / 3.0 |  |  |
| Thinks longer: half the chance, 1.5 times the attention | 0.00 | 0.93 | 0.0 / 1.0 / 99.0 |  |  |
| Thinks longer: twice the attention, fame counts 0.8 times | 0.04 | 0.93 | 29.0 / 62.7 / 8.2 |  |  |
| One brand in 50 under a spelling nobody joined | 0.02 | 0.86 | 1.0 / 47.8 / 51.2 | 0.0 | 0.0 |
| One brand in 20 | 0.04 | 0.86 | 24.2 / 61.0 / 14.8 | 4.2 | 0.0 |
| One brand in 10 | 0.09 | 0.86 | 85.0 / 14.8 / 0.2 | 43.5 | 0.0 |
| One brand in 10, and really different (taste x 2) | 0.17 | 0.87 | 99.8 / 0.2 / 0.0 | 99.8 | 78.2 |
| Each AI has its own oddness, a little (0.2) | 0.00 | 0.86 | 1.0 / 9.8 / 89.2 |  |  |
| Each AI has its own oddness, as in the kit (0.35) | 0.00 | 0.86 | 11.0 / 10.8 / 78.2 |  |  |
| Each AI has its own oddness, a lot (0.6) | 0.01 | 0.86 | 18.2 / 11.2 / 70.5 |  |  |
| Really different: taste x 1.5 | 0.04 | 0.87 | 23.2 / 55.5 / 21.2 |  |  |
| Really different: taste x 2 | 0.08 | 0.87 | 95.2 / 4.2 / 0.5 |  |  |

A smaller AI that only leans on fame and chance isn't confirmed. One that thinks longer and follows the question much more closely is, in 29.0% of worlds, with no taste of its own: the names do differ, and the way of thinking is the reason. The best case for spelling removes every false alarm by spelling here, and still confirms a real difference in 78.2%.

**Three cases remain.** Unjoined spellings and longer thinking, above. And if every AI has its own degree of oddness, one of the four has to be the oddest, and by luck of its character it is DeepSeek: 9.8% confirmed, about one world in ten. In the reviewer's worlds it is 1.0%, 11.0% or 18.2%, for little, middling and much oddness, and the same rule names one of the three US models in 3.5%, 22.2% and 46.2%. That is far above the 2.5% that a reader may expect from an interval of 95%. The interval covers other categories. It doesn't cover other AIs. In those worlds DeepSeek really is further away than the three, so the label is right about these four models. It would be wrong about DeepSeek as a kind of AI, or about its country.

**Power.** A real gap of about 0.09 is confirmed in 96.5% of worlds, one of about 0.05 in 32.8%. A difference limited to four of the 16 categories is confirmed in 22.0%, and mostly comes out undetermined.

## §7 What each outcome would mean

| Result | In plain words |
|---|---|
| CONFIRMED | Asked the same questions, DeepSeek's brands are further from the three US models' than those are from each other. One of four AIs has to be the furthest, and this study can't say if that is more than luck |
| FALSIFIED | If DeepSeek's brands are further away, it is by less than the 0.05 fixed here |
| UNDETERMINED | The study can't say. The gap is printed with its interval |

**What a confirmed result doesn't show.** That China is the reason. A smaller or older model, other training texts, the thinking mode, spellings and plain luck of the four that were picked all fit, and older US models show gaps of the same size (§1). It says nothing about which brand is better, about shoppers, about sales or about the Chinese market. The questions are in English and speak as people in the US.

## §8 Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research.

**The makers of the models.** Claude, made by Anthropic, designed and coded this study, and Anthropic is one of the companies compared. The safeguards are v0.80's: the reading is done by rules, the reader and the session that joins spellings can't see which model gave an answer, and the rule for the result was fixed before any answer existed. The ties of the author's employer's group with the makers of the three US models are stated in v0.80's registration, §8.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026.

**No early use.** Nothing from this study is shown to a client or used in a sales text before the table, the answers and the results are public.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. The answers are published as answers generated by AI, as DeepSeek's terms ask.

**Use of AI tools.** Claude Opus 5.6 proposed the design and wrote this text, the scripts and the tests, and reviewed them a second time from the start (`DEVIATIONS.md`, Entry 1). A separate session of the same model, which had written none of it, reviewed the kit before the lock, ran its own simulation and changed the text and the code (Entry 2). It may share the drafter's blind spots. No person checked the code. Another session writes a second scoring program from §3 without the study's functions. If the two differ, nothing is published until the cause is found and written in `DEVIATIONS.md`.

## §9 Limits

1. One DeepSeek model, one week, US English, developer service, search off.
2. Three US models are a small yardstick. Others might be closer to DeepSeek, or further away.
3. AI models from the three US makers wrote the questions, or a rule built on Claude's words did. Each set is left out in turn. No set comes from DeepSeek.
4. DeepSeek is asked about a day after the others.
5. Asking for five names hides the sixth. A cosine is led by the brands named most, so differences among rare names count little.
6. The US models were asked once in v0.80. How steady they are is taken from older lists with other questions.
7. `deepseek-flash` can move to a new version without notice.

## §10 Cost

| | Low | Expected | High |
|---|---|---|---|
| Tokens an answer, thinking included | 500 | 1,500 | 5,000 |
| Off-peak, 1,632 calls | $0.50 | $1.48 | $4.91 |
| The same in peak hours | $1.01 | $2.96 | $9.82 |

No answer of this model is on record in the program, so the length of its thinking is a guess. List prices for a million tokens, read on December 24, 2026: $0.15 in and $0.60 out off-peak, double in peak hours (01:00 to 04:00 and 06:00 to 10:00 UTC, Monday to Friday). Before each call the script reserves its worst case at the peak price. It pauses at $5 and never sends a call that could take recorded spend past $10. A request whose connection breaks may be billed without a record. The service is prepaid, so the balance on the account is the outer limit.

## §11 Order of events

1. This study is locked before v0.80's first answer. The script compares the time of the anchor file with the time of v0.80's first call and refuses to start if the anchor is later.
2. v0.80 collects its answers and tags them on origin (`v0.80-acquisition-locked`).
3. DeepSeek is asked. The script refuses to start before that tag exists, or beside another paid collection.
4. Reading, joins, scoring, once.

**If v0.80 is incomplete.** A question counts only if all four AIs answered it, and the numbers of §3 decide what is left. If v0.80 doesn't collect in its window, DeepSeek isn't asked either, and nothing is spent. If v0.80 moves to January, this study needs a new revision with new dates. If v0.80 loses one of its three models, there is no test, since the rule needs three.

**Stopping rule.** None on results. The collection ends when all calls are answered, or at the time or cost limit. What failed is asked again until then. After the tag nothing in `prereg/` or `scripts/` changes. Later changes are dated entries in `DEVIATIONS.md`, and anything computed beyond this text is called post hoc.

**Change log.** r1, 2026-12-24: first text. Changed the same day, before the lock, after a separate review (`DEVIATIONS.md`, Entry 2).
