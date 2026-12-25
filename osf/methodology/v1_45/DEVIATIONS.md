# v1.45: deviations and decisions

## Entry 0 (before the lock, 2026-12-25): conflicts and what had been seen

Conflicts are in section 8 of the registration. The ties of v0.80's brands, with sources, are in `osf/v80/prereg/ties_v0_80.csv`. No registry was made for this study.

v0.75's answers had been scored and published when the recipes of section 2 were worked out. No answer of v0.80 existed: its first call is planned for December 26, 2026, 00:05 US Central.

While the kit was built, the power runs showed that the two registered numbers are one ratio with two bars. Section 3 says so, and a test in the kit checks it. A second test planned as separate evidence is therefore described as a higher bar.

## Entry 1 (before the lock, 2026-12-25): a third scoring program, frozen before the others were opened

A separate session of Claude (Opus 5.6) that wrote no part of the kit wrote `scripts/score3_v1_45.py` from the text of the registration (first draft, commit `7c046c57`), v0.80's registration and v0.80's public scripts. It is the same model as the drafter and may share its blind spots. No script, test or output of this study had been opened when this entry was committed. SHA-256 of the program at that moment:

`802911cb044a653398c5fe645ec9a3ea18d86eceefbbe832f9c440a9afe90606`

## Entry 2 (before the lock, 2026-12-25): what the third scorer and the review found, and what was changed

**Who and how.** The session of Entry 1 then opened the kit, compared the three programs on made-up answers with holes, ties at 10% and rows in random order, and rehearsed the lock and the scoring (Entry 3). No person took part. No answer of v0.80 existed.

With the joins written the way the kit expected them, the frozen program and the first scorer gave the same labels and the same numbers for the test in every made-up set with 0 to 250 missing answers.

| Found | Change |
|---|---|
| **v0.80's joins of spellings would not have been applied.** Its file gives a name as printed, and its codes put a ~ in front. Both scorers looked for the name without the ~, so both missed every join, and agreed. In made-up answers the main number moved by up to 0.02. The kit's own tests had joins with the ~ | Corrected in both, with a test against joins made by hand. Section 3 says how joins are applied |
| Two registered results were one ratio with two bars. Whoever sees two yeses counts two findings | `H_Half` has no verdict any more. Its number is printed. **One test is left** |
| "Falsified" was to be read as "one writer is enough". That is wrong: when writers differ a little, the mix misses less with the same questions and the test is still falsified in 97% of made-up worlds | Sections 3 and 5 rewritten. The gain with the same number of questions is printed with its interval |
| Writer and kind of question can't be parted, and the table of outcomes didn't say so | Said in section 0 and in the sentence for every ending |
| The bar was described as "more than that writer would gain with 24". It is simpler: 12 mixed against 24 by one | Same formula, plainer words. That the 24 are calculated is said |
| A category that v0.80 can't use (a model under 90% of its answers) could still have counted here | v0.80's rule taken over, in all three scorers |
| In the results without a set, the categories could change too when answers were missing | They keep the categories of the main test |
| Habits of a model with its own maker's questions weren't among the made-up cases | One row added: no yes in 400 worlds. The other rows were run again and didn't change |
| The second scorer stopped with an error if the first hadn't run; the anchor could be written twice; times were compared as text | Refusals with a word; one anchor only; times compared as times |

**Changed in `score3_v1_45.py` after the freeze:** the 90% rule, the categories of the numbers beside the test, no verdict for half the questions, the number for the same questions, accents in the names of marked brands, and the step that compares it with the first scorer. Its arithmetic is as frozen (commit of Entry 1).

**Effect on verdicts:** there is no result yet.

## Entry 3 (before the lock, 2026-12-25): rehearsal, and what stays weak

**Rehearsal.** All blocks of `LOCK_STEPS.md` ran, as written, in a scratch copy with a local stand-in for GitHub, a stand-in for the OSF upload that sends nothing, and made-up answers. The three scorers agreed. The scorers refused, each with a word: before the tag; without the anchor; without v0.80's branch, its closing tag or its result; with an anchor later than the first call; with a changed locked file; and a second time. The two other scorers refused before the first, and both noticed a result file with one altered number. Not rehearsed: the real push and the real upload.

**Still weak, and known before the lock**

- Four sets by three makers are few. The result holds for these sets.
- The 24 questions by one writer are calculated.
- The three scorers and the review come from one AI model. No person checked the code.
- v0.80's reader misses some possessive forms of names (its Entry 7). They are taken as published here.

**Effect on verdicts:** none. There is no result.
