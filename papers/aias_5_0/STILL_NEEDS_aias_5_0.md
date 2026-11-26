# AIAS 5.0 (the final validated release): what it still needs, dated

Written Thu 2026-11-26 (US Central) on branch `aias-5.0-draft` (pre-build, nothing public; no spend, no model call, nothing tagged, pushed or deposited), on Pablo's instruction of Thu 11/26, 6:54 am. Dates are either fixed by a locked or dated record (cited), or derived from them and marked *proposed*; unknowns are `[OPEN]`. Target (Pablo, 11/26): **5.0 ships within about a week of the March results, about Fri 2027-03-19**, instead of the milestone's ~Fri 2027-03-26.

## What AIAS 5.0 is

- The final validated release: AIAS 3.0 = the next part that passes its gate, 4.0 = the second, 5.0 = the third, "the final validated release (not 6.0)" (Pablo, Thu 2026-11-12, 6:57 am; roadmap FAST TRACK note).
- Control panel milestone row 19 (doc `a5eff32b`, rev 1617, read 11/26): "Validated AIAS 5.0 (the final release): five-part calibration, 3-month stability, predictive validity on the snapshots, discriminant validity"; start Mon 3/8/2027, due ~Fri 3/26/2027 ("t6 2/12; predictive Stage 2 from 3/10"). Full study list: #37 typology lock + four → five-score calibration, #38 five-score dissociation, #39 synthesis paper + report, #40 predictive-validity update with five scores (all "AIAS 5.0 release", 3/19/2027); #49–#51 and #61 3-month stability (t6), #62 predictive validity on the monthly snapshots, #63 discriminant validity vs Mental and Physical Availability ("Validated AIAS 5.0", still dated 4/23/2027).
- Parts today: Coverage PASS (v1.12, `949be61`) → AIAS 3.0. Grounding Paper A gate MARGINAL (v1.13, `77b29a2`), re-tested in Paper B (v1.22, DRAFT r2 `d17dc92`, lock planned Thu 11/26). Sentiment Paper A's separability leg vs Presence FALSIFIED (v1.20, `6efbd33`); last redesign v1.21 locked Nov 24, confirmatory on t5. The panel's 4.0 note (11/26, 6:54 am) puts Grounding in line for 4.0 with Sentiment able to take its place; **5.0's part is whichever passes third** — and a five-score 5.0 needs both to pass (see Threats, item 1).

## Already in hand (copied into the drafts as `{{L:KEY}}` tokens, 39 keys, each with file + commit; `python3 papers/aias_5_0/sources_aias5.py`)

Coverage gate and reliability (v1.12 `949be61`, `86b929a`; v1.19 `6e8f157`); Grounding gate (v1.13 `77b29a2`); Sentiment's failed leg and the redesign's t5 wave (v1.20 `6efbd33`; v1.21 `75c56b9`); AIAS 2.0's no-composite precedent (`a425191`); t4's series rule and t6's target 2027-02-12 (v0.42 `58d1891`); t5's design, window, budget and stability bars (v0.45 `f827d9d`); the J1 judge (`f754bff`); v0.43's Stage 1 verdicts and Stage 2 dates (`3ed9e1d`, `8c96d9c`); v1.22's t6 legs (`d17dc92`).

## What it still needs (dated)

