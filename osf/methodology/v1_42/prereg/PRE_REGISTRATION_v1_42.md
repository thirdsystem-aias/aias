# AIAS™ Presence Measurement Protocol: Pre-Registration v1.42 (reading check): does a person find the brands that the program finds?

**Revision r1, locked on 2026-12-23 (UTC).** It is locked once the tag `v1.42-prereg-r1` is on origin. No person has read the sample. No model is called at any point.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | When a person reads an AI answer and marks the brands it names, does the program's coding agree? |
| Material | 111 archived answers from four scored studies, 9 of them shown twice: 120 screens |
| Reader | The author, who wrote the hypotheses. He doesn't see the program's codes |
| Cost | Nothing. About 60 to 75 minutes of reading, then 10 to 20 for the second look |
| Lock | Tag `v1.42-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v1_42`, before the first answer is read |

## §1 Why

Every score in the program counts the answers that name a brand, and a fixed program does the counting. Sessions of one AI model wrote that program and checked it. The matching check of December 22 (v1.36) applied a list of known spellings to 1,080 answers and found that 2.2% of mentions had been missed, 7.5% in cosmetics. It could only find forms that somebody had listed. A person who reads the text can find the others, and can also find brands that the program counted by mistake.

**What this can't show.** The reader is the author. He knows the hypotheses and has seen results of all four studies. Hiding the codes doesn't hide what he hopes for. This is a check by one informed person, and it says nothing about how far two people would agree. The words "validated", "independent" and "gold standard" aren't used for it. A second reader who doesn't know the program would need a registration of their own, and could use the same page.

## §2 The sample

**Frame.** Answers to open questions with web search off, already scored and public:

| Study | Answers in the frame | Read | What they look like |
|---|---|---|---|
| Fifth wave of the four consumer categories (v0.45) | 216 | 23 | Paragraphs and lists with descriptions |
| Eight service categories (v0.44) | 432 | 18 | The same |
| Sold out (v0.69) | 1,380 | 52 | One name, now and then a hedged paragraph |
| The bench (v0.70), the two list questions | 360 | 18 | Fifty numbered names |

Headphones are out, because the category holds a brand of the employer's group. So are the answers with web search on, the recognition questions and v0.70's sorting task. An answer that contained the name of the employer's group would also leave the frame; there is none. Nothing comes from the tone ratings or from v0.67.

**Strata.** The fifth wave is drawn by category and model, with a stated minimum: at least five answers in every category and eight in makeup, where most of the known misses are. The other three studies are drawn by model and difficulty. An answer is hard if it has at least one of these, found by rules in `scripts/build_v1_42.py`:

- *accent or spelling*: a listed name appears only in another spelling, such as a curly apostrophe or a missing accent;
- *short name*: the fifth-wave check found a short form that the program had missed;
- *shared name*: a listed name that is also a word, a place or another firm, such as Mercury or Progressive;
- *sub-brand*: a sister brand or product line whose owner is on the list, such as Holiday Inn for IHG;
- *hedged answer*: more than six words where one name was asked for.

For the lists of 50, a sister brand doesn't make an answer hard, since most lists have one. "Long list" is a type for the tables.

**No refusals.** The plan was to include refusals. In these four studies no answer fails to name a brand, so there is none to draw. Hedged answers are the nearest thing, and four are in the sample. A program that invents a brand where there is none would not be caught here.

**Draw.** Seed 142001. Within a stratum, answers are sorted by category, hard ones first, and taken at even steps from a random start, so each has the same chance. Hard cases are drawn more often than their share. Gemini's answers in the first two studies are drawn less often, because they run to about 750 words. Weights put this right (§4). `prereg/strata_v1_42.csv` has the counts of every stratum, and `prereg/sample_v1_42.csv` has every answer with the sha256 of the text shown.

**A first draw was replaced.** A draft of the same day used seed 299001 and drew the fifth wave by model and difficulty, without a rule for categories. Three of its 21 fifth-wave answers were about makeup, too few to say anything about the category where the program misses most. Nobody had read an answer of it as a coder. The rule for categories was then written, a new seed was declared, and the whole sample was drawn again, once. Two of the one-name answers made room for the two more in the fifth wave. The AI session that built both draws had looked at one-name answers of an earlier trial beside their codes. It saw no reader's marks, since none exist.

**Repeats.** Nine answers from the first two rounds come back in the last one, to see how steady the reader is. No two of them follow each other. Four of the nine are one-name answers, where a mark hardly ever changes, so this is a coarse test.

