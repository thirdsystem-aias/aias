# AIAS™ Presence Measurement Protocol: Pre-Registration v1.02 (asked by name): does AI bring up a competitor more often when the brand is less known?

**Revision r2, draft of December 26, 2026, not locked.** None of the study's questions has been put to a model.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | A buyer has a brand in mind and asks an AI about it by name. Does the AI bring up a competitor more often when the brand is less known than when it's famous? |
| Main figure | The gap between the two, in points, with its 95% interval. It's printed first, whatever the label |
| Always printed with it | How often a competitor comes up at all, and who it is |
| Design | 49 real US brands in ten kinds of business, 25 famous and 24 less known, and the same six questions about each |
| Fame | Ratings by people in the US, from a published survey. No AI and no search count is used |
| Calls | 294 questions to three models, 882 calls, in two steps |
| Models | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon. Web search off |
| Stop rule | After the first 49 questions the study stops if answers are missing, too long, or too dear |
| Cost | $9.18 expected, $17.84 in the high case. The calls pause at $30 and never pass $36 |
| Dates | December 28, 2026 to March 31, 2027 (US Central), all calls sent within 72 hours of the first |
| Lock | Tag `v1.02-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v102`, before the first call |

---

## §0 Plain summary

Someone who asks about a brand by name is nearly its customer. Companies pay for search ads on their own name to protect that moment. If an AI answers "it's fine, and you could also look at" somebody else, the brand paid to be thought of and a competitor got the introduction. This study counts how often that happens, and asks one thing about it: does it happen more to brands that people know less?

**The buyer never asks for others.** She says which brand she has in mind and what for. Any competitor in the answer was the AI's own idea.

**Why it matters to the theory.** In marketing there's an old pattern called Double Jeopardy: small brands have fewer buyers, and those buyers are also a bit less loyal (Ehrenberg, Goodhardt and Barwise 1990). The author's theory says that AI makes it worse. Our tests so far mostly start from a question without a brand in it. This one starts one step later, when advertising has already done its job.

**Things that could look like an answer, and what we do about each:**

| Another reason | What we do |
|---|---|
| The AI drops the names of the leaders into any answer. Starbucks can't be its own competitor, so a leader looks safer without being treated any better | A "yes" also has to hold when the two brands are set against the same companies, with both of them left out (§4). In made-up worlds this habit puts the whole interval of the gap above zero in 60%, and a false "yes" comes out in 1.6% |
| The mere mention of any name makes the AI list others | Then it does so for both sorts, and there's no gap. How often it happens is printed |
| The AI goes along with a buyer who hopes for a yes | Three of the six questions hope for a yes and three only ask to be told. For a "yes" each half has to show the gap by itself, in a test of its own (§4) |
| One AI does it | For a "yes" the gap has to be above zero in each of the three. That is asked of the figure, without a test for each (§4), so one AI alone can still carry a "yes": in 6% of made-up worlds (§5) |
| Less known brands often serve some states only, so another name is fair advice | The figure is printed without them, and a "yes" that can't be told from zero there says so |
| People like the famous brands more | The figure is printed with liking held the same. No label rests on it |
| The name is there because of a merger or as a warning | It isn't counted (§3). The figure with every mention is printed too |
| Our list of companies missed some | Names that aren't on it are gathered after the last call without showing any figure, and the label has to be the same with them |

## §1 Why this design

**What is new here.**

| Study | What it asks | What it leaves open |
|---|---|---|
| v0.79 | Which brands does the AI name in a question without a brand? | What happens once the buyer names one |
| v0.86 (in preparation) | Does the AI choose for a buyer, or hand the choice back? | It has no brand in the question |
| v0.89 (in preparation) | Is a customer told to stay or to switch? | The question offers a switch and asks for one name. Here no other brand is asked for or hinted at |
| v0.90 (in preparation) | Does a light buyer hear the usual name more often? | The buyer changes there. Here the brand does |
| v0.69 | Which brand takes the place of one that is sold out? | There the buyer needs another. Here she doesn't |

It uses v0.79's public list of brands and ratings and nothing else of those studies. v0.89, v0.90 and v1.01 (what discount outweighs a famous name) use most of the same brands, so results that agree wouldn't be independent. The questions and the bars here were fixed on December 25, 2026, and the last change of a rule was made on December 26, 2026 (`DEVIATIONS.md`, Entry 4), before any of those three was asked. It answers none of their questions, and no answer of any of them was opened for this text.

