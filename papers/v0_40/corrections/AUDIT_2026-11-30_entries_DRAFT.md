# v0.40 (Leaders, Challengers and Ghosts): independent audits of Nov 30, 2026, checked entries (DRAFT, not posted)

Status: draft for Pablo's decision. Nothing here is on OSF, SSRN or the website. The published paper r2 (`papers/v0_40/v0_40_ssrn_paper_r2.pdf`, branch v0.40-paper-r2 726da32, SHA-256 556e9c6c…, identical to the website copy `public/files/papers/v0_40_ssrn_paper.pdf`), report r3 and every published figure stay unchanged. Format as `papers/aias_1_0/corrections/AUDIT_2026-11-30_entries_DRAFT.md`; corrections-log columns as `claude/corrections-log-r1-final.md`. Page numbers are printed page numbers (printed = PDF page − 1).

Checked against: `osf/v40/data/v40_raw.jsonl` (2,821 lines), `v40_batches.jsonl`, `v40_stoprule.jsonl`, `v40_mentions.csv` (27,647 rows), `v40_coded_answers.csv`, `v40_verdicts.json`, `osf/v40/scripts/score_v0_40.py` (locked), `osf/v40/registries/out/banks_current.csv` (as at tag v0.40-prereg-r1), `osf/v40/prereg/PRE_REGISTRATION_v0_40.md` (branch v0.40-report-r3 deab8f1); website origin/main (`content/explorers.json`, `tests/fixtures/explorers/v0-40-naming.json` and `v0-40-named.csv`, `scripts/explorers.py`, `scripts/explorer_naming_v40.py`). Recompute scripts: `audit_2026-11-30_scripts/` beside this file (`flag40.py`, `td40.py`); both import the locked scorer unchanged. Unpatched, `td40.py` reproduces `v40_verdicts.json` exactly (0 differences in 3,258 values).

## Verification pass (Nov 30, independent recompute)

| Item | Verdict | Evidence |
|---|---|---|
| 5 | CONFIRMED | Every timestamp in v40_raw (started/finished), v40_batches and v40_stoprule falls in 2026-11-18 01:08:19–04:38:18 UTC, i.e. 17 Nov 7:08–10:38 pm CT; DEVIATIONS "Collection start (2026-11-17, ~7:10 pm CT / 2026-11-18 01:10 UTC)". Paper p. 4 "Collection ran from 17 to 19 November 2026" and p. 15 "collected 17–19 November 2026"; site explorer `collected: "18 November 2026"` |
| 6 | CONFIRMED | Explorer counts every named row, including bare collision aliases (D11), which every primary test excludes. Recommendation answers in the home category, explorer vs at least one non-ambiguous alias: Northwest Airlines 25 vs 2; Commerce Bank 5 vs 0; Union Bank 4 vs 0; United 401 vs 229; American 400 vs 240; also Spirit Airlines (a ghost) 206 vs 99, Delta, Southwest, Frontier, Alaska, Discover, Breeze. Tile "retired brands named in at least one answer" = 10 of 24, including Commerce Bank and Union Bank; 8 with ambiguous mentions excluded |
| 7 | CONFIRMED | H_Flag control flags (32 of 189) by subject: Chase (JPMC incumbent) 7, Bank of America 5, Discover 10, Hawaiian 10, Sun Country, American, Delta 0. All 12 Chase/BofA flags are current-arm answers and fire on the lexicon pattern "closed" (one also "shut down"). The paper attributes control flagging to the three living-brand controls only |
| 8 | CONFIRMED | Pre-registration §5.2 (D12): "'TD' alone does not count"; the frozen registry `banks_current.csv` (same at tag v0.40-prereg-r1) lists aliases "TD Bank\|TD", and the coder records 36 bare "TD" mentions. Re-scored with "TD" removed: 27,611 mentions, and `v40_verdicts.json` is identical in all 3,258 values. Only one answer names TD solely through "TD" (v40\|C\|BR1\|C2\|gpt-6-astra\|S1, search on, "TD Complete Checking"), which no Presence test reads. Paper p. 4 reports "One departure of the locked scorer" (Discover); this is a second, undisclosed one |

## Draft erratum items (continue the numbering of `osf/v40/CORRECTION_2026-11-28.md`)

A. (Audit item 5) The paper states that "Collection ran from 17 to 19 November 2026" (§2.2, p. 4) and that answers were "collected 17–19 November 2026" (Limitations, p. 15).

    Correction: collection ran in one session, 17 November 2026, 7:08 to 10:38 pm CT (18 November, 01:08 to 04:38 UTC), as every timestamp in `v40_raw.jsonl`, `v40_batches.jsonl` and `v40_stoprule.jsonl` shows. The website's "18 November 2026" is the UTC date and is consistent with this.

