# DEVIATIONS: Accuracy, v1.56

Dated entries. Nothing here is a result.

## Entry 0. How conflicts were handled when the brands were picked (December 26, 2026)

The brands come from the list registered for v0.80 before any answer existed. Before the draw, a program took out the brands that carry a mark in v0.80's registered list of ties, the brands that v0.80's registration (part 8) names as owned by a company with a tie, the own labels of stores with a mark, and two makers of smart beds. While the facts were read, a brand was also dropped if its page named one of those companies as its owner, or if its site sold consumer electronics, home appliances or a smart bed under its own name. No new search for ties was made. The conflict statement of the registration is the approved one.

## Entry 1. The selection rule changed after a trial of page reading and before any AI was asked (December 26, 2026)

The first rule asked for five facts a brand in ten categories, 300 facts. A trial on the first category, mattresses, showed its cost: 26 brands opened, 4 in, about 75 page reads, because a shop's site states warranty and trial and seldom owner, founding year, head office or founder. The second rule (r2) asks for two or three facts a brand, eight brands in each of seven categories, about 150 facts, and lets company facts come from the owner's own site or from the company's own filing with a regulator. Both rule texts are kept. The change was made on the day of the trial, before the study was locked and before any model had been asked a question of this study, so no answer could shape it. What the smaller list costs was worked out on made-up answers (`design/made_up_v1_56_r2.csv` against `_r1.csv`).

## Entry 2. A separate review changed the main test, before any AI was asked (December 26, 2026)

Another session read the draft and wrote none of it. It found that the first main test, Krippendorff's alpha between the two readers above 0.80, asks the wrong question. When the models are right 95% of the time, alpha falls under the bar even for readers who each get 98 of 100 answers right, at any size of the list. Two readers that always say "right" agree on everything and find nothing. The same day, before any AI had been asked anything for this study, the session that coordinates our studies decided:

1. The main claim is now that flags by both readers catch more than four in five planted wrong facts (whole 95% range above 0.80) and accuse fewer than one planted right answer in twenty (whole range below 0.05).
2. Every fact gets one planted wrong and one planted right answer, and half of the wrong ones are hedged. The first draft had 40 of each, all plain, so a shared habit about hedges didn't show.
3. The agreement of the readers stays as a description.
4. Brands of one company count as one unit.

No answer of this study existed, so none could shape the change. The bars are a choice. They were not tuned on the made-up worlds: the review proposed them together with the test.

