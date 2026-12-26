# v0.87 log. Entries are added in order; after the lock none is edited.

## Entry 0 (before the lock, December 25, 2026): what was done with the real answers
- The labels were committed first (ec600970, SHA-256 `d5463a76...`), before the list of situations was opened. Two car insurance situations and one remark on budget hotels had been seen by then (registration, section 2). The reviewer's own labels are the check on this.
- `inputs_v0_87.py --check` ran on the real answers. It coded them and printed 2,268 answers and the numbers of models, brands and situations. No naming rate, find or gap was printed or saved.
- All tuning (closest rival in place of the type's average; the bar kept at 10 points) used made-up answers.
- Conflict of interest: the general statement of December 24, 2026. Headphones are named, because the employer's group sells them.
- Number: v0.87 stood in an old roadmap for a tool that was never started. No branch, worktree or tag used it on December 25, 2026.

## Entry 1 (before the lock, December 25, 2026): the separate review
- **Order.** The reviewer labeled the 271 brands and committed the file (2f312f0c), wrote a scorer from the draft's text and committed it (e3d11d81), and only then opened the first labels and the scripts. No scorer ran on the real answers. The review computed no naming rate, find or gap of a real brand.
- **Labels.** 244 of 271 the same (90%), kappa 0.87 with chance counted within each category. Neither set was changed afterwards.
- **Scorers.** On 190 made-up studies all three gave the same word, finds and figures.
- **Error found: labels read by position.** The two label files list the brands in different orders, and the draft's scripts read the second by position. Each brand would have got another brand's type. On made-up answers where the type wins, the second set then said UNDETERMINED or OWNED in all 40 studies tried; matched by name, it said NOT OWNED in 38. Now both are matched by name, and a test holds it.
- **Word changed.** With a giant in every type the draft said OWNED 60 times in 60 while the giant was named more often in the same situations. The words are now LIFTED ALONE and NOT LIFTED ALONE, and "own" needs a second line on plain namings.
- **Smaller changes.** The two nearest rivals in fame: ties are averaged, where the order of the file decided before. Printed beside: small and larger types, and brands named too often to be picked. The second scorer checks the figures of both label sets. Denon is named under conflict of interest.
- **Unchanged.** The 50-point pick, the 10-point bar, the three-find and eight-category floors, and the main figure.

## Entry 2 (after the result, 2026-12-25): conflicts of interest told more fully, and figures added to the texts

**Why.** The study was scored once on December 25, 2026 (UTC): UNDETERMINED, a lead of 12.9 points (6.6 to 19.3). The paper, the report and the site page were written after that. They say more than the registration on conflicts of interest, and they print figures that the registration doesn't list. This entry says what was added and why. The registration stays as it was locked.

### Part A. Conflicts of interest

| Subject | Registration, section 10 | Paper, report and site page |
|---|---|---|
| Brands that work with companies of the group | "some may be in this study" | "some of those brands are in this study" |
| Makers of the measured models | Nothing | Ties of the group with all three |

- **The brands.** The registration used the program's general statement of December 24, 2026. By then an earlier registration, v0.75, had listed ties of the group with seven brands, and all seven are among the 271 of this study. "May be" was therefore too weak when it was written. The paper of v0.75 made the same change for the same reason. The seven aren't a complete list. The texts give their number and don't say which they are. The paper names Denon, as the registration does, because the group owns it. The report and the site page say that one of the 16 headphone brands belongs to the group, and refer to the paper for its name.
- **The makers of the models.** Samsung Electronics, the parent of the author's employer, is an investor in Anthropic. Alphabet is one of its five largest customers. Samsung SDS, in which it holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise. These ties were on public record in the log of v0.75 (`osf/v75/DEVIATIONS.md`, Entry 2, with the sources) before this study was locked. The registration should have had them and doesn't mention them. No model is flagged, since all three makers are tied to the group in some way.
- **What can be checked.** The result without headphones is 11.8 points (5.4 to 18.3), and with Claude Fable 5.2, a Gemini 4 model or GPT-6 Astra as the judge it is 14.0, 12.9 or 13.4. All of these were registered, and none reaches a verdict. The result without the seven brands wasn't registered and wasn't worked out.

### Part B. Figures in the texts that weren't registered

They were worked out after the result, from the public files, and none is a test:

- the number of different pairs (375) and of brands (124) behind the 681 finds; how often the brand leads by 10 points or more (322) or trails (280); how often it is named more than the most named rival (175), as often (348) or less (158);
- the average share of the brand (75%) and of its most named rival (74%). The registered figure is the difference between them;
- the median category, and how many categories reach 10 points;
- with the second set of labels, the lead by category, by size of type, for services and for products, and with a cut of 40 points. The registration uses the second set for the main figure only.

The registration compares the result with made-up models. The texts name three of them that give a picture like this one: single brands lifted moderately, habits that the models share, and a product fact that two brands of a type have in common. That choice was made after the result.

**How.** `papers/v0_87/recompute_v0_87.py` works out the figures again and stops if a registered one differs. One session of Claude (Opus 5.6) wrote the texts. A second one, which hadn't written them, coded the archived answers again, worked out the figures with formulas of its own and corrected the texts. No registered figure came out differently. No person took part.

**Effect on the question, answers, labels, rules, scorers and verdict:** none.

## Entry 3 (after the result, December 25, 2026): a report in plainer words

TS-BR-v0.87-r2 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. A third session read it again and changed some sentences. No person checked the figures. The earlier version stays available.

SHA-256 of the PDF: `53f2a46551a3e04183bb2c9e4f9e2175eaf2ee1890f6c7f568c39ae8ee94b971`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.