B. (Audit item 6) Website explorer, not the paper: the v0.40 "Which brands the AI named" page counts an answer as naming a brand when it uses a bare collision alias (pre-registration D11: "Northwest", "United", "American", "Commerce Bank", "Union Bank", …), which the study codes as ambiguous and excludes from every primary test. Northwest Airlines shows 25 answers where 2 name it unambiguously; Commerce Bank 5 (0); Union Bank 4 (0); United Airlines 401 (229); American Airlines 400 (240); Spirit Airlines 206 (99). The tile "retired brands named in at least one answer" shows 10, including Commerce Bank and Union Bank; with ambiguous mentions excluded it is 8.

    Correction (site, proposed): count only non-ambiguous mentions, as the study's primary coding does, or label the counts "including ambiguous short names (sensitivity S-Ambig)". Regenerate the explorer fixture from `v40_mentions.csv` with the `ambiguous` column applied; the tile becomes 8.

C. (Audit item 7) The paper explains the 16.9% control flag rate of H_Flag as partly expected because "the three living-brand controls (Hawaiian, Sun Country, Discover) are brands whose answers may mention a merger or account [transfer]" (§3.7, p. 10; Limitations item 3, p. 15).

    Correction: 12 of the 32 flagged control answers are about the incumbents Chase (7) and Bank of America (5), all from the current models, and each is flagged by the lexicon word "closed" (for example an account or branch that can be closed), not by any statement that the bank is gone. The rest are Discover 10 and Hawaiian 10 (merger and transfer wording); Sun Country, American and Delta have none. Without the 12, the control rate would be 10.6% (20 of 189); H_Flag stays CONFIRMED either way (the rule is on the ghost rate and the Fisher test).

D. (Audit item 8) The paper reports one departure of the locked scorer from the pre-registration (Discover, p. 4). There is a second: pre-registration §5.2 (D12) says "'TD' alone does not count", but the frozen bank registry lists "TD" as an alias of TD Bank and the coder counts it (36 mentions).

    Correction: disclose it beside the Discover departure. Re-scored with "TD" removed, every test value and verdict in `v40_verdicts.json` is identical; the one answer that names TD only as "TD" is a search-on answer, which no Presence test reads.

## Statements in public places (abstract, conclusion, website)

| Item | Public statement | Changes a public statement? |
|---|---|---|
| A (dates) | Paper PDF on the website and OSF/SSRN (pp. 4, 15); the site's own "18 November 2026" is correct (UTC) | Body text of a public PDF only; site text no |
| B (explorer) | Website /studies/v0-40/ explorer bars and the "retired brands named" tile (10) | **Yes, goes to Pablo**: site counts and the tile change (10 → 8; Northwest 25 → 2, etc.) |
| C (H_Flag explanation) | Paper body; site abstract and plain line give only the rates (98.0% vs 16.9%), which stand | No |
| D (TD) | Paper body (p. 4) | No |

## Draft corrections-log row (becomes a row only on the day the note is posted)

| # | Date and time (CT) | Study / paper | What was wrong | What changed | Numbers changed? | Where | Reason class | Source record |
|---|---|---|---|---|---|---|---|---|
| (next) | (posting day) | v0.40 (paper r2, report r3, website explorer): second dated note (independent audits, Nov 30) | (A) collection dated 17–19 November; it ran in one session on 17 Nov CT (18 Nov UTC); (B) site explorer counts ambiguous bare names the study excludes, and its retired-brands tile includes two brands named only ambiguously; (C) H_Flag control flagging explained by the living-brand controls, but 12 of 32 flags are Chase and Bank of America flagged by "closed"; (D) undisclosed second scorer departure: bare "TD" counted against D12 | Dated OSF note beside `CORRECTION_2026-11-28.md`; PDFs unchanged; explorer regenerated with ambiguous mentions excluded | Site only: explorer counts and tile (10 → 8). Paper data, scores and verdicts unchanged (TD removal: 0 of 3,258 values change) | OSF `v40/CORRECTION_<date>.md`; website /studies/v0-40/ | (A) Description error (date); (B) Rule applied wrongly (site coding); (C) Description error; (D) Input error (disclosure) | This file; `audit_2026-11-30_scripts/`; branch audit-aias20-v040-nov30 |
