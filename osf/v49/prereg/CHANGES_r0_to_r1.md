# v0.49 pre-registration: changes from DRAFT r0 to DRAFT r1

Answers review R13 (Thu 2026-12-03: 5 blocking, 13 should-fix, 10 nits). r0 is unchanged beside r1. Line numbers are lines of `PRE_REGISTRATION_v0_49_DRAFT_r1.md`. "Q#" is a row of the questions table in r1 (lines 45 to 58) where the fix was a design choice taken from R13's recommended option.

Lane C14, Mon 2026-12-07. No push, tag, deposit or paid call. Simulation and tests are in this folder.

## Blocking

| Finding | Fix in r1 | Where |
|---|---|---|
| B1 COI omits three recorded bank ties | Declarations now name three items of record, carry the Arm A Part E ties (TD Bank flagged; Chase and American Express disclosed) with their handling and the screen's limit; S-COI added (without TD Bank, 34 units; without TD Bank, Chase and American Express, 32 units); closing parenthetical rewritten; Entry 0 scope widened to the v0.62 Part F method (ownership, Cheil network, Wallet and Pay partners, financing, Harman and SDS, airline supply). Quotation wording is from R13's extract and is marked to be checked against the record. The v0.40 entry that closes the gap is cited as OPEN. | 373-377 (§13), 337 (S-COI), 431 (§16 item 9) |
| B2 Primary coding removes the largest airlines | Category-scoped bare-alias rule is primary (Q12); v0.40's exclusion is S4; reason given with R13's numbers; ceiling premise in §7.5 rewritten; D-P1 parity run with v0.40's switch, difference written to the unit table; Rank and the "fewer than 10 unit-model pairs" gate flagged for recheck. | 95, 279, 329, 265 |
| B3 Verdict rule unlikely to confirm, thresholds unread, asymmetric | (a) 0.85 relabelled as this study's own pre-set bound, Henseler et al. only to be quoted if read; (b) §8 replaced with simulated verdict shares from the real rule and bootstrap (`v49_rules.py`, `simulate_v49_rules.py`, output saved); (c) symmetric rule, interval both ways; (d) G4 raised to 0.80, G3 to 0.70; (e) expected verdict stated to Pablo; (f) two more categories offered as Q14 with simulated power at n = 70 and its cost, default no (new registries, PA sources, CEPs and survey blocks; a Pablo decision). Item 6 (three rules in the program) is Q18, to settle with #64 before either locks. Not done: reading the Henseler full text (not reachable). | 28-31, 229, 231-243, 219-221, 285-323 |
| B4 Silence cannot approve a paid survey; not lockable now | First paragraph states r1 is a design draft, not lock-eligible; silence means no survey, no spend, no lock; one lock date for the recommended design (Jan 29 at the earliest, board dependent); Jan 8 only without the survey. | 11, 32, 361, 65 |
| B5 Human side underspecified | (1) Ethics: no basis for Jan 29, review fee and Pablo's time named as outside the budget, v1.11 Paper B precedent to be recorded (could not be checked here). (2) Display-name rule and the five known mappings; full table OPEN. (3) Sample arithmetic with incidence, screen-out policy and a budget range until the soft launch. (4) CEP defensibility stays as limitation 3; the format check against the book stays open (§16 item 4). (5) r_MA is the lower of a respondent split and a CEP split; G3 at 0.70. (6) Bank footprint collinearity added to limitations. (7) Consent and data handling items written (§4.7), median-time rule fixed. The "split into an addendum" option is Q11, default one study with the lock held. | 140-142, 148-150, 152-166, 413 |

## Should-fix