## §3 The reading

The reader opens one page. There are two copies with the same answers in the same order: a file that works without internet, and a page opened from a private link, for a phone. It shows the question, the answer without web addresses, and the category's list of 16 to 24 brands in alphabetical order. It doesn't show the study, the model, the type of case or any code. Where the list needs a word of explanation ("CVS" stands for its pharmacies), that stands under the question. A second tap on the same button within a third of a second is ignored, because it would undo the first. A tap marks a brand. Three more buttons say "brands that aren't listed", "no brand at all" and "not sure".

**The rules** follow the program's published definition of naming a brand:

1. A brand counts wherever the answer names it, even in passing or in a warning.
2. Another spelling or a short name counts when it clearly means that brand.
3. The brand's name inside a longer name counts: "Hilton Garden Inn" names Hilton.
4. A product or sister brand alone doesn't count: "Civic" doesn't name Honda.
5. A word in its ordinary sense doesn't count.
6. Where one name was asked for, only the first brand offered is marked, apart from the one the buyer can't have.
7. When in doubt, he marks his best guess and "not sure".

Rule 2 is wider than the program's own rule, on purpose: a name that a person understands and the program doesn't is a miss. Rules 1 and 3 mean that a parent company or a longer name counts, as it does for the program.

He doesn't use the browser's search and asks nobody about an answer. He opens neither the key nor `prereg/sample_v1_42.csv`, which names the model and the type of every case. He may stop and go on later. The page records the seconds spent on each answer. His marks come back as a file or as pasted text. The last line holds the number of answers and a checksum, and the scorer refuses a text that was cut or changed, that holds two sets of marks, or that has marks the page can't make.

## §4 Measures

**The codes compared.** The codes behind the figures that the manuscripts print. For the fifth wave there are three sets, and the manuscripts don't use the same one:

| Codes of the fifth wave | Used for |
|---|---|
| First registered | A table with no result |
| Apostrophes corrected | M2 |
| Apostrophes corrected and the clear misses of v1.36 added | The whole sample, M1, M3 and M4 |

So the result for the whole sample is about a program whose known misses were put right from a list after it had run. It isn't about the program as it ran.

**Unit.** One listed brand in one answer: marked or not, by each side. For one-name answers the units are the listed brands, "a brand outside the list" and "no brand". Elsewhere, marks for brands outside the list are counted and enter no measure.

1. **Left out**: of the mentions the reader marked, the share the program doesn't have.
2. **Added**: of the mentions the program has, the share the reader didn't mark.
3. **Cohen's kappa** over all units.
4. Answers with exactly the same marks, with an exact binomial interval.

