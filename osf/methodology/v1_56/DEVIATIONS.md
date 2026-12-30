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