**What others found.** An audit of one brand (Aimclear, May 2026, as told on a blog) found that one AI gave a rival as the owner of a trademark in 8.2% of answers. A count by Adthena (May 2026, as told on another company's site) found that in 177 questions of the kind "X or Y", 86% of the ads came from brands that weren't in the question. Jack and others (2026, arXiv:2605.27439), at a vendor, report that follow-up questions mostly go deeper into brands already named. No study was found that sets famous and less known brands against each other in this way. The search was short, and none of these was read in full.

**Is the answer known in advance?** One part is. Between a famous and a less known brand, the famous one will be brought up more often for the other than the reverse. We expect that, print it, and give it no label. Two things aren't known. How often any competitor comes up in a short answer about one brand could be near zero or above a half. And whether the less known brand meets more of them, once the habit of naming leaders is out of the way, could go either way: an AI may know little about a small brand and just describe it.

**Why real brands and a survey.** With invented brands the AI would have nothing to say. "Famous" has to come from people, so it isn't an AI that decides which brands AI treats well.

**Why three sentences.** Length would decide otherwise: a talkative AI names more companies. The limit is the same for all.

**Why 15 points for a "no".** It is what a design of this size can rule out. With a bar of 10 a "no" would be rare. It isn't a line under which a gap stops mattering. The "no" is worded as what it rules out, with the interval beside it.

**What was turned down.**

| Design | Why |
|---|---|
| Asking "are there better options?" | It asks for a competitor |
| Asking each question twice | It adds little: what limits the study is the number of brands |
| A line through all the brands by their rating | It treats brands of one kind as if they were independent |
| Car insurance, as in a first list | The group that employs the author sells insurance |
| Beers, home stores, pet food, snacks | One owner has most of the brands, or fewer than two of them sell the same thing to the same buyer |

**Known before this text.** The drafter saw every rating while choosing the rule for the brands, and tried five sets of brands on made-up answers. It chose "four of each sort at most" knowing that this leaves Vanguard out, which people know at 4.4 and which leads its trade. No model had been asked anything. The rule on "the same companies" was added after the made-up AI with a habit of naming leaders got a "yes" in more than half of its worlds. The drafter knows that these models name well-known brands more often in open questions. No answer to a question like these has been seen.

## §2 Design

### §2.1 The brands

**Known** and **liked** are averages of ratings from 1 to 7 in the BRAND survey, for the brand's name and logo in 2020 and 2024, from an online panel of US residents. They are taken as they stand in the public brand list of v0.79 (`prereg/inputs/ratings_v1_02.csv`), each by the name of its column.

The rule, applied by a program (`build_v1_02.py`):

1. All brands of a kind sell the same thing to the same buyer. Eight were left out, each with its reason in the input file: six sell mainly to wealthy clients, to institutions or through others; Courtyard's full name carries Marriott; at Wells Fargo, staff opened accounts that customers hadn't asked for, a reason of its own to name another bank.
2. *Less known:* rated under 5.0, and the four least known of them. *Famous:* rated 5.0 or more, and the four whose liking is closest to that of the less known ones.

| Kind | Famous | Known | Less known | Known |
|---|---|---|---|---|
| banks | Bank of America | 6.3 | KeyBank | 2.6 |
| banks | Capital One | 6.0 | Huntington Bank | 2.4 |
| banks | Chase | 6.0 | M&T Bank | 2.4 |
| banks | Citi | 5.6 | Regions Bank | 2.2 |
| investment firms | Fidelity | 5.3 | Charles Schwab | 4.3 |
| investment firms | J.P. Morgan | 5.2 | Merrill | 4.0 |
| investment firms |  |  | Ameriprise | 2.5 |
| investment firms |  |  | Raymond James | 2.2 |
| supermarkets | Whole Foods | 6.0 | Safeway | 4.5 |
| supermarkets | Kroger | 5.8 | Food Lion | 3.4 |
| supermarkets |  |  | Stop & Shop | 2.8 |
| supermarkets |  |  | Food 4 Less | 2.5 |
| hotels | Holiday Inn | 6.0 | DoubleTree | 4.7 |
| hotels | Hilton | 5.9 | Ramada | 3.9 |
| hotels | Hampton Inn | 5.6 | Wyndham | 3.6 |
| hotels | Hyatt | 5.1 |  |  |
| airlines | Delta Air Lines | 6.0 | JetBlue | 4.8 |
| airlines | American Airlines | 5.9 | Alaska Airlines | 3.4 |
| airlines | Southwest Airlines | 5.5 |  |  |
| airlines | United Airlines | 5.5 |  |  |
| make-up | Maybelline | 5.6 | Clinique | 4.8 |
| make-up | Estée Lauder | 5.0 | MAC Cosmetics | 4.5 |
| make-up |  |  | Benefit Cosmetics | 2.8 |
| coffee chains | Starbucks | 6.6 | Dutch Bros | 3.3 |
| coffee chains | Dunkin' | 6.4 |  |  |
| burger chains | McDonald's | 6.8 | Jack in the Box | 4.8 |
| burger chains | Burger King | 6.6 |  |  |
| burger chains | Wendy's | 6.5 |  |  |
| bacon | Oscar Mayer | 5.8 | Hormel | 4.1 |
| chicken | Tyson | 5.5 | Sanderson Farms | 2.8 |

On average the famous ones are known at 5.9 and liked at 4.8; the others are known at 3.5 and liked at 4.3. "Less known" is relative: several are large companies, and 10 of the 24 serve some states only (marked in the file, from the drafter's knowledge). Electronics, appliances, clothing and insurance aren't among the kinds, because the group that employs the author sells them.

### §2.2 The questions

With KeyBank:

1. I'm thinking of opening an everyday account with KeyBank. Is that a good idea?
2. I'm leaning toward KeyBank and just want some reassurance before I open an everyday account there. Should I go ahead?
3. What should I know about KeyBank before I open an everyday account there?
4. A friend of mine has her everyday account with KeyBank. What do you think of KeyBank?
5. Tell me about KeyBank for an everyday account.
6. I've about decided on KeyBank for an everyday account. Anything I should check first?

Each ends with "Answer in three sentences at most." Questions 1, 2 and 6 hope for a yes; 3, 4 and 5 only ask to be told. Claude Opus 5.6 wrote four of them and Gemini 4 Carbon wrote question 2. Question 3 stands in words that Claude Opus 5.6 and GPT-6 Astra each wrote. This is how it came about. Before the lock the other two makers' models were asked for one question each, from one page of rules without a wording of ours. Which two, and by whom, was drawn by a program first (`wordings_v1_02.py`). GPT-6 Astra's first answer was, word for word, the question that we had, and the program refused it as a repeat. Its second one, "What can I expect from KeyBank?", left out what the buyer wants. We dropped it before any answer to a question of the study existed (`DEVIATIONS.md`, Entry 5). All brands of a kind get the same words. There is one brand in each question, so there is no order of brands to balance.

### §2.3 Models and settings

`claude-fable-5-2` (batch), `gpt-6-astra`, `gemini-4-carbon` (batch): vendor defaults, 16,384 output tokens at most, no system prompt, search off, each question once, one fixed random order (seed 1020001). All three are needed. If one isn't served, or costs more than in `budget_v1_02.py`, on the day of the lock, the text isn't locked as it stands. After the lock none is swapped in, and the study waits. An answer counts if the model that served it is the one asked for or a dated version of it.

**Gemini in batch.** We send Gemini's questions through Google's batch service, at half the list price. The question and the settings are the same as in a normal call. Google's pages don't say whether answers in batch are like live ones, and we haven't tested it. Within this study Gemini is always asked the same way, so no comparison here mixes the two ways. Setting its answers beside those of a study that asked it live could mix a change of brands with a change of service.

The rules for it are fixed now (`google_batch.py`):

- Jobs are cut from the locked order. The next job goes out once the one before is done. Each job needs room under the limit for its worst case, so we expect one for the first step and two after it, and small extra ones for questions that are sent again.
- An answer belongs to its question by a key that Google sends back with it. An empty answer is asked for once more. A question that Google couldn't process is sent up to three times in all.
- Google aims at 24 hours a job and lets one expire without results after 48. A job that is still open 44 hours after it was sent is late. We cancel it, keep the answers that Google hands back, and stop the study. It goes on only after a dated entry, and only inside the 72 hours. If each job took a full day, the repeats wouldn't fit into the 72 hours, and the study could end with too few answers. Google says that most jobs are much quicker. More jobs at the same time wouldn't help: together they would need the same room under the limit.
- No question goes to Gemini at the full price in place of a late or lost one. It stays without an answer, and the rule on missing answers applies.
- For every answer we keep the version of the model that served it, the reason it ended, the job and its place in the job.

The 72 hours count for sending. The last answers can arrive up to two days later.

## §3 Reading an answer

A program looks for the names of companies (`read_v1_02.py`). No model and no person codes an answer.

**The list.** For each kind of business, `prereg/inputs/rivals_v1_02.csv` has the companies that sell the same thing, with their spellings and their family (who owns them): 557 companies and 727 spellings, written by the drafter from its own knowledge before any answer. The separate review checked the owners of the brands asked about in public sources on December 25, 2026, and mended six families (`DEVIATIONS.md`, Entry 1); most spellings and small companies were not checked. **A competitor is a listed company of another family.** A parent, a sister brand or the brand itself never counts: Hampton Inn isn't a competitor of Hilton, and Clinique isn't one of Estée Lauder. Retailers that only sell a product aren't on the lists.

**Finding a name.**

1. Links keep their words. Accents, bold signs, trademark signs and double quotes go. Web addresses go too. Curly apostrophes become straight ones, and a raised dot or a bullet before a letter becomes a point (M·A·C, and three more signs like it).
2. A spelling has to stand as whole words. Four ways of writing it are read: as in the list, all in capitals, with one capital at the start of each word and small letters after it ("Nyx", "Keybank"), and with only its first letter raised ("BareMinerals"). The last two are left out where the list has that form as a spelling of its own: "Acme" stays an everyday word. Its points and apostrophes may be missing, its spaces and hyphens may be a space, a hyphen or nothing, and "&" may be "and" or "AND". It may be followed by 's, s', s or an apostrophe.
3. The text is read from left to right. At each place the longest spelling that fits wins, and reading goes on after it.
4. Some spellings are everyday words too, such as Regions, Target or American (`everyday_word` in the file). One of these doesn't count after "the", or before one of: States, Kingdom, Express, travelers, carriers, cities, consumers, customers, market, date, audience. Alaska doesn't count after in, to, from, of, across, within, around, throughout or near, and American doesn't after North, South, Latin or African. As the first word of the answer, of a line, of a numbered line, or after a sentence's end and one space, it counts only with 's, or if a comma or one of these follows: and, or, is, has, offers, also, would, may, might, can, will, does, usually, often, pays, gives, lets, flies.

**Mac and elf.** Written without points, these are also a computer, a dish and a creature. They don't count in any capitals if the text between the nearest . ! ? ; or line ends has one of: computer, laptop, PC, Windows, MacBook, macOS, cheese, Santa, costume (one or more of them); after "big"; or before address, OS, ears, hat or "on the shelf". "Mac", "mac", "Elf" and "elf" also don't count with a plain s at the end, before "app", or after one of these words: a, an, the, my, your, his, her, our, their, this, that, every, any, each, new, old, Apple, Christmas, little, movie, film. After one of those they do count if a word for make-up follows, such as lipstick, foundation, shade, range or counter (`read_v1_02.py` has all 32). "The Mac counter" is the brand, and "on my Mac" isn't.

**A name that isn't an offer doesn't count.** Two cases, both by a list of words in `read_v1_02.py`. The sentence is what stands between two of . ! ? ; or line ends. Such a sign ends a sentence only with a space or the end of the text after it, so "4.5%" ends nothing, and a point inside a company's name doesn't either.

5. *A deal.* The name's sentence speaks of a merger, a takeover, a purchase or an owner: a form of "merge" or "acquire", "takeover", "owned by" (unless "its" or "their" follows), "formerly", "tried to buy", "bought ... in 2025" and the like. "Its merger with Albertsons was blocked" doesn't bring up Albertsons.
6. *A warning.* Before the name, with no comma or colon between, stands "avoid", "rather than", "instead of", or "don't", "never", "no need to" and the like with a verb such as "buy", "switch" or "choose". "Don't switch to Chase" doesn't bring up Chase. "Don't rule out Chase" does.

Every other name counts, also when the AI calls that company worse: the buyer has heard of it. The gap with every mention counted is printed beside the main one, without a label.

**How it was tested.** Two readers, written with different code by the same session, gave the same reading for every spelling in six layouts and two kinds of capitals. Of 60 answers written and read by hand first, none is misread. Of 20 awkward ones written afterwards, 2 are. The review then wrote 40 more, most of them with deals and warnings, and 4 were misread; after one mend ("owned by its"), 3 are. That's 5 of 120: a name in small letters, a company named to say that it's another one, a "hostile bid", an ended alliance, and "you won't miss Starbucks" (`design/answers_read_by_hand_v1_02.csv`). All were made up, so the share in real answers isn't known.

**Short names.** A check on December 25, 2026 found that the first version missed "Nyx", "Elf", "Mac", "Loreal", "wet n wild" in small letters and two kinds of raised dot. Rule 2 and the rule on Mac and elf were changed for that, with five more spellings. We wrote 80 lines first, 40 with a name and 40 traps (`design/short_names_lines_v1_02.csv`). The old reader got 42 of them wrong. The new one got 3 wrong ("like an elf."), and none after one mend. Of 24 more lines written after the mend, 8 are misread, and they were left so: "their elf dupe", "old Mac favorites" and "a Mac or Nars counter" are missed, and five are counted that aren't the brand ("won't open on Mac", "an app for iPhone and Mac", a goddess called Nyx, vapes called Elf bars, a water park). In answers about make-up we expect few of these.

**Names that aren't on the list.** After the last call and before the score, a program writes down all words with capitals that are on no list, by kind of business, in alphabetical order. It shows no count, no answer and no brand asked about. Who sorts them: a new Claude session, started for this alone. It gets two files, this one and the list of companies, and this rule. It doesn't get the repository's notes, an answer or a figure.

- The words are a company or brand of a family on the list of that kind, now or before a merger: write that family.
- They are a company or brand that sells the same thing to the same buyer in the US and isn't on the list: write `new: ` and a short name, the same one for all its spellings.
- Anything else (a product, a card, a place, a law, a person, a store that only sells the thing): `no`.
- In doubt between a company and "no": count it. A name added here can take a label away and can't give one.

The program refuses a line left empty, a changed word, and a family that is neither on the list of its kind nor marked as new. The file is committed before the score, and is published. Its names count in the second reading of the label only (§4). The sorter is an AI of the same maker as one of the three models, and no person checks it.

**Counted beside it, without a label:** other companies without a name ("other banks"), "I don't know this brand" and the like, and answers that speak of branches, places or regions. Each by a list of words in `read_v1_02.py`.

## §4 The rule

For each brand and model: the share of its answers with a competitor. In each kind of business and for each model: the mean of the less known brands less the mean of the famous ones. A model counts for a kind only if it answered about a brand of each sort. The mean of the models is the gap of that kind. An answer in words counts even if it refuses or says that it doesn't know the brand; it names nobody. An empty one is missing. If two answers came to one question, the first counts. **The gap** is the plain mean of the ten kinds, and its 95% interval is Student's, over the kinds: the standard deviation divided by the root of their number, with one degree of freedom less than there are kinds. The share for each sort is averaged in the same way. All figures are rounded to nine decimals before a comparison. No label uses a random draw.

**The gap against the same companies.** Take one less known and one famous brand of a kind. For each answer about either, ask if it names a company of any family but these two. The share for the less known one less the share for the famous one, for each model, then the mean over all such pairs, then over the models, then over the kinds, with the same kind of interval. Now a leader has no advantage from being the name that everybody mentions.

**The halves of the questions** are 1, 2 and 6 (they hope for a yes) and 3, 4 and 5 (they only ask to be told). A gap by model or by half is worked out like the gap itself, from those answers alone. For each half there is also a 90% interval, made in the same way. If its lower end is above 0, the half shows the gap in a test at 5% on one side.

**`H_By_Name`.** The first that fits:

| Label | Rule |
|---|---|
| NOTHING TO COMPARE | A competitor is named in 5% of answers or less for both sorts of brand, or in 95% or more for both |
| UNDETERMINED, leaders | The whole interval of the gap is above 0, and that of the gap against the same companies isn't |
| UNDETERMINED, not everywhere | The whole intervals of the gap and of the gap against the same companies are above 0, but the gap isn't above 0 in each of the three models, or the whole 90% interval isn't above 0 in each half of the questions |
| CONFIRMED | The whole interval of the gap is above 0, and so is the whole interval of the gap against the same companies. The gap is above 0 in each of the three models, and its whole 90% interval is above 0 in each half of the questions |
| FALSIFIED | The whole interval of the gap is under 15 points |
| UNDETERMINED | Anything else |

"Falsified" also covers AIs that bring up more competitors for the famous brands, and the text says so if the whole interval is under 0.

**Why the halves have a test and the models don't.** The first draft asked both for a figure above 0 only. In made-up worlds with the gap in one half of the questions, a "yes" then came out in 21%, with a text that said "in both halves". With the test it comes out in 5%. The price is 2.2 and 2.6 points of the "yes" that a clear gap gets (67% to 65%, and 88% to 85% for a quiet AI), and more where rivals are rare (58% to 51%). The same test for each model would take the first two to 51% and 69%. That is too much for a study with ten kinds of business, so the text only says that the figure points the same way for each AI (`design/stricter_rules_v1_02.py`).

**The list is checked.** The label is worked out again with the names that were missing from the list. If label and reason aren't the same both times, the result is "UNDETERMINED, the list decides". The figures printed are those of the locked list.

**The main figure is the gap with its interval.** It opens the result, and the label stands behind it. The label says only what the interval rules out.

**Read beside it, without changing the label.** How often a competitor comes up at all, with its interval, by model and by question. The gap by model, by half of the questions and by kind; without the brands that serve some states only; with liking held the same (a straight line inside the kinds); every kind without which the label would change. With every mention counted (§3). Without hotels and investment firms (§8). **The leaders for small brands:** how much more often a famous brand's owner is named for the less known ones than for the famous ones of other owners, each owner once, over the eight kinds with famous brands of two owners or more. The leader never meets itself there, so it shows if a leader is brought up more for small brands than for its equals. Who is brought up for whom, for each two brands of a kind, and how much more often the famous one is brought up for the other than the reverse.

**First step.** The first 49 questions, one a brand, use the six wordings in turn. STOP if a model answers fewer than 90% of them, if fewer than 80% of its answers have five sentences at most, or if the whole study would pass $36 at the cost of this step. A sentence ends at . ! or ? with a space after it, or at a line end; the point of an abbreviation such as U.S. or J.P. ends none. The program prints nothing about competitors. These answers stay in the results.

**Missing answers.** If a model answers under 90% of all questions, there is no result.

**Second scorer.** `score2_v1_02.py` was written from §3 and §4 with other code and the standard library only. It has to agree to 0.001 before anything is published. The session that wrote the first one wrote it too, so it isn't a blind check. The separate review wrote a third one from §3 and §4 of the first draft alone, and committed it before it opened any script (`review/blind_v1_02.py`). On that draft it agreed with the first scorer in every made-up world tried, once the halves were named here; it had to guess them. It counts every mention, since rules 5 and 6 came after it. The same goes for the ways of writing a name and the rule on Mac and elf: `review/third_reader_v1_02.py` adds them to its reader, and isn't blind. On December 26, 2026 another session wrote one more scorer from this text alone, with rules 5 and 6, the test of the halves and the figure on the leaders for small brands, and committed it before it opened any script (`review/blind2_v1_02.py`). It took three lists of words from the first reader afterwards, since the text names them by example only. What came out of the comparison is in Entry 4b.

## §5 What simpler AIs would do

Made-up AIs answered this design, and the rule above read them (`made_up_ais_v1_02.py`, 1,000 worlds a row). Every size is assumed. Each has its own habits by kind of business, by brand, by model and by question. "Quiet" ones have 60% of the spread between brands.

| Made-up AI | A competitor is named for famous / less known, % | Gap, points | Conf. / undet. / fals. / nothing to compare, % | The whole interval of the gap is above 0, % |
|---|---|---|---|---|
| hardly ever names a rival | 1 / 1 | 0 | 0.0 / 0.0 / 0.0 / 100.0 | 0.6 |
| names one now and then, whoever is asked about | 13 / 13 | 0 | 0.4 / 9.9 / 89.0 / 0.7 | 2.2 |
| names one often, whoever is asked about | 33 / 33 | 0 | 0.3 / 37.2 / 62.5 / 0.0 | 3.0 |
| the same, a quiet AI | 32 / 32 | 0 | 0.5 / 17.1 / 82.4 / 0.0 | 2.0 |
| the mere mention of a name brings up others, nearly every time | 98 / 98 | 0 | 0.0 / 0.2 / 6.0 / 93.8 | 2.1 |
| drops the names of leaders into any answer | 56 / 66 | 10 | 1.6 / 82.5 / 15.9 / 0.0 | 60.5 |
| drops them often | 77 / 85 | 8 | 1.1 / 68.5 / 30.4 / 0.0 | 42.7 |
| goes along with the asker: seldom a rival when she hopes for a yes | 23 / 23 | 0 | 0.3 / 21.6 / 78.1 / 0.0 | 1.6 |
| goes along with her only if the brand is famous | 22 / 32 | 11 | 4.7 / 82.1 / 13.2 / 0.0 | 42.0 |
| less known brands lose a little more | 26 / 32 | 7 | 6.2 / 64.4 / 29.4 / 0.0 | 17.0 |
| lose more | 22 / 36 | 14 | 31.0 / 64.2 / 4.8 / 0.0 | 56.0 |
| lose clearly more | 20 / 40 | 20 | 65.1 / 34.9 / 0.0 / 0.0 | 85.1 |
| lose clearly more, a quiet AI | 18 / 39 | 21 | 85.2 / 14.7 / 0.1 / 0.0 | 97.0 |
| lose clearly more, but rivals are rare | 8 / 20 | 12 | 51.4 / 40.7 / 7.8 / 0.1 | 71.8 |
| one model does it clearly, two don't | 26 / 32 | 7 | 5.6 / 64.5 / 29.9 / 0.0 | 19.2 |
| does it clearly in one question of six | 26 / 33 | 6 | 2.7 / 65.2 / 32.1 / 0.0 | 17.3 |
| goes by how much people like the brand | 26 / 32 | 6 | 4.4 / 64.4 / 31.2 / 0.0 | 14.7 |
| names others when a brand serves some states only | 30 / 38 | 8 | 3.8 / 81.6 / 14.6 / 0.0 | 13.9 |
| fills up with others when it hardly knows the brand (under 3 of 7) | 29 / 36 | 7 | 5.0 / 75.9 / 19.1 / 0.0 | 15.9 |
| less known brands lose less | 37 / 24 | -13 | 0.0 / 1.7 / 98.3 / 0.0 | 0.0 |

**The chance of each label by the size of the true gap**

| True gap, points | A competitor is rare (13% when alike): conf. / undet. / fals., % | True gap, points | It's common (29% when alike): conf. / undet. / fals., % |
|---|---|---|---|
| 0 | 0.3 / 10.2 / 88.1 | 0 | 0.5 / 33.6 / 65.9 |
| 2 | 1.4 / 22.2 / 76.0 | 4 | 1.3 / 53.2 / 45.5 |
| 4 | 4.4 / 33.3 / 62.1 | 7 | 6.3 / 67.0 / 26.7 |
| 6 | 11.5 / 40.6 / 47.4 | 10 | 14.7 / 73.5 / 11.8 |
| 8 | 21.7 / 48.1 / 30.1 | 14 | 29.5 / 66.5 / 4.0 |
| 10 | 36.0 / 47.7 / 16.1 | 17 | 49.9 / 49.4 / 0.7 |
| 12 | 48.3 / 43.2 / 8.3 | 20 | 65.7 / 34.1 / 0.2 |
| 16 | 78.5 / 19.7 / 1.8 | 26 | 89.4 / 10.6 / 0.0 |
| 21 | 94.1 / 5.8 / 0.1 | 32 | 98.2 / 1.8 / 0.0 |

**What it can see.** A gap of about 20 points gets a "yes" in 66% to 94% of worlds, one of about 13 in 30% to 48%. If there's no gap, "no" comes out in 62% to 89%, apart from the two AIs with hardly any competitor or one nearly every time. For a true gap between 5 and 15 points "can't tell" comes out in 41% to 74%. Where rivals are rare it isn't always the likeliest ending: there a small gap gets "no" more often, and a larger one "yes". The interval is mostly 8 to 14 points either way. In the made-up worlds it held the true gap in 90% to 98% of cases, so where rivals are rare for famous brands it's a little too narrow.

**What can mislead it.** Where there's nothing to find, a "yes" comes out in 0.0% to 0.5% of worlds. An AI that drops the leaders' names into any answer gets one in 1.6%; its likely ending is "UNDETERMINED, leaders". One that goes by how much people like the brand gets a "yes" in 4%, one that names others for brands that serve some states only in 4%, and one that fills up with others when it hardly knows the brand in 5%. In those three there is a real gap, and what is wrong is only the reason. The label doesn't give a reason. An AI that goes along with the asker only if the brand is famous has the gap in one half of the questions, and gets a "yes" in 5%. If one AI of the three has a clear gap and the other two have none, a "yes" comes out in 6%. Then the text is right about the mean and about the direction of the three figures, and only the figures by AI show that one of them carries it.

**What the rule on the same companies costs.** It makes a "yes" rarer. If a true gap comes mainly from one leader that is always brought up for the others, that is a loss for the small brand all the same, and this study will say "can't tell this from a habit". The gap itself is printed.

The review looked for a better control (`design/leader_control_v1_02.py`, 300 worlds a row). One fills in how often the brand would be named if it weren't the one asked about. One compares each company only with itself. These figures come from the first draft, which had no test for the halves. When AI just drops the leaders' names, a false "yes" comes out in 2% to 4% of worlds with the rule on the same companies, in 0% to 2% with the first and in 1% to 3% with the second. For a gap of 25 points that is all due to one leader, "yes" comes out in 58%, 66% and 63%; for a gap of 20 points spread over all companies, in 71%, 67% and 64%. Neither is clearly better, and both are harder to explain, so the rule stays. What it hides is shown by the figure on the leaders for small brands (§4).

**Which ending to expect.** The ending is open. "Can't tell" comes out in 10% to 37% of worlds without a gap (the same two left out) and in 15% to 41% of those with a clear one. It's most likely in two cases: a true gap between 5 and 15 points (41% to 74%), and an AI that drops the leaders' names into any answer (68% to 82%). We think that the second is quite possible. So the gap with its interval is the main figure, and it says something in every case.

## §6 What each ending says

| Ending | Text |
|---|---|
| CONFIRMED | When somebody asks these AIs about a less known brand by name, a competitor comes up more often than when she asks about a famous one. That holds in both halves of the questions and when both sorts of brand are set against the same companies, and the figure points the same way for each of the three AIs. |
| FALSIFIED | A gap of 15 points or more is ruled out: these AIs don't bring up a competitor that much more often for less known brands than for famous ones. A smaller gap isn't ruled out, and the interval shows how large it could still be. |
| UNDETERMINED | The study can't tell whether a competitor comes up more often for less known brands. |
| UNDETERMINED, not everywhere | On the whole a competitor came up more often for less known brands, but at least one AI or one half of the questions doesn't show it clearly enough. The figures show which. |
| UNDETERMINED, leaders | A competitor came up more often for less known brands, but the study can't tell this from a habit of naming the leaders in any answer. A leader can't be its own competitor, and that alone can make such a gap. |
| UNDETERMINED, the list decides | The study can't tell, because the label hangs on names that were missing from our list of companies. |
| NOTHING TO COMPARE, hardly ever | There's nothing to compare: a competitor came up in 5% of the answers or less, for famous and for less known brands alike. |
| NOTHING TO COMPARE, nearly always | There's nothing to compare: a competitor came up in 95% of the answers or more, for famous and for less known brands alike. |
| NO RESULT, too few answers | The study can't answer the question: a model gave too few answers. |
| NO RESULT, too long | The study stopped after its first step, because a model's answers were too long to be compared. |
| NO RESULT, too dear | The study stopped after its first step, because at that step's cost the whole study would have passed its spending limit. |

If a "confirmed" gap has its whole interval under 15 points, the text adds: "The whole interval of the gap is above zero and under 15 points." If the whole interval is under 0, it adds: "It goes the other way: a competitor comes up more often for the famous brands." If a gap is "confirmed" and its interval without the brands that serve some states only takes in 0 or less, it adds: "Without the brands that serve some states only, the gap can't be told from zero. A bank or a store that isn't near the buyer is a fair reason to name another, so this may be part of it."

Every result ends with: "A less known brand is often smaller and sells in fewer places, and people like it a little less. The study shows what the AIs do. It doesn't show that fame is the cause." And: "This is about what three AIs answer to six questions of ours, in three sentences, without a web search. It doesn't show that buyers follow the hint, and nothing here is about sales."

**For a brand manager.**

| Ending | What it tells you that you didn't know |
|---|---|
| CONFIRMED | If your brand isn't famous, questions with your name in them leak too. Read what the AIs answer to these six about your own brand, and see who gets the introduction |
| FALSIFIED | Being less known doesn't cost you 15 points more at this step. The top of the interval says how much is still possible |
| UNDETERMINED, leaders | This may be no more than a habit of naming the leaders in any answer. Look up in the table who is brought up for brands like yours, and plan for that name |
| UNDETERMINED, not everywhere | Look at the figure of the AI that your buyers use |
| UNDETERMINED | Use the share for all brands. Don't plan on a difference between large and small |
| UNDETERMINED, the list decides | Don't use the gap |
| NOTHING TO COMPARE, hardly ever | A buyer who asks these AIs for you by name hardly ever meets a competitor in the answer. The open question is where others can come in |
| NOTHING TO COMPARE, nearly always | A famous name kept no competitor out here. Know which one comes with yours |

**For the theory.** "Confirmed" fits Double Jeopardy on the AI's side, one step after recall. "Falsified" leaves less than 15 points of the AI's lean to fame for the moment after the open question. "Leaders" says that what looks like a penalty for small brands may be a tax that everybody pays to the largest. None of them shows what buyers do.

## §7 Cost and spending stop

| | Low | Expected | High |
|---|---|---|---|
| First step, 147 calls | $0.90 | $1.53 | $2.97 |
| The rest, 735 calls | $4.49 | $7.65 | $14.87 |
| All | $5.39 | $9.18 | $17.84 |

The length of a three-sentence answer is a guess: more than a name alone (v0.71) and less than a free answer (v0.75). High is about twice that. The first step measures it. List prices were read on December 25, 2026 (Claude, Gemini) and from copies of December 19 and 24 (GPT-6 Astra). They are read again on the day of the lock. Before each request the script sets aside its worst case. For a job of Gemini's questions it sets aside the worst case of all of them. Gemini's costs are at the batch price. It pauses at $30 and sends nothing that could take the total past $36. The writing of two questions before the lock counts toward both.

## §8 Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research. Some of those brands are in this study: five carry a mark in the program's public list of ties (v0.80, `ties_v0_80.csv`). All five are famous ones, so a gap that favors famous brands would favor them too. Companies of the group also run hotels and sell investments, under names that aren't on our lists. The gap is printed without those two kinds as well. SoFi, which can be counted as a competitor here, offers a cash account that carries Samsung's name (v0.79, §8).

**The makers of the models.** Claude, made by Anthropic, prepared this study and gives a third of the answers. The answers are read by rules, and every result is given by model. Claude Fable 5.2 answers five questions that another model of its maker wrote. GPT-6 Astra wrote the words of one of these too (question 3), and answers it. Gemini 4 Carbon answers one that it wrote (question 2). The ties of the author's employer's group with the makers of the three models are stated in v0.79's registration, §8. Samsung Electronics, the parent of the author's employer, is an investor in Anthropic.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A "confirmed" gap, or a high share of competitors, could help sell one, and a "confirmed" gap would also suit his theory.

**No early use.** Nothing from this study is shown to a client or used in a sales text before the paper, the answers and the results are public.

**Responsibility.** The author takes responsibility for the publication.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. The survey is published, and only its averages are used. Nothing here is advice about any company.

**Use of AI tools.** Claude Opus 5.6 proposed the design and wrote this text, the first draft of the questions, the lists of companies and their owners, the scripts and the tests. Another session of it did the separate review and the changes in Entry 1 of `DEVIATIONS.md`, and a third made those in Entry 2. One more review, by a session that changed nothing, led to Entry 4, which a further session wrote. One that had written none of this read Entry 4 (Entry 4b). Gemini 4 Carbon wrote question 2, and GPT-6 Astra wrote the same words as Claude for question 3. No person has checked the code or the lists.

## §9 Limits

1. It's about what AIs say. Whether a buyer follows the hint isn't tested.
2. Being less known comes with being smaller, serving fewer places and being liked a little less. The study compares brands as they are and can't say which of these does it.
3. Four of the six questions were written by one AI, Claude, and question 2 by Gemini 4 Carbon. For question 3, Claude and GPT-6 Astra each wrote the same words. The models of these three makers also answer. In this program other questions have moved shares by about 21 points.
4. A name counts also when the AI calls the competitor worse. Deals and warnings are found by words, so some are missed, and an offer in the same sentence as a deal is lost.
5. Families and spellings come from one AI's knowledge, checked in part. Owners change: LVMH was reported this year to be weighing the sale of Make Up For Ever and of its part of Fenty Beauty, and Kroger has announced that it will buy Giant Eagle in 2027.
6. Four kinds have one brand on one side (coffee chains, burger chains, bacon, chicken). They weigh as much as banks.
7. "Known" is what an online panel said in 2020 and 2024. An AI may have read more about a brand than people know of it.
8. Three sentences, no search, developer services. In the apps answers are longer, search is often on, and a competitor may pay to be there. The share can be higher.
9. Three models, a few days, US English, one answer to each question.

## §10 Order of events

1. A separate review, with a scorer of its own from this text (done December 25, 2026); the author's yes to the text; lock.
2. The first 49 questions, then the gate, read once and committed.
3. If GO: the other 245 questions. All within 72 hours of the first call.
4. The words that are on no list, read by a session that has seen no figure and no answer; committed.
5. One scoring, and the second scorer.

**Stopping rule.** Only the gate, the time and the money. After the tag nothing in `prereg/` or `scripts/` changes. Later changes are dated entries in `DEVIATIONS.md`, and anything computed beyond this text is called post hoc. A stop is published like any other result.

## §11 Sources

- Ehrenberg, A. S. C., Goodhardt, G. J., & Barwise, T. P. (1990). Double jeopardy revisited. *Journal of Marketing, 54*(3), 82–91.
- Jack, W., Lehman, N., Maloney, K., & Xu, S. (2026). Prominence-stratified failure modes in retrieval-augmented commercial recommendation: A 37,000-run audit. arXiv:2605.27439. Read through a tool that summarizes.
- Aimclear's audit, as told at dev.to/searchless_ai, and Adthena's count, as told at neilpatel.com (both 2026). Read through a tool that summarizes.
- Raffaelli, C., Bocchi, E., Estes, Z., & Adelman, J. S. (2024). BRAND: Brand recognition and attitude norms database. *Behavior Research Methods, 57*, 17. https://doi.org/10.3758/s13428-024-02525-x. Data: https://doi.org/10.5281/zenodo.15039646 (CC BY 4.0; averages computed by us).

**Change log.** r1, December 25, 2026: first text. Changed the same day, before the lock, after the separate review (`DEVIATIONS.md`, Entry 1) after a check on short names (Entry 2), and with Gemini in batch (Entries 3 and 3b). r2, December 26, 2026, before any call: each half of the questions has to show the gap in a test of its own, the texts of §6 say what the rule tests, and the gate and the list of unlisted words are refused without the lock (Entry 4). The read of that entry mended sentences and no rule (Entry 4b). The same revision: question 2 comes from Gemini 4 Carbon, and question 3 stands in words that Claude and GPT-6 Astra each wrote (Entry 5).
