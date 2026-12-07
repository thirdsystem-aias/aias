# v0.49 pre-registration: changes from DRAFT r1 to DRAFT r2

Reason: Pablo decided on Mon 2026-12-07, 7:34 am CT, against a human survey ("I don't have that money for a human survey"), so choice 3 is NO. r2 applies r1's own "MA1 not collected" branch. r0 and r1 are unchanged beside r2. Lane C14, Mon 2026-12-07. No push, tag, deposit or paid call.

| Change | Where in r2 |
|---|---|
| Title, status, plain-words section and scope narrowed: the human measure is BRAND familiarity and recognition d′ (fame and recognition memory, 2023 and 2024 norms). #63's CEP-based Mental Availability cell stays UNDETERMINED for lack of a funded survey, declared as limitation 1. | title, 11, 20-30, 71, 84, 128-132, 377-380 |
| Survey removed: old §4 (CEPs, respondents, task, display names, metrics, survey cost, ethics, consent), choice 3 (now recorded as decided), choice 4 (CEP arm), questions-table rows 11 and 19, the survey parts of row 14, the CEP option in §5.5, the Prolific and review-board items in §12, survey cost and timing, consent and ethics lines in §13, the MA1 gate, bootstrap and sensitivities. | 36-60, 138-144, 12 and 343-347, 349-362, 197-214 |
| MA2 is the human measure: coverage by name (25 of 35 units appear), usable values 23 (6 airlines, 17 banks, from the r0 record of the v0.28 join; not re-read), reliability rule (published value, else a pre-set 0.85; new choice 20). | 124-134 (§3.5) |
| Hypotheses: H49_Disc_MA becomes H49_Disc_Fam (symmetric rule on 23 units); H49_Disc_Rec on d′ replaces H49_Fam and H49_Rec; the v0.28 bands stay as reading S-v028; H49_Joint becomes descriptive (about 19 units, three predictors). PA primary reading unchanged (28 units). Gate G3 now needs 20 units with both values and r_MA2 ≥ 0.70. | 206-222 |
| Simulation re-run because n changed (35 to 23): `simulate_v49_rules.py ... r2`, output `simulate_v49_rules_r2_out.txt`. The familiarity test ends MARGINAL most of the time (84% at τ = 0.7, r = 0.85); FALSIFIED at full redundancy only 16%; false CONFIRMED at most 1%. The PA tables (28 units) are kept. | §8 |
| Cost table: AI side only; survey and CEP-arm rows removed. MAIN stays $25.64 central, $49.05 high; MAIN with the search-on option $39.23 / $77.20; no participant spend. Lock date back to Jan 8, 2027 (once §16 closes). | 11.1, 11.2 |
| Questions table: kept 12 to 18; added 20; removed 11 and 19; row 14 now about adding categories (BRAND covers them), without survey cost. | 36-60 |
| Entry 0: Part B2 (second synthetic run) and Part D (BRAND names-only read, with a disclosed slip: two non-registry rows' "Hits" and "Brand Value" values were printed while locating headers). | `../DEVIATIONS.md` |
| Declarations: survey and platform wording removed; ethics now "not applicable". COI paragraph otherwise unchanged. | 349-362 |

Not changed: PA, persona module, coding rule, symmetric rule, G4, COI findings, cost script and JSON (the JSON still carries an unused CEP-arm design).