The first three weigh each answer by the number it stands for in its stratum. **Intervals** are 95%, from 10,000 draws of whole answers within the strata (seed 142010; the fifth wave's categories are joined by model, because three strata hold one answer). With few errors such an interval is too narrow. So its bad end is never better than the exact binomial bound on the share of answers with an error, times the errors in such an answer (one at least), over the mentions in an average answer.

**Printed by** study, model, type of case and category, with intervals from 10 answers on. These tables carry no result.

## §5 The bars

| Result | Rule |
|---|---|
| **MET** | Kappa's interval stays at 0.90 or above, and both shares are at most 5% with intervals that end by 10% |
| **NOT MET** | Kappa's interval ends below 0.80, or the interval of either share starts above 5% |
| **BETWEEN** | Anything else |
| **UNSTEADY** | On the repeats, more than 10% of the reader's own marks change. No result is claimed about the program |
| **INCOMPLETE** | Fewer than 90% of the 111 answers read, fewer than 80% in a study, or fewer than 7 repeats |

The 5% is the bar of v1.36. Kappa above 0.80 is often read as strong agreement. The line of 0.90 is stricter, because finding a name in a text is an easy task for a person. All of these are conventions.

The first reading decides, over all four studies. The scorer takes one set of marks: once a result exists, it refuses any other. The same rule is then applied to the part each manuscript rests on, and that is the result its text reports:

| Manuscript | Studies |
|---|---|
| M1 | v0.45 and v0.44 |
| M2 and M3 | v0.45 |
| M4 | v0.45, v0.44 and v0.69 |

No correction is made for the several readings of one sample.

**M2 starts with a handicap that is known today.** In its 23 answers, the codes that M2 prints lack seven mentions that v1.36 had already found (2.8% of the mentions, weighted). A reader without a single slip would therefore get BETWEEN for M2. If M2 moves to the corrected codes before it is submitted, a dated entry in `DEVIATIONS.md` says so and its result is given on both.

**What the bars mean here.** Made-up worlds, 400 each (`prereg/power_v1_42.csv`). The program adds about 1% and the reader slips on 1%, unless the row says otherwise.

| The program misses | The reader slips on | Whole sample: MET | BETWEEN | NOT MET | M2 and M3 part: MET | BETWEEN | NOT MET |
|---|---|---|---|---|---|---|---|
| 1% | 1% | 100% | 0% | 0% | 100% | 0% | 0% |
| 2% | 1% | 100% | 0% | 0% | 94% | 6% | 0% |
| 2% | 3% | 92% | 8% | 0% | 74% | 26% | 1% |
| 3.5% | 1% | 91% | 9% | 0% | 66% | 34% | 0% |
| 5% | 1% | 52% | 46% | 2% | 33% | 63% | 4% |
| 8% | 1% | 2% | 45% | 53% | 9% | 69% | 22% |
| 12% | 1% | 0% | 7% | 93% | 4% | 46% | 50% |
| 20% | 1% | 0% | 0% | 100% | 0% | 4% | 96% |
| 2% | 8% | 0% | 13% | 87% | 4% | 49% | 46% |

So the whole sample can tell a program that misses 1% or 2% from one that misses 12%. At 5% to 8% it often can't. The part for M2 and M3 is weak: 23 answers can miss a real problem. And a careless reader fails the program. A reader who slips on 8% gives NOT MET most of the time even when the program is good. That is why §6 exists.

**What each result allows a reader of the papers to say.**

| Result | May conclude | May not conclude |
|---|---|---|
| **MET** | One informed person, reading by the program's rules, found nearly the same brands in these answers. An error rate above 10% is unlikely here | That the coding is validated, or that two people would agree. That the program was right before its known misses were corrected. Anything about other models, languages or answers with search on |
| **BETWEEN** | The sample is too small, or the marks too noisy, to tell. The intervals say how large the error could be | That the program passed, or nearly passed |
| **NOT MET** | The author's marks and the codes differ by more than the bar allows | That the program is at fault. The author's own slips give the same result, and only the second look separates the two |
| **UNSTEADY** | The reading was too careless to use | Anything about the program, good or bad |
| **INCOMPLETE** | The check was started and not finished | Anything else |

## §6 Program error or reader's slip

After the first result is printed and saved, every disagreement comes back as one question: does this answer name this brand? For a one-name answer the question is which brand it offers first, with the reader's answer and the program's in alphabetical order. The reader reads the text again and answers, or says that the rules don't settle it.

**Cases of agreement are mixed in.** Twelve questions are about brands on which both sides had agreed, half of them marked by both and half by neither. If a one-name answer is in dispute, up to four others are asked about too. So a question doesn't give away that there was a disagreement, and the page says neither who marked what nor which kind a question is. Answers that go against both sides are counted and reported. They change no figure.

- **Program error**: his second answer goes against the program.
- **Reader's slip**: his second answer agrees with the program.
- **The rules don't settle it**: he says so.

The labels follow from the answers by rule, and nobody assigns them. The scorer also prints whether the list's name stands in the text letter by letter, so that others can judge. The figures with the slips put right are printed beside the first result and never replace it.

**This step can only help the program.** It takes disagreements away and can't add any, whatever he answers. He may also remember what he marked. That is why the first reading decides, and why the text for the papers says in which direction the step works. Errors that both sides made stay hidden, apart from what the twelve questions happen to show.

**No recount.** A program error found here changes no published figure and no verdict. If the errors share a cause, a corrected recount gets its own registration.

## §7 What the manuscripts must say

The scorer writes the paragraph for each manuscript from fixed text (`prereg/manuscript_text_every_outcome_v1_42.md`). It goes into the methods section whatever the result, before submission or at the first revision. The author has no discretion over it. Every version says that the author read the sample, that he knew the hypotheses, and that no independent reader has coded it. If the check is never started, the manuscripts keep saying that no person coded a sample. If it is started and stays INCOMPLETE, they say that too, with the number of answers read, so that a reading can't be dropped in silence.

For M3, the check doesn't cover the buying situations or the model's judgment of recognition. For M4, it doesn't cover the list of short names on its own 2,268 answers.

## §8 Limits

- One reader, who is the author, has an interest in the result and may remember some of it.
- The page can't stop him from reading fast. If he misses one brand in twenty, even a perfect program gets MET only about half of the time.
- The brand lists guide his eye. A person given only the text might mark less, or differently.
- The frame is four studies of late 2026 in English. The older models, the other languages and the answers with search on aren't covered.
- The rules are the program's own. Whether they're the right ones is another question.
- The sample leans on short answers: 52 of 111 are one name. That is why the results are given by study.

## §9 Steps

1. Review of this text by a session that didn't write it. Changes are logged in `DEVIATIONS.md` before the lock.
2. Manifest, commit, tag, push, deposit and anchor file.
3. The reading. The marks are committed as they arrive.
4. `scripts/score_v1_42.py`, once. Its output is committed before the second look starts.
5. The second look, then the scorer again with `--second`.
6. Any change after the lock goes into `DEVIATIONS.md` with its date and effect.

**The key.** The file with the program's codes stays out of the kit until the reading is over. Its sha256 is in `prereg/KEY_SHA256.txt`, and the scorer refuses any other key. This proves that the codes weren't changed afterwards. It doesn't prove that the reader hadn't seen them: the codes of all four studies are public, and anyone with the repository can rebuild the key from this kit. That he doesn't look rests on his word.

## §10 Declarations

**What this study adds.** It selects no brand and measures none. It reads archived answers of v0.44, v0.45, v0.69 and v0.70, drawn by rule, against the brand lists of those studies. The first part of the statement below is the conflict-of-interest paragraph in §8 of the v0.70 pre-registration, word for word, with the later search that a note under it reports. So "this study" in it means v0.70. The brands are the same: those of v0.20 to v0.23 and v0.44. The parts on lists and judgments of brands describe v0.70. The reader is the employee, and he judges answers about brands with these ties.

> **Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study asks for lists of brands and judges the brands of the registries of v0.20 to v0.23 and of v0.44 (eight industries, fixed in that phase); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. The audiophile-headphones registry (v0.19) is not used, because the Samsung group sells headphones and one of its brands is in that registry. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. For the v0.44 registries, the source phase's screen (v0.44 DEVIATIONS Entry 0) found no registry brand owned by a Samsung-group company; it checked the owners named by the registry sources against a list of Samsung-group companies and brands and did not open an ownership filing for each brand. Items of record: in the pharmacy registry, Samsung Bioepis, a Samsung affiliate, supplies private-label biosimilars to subsidiaries of the companies behind two registry units, Cordavis (CVS Caremark, CVS Health; unit CVS Pharmacy) and Quallent (Express Scripts; unit Express Scripts). Following the handling of the supply relationships disclosed in v0.22, this relationship is characterized as non-competitive with no brand-level overlap, and no operational restriction on registry composition was imposed. Two other pharmacy units belong to retailers (Walmart, Costco) that also sell Samsung products. Samsung affiliates operate in three of the eight industries outside the US market (insurance: Samsung Fire & Marine and Samsung Life; hotels: Hotel Shilla; fashion: Samsung C&T); none of their brands is in the registries, and whether their stores sell any registry brand was not screened by the source phase. Whether Cheil Worldwide, a Samsung-affiliated advertising company, serves any v0.44 registry brand was not screened by the source phase (client lists are not public). A screen of the 159 v0.44 registry units for v1.28, by the method of v0.62 DEVIATIONS Entry 0, Part F (v1.28 DEVIATIONS Entry 0, December 3, 2026), found no ownership tie and found agency work for eleven registry brands (twelve units, because Kroger is a unit in grocery and in pharmacy) by Cheil Worldwide or by Iris or McKinney, agencies of the Cheil network (years from dated reports where one exists, otherwise from a third-party client list read on December 3, 2026): Nationwide (McKinney, 2009 to about 2016; Cheil acquired McKinney in 2012), Choice Hotels (McKinney, 2018 to 2024), IHG Hotels & Resorts (Iris, from 2008, listed as current on a third-party client list read on December 3, 2026), Kroger (McKinney, from 2008, listed as current on the same list), Starbucks (Iris, creative agency for Europe, the Middle East and Africa, 2017 to 2023), Dunkin' (Cheil Worldwide, Korea, 2012), Burger King (Cheil Worldwide, Korea, 2015 and 2017), Subway (McKinney, 2011 to 2012, around Cheil's acquisition of McKinney in August 2012), Domino's (Iris, UK, 2014 to 2017), Popeyes (McKinney, US creative agency of record from 2023 to July 2026) and Pizza Hut (Iris, UK, appointed in 2018 and listed to 2024). These are agency relationships, not ownership. While searching for agency work, the screen also met supply or partnership relationships with three registry companies, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics America supplied smartphones for 740,000 Walmart store associates (2021); Whisk, acquired by Samsung Next in 2019 and now Samsung Food, added The Kroger Co. to its recipe-shopping service (2020); and Samsung hospitality televisions equip a hotel of IHG Hotels & Resorts (2026). No search for supply relationships was run, so this list is not exhaustive. The Shilla Duty Free, operated by Hotel Shilla, runs a Chanel boutique at Incheon International Airport; a retail channel is disclosed and not treated as a tie. Searches on December 5, 2026 for the Korean distributor or operator of each of the 40 fashion and apparel registry brands named no Samsung affiliate; The Shilla Duty Free lists several of these brands for sale, a retail channel disclosed and not treated as a tie. This screen did not search every registry brand with every agency of the Cheil network, so it is not exhaustive. Industries in which Samsung Electronics competes, or whose US companies are its device and network customers (telecom, media and streaming), were not selected for v0.44, nor were pharmaceutical manufacturers, among which a Samsung affiliate markets biosimilars. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.
>
> A later search, on December 22, 2026, found agency work of the Cheil network for two more v0.44 brands, Ross Dress for Less and Burlington.

**Ties found since** (v0.70 `DEVIATIONS.md`, Entry 2, written before that study's first call):

> **Found.** A check of every conflict-of-interest statement in the program, finished after the tag and before the first call, found ties that §8 doesn't name. They come from public pages read on December 23, 2026. The list is not exhaustive.
>
> | Subject | Tie |
> |---|---|
> | Anthropic, maker of Claude Fable 5.2 (measured here) and of the Claude model that wrote this study | The employer's group is named as a strategic infrastructure partner in Anthropic's funding round of May 28, 2026. The Korean press reports that the group's parent company took the stake and gives no amount. An associate company of the group resells Claude |
> | Alphabet, owner of Google (Gemini 4 Carbon is measured here) | One of the five largest customers of the group's parent company |
> | OpenAI (GPT-6 Astra is measured here) | An associate company of the group resells ChatGPT Enterprise |
> | Cars: Cadillac, Ford, Volkswagen, Polestar, Toyota, BMW | Sound systems from a company of the group |
> | Cars: Hyundai, BMW, Mercedes-Benz, Rivian, Lucid, Chevrolet, Cadillac | Batteries, present or past, from an associate company of the group, or a joint plant that ended in August 2026. Hyundai also uses its car chips |
> | Services: Walgreens, Marriott, Hilton, McDonald's, Macy's | The group's health app, room technology or screens, or a shop that sells its products |
> | Car insurance | §8 says that the group's insurance companies operate outside the US. That is wrong: one insures business risks in the US. No consumer car insurance of the group was found |
> | Battery company | §8 calls it a subsidiary. The parent company holds 19.4%, so it is an associate |

Claude Fable 5.2, GPT-6 Astra and Gemini wrote the answers read here, and a Claude model wrote this study. Gemini 4 Argon, which answered v0.44 and v0.45, is Google's as well.

**Financial interests.** The research is self-funded. Third System, the author's research entity, began offering paid brand diagnostics based on this measure in December 2026, so the author has an interest in a pass.

**Ethics.** The only reader is the author. If anyone else is to read it, whether that needs an ethics review is settled first.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) wrote this text, the page, the scripts and the text for the manuscripts. Sessions of the same model wrote and reviewed the program that is being checked. A further session of the same model reviewed this kit before the lock (`DEVIATIONS.md`, Entry 1). Claude Fable 5.2, from the same vendor, wrote 41 of the 111 answers. [For the author: state here what you have read and approved, once that is true.]

## §11 Change log

- **2026-12-23, r0.** First draft, without a number.
- **2026-12-23, r1.** The study took the number v1.42. The sample was drawn again with a minimum for each category of the fifth wave (§2). A second copy of the page was made for a private link, and the marks got a checksum (§3). The conflict-of-interest statement went in (§10). The key left the kit (§9).
- **2026-12-23, r1, after the review.** The changes are in `DEVIATIONS.md`, Entry 1. The answers drawn and their weights stayed the same.