| # | Date | Item | Pre-registered? | Data it needs | Depends on | Needs Pablo |
|---|---|---|---|---|---|---|
| 1 | Thu 11/26 ~10 am | v1.22 (Grounding Paper B) lock, unless "hold v1.22" | locking | none | – | his answer on moving the C11 re-audit (panel ❓ 7:00 am) |
| 2 | Sat 11/28 (proposed in 3.0's schedule) | AIAS 3.0 release pre-registration lock; Coverage amendment to v0.43 deposited | locking | none | D1–D4 (given) | no |
| 3 | **Thu 12/3 – Sun 12/6** | t5 window (v0.45 `f827d9d`: first call not before 2026-12-03 06:00 UTC, 72 h) | yes | – | – | only at the $80 pause |
| 4 | **about Dec 6** (Pablo, 11/26); panel "about Dec 6–7" | **Sentiment redesign (v1.21) result**. If PASS: the human-label choice comes to Pablo (class in January or paid raters; "the labels matter only if it passes"). **Labels still on hold; nothing goes to students.** | yes (v1.21-prereg-r1) | t5 S0 answers, judge run | 3 | yes (labels route, only if PASS) |
| 5 | about Dec 6 if C11 moves, else about Dec 18 (panel, 11/26) | Grounding Paper B (v1.22) gate | yes (when locked) | t5 S1 answers | 1, 3 | no |
| 6 | ~Thu 12/10 (Full study list #59) | t5 scored; stability paper | yes | t5 | 3 | no |
| 7 | Fri 12/11 (public Tue 12/15) | AIAS 6.0 Preview data lock (its locked structure tests) | yes | t5 | 3 | no |
| 8 | Sat 12/12; ship Tue 12/22 (fallback Fri 1/8) | AIAS 3.0 data lock and release (3.0 schedule, `1072cdc`) | in 3.0 | – | 2 | no |
| 9 | **from Mon 12/14** (Pablo, 11/26; v0.40 launch Dec 14, roadmap) | v0.40's search-on (S1) data available to the programme | – | v0.40 S1 arm (collected Nov 17–21) | v0.40 launch | no |
| 10 | Dec–Jan (table below) | **Archived-data analyses**: pre-registered and run in December and January | no (each its own or in 11) | archived only | 4–9 | yes (each is a new pre-registration) |
| 11 | ~Wed 12/30 if Grounding passes, else Fri 2/19 (panel, 11/26) | AIAS 4.0 released (four-score set that 5.0 extends) | no (4.0 lane) | 5 | 5, 8 | yes |
| 12 | December (CLAUDE.md rule 4) | **Zenodo**: Pablo signs in with ORCID and creates the token; runner's one small test deposit | n/a | – | – | **yes** |
| 13 | draft ~Mon 12/21, lock ~Tue 1/5 (*proposed*), OSF Registries | **AIAS 5.0 release pre-registration** (five-score calibration and dissociation: discovery on t4 + t5, confirmation on t6; discriminant test; predictive reading; outcome-contingent headline wording) | **not drafted** | none to write it | 4, 5, 11 (which part is 5.0's) | **yes** |
| 14 | r1 ~Mon 12/7–Thu 12/10 (after t5's usage exists); sent ~Mon 1/11; lock ~Tue 1/19 (*proposed*), latest Wed 2/10 | **t6 pre-registration** (DRAFT r0 on this branch, `osf/t6/prereg/PRE_REGISTRATION_t6_DRAFT_r0.md`): cost re-estimate from t5's usage, vendor re-check ([VERIFY AT LOCK]), phase number, scripts and dry run | DRAFT r0 | t5 usage (12/6) | 3, 12 | **yes** (T6-D1–D4, spend) |
| 15 | Tue 12/1, Fri 1/1, Mon 2/1, Mon 3/1 (v0.43 §4.5: "first day of each month from 2026-12-01 to 2027-05-01") | v0.43 monthly snapshots (stored, not analysed for Stage 2) | yes (v0.43) | – | – | no |
| 16 | Fri 2/19/2027 | OSF ec6wh read-only (CLAUDE.md, deposit convention): nothing of 5.0 or t6 can go there | – | – | – | – |
| 17 | **Fri 2027-02-12 – Sun 2/14** (target 2027-02-12, v0.42 §6; window *proposed*) | **t6 collection** on the new OSF Registries/Zenodo setup | in 14 | – | 14 | only at the $80 pause |
| 18 | ~Tue 2/16 – Fri 2/19 (derived from t5: collection 12/3 → paper ~12/10) | t6 coded (J1 judge `claude-sonnet-5-5`) and scored once; v1.22 Stage 2 (HB45) | in 14; v1.22 | t6 | 17 | no |
| 19 | ~Mon 2/22 – Fri 2/26 (*proposed*) | 5.0 confirmation runs on t6 (calibration, dissociation, component legs); paper and report pre-filled with everything except Stage 2 | in 13 | t6 | 13, 18 | no |
| 20 | **early March** (Pablo, 11/26) | **Keepa month: only on Pablo's go** (account and spend). v0.43 §4.6: added by dated amendment with its own hypotheses before its first snapshot | no | a licensed month of Amazon sales rank | his go | **yes** |
| 21 | ~Tue 3/2 (*proposed*, after the Mar 1 snapshot) | Predictive validity on the monthly snapshots (#62) | pre-register by ~Fri 12/18 (*proposed*) | snapshots 12/1–3/1 | 15 | yes (new pre-registration) |
| 22 | before Wed 3/10 (v0.43 §2.6) | v0.43 Stage 2 component amendments deposited (Coverage drafted, `1072cdc` Appendix A; Grounding and Sentiment only if eligible, [OPEN]) | rule locked | none | 2, 4, 5 | yes |
| 23 | **Wed 3/10, Thu 3/11, Fri 3/12** (first pull no earlier than 2027-03-10; three pulls ≥ 24 h apart) | **v0.43 Stage 2 outcome pulls; result not before Fri 2027-03-12** | yes | Trends to W(2027-03-06) | 22 | no |
| 24 | ~Sat 3/13 (*proposed*) | AIAS 5.0 data lock (`aias-5-0-data-locked`); class computed mechanically | in 13 | 19, 23 | 23 | class pause only |
| 25 | Sat 3/13 – Tue 3/16 (*proposed*) | Stage 2 chart, paper `--mode final`, report, 2-page brief, page-by-page pre-flight | n/a | 24 | 24 | cover file ("Round atrium") and report code |
| 26 | Tue 3/16 – Thu 3/18 (*proposed*) | Fable review of the full draft (milestone rule); fixes | n/a | 25 | 25 | no |
| 27 | **Fri 2027-03-19** (Pablo's target) | **Ship**: Zenodo (paper, report, brief, outputs), linked from the OSF Registries entry; website (`papers/aias_5_0/site/aias-5-0.json` handed to the website repo then, not now); GitHub | n/a | 26 | 26 | no |
| 28 | after ship (milestone row 20: start Mon 3/29, ~Fri 4/2) | Phase 3 construct-validity final synthesis | – | 27 | 27 | his call whether it moves up with 5.0 |

## Every 5.0 analysis that needs only archived data (pre-register and run in December and January)

| # | Analysis | Input (archived) | Proposed pre-registration | Proposed run |
|---|---|---|---|---|
| A1 | **Four → five-score calibration, discovery** (#37 / #49) | t4 scores (v0.42 `31c64c6`; corrected `47f1748`), t5 scores (v0.45, ~12/10), Cov\* (v1.12 `949be61`), G\* (v1.13 `77b29a2`; t5 from v1.22 Stage 1), TONE t4/t5 (v1.21 outputs, if PASS), AIAS 3.0 and 4.0 calibration outputs | in the 5.0 release pre-registration (row 13): lock ~Tue 2027-01-05, OSF Registries | ~Wed 1/6 (confirmation on t6 ~2/22) |
| A2 | **Five-score dissociation, discovery** (#38 / #50) | as A1, plus the Preview's locked structure-test outputs (Fri 12/11) | same (~1/5) | ~Wed 1/6 (t6 ~2/22) |
| A3 | **Discriminant validity vs Mental and Physical Availability** (#63) | `[OPEN]`: which archived outside measures stand for MA and PA on which brands (candidates in the record: v0.26 Amazon sales rank, v0.28 BRAND norms; both on earlier panels and categories) | ~Fri 1/8 (own registration or inside row 13) | ~Mon 1/11 |
| A4 | **Score-change split** method note (S&P lessons (e), Pablo "ok to all" Mon 11/23: "January, archived data, no API") | omnibus waves t1–t3 (v0.41 three-wave table), t4, t5 | ~Mon 1/11 | week of 1/11 |
| A5 | **Transition tables** method note (same decision) | same as A4 | ~Mon 1/11 | week of 1/11 |
| A6 | **Grounding on v0.40's search-on arm** (airlines, retail banks; v1.13 §8 lists "t4 → v0.40 S1 arm → t5 → t6") | v0.40 S1 answers (collected Nov 17–21; available from 12/14) | ~Wed 12/16, before its sources are coded for Grounding; `[OPEN]` whether v1.22 as locked already claims it | ~Thu 12/17–Fri 12/18 |

Pre-registered in December–January but run later (their data do not exist yet): **B1** v0.43 Stage 2 amendments for Grounding and Sentiment (deposit in December, run 3/10–3/12); **B2** #62 snapshots (pre-register ~Fri 12/18, run ~3/2); **B3** t6 (row 14; run 2/12–2/19); **B4** Keepa (row 20, only on his go); **B5** 5.0 confirmation on t6 (inside row 13).

Already registered elsewhere, not repeated: t4 → t5 component legs (v0.45 §2.6, v1.21 H4, v1.22 HB2); Coverage S-Q (AIAS 3.0).

## Decisions for Pablo (nothing below is done)

- **D1 If only one of Grounding and Sentiment passes**, 5.0 has four scores (or 4.0 and 5.0 merge). Wording and numbering are his call `[OPEN]`; the milestone says "five-part calibration".
- **D2 Keepa in or out of 5.0.** A month that starts in early March cannot finish by 3/19: report it as registered and pending (as 3.0's predictive leg), or 5.0 waits for it (~April).
- **D3 Discriminant validity inputs (A3).**
- **D4 Sentiment labels** (only if v1.21 passes): class in January or paid raters; until then Sentiment is "provisional" in 5.0 (v1.21 LABEL row).
- **D5 t6** (T6-D1 to T6-D4 in the draft): extra newest-flagship arm, S1 runs, Coverage over time, apostrophe handling.
- **D6 Final synthesis date** if 5.0 moves to 3/19 (row 28).
- Also his: report code, the full-size "Round atrium" cover file, working title ("Five Readings, Tested").

## Threats to ~Fri 3/19

1. **Parts.** A five-score 5.0 needs both Grounding (v1.22, ~Dec 6/18) and Sentiment (v1.21, ~Dec 6) to pass; either failing changes the release's content and wording (D1).
2. **Seven days from the last outcome pull (Fri 3/12) to ship.** AIAS 3.0's plan allows ten days from data lock to ship; 3/19 works only if the paper, report and brief are filled and reviewed for everything except Stage 2 by ~3/5 (rows 19, 25, 26).
3. **Keepa** cannot finish by 3/19 (D2).
4. **t6**: a model retired or redirected before 2/12 (OpenAI's newest flagship is already `gpt-6.2-astra` per v1.22 r2); cost past the $80 pause or the projection pause (t5's high estimate is $149.55); a Mac crash in the window; the one-paid-job rule.
5. **Deposit infrastructure**: Zenodo token and test deposit in December; OSF Registries untested by the programme; ec6wh read-only from 2/19.
6. **v0.43 Stage 2 pulls**: any failed pull pushes the third one, and the result, past 3/12.
7. **4.0 slipping to 2/19** compresses February (4.0 ship and t6 in the same week).
8. **Fable review availability** (usage) in 3/16–3/18.

## Program dates: which is right

- **AIAS 5.0 ~Fri 3/26/2027 and final synthesis ~Fri 4/2/2027** are the control panel's milestone table (rows 19 and 20, rev 1617, read 11/26), repeated in project docs claude/venue-plan.md (Nov 15 header, panel rev 1049), claude/venue-plan-decisions-nov17.md ("re-plan ... against the panel's current milestones (AIAS 5.0 about Mar 26, final synthesis about Apr 2, 2027)") and claude/messaging-standard.md.
- **~Apr 23 and ~May 14** are the pre-Nov-12 dates of "Validated AIAS 6.0" and the Phase 3 synthesis (venue-plan.md body, Nov 11). They survive in the panel's goal line ("validated AIAS 5.0 ... by ~April 23, and the program complete with the final synthesis by ~May 14, 2027", rev 1516) and in the Full study list (#49–#51, #61–#63 "4/23/2027"; #64 "~5/14/2027").
- The roadmap SSOT gives only "5.0 ~Mar 2027; validated AIAS 6.0 and program complete ~April 2027" (FAST TRACK, Nov 9, pre-rename) and an older "Target: Q2 2028"; CLAUDE.md gives no date for either.
- Reading: the milestone table is right; the goal line and the Full study list rows were not updated after the Nov 12 rename. With Pablo's new target, 5.0 would be ~3/19 and the synthesis could follow about a week later (D6). This branch does not edit the panel.

## Placeholders

`python3 papers/aias_5_0/tokens_aias5.py` prints every `{{P:KEY}}` with the input that fills it; `--inputs` prints the inputs with their dates. `build_aias5.py --mode final` refuses any key without a value and any token left; `tests/test_tokens_aias5.py` checks both, the register rules and the t6 draft.