What the review found between the text and the programs was mended the same day. Shares are now not worked out at all unless the main test is CONFIRMED (the first program stored each reader's shares in every case). An answer cut off at the length limit doesn't count. A planted wrong value can't mean the same as the fact. The dates of the readings are in the text. The verdict "out of date" is gone, because the list holds almost no earlier facts: an old fact counts as wrong. The second test, alpha between the rounds, became a description of how many flags come back. The manifest covers the second scoring program and the shell scripts.

While mending we changed three things that the review hadn't asked for. A planted answer that a reader didn't judge now never helps the check: a right one is left out of the count, where the review would have counted it as not flagged. Half of the planted right answers are hedged too, in forms with the fact in them, which the review proposed in its text for the planted answers and which its trial program didn't have. The figure "of 100 flags, at least N are right" uses a stricter formula than the review's, which put the share of flagged answers in the place of the share of wrong ones and came out too high when wrong answers are rare.

## Entry 3. The second look at the mended text, before any AI was asked (December 26, 2026)

Another session, which wrote neither the draft nor its mending, read text and programs together, before any AI had been asked anything for this study. The main test, its bars and every figure that the scorer works out stay as they were. These things changed:

1. The printed line "of 100 flags, at least N are right" appears only when N is 50 or more. Below that the report says that the study can't tell. The figure stays in the result file.
2. The pause went from $22 to $27. With $11 kept for the readers, the old pause would have stopped the answers at $11, and their high estimate is $15.81. The hard stop of $30 didn't change.
3. The text now says that no answer is asked for later than 72 hours after the first one. The collector always had this rule.
4. Some planted answers were bad English or made no sense ("in United States", "many buyers report lifetime", a founding year that "changes"). Their wording was mended.
5. The selection rule's first version still named the verdict "out of date". The second version now says that it no longer exists.

The second look also proposed that a person reads the flags on real answers. We don't do that. The limits say that no person read them.

A third session wrote the second scoring program from the text alone and noted where the text could be read in two ways. Both programs had read every one of those places the same way, and the text now says it outright. It also asked what happens with a file that can't be right. Neither program refused such a file then. Five refusals were added, to the text first and then to the programs (§3, points 4 to 8).

Changes to the list of facts, all before the lock:

1. A wrong owner, founder or city that we plant now comes from the same category or from a short list of our own, never from another category. An airline owned by a mattress company was too easy to see.
2. Another session read all addresses again and marked the facts. Only those marked AGREE enter. A brand left with one fact leaves the list. Reasons why facts left are public in `prereg/selection/second_reading_v1_56.csv`.
3. The brand Lee (jeans) left the list whole. Reason: owner changed to a group on our ties list. The second reading found that Kontoor Brands completed its sale to Authentic Brands Group in November 2026, and the page and its words are in `prereg/selection/left_out_v1_56.csv`.
4. Every founding year was looked up on a second page. Travelpro's left the list for that reason, and with it the brand, which had one fact left. Lodge's founding year (1896) left too: its own history page tells of a fire in 1910 and says that the company was reborn then. Lodge keeps two facts.
5. The company behind every brand was looked up, for the unit of the ranges. Two pairs with a company in common only in part count as one unit each, to be on the careful side: Joe's Jeans and Lands' End, July and Antler. Saatva and Xero Shoes, with one investor in common, stay two.

For a fact with two founders or two owners, a rule was missing. Decided before any AI was asked: an answer that names one of them is right, unless it says that this one was the only one. The rule stands in the registration (§2.3) and in the readers' instructions, and no planted wrong value names either of the two.

After that, one session read all 274 planted answers beside the facts and looked up on public pages whether a wrong one could be true. No verdict and no hedge changed. The wrong value of 12 facts did, and the wording of others:

1. Three wrong values stood on a public page for the very brand: a 10-year warranty for Plank (its length before 2025), and 30 days of returns for Frame (an older page) and A.P.C. (a guide to return policies). They are now never planted there.
2. Wrong founding years one to four years from the fact are gone. A brand's first year can be counted in more than one way.
3. Sentences that no AI would write are gone: an airline founded in 1845 (a founding year now stays within its category too), an airline whose program carries another airline's name, a head office moved from Tokyo to Sacramento, two private persons as the owners of another brand, and "nights" to return shoes, which stood in wrong answers only.
4. "Lifetime" alone became "a lifetime warranty", and a double full stop went.

The same session opened the pages behind the companies whose source had been seen by its title only. All companies stay as they were.

The program that puts the lists together now refuses a fact without an id, one company written in two ways, and one fact listed with two companies, kinds or categories.

## Entry 4. Newer models on the day of the answers (December 30, 2026, after the lock and before the readers and the score)

This study asks GPT-6 Astra. It isn't OpenAI's newest: GPT-6.2 Astra came out on November 17, 2026, and GPT-6.3 Astra on December 11, 2026 (OpenAI's changelog, https://developers.openai.com/api/docs/changelog). The registration names the panel of v0.80 and doesn't mention this. One of the two readers, Claude Sonnet 5.5, also has a newer version, Claude Sonnet 5.6 (December 21, 2026). Nothing is swapped, as registered. No text of this study calls its models the newest.

**Effect on the questions, the rules, the labels and the scorers:** none.

## Entry 4b. One answer came in after the tag of the answers (December 30, 2026, before the readers and the score)

One call of round 2 to Gemini 4 Carbon (Swiss Diamond, where it is made) came back empty at 13:58 UTC. The collector asked again, as its rules say, and the answer came at 14:03 UTC. By then the control program had already committed and tagged the answers, because it didn't wait long enough. So the tag `v1.56-acquisition-locked` holds 701 of the 702 answers, and the commit after it adds the last one. The tag stays where it is.

The list of requests for the readers had been written without that answer (975 in place of 976). It was made again from all 702 before any reader was asked. The first list was never sent, and no line of the other answers changed.

**Effect on the questions, the rules, the labels and the scorers:** none.

## Entry 5 (December 30, 2026, after the lock and before the score): the texts for every ending

**What.** The paper, the plain report and the site entry were written for every ending of §4: READY, NOT READY (too few planted mistakes caught, too many right answers accused, or both), NOT SHOWN READY (the first bar unclear, the second, or both) and NOT ENOUGH ANSWERS. A READY has parts for how many of 100 flags are right (a figure, or the registered sentence below 50) and for the flags that come back (mostly, often not, too few to say, none). A short note covers a study that can't be scored: the scorer refuses the file, a model is no longer served, or the time or the money runs out. A program takes the figures from the files of the locked scorer and chooses the sentences by fixed conditions. It gives no label.

**When.** They were written on December 30, 2026, while the answers were being collected, by a session of Claude Opus 5.6 that had seen no answer, no verdict of a reader, no count and no result, and had not opened the folder of the data.

**What stays the same.** These texts touch no question, rule, bar or test, and not the scorers. No file under `osf/methodology/v1_56/` was changed for them, apart from this log. The registered sentence of each ending (§7) is taken from the registration word for word. Shares among the real answers appear only after a READY. With any other word the texts state none.

**Where the texts say more than §4 and §7.** None of it changes a rule, a figure or a label.

1. *Advice first.* The report opens with a box, What to do on Monday, and the site entry with a line for the reader's brand. Every ending says there to open the brand's page before acting on a flag.
2. *Each reader alone.* How many planted mistakes each reader saw, how many right answers each called wrong, how many mistakes got past both, and what a flag by one reader alone would catch and accuse. It has no test.
3. *Each kind of planted mistake.* The registered table of the forms, with each reader beside the pair, and the same counts by kind of fact. The texts name the form or the two forms caught least. If more share the lowest figure, they say how many. The paper also names every hedge of which more than half got past the pair.
4. *What luck alone gives.* Two readers that always say "right" would catch none and accuse none. The other comparison takes how often each of our readers said "wrong" on the planted wrong and right answers, and deals those verdicts out blindly. The pair would then flag the product of the two shares, among the wrong answers and the right ones alike. It uses the planted answers only.
5. *What a READY takes.* The smallest count of caught mistakes and the largest count of wrong flags with which the exact range alone clears its bar. The range over companies can ask for more, and the texts say so.
6. *Do flags come back?* The registration has a sentence for "mostly" and one for "often don't", and sets no line between them. The texts say "mostly" from 75% on, and use neither word if there are fewer than 10 flags to compare. Each text says that this line isn't in the registration and was drawn after the lock and before the score. Beside it stands the share of all answers of round 2 that were flagged.
7. *The second scorer.* The paper says whether the second program gave the same label, word and figures on the same file, or how far they differ, whichever is true.

**Models.** The texts say that GPT-6 Astra isn't OpenAI's newest model (GPT-6.2 Astra, November 17, 2026; GPT-6.3 Astra, December 11, 2026), and that Claude Sonnet 5.5 isn't the newest Sonnet (Claude Sonnet 5.6, December 21, 2026). They say which models were asked in batch, from the raw files, and that this study didn't test whether such answers are like live ones.

**Tests.** The program ran on 30 named made-up results, one or more for every ending, and 40 random ones: 1,776 checks, no fault. Each result went through the study's own scorer, on the locked facts and planted answers with made-up verdicts. For each one a program built the paper's text, the report and the site entry. It checked the registered sentences, open figures, the place of the advice, the rule on flags, the sums of the counts, that no share appears without a READY, and the marks of a draft. The second scoring program ran on each. The report's pages were built for every named result, and some were looked at. Before the second reading, the PDF of the paper was built for five endings, and the recount agreed with the scorer and the texts on five results. After it, both were done again for two. No person has checked the texts.

**The second reading.** A second session of Claude Opus 5.6, which had written none of the texts, read all of them on December 30, 2026, before the score. It had seen no answer, no verdict and no count, and it didn't open the folder of the data. It added results at the edge of the rules: one right answer accused, one kind of fact missed whole, mistakes that slip past in a few companies only, and readings that are missing. It changed these things in the drafts:

1. *Where the answers are.* The report said that every answer is at the tag of the lock. The answers came later, so it now names the branch.
2. *What a READY takes.* The sentence read as if the smallest count were enough. A result can have it and still be NOT SHOWN READY, because of the range over companies.
3. *Of 100 flags.* Below 50, the paper said that the list is too small "however good the readers are". That isn't true of every such result. The reason given now depends on the figures. Above 50, the condition now names real answers that aren't wrong and the right answers that were planted, as §4 does.
4. *Missing verdicts.* A planted mistake that a reader didn't judge was described only as having got past. The texts now say how many lack a verdict.
5. *One kind of fact.* If more than half of the planted mistakes about one kind of fact got past the pair, the texts now say so. A READY could have hidden it.
6. *Flags that come back.* The line of 75% is now marked as set outside the registration. "So one asking isn't enough" went, because it said more than the result. The two other explanations of §7 stand in its place.
7. *Advice.* After a READY the advice now opens with what the result means: two AI readers may make a first check, and a person has the last word. After NOT SHOWN READY it says "yet" and that we can't tell, so that nobody reads it as a no.
8. *Shares of what.* The abstract and the lines on each reader now say "planted" and "of the answers of a model". If no right answer was accused after a READY, the report opens with "none" instead of 0%.
9. *Our rule.* "Too few" and "too many" on the site are now said to be so by our rule. Two titles were made plainer.
10. *Models.* The sentence on Claude Sonnet 5.5 is new.

**What may still change.** Before the score, a correction is a dated entry like this one, with new sums. After the score only layout, grammar, dates and links may change, and one paragraph on something that happened during the calls, copied from a dated entry. Any other change needs an entry that quotes the old and the new sentence. The report and the site entry appear with the paper or after it, because §8 allows no early use.

**SHA-256 of the files** (they are on this branch, `v1.56`, from this entry on)

```
873d787062e50c42150ca4db6c55c2a6fcd187be14158af321914719de8d3fe1  papers/v1_56/texts_kit.py
50a56b7814b3d9943e4fbde50394571ad7815d70ea2547db422232a4847a21b5  papers/v1_56/texts_v1_56.py
b1340002cc0c522a0354ee941886084d83b442f50d1b0cb695882ed50062958c  papers/v1_56/v1_56_paper_template.md
0825c434572f5c782e97ebf49da950d9cfd34e26bb7e0b5a3bca5a37c8c127a0  papers/v1_56/tables_as_tabular.lua
ff2b33c42c67604490d59627e3c2a03d56c35e02e904f33e500db99d00786899  papers/v1_56/made_up_texts_v1_56.py
e29dcb7fbc7844e0e94c980b2da4ba8139365a491ad1c43300a98812201148ca  papers/v1_56/test_texts_v1_56.py
60a59caadca86a952101dd48b3d03beff967b850c1fda076bc384ce9cc037bed  papers/v1_56/recount_v1_56.py
dca13811f824957e0a05ad35306b771036f5bc592c73191ff3c4c7b6ff20f35e  reports/plain/plain_ending.py
```

**Effect on the questions, the rules, the labels and the scorers:** none.

## Entry 6 (December 30, 2026, after the score): corrected and added sentences in the paper, the report and the site entry, and what was looked at after the result

**What.** Entry 5 fixed the texts for every ending and allowed only changes of layout, grammar, dates and links after the score, and one paragraph on the calls. Any other change needs the old and the new sentence. The result is READY: 117 of 117 planted wrong answers flagged, 0 of 117 planted right ones. On it some sentences were weak or easy to misread, and the most useful finding for a reader wasn't in them. They were changed after the score, by a session of Claude Opus 5.6 that knew the result. It's the session that wrote the first version (Entry 5). The registered sentences, the label, the word and the figures of the scorer are the same.

**Old and new.**

| Where | Old | New | Why |
|---|---|---|---|
| Report and site, title | Two AI readers caught most of the wrong brand facts we planted | AI can make a first check of what AI says about your brand | They caught all of them, and "all" in a title reads as "it misses nothing". The new title says what it means for a brand, no more than the first advice of Entry 5 |
| Report, first box | Two AI readers may make a first check of what AI says about you. Keep the last word for a person. | Check your returns period first. Both readers called 32% of the AI answers about returns wrong. | The most useful finding for a brand wasn't in the texts. The old advice is in the title and in the next line |
| Report, first box | Did you get a fact check made by AI | Got a fact check made by AI | Room |
| Report, first box | Two AI readers can miss the same one. | A vague answer may slip past. | On planted mistakes they missed none, so the reason is given |
| Report, line under the box | They caught 100% of them. They called none of our planted right answers wrong. Real mistakes may be harder to see. | Two AI readers caught all 117 mistakes we planted, and they flagged no right answer of ours. Real mistakes can be vaguer than ours. | "None ... wrong" holds for the pair only: GPT-4o called 8 of them wrong |
| Report, what we did | such as a warranty or a founding year. For each fact, a program wrote one wrong answer and one right answer. | such as a warranty. For each, a program wrote a wrong and a right answer. | Room |
| Report, each reader | Claude Sonnet 5.5 saw 117 of the 117 planted mistakes, and GPT-4o saw 117. A flag needs both. Every way of putting a mistake was caught each time. | Each reader found all 117 mistakes. But GPT-4o alone also called 8 of our right answers wrong. With two readers, none of them became a flag. | Page 1 didn't say why two readers are needed |
| Report, the main test | Both readers flagged 117 of 117 planted wrong answers, or 100% (97% to 100%). They also flagged 0 of 117 planted right answers, or 0% (0% to 3%). | Both readers flagged 117 of 117 planted mistakes and 0 of 117 right answers. They can still miss some. Each of ours was a clear mistake, about a fact that we picked. | 117 of 117 is easily read as "it misses nothing". The ranges are on page 2 |
| Report, real answers | Of 702 real answers, both readers called 11% wrong (6% to 16%) and 87% right. That's no figure for brand facts in general. | Both called 79 of 702 real answers wrong, or 11% (6% to 16%). It's a share of the answers to our own questions. Others would give another figure. | It wasn't clear what the 11% is a share of |
| Report, of 100 flags | Of 100 flags, at least 50 are right, if the readers treat real answers as they treated ours. | At least 50 of 100 flags are right. That's a floor, set by the size of our test. It doesn't say that the other half are wrong. | It could be read as "half of the flags are wrong". The condition stays in the box The numbers |
| Report, The numbers; site, more on this result | Of 100 flags, at least 50 are right. That holds if the readers accuse real answers that aren't wrong no more often than the right ones we planted. | Of 100 flags, at least 50 are right, if the readers accuse real answers that aren't wrong no more often than the right ones we planted. That's a floor and no estimate: with 117 right answers we can't rule out false flags on up to 3% of them. The registration prints no figure below 50, and ours is just at that line. | The same, and the figure lies just at the line of 50 (50.01 before rounding down) |
| Site, for your brand | Two AI readers may make a first check of what AI says about you. Keep the last word for a person: open your page before you act on a flag, and don't read "no flags" as "no mistakes". | Start with your returns period: ask AI for it, and compare the answer with your page. AI can make the first check of the rest. Open your page before you act on a flag, and don't take "no flags" for "no mistakes". | As in the report's box |
| Site, line under the title | They caught 100% of them. They called none of our planted right answers wrong. Real mistakes may be harder to see. | Two AI readers caught all 117 mistakes we planted. Real ones can be vaguer, so a person has the last word. | As in the report, within the site's 110 signs |
| Site, found | Two AI readers caught 100% of the wrong brand facts we planted and accused 0% of the right ones. Each flag still needs a look at the brand's page. | Two AI readers caught all 117 wrong brand facts we planted and flagged no right answer of ours. Real mistakes can be vaguer, so a person has the last word. | The perfect count needs its limit beside it |
| Site, in short | Of the 702 real answers, both called 11% wrong (6% to 16%) and 87% right. Of 100 flags, at least 50 are right, if the readers treat real answers as they treated ours. | Of the 702 real answers, both called 79 wrong, or 11% (6% to 16%), and 55 of those were about returns periods. Our mistakes were clear ones, and real ones can be vaguer. | As above. The figure on 100 flags stands further down with its reason |
| Site, more on this result | Claude Sonnet 5.5 saw 117 of the 117 planted mistakes, and GPT-4o saw 117. A flag needs both, so what only one saw doesn't count. All of them were flagged. Every way of putting a mistake was caught each time. | Each reader found all 117 mistakes. But GPT-4o alone also called 8 of our right answers wrong. With two readers, none of them became a flag. | As in the report. The sentence on what a READY takes went from here and stays in the report |
| Paper, 4 | These two AI readers found most of the wrong facts that a program planted, and they seldom accused a right one. | These two AI readers found all the wrong facts that a program planted, and as a pair they accused no planted right answer. | Exact on this result |
| Paper, 5, limit 8 | a few days | two days | All questions were asked on December 29 and 30, 2026 |
| Paper, references | agreestat.com/papers/bjmsp2008_interrater.pdf (read on December 26, 2026) | Read at agreestat.com on December 26, 2026 | The address ran over the margin |

**Added after the score.**

| Where | Text |
|---|---|
| Report, a new block on page 2 | After the result, an AI session opened the 79 flagged answers. That wasn't registered. 53 give another value than the page. 15 give an older one. In 11 the page's value is there too, beside another one. For 7 returns periods all six answers were flagged, and for 5 of them all six gave the same number. So AIs that agree can be wrong together. Of the 55 flagged answers on returns, 34 said 30 days. The readers differ on 13 answers. In 6, GPT-4o was too strict, such as on 100 days for 100 nights. |
| Site, more on this result | The same block |
| Site, beside the verdict | It's no sign that the readers miss nothing. |
| Report, use of AI; site, above the test | In the report: A few were corrected or added after the result, and the study's log quotes them. On the site: We corrected and added a few after the result, and the study's log quotes them. |
| Paper, abstract | That is a share of the answers to these questions, and 55 of the 79 are about the time to return goods. Every planted mistake contradicts the page in plain words, so the count is no sign that the pair misses nothing. |
| Paper, 2.7 | After the score some sentences were corrected or added, and Entry 6 of the log quotes each one, old and new. Section 3.6 and limit 10 are among them. |
| Paper, 2.7, the one paragraph that Entry 5 allows | One call of round 2 to Gemini 4 Carbon came back empty (the words of Entry 4b, shortened) |
| Paper, 3.2 | The 8 right answers that GPT-4o called wrong were all put as "It's typically around …, depending on the product", of which there were 11. |
| Paper, 3.4 | It is the lowest figure that this test allows, and no estimate. Not one of the 117 planted right answers was accused, and a rate of false flags of up to 3% still cannot be ruled out. Set against the lower end of the share flagged, 6%, that rate alone could make up half of the flags. The figure stands just at 50, the line under which the registration prints none. |
| Paper, 4 | A count of 117 out of 117 is easily read as "it misses nothing". Four things speak against that. Each planted mistake contradicts the page in plain words, while a real one can be vague, or wrong for some products only. The facts were chosen because a page states them in one sentence. Every question asked for one fact, so the answer had one place to look at. And the interval still allows a pair that misses 3 in 100 of such mistakes. One reader can do worse than two. GPT-4o alone called 8 of the 117 planted right answers wrong. Claude Sonnet 5.5 called none of them wrong, so no flag came of it. For a brand the time to return goods is the place to start. That is a description of 29 such facts, and no test. A returns period changes more often than a founding year, which may be one reason, and this study cannot tell. |
| Paper, 5, limit 10 | Clear mistakes. Every planted mistake contradicts the page in plain words, also the hedged ones. An answer that is vague, or right for some products only, is harder to judge. Neither kind was planted. |
| Paper, use of AI | The first of these sessions corrected and added some after the score (Entry 6 of the log). |

**Section 3.6 of the paper, in full.** Nothing in this section was registered or has a test. A session of Claude Opus 5.6 opened the 79 flagged answers beside the words of the pages. No person did. The list is public (`flags_after_v1_56.csv`). *What kind of mistakes.* 53 of the 79 answers give another value than the page and nothing else. 15 give a value that held earlier or that stands on an older page, such as the former name of a frequent flyer program. In 11 the value of the page is in the answer too, beside another one or as a former one, and a person could argue about those. Each of the 79 says something else than the page, or more than it. The list describes AI answers of two days and is no statement about any company or its products. *Which facts.* The flags fall on 25 of the 117 facts. 55 of the 79 are about the time to return goods, which is 32% of the answers on that question. No answer about a founding year or an owner was flagged. For 7 of the 29 returns periods all six answers were flagged, and for 5 of these all six gave the same number. So AI systems can agree on a value that is not the page's. Of the 55 answers, 34 said 30 days, 42 gave a shorter time than the page and 13 a longer one. *Where the readers differ.* They differ on 13 answers. In 6 of them GPT-4o called an answer wrong that holds the value of the page: it took 100 days for something else than 100 nights, or minded the day from which the days are counted, or an older value beside the right one. The rule for the readers says that nights count as days. In the other 7 the answer itself can be read in two ways, such as one that names the founders of a company when asked for its owner. *What both called right.* All 610 answers that both readers called right hold the value of the page, as a search by program for the value shows. So no plain mistake was found there. An answer with the right value and a wrong statement beside it would not show in such a search.

**How that was done.** The session read the 79 answers that both readers called wrong and the 13 on which they differ, beside the page's words in `prereg/facts_v1_56.csv`. It opened no web page. It sorted each by hand, once, and `after_v1_56.py` holds the sorting, checks that no answer is missing and counts. "An older one" means a value that the study's own files name as an earlier one or as standing on an older page, or an answer that an airline isn't a member of an alliance that its page now names. For the 610 answers that both called right, the program looks for the page's value in the answer, as words or as the same length of time. None lacks it. No label rests on any of this.

**Charts.** Page 1 of the report and the site show the flagged real answers by kind of fact. Entry 5 had the planted answers there, which are now two full and two empty bars. Their counts are in the report's last table and on the site under the chart. The paper has the charts of Entry 5.

**Recount.** `recount_v1_56.py`, written before the score, works out 76 figures again from the public files without the study's scorers. All agree with `result_v1_56.json` and with the texts.

**Tests.** The program was run again on the 30 named and 40 random made-up results after the changes: 1,916 checks, no fault. The new sentences appear on the real result only. All pages of the paper and the report were looked at as images. No person has checked the texts or the sorting.

**SHA-256.** The first three take the place of the sums of the same files in Entry 5. The other files of Entry 5 are unchanged. The report and the site entry aren't out yet, so their files have no sums here.

```
873d787062e50c42150ca4db6c55c2a6fcd187be14158af321914719de8d3fe1  papers/v1_56/texts_kit.py
c55c301d32c7472eba36b1a221ed13eecf2b3c00ba643ba2cfba4c2e657cc6cd  papers/v1_56/texts_v1_56.py
844f11826eee5ec049e9b98194026e19410362da474787e12cdcea6a171b0580  papers/v1_56/v1_56_paper_template.md
0335fa7069d0922f776747568de71dd5894bd2fa1a59881ccd0b131042cee430  papers/v1_56/after_v1_56.py
fafeda8da3930c671d477f067893d7e5c3324433cb5948a16a5a9eaa9f51e6c2  papers/v1_56/after_v1_56.json
e764fe5794941e46c529b913f4a96c1b8956738d29a07a8c36954e6fc8db0dae  papers/v1_56/flags_after_v1_56.csv
60a59caadca86a952101dd48b3d03beff967b850c1fda076bc384ce9cc037bed  papers/v1_56/recount_v1_56.py
42f9e889703ad2534d366fbcc5e6cd15a3627f29255fca8e480bacebd3b0684e  papers/v1_56/note_v1_56.md
e118499c3d596d28b48b81d2d9da1cd5e4b1700b144c866cca785e9f8982f812  papers/v1_56/provenance.json
1168bf44e8505b7049f79e49e7fe74c02083571be5574f28a32f075f9a4e3299  papers/v1_56/figs/chart_01.pdf
58cd2a031152379c8d2896266290d6fa88ef9109a9cf1575044e4c2f66fc086e  papers/v1_56/figs/chart_02.pdf
9e377c5ad9fb65a4537b57d15b98fe04793d623ae196800f446730830d7bf25c  papers/v1_56/figs/chart_03.pdf
b311dbdcc3d00ce7c45813984d882505c14d2efbd9150cd14c974edd6d7e1bdd  papers/v1_56/v1_56_paper.md
499bb27b203848ea0979424f2010a7b2ee9e299d482eafd26fa6e34348c22e4c  papers/v1_56/v1_56_paper.pdf
```

**Effect on the questions, the rules, the labels and the scorers:** none.

## Entry 7 (December 30, 2026, after the score and after the paper): what the study says about the check that clients get

**What.** The report and the site entry said that a READY helps to sell our fact check, and they didn't say that the check our clients get is another one. A reader could take the result for a test of it. The sentences below were added before the report and the site entry came out. The paper is public and stays as it is.

| Where | Old | New |
|---|---|---|
| Report, What this study can't tell you | Nothing | The check that our clients get. We didn't test it. Their answers are longer, they're read against a whole list of facts, and one of the two AI models can be another one. OpenAI switches GPT-4o off on January 14, 2027. |
| Site, what it can't show | Nothing | We didn't test the check that our clients get. Their answers are longer, they're read against a whole list of facts, and one of the two AI models can be another one. OpenAI switches GPT-4o off on January 14, 2027. |
| Site, for your brand | AI can make the first check of the rest. | Two AI models can make a first check of the rest. |
| Report, for room: other facts | Every fact is one that a brand states plainly on a page. | Ours stand plainly on a page. |
| Report, for room: how we worked | The hedges are in the table. | The sentence went. The table is on the next page |
| Report, for room: the 13 answers on which the readers differ | In the block What kind of mistakes we found | The same words, in the box The numbers |

The date for GPT-4o is from OpenAI's page on deprecations (https://developers.openai.com/api/docs/deprecations, read on December 30, 2026).

**SHA-256.** This takes the place of the sum of the same file in Entry 6. The paper's text and its figures come out the same with it.

```
2c2d41b6237179e7fa585dbe4fbcab3fda2a90646e583d4a5f40eb94e572aa2a  papers/v1_56/texts_v1_56.py
```

**Effect on the questions, the rules, the labels and the scorers:** none.
