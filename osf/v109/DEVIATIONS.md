# v1.09 (the largest brands' part of AI's recommendations): DEVIATIONS

A log of what was known and what changed. Entries are dated and never edited later. Nothing here was written after a result: at the date of each entry so far no figure of this study existed on real answers.

## Entry 0 (before the lock, December 26, 2026)

### Part A. What had been seen

Section 2 of the registration lists it. In short: the published results of v0.40, v0.44, v0.67, v0.71, v0.72, v0.73, v0.93 and v0.95; an unpublished first look of December 1, 2026 at runs of a model taken as buyers; and a first plan for this question that was stopped on December 25, 2026.

To write and test the reader, programs read from the answer files of the five studies:

- the names of the columns and the number of rows of each file;
- for each answer, which model, question, run, category and city it belongs to;
- whether a code in an answer's list of codes is a listed brand, the word OTHER or UNION, or something else, as a count over a whole file of the codes that fit no list;
- whether each place recorded in v0.40's file of mentions points at that name in the answer's text (27,647 of 27,647 do), and which short names that file marks as ambiguous.
- how many of the listed airlines and bank groups never stand in v0.40's file of mentions at all (none of the airlines, two of the 25 bank groups). The program didn't print which.

Beyond that last line, no program printed whether or how often any brand is named, and nobody read an answer.

### Part B. What changed before any figure existed

The plan had two authors, both sessions of an AI assistant, one after the other. The first set the three blocks, tried labels on made-up answers and left programs that had not run. The second checked them and wrote this text. These are the changes it made, each with its reason.

1. **No label.** The first design tried three labels for each block: more than its share, less, can't tell. On made-up answers an AI with no lean got "less" when it followed size loosely or when the size figure was a little wrong, and an AI that repeats its top names got "more". The author decided on December 26, 2026 that the study is a description with no verdict. The sentences now carry figures and no word that a rule picks.
2. **The yardstick is exact.** The first programs gave the by-share AI a formula for each brand's chance of being named. It isn't the draw it stands for: with one name in an answer it gave a brand that holds 56.5% of a list a chance of 50.2%. The chances are now worked out exactly, and a test compares them with 200,000 draws.
3. **What AI named never decides if a group is used.** The first programs left out a group if fewer than four of its brands were ever named. That picks groups by their answers. Groups are now chosen by their lists and their size figures alone.
4. **No interval.** The first programs gave a 95% interval over the groups of a block. Cities share banks and models, and the groups of a study share its questions, so such an interval would be too narrow. The text prints the lowest value, the quartiles and the highest.
5. **Halves of the questions by their ids.** The first programs split the questions by their order in a file. A test that shuffles the rows of every file then gave another result. Now the result is the same byte for byte.
6. **Two faults of the reader.** It stopped on v0.44's file of questions, where some lines carry no question id. And it counted "TD" alone for TD Bank, which v0.40's registration rules out.
7. **The two published figures are read from their files.** The sentences on v0.93 and v0.95 take their figures from those studies' own result files, which are pinned like every other input.

### Part C. Conflicts of interest

The registration carries the program's current statement. It names one brand, TD Bank, because it issues a financing account for the customers of the author's employer; v0.71's registration records that tie. No other brand-by-brand list is given.

### Part D. Still to come before the lock

- A separate review by a session that wrote none of this, with a second scorer written from the registration alone.
- The lock steps were rehearsed on a copy with made-up answers on December 26, 2026, without the deposits (`LOCK_STEPS.md`).
- A line for this study, and one for the stopped first plan, in a new version of the public register of December 25, 2026.
- The author's yes to this form.

## Entry 1 (before the lock, December 26, 2026): the separate review and the second scorer

A session that wrote none of this reviewed the text and the programs. It wrote a second scorer from the registration alone and noted its SHA-256 (`d1f43b4f38bcc63933d41471eeab0a7fea028fc93728bf551d7326d739e3a092`) before it opened the folder `scripts/`. That version is the first commit of `review/score2_v1_09.py`. To write its reader it looked at the columns and codes of the input files, at which codes stand on no list, and at which short names v0.40 marks as common words. It counted no name in a real answer, and neither scorer has run on one.

**The comparison.** On one set of made-up answers 1,731 figures were compared, and 1,725 agreed within 0.0001. The six others were one figure in six groups: the part of the differences in reach that the curve accounts for. The first scorer takes it over every brand of the list, the second had left out the brands that no answer names. The text didn't say which. It now says every brand, and the second scorer does so. The word lists for short airline names weren't in the text either. The second scorer's own lists gave the same counts on the made-up answers and other counts on 11 of 26 further made-up sentences. The lists now stand in the text, and the second scorer uses them.

