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