| Finding | Fix in r1 or reason not taken | Where |
|---|---|---|
| S1 No test beyond MA, PA and size together | H49_Joint added (R² of centred ranks on MA1, PA and share, divided by α_P, bound 0.72 on the variance scale); `joint_r2` written and tested; named residual units in the paper. The joint bootstrap itself is left to the scorer (OPEN). | 250 |
| S2 CF_X is a reliability comparison, no margin | Renamed AG_X; reversed only when the interval's upper bound is below zero; no convergent measure stated in §3.6 and §15. | 238, 130-132, 414 |
| S3 Scope: Presence only; #64 cannot be satisfied | Scope sentence in §0 and for Pablo; Ranking against MA and PA added as descriptives; #64 coordination is Q18. | 70, 283 |
| S4 PA: one facet, reliability 1, seven invalid bank units | Presence-only proxy stated; S-rPA at 0.9 and 0.8; primary PA reading on 28 branch units, all 35 as S-All35 (Q15); S9 named as the footprint-cue companion; T-100 threshold fixed. | 121-122, 335-337 |
| S5 n floor contradiction | One floor per analysis; H49_Fam read pooled; sub-28 sensitivities descriptive. | 217 |
| S6 Persona: no preamble control, need overlap, no priority under budget | Q0 added (Q16), two baselines with the less favourable verdict; P0 runs first as the protected block; Fable batch wording fixed (4 batches of at most 115); confounds in §5.2 and §15; floors labelled exploratory until the persona simulation (OPEN, not run here: it needs v0.40 answers). | 177-197, 254-270 |
| S7 What changed since v0.40; length rule; batches | OpenAI model change stated where v0.40 numbers are used; Presence defined as this study's own; length-limit stop rule and a pre-lock check carried (Q17, about $0.67 central); batch size set; replacement needs cost re-estimate; kit source by tag and hash (§16 item 13). | 208-210, 214, 283, 197, 432-437 |
| S8 Absolute path in cost file | Input label is repository-relative; script and JSON regenerated for 1,380 calls ($25.64 central, $49.05 high). The two model-key spellings in the JSON are left as they are (harmless; noted). | `cost_v0_49.py`, `cost_v0_49.json`, 341-357 |
| S9 Study id | Kept v0.49, with the two conditions R13 gave (roadmap lines updated in the lock commit; earlier reservation sentence kept). | 66 |
| S10 MA sources and competitor set | Interview citation to be replaced by the book's definitions (OPEN); closed competitor set and a usage question added. | 126-128 |
| S11 Bootstrap details | One interval method in the family (BCa kept for H49_Fam as v0.28's locked rule); MA1 rebuilt from a respondent resample in the scorer; rule for α_P × r ≤ 0 resamples. The simulation holds r fixed and says so. | 220, 289 |
| S12 Two scales for familiarity and MA | Explained; H49_Fam also printed under the primary rule. | 252 |
| S13 Timing statements disagree | One lock date; late-determination rule decided (AI collection waits; past the fallback window a DEVIATIONS entry). | 361-363 |

## Nits

| Nit | Fix |
|---|---|
| 1 ghosts and living-brand controls | Reworded (Sun Country is a unit). Line 100. |
| 2 "automation and affiliation clause unchanged" | Parenthetical now lists the one-word change. Line 377. |
| 3 SE 1/sqrt(32) | Moot: table replaced by simulation. |
| 4 Henseler cited after reading | Cited as read for title only; no threshold taken from it. Line 219. |
| 5 Family UNDETERMINED without survey | Stated for Pablo. Line 30. |
| 6 R_c floor under the new coding | Recheck listed in §8. Lines 265 and 323. |
| 7 Track label | Q10 default 5.0, following #64. Line 43. |
| 8 Institution in §12 | Left as in r0 (names no company). |
| 9 GPT-6.2 Sol wording | Copied from v1.26. Line 172. |
| 10 Record that v0.40's data was looked at | §14 rule 6 and DEVIATIONS Entry 0 Part A. |

## New files

`v49_rules.py` (statistics, verdict rule r1 and r0, joint R²), `test_v49_rules.py` (17 tests, synthetic), `simulate_v49_rules.py` and `simulate_v49_rules_out.txt`, `../DEVIATIONS.md` (Entry 0 draft). Findings with no change: none rejected; B3(f), B5 (addendum option), S1's joint bootstrap, S6's persona simulation and S10's book citation are left as decisions or open items, not as silent omissions.