**What changed in the text.** Section 1 gives the bar of v0.40, 1.25 times the share. Section 4 gives the word lists, says that every row of "Discover" counts, says that figure 1 isn't worked out without the largest brand, and defines the halves of the questions and the part that the curve accounts for. Two sentences of section 6 said that naming "rose with size" and that brands named by more runs "were also named in more of a run's answers". Both would have been false if the figure had pointed the other way. They now give the figure alone. Section 3 says that Spirit, which closed in May 2026, isn't on the list of airlines. Section 7 no longer mentions real answers. Section 9 counts seven studies and has one more line. Section 10 no longer says that the first plan was begun after the register's fourth version: it was stopped earlier that day. The first plan was never published, so this record gives it no number, and the register mentions it in this study's line, in place of a line of its own. Section 11 says how close the two largest airlines are.

**What changed in the programs.** The word lists now hold in capitals or not, so that "In Alaska" is read like "in Alaska". "The American Southwest" no longer counts as a mention of two airlines. The manifest and the check before the scoring now cover the folder `review/` too. Nothing else in the arithmetic or the reader changed.

## Entry 2 (before the lock, December 26, 2026): the author's yes, one more sentence on conflicts, and the register

The author said yes to this form, a description with no verdict, on December 26, 2026, before the review. After the review he agreed to one more sentence in the statement on conflicts of interest: "Several store chains on our lists sell Samsung products, and v0.73's registration names them." It adds to what Part C of Entry 0 says. No list, rule or figure changed with it.

Version 5 of the public register has a line for this study, which also says that a first plan for the question was stopped on December 25, 2026, before any registration. With this, every point of Part D of Entry 0 is done. No name in a real answer has been counted.

## Entry 3 (after the score, December 26, 2026): the locked second scorer said DIFFERENT

The first scorer ran once on the real answers. The locked second scorer then compared 1,723 figures and answered DIFFERENT: 21 differed by more than 0.0001. Neither result file was changed. We looked into each of the 21 after the result was known.

**Twenty differ over the edge of the exponent's range.** They are the highest value of the exponent with one brand, question or model left out, in 19 cities and in rum. Section 4 says that the exponent is looked for between -1.0 and 4.0. In each of the 20, at least one leave-out gave an exponent above 4. The first scorer puts it at the edge, 4.0, as it does for a whole group. The second scorer left it out of the range and gave the highest value below the edge. The text doesn't spell this case out. It does ask for the highest value over every leave-out, and leaving one out makes the range look narrower than it is. So we keep the first scorer's reading, and a 4.0 is to be read as "4.0 or more". The error is in the second scorer. The made-up answers of the tests had no such case.

In four more cities (Columbus in Ohio, Denver, Los Angeles and Wilmington) every leave-out was above 4. There the locked second scorer had no range, and it passed over those eight figures without saying so.

**One differs over a figure that the first scorer doesn't print.** In rum, the answers named two of the 25 brands. For the part of the differences in repeat that the curve accounts for, the first scorer needs three named brands and gave no figure. The second gave 0.87. Section 4 takes this part over the brands that are named at least once and sets no smallest number. By the text the figure exists, so the first scorer departs from the text here. With two brands it says almost nothing. The result file and the table stay as the one scoring run wrote them, with that cell empty, and this entry gives the figure.

**After the score** we made a copy of the second scorer with one change, the edge of the range (`after/score2_v1_09_after.py`). It compares 1,731 figures, the eight above among them. All agree but one, the figure for rum. It still says DIFFERENT for that reason, and we leave it so.

**What this changes in the result.** No sentence of section 6 rests on any of these figures, and none changed. In the table, eight cities have an exponent of 4.0 for the whole group: Cleveland, Columbus in Ohio, Denver, Los Angeles, Louisville, Miami, Milwaukee and Wilmington. The table has no mark for the edge. Wherever these are printed, they are to be printed as "4.0 or more". The table must not be read without this entry.

**One registered sentence isn't in the result.** Section 6 shows a sentence on runs as buyers for the airlines of December. The scoring run left it out, because every airline that was named at all was named in all 15 runs. With no difference in reach there is no correlation to give. Both scorers agree on this. The other figures of that sentence are in the result file: 0.88 for the correlation on the curve, 99% of the differences in reach and 99% of those in repeat.
