# Note (November 30, 2026)

Paper: AIAS v0.40, "Leaders, challengers and ghosts", revision r2 (OSF ec6wh, v40/paper/v0_40_ssrn_paper_r2.pdf, SHA-256 556e9c6c…, the same file as the copy on thirdsystem.ai). Report: TS-FL-v0.40-r3. Both stay as published; this note sits beside the note of November 28. Page numbers are printed page numbers.

Source: four items from an independent audit of 30 November 2026, checked against the deposited data (v40/data/v40_raw.jsonl, v40_batches.jsonl, v40_stoprule.jsonl, v40_mentions.csv, v40_coded_answers.csv, v40_verdicts.json), the locked scorer (v40/scripts/score_v0_40.py) and the pre-registration. Recompute scripts: program repository, branch `corrections-nov30`, `papers/v0_40/corrections/audit_2026-11-30_scripts/`. **No score, test value or verdict changes.**

## A. Collection dates (§2.2, p. 4; Limitations, p. 15)

The paper says that "Collection ran from 17 to 19 November 2026" and that answers were "collected 17–19 November 2026". Collection ran in one session, on 17 November 2026 from 7:08 to 10:38 pm CT (18 November, 01:08 to 04:38 UTC); every timestamp in v40_raw.jsonl, v40_batches.jsonl and v40_stoprule.jsonl falls in that window. The website's "18 November 2026" is the UTC date and agrees with it.

## B. The study explorer on thirdsystem.ai (website only)

The "Which brands the AI named" explorer on /studies/v0-40/ counted an answer as naming a brand when it used only a bare short name that fits more than one brand (pre-registration D11: "Northwest", "United", "American", "Commerce Bank", "Union Bank" and others). The study codes these mentions as ambiguous and leaves them out of every primary test. Counted that way, Northwest Airlines showed 25 answers where 2 name it unambiguously; Commerce Bank 5 (0); Union Bank 4 (0); United Airlines 401 (229); American Airlines 400 (240); Spirit Airlines 206 (99). The tile "retired brands named in at least one answer" showed 10 of 24, including Commerce Bank and Union Bank.

Corrected on 30 November 2026: the explorer now counts an answer for a brand only when it names the brand at least once by a name the study doesn't code as ambiguous (1,093 of 6,254 answer-by-brand rows are left out for that reason). The tile reads 8 of 24. The downloadable explorer data keep every row with its ambiguity flag.

## C. The control flag rate of H_Flag (§3.7, p. 10; Limitations item 3, p. 15)

The paper explains the 16.9% control flag rate as partly expected because "the three living-brand controls (Hawaiian, Sun Country, Discover) are brands whose answers may mention a merger or account [transfer]". 12 of the 32 flagged control answers are about the incumbents Chase (7) and Bank of America (5), all from the current models, and each is flagged by the lexicon word "closed" (an account or branch that can be closed, for example), with no statement that the bank is gone. The rest are Discover 10 and Hawaiian 10 (merger and transfer wording); Sun Country, American and Delta have none. Without the 12, the control rate would be 10.6% (20 of 189). H_Flag stays CONFIRMED either way: its rule is on the ghost rate and the Fisher test.

## D. A second departure of the scorer from the pre-registration (p. 4)

The paper reports one departure of the locked scorer from the pre-registration (Discover). There is a second. Pre-registration §5.2 (D12) says "'TD' alone does not count", but the frozen bank registry lists "TD" as an alias of TD Bank, and the coder counts it (36 mentions). Re-scored with "TD" removed, every one of the 3,258 values in v40_verdicts.json is identical. The one answer that names TD only as "TD" is a search-on answer, which no Presence test reads.

## Where this is recorded

Corrections log entry 8 (thirdsystem.ai/corrections/); a dated note under the abstract on thirdsystem.ai/studies/v0-40/. The abstract and plain summary keep their published figures, which stand. Items A, C and D go into the next revision of the paper.
