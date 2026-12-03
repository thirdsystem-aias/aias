# v1.29 pre-registration: changes from DRAFT r0 to DRAFT r1

Lane C4b of the control chat, Thu 2026-12-03 (started at the clock read 16:11:07 CST). Source of every item: the pre-lock review R25, `_runner_tmp/r1203_ctl_R25/review-v1-29-prereg-r0-dec03.md` (written by about 4:10 pm CT; 5 blocking, 13 should-fix, 7 nits, 10 open-question recommendations). r0 stays unchanged beside r1 (`PRE_REGISTRATION_v1_29_DRAFT_r0.md`, commit `44291c5`). "Done" means the change is in r1 or its kit; "Open" means it still needs someone outside this lane (listed again under "Lock status" in r1).

## Blocking

| Item | What the review asked | What r1 does | Status |
|---|---|---|---|
| B1 | Declare the AI-written set as a deviation from v1.12 R10 and v1.19 §3.3; replace the Nov 21 rationale; narrow the claim; leave the human-authored set open; add that no person reviewed S_B | Title, subtitle, §0 ("Deviations from earlier promises"), §1 RQ1, §3.1, §4.2 (primary statement), §4.3 (readings and "No verdict of this study discharges the human-authored set of v1.12 R10"), §12 item 1 ("no person reviews it"; S_A had Pablo's review), §13 rule 7 note, D2 "default, pending Pablo's ok". Entry 0 Part F quotes both promises, gives the reason as Pablo's decision (cost, time, no recruited writers), states the effect on inference and proposes dated cross-notes for v1.12's and v1.19's post-lock DEVIATIONS (text given; this lane did not touch those branches) | Done in text; Pablo's ok is O1 |
| B2 | One consistent set-building budget; complete failure rules (re-check format, author-reply failures, guard exhaustion); state table; correct the cost script's docstring | §3.1 state table: at most 3 rounds per category, one author and one checker call per round, batch regeneration of every open slot, checker on the round's new sentences only (variable length k), earlier passes final, no same-round re-ask, unreadable author reply leaves the round's slots open, unreadable checker reply fails the round's sentences, category failed after round 3 or on a guard refusal = VOID before collection. Hard maximum 15 + 15 calls (+ 5 same-situation, S2) = 35; retries bounded by Paper A's policy (3 requests per call). Priced at the builder's reserve: worst $6.02. Implemented in `scripts/build_parallel_set_v1_29.py`; dry run exercises every row (`dryrun/dry_run_set_v1_29.json`); `cost_v1_29.py` docstring corrected ("after the lock tag and the OSF anchor, before any collection call") | Done |
| B3 | Remove the two S_A phrases from the author prompt (and Appendix B R5); add a leakage check | Both examples removed from the author prompt (rule 4) and the checker prompt (R5); rule text now "the buyer's own constraint". Prompts are files (`prereg/*_prompt_v1_29.txt`), inserted byte for byte as Appendices A to C. Test `test_prompts_share_no_content_trigram_with_paper_a` (every category fill, all four prompts) finds 0 shared content-word trigrams and neither phrase. MC_Leak added: S_B sentences sharing a content-word trigram with any S_A sentence are flagged (descriptive; removed in S7) | Done |
| B4 | An exact tie rule for every rank, consistent with the Nov 30 errata; record environment; W-P2 compares only median_r and rel_median | Option (1) of the review: v1.29's statistics rank after a tie rule (§2: within category, among the units of the test, single-linkage groups at 1e-9, each group at its smallest value, so ties get average ranks), applied to Cov\*, π_cov, P and every split half; Paper A's and v1.19's functions run unchanged on the snapped values. As-locked ranking kept for the parity gates and as S10, with "tie-sensitive" printed where a label differs. Band comparisons at 10 decimals. Environment (Python, numpy, scipy, BLAS / LAPACK) in the verdict file and SCORED_ONCE. W-P2 compares only median_r and rel_median. Tests: `TieRule` (the v1.12 Entry 3 pairs tie; 1e-13 noise cannot move ρ; band rounding) | Done |
| B5 | Build the kit (set builder, probes, acquisition, scorer forked from v1.26, tests, dry runs); the simulation from Paper A's answers; Entry 0 with the COI screen; a target for the 0.25 band rule; r1 needs its own review | Kit in `scripts/` (builder, probe builder, acquisition forked from v1.26 by exact replacements, scorer forked from v1.26, simulation, tests: 21 pass with every socket blocked, including an end-to-end scoring run); dry runs in `dryrun/`; simulation `dryrun/sim_v1_29.json` (§5); `anchor/DEVIATIONS.md` Entry 0 (Parts A to H, COI conformed to the source records); band target written in the script before the run (the smallest of 0.25 / 0.30 / 0.35 / 0.40 meeting every criterion, else descriptive): none met, so H32b_SameUniverse is descriptive. r1 asks for its own review pass (O4) | Done; review pass is O4 |

## Should-fix

| Item | What r1 does | Status |
|---|---|---|
| S1 vendor overlaps | §3.1 and §12 disclose both: author with GPT-6 Astra; checker with Claude Fable 5.2 and with S_A's author. Descriptives fixed: per-model ρ_w of P0 and P1 Cov\*, and ρ_S without GPT-6 Astra (`descriptives` in the scorer). No fourth-vendor key is recorded, so none is proposed | Done |
| S2 agreement above sampling; blind same-situation judgement | Flag "Δ_A below −0.10" in the scorer and §4.2; MC_SameSituation: one checker call per category after the freeze on the 28 within-W pairs (Appendix C), flags removed in S7; budget +5 calls | Done |
| S3 typographic characters | ASCII-only rule in the builder (rule 2) and in the author prompt ("straight apostrophes"); `build_probes_v1_29.py` refuses a non-ASCII S_B sentence | Done |
| S4 one-sided apostrophe sensitivity; benchmark 0.429 | S8 corrects both sides (P0 and P1 coded from the U+2019 / U+2018 mapped copy; Paper A's S-Q coded answers for ρ_T; S-Q P for ρ_P; rel̃ on S-Q answers); 0.429 printed beside 0.459 in the summary, §0, §5 (its own row) and S8; S-Q labels printed, "coding-sensitive" where they differ. The S-Q files are vendored from `aias-3.0-final` | Done |
| S5 the primary's resolution; CONFIRMED wording | Headline = ρ_S with its 95% interval; CONFIRMED reads "agreed at Paper A's reliability band (ρ_S ≥ 0.50; value and interval printed)"; false-FALSIFIED rate under the predicted world (17.4% to 23.1%) in the summary, §4.3, §5, §12; bias note (§5); run-split reliability per arm (descriptive); rows 0.000, 0.400, 0.429, 0.500 added to `precision_v1_29.py` on their own seed (r0's rows byte-identical) | Done |
| S6 H32b_SameUniverse assumptions | Acceptance test written now (§5, script constant `ACCEPT`): mean Δ_A within ±0.05, false FALSIFIED ≤ 10%, UNDETERMINED ≤ 20% with no authoring effect at every calibration; false CONFIRMED ≤ 20% under AUTH 1.0. Failed on UNDETERMINED (66% to 86%), so descriptive. S11 sensitivity: rel̃ on the units of ρ_S | Done |
| S7 undefined outcomes | MC_Complete below 98% changes no verdict; drop rule: FALSIFIED stands on two models, CONFIRMED becomes MARGINAL, "2 of the panel's models" = both of two; partial collections end at 72 hours or the window's end and are scored as they stand, never restarted; fallback only if no call was sent; an unanswered pause counts as the hard stop; VOID (f) for W-P0 to W-P3 | Done |
| S8 base lacks v1.19's files | Vendored with `git show` (no merge): v1.19's scorer (tag blob, SHA-256 `7bbf6b1c…4242`), `v119_verdicts.json` (origin/v1.19), six S-Q files (aias-3.0-final); `prereg/VENDORED_v1_29.json`; W-P0 checks every vendored SHA-256 | Done |
| S9 pause below the high estimate | Pause moved to $48 (hard stop $50); high $46.53 runs without a pause (margin $1.47); in-flight reserve stated ($1.81, sending stops by about $48.19); re-priced after B2 | Done |
| S10 untried checker; everyday words; R8b | Test: Paper A's 70 situations pass every term-list, format and repeat check (70 of 70; the certified brand detector already found 0 hits in them at Paper A's lock). R8b term list added (gym, workout, running, commute, noise cancelling, wireless, earbuds, Bluetooth and variants). Pre-lock trial on "running shoes" implemented (`--trial`, refuses without Pablo's recorded ok; at most 3 + 3 calls, at most $1.03) | Done in kit; running it needs Pablo's ok (O2) |
| S11 declarations with new stimuli | §10 listed change (2): "Situation authoring, acquisition, coding, and scoring are fully automated against the locked registries, situation authoring from the locked prompt with no input from the author"; automotive supply-tie flag (descriptive); S12 without the eight §10 brands (incl. Tesla and Hyundai); the note now says the models are declared in §3.1 and S_B is not reviewed by a person; AI-use subsection kept verbatim, naming OpenAI's model left to Pablo (D13). The COI paragraph differs from r0 only by that listed change (checked by a character diff) | Done; D13 is O1 |
| S12 leakage between studies | "Seen / not seen" line for v1.26's outputs at the lock (O5); v1.26's H33_Retest named the program's reference retest; queue guard written as "v1.28's completion record, or v1.26's when v1.28 is not in progress", plus no other collection running; one paragraph on why v1.28 and v1.29 author differently; ρ_w v1.26 W0 vs P0 as an optional descriptive if v1.26's unit table is vendored | Done; the line itself is O5; the optional descriptive is coded (`descriptives`, read only if `osf/methodology/v1_26/outputs/v126_unit_table.csv` is vendored before scoring) |
| S13 instrument checks | MC_RegistryShare, MC_Defunct and MC_Positive per arm with Paper A's thresholds (descriptive), through Paper A's own functions | Done |

## Nits

| Item | What r1 does |
|---|---|
| N1 bootstrap seed | Δ_A bootstrap has its own seed 129006 |
| N2 t₆ dates | "2027-02-12 to 2027-02-15 per the v1.28 draft" in §6.2 |
| N3 "predicts none" | The r0 matrix cell is gone with the descriptive Δ_A; §4.3's FALSIFIED reading no longer says "predicts none" |
| N4 P from November | §4.1 (ρ_P) and §12 item 5 |
| N5 OSF folder unchecked | O3 in the lock status; Entry 0 Part C |
| N6 price sources | Sonnet 5.5 read on its vendor page (platform.claude.com, $2 / $10, Active) and GPT-6.2 Sol on OpenAI's pricing page ($2.00 / $10.00), both Thu 2026-12-03, `prereg/model_verification_v1_29.json`; the CLAUDE.md price list is no longer the source |
| N7 training data | §12 item 6 |

## Open questions (set to the review's recommendations, each "default, pending Pablo's ok")

Q1 v1.29 (D1); Q2 AI author as a declared deviation, claim narrowed, human set open (D2); Q3 after the lock, with the ASCII rule and the pre-lock trial (D3, D11); Q4 P0 yes (D4); Q5 N3 only (D5); Q6 $50 / $48 (D6); Q7 one primary, SameUniverse by its simulation test, now descriptive (D7); Q8 Dec 19 to 23 UTC with the queue record, the seen / not-seen line and the partial-collection rule (D8); Q9 not covered (D9); Q10 bands 0.50 / 0.30 with the headline estimate, reworded CONFIRMED, printed false-FALSIFIED rate and the tie rule (D10). New defaults from the review's fixes: D11 pre-lock trial, D12 same-situation check, D13 AI-use statement verbatim.

## Numbers that changed from r0

| Quantity | r0 | r1 | Source |
|---|---|---|---|
| Set-building calls at most | 30 (but about 150 by its own rules, B2) | 35 (15 + 15 + 5) | §3.1, `cost_v1_29.json` |
| Central estimate | $29.59 | $29.66 | `cost_v1_29.json` |
| High estimate | $45.59 | $46.53 | `cost_v1_29.json` |
| Worst (all calls at cap) | $790.97 | $791.91 | `cost_v1_29.json` |
| Pause | $45 | $48 | D6 |
| Guard pause / stop if every call at cap | after 66 / 74 calls | after 69 / 72 calls | `cost_v1_29.json` |
| Variant without P0 | $15.43 / $26.03 | $15.50 / $26.97 | `cost_v1_29.json` |
| H32b_SameUniverse | secondary verdict | descriptive | `dryrun/sim_v1_29.json` |

No band, floor, seed or verdict rule of H32b_Parallel, H32b_Retest, H32b_Sep_Naming or H32b_Sep_Presence changed; the tie rule and the 10-decimal band comparison are additions that apply to all of them.

## Kit state and what is still open

- The simulation ran against `score_v1_29.py` with SHA-256 `d32e0cee…bb76` (recorded in `sim_v1_29.json`); after it the scorer gained only the parity, coding, MC, sensitivity, descriptive, VOID and CLI functions, the "descriptive" mode constant and the `label_not_a_verdict` field, none of which the simulation calls or reads.
- The full `score` path (raw records and coded mentions to the verdict file) ran end to end on synthetic inputs built from Paper A's coded answers (`dryrun/dry_run_score_v1_29.json`, `scripts/tests/e2e_synthetic_v1_29.py`, also a test). That run found and fixed two scorer bugs before the second commit: MC_Complete counted C0 twice (share 1.034), and VOID (b) compared ISO times as strings.
- Not run here (by rule or for lack of data): the pre-lock trial (O2, needs Pablo's ok and keys), coding through Paper A's coder on v1.29 records (Paper A's own `--code` path, unchanged), MC_BrandFree on a real S_B (no S_B exists).
- Open before the lock: O1 to O5 in r1's Lock status.
