# v1.38 (the bench rider): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on the verdict.

## Entry 0 (ex ante, 2026-12-23)

### Part A. Conflict-of-interest handling

**Carried forward.** No brand is added or chosen here. The 34 brands are the part of v0.70's list that v0.68 asks about. The handling is the one of v0.70 (pre-registration §8; DEVIATIONS, Entries 0 and 2) and of v0.68 (DEVIATIONS, Entry 3). The full declaration is section 9 of the pre-registration.

- **Headphones are out,** as in v0.70. The employer's group sells them, and one registry brand belongs to it.
- **Agency ties.** None of the 34 brands has one on record.
- **Other ties on record among the 34:** Lucid and Rivian (batteries), Lancôme (a past joint company with its owner), Chanel Beauty (a duty-free boutique). They stay in the test, and the result without them is printed beside it.
- **Model vendors.** The ties of v0.68 Entry 3 apply to all three. No vendor is compared with another.

### Part B. What the drafter had seen

v0.70's result in full, by brand. The naming rates of the fourth and fifth waves, by brand and model, and about a hundred of their answer lines, read for the name table. v0.68's plan and code. **No answer, code or count of v0.68: none existed.** The drafter is the same AI model as the one that wrote v0.68 and v0.70.

### Part C. Changes from the first draft (r0, same day, never locked)

| # | Change | Reason |
|---|---|---|
| 1 | A CONFIRMED also needs 0.20 or more with each category left out, and with the two models that didn't change between the past and the new answers | Fewer false passes for a small loss of power (pre-registration §6). Seven versions of the rule were compared on made-up worlds. A stricter *p* (0.025) cut false passes to about 2% and power for the middling link from 51% to 36%, so it wasn't taken |
| 2 | The past rate for Google comes from another model than the new rate, and the text says so | The draft didn't mention it |
| 3 | The draft guessed 216 answers a brand and 34 brands. Both were checked against v0.68's plan and v0.70's files and are right | |
| 4 | The rule for missing answers works by category and model | A category could be thin while the model's total looked complete |
| 5 | v0.68's codes are recomputed from the tagged answers and must be equal | A changed coded file would otherwise pass |
| 6 | The simulation uses the real standings and past counts, and rival stories were added | The draft's worlds were made up throughout |
| 7 | The second look in a later round is no longer part of this registration | It needs its own |
| 8 | The name table was made and read. Clase Azul and Bacardi are new findings | Pre-registration §8 |

### Part D. The drafter's own objections

| # | Objection | Answer |
|---|---|---|
| 1 | The past rate is noisy, so a list that measures the same tendency better will pass | True, and said in §6 and §7. A CONFIRMED means that the list adds information to the past count |
| 2 | Size could explain it all | True. There is no size value for these brands |
| 3 | A p value below 0.05 with 34 brands already needs a correlation of about 0.30, so the bar adds nothing | Nearly true. The bar is kept because it says in advance what size of link is of interest |
| 4 | FALSIFIED rests on a point estimate with a wide interval | Changed in Entry 1 |
| 5 | Three cars can't say much | They stay because the rule for choosing brands is v0.70's, and the result without cars is one of the checks |

### Part E. Contingencies declared before any answer

Logged here before scoring if used: a category left out for missing answers; a wrong name found after the lock, which is reported and never changed; v0.68 not run, or stopped early.

## Entry 1 (ex ante, 2026-12-23): independent review before the lock

**Who and how.** A session of Claude Opus 5.6 that wrote neither the draft nor the kit read the text, the code and the lock steps, counted the brands and past answers itself, wrote its own simulation, fed the scorer made-up inputs and rehearsed the lock in a throwaway repository. It is the same model as the drafter, so it may share its blind spots. No person took part and no model was called.

**Timing.** Before the tag and before v0.68's first request.

| # | Finding | Change |
|---|---|---|
| 1 | The lists and the new answers come from the same three models within days. In the review's own worlds where each model only agrees with itself, the rule said CONFIRMED in 36% (500 worlds). The check on the two unchanged models doesn't catch it | A third check: each model's standing against the new rate of the other two, 0.20 or more. In the kit's own version of that world CONFIRMED falls from 67% without any check to 3%. A row is added to §6 |
| 2 | FALSIFIED read an estimate below 0.10 on an interval about 0.75 wide, so it could come out with a real link of 0.40 | The upper end of the interval also has to be below 0.30. UNDETERMINED becomes the likely result where there is no link |
| 3 | With very few brands named in the new answers the correlation rests on a handful of them, and could still have been called FALSIFIED | Fewer than 12 brands named at least once: UNDETERMINED |
| 4 | Two known facts were missing: what the test gives between the fourth and fifth waves (0.01 and 0.29), and that 108 of 146 past mentions come from each brand's one best question | §2 and §4 |
| 5 | §7 said that a FALSIFIED means the bench describes the list, and didn't say that a CONFIRMED is agreement of the same models with one another within days | §7 reworded |
| 6 | The interval was computed one draw at a time, too slow for the simulation | Same numbers for the same draws (tested), computed at once |

**Kept, with the reason.** *p* below 0.05: ties, selection below one in six, category sizes and owners moving together leave false passes at 2% to 4% in §6. In the review's own worlds the rule before these changes gave 6% to 7%. **Not cured:** a list that is only a finer gauge of the same tendency passes in 45% of worlds, and no rule on these data can tell it apart. A very strong link in one model alone can also pass, because the models' standings agree with one another: a made-up case with the link in Claude only gave 0.23 on the third check. §7 asks for each model's figure beside a CONFIRMED.

**Checked and right:** 34 brands (22 rarely named, 12 never named); 216 new answers for each; the three newest models; the correlation of 0.40; v1.36's rates for both waves; joins by category and key, so the two rows of Rare Beauty can't mix.

**Effect on the verdict.** None exists yet.

## Entry 2 (after the result, 2026-12-23): the order of the deposit and the anchor

**What differs from the plan.** Section 11 puts the deposit at OSF before the anchor file. The anchor was written seconds after the tag was pushed, so that the lock was public before v0.68's first request, and the deposit followed.

| Step (UTC, December 23, 2026) | Time |
|---|---|
| Registration committed and tagged (`41e153fa`), then pushed to GitHub | 14:15:00 |
| Anchor file written (`4affc78b`), then pushed | 14:15:02 |
| First request of v0.68 | 14:26:24 |
| Check of the copy at OSF, `methodology/v1_38`: begun, finished (14 of 15 files were already there when this run began, and it added the last one) | 14:38:18, 14:39:46 |
| Anchor file at OSF: checked, already there | 14:39:56 |
| v0.68's answers committed; its codes committed | 17:26:13; 17:26:24 |

**What this means.** The tag was on GitHub 11 minutes before the first request. The times in the table come from the clock of the computer that runs the studies. The files at OSF are the tagged ones by SHA-256, plus the anchor. OSF's own file dates put the pre-registration, the manifest, the anchor file and this file there between 14:16:25 and 14:16:46 UTC, ten minutes before the first request. The other eleven files arrived between then and 14:39:37, part of them after it, because OSF was failing. GitHub's own activity record, which isn't written by that computer, has the branch with the registration at 2026-12-23 14:15:01 UTC and the anchor at 14:15:04. The repository is public.

**Contingencies.** None of Entry 0, Part E was used. The scorer ran once.

**Effect on the verdict.** None under the registered rule, which compares the anchor with the first request.
