# v1.39 (the jumps): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-23)

### Part A. Conflict-of-interest handling

**Carried forward from v0.68** (pre-registration §8; DEVIATIONS, Entries 0 and 3), because the brands, questions and models are the same. No brand is added. The full declaration is section 9 of the pre-registration.

- **Headphones stay in,** as in v0.68. The employer's group sells them, and one registry brand (Denon) belongs to it. The result without that category is one of the checks.
- **The 25 brands with a tie on record stay in,** and both results without them are printed.
- **Model vendors.** The ties of v0.68 Entry 3 apply. No vendor is compared with another, except that each seat's figure is printed.

### Part B. What the drafter had seen

All archived answers of the third, fourth and fifth waves and of v0.48's older models, coded and compared by brand. 340 of their lines. v0.68's plan and code. **No answer, code or count of v0.68: none existed.** The drafter is the same AI model as the one that wrote v0.68.

### Part C. Changes from the first draft (r0, same day, never locked)

| # | Change | Reason |
|---|---|---|
| 1 | The test between November and December is gone | Its answer was as good as known from published figures, and the drafter has now computed it (0.86) |
| 2 | `H_Formula` is gone | It couldn't pass: the best straight line fitted on December itself gains 5% against a bar of 20% |
| 3 | `H_Jump_Travels` is primary, on v0.68 | It is the only part with an open answer |
| 4 | `H_Own_Jump_Helps` is new, with the bars of 20% and 10% that the draft had for the formula | It asks the practical question, and it can pass and fail |
| 5 | The older side is Claude Opus 4.5, GPT-4o and Gemini 2.5 Flash-Lite. The draft also had GPT-4o mini | Those are v0.68's seats. The same models stand on both sides |
| 6 | The archive's jump is the mean of November and December. The draft used December | Less noise |
| 7 | Four checks for a CONFIRMED | With the correlation alone, a stretched scale passed in most made-up worlds. A straight line taken out didn't stop it, a cubic curve did |
| 8 | A FALSIFIED also needs the upper end of the interval below 0.50 | A low estimate with a wide interval doesn't rule the link out (taken from the independent review of a sister study, v1.38) |
| 9 | Mercury is out | Its one mention is about astronauts |

### Part D. The drafter's own objections

| # | Objection | Answer |
|---|---|---|
| 1 | With 0.86 in the archive, a pass is likely | Yes, if the settings didn't matter. That is the open question |
| 2 | A FALSIFIED could come from Google's new model | The check on two vendors and the seat-by-seat figures show it |
| 3 | The size check at 0.50 is arbitrary | It is. It means that at least half of each jump comes back |
| 4 | Large movers decide | The figures without the ten largest are printed |
| 5 | The second test follows from the first | Partly. Jumps can come back in order and be too noisy or too small to correct with |

### Part E. Contingencies declared before any answer

Logged here before scoring if used: GPT-4o mini in OpenAI's seat; an empty seat; a category left out; a wrong name found after the lock, which is reported and never changed; v0.68 not run, or stopped early.

## Entry 1 (ex ante, 2026-12-23): independent review before the lock

**Who and how.** A session of Claude Opus 5.6 that wrote neither the draft nor the kit read the text, the code, the lock steps and v0.68's plan, looked for the same models and questions elsewhere in the archive, wrote its own simulation (300 worlds a row), and rehearsed the lock in a throwaway repository. It is the same model as the drafter, so it may share its blind spots. No person took part and no model was called.

**Timing.** Before the tag and before v0.68's first request. No answer of v0.68 existed.

| # | Finding | Change |
|---|---|---|
| 1 | The text called the effect of the settings open. The archive nearly settles it: 169 of 180 older answers ended by themselves, and a fixed temperature was used in premium spirits only | §0, §2 and §7 say that a CONFIRMED is expected. This also corrects Entry 0, Part D, points 1 and 2 |
| 2 | Gemini 4 Carbon had already answered 24 of the 30 questions on November 28 (v0.46). With it in Argon's place the rules give CONFIRMED twice on the archive. The kit didn't mention it | §2, with the figures in `archive_v1_39.json` |
| 3 | A change of scale that differs by category, with no jump of any brand's own, gave a false CONFIRMED in 31% of the review's worlds, and in 54% with a general stretch | The curve is taken out within each category: 6% and 18%. Power didn't fall by more than 2 points |
| 4 | OpenAI's jumps alone gave a CONFIRMED in 18%. The check only left Google out | Each vendor is left out in turn: below 1% |
| 5 | `H_Own_Jump_Helps` could be FALSIFIED on the estimate alone | The upper end of its interval also has to be below 20% |
| 6 | §7 promised a correction that works. In December the older rate plus the brand's own jump missed by 5.9 points, and November's newest rate as it stood by 2.9 | §2 and §7. The same figure is printed for v0.68 |
| 7 | A FALSIFIED was read as "the settings made the jumps" | §7 reworded. How far each generation moved since the archive is printed |
| 8 | "As in v0.68's own plan" wasn't exact for an early stop | §3 states the difference |
| 9 | The interests section left out that an affiliate of the employer's group sells AI-visibility services (v0.68, Entry 3) | §9 |

**Kept, with the reason.** The bars of 0.50, 0.30, 20% and 10%, and the size check. **Not cured:** a very strong stretch of the scale still passes in about three worlds in ten, and the second test can pass without any jump of a brand's own.

**Checked and right:** 97 brands; the two archived comparisons; one coder on both sides; the seats; the refusal when v0.68 started before the anchor; the quoted declaration, word for word apart from the changes it names.

**Effect on verdicts.** None exists yet.

## Entry 2 (after the result, 2026-12-23): the order of the deposit and the anchor

**What differs from the plan.** Section 11 puts the deposit at OSF before the anchor file. The anchor was written seconds after the tag was pushed, so that the lock was public before v0.68's first request, and the deposit followed.

| Step (UTC, December 23, 2026) | Time |
|---|---|
| Registration committed and tagged (`f2f076fa`), then pushed to GitHub | 14:25:17 |
| Anchor file written (`8ea68ebb`), then pushed | 14:25:19 |
| First request of v0.68 | 14:26:24 |
| Check of the copy at OSF, `methodology/v1_39`: begun, finished (all 17 files were already there when this run began) | 15:31:36, 15:32:58 |
| Anchor file at OSF: checked, already there | 15:33:06 |
| v0.68's answers committed; its codes committed | 17:26:13; 17:26:24 |

**What this means.** The tag was on GitHub about one minute before the first request. The times in the table come from the clock of the computer that runs the studies. The files at OSF are the tagged ones by SHA-256, plus the anchor. OSF's own file dates run from 14:42:54 to 14:45:25 UTC, 16 to 19 minutes after the first request, because OSF was failing. So the OSF copy shows only that the text was fixed before the answers were committed, coded and scored. The outside record from before the first request is GitHub's. GitHub's own activity record, which isn't written by that computer, has the branch with the registration at 2026-12-23 14:25:18 UTC and the anchor at 14:25:21. The repository is public. Section 1 of the pre-registration calls the date of the OSF deposit the outside record. It can't play that part here.

**Contingencies.** None of Entry 0, Part E was used. The scorer ran once.

**Effect on the verdicts.** None under the registered rule, which compares the anchor with the first request.
